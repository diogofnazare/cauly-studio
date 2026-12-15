# Fluxo de follow-up (plano de GTM)

Metas do plano: 200 contatos por dia e 39 agendamentos por semana (2,8% dos contatos). Hoje estamos em cerca de 1,1% (11 reuniões em cerca de 1.000 contatos), então o follow-up é onde está a maior parte do ganho.

Regras de todos os textos: Sem emoji, sem exclamação. 1 ou 2 frases. "Estamos desenvolvendo" e "junto com o WebDiet"; nunca "dentro do WebDiet", "criamos", "temos", nome do fundador ou concorrente. Sempre que for para marcar, 2 horários concretos ({opcoes}). Variante 1 = agente Padrão, variante 2 = agente Dor (sorteio fixo pelo @).

Limite: 100 follow-ups por dia, além das 200 aberturas. Ordem: desmarcou, não compareceu, parou depois da resposta, sem resposta à abertura. Quem não responde aos 2 follow-ups da abertura volta como recontato em 180 dias, como diz o plano.

Os dias de cada passo contam a partir da mensagem anterior (no passo 1, a partir da última mensagem nossa ou do horário da reunião). Variante 1 = agente Padrão, variante 2 = agente Dor; a divisão é fixa por @, e a aba Agentes de FU compara as respostas e reuniões de cada um.

## Não respondeu a abertura

Etapa 1ª mensagem enviada, nenhuma resposta dela.

**A1, +3 dias**
- V1: Oi, {nome}, tudo bem? Pergunto porque muita nutri que usa o WebDiet prepara o retorno de memória, às vezes no fim de semana. Estamos desenvolvendo algo que guarda o que cada paciente contou e mostra isso ao lado do perfil dela; quer ver?
- V2: Oi, {nome}. Quando a paciente volta depois de dois meses, você lembra do que ela contou na última consulta? É isso que estamos desenvolvendo, junto com o WebDiet; posso te mostrar?

**A2, +4 dias**
- V1: Oi, {nome}. Última mensagem por aqui para não te incomodar. Se em algum momento quiser ver o contexto da paciente ao lado do perfil dela, junto com o WebDiet, é só responder.
- V2: Oi, {nome}, vou parar por aqui. Estamos com poucas nutris testando o que estamos desenvolvendo; se quiser entrar, é só responder esta mensagem.

Sem resposta 7 dias após a2: sai da fila e volta como recontato em 180 dias.

## Parou depois da 1ª resposta

Ela respondeu, nós escrevemos por último e a conversa parou (Sem resposta à 2ª ou Conversando).

**P1, +2 dias**
- V1: Oi, {nome}, separei dois horários para te mostrar, são 20 minutos: {opcoes}. Algum funciona?
- V2: Oi, {nome}, retomando nossa conversa: te mostro em 20 minutos como fica o contexto da paciente ao lado do perfil dela. Pode ser {opcoes}?

**P2, +3 dias**
- V1: Oi, {nome}. Pergunta rápida: hoje, antes do retorno, onde você procura o que a paciente contou na consulta passada?
- V2: Oi, {nome}, se a agenda está corrida, posso te mandar um vídeo de 3 minutos mostrando como funciona, e você vê quando puder. Prefere assim?

**P3, +5 dias**
- V1: Oi, {nome}. Vou parar de insistir por aqui. Se quiser ver depois, é só responder esta mensagem que te mostro.
- V2: Oi, {nome}. Deixo por aqui para não te incomodar; quando fizer sentido, é só responder e marcamos 20 minutos.

Sem resposta 5 dias após p3: Sem interesse (motivo: sumiu após os follow-ups).

## Agendou e não compareceu

Reunião com status nao_compareceu.

**N1, no mesmo dia**
- V1: Oi, {nome}, acho que o horário de hoje acabou apertando, sem problema. Consigo {opcoes}; qual fica melhor?
- V2: Oi, {nome}, imagino que o dia ficou corrido. Podemos fazer {opcoes}, são 20 minutos?

**N2, +2 dias**
- V1: Oi, {nome}, ainda quero te mostrar, são só 20 minutos. Pode ser {opcoes}?
- V2: Oi, {nome}, tudo bem? Ficou faltando a nossa conversa; tenho {opcoes}, algum funciona?

**N3, +4 dias**
- V1: Oi, {nome}. Para não te incomodar, deixo por aqui. Quando fizer sentido, é só responder e marcamos.
- V2: Oi, {nome}. Fica o convite em aberto; quando quiser ver, é só responder esta mensagem.

Sem resposta 5 dias após n3: Sem interesse (motivo: não compareceu).

## Agendou e desmarcou

Reunião com status desmarcou (ela avisou que não pode).

**D1, no mesmo dia**
- V1: Sem problema, {nome}. Podemos fazer {opcoes}?
- V2: Tranquilo, {nome}. Fica melhor {opcoes}?

**D2, +3 dias**
- V1: Oi, {nome}, tudo bem? Ficamos de remarcar nossa conversa de 20 minutos. Tenho {opcoes}; algum funciona?
- V2: Oi, {nome}, passando para remarcar: pode ser {opcoes}?

**D3, +4 dias**
- V1: Oi, {nome}. Deixo o convite em aberto: quando quiser, é só responder e marcamos.
- V2: Oi, {nome}. Para não te encher de mensagem, paro por aqui; quando a agenda acalmar, é só responder.

Sem resposta 5 dias após d3: Sem interesse (motivo: desmarcou e não remarcou).

## Como roda

- Configuração: `crm/kanban/followups.json` (textos, dias, limite). Lógica: `contatos.py` (`proxima_acao`, `texto_fu`, `fila_fu`).
- `python3 contatos.py fila_fu [--n 100]` lista os follow-ups que vencem hoje: `@|passo|fluxo|texto`, já com 2 horários livres (seg a sex, 9h-18h, fora de 11h30-13h30).
- A rotina das 18h37 lê a caixa, gera a lista, manda o PC enviar e registra com `contatos.py fus` (`@|agente|passo|data`).
- Reunião desmarcada entra na leitura como `desmarcou`; quem não apareceu, como `nao_compareceu`.
- Lembrete na véspera continua igual (SLA do plano).

## Pontos para o Diego decidir

1. O plano diz call de 20 minutos; os textos antigos diziam 15. Os novos usam 20.
2. A bio do plano diz "funciona dentro do WebDiet", mas a regra das mensagens proíbe "dentro do WebDiet". Os textos seguem "junto com o WebDiet".
3. O P2 V2 oferece um vídeo de 3 minutos (caminho sem call). Quando o link de instalação e o vídeo estiverem prontos, ele passa a mandar o link com 5 pacientes.
4. Preço: o plano já tem os valores (grátis em novembro para o grupo inicial; R$ 29,90 com 5 pacientes a partir de jan/27). A pergunta de preço ainda vai para o Diego; dá para responder direto se ele quiser.
5. Limite de 100 follow-ups por dia (somando 300 mensagens com as aberturas). Hoje há 540 vencidos, quase todos sem resposta à abertura; com 100 por dia, a fila zera em cerca de 6 dias.
