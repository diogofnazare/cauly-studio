# Área segura do Reels (regra do Diego, 31/10/2026)

Nenhum texto do vídeo pode ficar embaixo da interface do Instagram. Na aba Reels, a legenda do post, o nome do
perfil, o áudio e os botões cobrem partes fixas da tela. Texto ali se perde.

## Zonas (quadro 1080×1920)

| Zona | Onde | O que cobre |
|---|---|---|
| topo | y < 220 | "Reels", câmera, abas |
| base | y > 1420 | nome do perfil, legenda do post, áudio, barra do app |
| botões | x > 940 e y > 940 | curtir, comentar, compartilhar, salvar, áudio |
| laterais | x < 60 ou x > 1020 | margem de corte |

**Texto do vídeo fica entre y 240 e y 1400**, com margem de 90 px à esquerda e 150 px à direita na metade de
baixo. A metade de cima pode ir até x 990.

## Como o template garante isso (`templates/reels-dinamico`)
- A legenda palavra a palavra (`#caps`) fica fixa com o fundo em y 1380 (bottom 540) e direita 150.
- Telas da plataforma (`tela`) sobem para cy 250–480, com altura 760–860; a etiqueta "Demonstração com
  paciente fictícia" vai na barra do navegador, não embaixo.
- Celular de WhatsApp (`zap2`) nasce em y 240 com 600 px de largura; a barra de digitação e a barra de status são
  interface (`data-safe="livre"`).
- Folhas de enviar e comentar (`envia`, `comenta`) sobem para y 700–720.
- Ao carregar, um ajuste automático sobe qualquer título (`.cap2`, `.type`, `.endt`) ou nota (`.fn`, `.fban`) que
  passe de y 1400 e tira da coluna dos botões o que cruza x 940 na metade de baixo.
- Abra o preview com `?guia=1` para ver as zonas desenhadas por cima.

## Conferir antes de entregar (obrigatório)
```
python engine/tools/area_segura.py briefs/X.json [--prancha out/X-area.png]
```
Percorre o vídeo a cada 0,25 s e mede a caixa de cada texto visível. Só conta texto parado por 0,5 s ou mais
(texto entrando ou saindo em movimento passa). Texto dentro de interface (`data-ui="1"`: tela da plataforma,
celular, teclado) só é conferido na base e nos botões. Sai com código 1 se algo ficar fora; `--prancha` salva os
quadros com as zonas em vermelho.
