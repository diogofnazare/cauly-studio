#!/usr/bin/env python3
"""Monta a trilha de efeitos de um Reels a partir do bloco "sons" do brief e junta ao vídeo.

  python engine/tools/edicao/mix_sons.py briefs/X.json --sons <pasta dos mp3> --video out/X.mp4 --out out/X-sons.mp4
        [--musica <mp3> --musica-db -30] [--voz voz.wav]

Cada item de "sons": {t, f, g, d?, fade?}
  t     instante do impacto (s); o início em silêncio do arquivo é descontado para o som bater em t
  f     nome do arquivo sem .mp3 (só sons aprovados: acervo sfx/aprovados, procura nas subpastas)
  g     ganho em dB
  d     duração máxima (s), corta o arquivo (útil em digitação longa)
  fade  saída em fade (s)
Sem voz, os efeitos ficam no nível pensado para uma voz em -14 LUFS (não normaliza o conjunto).
Com --voz, o conjunto final é normalizado para -14 LUFS (padrao-uau.md, seção 6).
"""
import argparse, json, subprocess, sys
from pathlib import Path


def onset(arq):
    """Segundos de silêncio no começo do arquivo (para o golpe do som cair no instante pedido)."""
    r = subprocess.run(["ffmpeg", "-i", str(arq), "-af", "silencedetect=n=-45dB:d=0.02", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    ini = None
    for ln in r.splitlines():
        if "silence_start:" in ln and ini is None:
            if float(ln.split("silence_start:")[1].split()[0]) > 0.01: return 0.0
            ini = 0.0
        elif "silence_end:" in ln and ini == 0.0:
            return float(ln.split("silence_end:")[1].split()[0])
    return 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("brief"); ap.add_argument("--sons", required=True); ap.add_argument("--video", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--musica"); ap.add_argument("--musica-db", type=float, default=-30)
    ap.add_argument("--voz")
    a = ap.parse_args()
    B = json.load(open(a.brief)); dur = B["dur"]; S = B.get("sons", [])
    pasta = Path(a.sons); cache = {}
    ins, fil, lab = [], [], []
    for i, s in enumerate(S):
        achados = sorted(pasta.rglob(s["f"] + ".mp3"))
        if not achados: sys.exit(f"falta o som {s['f']}.mp3 em {pasta}")
        arq = achados[0]
        if s["f"] not in cache: cache[s["f"]] = onset(arq)
        ini = cache[s["f"]]
        ins += ["-i", str(arq)]
        d = s.get("d"); fade = s.get("fade", 0.08)
        tr = f"atrim=start={ini:.3f}" + (f":duration={d}" if d else "")
        ch = f"[{i}:a]{tr},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume={s['g']}dB"
        if d: ch += f",afade=t=out:st={max(d - fade, 0):.3f}:d={fade}"
        ms = max(int(round(s["t"] * 1000)), 0)
        ch += f",adelay={ms}|{ms}[s{i}]"; fil.append(ch); lab.append(f"[s{i}]")
    n = len(S)
    if a.musica:
        ins += ["-i", a.musica]
        fil.append(f"[{n}:a]atrim=0:{dur},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                   f"volume={a.musica_db}dB,afade=t=in:d=1.2,afade=t=out:st={dur - 2.5:.2f}:d=2.5[mus]"); lab.append("[mus]"); n += 1
    if a.voz:
        ins += ["-i", a.voz]; fil.append(f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo[voz]"); lab.append("[voz]"); n += 1
    fim = "loudnorm=I=-14:TP=-1:LRA=11" if a.voz else "alimiter=limit=0.89"
    fil.append(f"{''.join(lab)}amix=inputs={len(lab)}:normalize=0:dropout_transition=0,atrim=0:{dur},{fim}[mix]")
    wav = Path(a.out).with_suffix(".wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", ";".join(fil), "-map", "[mix]", "-ar", "48000", str(wav)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", a.video, "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", a.out], check=True)
    m = subprocess.run(["ffmpeg", "-i", str(wav), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    resumo = [l.strip() for l in m.splitlines() if l.strip().startswith(("I:", "Peak:"))]
    print("✓", a.out, "·", len(S), "efeitos", "·", " ".join(resumo[-2:]))


main()
