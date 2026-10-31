#!/usr/bin/env python3
"""
Monta uma narração a partir de vários takes gravados, escolhendo o melhor trecho de cada frase.

  python engine/tools/montar_narracao.py selecao.json --out assets/audio/X-narracao-editada.wav

selecao.json:
{
  "takes": {"A": "assets/audio/gravacoes/take-A.mp3", "B": "assets/audio/gravacoes/take-B.mp3"},
  "frases": [ {"take": "A", "start": 1.13, "end": 5.45, "gap": 0.45, "nota": "frase 1"}, ... ]
}
"gap" (opcional) = pausa depois da frase, em segundos; sem ele usa --gap (padrão 1 s, para importar_voz).
--master: voz final pronta para Reels (de-esser, compressão, -16 LUFS, pico -1,5 dB) + .mp3 ao lado.

Para cada frase: recorta o trecho, encurta pausas internas longas (> --max-pause) para --max-pause,
limpa o áudio (passa-alta 80 Hz, redução leve de ruído, compressão suave) e junta tudo com 1 s de silêncio
entre frases. Depois rode importar_voz.py no resultado para encaixar nas batidas do vídeo.
"""
import argparse, json, re, subprocess, tempfile
from pathlib import Path
import numpy as np
import soundfile as sf

SR = 48000


def decode(path, start, end, pre=0.06, post=0.12):
    with tempfile.TemporaryDirectory() as d:
        w = Path(d) / "a.wav"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{max(0, start - pre):.3f}", "-to", f"{end + post:.3f}", "-i", str(path),
                        "-ac", "1", "-ar", str(SR), "-af", "highpass=f=80,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120", str(w)], check=True)
        a, _ = sf.read(w, dtype="float32")
    return a


def squeeze_pauses(a, max_pause, thr_db=-38):
    """encurta silêncios internos mais longos que max_pause (mantém as bordas da fala)"""
    win = int(0.02 * SR); n = len(a) // win
    if n == 0:
        return a
    rms = np.sqrt(np.mean(a[: n * win].reshape(n, win) ** 2, axis=1) + 1e-12)
    quiet = 20 * np.log10(rms) < thr_db
    out, i = [], 0
    while i < n:
        j = i
        while j < n and quiet[j] == quiet[i]:
            j += 1
        seg = a[i * win: j * win]
        if quiet[i] and 0 < i and j < n and (j - i) * win > max_pause * SR:
            keep = int(max_pause * SR); fade = int(0.01 * SR)
            head, tail = seg[: keep // 2].copy(), seg[-keep // 2:].copy()
            head[-fade:] *= np.linspace(1, 0, fade); tail[:fade] *= np.linspace(0, 1, fade)
            seg = np.concatenate([head, tail])
        out.append(seg); i = j
    out.append(a[n * win:])
    return np.concatenate(out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("selecao"); p.add_argument("--out", required=True); p.add_argument("--max-pause", type=float, default=0.32)
    p.add_argument("--gap", type=float, default=1.0); p.add_argument("--lead", type=float, default=None)
    p.add_argument("--master", action="store_true"); p.add_argument("--tempo", type=float, default=1.0, help="acelera a fala sem mudar o tom (ex.: 1.06)")
    # margem antes/depois de cada corte. Com frases cortadas em sequência no mesmo take, use 0 e corte nos silêncios:
    # margem > 0 repete o começo da frase seguinte no fim da anterior (o áudio "repica").
    p.add_argument("--pre", type=float, default=0.06); p.add_argument("--post", type=float, default=0.12)
    a = p.parse_args()
    sel = json.loads(Path(a.selecao).read_text(encoding="utf-8"))
    sil = lambda t: np.zeros(int(t * SR), dtype=np.float32)
    parts = [sil(a.gap if a.lead is None else a.lead)]
    fade = int(0.012 * SR); marks = []
    for k, f in enumerate(sel["frases"]):
        clip = squeeze_pauses(decode(sel["takes"][f["take"]], f["start"], f["end"], a.pre, a.post), a.max_pause)
        clip[:fade] *= np.linspace(0, 1, fade); clip[-fade:] *= np.linspace(1, 0, fade)
        t0 = sum(len(x) for x in parts) / SR
        marks.append({"at": round((t0 + a.pre) / a.tempo, 3), "end": round((t0 + len(clip) / SR - a.post) / a.tempo, 3), "text": f.get("nota", "")})
        parts += [clip, sil(f.get("gap", a.gap))]
        print(f"  frase {k+1}: take {f['take']} {f['start']:.2f}-{f['end']:.2f}s → {len(clip)/SR:.2f}s  {f.get('nota','')}")
    out = np.concatenate(parts)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); sf.write(a.out, out, SR)
    if a.master:
        raw = Path(a.out).with_suffix(".raw.wav"); Path(a.out).rename(raw)
        chain = ((f"atempo={a.tempo}," if a.tempo != 1.0 else "") + "highpass=f=80,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=4000:t=q:w=1.5:g=1.5,deesser=i=0.35,"
                 "acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(raw), "-af", chain, "-ar", str(SR), a.out], check=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", a.out, "-b:a", "192k", str(Path(a.out).with_suffix(".mp3"))], check=True)
        raw.unlink()
    Path(a.out).with_suffix(".frases.json").write_text(json.dumps({"duration": round(len(out) / SR / a.tempo, 3), "vo": marks}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("✓", a.out, f"{len(out)/SR/a.tempo:.1f}s  (+ .frases.json com o tempo de cada frase)")


if __name__ == "__main__":
    main()
