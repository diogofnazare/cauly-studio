#!/usr/bin/env bash
# Reels d1 em motion design próprio (templates/reels-motion, 03/11/2026): brief, sfx, trilha, render completo e 720p.
#   bash engine/tools/geradores/refazer_m.sh
set -e
cd "$(dirname "$0")/../../.."
export PLAYWRIGHT_BROWSERS_PATH=${PLAYWRIGHT_BROWSERS_PATH:-/opt/pw-browsers}
python engine/tools/geradores/briefs_m.py
r=d1; n=d1-o-que-ela-contou; m=assets/acervo/musica/pixabay/atlasaudio-ambient-576612.mp3  # 04/11: sem batida (Diego: 'batidão no início não combina com o caderno')
b=briefs/2026-11-03-$n-motion-reels.json; dur=$(python3 -c "import json;print(json.load(open('$b'))['duration'])")
python engine/tools/copy_lint.py $b
python engine/tools/area_segura.py $b --template templates/reels-motion
python engine/tools/layout_m.py $b
python engine/tools/sfx.py $b --voice assets/audio/$r/voz.wav --out assets/audio/$r/voz-sfx-m.wav
python engine/tools/trilha.py --music $m --key assets/audio/$r/voz.wav --bed assets/audio/$r/voz-sfx-m.wav --dur $dur --seg 0@0 --music-db -21 --release 500 --out assets/audio/$r/final-m.wav
mkdir -p out/m
python engine/render.py video templates/reels-motion --data $b --out out/m/$n-motion.mp4 --audio assets/audio/$r/final-m.wav
ffmpeg -loglevel error -y -i out/m/$n-motion.mp4 -vf scale=720:1280 -c:v libx264 -crf 26 -preset medium -c:a aac -b:a 128k -movflags +faststart out/m/$n-motion-720p.mp4
echo ALLDONE
