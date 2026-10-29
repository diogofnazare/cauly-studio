---
name: post-estatico
description: Cria posts estáticos da Cauly (1080×1350) no padrão clean — foto dominante ou branco, copy curta. Use para "post", "arte", "frase", "post de dado" de imagem única.
---

# Post estático

Leia antes: skill `cauly-marca`.

## Layouts disponíveis (`templates/_shared/layouts.js`)
| layout | quando | campos |
|---|---|---|
| `foto` | frase sobre foto (o padrão "Figo") | `photo`, `title`, `body?`, `titlePos?: "top"`, `focus?` (ex. "50% 30%") |
| `foto-split` | foto em cima, frase no branco embaixo | `photo`, `title`, `body?` |
| `editorial` | só tipografia no branco | `title`, `body?` |
| `conectada` | duas frases ligadas por um fio (antes→depois, problema→solução) | `a`, `b`, `photo?` |
| `numero` | um dado grande | `number`, `unit?`, `title`, `body?`, `source?` ou `example: true` |
| `lista` | 3–4 itens curtos | `title`, `items[]` |
| `cta` | fechamento | `title`, `cta`, `theme: "dark"?` |
| `compara` | duas fotos antes/depois | `photos[2]`, `captions[2]`, `labels?` |

Comuns: `label` (kicker em caixa alta), `theme: "dark" | "surface"`.

## Legenda (obrigatória)
Post de frase é peça enxuta: legenda longa (600 a 1.800 caracteres). Post de número é média: contexto e fonte. Regras em `docs/legendas.md`; bloco `legenda` no brief,
`python engine/tools/legenda.py checar briefs/X.json` e `exportar` para entregar `out/X-legenda.md` junto da peça.

## Passos
1. Brief em `briefs/` com `{ "slide": { ... } }` (modelo: `briefs/_modelos/post-estatico.json`).
2. Render: `python engine/render.py still templates/post-estatico --data briefs/X.json --out out/X.png`
3. **Abra o PNG e olhe** (skill `revisao-de-frames`): texto cortado? colado no logo? ênfase única? lê a 360 px?
4. Faça 2 variações se o usuário não escolheu layout (ex.: `foto` vs `editorial`) e mostre lado a lado.

Dica: título muito longo → corte a frase, não diminua a fonte.
