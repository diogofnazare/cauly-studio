# Roteiros dos Reels d1-d2 (02/11/2026), escopo de duas dores (docs/escopo-dores.md). Uma frase por batida.
# gap = respiro depois da frase (s); a virada e o fecho ganham respiro maior.
R = {
"d1": ("o-que-ela-contou", [
 ("A paciente te contou tudo na consulta.", .25),
 ("Só que você não prescreve na consulta.", .3),
 ("Prescreve depois, com o plano aberto,", .15),
 ("e o que ela contou ficou espalhado: no caderno, no WhatsApp, na sua memória.", .3),
 ("Aí bate a dúvida: o problema com o leite era intolerância, ou ela só não gostava?", .6),
 ("No fim, você prescreve com o que deu pra lembrar.", .6),
 ("Você também tem esse problema? A gente quer resolver isso.", .35),
 ("A gente está selecionando poucas nutricionistas pra testar o que estamos construindo.", .25),
 ("Quer testar? Chama a gente no direct.", 0)]),
"d2": ("um-plano-so", [
 ("A consulta da Marina acabou faz tempo.", .2),
 ("O plano dela, não.", .3),
 ("Você abre o modelo de outra paciente,", .12),
 ("troca o café da manhã, refaz as quantidades, confere na tabela,", .15),
 ("e quando parece que fechou, lembra que ela não come de manhã.", .2),
 ("Aí refaz o dia inteiro.", .6),
 ("E isso foi um plano só. Os outros da semana continuam esperando.", .6),
 ("Você também tem esse problema? A gente quer resolver isso.", .35),
 ("A gente está selecionando poucas nutricionistas pra testar o que estamos construindo.", .25),
 ("Quer testar? Chama a gente no direct.", 0)]),
}

# d3/d4 (03/11/2026): rascunho da pauta 4c, esperando o Diego validar o modelo editorial antes de gerar a voz.
# O convite já usa "o que estamos construindo" (correção do Diego, 02/11).
# Ficam fora de R até ter voz (os geradores leem assets/audio/<r>/voz.frases.json de tudo que está em R).
RASCUNHO = {
"d3": ("terceira-consulta", [
 ("Era a terceira consulta da Paula, e você não lembrava o que tinha mudado desde a segunda.", .3),
 ("Aí você abre a ficha antiga, procura a nota solta, relê a conversa inteira,", .2),
 ("e descobre, já com o plano aberto, que ela parou de treinar.", .6),
 ("Você estava prescrevendo pra uma paciente que já não existia mais.", .6),
 ("Você também tem esse problema? A gente quer resolver isso.", .35),
 ("A gente está selecionando poucas nutricionistas pra testar o que estamos construindo.", .25),
 ("Quer testar? Chama a gente no direct.", 0)]),
"d4": ("trocar-o-arroz", [
 ("Ela pediu pra trocar o arroz. E a troca levou mais tempo que a consulta.", .3),
 ("Porque trocar o arroz é mexer no carboidrato do almoço,", .15),
 ("aí você refaz a quantidade, confere as calorias, ajusta o jantar pra fechar o dia,", .2),
 ("e confere tudo de novo, só pra ter certeza.", .6),
 ("Era uma troca só. E o plano inteiro mexeu.", .6),
 ("Você também tem esse problema? A gente quer resolver isso.", .35),
 ("A gente está selecionando poucas nutricionistas pra testar o que estamos construindo.", .25),
 ("Quer testar? Chama a gente no direct.", 0)]),
}
