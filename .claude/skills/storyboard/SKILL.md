---
name: storyboard
description: Monta o storyboard de um Reels (quadros-chave com fala, texto na tela, motion, callouts, som e mídia) para o Diego validar antes do render completo. Use sempre que um brief de vídeo estiver pronto e antes de renderizar, ou quando o Diego pedir "storyboard", "me mostra antes", "quero validar".
---

# Storyboard antes do render

1. Brief pronto (com voz e tempos). Rode:
   `python engine/tools/edicao/storyboard.py briefs/<pasta>/<X>.json --palavras assets/audio/<r>/voz.palavras.json --titulo "<nome>"`
   (`--template` se o brief não for do `reels-broll`).
2. Abra `out/storyboard/<X>/storyboard.png` e confira você primeiro, como na `revisao-de-frames`: callout fora do alvo,
   texto sobre objeto, mídia "FALTA NO ACERVO", cena longa sem nada novo, fala e tela fora de sincronia. Corrija no
   brief e gere de novo. Só mostre ao Diego um storyboard que você aprovaria.
3. Entregue: publique a pasta como página (Artifact: `index.html` + `quadros/*` + `fonts/*`) e anexe o
   `storyboard.png` no thread, com uma linha: "Responda com o número da cena e o ajuste."
4. Com o ok (ou os ajustes aplicados), render completo, `hf.py aplicar` para os callouts, `revisao-de-frames`, 720p e
   entrega. Se o Diego pediu Reels de ponta a ponta sem aprovação, o storyboard vai junto com a entrega.

O storyboard é feito com o mesmo template e o mesmo `seek(t)` do vídeo final: o que se aprova é o que sai.
