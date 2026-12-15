---
name: pauta-para-brief
description: Transforma uma ideia ou pauta solta ("quero falar sobre paciente que some") em um brief JSON pronto para uma das 5 famílias. Use quando o usuário trouxer um tema sem formato definido ou pedir "um post/vídeo sobre X".
---

# Da pauta ao brief

## 1. Escolha a família (pergunte só se for ambíguo)

| Se o conteúdo é… | Família | Template |
|---|---|---|
| Uma frase forte, um dado, um posicionamento | Post estático | `templates/post-estatico` |
| Um raciocínio em passos, lista, comparação, mini-história | Carrossel | `templates/carrossel` |
| Uma frase/ideia que ganha com ritmo, para feed ou stories | Post animado | `templates/post-animado` |
| Mostrar o produto funcionando, feature, antes/depois de fluxo | Motion no app | `templates/motion-app` |
| Explicar algo com voz (dica, bastidor, educativo) | Vídeo narrado com b-roll | `templates/video-narrado` |

## 2. Ancore numa dor (brand.md → "Dores que usamos")
Toda peça responde: *qual dor da Carolina isso toca, e o que muda quando ela usa a Cauly?*

## 3. Escreva o brief
- Copie o modelo de `briefs/_modelos/<familia>.json` para `briefs/<aaaa-mm-dd>-<slug>.json`.
- Preencha só o que muda. Respeite os limites de palavras da skill `cauly-marca`.
- Fotos: use arquivos reais em `assets/fotos/` (peça ao usuário se não houver). Placeholders `exemplo-0X.jpg` só para teste.
- Dados: só com fonte. Senão `"example": true`.

## 4. Mostre ao usuário antes de renderizar
Liste em 3–6 linhas: família, gancho (1ª frase), estrutura, CTA. Ajuste com ele. Depois siga a skill da família.
