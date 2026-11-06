#!/usr/bin/env bash
# Reels de história (templates/reels-historia, 06/11/2026): briefs, sfx, trilha, render completo e 720p.
set -e
cd "$(dirname "$0")/../../.."
export PLAYWRIGHT_BROWSERS_PATH=${PLAYWRIGHT_BROWSERS_PATH:-/opt/pw-browsers}
python engine/tools/geradores/briefs_h.py
m=assets/acervo/musica/pixabay/atlasaudio-ambient-576612.mp3
mkdir -p out/h
for x in "r1 2026-11-09-antes-ou-depois-do-cafe-historia" "r2 2026-11-12-trocar-o-arroz-historia"; do
  set -- $x; r=$1; n=$2; b=briefs/reels-historia/$n.json
  dur=$(python3 -c "import json;print(json.load(open('$b'))['duration'])")
  python engine/tools/copy_lint.py $b; python engine/tools/legenda.py checar $b
  python engine/tools/area_segura.py $b --template templates/reels-historia
  python engine/tools/sfx.py $b --voice assets/audio/$r/voz.wav --out assets/audio/$r/voz-sfx-h.wav
  python engine/tools/trilha.py --music $m --key assets/audio/$r/voz.wav --bed assets/audio/$r/voz-sfx-h.wav --dur $dur --seg 0@0 --music-db -21 --release 500 --out assets/audio/$r/final-h.wav
  python engine/render.py video templates/reels-historia --data $b --out out/h/$n.mp4 --audio assets/audio/$r/final-h.wav
  ffmpeg -loglevel error -y -i out/h/$n.mp4 -vf scale=720:1280 -c:v libx264 -crf 26 -preset medium -c:a aac -b:a 128k -movflags +faststart out/h/$n-720p.mp4
done
echo ALLDONE
