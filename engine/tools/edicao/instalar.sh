#!/usr/bin/env bash
# Kit de edição (11/11/2026): FFmpeg, Whisper, yt-dlp e HyperFrames no servidor. Idempotente: só faz o que falta.
#   ./engine/tools/edicao/instalar.sh        (ou ./setup.sh --edicao)
# Modelos (~1,1 GB) vão para ~/tts-models, vindos dos releases do sherpa-onnx no GitHub (a nuvem não alcança o HuggingFace).
set -e
cd "$(dirname "$0")/../../.."
MOD="${CAULY_MODELOS:-$HOME/tts-models}"; mkdir -p "$MOD"
REL=https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models

command -v ffmpeg >/dev/null || { (apt-get install -y -qq ffmpeg || sudo apt-get install -y -qq ffmpeg) >/dev/null 2>&1 || { echo "Instale o ffmpeg"; exit 1; }; }
echo "✓ ffmpeg $(ffmpeg -version | head -1 | cut -d' ' -f3)"

pip_i() { python3 -m pip install -q "$@" 2>/dev/null || python3 -m pip install -q --break-system-packages "$@"; }
python3 -c "import yt_dlp, sherpa_onnx, soundfile, librosa, scipy" 2>/dev/null || pip_i -U yt-dlp sherpa-onnx soundfile librosa scipy
echo "✓ yt-dlp $(python3 -c 'import yt_dlp.version as v;print(v.__version__)') · sherpa-onnx $(python3 -c 'import sherpa_onnx;print(sherpa_onnx.__version__)')"

baixa() { [ -f "$MOD/$1/$2" ] || { echo "… baixando $1"; curl -sSL "$REL/$1.tar.bz2" | tar xj -C "$MOD"; }; echo "✓ $1"; }
baixa sherpa-onnx-whisper-turbo turbo-encoder.int8.onnx                 # texto (Whisper large-v3-turbo, pt-BR)
baixa sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8 encoder.int8.onnx      # tempo de cada palavra

if [ ! -x engine/hyperframes/node_modules/.bin/hyperframes ]; then
  (cd engine/hyperframes && npm install --no-fund --no-audit --silent)
fi
HYPERFRAMES_SKIP_SKILLS=1 engine/hyperframes/node_modules/.bin/hyperframes telemetry disable >/dev/null 2>&1 || true
echo "✓ HyperFrames $(node -p "require('./engine/hyperframes/node_modules/hyperframes/package.json').version")"
echo "Kit de edição pronto. Guia: docs/kit-edicao.md"
