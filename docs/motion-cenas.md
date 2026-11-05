# Cenas de motion (templates/reels-dinamico)

> **Escopo em vigor desde 02/11/2026: `docs/escopo-dores.md`.** Todo conteúdo trata só de duas dores (sem o contexto
> clínico da paciente na hora de prescrever; a prescrição demora demais). Nada de tela da plataforma, exames ou outros temas.
> Fecho padrão: "Você também tem esse problema? A gente quer resolver isso." + convite para testar no direct.
> Onde este arquivo disser outra coisa, vale o escopo.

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
| `relogio` | Relógio analógico desenhado em código (claro ou escuro): o ponteiro corre de `h0` a `h1` e para exatamente na hora dita (ex.: 18h → 22h), com a fatia das horas extras crescendo | Dor com horário ("faz parte da rotina", "às dez da noite"); hora final sempre igual à da fala | `h0`, `h1`, `tarr`, `lines` |
| `caos` | Cards genéricos (planilha, caderno, mensagens, PDF, agenda) surgindo espalhados e ligados por linhas tracejadas | "Informação espalhada", "cinco lugares", ferramentas demais | `pops: [t…]`, `tlinks`, `lines` |
| `ordem` | Os mesmos cards voam para o centro e viram o Resumo clínico real | Virada do caos para a Cauly (momento-herói) | `tmerge`, `shake`, `img` |
| `onda` | Gravando + ondas de voz + transcrição aparecendo palavra a palavra | "A Cauly escuta / transcreve" | `transcript: [{who,t,at}]` |
| `crowd` | Multidão de pontos olhando para o gigante; um ponto sai da fila e vira a folha da Cauly | Metáfora de "todo mundo aceitou / alguém não aceitou" | `tstep`, `tleaf`, `lines` |
| `type` + `strikeAt` | Tipografia cinética; risca uma frase e entra a nova (word-swap) | Antes × depois, correção de crença | `lines: [{t, at, strikeAt, dimAt}]` |
| `screen` | Tela real da plataforma flutuando em 3D, com cortes e zoom | Mostrar a funcionalidade de verdade | `src`, `cuts`, `zoom` |
| `clareia` | Folha da Cauly no escuro, cercada pelas frases de dor apagadas; a luz abre a partir dela, cobre a tela e dissolve cada frase que alcança | Virada da dor para a Cauly (a Cauly traz clareza) | `tlight`, `dlight`, `words`, `lines` |
| `cena` (`scene: hook`) | Relógio digital grande vira 19:59 → 20:00, a luz da sala apaga e o relógio encolhe para o canto | Gancho com horário | `tflip`, `tcorner`, `from`, `to` |
| `cena` (`sala`) | Sala desenhada: família no sofá com a luz da TV; uma pessoa levanta, vai para a mesa e o notebook abre | "A família vai pro sofá, você vai pra mesa" | `tmove: [t0, t1]`, `topen` |
| `cena` (`agenda`, `busca`, `pront`, `msg`, `domino`, `extrato`) | Objetos da noite de trabalho: agenda do dia, e-mail × WhatsApp com lupa, exames achados + prontuário com campo vazio, mensagem chegando no celular, agenda em dominó soltando mensagens "esperando resposta", extrato ao lado da planilha com a busca percorrendo | Cada frase de uma cena de dor com ferramenta espalhada | ver brief `2026-10-25-domingo-20h-reels.json` |
| `cena` (`fecha`, `barra`, `seis`) | Notebook fechando com impacto; barra 20h–23h quase toda "procurando"; seis cards espalhados, ligados, com contador até 6 | Fecho da dor: tempo perdido e "seis lugares" | `tclose`, `tfill`/`tproc`, `tscatter`/`tcount` |
| `cena` (`blocos`, `notas`, `plano`, `zap`, `mesa`, `metade`, `janelas`) | Reels "Uma hora de consulta": bloco de 1h da consulta e bloco de 3h do plano que cresce e empurra o outro; anotações com uma palavra marcada sem contexto e um "?"; plano alimentar que preenche, ganha quantidades e troca refeições de lugar, com o exame piscando no canto; WhatsApp com o exame e três conversas esperando (contador) que são respondidas; mesa onde agenda, nota fiscal (pendente → emitida) e post (adesivo "depois") vão para a pilha; a pilha sai e o plano está lá, aberto, pela metade; todas as janelas em volta do plano, arrumadas em grade e empilhadas em cima de uma pessoa só | Dor de rotina encadeada (um problema puxa o outro), sem relógio | ver brief `2026-10-27-uma-hora-de-consulta-reels.json` |
| `cena` (`dia`, `conversa`, `prato`, `note`, `iceberg`) | Reels "Mas hoje você nem tem paciente": agenda do dia com linhas "livre" que se enchem de tarefas (e agenda de amanhã com marca "não revisado"); conversa de WhatsApp com texto, arquivo destacado e áudios; prato de almoço com vapor que esfria no "já vou"; notebook com janelas se acumulando; iceberg em que só a consulta aparece e a câmera desce até o resto | Diálogo de casal; a fala do marido sai em balão na legenda (campo `voz: "marido"` no `vo`) | ver brief `2026-10-27-nem-tem-paciente-reels.json` |
| `cena` (`iachat`, `escada`, `encaixa`, `conta`, `anamnese`, `lugar`, `dentro`) | Reels "Parei de prescrever com IA": chat de uma IA (sem marca) com o pedido, que fecha num corte seco; escada de 4 degraus no topo (amarelo "?" quando falta algo, verde "✓" quando a nutri resolve) com o chat embaixo (mensagens, arquivos, plano com riscos, texto corrido); texto corrido recortado e encaixado no modelo, porções e PDF; barras "IA, um minuto" × "Eu, o resto"; duas anamneses lado a lado; consultório de um lado e a IA solta do outro, que começa do zero; a IA dentro da ficha (claro, etiqueta "Conceito"), sugestão no modelo, nutri edita e envia | Dor de ferramenta que começa do zero; conceito ainda não lançado | ver brief `2026-10-28-parei-de-prescrever-ia-reels.json` |
| `cena` (`antes`) + `festa` com `rec` + `end` com `quem` | Reels "A consulta não acabou": gancho com o bloco "Consulta 1h" já caindo no frame 0 (a hora corre dentro dele) e, em "muito antes", os blocos do que vem antes (WhatsApp, pagamento, Instagram, dúvidas) batendo de lado, alternando, até empilhar; o texto fica no topo e os blocos nunca o cruzam. `festa` aceita `rec` (selo REC com contador) e fala opcional. `end` aceita `quem` ("Fundador da Cauly") para marcar a troca de personagem | Gancho de "parece pouco, mas é muito"; virada de narradora para fundador | ver brief `2026-10-29-consulta-nao-acabou-reels.json` |
| relógio do canto | Pílula "DOM 20:40" no canto superior direito, os minutos correm até cada horário falado e ela pulsa (com tique) | Reels que contam uma noite hora a hora | brief: `clock: [{at, h}]`, `clockOn: [t0, t1]` |
| `end` | Frase final + logo + @caulyapp sobre vídeo escurecido, ou fundo claro com `theme: light` | Fechamento | `t`, `src`, `theme` |

`end` também aceita `t2` + `at2` (segunda frase que substitui a primeira, ex.: convite depois da pergunta), `tlogo` e `campo` (campo de comentário com cursor piscando, para CTA de comentário).

**Escuro para claro (decisão do Diogo, 25/10/2026):** dor, Golias e rotina pesada ficam no escuro; a partir da
primeira vez que a Cauly entra como solução, o vídeo vira claro e fica claro até o fim (cenas com `theme: light`, fecho
claro), mas o fecho fica na cena da cortina com o amanhecer e a logo clara (o Diogo preferiu à tela branca). A virada é uma cena de motion (`clareia`), nunca um corte seco. A sensação é de clareza e
alívio: fundo branco arejado, peso que se dissolve, folha que respira. Linhas que se desembaraçam foram testadas e reprovadas (abstratas demais). Na virada entra uma explosão de luz:
flash curto, estilhaços saindo da folha, tremor e som de subida com estrondo (`sfx.py`). Fecho com muito texto
foi reprovado: "Nenhuma nutri às 22h." sobre o clipe da luminária ficou (menos palavras ajuda mais).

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

## Motion 2: dor contada em código (31/10/2026)
Pedido do Diego: menos imagem pronta (ChatGPT, Pexels) e mais motion feito em código. A dor da nutri vira
objeto animado; a imagem pronta fica só de apoio pontual. Cenas em `templates/reels-dinamico/cenas-motion.js`,
cores em `brand/tokens.css` (`--obj-*`):

| Cena | Conta | Opções principais |
|---|---|---|
| `form` | cadastro repetitivo, campo com erro | `campos[{l,v,at,cps}]`, `teclas`, `erros`, `contador` |
| `teclas` | Ctrl+C / Ctrl+V sem fim | `seq[{at,k}]`, `rotulo`, `vezes` |
| `planilha` | fórmula que quebra (#REF!) | `rotulos`, `linhas`, `formula`, `celulas`, `quebra` |
| `confirma` | confirmações uma a uma no WhatsApp | `linhas[{nome,at,ok,resp}]`, `foco` |
| `cadeira` | paciente que não veio | `tluz` |
| `apps` | rotina espalhada em seis apps | `cards[{tipo,rotulo,at}]`, `leque`, `aviso` |
| `pdfcel` | plano em PDF ilegível no celular | `zoom`, `print`, `galeria` |
| `pdfvoa` | PDF que some na pasta Downloads | `arquivo`, `pasta`, `tbaixa`, `trenomeia`, `tpasta` |
| `dados` | dados soltos, gráfico vazio | `pontos[{onde,rotulo,v,at}]`, `tgraf` |
| `repete` | o mesmo texto digitado de novo | `frase(s)`, `vezes`, `rotulo(s)` |

Estrutura dos Reels "dor + plataforma": dor em 2–3 cenas de motion → virada em tipografia → recurso real da
Cauly na `tela` (demo) → `comenta` → fecho. Cards com formulário ficam em y ≥ 420 para o texto não encostar.

## Escopo das duas dores (02/11/2026, `docs/escopo-dores.md`)
| Cena | Conta | Opções principais |
|---|---|---|
| `fala` | a paciente conta a rotina na consulta: avatar com a inicial (sem foto), anéis, onda de voz e balões com o que ela disse | `nome`, `sub`, `ini`, `y`, `falas[{t,at}]`, `tcala`, `marca{i,at}` |
| `direct` | fecho padrão do escopo: fileira de iniciais (algumas selecionadas) e conversa de direct com o perfil da Cauly, "Quero testar" digitado e enviado | `titulo`, `t2`/`at2`, `nutris`, `sel`, `tsel`, `msg`, `ttoque`, `tdig`, `tenvia` |
| `apps` com `linhas` | cards com conteúdo próprio; tipos novos `memoria` (nuvem borrada, escura) e `plano` (refeições) | `cards[{tipo, rotulo, at, linhas}]` |
Exemplos: `briefs/2026-11-02-d1-o-que-ela-contou-reels.json` e `briefs/2026-11-02-d2-um-plano-so-reels.json`.
