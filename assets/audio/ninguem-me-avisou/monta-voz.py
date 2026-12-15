# monta a voz do Reels "Ninguém me avisou": take B da Carla, atempo 1,1, pausas apertadas, cauda curta
import subprocess, numpy as np, soundfile as sf
SR = 48000
def load(p, tempo):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", p, "-ac", "1", "-ar", str(SR), "-af", f"highpass=f=70,atempo={tempo}", "/tmp/_x.wav"], check=True)
    a, _ = sf.read("/tmp/_x.wav", dtype="float32"); return a
def squeeze(a, maxp, thr=-38):
    win = int(.02 * SR); n = len(a) // win; rms = np.sqrt(np.mean(a[:n * win].reshape(n, win) ** 2, 1) + 1e-12); q = 20 * np.log10(rms) < thr
    out = []; i = 0
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        seg = a[i * win:j * win]
        if q[i] and i > 0 and j < n and len(seg) > maxp * SR: k = int(maxp * SR); seg = np.concatenate([seg[:k // 2], seg[-k // 2:]])
        out.append(seg); i = j
    out.append(a[n * win:]); return np.concatenate(out)
v = squeeze(load("carla-B.mp3", 1.1), 0.30)
v = np.concatenate([v, np.zeros(int(.5 * SR), dtype="float32")])
sf.write("voz-bruta.wav", v, SR); print(len(v) / SR)
