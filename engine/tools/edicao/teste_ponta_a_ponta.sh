#!/usr/bin/env bash
# Teste ponta a ponta do kit de edição (11/11/2026). Voz bruta de 40 s → Reels de ~16 s com callouts.
#   ./engine/tools/edicao/teste_ponta_a_ponta.sh            (tudo)
#   ETAPA=storyboard ./engine/tools/edicao/teste_ponta_a_ponta.sh   (para no storyboard, antes do render)
set -e
cd "$(dirname "$0")/../../.."
export PLAYWRIGHT_BROWSERS_PATH=${PLAYWRIGHT_BROWSERS_PATH:-/opt/pw-browsers}
S=engine/tools/edicao; T=out/kit/trabalho; r=kit-teste; b=briefs/reels-broll/2026-11-11-kit-teste-broll.json
mkdir -p $T
cp assets/audio/gravacoes/take-A-224327.mp3 $T/bruto.mp3                   # 1. voz bruta (take antigo, 40 s)
python3 $S/whisper.py $T/bruto.mp3                                         # 2. Whisper: texto + palavras + srt
python3 $S/cortes.py cortar $T/bruto.mp3 $T/trecho.wav --manter "0-16.9"   # 3. FFmpeg: só o trecho da dor
python3 $S/cortes.py silencios $T/trecho.wav $T/limpo.wav --min 0.3        #    e sem pausas longas
python3 $S/whisper.py $T/limpo.wav --out $T/limpo-conferido --para-broll assets/audio/$r   # 4. confere e entrega ao gerador
python3 -c "import json,sys; a=json.load(open('$T/limpo-conferido.palavras.json'))['texto']; b=json.load(open('$T/limpo.palavras.json'))['texto']; print('✓ corte limpo: a voz cortada, transcrita de novo, dá o mesmo texto' if a==b else sys.exit('✗ o corte comeu palavra:\\n '+a+'\\n '+b))"
python3 engine/tools/geradores/briefs_kit.py                               # 5. brief com callouts do HyperFrames
python3 engine/tools/area_segura.py $b --template templates/reels-broll --every 0.5
python3 $S/storyboard.py $b --palavras assets/audio/$r/voz.palavras.json --titulo "Teste do kit de edição"   # 6. storyboard
[ "$ETAPA" = "storyboard" ] && exit 0
dur=$(python3 -c "import json;print(json.load(open('$b'))['duration'])")   # 7. som, trilha, render, callouts, 720p
python3 engine/tools/sfx.py $b --voice assets/audio/$r/voz.wav --out assets/audio/$r/voz-sfx-b.wav
python3 engine/tools/trilha.py --music assets/acervo/musica/pixabay/kulakovka-hopeful-614905.mp3 --key assets/audio/$r/voz.wav \
  --bed assets/audio/$r/voz-sfx-b.wav --dur $dur --seg 0@0 --music-db -12 --ratio 1.8 --release 500 --out assets/audio/$r/final-b.wav
python3 engine/render.py video templates/reels-broll --data $b --out out/kit/sem-callout.mp4 --audio assets/audio/$r/final-b.wav
python3 $S/hf.py aplicar $b out/kit/sem-callout.mp4 --out out/kit/kit-teste.mp4
python3 $S/cortes.py leve out/kit/kit-teste.mp4
python3 engine/render.py sheet templates/reels-broll --data $b --out out/kit/kit-teste-sheet.png --every 1
echo "✓ out/kit/kit-teste.mp4 · out/kit/kit-teste-720p.mp4"
