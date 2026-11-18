# Carrossel "Linha contínua" (modelo futuro)

Aprovado pelo Diego em 18/11/2026, entre três pilotos (linha contínua, janela, objeto), no pedido de "um modelo de post
mais interativo, com melhor qualidade de imagem, muito mais futurista". Template: `templates/carrossel-futuro` com
`"direcao": "linha"`. Piloto de referência: `briefs/pilotos/futuro-linha.json` (roteiro em
`docs/roteiro/testes/2026-11-18-piloto-modelo-futuro.md`).

## O que é
Fundo noite com grade fina, sem foto. Um painel de 7 × 1080 px cortado em slides: a linha do tempo atravessa todos
eles, então **cada deslize avança o tempo**. A interação está na forma, não num botão.
- Número grande em DM Serif (o marco: dia, semana, consulta) e uma frase em Plus Jakarta Sans 46 px por slide.
- A linha: cheia até o momento em que algo se perde, tracejada depois (o silêncio). Um traço por unidade de tempo,
  então o tempo fica visivelmente mais denso conforme passa.
- Faixa em verde suave (`--green-soft`) entre o momento em que a coisa acontece e o momento em que você fica sabendo,
  com rótulo nas pontas ("ela para aqui", "78 dias"). É o custo, desenhado.
- Fim: a linha termina num nó vazio, "o seu dia", com a pergunta da capa devolvida e o gesto (comentário).
- Destaque (`**...**`) em branco com sublinhado verde suave. Sem foto: texto nunca encosta em imagem por construção.

## Quando usar
Peça cuja história anda no tempo e cujo custo é uma distância: entre ela parar e você saber (dor C), entre ela contar e
você precisar da informação (dor A), entre a consulta e o plano pronto (dor B, caso complexo). Estrutura A, espelho em
cena (`carrossel-e-post-que-prendem`), com um marco de tempo por slide. Gesto: comentar um número ou o dia.
Não serve para lista útil nem para conversa (essas seguem nos modelos 1, 2 e 6).

## Brief
```json
{ "direcao": "linha", "parou": 12, "fim": 90, "example": true,
  "slides": [
    { "t": "capa", "titulo": "Frase da capa.\nPergunta com **destaque?**" },
    { "t": "dia", "dia": 1, "texto": "Uma frase por slide, até cerca de 25 palavras." },
    { "t": "fim", "titulo": "A mesma pergunta da capa, **devolvida?**", "cta": "Comenta o dia." } ],
  "legenda": { ... } }
```
- `parou` e `fim`: início e fim da faixa do custo (precisam ser marcos de slides `dia`).
- De 4 a 6 slides `dia`; o número aparece com dois dígitos ("01").
- Os marcos são da cena (exemplo), não estatística: diga na legenda.

## Render e revisão
`python engine/render.py slides templates/carrossel-futuro --data briefs/X.json --outdir out/X --scale 2 --sheet`
(2160×2700, Instagram reduz com nitidez). Conferir na prancha se a linha e a faixa continuam de um slide ao outro sem
salto e se nenhum rótulo é cortado na borda.

## Variações
As direções `janela` (papel, foto 2160 numa janela + barra de player) e `objeto` (WhatsApp parado + contador) ficam no
template como alternativas não aprovadas; não usar sem pedido do Diego.
