# Padrão de edição com b-roll (07/11/2026)

Referência do Diego: vídeo do YouTube IUm5BYsTL8c, estudado quadro a quadro. A análise completa e 22 quadros estão no
cauly-acervo, branch `referencia/edicao-youtube-IUm5BYsTL8c` (`ANALISE.md`). É material de terceiros e serve só de
referência: nada dele entra numa peça. O assunto do vídeo não importa; o que vale é a **linguagem de edição**.

O que o Diego gostou: edição limpa, fundo claro com animações, texto que aparece rápido e vídeos encaixados no meio.
O que muda: fundo, fonte e motion seguem a Cauly. Vale para todo o rebranding, inclusive qualquer edição com b-roll.

Template: `templates/reels-broll`. Gerador: `engine/tools/geradores/briefs_b.py`. Pipeline: `engine/tools/geradores/refazer_b.sh`.

## Tradução para a marca

| Na referência | Na Cauly |
|---|---|
| Papel off-white com grade e vinheta | `--paper` → `--surface`, grade de 54 px em `--border`, vinheta suave |
| Preto com grade | `--night` com grade em `--ink-2` |
| Vermelho radial para impacto | musgo radial (`--moss` → noite) |
| Vídeo tingido de vermelho em tela cheia | b-roll em preto e branco tingido de musgo, com sombra nas bordas |
| Vermelho como cor única de destaque | musgo (`--moss`; `--green-soft` no escuro) |
| Setup itálico pequeno | Plus Jakarta Sans 500, minúsculas como falado. Sem itálico (regra da marca) |
| Título condensado em caixa-alta | DM Serif Display |
| Destaque itálico pesado | DM Serif Display em musgo, com traço que se desenha na palavra que conclui |
| Polaroide, sticker em meio-tom, card 3D | polaroide que cai, bilhete em perspectiva com anel desenhado, vídeo encaixado em moldura branca. Sem telas da plataforma |
| Pílulas vermelhas com pop | pílulas musgo (ou papel) com pop de 0 a 110 a 100% |

## Regras

1. **Um fundo por cena, alternando:** claro, escuro, claro, musgo... O b-roll em tela cheia entra no gancho e na virada.
2. **Cerca de 3 cenas a cada 10 s**, com algo novo na tela a cada segundo.
3. **Legenda dinâmica:** cada palavra entra no tempo em que é falada (fade de 0,2 s, sem deslizar nem escalar). O tempo
   vem do Parakeet sobre a narração inteira (`assets/audio/<r>/voz.palavras.json`). Um bloco de até 4 linhas por vez; o
   bloco some 0,16 s antes do corte.
4. **Duas faixas no 9:16:** texto no terço de cima (alinhado à esquerda) e objeto no meio (y 740 a 1390). Texto puro e
   b-roll em tela cheia ficam centralizados.
5. **Vídeo encaixado:** 810 px de largura, moldura branca de 10 px, canto reto, etiqueta musgo no canto (o assunto, nunca
   a fonte), entra em fade de 0,3 s começando 3% maior. Só o objeto se mexe; a cena fica parada.
6. **Transições:** corte seco na maioria; flash claro de 4 quadros; mergulho no escuro nas viradas; uma fusão por vídeo.
   Nada de zoom de transição, whip ou shake.
7. **Som:** trilha baixa constante (-20 dB) e efeito só na troca de cena (whoosh no flash, grave no mergulho e no musgo,
   pop nas pílulas, estalo na polaroide). Nunca um efeito por palavra.
8. **B-roll:** só de fonte livre (Pexels, Pixabay) ou do time, sempre do acervo e com link de origem. Fica no máximo um
   terço das cenas; o resto é motion próprio (polaroide, bilhete, pílulas, texto).

## Revisão do Diego (07/11/2026, 01:10)
Gostou do fundo e de como a legenda aparece. Ajustes que viraram regra:
- **Mídia casada com a fala:** cada vídeo, foto e fundo ilustra literalmente a frase daquele trecho. Pode buscar na
  internet (Pexels, Pixabay) ou gerar no ChatGPT. Processo na skill `.claude/skills/midia-por-fala` e lista por cena
  em `briefs/reels-broll/<nome>.midia.md`.
- **Legenda enxuta:** no máximo 2 ou 3 linhas curtas por tela; a voz pode dizer mais do que a tela mostra
  (no gerador, palavra com `-` na frente é falada mas não aparece). Ex.: "a gente está selecionando poucas nutricionistas
  pra testar o que estamos construindo" vira "selecionando / poucas nutricionistas" e depois "pra testar."
- **Objeto de verdade:** anotação é uma folha de caderno com pauta, margem, sombra em camadas e letra que se escreve na
  hora (`tipo: nota`, linhas com `at`), com o anel desenhado na palavra-chave. Retratos entram como polaroides que caem
  uma a uma (`tipo: polaroides`).
- Clipes horizontais funcionam melhor no encaixe (810×620); vertical só se o assunto estiver no centro.
- **Convite no direct de verdade (07/11, 02:06):** o fecho mostra o direct do Instagram num celular (`tipo: direct`,
  componente `templates/_shared/insta-dm.js`, cores `--ig-*` em brand/tokens.css): conversa com a Cauly aberta, teclado
  aberto, "Quero testar" digitado letra a letra, "Enviar" em azul, balão roxo-azul e "Enviado". Som de teclas e de envio.
- **Área útil do Reels (07/11, 02:44):** tudo que precisa ser lido fica entre y 230 e 1415 (nada nos cantos de cima nem
  na faixa de baixo, onde fica a interface do Instagram), inclusive o celular inteiro. A logo do fim fica no centro (y 880).
- **Música presente:** trilha de piano que cresce (`kulakovka-inspiring-piano-cinematic-trailer`), ~12 dB sob a voz,
  subindo nas pausas; antes estava a -20 dB e quase não se ouvia.
- **Som de legenda (07/11, 03:28):** "tóc" curto (`texto` em sfx.py) quando entra a palavra de destaque em musgo, e um sopro
  agudo (`marca`) quando o traço se desenha. Não em toda linha: só nos destaques e nunca a menos de 0,45 s de outro som
  de cena. Trilha padrão: Esperançosa (`kulakovka-hopeful`), ~12 dB sob a voz.

## Sons gravados (07/11, 14:10)
Estudo de 5 Reels do @jeffoeditor e da referência do YouTube (cauly-acervo, branch `sons/2026-11-07-epidemic-vozes`,
`ESTUDO-SOM.md`): a legenda palavra a palavra entra seca; só a palavra-chave ganha um pop curto; troca grande de cena
leva whoosh com grave; riser (1,5 a 3 s) só antes da virada; objeto em cena usa o som real dele; trilha 12 a 20 dB
sob a voz. O Epidemic Sound exige assinatura (conta grátis não baixa), então a biblioteca é do Pixabay (Pixabay
Content License, sem Content ID): 42 efeitos em `assets/acervo/sfx/pixabay/` (pop, click, swish, whoosh, riser, gear,
shutter, objeto, celular, ambiente), com link e autor no `catalogo.json`.
`sfx.py` usa a biblioteca por padrão (tabela `LIB`: tipo do brief → arquivo; pico alinhado ao momento do evento e
volume casado com o som gerado); `--sons codigo` volta aos sons gerados. Os dois ambientes ainda não foram ouvidos:
conferir se não há voz ao fundo antes de usar.

## Reels de 20 a 30 s, duas vozes e sons por destaque (07/11, 14:38)
- Estrutura em 4 tempos (gancho 0-3 s, história 3-15, ferroada 15-19, fecho 19-28), 65 a 80 palavras. Doc:
  https://claude.ai/artifact/49G5jxzNHN5W74PfQNXhDw
- Voz e ponto de vista (Diego, 07/11 20:08, substitui Will + Roberta/Keren): **uma voz só, Will** (ElevenLabs CstacWqMhJQlnfLPxRG4), sempre
  **narrador que observa a dor de fora**, em 3ª pessoa ("a nutricionista", "a paciente nova", "a outra"). Nunca a nutri
  falando da própria dor em 1ª pessoa. Sem nomes de pacientes. Pronome sempre com dono claro (o revisor confere).
- Som da legenda por tipo (briefs_b.py → sfx.py): palavra comum seca; primeira linha grande do bloco `linha`
  (sopro baixo); palavra em musgo `texto` (pop-minimal); musgo terminando em "?" `pergunta` (pop duplo); traço
  `marca` + `conclui` (pop tonal no fim); itens em sequência com `st` (meio tom acima a cada item). Um som de legenda
  a cada 0,35 s no máximo, e nenhum a menos de 0,45 s de uma troca de cena.
- Card girando (`giro` na cena: `{src, at, x, y, w, rot, vel, sai}`): quadrado com foto, entra com pop e gira devagar.
  Padrão no canto de baixo do vídeo encaixado (x 820, y 1210, 180 px), dentro da área útil.
- **Plano alimentar entregável (Diego, 07/11 15:03, referência para os próximos):** objeto `plano` do reels-broll. É a página
  impressa que a paciente recebe, nunca tela de sistema: rótulo "Plano alimentar", nome em serifa, refeição com itens,
  ícone desenhado por item (ovo, pao, copo, fruta, xicara), quantidade com gramas/ml e linha pontilhada, observação de troca.
  O item da história ganha marca-texto musgo (`grifa: t`), com o card girando da foto do alimento preso no canto.
  Exemplo pronto: `PLANO_JULIA()` em `briefs_b.py`.

### Objetos `ficha` e `duvida` (Diego, 07/11: referência junto com o `plano`)
- **ficha**: anotações da consulta em papel, campos alinhados (rótulo pequeno em caixa alta à esquerda, valor escrito à
  mão que aparece no `at` de cada campo). Campos sem `val` ficam vazios de propósito: é o contexto que faltou. `canto`
  escreve uma palavra solta no pé da folha e o `anel` a circula. Uso: mostrar o contexto clínico que a nutri tinha (ou não).
- **duvida**: cartão de decisão na hora de prescrever. Cabeçalho (`rotulo`) com o círculo "?" (`q`), opções empilhadas com
  caixa de seleção, título em serifa e consequência em uma linha (`sub`). Cada opção entra no seu `at`; o foco alterna
  pelos tempos de `alt` (tick em cada troca) e é solto em `solta`. Nada jogado solto na tela: a dúvida é sempre esse cartão.

### Objetos `busca` e `perde` (Reels "Dez anos", 07/11)
- **busca**: a informação espalhada. Cartões de papel tortos (`itens`: ic email/audio/caderno/exame, tit, sub, onda, at, x, y, rot)
  entram quando a voz nomeia o lugar; a lupa musgo (`lupa`: [{at, i}]) salta de um cartão para o outro e acende o cartão em que está.
- **perde**: anotações de anos diferentes (`itens`: ano, txt, at, y, x, rot, cai, dx, gira) empilham e, no `cai`, escorregam,
  desfocam e somem: a história da paciente se perdendo no tempo. Par com a `ficha`: vazia na dor, completa no desejo.

### Balões, luz de janela e linha que falta (Reels "Três linhas", 08/11)
- **falas** (na cena): balões pequenos em serifa com o que a paciente contou (`{txt, x, y, rot, at, cai, dx, gira, k}`): pipocam
  com pop e, no `cai`, escorregam, desfocam e somem. Bom para "ela contou tudo" contra o pouco que ficou no papel.
- **luz** (na cena): `{de, ate, escurece}` sombra de janela que atravessa a cena devagar e escurece um pouco: o tempo passando
  sem relógio nem hora.
- **nota**: `iguais` (todas as linhas no mesmo tamanho), `vazia: {at, sai, linha}` (linha tracejada musgo pulsando onde falta
  algo) e linha com `k: 1` escrita em musgo (a que faltava).
