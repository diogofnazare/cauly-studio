---
name: carrossel
description: Cria carrosséis da Cauly (1080×1350) a partir dos 6 modelos editoriais aprovados. Use para "carrossel", "slides do Instagram", listas (3 perguntas, 5 dicas, 5 podcasts), passo a passo, narrativa de dor, tema clínico.
---

# Carrossel (padrão aprovado em 24/10/2026)

Leia antes: skill `cauly-marca` e `docs/carrossel-modelos.md` (regras de cada modelo).
Template único: `templates/carrossel-editorial`. Os 6 modelos aprovados estão em `briefs/modelos/`.
O template antigo `templates/carrossel` não é mais usado para feed.

## Fluxo (sempre nesta ordem)
1. **Decidir com o usuário:** tema, o que falar e como falar (roteiro/copy slide a slide).
2. **Escolher o modelo:**

| Conteúdo | Modelo |
|---|---|
| Narrativa de dor ou rotina, uma cena por slide | 1 · foto com legenda |
| Mesma narrativa em pares de cena | 2 · duas fotos (legenda amarela, exclusiva dele) |
| Lista: 3 perguntas, 5 dicas, 5 podcasts, 5 maneiras | 3 · lista preto ou 4 · lista branco |
| Passo a passo ou perguntas com peso emocional | 5 · foto de fundo |
| Tema clínico, notícia, dado com fonte | 6 · manchete com foto |

3. **Mostrar o plano** (modelo + copy por slide + fotos + **legenda e hashtags**, `docs/legendas.md`) e esperar o ok.
4. **Criar o brief a partir do modelo:**
   `python engine/tools/novo_carrossel.py <1-6> <nome>` → `briefs/AAAA-MM-DD-<nome>.json`. Trocar copy e fotos, sem mexer na estrutura.
5. **Renderizar:** `python engine/render.py slides templates/carrossel-editorial --data briefs/X.json --outdir out/X --sheet`
6. **Revisar** `out/X/_sheet.png` (skill `revisao-de-frames`), corrigir e entregar os PNGs em ordem.
7. **Legenda:** `python engine/tools/legenda.py checar briefs/X.json`, depois `exportar`; `out/X-legenda.md` vai junto dos PNGs.
   Carrossel narrativo (modelos 1 e 2) é peça explicativa: legenda curta. Modelo 6 é média: legenda traz contexto e fonte.

## Regras fixas
- Rodapé `@caulyapp` + seta. Nada no topo, exceto etiqueta obrigatória ("Na Cauly · dados fictícios").
- DM Serif nos títulos, Plus Jakarta no resto. Destaque com `**...**` (verde). Amarelo só no modelo 2.
- Títulos sem aspas e sem numeração. Um ponto por slide.
- Slide de plataforma: tipo `topico` com `"ui": true` e recorte real da Cauly; nunca inventar tela.
- Número só com fonte na tela. Sem emoji, sem exclamação.
- Fotos de Pexels ou do time, com a mesma família de cor dentro do carrossel.
