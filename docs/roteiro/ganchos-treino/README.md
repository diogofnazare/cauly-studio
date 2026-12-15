# Treino de ganchos (capas de até 3 linhas)

Pedido do Diego (17/11/2026, 21h22): rodadas de 50 capas-gancho que ele valida como bom ou ruim, para aprender o
que funciona. Meta: 5 rodadas (250 ganchos). Página de voto: https://claude.ai/artifact/JotMyy4gmfsPRgF9BHSCMr
(votos no banco da página, coleção `votos`, ids r<rodada>-<nn>; ler com ArtifactData list).
Depois de cada rodada: ler os votos e as notas, escrever aqui o que ficou (padrões bons, padrões ruins) e gerar a
rodada seguinte a partir disso. Os aprovados vão para docs/roteiro/ganchos.md (banco).

Ponto de partida aprovado (17/11): "“Nem sei se importa.” Importava." e "O mais importante ela contou na saída."

## Rodada 1 (17/11, 49 votos: 18 bons, 31 ruins, sem notas)
Bons: 1 "“Não tomo nada.” Até a consulta." · 2 "O questionário dizia uma coisa. A paciente, outra." · 4 "Ela voltou depois de
um ano. Você lembra de quê?" · 5 "Um ano depois, ela marcou retorno." · 6 "Ela lembra de tudo que te contou. E você?" ·
9 "A anamnese dela está em quantas abas?" · 11 "Ela tinha contado. Só não estava no lugar certo." · 13 "Olhar para ela
ou anotar o que ela diz?" · 19 "Ela não desmarcou. Só não voltou." · 20 "Ninguém marcou o retorno dela." · 21 "O plano
estava perfeito. Ela parou na primeira semana." · 26 "“Mas eu já te falei isso.”" · 29 "Tudo o que ela pediu não cabia
no mesmo plano." · 39 "“Nem sei se importa.” Importava." · 41 "“Ah, esqueci de te falar...”" · 47 "Onde está o que a sua
última paciente contou?" · 48 "Qual paciente você não vê há três meses?"
Padrões que ganharam: fala literal da paciente entre aspas (4 de 5); pergunta sobre a paciente DELA; a paciente fazendo o
contrário do esperado; lacuna do retorno depois de um ano.
Padrões que perderam: números na capa (40 dias, terceira consulta, seis meses); IA; gravação; "você soube no retorno"
(fórmula); nomes para conceitos ("O minuto da porta", "a paciente do questionário"); palavras de sistema (lista,
renovação, acompanhamento); "Se você já..." (pertencimento); listas. "O mais importante ela contou na saída" foi
aprovado no chat e reprovado na banca (perde para a versão com fala).

## Rodada 2 (17/11, 50 votos: 16 bons, 34 ruins)
Bons: "Você lembra o que eu te falei da última vez?" · "Lembra daquilo que eu te contei?" · "Eu te falei isso na primeira
consulta." · "Não sei se é importante, mas..." · "Desculpa, fiquei sem graça de falar na consulta." · "Voltei. Você lembra
de mim?" · "Ah, uma última coisa..." · "A sua paciente contou tudo no questionário?" · "Ela contou tudo. Só que não na
consulta." · "Ela voltou contando tudo de novo." · "Estava anotado. Só não estava na sua frente." · "Olhar para ela ou
para a tela?" · "Ninguém perguntou como ela estava." · "Faltou uma pergunta no questionário." · "Já te falei isso,
lembra?" · "Ah, mas isso não deve ser nada."
Padrões: a paciente cobrando a memória da nutri ganha sempre (6 de 6 nas duas rodadas); a fala da saída que minimiza
ganha sempre (6 de 6); "contou, mas não chegou" sem dizer onde ganha. Perdem: detalhe clínico dentro da fala (remédio,
tireoide, vitamina, leite, rim: 0 de 7), paciente que desanima ou some (quase todos), pensamento da nutri entre aspas
(0 de 4), uma palavra só ("Ela sumiu"), perguntas sobre "quantas" ou "quem foi a última".
Rodada 3: só variações das seis famílias vencedoras, com três testes do limite cobrança x culpa.

## Encerrado na rodada 2 (17/11/2026)
Diego: "vamos manter só até a rodada 2". A rodada 3 (rodada-3.html) foi gerada mas não votada. Os padrões das rodadas 1 e 2
viraram os ganchos dos cinco roteiros em docs/roteiro/testes/2026-11-17-cinco-carrosseis-modelo-2.md.
