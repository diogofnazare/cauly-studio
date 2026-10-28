---
name: post-animado
description: Cria posts animados da Cauly (feed 1080×1350 ou reels 1080×1920) — layouts do estático em sequência com transições motivadas. Use para "post animado", "reels de frase", "vídeo curto sem narração", "anima esse carrossel".
---

# Post animado

Leia antes: `cauly-marca` (MOTION.md principalmente) e `post-estatico` (campos dos layouts).

## Como é montado
`scenes[]` = slides com `dur` (segundos) e `transition` de entrada:
- `wipe` — a cena sobe por máscara; a anterior sobe junto (padrão).
- `iris` — revela em círculo; ótimo antes de `conectada` ou de um número.
- `push` — desliza lateral como carrossel; bom para fechamento.
- `cut` — corte seco; use na batida da música.

Cenas se sobrepõem 0,7 s (sem vazio). A 1ª cena já começa com texto visível no frame 0 (thumbnail).
Formato: `"size": [1080,1920]` para Reels/Stories.

## Durações
Hold mínimo: 1 s + 0,25 s por palavra acima de 3. Cena de capa 2,4–3 s. Fechamento ≥ 3 s.
Total ideal: 8–15 s.

## Legenda (obrigatória)
Post animado é peça enxuta: a legenda carrega o conteúdo (600 a 1.800 caracteres). Regras em `docs/legendas.md`; bloco `legenda` no brief,
`python engine/tools/legenda.py checar briefs/X.json` e `exportar` para entregar `out/X-legenda.md` junto da peça.

## Passos
1. Brief (modelo `briefs/_modelos/post-animado.json`).
2. **Revise antes de renderizar o vídeo**:
   `python engine/render.py sheet templates/post-animado --data briefs/X.json --out out/X-sheet.png --every 0.5`
3. Rascunho rápido: `... video ... --draft` (540p). Final: sem `--draft`. Música: `--music assets/audio/trilha.mp3`.
4. Siga a skill `revisao-de-frames` antes de dizer que está pronto.
