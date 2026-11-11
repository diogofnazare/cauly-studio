#!/usr/bin/env bash
# Prepara o ambiente para renderizar (nuvem ou local). Requer Python 3.10+, git e ffmpeg.
# Pode rodar quantas vezes quiser: só faz o que falta.
set -e
cd "$(dirname "$0")"
STUDIO="$(pwd)"
ACERVO="${CAULY_ACERVO:-$(dirname "$STUDIO")/cauly-acervo}"
[ -z "$PLAYWRIGHT_BROWSERS_PATH" ] && [ -d /opt/pw-browsers ] && export PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers  # nuvem

command -v ffmpeg >/dev/null || { echo "Instale o ffmpeg (mac: brew install ffmpeg · windows: winget install ffmpeg)"; exit 1; }

# 1. Dependências Python (ambientes "externally managed", como a nuvem, pedem --break-system-packages)
python3 -m pip install -q -r requirements.txt 2>/dev/null \
  || python3 -m pip install -q --break-system-packages -r requirements.txt

# 2. Chromium do Playwright (na nuvem já vem instalado; aqui só baixa se faltar)
if python3 -c "from playwright.sync_api import sync_playwright as s; p=s().start(); import os,sys; ok=os.path.exists(p.chromium.executable_path); p.stop(); sys.exit(0 if ok else 1)" 2>/dev/null; then
  echo "✓ Chromium já disponível"
else
  python3 -m playwright install chromium || echo "! Chromium do Playwright não instalou (na nuvem, use PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers)"
fi

# 3. Acervo de mídia ao lado do estúdio
if [ ! -d "$ACERVO/.git" ]; then
  GIT_TERMINAL_PROMPT=0 git clone -q --depth 1 https://github.com/diogofnazare/cauly-acervo "$ACERVO" \
    || echo "! Não consegui clonar o acervo em $ACERVO (sem acesso ao repo?). Renders com foto vão sair sem imagem."
fi

# 4. Atalhos locais (ignorados pelo git): assets/acervo e as fotos do Pexels que os briefs citam
if [ -d "$ACERVO" ]; then
  ln -sfn "$ACERVO" assets/acervo
  if [ -d "$ACERVO/foto/pexels" ] && [ ! -d assets/fotos/pexels -o -L assets/fotos/pexels ]; then
    ln -sfn "$ACERVO/foto/pexels" assets/fotos/pexels
  fi
fi

# 5. Fotos citadas em briefs que ainda não estão no acervo
faltando=$(grep -rhoE 'assets/fotos/pexels/[0-9]+(-q)?\.jpg' briefs 2>/dev/null | sort -u | while read -r p; do [ -e "$p" ] || echo "  $p"; done)
[ -n "$faltando" ] && printf "! Fotos citadas em briefs e ausentes do acervo:\n%s\n  Baixe pelo Chrome e rode engine/tools/acervo.py adicionar.\n" "$faltando"

# 5b. Kit de edição (Whisper, cortes, yt-dlp, HyperFrames, storyboard): ./setup.sh --edicao
[ "$1" = "--edicao" ] && ./engine/tools/edicao/instalar.sh

# 6. Teste rápido
mkdir -p out
python3 engine/render.py still templates/post-estatico --out out/teste.png >/dev/null && echo "✓ Pronto. Render de teste em out/teste.png"
