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
| `relogio` | Relógio analógico desenhado em código (claro ou escuro): o ponteiro corre de `h0` a `h1` e para exatamente na hora dita (ex.: 18h → 22h), com a fatia das horas extras crescendo | Dor com horário ("faz parte da rotina", "às dez da noite"); hora final sempre igual à da fala | `h0`, `h1`, `tarr`, `lines` |
| `caos` | Cards genéricos (planilha, caderno, mensagens, PDF, agenda) surgindo espalhados e ligados por linhas tracejadas | "Informação espalhada", "cinco lugares", ferramentas demais | `pops: [t…]`, `tlinks`, `lines` |
| `ordem` | Os mesmos cards voam para o centro e viram o Resumo clínico real | Virada do caos para a Cauly (momento-herói) | `tmerge`, `shake`, `img` |
| `onda` | Gravando + ondas de voz + transcrição aparecendo palavra a palavra | "A Cauly escuta / transcreve" | `transcript: [{who,t,at}]` |
| `crowd` | Multidão de pontos olhando para o gigante; um ponto sai da fila e vira a folha da Cauly | Metáfora de "todo mundo aceitou / alguém não aceitou" | `tstep`, `tleaf`, `lines` |
| `type` + `strikeAt` | Tipografia cinética; risca uma frase e entra a nova (word-swap) | Antes × depois, correção de crença | `lines: [{t, at, strikeAt, dimAt}]` |
| `screen` | Tela real da plataforma flutuando em 3D, com cortes e zoom | Mostrar a funcionalidade de verdade | `src`, `cuts`, `zoom` |
| `clareia` | Folha da Cauly no escuro, cercada pelas frases de dor apagadas; a luz abre a partir dela, cobre a tela e dissolve cada frase que alcança | Virada da dor para a Cauly (a Cauly traz clareza) | `tlight`, `dlight`, `words`, `lines` |
| `end` | Frase final + logo + @caulyapp sobre vídeo escurecido, ou fundo claro com `theme: light` | Fechamento | `t`, `src`, `theme` |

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
