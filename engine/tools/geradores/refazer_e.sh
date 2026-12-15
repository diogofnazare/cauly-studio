#!/usr/bin/env bash
# Direção editorial dos Reels d1/d2 (templates/reels-editorial, 02/11/2026 22:56): briefs, sfx, trilha, render completo e 720p.
#   bash engine/tools/geradores/refazer_e.sh d1 d2
set -e
cd "$(dirname "$0")/../../.."
export PLAYWRIGHT_BROWSERS_PATH=${PLAYWRIGHT_BROWSERS_PATH:-/opt/pw-browsers}
python engine/tools/geradores/briefs_e.py "$@"
for r in "$@"; do
  case $r in d1) n=d1-o-que-ela-contou; m=assets/acervo/musica/cc0-aeris/quiet-room.mp3;;
             d2) n=d2-um-plano-so; m=assets/acervo/musica/cc0-aeris/old-photos-outlands.mp3;; esac
  b=briefs/2026-11-02-$n-editorial-reels.json; dur=$(python3 -c "import json;print(json.load(open('$b'))['duration'])")
  python engine/tools/copy_lint.py $b
  python engine/tools/sfx.py $b --voice assets/audio/$r/voz.wav --out assets/audio/$r/voz-sfx-e.wav
  python engine/tools/trilha.py --music $m --key assets/audio/$r/voz.wav --bed assets/audio/$r/voz-sfx-e.wav --dur $dur --seg 0@0 --music-db -19 --release 500 --out assets/audio/$r/final-e.wav
  mkdir -p out/e
  python engine/render.py video templates/reels-editorial --data $b --out out/e/$n-editorial.mp4 --audio assets/audio/$r/final-e.wav
  ffmpeg -loglevel error -y -i out/e/$n-editorial.mp4 -vf scale=720:1280 -c:v libx264 -crf 26 -preset medium -c:a aac -b:a 128k -movflags +faststart out/e/$n-editorial-720p.mp4
done
echo ALLDONE
