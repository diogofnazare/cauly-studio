# Reels: os 5 modelos

> **Escopo em vigor desde 02/11/2026: `docs/escopo-dores.md`.** Todo conteúdo trata só de duas dores (sem o contexto
> clínico da paciente na hora de prescrever; a prescrição demora demais). Nada de tela da plataforma, exames ou outros temas.
> Fecho padrão: "Você também tem esse problema? A gente quer resolver isso." + convite para testar no direct.
> Onde este arquivo disser outra coisa, vale o escopo.

Estudo completo: doc "Estudo de Reels · Cauly". Todos: 9:16, 30–60 s, **sem rosto**, voz do fundador nos narrados,
legenda palavra a palavra gerada da voz, texto na tela só na área segura (y 240–1400, fora da coluna de botões; ver `docs/area-segura.md` e conferir com `engine/tools/area_segura.py`). Motion feito em código conta a dor; imagem pronta só de apoio (ver "Motion 2" em `docs/motion-cenas.md`).

| Modelo | Pilar | Estrutura | Formato de produção |
|---|---|---|---|
| R1 · Cena de dor | Dor | gancho de cena (0–3 s) → 3–5 cenas da rotina, uma frase cada → virada → pergunta | `post-animado` com fotos; música; voz opcional e curta |
| R2 · Antes e depois | Produto | o jeito antigo → o mesmo passo na Cauly → resultado na tela | `motion-app` (tela real); voz do fundador |
| R3 · Bastidor / manifesto | Jornada | gancho de curiosidade → o problema → o que a gente decidiu e por quê → fecho | `video-narrado` com voz do fundador; cards tipográficos + b-roll + telas |
| R4 · Opinião | Conexão | pergunta que divide → dois lados → o que a gente pensa → "e você?" | `post-animado` tipográfico ou narrado |
| R5 · Fundador responde | Produto + conexão | dúvida ou comentário de nutri → resposta direta → prova na tela | `video-narrado` + telas da Cauly |

## Quando usar cada formato de edição
- **Motion da plataforma:** o assunto é a Cauly fazendo algo. Câmera vai até o controle, ação real, resultado.
- **Post animado (sem explicação):** uma cena de dor que se entende sozinha; ritmo pela música.
- **Narrado:** precisa explicar, opinar ou contar bastidor. A voz conduz; imagem muda a cada 2–4 s, com motion próprio
  como base e b-roll de apoio (ver seção abaixo).

## Motion próprio é pilar da edição (decisão do Diogo, 25/10/2026)
O estilo da Cauly não é "b-roll do Pexels com legenda". O que mais funcionou no manifesto foram as cenas criadas
em código: cenários, objetos, metáforas e animações próprias, **e não só a interface da plataforma**.
- **Motion conta a história, b-roll dá clima.** Conceito, processo, comparação, metáfora ou o produto trabalhando:
  cena de motion. Cena concreta do dia a dia (noite, teclado, celular vibrando): b-roll pode entrar.
- **Proporção:** b-roll em no máximo um terço das batidas. Referência: manifesto v6, 5 clipes em 14 segmentos.
- **Três tipos de motion, não só tela:** (1) objetos e cenários desenhados (cards de caderno, WhatsApp, planilha,
  relógio, cenas 3D); (2) metáforas animadas (multidão, gigante, caos que vira ordem); (3) tela real da Cauly.
- **Objetos persistentes:** o mesmo objeto atravessa cenas e muda de estado (os cards do caos viram o resumo).
- **Cena nova quando nenhuma serve:** se a fala pede uma imagem que não existe em `docs/motion-cenas.md`,
  desenhar um `kind` novo no template em vez de cair no b-roll genérico, e registrar no catálogo.
- No roteiro, a coluna de imagem diz em cada batida **motion (qual cena)** ou **b-roll (qual clipe)**.

## Regras de edição (todas)
- Primeiro frame já em movimento; gancho em texto grande no centro.
- Algo muda a cada 2–4 s: corte, texto novo, zoom, troca de cena. Nenhuma tela parada mais de 4 s.
- Corte cai no início da palavra-pivô da voz.
- Fim paga exatamente o que o gancho prometeu.
- Fecho: pergunta para comentar ou "manda para uma colega nutri".
- Identidade: DM Serif + Jakarta; preto, branco, verde moss; @caulyapp. Sem emoji, sem exclamação.

## Ritmo dinâmico (Diego, 31/10/2026)
- Duração de 20 a 40 s, com cerca de 75 palavras e voz em `--tempo 1.10`. A pausa é de 0,3 s entre frases, 0,6 s antes da virada e 0,5 s antes do CTA.
- Gancho de 0 a 3 s com movimento e som desde o quadro 1. Pode ser uma notificação caindo sobre a foto, uma mensagem que bate com tremor, itens que pulam um por um ou um carimbo. Texto parado não serve.
- Uma troca de imagem a cada 2 ou 3 s. Toda batida tem som: pop em etiqueta, thump em carimbo, notif em mensagem e whoosh em corte.
- Recursos da cena `foto`:
  - `notas` com `tipo: "stamp"` ou `"stamp moss"`, um carimbo que bate e chama thump no `sfx`.
  - `banners`, notificações que caem do topo com nome, foto e texto.
  - `punch: [t]`, um soco de zoom.
  - `shake: [t]`, um tremor.
- A cena `iceberg` aceita `tits`, o instante de cada item.
- As imagens específicas vêm do ChatGPT (`docs/imagens-ia.md`). Pessoa e ambiente vêm do Pexels.
- Exemplos: os 10 Reels de 31/10 (`briefs/2026-10-31-n01..n10`).

## Template de edição dinâmica (`templates/reels-dinamico`)
Primeiro uso: manifesto (`briefs/2026-10-24-manifesto-dinamico.json`). Segmentos:
`golias` (gancho tipográfico com impacto), `clip` (vídeo em movimento + texto cinético), `type` (tipografia cinética),
`crowd` (motion de metáfora), `screen` (tela real da Cauly flutuando em 3D, com cortes e zoom), `end` (fecho com logo).
Transições por segmento: `in: cut | whip | zoom | flash`; tremor de câmera em `shake: [t]`.
B-roll: Pexels em `assets/broll/pexels/` (baixar pelo Chrome do Diogo; converter com ffmpeg para .webm).
Voz: `engine/tools/montar_narracao.py ... --max-pause 0.16 --tempo 1.06 --master` gera a voz e o `.frases.json` com os tempos.
Trilha: Pixabay Music, só faixas sem Content ID e não geradas por IA (baixar pelo Chrome do Diogo; analisar
energia e andamento com librosa e escolher a que cresce junto com o roteiro). Montar e mixar com
`engine/tools/trilha.py --music M --key VOZ --bed VOZ+SFX --dur D --seg origem@destino ... --music-db -17`:
trechos encaixados na batida, ducking suave sob a voz (~17 dB abaixo falando, ~12 dB nas pausas), final a −14 LUFS.
Sempre fechar com o final original da música sob a logo. Créditos em `assets/audio/trilhas/CREDITOS.md`.
