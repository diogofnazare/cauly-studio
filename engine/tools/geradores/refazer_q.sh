#!/usr/bin/env bash
# Variação "quadro" dos Reels d1/d2 (templates/reels-quadro): briefs, sfx, trilha, render completo e 720p.
#   bash engine/tools/geradores/refazer_q.sh d1 d2
set -e
cd "$(dirname "$0")/../../.."
export PLAYWRIGHT_BROWSERS_PATH=${PLAYWRIGHT_BROWSERS_PATH:-/opt/pw-browsers}
python engine/tools/geradores/briefs_q.py "$@"
for r in "$@"; do
  case $r in d1) n=d1-o-que-ela-contou; m=assets/acervo/musica/pixabay/kulakovka-cinematic-tension-620587.mp3;;
             d2) n=d2-um-plano-so; m=assets/acervo/musica/pixabay/prettyjohn1-cinematic-percussion-491630.mp3;; esac
  b=briefs/2026-11-02-$n-quadro-reels.json; dur=$(python3 -c "import json;print(json.load(open('$b'))['duration'])")
  python engine/tools/copy_lint.py $b
  python engine/tools/sfx.py $b --voice assets/audio/$r/voz.wav --out assets/audio/$r/voz-sfx-q.wav
  python engine/tools/trilha.py --music $m --key assets/audio/$r/voz.wav --bed assets/audio/$r/voz-sfx-q.wav --dur $dur --seg 0@0 --music-db -16 --release 500 --out assets/audio/$r/final-q.wav
  mkdir -p out/q
  python engine/render.py video templates/reels-quadro --data $b --out out/q/$n-quadro.mp4 --audio assets/audio/$r/final-q.wav
  ffmpeg -loglevel error -y -i out/q/$n-quadro.mp4 -vf scale=720:1280 -c:v libx264 -crf 26 -preset medium -c:a aac -b:a 128k -movflags +faststart out/q/$n-quadro-720p.mp4
done
echo ALLDONE
