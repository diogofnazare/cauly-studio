---
name: revisao-de-frames
description: Loop de revisão visual obrigatório antes de entregar qualquer peça (estática ou vídeo) — contact sheet, checklist e correção. Use depois de cada render e sempre antes de dizer "pronto".
---

# Revisão de frames (agentes não assistem vídeo — mas enxergam frames)

Adaptado do `review-loop` do whaleyxbt/claude-motion e do "frame QA" do video-shotcraft.

## 1. Gere o que olhar
- Estático: o próprio PNG. Carrossel: `out/X/_sheet.png`.
- Vídeo: `python engine/render.py sheet templates/<t> --data briefs/X.json --out out/X-sheet.png` (um quadro por batida da TIMELINE)
  e, num trecho crítico, `--every 0.2`.

## 2. Abra a imagem e confira (todos)
- [ ] Texto cortado, colado na borda (< 60 px) ou fora da área segura do Reels (texto entre y 240 e 1400, fora da coluna de botões x > 940 na metade de baixo; rodar `engine/tools/area_segura.py`, ver `docs/area-segura.md`)?
- [ ] Texto colidindo com logo, seta, legenda ou outro texto?
- [ ] Mais de um foco por frame? Mais de uma ênfase moss/itálica? Moss em título?
- [ ] Frame 0 tem conteúdo (thumbnail)?
- [ ] Cada estado legível fica parado tempo suficiente (≥ 1 s + 0,25 s/palavra)?
- [ ] Algum frame "vazio" entre cenas (lê como carregando)?
- [ ] Lê no celular? (imagine a 360 px de largura)
- [ ] Cores/fontes só dos tokens? Logo real ou placeholder (avisar)?
- [ ] Dados com fonte ou etiqueta "Exemplo"? Copy sem emoji/exclamação/jargão?

## 3. Corrija e repita
Corrija no brief (copy, duração) ou no template (posição, timing na TIMELINE). Re-renderize só o necessário.
Pare quando a lista inteira passar. Diga ao usuário o que foi checado e o que ficou pendente (ex.: logo placeholder).

## 4. Para peças importantes
Peça uma segunda revisão "às cegas": outro agente recebe só o sheet + esta lista, sem ver o brief.
