#!/usr/bin/env python3
"""Sons de edição gerados por código (sem banco de sons de terceiros) a partir de um brief do reels-dinamico.

  python engine/tools/sfx.py briefs/X.json --voice assets/audio/X-voz.wav --out assets/audio/X-mix.wav

Eventos lidos do brief: transição whip/zoom → whoosh; flash → whoosh curto; shake → impacto grave;
pops da cena "caos" → pop; tmerge da cena "ordem" → subida + impacto; luz da cena "clareia" → subida + explosão. SFX ficam ~18 dB abaixo da voz.
"""
import argparse, json, subprocess
import numpy as np, soundfile as sf

SR = 48000
rng = np.random.default_rng(7)

def env(n, a=0.01, r=0.2):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * np.exp(-t / r); return e

def whoosh(d=0.45, lo=300, hi=4000):
    n = int(d * SR); x = rng.standard_normal(n)
    # varredura de banda: filtro de 1 polo com corte subindo e descendo
    out = np.zeros(n); y = 0.0
    for i in range(n):
        p = i / n; f = lo + (hi - lo) * np.sin(np.pi * p); a = 1 - np.exp(-2 * np.pi * f / SR)
        y += a * (x[i] - y); out[i] = y
    return out * np.sin(np.pi * np.arange(n) / n) ** 2 * 0.9

def thump(d=0.7):
    n = int(d * SR); t = np.arange(n) / SR
    f = 70 * np.exp(-t * 6) + 38
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6.5)
    click = rng.standard_normal(n) * np.exp(-t * 90) * 0.25
    return (s + click) * 1.0

def pop(d=0.12):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (900 - 2500 * t) * t) * np.exp(-t * 40) * 0.6

def riser(d=0.9):
    n = int(d * SR); x = rng.standard_normal(n); t = np.arange(n) / SR
    out = np.zeros(n); y = 0.0
    for i in range(n):
        f = 200 + 5000 * (i / n) ** 2; a = 1 - np.exp(-2 * np.pi * f / SR); y += a * (x[i] - y); out[i] = y
    return out * (t / d) ** 2 * 0.7

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("brief"); ap.add_argument("--voice", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--gain", type=float, default=0.16)
    a = ap.parse_args()
    B = json.load(open(a.brief, encoding="utf-8")); dur = B["duration"]
    track = np.zeros(int((dur + 1) * SR))
    def put(sig, t, g=1.0):
        i = int(t * SR); j = min(len(track), i + len(sig)); track[i:j] += sig[: j - i] * g
    for s in B["segments"]:
        tin = s.get("in")
        if tin in ("whip", "zoom"): put(whoosh(0.42 if tin == "whip" else 0.6), max(0, s["at"] - 0.22), 0.9 if tin == "whip" else 0.6)
        if tin == "flash": put(whoosh(0.3, 800, 6000), max(0, s["at"] - 0.15), 0.6)
        for k in s.get("shake", []): put(thump(), k, 1.0)
        for k in s.get("pops", []): put(pop(), k, 0.8)
        if s.get("kind") == "ordem": put(riser(), s["tmerge"] - 0.9, 0.7)
        if s.get("kind") in ("crowd", "arena") and s.get("tleaf"): put(riser(0.6), s["tleaf"] - 0.6, 0.5)
        if s.get("kind") == "clareia":  # explosão de luz: subida até o instante, estrondo grave e estouro de ruído
            put(riser(1.2), s["tlight"] - 1.2, 0.8); put(thump(1.4), s["tlight"], 1.3); put(whoosh(0.9, 200, 7000), s["tlight"] - 0.05, 1.0)
    track = track / max(1e-9, np.abs(track).max()) * a.gain
    v, sr = sf.read(a.voice, dtype="float64")
    if v.ndim > 1: v = v.mean(axis=1)
    n = max(len(v), len(track)); mix = np.zeros(n); mix[: len(v)] += v; mix[: len(track)] += track
    sf.write(a.out + ".tmp.wav", mix, SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", a.out + ".tmp.wav", "-af", "alimiter=limit=0.89", a.out], check=True)
    import os; os.remove(a.out + ".tmp.wav"); print("✓", a.out)

if __name__ == "__main__":
    main()
