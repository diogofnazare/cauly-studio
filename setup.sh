#!/usr/bin/env bash
# Instala o necessário para renderizar. Requer Python 3.10+ e ffmpeg.
set -e
command -v ffmpeg >/dev/null || { echo "Instale o ffmpeg (mac: brew install ffmpeg · windows: winget install ffmpeg)"; exit 1; }
python3 -m pip install -r requirements.txt
python3 -m playwright install chromium
echo "✓ Pronto. Teste: python3 engine/render.py still templates/post-estatico --out out/teste.png"
