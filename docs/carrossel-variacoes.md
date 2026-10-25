# Variações dos modelos 1, 2 e 6

Os modelos continuam sendo três: **1 · foto com legenda**, **2 · duas fotos** e **6 · manchete com foto**
(`docs/carrossel-modelos.md`). O modelo define a linha editorial: fonte, margens, rodapé, cores, onde fica o texto e
o tom da copy. A **variação** troca só o arranjo da imagem ou a forma de mostrar a informação, para o feed não ficar
repetitivo.

Todas as variações estão no mesmo template (`templates/carrossel-editorial`). Os briefs de referência ficam em
`briefs/variacoes/1-variacoes.json`, `2-variacoes.json` e `6-variacoes.json`, e as pranchas em `out/variacoes/pranchas/`,
geradas por `engine/tools/prancha_variacoes.py`.

## Como o agente escolhe (passo a passo)

1. **Escolha o modelo pelo conteúdo** (tabela da skill `carrossel`): cena ou rotina vai para o 1, pares de cena para o 2,
   dado clínico, notícia ou número com fonte para o 6.
2. **Escreva o roteiro slide a slide usando o slide base do modelo.** O base é a espinha: metade ou mais dos slides do miolo.
3. **Procure no roteiro os slides em que a informação tem forma própria** e troque só esses pela variação da tabela
   abaixo. A pergunta é sempre: "o que esta frase está mostrando?".
4. **Confira as regras de ritmo** (no fim deste arquivo) e mostre o plano ao usuário com o nome da variação em cada slide.

## Modelo 1 · Foto com legenda

Legenda branca: bloco `a` no topo à esquerda e bloco `b` embaixo à direita, um curto e outro longo. Destaque `**...**`.

| Variação | `t` | A informação é... | Exemplo de frase | Campos |
|---|---|---|---|---|
| Base | `legenda` | uma cena | "21h. O plano alimentar dela ainda está em branco." | `foto, foco, a, b` |
| Sequência | `sequencia` | tempo passando na mesma cena | "22h. A última paciente saiu às 18h." | `fotos[3]{foto,foco}, a, b` |
| Detalhe marcado | `anotacao` | um detalhe que passa batido | "Ela mandou a foto do almoço às 12h40." | `foto, marca{x,y,rx,ry,giro}, a, b` |
| Linha do dia | `linha` | como as horas se distribuem | "As consultas acabam às 15h." | `foto, horas[2], blocos[[de,ate,nome,tom]], kicker, a, b` |
| Moldura | `moldura` | memória, relação, algo que a paciente contou | "Ela contou do almoço com a mãe." | `foto, escuro, a, b` |
| Lista riscada | `lista` | várias tarefas da rotina (feitas e pendentes) | "O que ficou para depois das 20h." | `foto, itens[[texto, feito]], a, b` |
| Mockup | `legenda` + imagem de `templates/mockup` | uma mensagem, um bilhete, uma tela da Cauly | ver `docs/carrossel-modelos.md` | `veu` |

Onde cada coisa fica: o texto `a` ocupa o topo (até y 330), o `b` o rodapé (acima de y 1150). Tudo o que não é
legenda (círculo, diagrama, lista, moldura, mockup) mora na faixa do meio, y 420 a 990, e não encosta em nenhum texto.

## Modelo 2 · Duas fotos

Legenda amarela, curta, sem destaque verde, no pé de cada foto; corte branco de 6 px entre as fotos. As fotos de um
mesmo slide têm a mesma família de cor; com 3 ou 4 fotos de origens diferentes, use `"unificar": true`.

| Variação | `t` | A informação é... | Exemplo | Fotos |
|---|---|---|---|---|
| Base | `duas` | antes e depois, causa e efeito | "15h10. A paciente saiu, mas o WhatsApp continua." | 2, em cima e embaixo |
| Lado a lado | `lado` | dois momentos do mesmo gesto | "Na consulta, você anota tudo." / "À noite, tenta entender o que anotou." | 2 verticais |
| Quatro quadros | `quatro` | algo espalhado em vários lugares | "Nas mensagens", "No caderno", "Na planilha", "No post-it" | 4 |
| Mosaico | `mosaico` | o plano e o que aconteceu com ele | "O plano que você montou na terça." | 1 grande + 2 |
| Plano e detalhe | `detalhe` | ampliar algo que estava na imagem | "A anotação da consulta de março." | a mesma imagem 2 vezes, `zoom` e `quadro` |
| Três tempos | `tres` | três horas, dias ou fases | "7h. O dia ainda é seu." | 3 colunas |

Todas usam `fotos: [{foto, foco, leg}]`. Legenda de 1 a 2 linhas; em 3 e 4 fotos, de 2 a 5 palavras.

## Modelo 6 · Manchete com foto

Rótulo pequeno em caixa alta, título em DM Serif, apoio curto e **fonte sempre na tela** (`fonte`).

| Variação | `t` | A informação é... | Regra do dado |
|---|---|---|---|
| Base | `manchete`, `fototexto`, `numero` | um número que se explica sozinho | número + frase + fonte |
| Meia página | `meia` | um número ligado a algo concreto (prato, rotina) | idem |
| Régua | `regua` | uma faixa ou um alvo comparado a uma referência | cada valor da régua com fonte |
| Gráfico de barras | `barras` | 3 a 5 valores comparáveis | mesma fonte e mesma unidade para todas as barras; uma em destaque (`true`) |
| Linha do tempo | `fluxo` | fases, etapas, antes/durante/depois | 3 a 4 etapas; destaque em uma só |
| Recorte | `recorte` | uma notícia ou um artigo saiu | print real da página |
| Notícia com foto | `noticia` | a notícia, com a cena do tema | idem |
| Objeto 3D | `objeto` | uma coisa concreta: data, calendário, documento | sem texto sobre o objeto |

### Notícias e prints
- O slide final usa o **print real** da página (`"print": "assets/acervo/..."`), sem editar o conteúdo do print.
  O print entra no acervo com o link e a data (`acervo.py adicionar ... --url`), e o veículo e a data vão no campo `fonte`.
- Sem print, `veiculo` + `manchete` + `autores` compõem o recorte com o **título exato** da fonte (`==trecho==` marca
  uma parte do título). Nunca resuma nem traduza dentro do recorte; a leitura da Cauly vai no `apoio`.
- Não use notícia de concorrente nem cite concorrente.

### Gráficos e diagramas
- Só com dado real e fonte na tela. Ilustrativo (horas de um dia, por exemplo) leva o `kicker` "Exemplo".
- No máximo 5 barras ou 4 etapas. Uma cor de destaque (moss), o resto preto no branco ou branco no preto.
- O número aparece escrito na barra; nada de eixo com escala inventada.
- Rótulos em Plus Jakarta, sem caixa colorida, sem ícone.

## Ritmo (o que impede a cara de template)
- Por carrossel: no máximo **duas variações diferentes**, e nunca a mesma em dois slides seguidos.
- Capa e fim seguem iguais ao modelo base.
- A mesma variação não aparece no slide 2 de dois carrosséis seguidos da grade.
- No modelo 1, a lista riscada e a linha do dia valem uma vez por carrossel. No modelo 6, recorte ou notícia abre o tema
  (slide 2 ou 3) e o gráfico ou a régua vem depois, para provar.
- Fotos de uma mesma cena em ângulos diferentes ajudam a dar continuidade (sequência, três tempos, plano e detalhe).

## O que nunca muda
Fontes, cores de `brand/tokens.css`, rodapé `@caulyapp` + seta, sem itálico, sem emoji, sem exclamação, número só com
fonte, texto nunca encostando em objeto, fotos só de fontes livres ou do time.
