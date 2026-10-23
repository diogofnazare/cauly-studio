---
name: carrossel
description: Cria carrosséis da Cauly (até 10 slides 1080×1350) com os mesmos layouts do post estático. Use para "carrossel", "slides do Instagram", listas, passo a passo, comparações.
---

# Carrossel

Leia antes: skills `cauly-marca` e `post-estatico` (mesmos layouts e campos).

## Estrutura que funciona
1. **Capa** (`foto` ou `editorial`): a promessa em ≤ 8 palavras. Ela decide o salvamento.
2. **Miolo** (3–6 slides): um ponto por slide. Alterne layouts para dar ritmo (foto → branco → foto-split → lista → número). Nunca 3 iguais seguidos.
3. **Fechamento** (`cta`, pode ser `theme: "dark"`): uma ação só.

Paginação `01 / 06` e seta `→` entram automaticamente.

## Passos
1. Brief `{ "slides": [ ... ] }` (modelo: `briefs/_modelos/carrossel.json`).
2. `python engine/render.py slides templates/carrossel --data briefs/X.json --outdir out/X --sheet`
3. Abra `out/X/_sheet.png` e revise o conjunto: ritmo de layouts, uma ênfase por slide, nada colado na seta/logo.
4. Entregue os PNGs na ordem (`slide-01.png`…).

Para versão animada do mesmo carrossel (Reels): reaproveite os slides como `scenes` no `post-animado`.
