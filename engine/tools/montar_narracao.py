#!/usr/bin/env python3
"""
Monta uma narração a partir de vários takes gravados, escolhendo o melhor trecho de cada frase.

  python engine/tools/montar_narracao.py selecao.json --out assets/audio/X-narracao-editada.wav

selecao.json:
{
  "takes": {"A": "assets/audio/gravacoes/take-A.mp3", "B": "assets/audio/gravacoes/take-B.mp3"},
  "frases": [ {"take": "A", "start": 1.13, "end": 5.45, "nota": "frase 1"}, ... ]   # uma entrada por frase de "vo"
}

Para cada frase: recorta o trecho, encurta pausas internas longas (> --max-pause) para --max-pause,
limpa o áudio (passa-alta 80 Hz, redução leve de ruído, compressão suave) e junta tudo com 1 s de silêncio
entre frases. Depois rode importar_voz.py no resultado para encaixar nas batidas do vídeo.
"""
import argparse, json, re, subprocess, tempfile
from pathlib import Path
import numpy as np
import soundfile as sf

SR = 48000


def decode(path, start, end):
    with tempfile.TemporaryDirectory() as d:
        w = Path(d) / "a.wav"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{max(0, start - 0.06):.3f}", "-to", f"{end + 0.12:.3f}", "-i", str(path),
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
    a = p.parse_args()
    sel = json.loads(Path(a.selecao).read_text(encoding="utf-8"))
    gap = np.zeros(int(1.0 * SR), dtype=np.float32); parts = [gap]
    for k, f in enumerate(sel["frases"]):
        clip = squeeze_pauses(decode(sel["takes"][f["take"]], f["start"], f["end"]), a.max_pause)
        parts += [clip, gap]
        print(f"  frase {k+1}: take {f['take']} {f['start']:.2f}-{f['end']:.2f}s → {len(clip)/SR:.2f}s  {f.get('nota','')}")
    out = np.concatenate(parts)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); sf.write(a.out, out, SR)
    print("✓", a.out, f"{len(out)/SR:.1f}s")


if __name__ == "__main__":
    main()
