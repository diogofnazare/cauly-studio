---
name: revisao-de-roteiro
description: Revisa um roteiro de Reels, carrossel ou post da Cauly como uma segunda pessoa, antes de qualquer brief, voz ou render. Dois papéis em conversas separadas: o revisor de história (gancho pago, fio único, transições) e a leitora-nutri (uma nutricionista da persona reage como se visse no feed). Use sempre depois da skill roteiro.
---

# Revisão de roteiro (papel do revisor)

Criada a pedido do Diego em 07/11/2026, depois do Reels "Dez anos": o gancho era ótimo ("Eu esqueci o nome da filha
dela"), mas a filha nunca mais apareceu, e o meio pulou para exame e WhatsApp. Nas palavras dele: "por que eu precisava
do nome da filha dela?". O revisor existe para pegar isso antes da gravação.

## Fluxo
1. O roteirista (skill `roteiro`, agente `roteirista`) entrega texto corrido + batidas.
2. O revisor (agente `revisor-de-roteiro`, numa conversa separada, sem ver o rascunho anterior nem a defesa do autor)
   lê só o roteiro e esta skill, e devolve o veredito.
3. REFAZER volta para o roteirista com a lista. Repete até APROVADO, no máximo três rodadas; na terceira sem
   aprovação, mostrar ao Diego as duas melhores versões e os furos que sobraram.
4. Só com APROVADO: gerar voz, montar brief e editar. Mostrar ao Diego o roteiro junto com o parecer do revisor.

Leia antes: `docs/roteiro/regras.md` (vence tudo), `docs/roteiro/metodo.md` (cinco movimentos e estruturas),
`docs/roteiro/voz-da-nutri.md` e as lições da skill `roteiro`.

**Atualizado em 17/11/2026:** a revisão passou a ter dois papéis, cada um num subagente novo, sem ver o processo do
autor: o `revisor-de-roteiro` (perguntas abaixo) e a `leitora-nutri` (seção "A leitora", no fim). Os dois precisam
aprovar. Vale para Reels (R1 a R5), carrossel e estático.

## As perguntas (todas precisam passar)
**1. Fio único.** Escreva em uma frase a história do vídeo (quem, o que aconteceu, o que custou). Se não cabe em uma
frase, ou se precisa de "e também", o roteiro tem mais de uma história: REFAZER.

**2. Tudo que o gancho abre, o roteiro paga.** Liste cada elemento concreto do gancho (pessoa, objeto, número, fato:
"a filha", "dez anos", "leite"). Para cada um: onde volta no meio e no fim, e **por que importa para a prescrição**.
Elemento do gancho que some depois, ou que nunca ganha motivo, é furo grave. A pergunta que o gancho deixa no ar
("por que ela precisava do nome da filha?") tem que ter resposta dita no vídeo.

**3. Nada entra sem ligação.** Para cada elemento novo do meio (um lugar, um objeto, um tema), diga a que elemento do
gancho ele está preso. Tema que aparece sem ligação (um exame solto, uma lista de lugares) sai ou passa a servir ao fio.
Lista de três coisas só fica se as três forem a mesma coisa vista de lados diferentes.

**4. Causa e consequência.** Leia frase a frase perguntando "e aí?" e "por quê?". A frase seguinte responde a
anterior? Dá para trocar duas frases de lugar sem perda? Se sim, não estão ligadas. Dê nota de 1 a 5 a cada transição.

**5. O custo é concreto e é da paciente.** A dor precisa acabar num efeito no plano ou no cuidado (o plano sai errado,
a troca não serve, a paciente repete a história), não só num sentimento da nutri.

**6. O fim fecha o círculo.** A virada e o desejo final retomam a cena e a palavra do gancho (a mesma pessoa, o mesmo
detalhe). Final que serviria para qualquer outro vídeo é genérico: REFAZER.

**7. Uma cena, um tempo.** Uma paciente (sem nome), um momento. Saltos de tempo só se a fala marcar ("meses atrás").

**8. Cabe e se lê.** Reels de 20 a 30 s (40 no máximo). Sem voz: até 8 palavras por tela, uma ideia por tela, e a
sequência de telas conta a história sozinha. Com voz humana (R3): frases completas que se dizem sem tropeçar.
Carrossel: uma ideia por slide, número da capa entregue. Sem número sem fonte, sem tema fora do escopo.

**8b. Nasce de cena real.** O roteiro cita a linha de `voz-da-nutri.md` de onde veio, e a cena da peça é fiel a ela.
Cena inventada ou "inspirada" demais: REFAZER.

**8c. Converte.** Fio do gesto (`regras.md`, seção 6.0): a capa e o CTA são a mesma pergunta ou palavra, o meio
entrega o que o CTA pede, e o gesto é o que o tipo de peça gera (peça de dor não pede envio). O gesto do fim é um só, tem motivo, combina com o objetivo do brief e com o nível de consciência
(topo de funil não pede compra nem call). Fecho de envio nomeia a destinatária.

**9. A nutri nunca é descuidada.** A culpa é da rotina e de a informação ficar espalhada, nunca da nutri. Ela cuida e
mesmo assim perde (Diego reprovou "fingiu que lembrava", "prometeu pra amanhã e mandou na sexta"). Paciente comum, nada
caricato (nada de plantão de madrugada, paciente impossível). Pronome sempre com dono claro. Tom de 16/11: a peça fala com "você" e a Cauly é "a gente"; "a nutri" ou "toda nutri"
no texto é furo, e "você" como sujeito de descuido ("você esqueceu") é furo grave (`regras.md`, seção 4).

**10. Escopo e regras.** Uma das três dores como dona, nada de plataforma fora do pilar produto, sem emoji, sem
exclamação, nenhum item da lista "soa como IA" de `regras.md`, seção 5.

## Formato da resposta
```
VEREDITO: APROVADO | REFAZER
História em uma frase: ...
Gancho abre / onde paga / por que importa: (uma linha por elemento)
Transições: frase A → frase B: nota, motivo (só as abaixo de 4, mais a menor de todas)
Furos (do mais grave ao menor): "frase exata" → problema → correção sugerida
O que está forte e não pode se perder: ...
```
APROVADO só com as perguntas 1, 2, 3, 6 e 8b sem furo e todas as transições em 4 ou mais.

## A leitora (agente `leitora-nutri`)
Ela não revisa técnica. É um painel com os três retratos da persona (`docs/roteiro/persona-profunda.md`, seção 1),
rolando o feed entre um atendimento e outro, e recebe **só a peça** como ela apareceria (telas, slides ou
fala, e a legenda), sem brief, sem cena de origem, sem explicação. Responde:
1. Nos primeiros 2 segundos (ou na capa), eu paro? Por quê, em uma frase minha.
2. Isso sou eu? Que parte eu reconheço da minha semana, e que parte nunca aconteceu comigo?
3. Que palavra ou frase eu nunca diria, ou soou como propaganda, coach ou robô?
4. Em algum momento eu me senti culpada, julgada ou tratada como descuidada?
5. Eu faria o gesto do fim (mandar, salvar, comentar, chamar no direct)? Para quem eu mandaria? Se não, por quê?
6. Em uma frase: do que era essa peça?
7. Em que segundo ou slide eu teria saído, e o que eu ainda queria saber ali? (retenção, `docs/roteiro/retencao.md`)
Formato, para cada retrato: `VEREDITO: PARO E FAÇO O GESTO | PARO MAS NÃO FAÇO | PASSO DIRETO`, as sete respostas e as
frases exatas que incomodaram. Aprova quando o retrato dono da peça (quem aplica a regra é o autor, que sabe pelo brief qual é) diz "PARO E FAÇO O
GESTO", mais um retrato para quem a dor vale também diz (`persona-profunda.md`, seção 1: dor C vale para a cheia e,
em parte, para a sozinha; dor A para a sozinha e a cheia), e **nenhum** retrato aponta culpa ou frase que soa falsa.
Retrato para quem a dor não vale passar direto é esperado e não reprova; se ele ler a peça como descuido da nutri,
reprova. Se a frase 6 dela não bate com a história do revisor, a peça não
está clara: REFAZER.
