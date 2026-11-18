---
name: ganchos
description: Escreve e critica ganchos de Reels, carrossel (capa) e post estático da Cauly, nas três camadas (o que se vê, o que se lê, o que se ouve), a partir de falas reais da nutri e só com os tipos aprovados pelo Diego. Use para "gancho", "abertura", "capa do carrossel", "primeira frase", "o começo está fraco", ou dentro da skill roteiro.
---

# Ganchos da Cauly

Adaptada em 17/11/2026 da skill pública `viral-hooks` (vyralcontent/content-skills, MIT) e das fórmulas de gancho da
skill `social` (coreyhaines31/marketingskills, MIT). Créditos: `docs/roteiro/CREDITOS.md`. O que mudou na adaptação:
tudo em português, os arquétipos foram trocados pelos tipos que o Diego aprovou em 13/11, todo gancho precisa de uma
cena real de origem, e saíram as táticas que quebram nossas regras (número sem fonte, autoridade inventada, verbo
de choque, ordem ao leitor).

Leia antes: `docs/roteiro/regras.md`, `docs/roteiro/ganchos.md` (tipos, banco, recusados) e
`docs/roteiro/voz-da-nutri.md`.

## Princípios
1. **O gancho é o portão.** Nos 3 primeiros segundos de um Reels, ou na capa de um carrossel, o Instagram e a nutri
   decidem se o resto existe. Gancho fraco, peça perdida.
2. **Entregue um lote, não uma frase.** De 8 a 10 ganchos, em pelo menos 3 tipos diferentes. Trocar palavras do mesmo
   gancho não conta como variação.
3. **Três camadas na mesma ideia.** O que se vê (o objeto no quadro 1 ou a imagem da capa), o que se lê (até 8
   palavras) e o que se ouve (o som do objeto ou a primeira frase falada). Uma camada sozinha é meio gancho.
4. **Específico ganha de esperto.** Objeto, cena, palavra dela ("aba", "retorno", "não tomo nada"). Nunca "você não
   vai acreditar".
5. **A promessa casa com o que a peça entrega.** Tudo que o gancho abre, o roteiro paga (Diego, 07/11).
6. **Se o gancho não sai, a ideia é fraca.** Volte para a cena, não para o dicionário.
7. **Padrão, não profecia.** Gancho aumenta a chance. Nunca prometer que vai viralizar.


**Tamanho (vale para capa de carrossel e texto do primeiro quadro do Reels):** **Capa = gancho de no máximo 3 linhas** (Diego, 17/11/2026, 21h19: "ganchos muito grandes não prendem"). Até 12 palavras, uma ideia, sem explicar a história; o resto fica para os slides. O template marca em vermelho a capa com mais de 3 linhas e o `copy_lint.py` acusa linhas e palavras.

## Passo a passo
1. **Brief:** dor, nível de consciência, objetivo, formato (`docs/roteiro/metodo.md`, seções 1 e 2). Se faltar, deduza
   e diga o que deduziu.
2. **Cena de origem:** escolha 1 ou 2 linhas de `voz-da-nutri.md` (Cnn, Vnn). Uma cena forte rende vários ganchos.
3. **Escolha 3 ou 4 tipos** da tabela de aprovados que combinem com o nível (`ganchos.md`, seção 1).
4. **Gire a cena pelas sete lentes** (abaixo): pelo menos um gancho de cada uma de cinco lentes diferentes.
   Escreva 8 a 10 ganchos. Para cada um: texto na tela (até 8 palavras), fala (se houver voz, até 12 palavras),
   quadro 1 (o objeto e o movimento), som do quadro 1, tipo, cena de origem.
5. **Passe cada um no checklist** abaixo e dê nota de 1 a 5 em quatro critérios: reconhecimento ("sou eu"),
   tensão, clareza em 2 s, força visual.
6. **Pré-teste com o painel:** leve os 5 melhores (só quadro 1 e texto na tela, sem explicação) para o agente
   `leitora-nutri` em modo pré-teste. Ela responde como os três retratos de `docs/roteiro/persona-profunda.md`
   em qual pararia e por quê. Vence o gancho que para o retrato dono da peça e mais um.
7. **Escolha um** e guarde o segundo melhor de outro tipo como alternativo para teste (Trial Reels ou outra peça).
8. **Modo crítica** (quando já existe um gancho): diga qual camada está fraca, qual anti-padrão aparece, e reescreva
   três versões. Não só aponte.

## As sete lentes (como tirar ganchos de uma cena)
Uma cena real rende ganchos muito diferentes conforme o ângulo. Gire a mesma cena por estas lentes antes de escolher.
Exemplo com C03 (questionário volta com "não tomo nada"; a medicação aparece na consulta):

| Lente | Pergunta que você faz à cena | Exemplo | Tipos aprovados |
|---|---|---|---|
| 1. A fala | Qual frase da cena alguém disse em voz alta? | "Não tomo nada." | 2, 19 |
| 2. O objeto | Que objeto da vida dela está no centro? | O questionário pré-consulta com a linha da medicação em branco | 2, 18 |
| 3. O instante | Qual é o segundo em que algo muda? | "Na consulta, ela lembrou do remédio de manhã." | 1, 17 |
| 4. A tensão | Que duas coisas verdadeiras brigam aqui? (`persona-profunda.md`, seção 4) | "O plano estava certo. Com o que ela sabia." | 5, 12 |
| 5. A pergunta de memória | Que pergunta ela responde de cabeça, com um caso dela? | "Quantas pacientes escreveram 'não tomo nada' este mês?" | 11 |
| 6. O retrato | Qual nutri exata vive isso? (`persona-profunda.md`, seção 1) | "Você que manda questionário antes da primeira consulta." | 15 |
| 7. O custo na paciente | O que a paciente perde se ninguém perceber? | "O plano saiu com o café no horário do remédio." | 4, 10 |

As lentes 3 e 4 costumam dar os ganchos mais fortes; a 6 é a que mais faz enviar. Se uma lente não rende nada, a cena
não tem aquele ângulo: não force.

## Checklist (passa ou não passa)
Os três primeiros são obrigatórios; falhou, reescreva antes de seguir.
- [ ] Lê-se ou diz-se em menos de 2 segundos.
- [ ] Começa pela cena ou pelo que está em jogo, nunca pela marca, por apresentação ou por contexto.
- [ ] Tem um substantivo concreto da vida dela na primeira metade (questionário, aba, retorno, plano, mensagem).
- [ ] Abre uma pergunta que ela quer ver respondida, ou afirma uma consequência.
- [ ] A peça entrega o que o gancho promete.
- [ ] Funciona sem som: o quadro 1 se entende de relance.
- [ ] O texto na tela afia a fala, não repete palavra por palavra.
- [ ] Nasce de uma linha de `voz-da-nutri.md`, citada.
- [ ] Uma nutri da persona diria isso, ou reconheceria a cena como dela.
- [ ] Fala com "você" e nunca diz "a nutri" ou "toda nutri" (`regras.md`, seção 4).
- [ ] "Você" nunca é sujeito de verbo de descuido; a paciente não é caricata.
- [ ] Nenhum item da lista de proibidos de `regras.md`, seção 5.

## Anti-padrões
| Anti-padrão | Exemplo | Conserto |
|---|---|---|
| Marca ou logo primeiro | "A Cauly apresenta..." | A Cauly só no fim |
| Apresentação | "Hoje vamos falar sobre anamnese" | Comece pela cena |
| Mistério vago | "Isso muda tudo" | Diga o objeto: "O questionário dizia 'não tomo nada'" |
| Isca e troca | Gancho sobre um tema, vídeo sobre outro | O gancho é o primeiro passo da história |
| Ordem | "Pare de fazer anamnese assim" | Mostre a cena e deixe ela concluir |
| Gancho de uma camada só | Frase boa sobre fundo parado | Objeto em movimento no quadro 1 |
| Esperto demais | Metáfora que precisa de explicação | A nutri tem que entender sem pensar |
| Construção lenta | O gancho leva 6 segundos | Corte as três primeiras palavras |
| Pergunta genérica | "Você também se sente cansada?" | Pergunta que se responde com um número: "Quantas abas você abre antes de um retorno?" |

## Melhorias rápidas quando o gancho não para o dedo
- Corte as três primeiras palavras. Quase todo gancho esconde o começo.
- Troque o abstrato pela palavra dela (`voz-da-nutri.md`, Vocabulário).
- Ponha o objeto na frente: "O questionário..." em vez de "Quando a paciente responde o questionário...".
- Diga a crença comum e quebre na frase seguinte (tipo 5 ou 12).
- Chame a nutri exata pelo "você": "Se você já atendeu um retorno depois de um ano...".
- Número só com fonte. Número de cena ("um ano", "três meses") vem da cena real, não inventado para soar preciso.

Se três melhorias deixam o gancho morno, o tipo está errado: volte ao passo 3.

## Formato da entrega
```
Cena de origem: C01 (+ V02)
| # | Lente | Tipo | Texto na tela | Fala (se houver) | Quadro 1 | Som | Notas (rec/tensão/clareza/visual) |
Pré-teste do painel: retrato 1 ..., retrato 2 ..., retrato 3 ...
Escolhido: #n, porque ...
Alternativo para teste: #m (tipo diferente)
```
