---
name: carrossel
description: Cria carrosséis da Cauly (1080×1350) a partir dos 3 modelos editoriais em uso (1, 2 e 6). Use para "carrossel", "slides do Instagram", listas (3 perguntas, 5 dicas, 5 podcasts), passo a passo, narrativa de dor, tema clínico.
---

# Carrossel (padrão aprovado em 24/10/2026)

Leia antes: skill `cauly-marca` e `docs/carrossel-modelos.md` (regras de cada modelo). História que anda no tempo (o custo é uma distância entre dois momentos): modelo **linha contínua**, `docs/carrossel-futuro.md` (Diego, 18/11).
Template único: `templates/carrossel-editorial`. Os modelos em uso (1, 2 e 6) estão em `briefs/modelos/`. Os 3, 4 e 5 saíram em 25/10/2026 (`briefs/modelos/pausados/`): não usar.
O template antigo `templates/carrossel` não é mais usado para feed.

## Fluxo (sempre nesta ordem)
1. **Decidir com o usuário:** tema, o que falar e como falar (roteiro/copy slide a slide). A copy segue
   `docs/guia-de-copy.md` (fórmula do modelo na seção 7; modelo 2, seção 8) e a skill `roteiro`.
2. **Escolher o modelo:**

| Conteúdo | Modelo |
|---|---|
| Narrativa de dor ou rotina, uma cena por slide | 1 · foto com legenda |
| Mesma narrativa em pares de cena | 2 · duas fotos (legenda amarela, exclusiva dele) |
| Lista, passo a passo ou perguntas (3 perguntas, 5 dicas) | 1 · foto com legenda, um item por cena (ou 6, se o item tem dado com fonte) |
| Tema clínico, notícia, dado com fonte | 6 · manchete com foto |

2b. **Escolher as variações** (só modelos 1, 2 e 6): leia `docs/carrossel-variacoes.md`. Base na maior parte do miolo;
   troque pela variação só os slides em que a informação tem forma própria (tempo passando, detalhe, lista, lugares
   espalhados, faixa de valores, comparação, etapas, notícia). No máximo duas variações por carrossel, nunca seguidas.
3. **Mostrar o plano** (modelo + copy por slide + fotos + **legenda e hashtags**, `docs/legendas.md`) e esperar o ok.
4. **Criar o brief a partir do modelo:**
   `python engine/tools/novo_carrossel.py <1|2|6> <nome>` → `briefs/AAAA-MM-DD-<nome>.json`. Trocar copy e fotos, sem mexer na estrutura.
5. **Checar fotos repetidas:** `python engine/tools/acervo.py checar briefs/X.json`. Se acusar foto já publicada,
   troque antes de renderizar. Foto que saiu num post publicado não volta em nenhum outro post (regra do Diego, 25/10/2026).
   Use fotos novas também entre carrosséis do mesmo modelo, para os posts não parecerem iguais.
6. **Renderizar:** `python engine/render.py slides templates/carrossel-editorial --data briefs/X.json --outdir out/X --sheet`
7. **Revisar** `out/X/_sheet.png` (skill `revisao-de-frames`), corrigir e entregar os PNGs em ordem.
8. **Legenda:** `python engine/tools/legenda.py checar briefs/X.json`, depois `exportar`; `out/X-legenda.md` vai junto dos PNGs.
   Carrossel narrativo (modelos 1 e 2) é peça explicativa: legenda curta. Modelo 6 é média: legenda traz contexto e fonte.
9. **Depois de publicado:** `python engine/tools/acervo.py publicar briefs/X.json` e `acervo.py salvar "Publicado: X"`,
   para as fotos ficarem marcadas no catálogo do acervo.

## Regras fixas
- Rodapé `@caulyapp` + seta. Nada no topo, exceto etiqueta obrigatória ("Na Cauly · dados fictícios").
- DM Serif nos títulos, Plus Jakarta no resto. Destaque com `**...**` (verde). Amarelo só no modelo 2.
- Títulos sem aspas e sem numeração. Um ponto por slide.
- Slide de plataforma: tipo `topico` com `"ui": true` e recorte real da Cauly; nunca inventar tela.
- Número só com fonte na tela. Sem emoji, sem exclamação.
- Fotos de Pexels ou do time, com a mesma família de cor dentro do carrossel.
- Nunca repetir foto de post publicado (passo 5).
