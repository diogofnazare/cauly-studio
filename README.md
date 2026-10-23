# Cauly Content Studio

Todo o conteúdo visual da Cauly — posts, carrosséis, posts animados, motion da plataforma e vídeos
narrados — feito **em código**, com uma identidade só, por um agente (Claude Code / Codex) que lê as
regras de marca antes de cada peça e revisa os próprios frames antes de entregar.

| Post estático | Carrossel | Motion no app |
|---|---|---|
| ![](exemplos/post-conectada.png) | ![](exemplos/carrossel/_sheet.png) | `exemplos/motion-app.mp4` |

## Começar
```bash
./setup.sh
python3 engine/render.py still templates/post-estatico --out out/teste.png
python3 engine/serve.py      # preview no navegador
```
Depois abra o Claude Code nesta pasta e peça, por exemplo:
> Faz um carrossel de 6 slides sobre o paciente que some antes do 3º retorno.

## Estrutura
```
brand/            brand.md (voz, dores, regras) · MOTION.md (movimento com números) · tokens.css · fonts/ · logo/
engine/           runtime.js (seek(t), easing, molas) · render.py (PNG/MP4/contact sheet) · serve.py · tools/
templates/
  _shared/        layouts usados por estático, carrossel e animado
  post-estatico/  carrossel/  post-animado/  motion-app/  video-narrado/
.claude/skills/   cauly-marca · pauta-para-brief · 5 skills de família · revisao-de-frames · referencia-para-cauly
briefs/           _modelos/ (um JSON por família) · seus briefs
assets/           fotos/ · broll/ · audio/ · ui/
docs/             sistema-de-producao.md · fluxos.md · referencias.md
exemplos/         peças de referência renderizadas
```

## Antes de publicar de verdade
- [ ] Logo oficial em `brand/logo/` (hoje: placeholder tipográfico).
- [ ] Fotos reais em `assets/fotos/` (os `exemplo-0X.jpg` são gerados por código).
- [ ] Trocar a UI reconstruída do `motion-app` por telas/componentes reais.
- [ ] Números reais com fonte (os exemplos usam a etiqueta "Exemplo").

Leia `docs/fluxos.md` para saber qual caminho usar em cada tipo de conteúdo.
