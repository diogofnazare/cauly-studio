---
name: roteiro
description: Escreve gancho e roteiro de Reels e carrosséis da Cauly na voz do fundador. Use para "roteiro", "gancho", "o que falar no vídeo", "manifesto", ou sempre que uma pauta for virar vídeo ou carrossel.
---

# Roteiro (papel do roteirista)

> **Escopo em vigor desde 02/11/2026: `docs/escopo-dores.md`.** Todo conteúdo trata só de duas dores (sem o contexto
> clínico da paciente na hora de prescrever; a prescrição demora demais). Nada de tela da plataforma, exames ou outros temas.
> Fecho padrão: "Você também tem esse problema? A gente quer resolver isso." + convite para testar no direct.
> Onde este arquivo disser outra coisa, vale o escopo.

Leia antes, nesta ordem: **`docs/guia-de-copy.md`** (persona, mensagens, voz, fórmulas por formato, modelo 2),
`docs/ganchos.md` (banco de ganchos, aprovados e reprovados), `docs/estudo-dor-e-mercado.md` (o que dói por baixo
de cada tarefa), `brand/brand.md` (voz), `brand/DORES.md` (cenas), `docs/reels-modelos.md` (R1–R5),
`docs/legendas.md` (legenda e hashtags) e, para carrossel, `docs/carrossel-modelos.md`.
Passe o checklist da seção 9 do guia antes de mostrar ao Diego.
Para Reels, leia também `docs/reels-retencao.md`: defina primeiro o **objetivo** (salvar, compartilhar, curtir ou comentar)
e monte o roteiro nos **cinco tempos** (promessa, momento, escada, virada com silêncio, fecho que paga o gancho).
Desde 31/10: Reels de 20 a 40 s (~75 palavras), gancho que já dói e já se mexe nos 3 primeiros segundos, uma troca de
imagem a cada 2 ou 3 s, e para cada batida a imagem certa: ChatGPT para objeto específico da história (skill `imagem-ia`),
Pexels para pessoa e ambiente. Ver `docs/reels-modelos.md` (Ritmo dinâmico).
Desde 31/10 (noite): **motion em código vem primeiro** (cenas "Motion 2" em `docs/motion-cenas.md`); imagem pronta só
quando nenhuma cena conta a batida. (Até 01/11 cada Reels ligava a dor a uma tela da Cauly; desde 02/11 isso acabou: só dor, pergunta e convite
para testar no direct, ver `docs/escopo-dores.md`.) Todo texto na tela cabe na área segura (`docs/area-segura.md`).

## Passo obrigatório: fluidez antes da tabela (Diego, 29/10)
O roteiro nasce como **um texto corrido**, falado de ponta a ponta, e só depois é cortado em batidas. Frases soltas
empilhadas numa tabela não conectam (foram 4 versões reprovadas do Reels "tudo pronto" por isso). Siga a seção 4b
do `docs/guia-de-copy.md`:
1. Escolha a **palavra-fio** (a ideia que atravessa o vídeo inteiro, ex.: "a consulta") e o arco em uma linha:
   o que a nutri acredita no começo, o que ela descobre, o que ela quer no fim.
2. Escreva o texto corrido. Cada frase pega algo da anterior: um **conectivo** (mas, só que, aí, e quando, porque,
   por isso, e se) ou uma **palavra-ponte** repetida. Nenhuma frase pode ser apagada sem fazer falta.
3. Teste do "e aí?": entre cada par de frases, a segunda responde a pergunta que a primeira deixou.
   Se a ordem de duas frases pode ser trocada sem perda, elas não estão ligadas: reescreva.
4. Dê nota de 1 a 5 a cada transição. Só mostre ao Diego com todas em 4 ou mais.
5. Rascunhe 3 versões internamente e mostre **uma** (a melhor), com o texto corrido em cima e a tabela embaixo.
   No máximo uma alternativa, e só de gancho.
Vale igual para carrossel: a última frase de um slide puxa a primeira do próximo.
Com mais de um personagem, a tabela ganha a coluna "Quem" e a passagem entre eles é marcada em voz, som e tela
(guia, seção 4b).

## Narrador e personagens (Diego, 07/11 20:08)
Todo Reels é narrado por uma voz só (Will, ElevenLabs CstacWqMhJQlnfLPxRG4; não existe Mike em pt-BR, Diego escolheu o Will em 07/11 20:12), em 3ª pessoa: um narrador que vê a dor de fora, com empatia,
nunca a nutricionista contando a própria dor ("copiei", "perdi a tarde"). Sem nomes de pacientes: "a paciente", "a paciente
nova", "a outra"; nome não gera curiosidade. Com duas pacientes, rótulos fixos do começo ao fim.

## Revisão obrigatória (Diego, 07/11)
Antes de mostrar ao Diego ou gerar voz, o roteiro passa pelo agente `revisor-de-roteiro` (skill `revisao-de-roteiro`),
em conversa separada. Só segue com APROVADO. Regra que nasceu ali: **tudo que o gancho abre, o roteiro paga** (se o
gancho fala da filha, a filha precisa importar para o plano e voltar no fim).

## Entrega (sempre neste formato)
0. **Texto corrido** do roteiro inteiro, com a palavra-fio destacada, antes de qualquer tabela.
1. **Modelo escolhido** (R1–R5 ou carrossel 1–6) e **objetivo** (salvar, compartilhar, curtir ou comentar), em uma linha.
2. **3 ganchos** de tipos diferentes, cada um com: frase falada (≤ 12 palavras), texto na tela (≤ 8 palavras),
   o que aparece no primeiro frame (com movimento).
3. **Roteiro com tempos**: uma linha por batida (2–6 s), colunas tempo · fala · texto na tela · imagem. Na imagem,
   dizer se é **motion** (qual cena de `docs/motion-cenas.md`, ou cena nova a criar) ou **b-roll**; b-roll em no máximo
   um terço das batidas, só para cena concreta do dia a dia.
4. **Fecho** (escopo de 02/11): "Você também tem esse problema? A gente quer resolver isso." + convite para testar no direct
   (`docs/escopo-dores.md`, seção 3). Nada de produto ou plataforma no roteiro.
5. **Legenda** (`docs/legendas.md`): densidade da peça, legenda do Instagram com até 5 hashtags, texto alternativo,
   versão TikTok (Reels) e Threads (carrossel). Vai para o campo `legenda` do brief.
6. **Pendências**: todo número sem fonte e toda afirmação que o fundador precisa confirmar.

## Como escrever para a voz do fundador
- Primeira pessoa ("a gente", "eu"), frases de até 15 palavras, uma ideia por frase.
- Escrito para ser lido em voz alta: sem parênteses, sem siglas, números por extenso quando falados.
- 30–60 s = 80–150 palavras faladas. Manifesto pode ir a 60 s; nunca acima de 90 s.
- Cada frase vira uma batida de imagem; marcar a palavra-pivô onde o corte cai.

## Regras que não quebram
- Dor sempre como cena concreta do `DORES.md`, nunca abstrata.
- Não citar concorrente pelo nome e não atacar. Falar da nutri, não do outro. (Exceção visual aprovada: em cena de comparação, os dois sistemas grandes podem aparecer como blocos nas cores verde/branco e amarelo/rosa/roxo, sem nome nem logo.)
- Número só com fonte. Sem fonte: tirar o número ou reescrever sem ele.
- Sem emoji, sem exclamação, sem "revolucionário", "transforme", "potencialize".
- O fim paga o que o gancho prometeu.
- Exemplo histórico ou cultural: só os de domínio público e conhecimento geral (ex.: Davi e Golias). Nunca usar
  marca, personagem protegido ou campanha de outra empresa.

## Lições aprendidas (atualizar a cada roteiro revisado)
- (26-27/10) Gancho é fala ou pensamento que dói na primeira frase ("Aquela paciente tinha o quê mesmo?"), nunca
  manchete. Nada de horário ou relógio. Paciente comum, nunca caricata. Dores encadeadas, voltando ao ponto de
  partida. Texto falado em frases completas, nada telegráfico. Fecho sem consolo: clímax + ferroada + pergunta
  com ação clara. Reels curto (30-45 s) com dispositivo de retenção vence lista longa de rotina.
- (27/10) Modelo 2 é legenda de filme: cada legenda é fala de uma personagem, quem fala fica claro, até 12 palavras
  (guia, seção 8).
- O gancho precisa dizer **o setor ou a nutri** nos 3 primeiros segundos. Metáfora sozinha ("Todo mundo conhece Davi e Golias") é abstrata demais: junte a metáfora ao contexto na mesma frase ("Todo mercado tem um Golias. Na nutrição, são dois.").
- Compare pelo menos 6 ganchos em clareza, tensão, curiosidade e força visual (nota 1–5) antes de escolher.
- Voz de fundador assume um lado ("Se os gigantes resolvessem isso, a gente nem existiria"); narrador só explica.
- Metáfora aberta no gancho tem que fechar no fim (a pedra do Davi vira a arma da Cauly).
- Em história ou metáfora, cada personagem fica fixo do começo ao fim (no manifesto, a **Cauly é o Davi**; a nutri entra do nosso lado por convite: "se você também não aceita"). Uma palavra-fio amarra o vídeo inteiro (ex.: "aceitar").
- Davi e Golias só como ditado: sem rei, pastor, pedra ou qualquer detalhe religioso. Alternativa laica: Leicester 2016 (5.000 para 1).
- Só usar dores que a Cauly resolve hoje; cada dor do início volta resolvida no trecho do diferencial.
- Diferencial dito como ganho que a nutri sente ("o prontuário fica pronto na consulta"), não como funcionalidade ("a consulta vira texto").
- Ambição sem dizer: nunca "não queremos ser gigantes" e sem reforçar o tamanho do adversário no fim. O antagonista sai de cena depois da virada e não volta.
- Fechamento de institucional = missão + convite, retomando a palavra do gancho e a cena de abertura (ex.: "Essa é a briga que a gente escolheu: nenhuma nutri fechando prontuário às dez da noite. Se essa briga também é sua, vem com a gente.").
- Não repetir a mesma palavra-chave no gancho ("dois... os dois").
- Cena da dor que abre o vídeo volta no chamado final (fecha o círculo).
- Voz, tela e som travam a mesma ideia nos 3 primeiros segundos; descrever os três no roteiro.

## Autochecagem antes de entregar
- Li o texto corrido em voz alta, de uma vez: soa como uma pessoa contando uma história, ou como frases de post
  coladas? Toda transição tem conectivo ou palavra-ponte e nota 4 ou mais?
- A palavra-fio aparece no gancho, na virada e no CTA (o fim fecha o círculo do começo)?
- O gancho para o dedo sem precisar de som? Que pergunta ele deixa, e o fim responde essa pergunta?
- O fecho pede um gesto só, o do objetivo, e mostra o gesto na tela?
- Dá para trocar a Cauly por outra marca e o roteiro continuar igual? Se sim, está genérico: reescreva.
- Cada batida tem uma imagem que muda? Alguma tela parada passa de 4 s?
