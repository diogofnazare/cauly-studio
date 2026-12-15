---
name: referencia-para-cauly
description: Pega uma referência (post do Instagram, vídeo, site, moodboard) e traduz para o sistema Cauly — o que copiar (composição, ritmo, transição) e o que trocar (cores, fontes, voz). Use quando o usuário mandar "faz parecido com isso" ou uma referência visual.
---

# Referência → Cauly

Adaptado do `reference-to-motion` (charlie947) e do "remake mode" (howseen), com uma regra: **copiamos técnica, nunca marca.**

## 1. Decomponha a referência (peça prints/vídeo se for link de Instagram — a página não abre para agentes)
Anote, para cada peça/cena:
- **Composição**: onde fica o texto (topo/base/centro), proporção foto × branco, quantas linhas, margens.
- **Hierarquia**: título vs. apoio, tamanho relativo, peso, ênfase.
- **Ritmo** (vídeo): duração de cada cena, tipo de corte, onde cai a batida, o que se move.
- **Transições**: qual objeto motiva a passagem.

## 2. Mapeie para o que já existe
| Na referência | No nosso sistema |
|---|---|
| Foto cheia + frase curta embaixo | layout `foto` |
| Foto em cima, texto no branco | layout `foto-split` |
| Palavras espalhadas que "conversam" | layout `conectada` |
| Número gigante | layout `numero` / segmento `number` |
| Tela de produto que cresce | receita `match-cut-card` (motion-app) |
| Câmera que entra num elemento | `zoom-through` / keyframes `K` |

Se nada encaixa, proponha um layout novo em `templates/_shared/layouts.js` seguindo tokens e MOTION.md.

## 3. Troque a pele
Cores → `tokens.css` · Fontes → DM Serif Display / Plus Jakarta Sans · Copy → voz Cauly (brand.md) · Logos/rostos/música da referência → nunca reaproveitar.

## 4. Entregue
Uma tabela "referência → decisão Cauly" + o brief pronto + a peça renderizada lado a lado com a referência (se o usuário enviou o print).

## Referências que o time já aprovou
- **Figo Saúde (Instagram)**: fotos ao fundo, palavras que se conectam, copy curta e limpa → layouts `foto`, `foto-split`, `conectada`.
