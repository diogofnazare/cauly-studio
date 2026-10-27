#!/usr/bin/env python3
"""Cliques e whooshes (gerados por código) nos tempos que o template exporta em window.CLICKS / window.WHOOSH,
misturados à narração. Uso: python engine/tools/sfx_demo.py eventos.json --voice narracao.wav --out voz-sfx.wav"""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sfx import whoosh, SR  # noqa: E402

def click():
    n = int(0.05 * SR); t = np.arange(n) / SR
    x = np.random.default_rng(3).standard_normal(n) * np.exp(-t / 0.004) * 0.5 + np.sin(2 * np.pi * 2300 * t) * np.exp(-t / 0.008) * 0.35
    return x

p = argparse.ArgumentParser(); p.add_argument("events"); p.add_argument("--voice", required=True); p.add_argument("--out", required=True)
a = p.parse_args()
ev = json.load(open(a.events))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", a.voice, "-ac", "1", "-ar", str(SR), "/tmp/_v.wav"], check=True)
v, _ = sf.read("/tmp/_v.wav", dtype="float64")
n = max(len(v), int((ev["dur"] + 1) * SR)); out = np.zeros(n); out[:len(v)] += v
c, w = click() * 0.12, whoosh(0.5) * 0.09
for t in ev["clicks"]:
    i = int(t * SR); out[i:i + len(c)] += c[: max(0, n - i)]
for t in ev["whoosh"]:
    i = max(0, int((t - 0.2) * SR)); out[i:i + len(w)] += w[: max(0, n - i)]
sf.write(a.out, np.clip(out, -1, 1), SR)
print("✓", a.out)
