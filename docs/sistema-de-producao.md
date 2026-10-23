# Sistema de produção de conteúdo — Cauly

## Por que mudar

Hoje cada peça nasce do zero: um prompt para o Grok, um ajuste no Canva, um vídeo montado no CapCut.
Funciona para os blocos estáticos, mas tem três custos:

1. **Consistência**: cada ferramenta "interpreta" o brandbook de um jeito.
2. **Vídeo sem rosto fraco**: sem um apresentador, o vídeo precisa de edição dinâmica (câmera, transição
   motivada, ritmo). Ferramenta genérica entrega slide animado.
3. **Retrabalho**: ajustar uma vírgula significa refazer a peça.

## O que permanece

Cores, logo, fontes, a voz (serena, direta, anti-hype), as dores da Carolina e o jeito de falar delas.
Tudo isso está escrito em `brand/` e é lido pelo agente antes de qualquer peça.

## O que muda

| Antes | Agora |
|---|---|
| Cada peça é um projeto | 5 famílias com template fixo; peça nova = brief JSON novo |
| Prompt de imagem/vídeo em IA generativa | Código: cada pixel vem dos tokens, do texto e das fotos reais |
| Revisão "no olho" depois de pronto | Contact sheet por batida + checklist antes de entregar |
| Vídeo sem rosto = slide com fade | Câmera 2.5D, match-cut, 3D pontual, legendas presas à voz |
| Posts com bastante texto | Clean: foto ou branco dominando, ≤ 8 palavras na frase principal |

## As cinco famílias

1. **Post estático** — foto cheia com frase, foto + branco, tipografia pura, número, frases conectadas.
2. **Carrossel** — os mesmos layouts em sequência: capa → miolo alternando layouts → CTA.
3. **Post animado** — os mesmos layouts com coreografia (máscara, wipe, iris, push). Feed ou Reels.
4. **Motion no app** — a plataforma em movimento: o formato-herói, onde entram 3D, câmera e "maluquice".
5. **Vídeo narrado com b-roll** — voz + fotos/clipes + cards de frase, legendas palavra a palavra.

As famílias 1–3 compartilham um único sistema de layouts (`templates/_shared/`), então um post estático,
o carrossel e a versão animada do mesmo tema saem idênticos em identidade.

## Como funciona por dentro

- Cada peça é uma página HTML com uma função `seek(t)` que desenha o estado no segundo `t`.
- `engine/render.py` abre a página num Chromium invisível, chama `seek` frame a frame e grava PNG ou MP4
  (com ffmpeg). Mesmo princípio do `howseen-ai/claude-motion-design`: o vídeo é uma função do tempo, então
  qualquer frame é exato e qualquer ajuste é uma mudança de código pequena.
- Não depende de After Effects, Canva nem de licença do Remotion.
- `engine/runtime.js` guarda as curvas e molas do `MOTION.md` — o agente não inventa easing.

## Decisões e porquês

- **HTML + Playwright em vez de Remotion**: zero licença para empresa, mais simples para o time, e os
  templates abrem direto no navegador para preview. Se um dia quiserem as 150 receitas do video-shotcraft
  em Remotion, dá para portar a receita (a lógica de timing é a mesma).
- **Brief em JSON**: separa conteúdo de design. O time de conteúdo edita texto; o design não quebra.
- **UI da plataforma reconstruída**: serve para storyboard agora. O passo seguinte é plugar componentes
  reais (Figma ou código do produto) mantendo os mesmos ids.
- **Verde como único acento**: o brandbook é monocromático; o verde aparece uma vez por peça para dizer
  "isto é o que importa".
