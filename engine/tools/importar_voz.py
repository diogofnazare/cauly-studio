#!/usr/bin/env python3
"""
Importa uma narração pronta (ElevenLabs, outro app de voz ou gravação de celular) e encaixa nas batidas do vídeo.

  python engine/tools/importar_voz.py voz.mp3 briefs/X.json --out assets/audio/X-voz [--also briefs/Y.json]

Como funciona (sem precisar de internet nem de modelo de transcrição):
1. Detecta as pausas do áudio e corta em N trechos, N = número de frases em "vo" do brief
   (usa as N-1 pausas mais longas, então grave/gere com uma pausa clara entre as frases).
2. Coloca cada trecho no "at" planejado da sua frase. Se um trecho não cabe na janela até a próxima frase,
   acelera só aquele trecho (até 1,12x, sem mudar o tom). As batidas visuais não mudam.
3. Grava <out>.wav, <out>.mp3 e <out>.json, e atualiza "vo" (tempos reais) e "voice" nos briefs.
Confira o relatório: se a contagem de trechos não bater, ajuste --min-silence ou regenere com pausas maiores.
"""
import argparse, json, re, subprocess, tempfile
from pathlib import Path
import numpy as np
import soundfile as sf

SR = 48000


def decode(path):
    with tempfile.TemporaryDirectory() as d:
        w = Path(d) / "a.wav"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(path), "-ac", "1", "-ar", str(SR), str(w)], check=True)
        a, _ = sf.read(w, dtype="float32")
    return a


def silences(path, noise_db, min_sil):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", f"silencedetect=noise={noise_db}dB:d={min_sil}", "-f", "null", "-"],
                       capture_output=True, text=True)
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(st, en))


def stretch(clip, factor):
    with tempfile.TemporaryDirectory() as d:
        i, o = Path(d) / "i.wav", Path(d) / "o.wav"
        sf.write(i, clip, SR)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(i), "-af", f"atempo={factor:.3f}", str(o)], check=True)
        b, _ = sf.read(o, dtype="float32")
    return b


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("audio"); p.add_argument("brief"); p.add_argument("--out", required=True); p.add_argument("--also", action="append", default=[])
    p.add_argument("--noise", type=float, default=-38); p.add_argument("--min-silence", type=float, default=0.28)
    p.add_argument("--max-speed", type=float, default=1.12); p.add_argument("--label", default="")
    a = p.parse_args()
    brief = json.loads(Path(a.brief).read_text(encoding="utf-8")); vo = brief["vo"]; dur = brief.get("duration", 30)
    audio = decode(a.audio); total = len(audio) / SR
    sil = [s for s in silences(a.audio, a.noise, a.min_silence) if s[0] > 0.05 and s[1] < total - 0.05]
    need = len(vo) - 1
    if len(sil) < need:
        raise SystemExit(f"Achei {len(sil)} pausas e preciso de {need}. Gere/grave com pausas maiores entre as frases ou use --min-silence menor.")
    cuts = sorted(sorted(sil, key=lambda s: s[1] - s[0], reverse=True)[:need])
    bounds, start = [], 0.0
    for s, e in cuts:
        bounds.append((start, s)); start = e
    bounds.append((start, total))
    track = np.zeros(int((dur + 1) * SR), dtype=np.float32); real = []
    for i, ((s, e), seg) in enumerate(zip(bounds, vo)):
        clip = audio[int(s * SR):int(e * SR)]
        idx = np.where(np.abs(clip) > 0.01)[0]
        if len(idx):
            clip = clip[max(0, idx[0] - int(.03 * SR)): idx[-1] + int(.05 * SR)]
        nxt = vo[i + 1]["at"] if i + 1 < len(vo) else dur
        prev_end0 = real[-1]["end"] if real else 0.0
        at = max(seg["at"], prev_end0 + 0.12)  # se a anterior passou do tempo, esta espera (a próxima costuma ter folga)
        # não cabe? começa até 0,6 s antes, usando a folga da frase anterior (nunca encavala)
        if len(clip) / SR > nxt - at - 0.1:
            prev_end = real[-1]["end"] if real else 0.0
            at = max(at - 0.6, prev_end + 0.15, 0.0)
        window = nxt - at - 0.1
        factor = 1.0
        if len(clip) / SR > window:
            factor = min(a.max_speed, (len(clip) / SR) / window); clip = stretch(clip, factor)
        st = int(at * SR); en = min(len(track), st + len(clip)); track[st:en] += clip[: en - st]
        real.append({**seg, "at": round(at, 3), "end": round(at + len(clip) / SR, 3), "speed": round(factor, 3)})
        warn = "  ⚠ ainda passa da janela" if len(clip) / SR > window + .02 else ""
        print(f"  frase {i+1}: {len(clip)/SR:4.2f}s em {at:5.2f}s (janela {window:4.2f}s, x{factor:.2f})  {seg['text'][:46]}{warn}")
    track = track[: int(dur * SR)]
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    raw = out.with_suffix(".raw.wav"); sf.write(raw, track, SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(raw), "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", str(out.with_suffix(".wav"))], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(out.with_suffix(".wav")), "-b:a", "192k", str(out.with_suffix(".mp3"))], check=True)
    raw.unlink()
    meta = {"source": str(a.audio), "label": a.label, "vo": real}
    out.with_suffix(".json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    for bp in [a.brief] + a.also:
        b = json.loads(Path(bp).read_text(encoding="utf-8")); b["vo"] = real; b["voice"] = {"file": str(out.with_suffix(".wav")), "source": str(a.audio), "label": a.label}
        Path(bp).write_text(json.dumps(b, ensure_ascii=False, indent=2), encoding="utf-8"); print("✓ tempos reais em", bp)
    print("✓", out.with_suffix(".wav"), "·", out.with_suffix(".mp3"))


if __name__ == "__main__":
    main()
