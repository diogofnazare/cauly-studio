"""Importa um take inteiro (ElevenLabs ou gravação) dos Reels d1/d2 e corta nas frases do roteiro.

  python engine/tools/geradores/voz_eleven_d.py d1 assets/audio/d1/takeA.mp3 [--rotulo "ElevenLabs · Carla"] [--tempo 1.0]

Acha os silêncios do take e escolhe, para cada fronteira de frase, o silêncio mais perto da posição esperada
(proporcional ao número de letras). Remonta com os respiros do roteiro (roteiros_d.py), trata (passa-alta 70 Hz,
loudnorm -16 LUFS) e grava assets/audio/<r>/voz.wav + voz.frases.json. Depois: briefs_d.py, sfx.py, trilha.py, render.
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, str(Path(__file__).parent)); from roteiros_d import R

ap = argparse.ArgumentParser(); ap.add_argument("r"); ap.add_argument("take"); ap.add_argument("--rotulo", default="ElevenLabs")
ap.add_argument("--tempo", type=float, default=1.0)
ap.add_argument("--min", type=float, default=.15, help="silêncio mínimo entre frases, em s")
ap.add_argument("--forca", action="append", default=[], help="N=SEG: a fronteira depois da frase N fica no silêncio mais perto de SEG (s do take)")
a = ap.parse_args(); FORCA = {int(x.split("=")[0]): float(x.split("=")[1]) for x in a.forca}
SR = 48000; tmp = Path(tempfile.mkdtemp())
af = f"highpass=f=70,atempo={a.tempo}" if a.tempo != 1 else "highpass=f=70"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", a.take, "-ac", "1", "-ar", str(SR), "-af", af, str(tmp / "t.wav")], check=True)
y, _ = sf.read(tmp / "t.wav", dtype="float32")
hop = SR // 100; n = len(y) // hop
e = np.array([np.sqrt(np.mean(y[i * hop:(i + 1) * hop] ** 2)) for i in range(n)]); thr = e.max() * 0.03; sil = e < thr
# silêncios de pelo menos 0,15 s: (início, fim) em segundos
runs, k = [], 0
while k < n:
    if sil[k]:
        m = k
        while m < n and sil[m]: m += 1
        if m - k >= round(a.min * 100): runs.append((k / 100, m / 100))
        k = m
    else: k += 1
sp = np.where(~sil)[0]; s0, s1 = sp[0] / 100, (sp[-1] + 1) / 100
inner = [r for r in runs if r[0] > s0 and r[1] < s1]
txt = [t for t, g in R[a.r][1]]; L = np.cumsum([len(t) for t in txt]); tot = L[-1]
cuts, used = [], set()
for b in range(len(txt) - 1):
    exp = FORCA.get(b + 1, s0 + (s1 - s0) * L[b] / tot)
    cand = [(abs((r[0] + r[1]) / 2 - exp) - .4 * min(1, (r[1] - r[0])), i) for i, r in enumerate(inner) if i not in used and (not cuts or r[0] > cuts[-1][1])]
    if not cand: raise SystemExit(f"faltou silêncio para a fronteira {b + 1}")
    _, i = min(cand); used.add(i); cuts.append(inner[i])
bounds = [s0] + [c for r in cuts for c in r] + [s1]
out, vo, t = [np.zeros(int(.12 * SR), np.float32)], [], .12
for i, (tx, gap) in enumerate(R[a.r][1]):
    st, en = bounds[2 * i], bounds[2 * i + 1]
    seg = y[max(0, int((st - .03) * SR)): int((en + .05) * SR)]
    fade = int(.01 * SR); seg = seg.copy(); seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    vo.append({"at": round(t, 3), "end": round(t + len(seg) / SR, 3), "text": tx}); out += [seg, np.zeros(int(gap * SR), np.float32)]; t += len(seg) / SR + gap
    print(f"{i + 1:2d} {st:6.2f}-{en:6.2f}  {tx}")
sf.write(tmp / "m.wav", np.concatenate(out), SR)
d = Path(f"assets/audio/{a.r}"); d.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp / "m.wav"), "-af", "loudnorm=I=-16:TP=-1.5:LRA=7", "-ar", str(SR), str(d / "voz.wav")], check=True)
json.dump({"voz": a.rotulo, "vo": vo}, open(d / "voz.frases.json", "w"), ensure_ascii=False, indent=1)
print(a.r, round(t, 2), "s ->", d / "voz.wav")
