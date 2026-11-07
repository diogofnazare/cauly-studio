---
name: revisao-de-roteiro
description: Revisa um roteiro de Reels ou carrossel da Cauly como uma segunda pessoa, antes da voz e da edição. Checa se gancho, meio e fim contam uma história só, se tudo que o gancho abre é pago e se cada frase puxa a seguinte. Use sempre depois da skill roteiro e antes de gerar voz.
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

Leia antes: `docs/escopo-dores.md`, a seção 4b de `docs/guia-de-copy.md` (fluidez) e as lições da skill `roteiro`.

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

**7. Uma cena, um tempo.** Uma paciente com nome, um momento. Saltos de tempo só se a fala marcar ("meses atrás").

**8. Falável e no tamanho.** 20 a 40 s (75 a 100 palavras), frases completas e naturais, sem palavra que trava na voz,
sem número sem fonte, sem tema fora do escopo (só se o Diego pediu, e então ligado ao fio). Quem fala cada frase
(Will narra, Roberta é a nutri) faz sentido.

**9. A nutri nunca é descuidada.** A culpa é da rotina e de a informação ficar espalhada, nunca da nutri. Ela cuida e
mesmo assim perde (Diego reprovou "fingiu que lembrava", "prometeu pra amanhã e mandou na sexta"). Paciente comum, nada
caricato (nada de plantão de madrugada, paciente impossível). Pronome sempre com dono claro.

**10. Escopo e regras.** Só as duas dores, nada de plataforma, sem emoji, sem exclamação, fecho padrão de convite.

## Formato da resposta
```
VEREDITO: APROVADO | REFAZER
História em uma frase: ...
Gancho abre / onde paga / por que importa: (uma linha por elemento)
Transições: frase A → frase B: nota, motivo (só as abaixo de 4, mais a menor de todas)
Furos (do mais grave ao menor): "frase exata" → problema → correção sugerida
O que está forte e não pode se perder: ...
```
APROVADO só com as perguntas 1, 2, 3 e 6 sem furo e todas as transições em 4 ou mais.
