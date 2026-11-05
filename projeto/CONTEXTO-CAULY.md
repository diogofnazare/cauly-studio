# Contexto Cauly · Cauly Content Studio

Arquivo de contexto do projeto. Gerado a partir do repositório diogofnazare/cauly-studio (fonte da verdade).
Para atualizar: `python engine/tools/contexto_projeto.py`.


---

# Marca e voz

_Fonte: `brand/brand.md`_

# Cauly — brand.md

> Todo agente lê este arquivo antes de escrever, desenhar ou animar qualquer coisa.
> Ele descreve **quem somos e como falamos**. O "como se move" está em `MOTION.md`.
> Os valores exatos (hex, fontes, escala) estão em `tokens.css`.

> **Fonte canônica:** o repositório Cauly Video Studio (`context/brand.md`, `context/product.md`,
> `skills/cauly-platform-content/references/product-map.md`). Em caso de conflito, ele vence este arquivo.

## O que permanece (não se mexe sem decisão do time)

- **Cores, logo e fontes** do brandbook — já estão bem desenhadas.
- **Jeito de falar**: sereno, confiante, anti-hype.
- **Sobre o que falamos**: as dores reais da nutricionista e como a plataforma tira peso da rotina.
- **Como falamos dessas dores**: concreto, sem jargão, sem promessa vazia.

## O que muda

- Produção deixa de ser "um layout por vez" e passa a ter **5 famílias** com templates fixos.
- Posts ficam **mais limpos**: menos texto, foto ou branco dominando, copy curta e bem posicionada.
- Vídeos sem rosto ganham **edição dinâmica** (motion de verdade, transições motivadas, 3D pontual).
- Tudo sai do mesmo repositório, com as mesmas regras, revisado frame a frame antes de publicar.

## Quem somos

Cauly é a plataforma que unifica o fluxo de atendimento da nutricionista: pacientes, planos,
prontuário e acompanhamento num lugar só.

Posicionamento (desde 02/11/2026): **uma camada de inteligência no dia a dia da nutricionista.** Não é um software nem um serviço. Tese completa em `docs/tese.md`; o antigo "sistema operacional da nutrição" está aposentado.
Assinatura: **Tudo que você precisa, nada que você não precisa.**
Valores: Simplicidade · Conexão · Inteligência.

## Com quem falamos

**Carolina, 28 anos, nutricionista com consultório próprio.** Atende bem, mas perde noite com
planilha, prontuário atrasado, mensagem de paciente e financeiro. Quer eficiência sem perder
o cuidado. Desconfia de software "revolucionário".

## Dores que usamos (banco de temas)

1. Prontuário feito depois das 22h.
2. Paciente que some antes do 3º retorno.
3. Plano alimentar refeito do zero toda consulta.
4. Agenda, WhatsApp, planilha e PDF espalhados.
5. Financeiro "de cabeça".
6. Tempo de consulta indo para burocracia.
7. Sensação de que o consultório depende só dela.

## Voz

| Somos | Não somos |
|---|---|
| Serenos | Eufóricos |
| Diretos | Técnicos demais |
| Acolhedores | Paternalistas |
| Concretos (números, situações) | Vagos ("transforme seu negócio") |

Regras de escrita:
- Português do Brasil. Frases curtas. Uma ideia por frase.
- **Sem emoji. Sem exclamação.** Setas e pontos (`→`, `·`) são os únicos "ícones" de texto.
- Nada de "inovador", "revolucionário", "best-in-class", "ecossistema", "potencialize".
- Número só se for real e tiver fonte. Dado ilustrativo leva a etiqueta "Exemplo" na tela.
- Fala com "você" (a nutri). Paciente é "paciente", nunca "cliente".

| Não escrever | Escrever assim |
|---|---|
| Plataforma inovadora e revolucionária | Uma camada de inteligência no dia a dia da nutricionista |
| Transforme seu negócio com IA | Menos planilha. Mais paciente. |
| Ecossistema integrado de gestão | Pacientes. Planos. Financeiro. |
| Otimize sua produtividade! | Prontuário pronto antes do próximo paciente. |

## Copy para posts (regra de bolso)

- Capa/post único: **até 8 palavras** na frase principal + no máximo 1 linha de apoio.
- Slide de carrossel: **até 25 palavras** somando tudo.
- **Uma palavra-chave por peça** pode ir em moss (`**...**`). Só uma.
- **Sem itálico** em nenhuma peça (capa, CTA, título, legenda, Reels). Decisão do Diogo em 24/10/2026. `*...*` não tem mais efeito.
  Moss (`#606A57`) é para ênfase curta — **nunca em título inteiro nem em cabeçalho**. Títulos são pretos.
- CTA de feed: uma ação só (`→ cauly.co`, "Salve para a próxima consulta").

## Cores (canônico)

| Token | Valor | Uso |
|---|---|---|
| Ink | `#000000` | Wordmark, títulos, texto editorial |
| Canvas | `#FFFFFF` | Fundo principal (o creme `#F7F3E8` é arquivado — não usar) |
| Moss | `#606A57` | Único acento: ênfase curta, progresso, ação nativa |
| Soft moss | `#DDE3D7` | Painéis e estados secundários |
| Muted ink | `#697064` | Apoio |

A UI da plataforma mantém seus tokens nativos (`--ui-*` em `tokens.css`).

## Logo

- Lockup oficial = folha (`brand/logo/cauly-logo-mark.png` / `-light.png`, copiadas do produto) + "Cauly"
  em DM Serif Display, como no cabeçalho da plataforma. Proporção preservada. **Nunca redesenhe.**

## Plataforma (para motion no app) — verdade do produto

- Navegação **no topo**: Início · Atendimento · Agenda · Pacientes · Planner (sem sidebar).
- Ficha da paciente: card com nome/idade, botões **Portal** e **Iniciar consulta** (primário moss); abas
  Visão Geral · Prescrições · Exames · Antropometria · Arquivos; Visão Geral com Próximas Consultas,
  Formulários preenchidos e Consultas Anteriores.
- **Painel de consulta** (300 px, à direita): Gravar → "gravando" + Finalizar (vermelho) → abas Notas /
  Transcrição → Salvando transcrição · Analisando notas · Gerando resumo da consulta → Consulta finalizada.
- `templates/motion-app/ui.js` replica isso a partir das réplicas source-verified do Cauly Video Studio.
- Regras do produto em vídeo: nunca inventar tela/rótulo; IA não decide clinicamente; nada é enviado à
  paciente sem aprovação da profissional; gravação sempre com estado visível; tempo acelerado = etiqueta.


---

# Dores da nutricionista

_Fonte: `brand/DORES.md`_

# Banco de dores da nutricionista

> Fonte de toda pauta, gancho e roteiro. Cada dor é uma **cena**: hora, lugar, objeto, fala.
> Nunca escrever a dor em abstrato ("falta de tempo"). Número só com fonte (senão, não usa).
> Novas dores entram aqui quando vierem de conversa real com nutri ou de comentário nos posts.

| # | Dor | Cena (o que se vê) | Fala da nutri | Momento |
|---|---|---|---|---|
| 1 | Prontuário fora de hora | Notebook aberto na mesa da cozinha, 22h, chá frio do lado | "Ainda tenho que passar as consultas de hoje" | Noite |
| 2 | Anotação sem contexto | Caderno com "lanche?" e uma seta, sem saber o que significava | "Eu anotei isso, mas o que ela quis dizer?" | Pós-consulta |
| 3 | Plano refeito do zero | Planilha em branco, cópia de um plano antigo, ajuste manual | "Toda consulta eu começo do zero" | Pós-consulta |
| 4 | WhatsApp sem fim | Celular vibrando na mesa, 14 conversas, áudios de 2 min | "Pode comer pão hoje?" pela quinta vez | O dia todo |
| 5 | Paciente que some | Agenda com retorno vazio, mensagem sem resposta | "Ela parou de vir e eu nem sei por quê" | Depois do 2º retorno |
| 6 | Ferramentas espalhadas | Agenda no Google, plano em PDF, financeiro na cabeça, conversa no WhatsApp | "Cada coisa está num lugar" | Sempre |
| 7 | Agenda que não enche | Mês seguinte com buracos; post do Instagram por fazer | "Atender bem não está bastando" | Fim do mês |
| 8 | Consultório depende só dela | Ela atende, anota, cobra, posta, responde | "Se eu parar, tudo para" | Sempre |

## Como a Cauly responde (sem prometer milagre)
- A consulta vira texto e resumo clínico; **a decisão é sempre da nutri**.
- O que a paciente disse fica guardado e volta no retorno.
- Paciente, plano, agenda e conversa num lugar só.
- Nada vai para a paciente sem aprovação da nutri.

## Posicionamento contra o mercado (manifesto)
- O mercado de software para nutri é concentrado em poucos sistemas grandes. **Não citar concorrente pelo nome** e não atacar:
  a Cauly fala do que a nutri vive, não do que o outro faz de errado.
- A Cauly nasceu de uma dor que não estava sendo resolvida, não de uma oportunidade de mercado.
- Tom: sereno e firme. "Menos planilha. Mais paciente." Nada de "revolucionário".


---

# Regras de movimento

_Fonte: `brand/MOTION.md`_

# Cauly — MOTION.md

> Regras de movimento com números. São padrões dos quais você desvia **de propósito**, nunca por
> acaso. Adaptado de `whaleyxbt/claude-motion` (taste rules), `howseen-ai/claude-motion-design`
> (engine `seek(t)`), `charlie947/motion-graphics-skills` (house rules) e
> `Vincentwei1021/video-shotcraft` / `video-talkcraft` (receitas de tomada e sincronia com voz),
> trocando a estética deles pela nossa.

## 0. O tom do nosso movimento

**Calmo, preciso, editorial.** Movimento que explica, não que enfeita.
Pense em revista de saúde premium que ganhou vida, não em vídeo de cripto.
- Base clara (branco/foto). Escuro (`--night`) só para contraste pontual ou cena-herói.
- Moss (`#606A57`) aparece **uma vez por cena**, no elemento que mudou ou na resposta — nunca em título.
- "Maluquice" (3D, câmera, morph) é permitida em **um momento-herói por vídeo**. Construa até ele.

## 1. Tempo vive no `timeline` do template

- Toda batida é um timestamp nomeado (segundos) no objeto `TIMELINE` do template.
- Nunca escreva um tempo solto dentro de um componente; use `T.s2.start + 0.1`.
- Tudo é função pura de `t`. **Proibido**: transição CSS, `setTimeout`, `Math.random()` (use
  `rand(seed)`), `Date`. Senão o render pisca.

## 2. Easing

| Curva | Valores | Uso |
|---|---|---|
| `easeOut` | `bezier(0.16, 1, 0.3, 1)` | entradas, revelações |
| `easeIn` | `bezier(0.6, 0, 0.9, 0.35)` | saídas: sai rápido, não fica |
| `easeInOut` | `bezier(0.65, 0, 0.35, 1)` | mover entre dois estados (morph, dock, câmera) |
| `overshoot` | `bezier(0.55, 0, 0.2, 1.12)` | valor que "assenta" (contador, barra) |

Linear só para movimento contínuo (drift, rotação lenta, grão).

## 3. Molas (`spring(t, start, preset)`)

| Sensação | damping / stiffness / mass | Uso |
|---|---|---|
| `settle` | 14 / 140 / 0.8 | UI entrando |
| `calm` | 18 / 180 / 1.0 | painéis grandes, telas inteiras |
| `notch` | 12 / 190 / 0.75 | toggle, check, seleção |
| `pop` | 10 / 220 / 0.7 | selo, badge, ponto de sucesso |
| `hero` | 8 / 200 / 1.0 | **um** momento por vídeo |

Mola para coisa física (UI, cards). Bezier para tipografia e câmera.

## 4. Timing

- Stagger: palavras **0,09 s**, itens de lista **0,2–0,25 s**, pontos **0,06 s**.
- Revelação de palavra (máscara subindo): **0,8 s**.
- Saída = **metade** da entrada (0,35–0,55 s vs 0,7–1,2 s), sempre `easeIn`.
- **Cenas se sobrepõem**: a próxima começa antes da anterior sair. Vazio lê como "carregando".
- Digitação: 0,035 s por caractere. Cursor pisca a 2,4 Hz.
- **Holds de leitura**: ≥ 1 s para frase curta, +0,25 s por palavra acima de 3, ≥ 2 s no gancho
  final. Na dúvida: segure mais, anime menos.
- **Os 3 primeiros segundos carregam o gancho.** Frame 0 nunca vazio (vira thumbnail no feed).

## 5. Tipografia em movimento

- Serifa (DM Serif Display): a frase que emociona. Grande (110–140 px em 1080), tracking
  `-0.02em`, entrelinha 1.0–1.05.
- Sans (Plus Jakarta Sans): o que informa. Labels em caixa alta, `letter-spacing: .2em`, `--muted`.
- **Uma ênfase por linha**: uma palavra em moss (nunca o título inteiro). Sem itálico.
- Teste de celular: a mensagem principal precisa ler com o vídeo a 360 px de largura.
- Texto não se mexe enquanto deve ser lido (no máximo drift de 1–2 px/s).

## 6. Textura — nada morto

- Grão de filme sutil (opacidade 0,05 em fundo claro, 0,09 em escuro).
- Fotos sempre com Ken Burns lento (escala 1.00 → 1.06 em 5 s, linear).
- Elementos ociosos respiram (cursor piscando, sombra que flutua 2 px).

## 7. Continuidade e transições (catálogo Cauly)

**Demos da plataforma** seguem o método do Cauly Video Studio (`context/platform-video-method.md`):
tela reconhecível → câmera uniforme até o controle → ação real com alvo estável (antes/no/depois do clique)
→ estado resultante visível → leitura com a UI **plana**. O 3D é um pico curto e volta ao plano.

Prefira **objetos persistentes** a cortes: o card de paciente vira o prontuário, o check vira o
selo final. Toda transição é motivada por algo na tela. Sem wipe genérico.

| Nome | O que é | Quando usar | Origem |
|---|---|---|---|
| `match-cut-card` | um card cresce e vira a próxima tela | app → app | shotcraft *UI Entrance* |
| `mask-reveal` | texto/foto revelado por máscara subindo | abertura, frase-chave | claude-motion |
| `zoom-through` | câmera entra num elemento e sai na próxima cena | troca de assunto | shotcraft *Camera* |
| `tilt-3d` | tela inclina em perspectiva e "explode" em camadas | momento-herói do app | shotcraft *exploded-view* |
| `color-flood` | círculo de `--night` cobre a tela a partir do último estado | botão → resultado | howseen |
| `word-swap` | uma palavra troca no lugar mantendo a frase | antes vs depois | shotcraft *Typography* |
| `count-up` | número rola até o valor real com overshoot | dado | shotcraft *Data* |
| `push` | cena empurra a anterior para fora (b-roll) | vídeo narrado | talkcraft *承接* |
| `cut-on-word` | corte seco na palavra-pivô da narração | vídeo narrado | talkcraft |

## 8. Anti-padrões (reprovam na revisão)

- Tudo entrando junto ou com a mesma duração.
- Linear em algo que começa ou para.
- Mais de um foco por frame.
- Texto a menos de 60 px da borda (ou fora da safe zone de Reels: y 285–1635 em 1080×1920).
- Efeitos banidos: typewriter em texto longo, glow, bounce exagerado, gradiente em texto,
  fundo roxo-azul, partículas genéricas, emoji animado.
- Fonte, cor ou logo que não estão em `tokens.css` / `brand/logo`.
- Número inventado sem etiqueta "Exemplo".

## 9. Som (quando houver)

- Música calma (piano leve, lo-fi suave), sem letra. Mixkit/Pixabay (licença livre).
- SFX discretos: clique em clique, "pop" em selo, whoosh curto em transição grande. Nada a cada frame.
- Master em −14 LUFS. Voz sempre acima da música (música −18 dB sob narração).


---

# Carrosséis: modelos 1, 2 e 6

_Fonte: `docs/carrossel-modelos.md`_

# Carrossel editorial: os 3 modelos em uso (1, 2 e 6)

Template: `templates/carrossel-editorial`. Brief de referência de cada modelo em `briefs/modelos/`.

**Desde 25/10/2026 só os modelos 1, 2 e 6 são usados e servem de referência para criar conteúdo.** Os modelos 3, 4 e 5
saíram por decisão do Diego: os briefs ficam guardados em `briefs/modelos/pausados/` e não devem ser usados nem
copiados até virem modelos novos aprovados. A numeração 1, 2 e 6 continua a mesma.

Para criar um carrossel novo, copie o brief do modelo, troque copy e fotos, e renderize:

```
python engine/render.py slides templates/carrossel-editorial --data briefs/X.json --outdir out/X --sheet
```

| # | Modelo | Brief | Quando usar | Tipos de slide |
|---|---|---|---|---|
| 1 | Foto com legenda | `1-foto-legenda.json` | Narrativa de dor ou rotina, uma cena por slide | `capa` → `legenda` → `fim` com foto |
| 2 | Duas fotos | `2-duas-fotos.json` | A mesma narrativa em pares de cena (antes/depois, causa/efeito) | `capa` → `duas` → `fim` com foto |
| 6 | Manchete com foto | `6-manchete-foto.json` | Tema clínico ou notícia, com dado e fonte | `manchete` → `fototexto` → `numero` (escuro) → `fim` com foto |

## Regras de cada modelo

**1 · Foto com legenda**
- Texto de cima alinhado à esquerda, o de baixo à direita.
- Os dois blocos nunca têm o mesmo tamanho: um curto (1 linha) e outro longo (2 a 3 linhas).
- Destaque verde (`**...**`) pode ir em cima e embaixo.

**Mockups no modelo 1** (`templates/mockup`): mensagem genérica de chat (sem visual de app de terceiros), anotação à mão
ou recorte real da Cauly, sobre foto desfocada, sempre na faixa do meio (y 470–840) para não encostar nos textos.
`python engine/render.py still templates/mockup --data briefs/mockups/X.json --out assets/fotos/mockups/X.png`
No slide, use `"veu": {"top": .72, "mid": .08, "bot": .78}` para o mockup não escurecer. Tela da Cauly leva
`"kicker": "Na Cauly · dados fictícios"`. Exemplo: `briefs/2026-10-24-retorno-paciente.json`.

**2 · Duas fotos**
- Legenda inteira em amarelo, sem contorno.
- O amarelo é exclusivo deste modelo (ver `brand/tokens.css`). Capa e fim seguem a paleta.
- As duas fotos de cada slide precisam ter a mesma família de cor.

**6 · Manchete com foto**
- Rótulo pequeno sem caixa e título no topo à esquerda.
- Apoio embaixo em branco, com destaque verde só nas palavras-chave.
- Número com fonte citada na tela.
- O fim fica centralizado sobre a foto, com gradiente e logo logo abaixo da mensagem.

## Listas, passo a passo e perguntas
Enquanto não houver modelo novo, use o **1** (um item por cena) ou o **6** (quando o item tem dado com fonte).
Não recrie o layout de lista dos antigos 3 e 4.

## Regras que valem para todos
- Rodapé com `@caulyapp` e seta. Sem marca nem contador de slides no topo; o topo só aparece com etiqueta obrigatória (ex.: "Na Cauly · dados fictícios").
- Fontes: DM Serif Display para títulos, Plus Jakarta Sans para o resto, **sem itálico** (nem na capa nem no fim). Cores só de `brand/tokens.css`.
- Nada de etiqueta verde em caixa no topo.
- Fim sempre na mesma linguagem visual do resto do carrossel, com foto.
- Fotos só de fontes livres (Pexels) ou do time.
- **Nenhuma foto de post já publicado entra em outro post**, nem do mesmo modelo nem de outro. Antes do render,
  `python engine/tools/acervo.py checar briefs/X.json`; depois de publicar, `acervo.py publicar briefs/X.json`.
- Abrir e conferir a contact sheet antes de entregar.


---

# Reels: os 5 modelos

_Fonte: `docs/reels-modelos.md`_

# Reels: os 5 modelos

Estudo completo: doc "Estudo de Reels · Cauly". Todos: 9:16, 30–60 s, **sem rosto**, voz do fundador nos narrados,
legenda palavra a palavra gerada da voz, texto na tela fora das faixas de 250 px do topo e da base.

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


---

# Cenas de motion

_Fonte: `docs/motion-cenas.md`_

# Cenas de motion (templates/reels-dinamico)

Regra de uso: **vídeo do Pexels para clima, motion desenhado em código para contar a história.** Motion próprio é
pilar do estilo (decisão de 25/10/2026, detalhes em `docs/reels-modelos.md`): b-roll em no máximo um terço das batidas,
e quando nenhuma cena abaixo serve, cria-se um `kind` novo em vez de cair no b-roll genérico.
Sempre que a fala descreve algo abstrato (um conceito, um processo, uma comparação, o produto trabalhando),
a cena é motion, não b-roll. B-roll entra quando a fala é uma cena do dia a dia (noite, teclado, relógio).

| Cena (`kind`) | O que mostra | Quando usar | Campos principais |
|---|---|---|---|
| `arena` (3D) | Cena 3D em CSS: `mode: hook` = monólito GOLIAS que afunda, dois gigantes coloridos caem (verde/branco e amarelo/rosa/roxo, tokens `--rival-*`) e o cubo da Cauly (Davi) entra na frente; `mode: historia` = gigante ao fundo, multidão de cubos, um cubo vira verde, avança e vira a folha | Davi × Golias, comparação de tamanho | `t2`, `t3`, `tstep`, `tleaf`, `shake` |
| `golias` | Palavra gigante saindo pelas bordas, dois blocos caindo com impacto, folha da Cauly | Gancho de "grande contra pequeno" | `t2`, `t3`, `shake` |
| `clip` + `clock` | Vídeo com relógio digital rolando até a hora (count-up) | Dor com horário ("às dez da noite") | `text: [{clock:[19,22], at, dur}]` |
| `caos` | Cards genéricos (planilha, caderno, mensagens, PDF, agenda) surgindo espalhados e ligados por linhas tracejadas | "Informação espalhada", "cinco lugares", ferramentas demais | `pops: [t…]`, `tlinks`, `lines` |
| `ordem` | Os mesmos cards voam para o centro e viram o Resumo clínico real | Virada do caos para a Cauly (momento-herói) | `tmerge`, `shake`, `img` |
| `onda` | Gravando + ondas de voz + transcrição aparecendo palavra a palavra | "A Cauly escuta / transcreve" | `transcript: [{who,t,at}]` |
| `crowd` | Multidão de pontos olhando para o gigante; um ponto sai da fila e vira a folha da Cauly | Metáfora de "todo mundo aceitou / alguém não aceitou" | `tstep`, `tleaf`, `lines` |
| `type` + `strikeAt` | Tipografia cinética; risca uma frase e entra a nova (word-swap) | Antes × depois, correção de crença | `lines: [{t, at, strikeAt, dimAt}]` |
| `screen` | Tela real da plataforma flutuando em 3D, com cortes e zoom | Mostrar a funcionalidade de verdade | `src`, `cuts`, `zoom` |
| `end` | Frase final + logo + @caulyapp sobre vídeo escurecido | Fechamento | `t`, `src` |

Transições (`in`): `cut` (corte seco com leve aproximação), `whip` (varrida com desfoque), `zoom` (entra pelo
centro), `flash`. Objetos persistentes contam a história: os cards do `caos` são os mesmos que viram o resumo
na `ordem`; o ponto da `crowd` vira a folha da Cauly.

Som: `engine/tools/sfx.py` gera whoosh, impacto, pop e subida por código, a partir das transições e cenas do brief,
e mistura ~18 dB abaixo da voz. Nada de banco de sons de terceiros.

Dados na tela: transcrição e resumo são fictícios e levam "Na Cauly · dados fictícios".

## Texto na tela (pente fino de 24/10/2026)
- **Uma camada de texto por vez.** Quando a frase de tela do segmento entra, a legenda palavra a palavra sai
  (o template faz isso sozinho). Relógio/número não conta como frase: a legenda continua.
- **Texto nunca encosta em objeto.** Nas cenas 3D, o objeto mais alto fica abaixo da última linha do título,
  inclusive no quique e na aproximação de câmera. Objetos nascem do chão; não caem atravessando o texto.
- Quebra de linha escrita no brief (`\n`) quando a quebra automática deixa palavra solta ("que").
- Título no topo de clipe ganha degradê escuro automático; vídeo com textura (código, letreiro) pede `dim` ≥ 0,7.
- Vídeo de tela reaproveitado: conferir o vídeo de origem quadro a quadro (`ffmpeg ... tile`) e usar só o trecho
  sem texto embutido de outra peça. Cards e selos obrigatórios ("dados fictícios") nunca cobertos.
- Revisar com contact sheet a cada 0,4 s nas cenas de motion, **um render por vez** (em paralelo eles se misturam).

3D: nunca aplicar `opacity` < 1, `filter` ou `will-change: opacity` num grupo com `preserve-3d` (achata o 3D). Opacidade vai por face.

Cores dos dois sistemas grandes (`--rival-*`): exceção aprovada pelo Diogo em 24/10/2026 só para cenas de comparação; nada de nome, logo ou texto dos concorrentes.


---

# Banco de ganchos

_Fonte: `docs/ganchos.md`_

# Banco de ganchos

Atualizado pelo analista depois de cada post (retenção 0–3 s, conclusão, envios). Ganchos que venceram sobem;
os que perderam ficam registrados com o motivo.

## Tipos (ver estudo de Reels)
Dor específica · Contra a corrente · Promessa com número (com fonte) · Curiosidade aberta · Erro comum ·
Antes e depois · Cena reconhecível

## Testados
| Data | Vídeo | Gancho | Tipo | Ret. 0–3 s | Conclusão | Envios | Veredito |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — |


---

# Legendas e hashtags

_Fonte: `docs/legendas.md`_

# Legendas e hashtags

> Toda peça sai com legenda. Ela não é um extra depois do render: é escrita junto com a copy, entra no
> brief (campo `legenda`) e é checada com `python engine/tools/legenda.py checar briefs/X.json`.
> Exemplos aplicados às peças já feitas: `docs/legendas-exemplos.md`.

## 1. Quanto escrever: a legenda completa a peça

A regra de bolso é inversa ao texto da peça. **Quanto mais a peça já explica, menor a legenda.**
Antes de escrever, classifique a peça em `densidade`:

| densidade | Quando | Exemplos | Instagram (caracteres) |
|---|---|---|---|
| `explicativa` | A peça conta a história inteira (narrativa slide a slide, Reels narrado) | Carrossel modelo 1 e 2, Reels com a voz do Diogo | 150 a 450 |
| `media` | A peça mostra o dado ou a dica, mas o contexto e a fonte cabem melhor na legenda | Carrossel modelo 6 (dado, notícia, régua, recorte), post de número | 350 a 900 |
| `enxuta` | A peça é uma frase, uma imagem ou um movimento sem fala | Post estático de frase, post animado, motion da plataforma sem voz | 600 a 1.800 |

- **Explicativa:** não repita o que está nos slides ou na voz. Uma ou duas frases que dão o recorte da
  cena com outras palavras, a virada em uma linha e o CTA.
- **Média:** traga o que a peça não tem espaço para dizer: o número por extenso com ano e local, por que
  importa na consulta, e a fonte completa.
- **Enxuta:** é a legenda que carrega o conteúdo. Estrutura de mini-texto: cena concreta, virada,
  o que muda na rotina, pergunta. Parágrafos de 1 a 3 frases, com linha em branco entre eles.

## 2. Estrutura (Instagram, todas as famílias)

1. **Primeira linha (até ~125 caracteres):** é o que aparece antes do "mais". Gancho com a palavra de busca
   do tema (nutricionista, prontuário, consultório, retorno, diabetes...). Complementa a capa, não copia.
2. **Corpo:** na densidade certa (tabela acima). Uma ideia por parágrafo. Dor como cena, nunca abstrata.
3. **Fonte:** todo número da peça ou da legenda tem linha própria `Fonte: autor, título, ano.`
   Hora e duração de uma cena ("21h", "três horas") são parte da história e não pedem fonte.
4. **CTA:** uma ação só, **a mesma da peça** (se o slide final pede comentário, a legenda pede comentário).
5. **Hashtags:** até 5, na última linha, depois de uma linha em branco.

O que não entra: emoji, exclamação, itálico, nome de concorrente, nome comercial de remédio,
"cliente" (é paciente), "revolucionário", "transforme", "potencialize", "inovador", "ecossistema",
e nada que sugira que a nutri trabalhe menos ou descanse (a mensagem é "não precisava ser assim").
Setas e pontos (`→`, `·`) continuam sendo os únicos ícones de texto. Legenda de dor não vende produto:
a Cauly só aparece em post de produto.

### CTA por objetivo

| Objetivo | CTA | Quando |
|---|---|---|
| Conversa | "Conta nos comentários." / pergunta sobre a dor | Narrativa de dor (modelo 1, 2) |
| Envio | "Manda para uma colega que está assim agora." | Reels de rotina, cena muito reconhecível |
| Salvamento | "Salve para a próxima consulta." | Dica clínica, dado, data (modelo 6) |
| Site | "→ cauly.co" | Só post de produto |

## 3. Hashtags

Desde dezembro de 2025 o Instagram aceita **no máximo 5 hashtags por post** (feed, carrossel e Reels),
contando as da legenda e as dos comentários juntas. Hashtag em comentário não ajuda a busca: tudo vai na legenda.
Hoje a busca lê mais as **palavras da legenda, o texto na tela e a fala do Reels** do que as hashtags,
então a palavra-chave precisa estar no texto e as hashtags só confirmam o assunto.

**Fórmula das 5:** 1 de quem (nicho) + 2 do tema da peça + 1 da rotina/dor + 1 livre (variação ou data).
Minúsculas, sem acento, sem espaço. Nunca a mesma combinação em dois posts seguidos.

Quem lê a Cauly é a **nutricionista**, não a paciente. Hashtag de público final (#emagrecimento,
#dieta, #vidasaudavel) traz seguidor errado. Exceção: peça feita para a nutri **mandar para a paciente**
pode levar uma tag de público (ex.: #comidadeverdade no recorte do Guia Alimentar).

### Banco por tema

| Grupo | Hashtags |
|---|---|
| Quem (nicho) | #nutricionista #nutricionistas #nutricao #nutri #vidadenutricionista |
| Rotina e gestão | #rotinadenutricionista #consultoriodenutricao #gestaodeconsultorio #consultorioproprio #nutricionistaempreendedora |
| Prontuário e consulta | #prontuarioeletronico #anamnese #atendimentonutricional #registroalimentar |
| Retorno e adesão | #adesaoaotratamento #acompanhamentonutricional |
| Clínico | #nutricaoclinica #obesidade #diabetes #glicemia #hipertensao #sodio #massamagra #glp1 |
| Guias e dados | #guiaalimentar #vigitel |
| Datas | #diamundialdodiabetes (14/11) #diadonutricionista (31/8) |
| Público final (só exceção) | #comidadeverdade #alimentacaosaudavel |

**Nunca usar:** #reels #viral #explore #fyp #foryou #instagood #love, nome de concorrente, nome comercial
de remédio (use o princípio ativo ou a classe, como #glp1).

Este banco é um ponto de partida: o volume de cada tag não foi medido. Todo mês, olhe nos insights quais
posts vieram de "Hashtags" e "Busca", e troque as tags que não trazem ninguém. Registre aqui o que mudou.

## 4. Por rede

| | Instagram | TikTok | Threads |
|---|---|---|---|
| Limite | 2.200 caracteres; ~125 antes do "mais" | ~150 caracteres aparecem no feed | 500 caracteres por post |
| Hashtags | até 5, na legenda | 3 a 5, na legenda | 1 tag de tópico |
| Tom | Estrutura da seção 2 | Direto: palavra-chave e pergunta logo no começo, sem fonte longa | Conversa: o texto se sustenta sem a imagem, termina em pergunta |
| Peça | Todas | Reels e carrossel em modo foto | Carrossel e estático (imagem junto), Reels opcional |

- **Reels e TikTok:** fala, texto na tela e legenda usam a **mesma palavra-chave** nos primeiros segundos.
  A plataforma entende o assunto quando os três concordam.
- **Threads:** a tag de tópico é uma só, escolhida entre `Nutrição`, `Nutricionistas` ou o tema clínico
  (`Diabetes`, `Obesidade`). O texto conta a cena em prosa curta; é a versão em que a legenda mais
  se parece com um post de texto.
- **Texto alternativo** (Instagram, configurações avançadas): uma frase descrevendo a imagem e o texto da capa.
  Ajuda acessibilidade e busca. Vai no campo `alt` do brief.

## 5. No brief

```json
"legenda": {
  "densidade": "explicativa",
  "instagram": "Primeira linha com a palavra-chave.\n\nCorpo.\n\nCTA.",
  "hashtags": ["#nutricionista", "#rotinadenutricionista", "#consultoriodenutricao"],
  "alt": "Descrição da capa para leitor de tela.",
  "tiktok": "Versão curta para o TikTok.",
  "tiktok_hashtags": ["#nutricionista", "#nutri"],
  "threads": "Versão em prosa, até 500 caracteres.",
  "threads_tag": "Nutrição"
}
```

- `python engine/tools/legenda.py checar briefs/X.json` aponta emoji, exclamação, palavra proibida, hashtags
  demais ou genéricas, número sem linha de fonte, tamanho fora da densidade e Threads acima de 500.
- `python engine/tools/legenda.py exportar briefs/X.json` grava `out/X-legenda.md` com cada versão pronta
  para copiar, e é esse arquivo que vai junto com os PNGs ou o MP4 na entrega.

## 6. Autochecagem

- A primeira linha faz sentido sozinha e tem a palavra que a nutri buscaria?
- A legenda repete o que a peça já disse? Se sim, corte.
- Todo número tem fonte? O CTA é o mesmo da peça?
- As 5 hashtags falam com nutricionista e com o tema desta peça, não de qualquer post?
- Leia em voz alta: soa sereno e direto, como o resto da Cauly?


---

# Roteirista (método)

_Fonte: `.claude/skills/roteiro/SKILL.md`_

# Roteiro (papel do roteirista)

Leia antes: `brand/brand.md` (voz), `brand/DORES.md` (cenas de dor), `docs/reels-modelos.md` (R1–R5),
`docs/ganchos.md` (o que já funcionou), `docs/legendas.md` (legenda e hashtags) e, para carrossel, `docs/carrossel-modelos.md`.

## Entrega (sempre neste formato)
1. **Modelo escolhido** (R1–R5 ou carrossel 1–6) e por quê, em uma linha.
2. **3 ganchos** de tipos diferentes, cada um com: frase falada (≤ 12 palavras), texto na tela (≤ 8 palavras),
   o que aparece no primeiro frame (com movimento).
3. **Roteiro com tempos**: uma linha por batida (2–6 s), colunas tempo · fala · texto na tela · imagem. Na imagem,
   dizer se é **motion** (qual cena de `docs/motion-cenas.md`, ou cena nova a criar) ou **b-roll**; b-roll em no máximo
   um terço das batidas, só para cena concreta do dia a dia.
4. **Fecho**: uma ação só (comentar ou mandar para uma colega).
5. **Legenda** (`docs/legendas.md`): densidade da peça, legenda do Instagram com até 5 hashtags, texto alternativo,
   versão TikTok (Reels) e Threads (carrossel). Vai para o campo `legenda` do brief.
6. **Pendências**: todo número sem fonte e toda afirmação que o fundador precisa confirmar.

## Como escrever para a voz do fundador
- Primeira pessoa ("a gente", "eu"), frases de até 15 palavras, uma ideia por frase.
- Escrito para ser lido em voz alta: sem parênteses, sem siglas, números por extenso quando falados.
- 30–60 s = 80–150 palavras faladas. Manifesto pode ir a 60 s; nunca acima de 90 s.
- Cada frase vira uma batida de imagem; marcar a palavra-pivô onde o corte cai.

## Regras que não quebram
- Dor sempre como cena concreta do `DORES.md`, nunca abstrata.
- Não citar concorrente pelo nome e não atacar. Falar da nutri, não do outro. (Exceção visual aprovada: em cena de comparação, os dois sistemas grandes podem aparecer como blocos nas cores verde/branco e amarelo/rosa/roxo, sem nome nem logo.)
- Número só com fonte. Sem fonte: tirar o número ou reescrever sem ele.
- Sem emoji, sem exclamação, sem "revolucionário", "transforme", "potencialize".
- O fim paga o que o gancho prometeu.
- Exemplo histórico ou cultural: só os de domínio público e conhecimento geral (ex.: Davi e Golias). Nunca usar
  marca, personagem protegido ou campanha de outra empresa.

## Lições aprendidas (atualizar a cada roteiro revisado)
- O gancho precisa dizer **o setor ou a nutri** nos 3 primeiros segundos. Metáfora sozinha ("Todo mundo conhece Davi e Golias") é abstrata demais: junte a metáfora ao contexto na mesma frase ("Todo mercado tem um Golias. Na nutrição, são dois.").
- Compare pelo menos 6 ganchos em clareza, tensão, curiosidade e força visual (nota 1–5) antes de escolher.
- Voz de fundador assume um lado ("Se os gigantes resolvessem isso, a gente nem existiria"); narrador só explica.
- Metáfora aberta no gancho tem que fechar no fim (a pedra do Davi vira a arma da Cauly).
- Em história ou metáfora, cada personagem fica fixo do começo ao fim (no manifesto, a **Cauly é o Davi**; a nutri entra do nosso lado por convite: "se você também não aceita"). Uma palavra-fio amarra o vídeo inteiro (ex.: "aceitar").
- Davi e Golias só como ditado: sem rei, pastor, pedra ou qualquer detalhe religioso. Alternativa laica: Leicester 2016 (5.000 para 1).
- Só usar dores que a Cauly resolve hoje; cada dor do início volta resolvida no trecho do diferencial.
- Diferencial dito como ganho que a nutri sente ("o prontuário fica pronto na consulta"), não como funcionalidade ("a consulta vira texto").
- Ambição sem dizer: nunca "não queremos ser gigantes" e sem reforçar o tamanho do adversário no fim. O antagonista sai de cena depois da virada e não volta.
- Fechamento de institucional = missão + convite, retomando a palavra do gancho e a cena de abertura (ex.: "Essa é a briga que a gente escolheu: nenhuma nutri fechando prontuário às dez da noite. Se essa briga também é sua, vem com a gente.").
- Não repetir a mesma palavra-chave no gancho ("dois... os dois").
- Cena da dor que abre o vídeo volta no chamado final (fecha o círculo).
- Voz, tela e som travam a mesma ideia nos 3 primeiros segundos; descrever os três no roteiro.

## Autochecagem antes de entregar
- O gancho para o dedo sem precisar de som?
- Dá para trocar a Cauly por outra marca e o roteiro continuar igual? Se sim, está genérico: reescreva.
- Cada batida tem uma imagem que muda? Alguma tela parada passa de 4 s?


---

# Regras do repositório

_Fonte: `CLAUDE.md`_

# Cauly Content Studio — instruções para o agente

Este repositório produz todo o conteúdo visual da Cauly (posts, carrosséis, posts animados, motion da
plataforma e vídeos narrados) **em código**, com uma única identidade. Funciona com Claude Code, Codex ou
qualquer agente que leia este arquivo / `AGENTS.md`.

## Antes de qualquer peça (obrigatório)
1. Leia `brand/brand.md` e `brand/MOTION.md`. Valores em `brand/tokens.css`.
2. Identifique a família com a skill `pauta-para-brief` (se o usuário não disse).
3. Use a skill da família em `.claude/skills/`.

## As 5 famílias
| Família | Template | Saída | Skill |
|---|---|---|---|
| Post estático | `templates/post-estatico` | PNG 1080×1350 | `post-estatico` |
| Carrossel | `templates/carrossel-editorial` (modelos 1, 2 e 6 em `briefs/modelos/`, guia em `docs/carrossel-modelos.md`) | PNGs 1080×1350 | `carrossel` |
| Post animado | `templates/post-animado` | MP4 4:5 ou 9:16 | `post-animado` |
| Motion no app | `templates/motion-app` | MP4 9:16 | `motion-app` |
| Vídeo narrado com b-roll | `templates/video-narrado` | MP4 9:16 + áudio | `video-narrado` |

## Fluxo padrão
pauta → brief JSON em `briefs/` (com o bloco `legenda`) → **mostrar o plano ao usuário** (copy, peça e legenda) → render →
`revisao-de-frames` → corrigir → `legenda.py checar` → entregar em `out/` a peça e `out/X-legenda.md`.

## Comandos
```
python engine/render.py still  templates/post-estatico --data briefs/X.json --out out/X.png
python engine/render.py slides templates/carrossel-editorial --data briefs/X.json --outdir out/X --sheet
python engine/render.py sheet  templates/<família>     --data briefs/X.json --out out/X-sheet.png [--every 0.5] [--from 9 --to 12]
python engine/render.py video  templates/<família>     --data briefs/X.json --out out/X.mp4 [--draft] [--audio voz.wav] [--music trilha.mp3]
python engine/tools/legenda.py checar briefs/X.json      # regras da legenda (docs/legendas.md)
python engine/tools/legenda.py exportar briefs/X.json    # out/X-legenda.md pronto para copiar
python engine/serve.py         # preview no navegador com play/scrub
```
- **Início de sessão (nuvem ou local):** rode `./setup.sh`. Ele instala o que falta, clona o acervo, cria os atalhos
  `assets/acervo` e `assets/fotos/pexels`, lista fotos de briefs que faltam no acervo e faz um render de teste.
- Carrosséis com slides `layout`/`title` (anteriores aos 6 modelos) são do template legado `templates/carrossel`;
  os atuais (`t`/`titulo`) usam `templates/carrossel-editorial`. Brief no template errado sai em branco.
- Na nuvem, a rede só libera npm, PyPI e GitHub: Pexels, Unsplash, CDNs e Google Fonts não baixam por script.
  Mídia nova entra pelo Chrome do Diogo e vai para o acervo.

## Fonte da verdade
O repositório **Cauly Video Studio** (`diogofnazare/cauly-content-studio`) é a referência canônica de marca
(`context/brand.md`), produto (`skills/cauly-platform-content/references/product-map.md`) e UI da plataforma
(réplicas em `src/projects/*`). Consulte-o antes de demos; em conflito, ele vence. Não importe código dele.

## Acervo de mídia (nunca no computador do Diogo)
Vídeos, fotos, músicas e referências ficam no repositório privado `diogofnazare/cauly-acervo`, clonado ao lado
deste (`../cauly-acervo`; atalho local `assets/acervo`). **Procure primeiro:** `python engine/tools/acervo.py buscar <termos>`.
Se nada servir: pesquise (Pexels, Pixabay sem Content ID, Unsplash) e siga a skill `baixar-midia`: baixe pelo navegador do Diogo, traga com
`device_stage_files`, rode `acervo.py adicionar ... --url --tags --desc`, depois `acervo.py salvar "msg"` e **apague o
arquivo da pasta Downloads do Diogo**. Pinterest e posts de terceiros vão só para `referencia/` (inspiração, nunca na peça).
Registre sempre o link de origem de cada arquivo.

## Regras que nunca quebram
- Nada de hex, fonte ou logo fora de `brand/`. Logo nunca redesenhado de memória.
- Tudo é função pura de `t` (`seek(t)`): sem transição CSS, timers, `Math.random`, `Date`.
- Número sem fonte → `"example": true`. Copy sem emoji, sem exclamação.
- Toda peça sai com legenda (`docs/legendas.md`): tamanho inverso ao quanto a peça já explica, CTA igual ao da peça,
  fonte de todo número, até 5 hashtags de nutricionista e do tema. Nada de #reels, #viral, #explore.
- Não diga "pronto" sem ter aberto e checado o PNG / contact sheet.
- Reels: motion próprio (cenários, objetos, metáforas, não só a interface) conta a história; b-roll só dá clima e
  ocupa no máximo um terço das batidas. Ver `docs/reels-modelos.md` e `docs/motion-cenas.md`.
- Músicas, fotos e b-roll só de fontes livres ou do próprio time. Nunca reaproveite marca, voz ou música de referência.

## Esforço sugerido (Opus)
Roteiro/brief: baixo · montar cenas: médio · revisão e polimento: alto · "faz tudo sozinho": máximo.
