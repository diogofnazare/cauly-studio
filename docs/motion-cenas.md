# Cenas de motion (templates/reels-dinamico)

Regra de uso: **vídeo do Pexels para clima, motion desenhado em código para contar a história.**
Sempre que a fala descreve algo abstrato (um conceito, um processo, uma comparação, o produto trabalhando),
a cena é motion, não b-roll. B-roll entra quando a fala é uma cena do dia a dia (noite, teclado, relógio).

| Cena (`kind`) | O que mostra | Quando usar | Campos principais |
|---|---|---|---|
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
