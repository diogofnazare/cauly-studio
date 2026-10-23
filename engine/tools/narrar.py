#!/usr/bin/env python3
"""
Gera a narração de um vídeo com voz sintética GRATUITA e local (Kokoro, Apache-2.0), encaixada nas batidas.

  python engine/tools/narrar.py briefs/X.json --voice pf_dora --out assets/audio/X-voz
      [--speed 0.92] [--also briefs/Y.json] [--pron "Cauly=Cáuli"]

O que faz:
1. Lê "vo" do brief (frases com "at"/"end" = janela planejada de cada frase).
2. Gera cada frase separadamente, corta silêncio das pontas e encaixa no "at" planejado.
   Se a frase não cabe na janela, acelera só aquela frase (até 1,18x) — as batidas visuais não mudam.
3. Grava <out>.wav (master), <out>.mp3 e <out>.json (o mesmo "vo" com os tempos REAIS de cada frase).
4. Atualiza "vo" e "voice" no brief (e nos --also), para legendas e cortes seguirem a voz real.

Vozes pt-BR do Kokoro: pf_dora (feminina), pm_alex e pm_santa (masculinas).
Modelos: ~/tts-models ou $KOKORO_DIR (kokoro-v1.0.int8.onnx + voices-v1.0.bin, do GitHub thewh1teagle/kokoro-onnx).
Pronúncia: --pron troca palavras só no áudio (o texto da legenda continua "Cauly").
"""
import argparse, json, os, re, subprocess
from pathlib import Path
import numpy as np
import soundfile as sf

MODEL_DIRS = [os.environ.get("KOKORO_DIR", ""), str(Path.home() / "tts-models"), "/home/claude/tts-models"]


def load_kokoro():
    from kokoro_onnx import Kokoro
    for d in MODEL_DIRS:
        m, v = Path(d) / "kokoro-v1.0.int8.onnx", Path(d) / "voices-v1.0.bin"
        if d and m.exists() and v.exists():
            return Kokoro(str(m), str(v))
    raise SystemExit("Modelos do Kokoro não encontrados. Baixe kokoro-v1.0.int8.onnx e voices-v1.0.bin em ~/tts-models")


def trim(a, sr, thr=0.01, pad=0.04):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a
    s, e = max(0, idx[0] - int(pad * sr)), min(len(a), idx[-1] + int(pad * sr))
    return a[s:e]


def say(k, text, voice, speed, pron):
    for src, dst in pron:
        text = re.sub(rf"\b{re.escape(src)}\b", dst, text)
    a, sr = k.create(text, voice=voice, speed=speed, lang="pt-br")
    return trim(np.asarray(a, dtype=np.float32), sr), sr


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("brief"); p.add_argument("--voice", default="pf_dora"); p.add_argument("--speed", type=float, default=0.92)
    p.add_argument("--out", required=True); p.add_argument("--also", action="append", default=[])
    p.add_argument("--pron", action="append", default=["Cauly=Cáuli"]); p.add_argument("--duration", type=float)
    a = p.parse_args()
    pron = [tuple(x.split("=", 1)) for x in a.pron]
    brief = json.loads(Path(a.brief).read_text(encoding="utf-8"))
    vo = brief["vo"]; dur = a.duration or brief.get("duration", 30)
    k = load_kokoro(); sr = 24000
    track = np.zeros(int((dur + 1) * sr), dtype=np.float32)
    real = []
    for i, seg in enumerate(vo):
        window = (vo[i + 1]["at"] if i + 1 < len(vo) else dur) - seg["at"] - 0.12
        speed = a.speed
        clip, sr = say(k, seg["text"], a.voice, speed, pron)
        while len(clip) / sr > window and speed < 1.18:
            speed = round(speed + 0.04, 2); clip, sr = say(k, seg["text"], a.voice, speed, pron)
        s = int(seg["at"] * sr); e = min(len(track), s + len(clip))
        track[s:e] += clip[: e - s]
        real.append({**seg, "end": round(seg["at"] + len(clip) / sr, 3), "speed": speed})
        flag = "  ⚠ não coube, foi cortado" if len(clip) / sr > window else ""
        print(f"  {seg['at']:5.2f}s  {len(clip)/sr:4.2f}s  (janela {window:4.2f}s, vel {speed})  {seg['text'][:50]}{flag}")
    track = track[: int(dur * sr)]
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    raw = out.with_suffix(".raw.wav"); sf.write(raw, track, sr)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(raw), "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", str(out.with_suffix(".wav"))], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(out.with_suffix(".wav")), "-b:a", "192k", str(out.with_suffix(".mp3"))], check=True)
    raw.unlink()
    meta = {"engine": "kokoro-v1.0 (Apache-2.0, local)", "voice": a.voice, "speed": a.speed, "pron": a.pron, "vo": real}
    out.with_suffix(".json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    for bp in [a.brief] + a.also:
        b = json.loads(Path(bp).read_text(encoding="utf-8")); b["vo"] = real; b["voice"] = {"file": str(out.with_suffix(".wav")), **{k2: meta[k2] for k2 in ("engine", "voice", "speed")}}
        Path(bp).write_text(json.dumps(b, ensure_ascii=False, indent=2), encoding="utf-8"); print("✓ tempos reais em", bp)
    print("✓", out.with_suffix(".wav"), "·", out.with_suffix(".mp3"))


if __name__ == "__main__":
    main()
