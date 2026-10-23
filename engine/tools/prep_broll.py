#!/usr/bin/env python3
"""
Prepara clipes de b-roll para o render.

O Chromium do render não decodifica H.264 (.mp4 comum), então convertemos para .webm (VP9),
já no formato vertical 1080×1920, sem áudio e com keyframes frequentes (seek exato).

  python engine/tools/prep_broll.py assets/broll/*.mp4
  → assets/broll/<nome>.webm   (use esse caminho no brief: { "kind": "video", "src": "assets/broll/<nome>.webm", "from": 2.0 })

Fontes livres de b-roll (sem atribuição obrigatória): Pexels, Pixabay, Mixkit Free, Coverr.
Evite rostos reconhecíveis de pacientes; prefira mãos, comida, consultório, telas.
"""
import subprocess, sys
from pathlib import Path

for src in sys.argv[1:]:
    src = Path(src); out = src.with_suffix(".webm")
    vf = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-an", "-vf", vf, "-c:v", "libvpx-vp9",
                    "-b:v", "0", "-crf", "30", "-g", "15", "-row-mt", "1", "-deadline", "good", str(out)], check=True)
    print("✓", out)
