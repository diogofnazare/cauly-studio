#!/usr/bin/env bash
# Reels com b-roll (templates/reels-broll, 07/11/2026): brief, checagens, sfx, trilha, render completo e 720p.
set -e
cd "$(dirname "$0")/../../.."
export PLAYWRIGHT_BROWSERS_PATH=${PLAYWRIGHT_BROWSERS_PATH:-/opt/pw-browsers}
python engine/tools/geradores/briefs_b.py ${SO:-r1 r2}
m=assets/acervo/musica/pixabay/kulakovka-hopeful-614905.mp3  # Esperançosa (escolha do Diego, 07/11)
mkdir -p out/b
for x in "r1 2026-11-07-antes-ou-depois-do-cafe-broll" "r2 2026-11-07-o-plano-dela-tem-leite-broll" "r3 2026-11-07-dez-anos-broll" "r4 2026-11-07-a-frase-da-porta-broll" "r5 2026-11-07-o-plano-da-carla-broll" "r6 2026-11-07-outra-paciente-no-plano-broll" "r7 2026-11-08-tres-linhas-broll"; do
  set -- $x; r=$1; n=$2; [ -n "$SO" ] && [ "$SO" != "$r" ] && continue; b=briefs/reels-broll/$n.json
  dur=$(python3 -c "import json;print(json.load(open('$b'))['duration'])")
  python engine/tools/legenda.py checar $b
  python engine/tools/area_segura.py $b --template templates/reels-broll --every 0.5
  python engine/tools/sfx.py $b --voice assets/audio/$r/voz.wav --out assets/audio/$r/voz-sfx-b.wav
  python engine/tools/trilha.py --music $m --key assets/audio/$r/voz.wav --bed assets/audio/$r/voz-sfx-b.wav --dur $dur --seg 0@0 --music-db -12 --ratio 1.8 --release 500 --out assets/audio/$r/final-b.wav
  python engine/render.py video templates/reels-broll --data $b --out out/b/$n.mp4 --audio assets/audio/$r/final-b.wav
  ffmpeg -loglevel error -y -i out/b/$n.mp4 -vf scale=720:1280 -c:v libx264 -crf 26 -preset medium -c:a aac -b:a 128k -movflags +faststart out/b/$n-720p.mp4
done
echo ALLDONE
