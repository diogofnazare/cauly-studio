# Skills da Cauly para usar no seu Claude

Versão de 16/12/2026. Este arquivo reúne, num lugar só, tudo o que o Claude da Cauly seguia para criar carrosséis, criar vídeos (Reels) e rodar os robôs do Instagram (o do direct e o de comentários). Foi escrito para quem vai usar no próprio Claude, sem acesso ao projeto original.

## Como instalar

Opção 1, mais simples: crie um Projeto no Claude chamado "Cauly Conteúdo", cole a **Parte 0** nas instruções do projeto e suba este arquivo inteiro como conhecimento do projeto.

Opção 2, como skills: cada parte de 1 a 5 começa com um bloco `name` / `description`. Para salvar como skill, copie a parte inteira (do título até antes da próxima parte) para um arquivo `SKILL.md`, com o bloco no topo entre linhas `---`. Junte a **Parte 0** e o **Anexo** em todas, ou salve os dois como uma skill "cauly-base" que as outras leem primeiro.

Ordem de uso: toda peça começa pela Parte 1 (roteiro). Depois vai para a Parte 2 (carrossel) ou a Parte 3 (vídeo). As Partes 4 e 5 são os robôs.

O que você precisa ter para tudo funcionar:
- Acesso ao Instagram @caulyapp (e ao Threads com o mesmo @).
- Acesso à agenda e ao Drive da conta contato@cauly.co.
- Para os robôs: o Claude com acesso ao navegador (extensão Claude in Chrome ou similar), logado no Instagram da @caulyapp.
- Opcional, para renderizar peças em código: o repositório privado `diogofnazare/cauly-studio` (ramo `claude/project-thread-o8t6tp`), com templates, motor de render e fontes. Sem ele, as regras deste arquivo valem do mesmo jeito em qualquer ferramenta (Figma, Canva, CapCut, After Effects).

---

# PARTE 0. Base da Cauly (vale para tudo)

## O que é a Cauly
- Uma camada de inteligência no dia a dia da nutricionista. Não é software nem serviço. Funciona junto com o sistema que ela já usa (hoje, o WebDiet) e mostra o contexto clínico da paciente ao lado do perfil dela, na hora de prescrever.
- Sonho grande: que nenhuma nutricionista precise prescrever sem conhecer a paciente inteira.
- Perfil: @caulyapp no Instagram e no Threads. Tudo é publicado no perfil da empresa.

## Para quem falamos
Nutricionista clínica autônoma, formada há menos de 10 anos (foco em 2 a 4 anos de consultório), atende em consultório, online ou híbrido, usa o WebDiet, faz 8 ou mais consultas por semana e acompanha a paciente por meses, com retornos. Atende sozinha, de agenda cheia, e tem orgulho de personalizar. Não é estudante.

Teste de toda frase: uma nutri dessas diria "sou eu" ou "eu falo assim"? Se a resposta é "talvez", reescreva.

Três retratos (cada peça diz para qual fala):
1. **A cheia** (cliente ideal): 6 a 10 anos de consultório, nicho firme, 20 ou mais pacientes por mês, planos de meses. Dor que manda: a paciente some. Frases dela: "cai no esquecimento", "desanimam e param". Não suporta robô falando com a paciente, sugestão genérica, ferramenta que sobe de preço.
2. **A sozinha de quatro anos**: 2 a 5 anos, 10 a 20 pacientes por mês, atende 1 a 3 dias por semana, faz tudo sozinha. Dor que manda: o que a paciente contou não está na frente dela. Frases: "abro aba por aba", "tenho que escrever sempre". Não suporta sentir que não deu conta, nem conteúdo que diz "trabalhe menos".
3. **A recém-formada**: até 2 anos, poucas pacientes, sensível a preço. Dor: insegurança no caso complexo e prescrição lenta. É público de envio ("manda pra amiga que está começando").

Regra: peça de dor C fala com o retrato 1; peça de dor A, com o 2; o 3 é público de envio.

## Sobre o que falamos: só três dores
| Dor | A frase dela | Peso |
|---|---|---|
| A. O que a paciente contou não está na frente dela na hora de prescrever | "tenho que escrever sempre", "abrir aba por aba" | Aparece em quase todas as calls: dor principal |
| C. A paciente some entre uma consulta e outra | "cai no esquecimento", "desanimam e param" | A mais citada nas calls |
| B. A prescrição demora | "passo a tarde fazendo o plano alimentar" | Fraca sozinha; forte em caso complexo e ligada à A |

Uma dor é dona de cada peça. A nutricionista é a protagonista e a dor é a história. A plataforma quase nunca aparece: a Cauly entra na logo do fim e no convite.

Pilares do mês: educativo 40% (anamnese, exames, WhatsApp, retenção), dia a dia 25%, gente construindo 20%, produto 15% (uma funcionalidade por vez, com tela real).

Fora: precificação, financeiro, agenda como tema, concorrente (nunca nomeado), preço e planos da Cauly, metas internas, nomes de nutris clientes.

## Tom: "você" e "a gente"
- Quem assiste é "você". A cena acontece com ela: "Você anotou o retorno na data certa." Nunca "a nutri", "toda nutri", "nutricionistas" no texto da peça.
- A Cauly é "a gente": "A gente ouviu isso em quase toda conversa." Nunca "a Cauly" em terceira pessoa no texto.
- "Você" sem acusar. A falha é do caminho da informação, nunca dela. Pode: "Você anotou. A página virou." Nunca: "você esqueceu", "você errou", "você não percebeu".
- A paciente é "a paciente", sem nome. Nunca nome de paciente nem de nutri real.
- A nutricionista nunca narra a própria ação na fala com a paciente ("tô anotando", "tô prestando atenção", "tô gravando", "tô transcrevendo"). Diálogo natural de consulta.
- Palavras dela, não nossas: anamnese, retorno, equivalentes, substituições, plano, prescrever, atendimento, "minha paciente", aba, "o que ela me contou", evolução, questionário. Nunca: contexto clínico (no texto da peça), fluxo, otimizar, produtividade, gestão, demandas, jornada, solução, ecossistema.
- Frase completa, curta, que se diz em voz alta. "Pra", "tá", "né" só em fala de personagem.
- Sem relógio na cena ("às 21h"), sem consolo, sem motivacional, sem "trabalhe menos", sem paciente caricata.

## Regras que nunca quebram
- Português do Brasil. Sem emoji, sem exclamação, sem itálico, sem travessão.
- Número só com fonte, escrita na legenda. Sem fonte, tira o número.
- Concorrente nunca nomeado.
- Toda peça sai com legenda e hashtags.
- Vídeos sem rosto (exceto quando uma pessoa real do time ou nutri convidada grava a própria voz).
- Fotos, músicas e efeitos só de fonte livre (Pexels, Pixabay sem Content ID, Unsplash) ou do time, com crédito registrado. Imagem de post publicado não volta em outro post.
- Conteúdo com voz ou imagem realista feita por IA leva o rótulo de IA da Meta.
- Antes de dizer que está pronto, abrir e conferir cada imagem ou quadro do vídeo.

## Proibido porque soa como IA
- "Não é X, é Y." / "Não porque X. Porque Y." Diga Y direto, com o motivo.
- "Sem X, sem Y, sem Z." Diga o que acontece.
- Pergunta que se responde sozinha ("O resultado? ...") e revelação com dois-pontos ("O melhor: ...").
- Frase que continua com vírgula repetindo a ideia.
- Ordem ou sermão: "você deve", "pare de", "o erro que toda nutri comete".
- Enfeite: ressignificar, jornada, potencializar, transformar, revolucionário, inovador, incrível, "no mundo de hoje", "a verdade é que", "e tá tudo bem".
- Engajamento oco no fim: "Concorda?", "Leia de novo", "Pensa nisso".
- Lista de três adjetivos. No máximo uma frase sem verbo e uma lista de três por peça.

## Identidade visual
| Token | Valor | Uso |
|---|---|---|
| Preto (ink) | #000000 | Títulos e texto principal |
| Branco (paper) | #FFFFFF | Fundo principal |
| Noite | #0E0E0E | Fundo escuro |
| Superfície | #F4F5F1 | Fundo secundário |
| Musgo (moss) | #606A57 | Único acento, só em destaque |
| Musgo suave | #DDE3D7 | Painéis secundários |
| Apoio (muted) | #697064 | Texto de apoio |
| Borda | #D8D5CC | Linhas |
| Amarelo | #F4D44D | Exclusivo da legenda do carrossel modelo 2 |

- Fontes: **DM Serif Display** para títulos e frases de emoção; **Plus Jakarta Sans** para todo o resto. Sem itálico.
- Base preto e branco, fonte principal preta. Verde e musgo só em destaque importante, sem abusar. Uma ênfase por peça.
- **Grifo (marca-texto) em tudo: sempre fundo verde com texto branco**, nunca fundo preto; cantos levemente arredondados; faixa baixa na vertical, que não encosta na linha de baixo.
- Uma camada de texto por vez. Texto nunca encosta em imagem ou objeto.
- Logo oficial (folha + "Cauly" em DM Serif Display). Nunca redesenhar.
- Nada infantil: sem bonecos, ícones fofos, letra de mão, cursiva, papel de caderno, stickers, polaroides, balões genéricos. Anotação só nas fontes da marca.

## A régua UAU (toda peça passa nas 10, senão volta)
Clean e futurístico, no espírito de Apple e SpaceX: muito respiro, precisão, nada sobrando.
1. Gancho: uma nutricionista de verdade diria essa primeira frase? Ela para de rolar nos 3 primeiros segundos?
2. Fio: começo, meio e fim contam uma coisa só? Tudo que o gancho abre é pago no fim?
3. Palavra a palavra: tem palavra difícil, frase de efeito ou ordem? Sai.
4. Imagem: nitidez de fotógrafo na resolução final, sem ruído nem upscale visível?
5. Nada infantil?
6. Casamento: cada imagem ilustra o que o texto ou a voz diz naquele momento?
7. Som: voz, música e efeitos soam como uma coisa só? Algum efeito chama atenção para si? Sai.
8. Respiro: um foco por tela, texto sem encostar em nada, tudo legível na área útil?
9. Marca: só cores e fontes da marca, sem itálico, emoji ou exclamação, número com fonte?
10. Comparação: ao lado das referências (Figo Saúde, Decade Wealth, Reels de @matheusgobbi), parece do mesmo nível? Se "ainda não", não sai.

## Semana padrão
4 posts no feed: 2 Reels e 2 estáticos (um carrossel e um estático puro, ou dois carrosséis). Mais stories e Threads. Fechos com comentário de palavra-chave ou direct. A métrica que importa é conversa iniciada por nutricionista no direct (meta do plano: 30 por mês), depois envios e salvamentos. Curtida diz pouco.

---

# PARTE 1. Skill de roteiro

```
name: cauly-roteiro
description: Escreve gancho e roteiro de carrossel, post ou Reels da Cauly pelo método de cinco movimentos, com espinha da história, ganchos testados e revisão por três leitores. Use sempre que uma pauta for virar peça, e para "gancho", "capa", "o começo está fraco", "está desconexo", "está com cara de IA".
```

Toda peça passa por três etapas, nesta ordem. Nenhum texto final antes da etapa 1 estar pronta.

## Etapa 1. O que vamos contar

### 1.1 Brief em cinco campos (uma linha cada)
| Campo | Opções | Por que importa |
|---|---|---|
| Dor | A, B ou C | Uma dor é dona da peça |
| Pilar | educativo, dia a dia, gente construindo, produto | Equilíbrio do mês |
| Tipo | história ou útil | Muda a estrutura inteira |
| Objetivo | direct, comentário, envio, salvar | Define o fecho |
| Nível de consciência | 1 a 4 | Define o gancho e o quanto se fala de solução |

Mais: retrato dono (1, 2 ou 3), cena de origem (id do Anexo, C01 a C38 ou V01 a V28), laço principal (a pergunta que o gancho abre e onde é respondida) e palavra-fio (a palavra que aparece no gancho, na virada e no fecho: "aba", "retorno", "o que ela contou").

Níveis de consciência:
| Nível | Ela está... | Gancho | Quanto falar de solução |
|---|---|---|---|
| 1. Acha normal | vivendo a dor sem chamar de problema | Espelho ou dar nome | Nada |
| 2. Sente a dor | incomodada, sem saber que tem saída | Perda concreta ou crença desafiada | Só a intenção: "a gente quer resolver isso" |
| 3. Procura saída | testando ChatGPT, gravação, transcrição | Contradiz ("gravou e voltou a digitar") | O jeito de pensar, sem tela |
| 4. Conhece a Cauly | seguiu, conversou, entrou na lista | Valor prático e produto | Uma funcionalidade por peça |
Erro mais comum: falar com nível 3 ou 4 quando a peça vai para gente no nível 1.

### 1.2 O gesto vem antes do texto
Escolha o gesto pelo tipo de peça e escreva a capa (ou gancho) e o último slide juntos, como a mesma pergunta ou a mesma palavra.

| Tipo de peça | Gesto natural | Não pedir |
|---|---|---|
| Espelho de dor (nível 1 e 2) | Comentar com um número, um sim ou uma palavra dela ("quantas abas você abre?") | Envio: ninguém manda a dor para a amiga |
| Espelho de dor com intenção (nível 2+) | Direct, dizendo em uma frase o que estamos construindo | Envio |
| Útil (lista com nome, pergunta pronta, mensagem para a paciente) | Salvar, ou enviar para quem vai usar amanhã | Comentário sem material para mandar |
| Identidade e humor | Enviar ou marcar a amiga | Direct |
| Produto ou intenção | Direct | Envio |

Fechos prontos:
- Direct: dor + intenção curta + convite com motivo. "A gente está construindo isso com poucas nutricionistas. Quer testar? Chama no direct." O fecho de direct diz em uma frase o que é ("um lugar só para o que a paciente conta, junto do sistema que você já usa") e deixa claro que não troca de sistema.
- Comentário: palavra com motivo. "Comenta RETORNO que a gente te manda as três perguntas." "Comenta X" sem motivo não entra.
- Envio: destinatária reconhecível pela cena. "Manda pra amiga que atende retorno amanhã." Nunca "quem já passou por isso".
- Salvar: "Salva pra usar no próximo retorno."
Nada de produto, preço, prazo ou vaga em número.

Teste de uma linha: leia só o primeiro e o último slide. O último responde ou devolve a pergunta do primeiro? Se não, a peça está desconexa.

### 1.3 Espinha da história
1. **Frase única.** A peça inteira numa frase com "você", com um "mas" e um "por isso". Ex.: "Você sabe tudo da paciente que volta amanhã, mas o que ela contou está em quatro lugares, por isso a véspera do retorno vira montar a paciente de novo." Se não cabe numa frase, tem dois assuntos: escolha um.
2. **Pergunta e gesto lado a lado.** Se o gesto não responde à pergunta, troque um dos dois.
3. **Corrente "mas / por isso".** Uma batida por linha; cada uma começa, na cabeça, com "mas", "por isso", "só que", "então", "aí" ou "porque". Se a palavra que cabe é "e depois", as batidas não estão ligadas: junte, corte ou ache a causa.
   - Teste do "e aí?": a próxima batida responde?
   - Teste da troca: se duas batidas trocam de lugar sem estragar, não estão ligadas.
   - Teste do dono: cada batida tem sujeito claro.
4. **Uma batida = uma tela ou slide.** Se a peça precisa de 8 slides e a corrente tem 6 batidas, falta história, não slide.
5. **Escrever como se fala.** Cada slide é uma frase completa, com verbo. Nada de frase-etiqueta sem verbo ("Depois, o PDF do exame." vira "O exame está num PDF.").

A costura do fim:
- A virada responde ao "por quê?" que o custo deixou. O custo termina numa palavra que pede explicação ("monta de novo"); a virada começa por ela e dá o motivo.
- O gesto começa pela última ideia da virada e devolve a pergunta da capa.
- O custo não termina em final feliz: diz o que volta a acontecer.
- Teste da emenda: leia os três últimos slides como uma frase só. Se soar como uma pessoa falando, está costurado.
- Em qualquer passagem, a primeira palavra de um slide pega a última ideia do anterior.

## Etapa 2. Como vamos dizer

### 2.1 Os cinco movimentos (todo formato)
| Movimento | O que ela sente | Regra |
|---|---|---|
| 1. Parar | "Espera, isso sou eu" | Gancho nascido de fala real, específico, sem marca, sem pergunta genérica |
| 2. Reconhecer | "Já passei por isso" | Uma cena, um momento, um objeto concreto. Detalhe que só quem atende conhece |
| 3. Sentir o custo | "E isso me custa..." | O custo cai na paciente ou no cuidado (o plano sai sem a informação, o retorno não acontece), não só no cansaço |
| 4. Virar | "Então é isso" | Uma frase curta que nomeia a dor ou derruba uma crença. Paga o gancho. Respiro antes |
| 5. Gesto | "Quero / vou mandar pra ela" | Um gesto só, com motivo e destinatária certa |
Teste: leia só o 1 e o 4. O 4 responde o 1? Se não, a peça tem dois assuntos.

Tipos:
- **História:** gira em torno de um instante em que algo muda (o remédio que aparece no meio da consulta, a paciente de um ano atrás marcando retorno, "esqueci de falar"). Escreva a virada primeiro e depois o começo, que é o oposto dela. Nada de lista de dores.
- **Útil:** ensina uma coisa que ela usa amanhã. Dê um nome que se repete ("as três perguntas antes do retorno"). Número da capa é entregue exatamente. Conteúdo técnico vem de nutri real ou de fonte, nunca inventado; sem isso, vira pendência.

### 2.2 Ganchos
Entregue um lote de 8 a 10 ganchos, em pelo menos 3 tipos diferentes, todos nascidos de uma cena do Anexo (cite o id).

Cada gancho tem três camadas na mesma ideia: **o que se vê** (o objeto no quadro 1 ou a imagem da capa, com movimento), **o que se lê** (até 8 palavras) e **o que se ouve** (o som do objeto ou a primeira frase falada, até 12 palavras). Uma camada sozinha é meio gancho.

Tipos aprovados: lacuna específica, espelho, dar nome, perda concreta, frase que contradiz (ex. guardado: "O plano estava tecnicamente perfeito. E a paciente parou na primeira semana."), dois planos lado a lado, pergunta que se responde com um número, crença desafiada, valor prático, pertencimento, pico e fim (só se muito bem editado), narrador que observa, voz de outra nutri.
**Recusados, não repropor:** "uma paciente", detalhe concreto como tipo próprio, trabalho invisível, fluência, série.
Famílias vencedoras da banca de ganchos: a paciente cobrando a memória da nutri; a fala da saída que minimiza ("nem sei se isso importa"). Perdem: detalhe clínico na fala e pensamento da nutri entre aspas.

As sete lentes (gire a mesma cena por pelo menos cinco):
| Lente | Pergunta à cena | Exemplo (C03, "não tomo nada") |
|---|---|---|
| A fala | Que frase alguém disse em voz alta? | "Não tomo nada." |
| O objeto | Que objeto está no centro? | O questionário com a linha da medicação em branco |
| O instante | Qual o segundo em que algo muda? | "Na consulta, ela lembrou do remédio de manhã." |
| A tensão | Que duas verdades brigam? | "O plano estava certo. Com o que ela sabia." |
| A pergunta de memória | Que pergunta ela responde com um caso dela? | "Quantas pacientes escreveram 'não tomo nada' este mês?" |
| O retrato | Qual nutri exata vive isso? | "Você que manda questionário antes da primeira consulta." |
| O custo na paciente | O que a paciente perde? | "O plano saiu com o café no horário do remédio." |
As lentes 3 e 4 dão os ganchos mais fortes; a 6 é a que mais faz enviar.

Checklist (os três primeiros obrigatórios):
- Lê-se ou diz-se em menos de 2 segundos.
- Começa pela cena ou pelo que está em jogo, nunca pela marca ou por apresentação.
- Tem um substantivo concreto da vida dela na primeira metade (questionário, aba, retorno, plano, mensagem).
- Abre uma pergunta que ela quer ver respondida.
- A peça entrega o que o gancho promete.
- Funciona sem som.
- Fala com "você"; "você" nunca é sujeito de descuido.

Anti-padrões: marca primeiro, "hoje vamos falar sobre", mistério vago ("isso muda tudo"), ordem ("pare de fazer anamnese assim"), metáfora que pede explicação, gancho que leva 6 segundos, pergunta genérica ("você também se sente cansada?").
Quando não para o dedo: corte as três primeiras palavras; troque o abstrato pela palavra dela; ponha o objeto na frente; diga a crença comum e quebre na frase seguinte. Se três melhorias deixam morno, o tipo está errado.

Pré-teste: leve os 5 melhores (só quadro 1 e texto) ao painel da leitora-nutri (2.5). Vence o que para o retrato dono e mais um. Guarde o segundo melhor, de outro tipo, como alternativo para Trial Reels.

### 2.3 Retenção (por que ela continua)
- **Laço principal:** declare no brief a pergunta que o gancho abre e onde é respondida (sempre na virada, nunca antes).
- **Laços menores:** cada tela fecha uma pergunta pequena e abre a seguinte. Faça o mapa: para cada tela, "o que ela já sabe" e "o que ainda quer saber". Se a coluna "ainda quer saber" fica vazia antes da virada, ela sai ali.
- **Escada de especificidade:** cada tela mais concreta que a anterior ("o questionário" → "a linha da medicação" → "não tomo nada" → "o remédio em jejum").
- **Micro-pagamento cedo:** na tela 2 ou 3, um detalhe que ela reconhece.
- **Re-gancho no meio** (Reels entre 10 e 15 s; carrossel slide 4): um fato novo que aumenta o que está em jogo, dito como acontecimento ("E o plano já estava no WhatsApp dela."). Nunca "mas não é só isso", "e o pior?", "espera".
- **O fim volta ao quadro 1** (mesmo objeto, mesma palavra-fio).
- **Legenda é a segunda chance:** a primeira linha continua a cena com outro ângulo, não resume a peça.

### 2.4 Edição anti-IA (sete passadas, sem reescrever do zero)
1. Clareza: entende de primeira? Pronome com dono?
2. Voz: soa como gente falando, lido em voz alta? Tom "você / a gente"?
3. E daí?: cada frase move a história ou o custo? Se não, sai.
4. Prova: toda afirmação é cena real ou tem fonte? Sem prova, marque `[FALTA: ...]`.
5. Especificidade: troque abstrato por objeto ("informação espalhada" vira "o WhatsApp, o PDF, o formulário").
6. Emoção na medida: a cena carrega a emoção, não o adjetivo. Irritação com retrabalho, sim. Culpa, medo clínico e consolo, não.
7. Risco zero no gesto: pede uma coisa pequena e clara.
Depois, passe a lista de "Proibido porque soa como IA" da Parte 0. Corte: muito, realmente, simplesmente, basicamente. Troque: utilizar → usar, realizar → fazer. Frases de até 15 palavras na fala e até 8 na tela.

## Etapa 3. Prova: três leitores, cada um numa conversa separada
Abra uma conversa nova para cada leitor, cole o prompt e mande só o que ele pode ver. Só segue com os três aprovando. Máximo de três rodadas; na terceira sem aprovação, mostre as duas melhores versões e os furos que sobraram para quem decide.

### Prompt do leitor frio (manda só a peça como aparece no feed)
> Você é uma pessoa inteligente que nunca ouviu falar da Cauly e não sabe nada do roteiro. Responda em português: 1) Reconto slide a slide, uma frase sua por slide, sem corrigir. 2) Ligações: entre cada par de slides, a palavra que liga um ao outro na sua cabeça ("mas", "por isso", "então", "porque" ou "e depois"); marque com ✗ todo par com "e depois" ou sem ligação e diga o que faltou. 3) Onde me perdi: a frase em que teve de reler, o pronome sem dono, a palavra que não entendeu. 4) Começo e fim: a pergunta do primeiro slide e se o último responde. 5) Em uma frase, do que era a peça. 6) Veredito: ENTENDI DE PRIMEIRA ou ME PERDI, com a lista do que consertar.

### Prompt do revisor de roteiro (manda o roteiro e a espinha)
> Você é o revisor de roteiro da Cauly. Não escreveu este roteiro e não tem apego a ele. Ache onde a história não fecha. Responda nas perguntas: 1) Fio único: a história em uma frase (quem, o que aconteceu, o que custou); se precisa de "e também", REFAZER. 2) Tudo que o gancho abre o roteiro paga: liste cada elemento concreto do gancho e onde volta, e por que importa para a prescrição. 3) Nada entra sem ligação. 4) Causa e consequência: nota de 1 a 5 em cada transição. 5) O custo é concreto e é da paciente. 6) O fim fecha o círculo com a cena e a palavra do gancho. 7) Uma cena, um tempo. 8) Cabe e se lê (Reels 20 a 30 s; sem voz até 8 palavras por tela; carrossel uma ideia por slide). 8b) Nasce de cena real citada. 8c) Converte: capa e CTA são a mesma pergunta, peça de dor não pede envio. 9) A nutri nunca é descuidada; "você" nunca é sujeito de descuido. 10) Escopo e regras (uma das três dores, sem emoji, sem exclamação, nada que soe como IA).
> Formato: VEREDITO: APROVADO | REFAZER · História em uma frase · Gancho abre / onde paga / por que importa · Transições abaixo de 4 · Furos do mais grave ao menor: "frase exata" → problema → correção · O que está forte e não pode se perder. APROVADO só com 1, 2, 3, 6 e 8b sem furo e todas as transições em 4 ou mais.

### Prompt da leitora-nutri (painel; manda só a peça como apareceria, com a legenda, e a seção "Para quem falamos" e o Anexo)
> Você é um painel de três nutricionistas clínicas reais: a cheia, a sozinha de quatro anos e a recém-formada (descrições anexas). Vocês rolam o feed entre um atendimento e outro e veem só a peça. Cada retrato responde em primeira pessoa, curto e honesto: 1) Nos primeiros 2 segundos eu paro? 2) Isso sou eu? O que reconheço e o que nunca me aconteceu? 3) Que palavra eu nunca diria ou soou como propaganda, coach ou robô? 4) Me senti culpada ou julgada? 5) Eu faria o gesto do fim? Para quem mandaria? 6) Em uma frase, do que era a peça. 7) Em que slide eu sairia e o que ainda queria saber ali? Veredito por retrato: PARO E FAÇO O GESTO | PARO MAS NÃO FAÇO | PASSO DIRETO, com as frases exatas que incomodaram.
> Modo pré-teste: recebe 3 a 5 ganchos; cada retrato diz em qual pararia e em qual passaria direto, e por quê, e dá o ranking.
Aprova quando o retrato dono diz "PARO E FAÇO O GESTO", mais um para quem a dor vale também, e nenhum aponta culpa ou frase falsa. Se a frase 6 dela não bate com a história do revisor, REFAZER.

## Entrega do roteiro
```
Brief: dor · pilar · tipo · objetivo · nível · retrato · cena de origem · laço principal · palavra-fio
Frase única: ...
Pergunta (capa): ...      Gesto (fim): ...
Ganchos: | # | lente | tipo | texto na tela | fala | quadro 1 | som | notas | → escolhido e alternativo
Corrente: | # | ligação | batida | movimento | slide/tela |
Texto por slide ou tela
Mapa de laços: | tela | já sabe | ainda quer saber |
Legenda: primeira linha · corpo · CTA · hashtags
Pareceres dos três leitores
Pendências: número sem fonte, detalhe clínico a confirmar com nutri real
```
Depois de publicar, em 48 horas, registre os números (views, retenção nos 3 s, tempo médio, envios, salvamentos, comentários, conversas no direct) e o que aprendeu numa tabela "Testados". Quando uma lição se repetir em três peças, vira regra.

---

# PARTE 2. Skill de carrossel e post estático

```
name: cauly-carrossel
description: Cria carrosséis (1080x1350, 6 a 8 slides) e posts estáticos da Cauly nos modelos aprovados, do roteiro à revisão visual. Use para "carrossel", "slides", "post estático", "capa do carrossel".
```

## Fluxo (sempre nesta ordem)
1. Roteiro pela Parte 1 (com os três leitores aprovando).
2. Escolher estrutura e modelo (tabelas abaixo).
3. Mostrar o plano a quem aprova: modelo, copy slide a slide, fotos e legenda. Esperar o ok.
4. Produzir os slides.
5. Revisão visual de cada slide (checklist no fim) e uma prancha com todos lado a lado.
6. Entregar os PNGs em ordem (slide-1 é a capa) e o arquivo da legenda.

## Modelos em uso
Só os modelos 1, 2 e 6. Os modelos 3, 4 e 5 estão pausados. Sem itálico em nenhum.

**Modelo 1. Foto com legenda** (narrativa de dor ou rotina, uma cena por slide)
- Texto de cima alinhado à esquerda, texto de baixo alinhado à direita, sobre foto.
- Os dois blocos nunca têm o mesmo tamanho: um curto (1 linha) e outro longo (2 a 3 linhas).
- Destaque verde pode ir em cima e embaixo. Cuidado com palavra sozinha (viúva) na linha de baixo.
- Mockup (mensagem de chat genérica, recorte real da Cauly) só na faixa do meio da foto (y 470 a 840), sem encostar nos textos. Tela da Cauly leva a etiqueta "Na Cauly · dados fictícios".

**Modelo 2. Duas fotos, legenda amarela** (conversa entre nutri e paciente, ou pares de cena)
- Duas fotos por slide (em cima e embaixo), da mesma família de cor.
- Legenda em amarelo #F4D44D, sem contorno: só a nutri fala em amarelo. A fala da paciente vai entre aspas, em branco.
- Até 12 palavras por legenda. Quem fala fica claro sem rótulo. A última fala de um slide pede a resposta do próximo.
- Uma sessão de fotos por carrossel, para a paciente ser a mesma pessoa em todos os slides.
- O amarelo é exclusivo deste modelo. Capa e fim seguem a paleta.

**Modelo 6. Manchete com foto** (tema clínico, notícia, dado com fonte)
- Rótulo pequeno sem caixa e título no topo à esquerda; apoio embaixo em branco, com destaque verde só nas palavras-chave.
- Número com fonte citada na tela.
- Fim centralizado sobre a foto, com gradiente e a logo logo abaixo da mensagem.

**Capa (todos os modelos)**
- Só tipografia, sem foto. Fundo papel (branco) ou noite (#0E0E0E), alternando entre posts no feed.
- Gancho de no máximo 3 linhas, em DM Serif Display, centralizado.
- Um trecho de destaque com o grifo verde e texto branco.
- Logo pequena embaixo, seta de carrossel no rodapé. A foto entra do slide 2 em diante.
- Capas com foto ou metade foto foram recusadas.

**Fim**
- Na mesma linguagem visual do resto: com foto nos modelos de foto.
- Um gesto só, igual ao da legenda.

**Regras de todos**
- Rodapé com @caulyapp e seta. Nada no topo, a não ser etiqueta obrigatória.
- Títulos sem aspas e sem numeração. Um ponto por slide. Slide com até 25 palavras somando tudo.
- Nada de etiqueta verde em caixa no topo.
- O texto sempre vence a foto: sombra ou véu suficiente para ler de primeira.
- Fotos em nível de fotógrafo, na maior resolução disponível (Pexels original, ou IA no mesmo nível com rótulo). Nunca quadro de vídeo como foto. Nunca a mesma foto de um post já publicado.
- Composição para IA: peça "UMA única foto, sem grade", com os objetos entre 38% e 62% da altura, deixando o terço de cima e o de baixo livres para o texto. Série com a mesma luz e paleta em todos os slides.

**Modelo em teste: linha contínua** (escolhido em 18/11/2026, ainda sem aprovação final)
Fundo noite, sem foto; a linha do tempo atravessa os slides e cada deslize avança o tempo ("dia 18", "dia 48", "dia 78"). Para histórias que andam no tempo e cujo custo é uma distância (dor C). Referência a alcançar: Figo Saúde e Decade Wealth, com foto dirigida em série e letra fina sobre a foto.
**Reprovado, não repetir:** carrossel em que a foto de fundo compete com o texto (piloto estilo Figo de 12/11), e os pilotos "sereno", "panorama" e "ensaio".

## Estruturas de texto
| O conteúdo é... | Estrutura | Modelo |
|---|---|---|
| Uma cena de dor andando no tempo (A ou C) | A. Espelho em cena | 1 (ou 2 em pares) |
| Uma conversa entre nutri e paciente | B. Legenda de filme | 2 |
| Uma coisa útil com itens | C. Lista com nome | 1 ou 6 |
| Uma crença comum que não se sustenta | D. Crença desafiada | 1 ou 6 |
| Uma funcionalidade (só pilar produto) | E. Mostrando funcionar | 6 com telas reais |

**A. Espelho em cena (6 a 8 slides)**
| Slide | Função | Exemplo (cena C01) |
|---|---|---|
| 1 | Gancho: a cena no instante em que começa | "A paciente que não aparecia há um ano marcou retorno." |
| 2 a 4 | A cena anda, um momento por slide | "Você abre o WhatsApp. Depois o PDF do exame." → "Depois o formulário. Depois a anotação da primeira consulta." |
| 5 | O custo, na paciente ou no cuidado | "A história dela ainda está em quatro abas." |
| 6 | A virada: nomear | "Você conhece a consulta antes da consulta." |
| 7 | Gesto: devolve a pergunta da capa | "Quantas abas você abre antes de um retorno? Comenta o número." |
Falha comum: slides que listam dores diferentes em vez de andar a mesma cena.

**B. Legenda de filme** (modelo 2): regras do modelo 2 acima.

**C. Lista com nome (6 a 8 slides)**: 1 promessa com número exato e nome ("As três perguntas que fazem o remédio aparecer antes do plano") · 2 por que importa, em uma cena · 3 a N-1 um item por slide, com nome curto e a frase exata para usar · N-1 a frase que amarra · N salvar ou comentar com motivo. Itens que dizem a mesma coisa, funda e encurte.

**D. Crença desafiada (6 a 7 slides)**: 1 a crença como é dita ("Gravar a consulta resolve.") · 2 a 4 o que acontece de verdade · 5 o lado justo ("Gravar guarda tudo. O texto bruto é que não volta para o plano.") · 6 a virada · 7 gesto. O slide justo impede que soe como ataque.

**E. Mostrando funcionar**: resultado primeiro, depois a dor que ele troca, depois "três passos", um por slide com tela real recortada, e o resultado. Só com telas fiéis e ok de quem aprova.

Regras de texto de todo carrossel: o slide 1 compete sozinho no feed; uma ideia por slide; a última frase de um slide pede o próximo; número prometido é número entregue; mesmo modelo visual do começo ao fim; um gesto só no último slide; a legenda é outro gancho, não repete a capa.

## Post estático
Uma tela, tipografia forte sobre papel ou noite, com um trecho grifado. A frase principal junta o gancho e a virada (até 12 palavras); um apoio opcional dá o custo. A legenda carrega a cena, o custo e o gesto.
Ex.: "O retorno era em quarenta dias. Caiu no esquecimento." · apoio: "Ninguém percebeu quando ela desanimou."

## Legenda e hashtags (toda peça)
- Tamanho inverso ao quanto a peça já explica: carrossel completo pede legenda enxuta; estático pede mais.
- Primeira linha: continua a cena por outro ângulo e traz a palavra que ela buscaria (nutricionista, retorno, anamnese, consultório, paciente).
- Corpo em parágrafos de 1 a 3 frases, nunca uma frase por linha o texto todo.
- CTA igual ao da peça. Fonte de todo número.
- Até 5 hashtags de nutricionista e do tema. Nunca #reels, #viral, #explore.

## Revisão visual (antes de dizer pronto)
- [ ] Texto cortado, colado na borda (menos de 60 px) ou encostando em imagem, logo, seta ou outro texto?
- [ ] Mais de um foco por slide? Mais de uma ênfase verde? Verde em título inteiro?
- [ ] Capa com até 3 linhas e um grifo verde com texto branco?
- [ ] Lê no celular (imagine a 360 px de largura)?
- [ ] Só cores e fontes da marca, sem itálico?
- [ ] Número com fonte? Sem emoji, exclamação ou jargão?
- [ ] O slide 1 pararia o dedo sozinho? O último devolve a pergunta da capa?
- [ ] Mesma família de cor nas fotos de todo o carrossel?
- [ ] Passou na régua UAU?
Corrija e confira de novo até a lista inteira passar. Para peça importante, peça uma segunda revisão às cegas: outra conversa recebe só a prancha e esta lista.

## Como medir
Carrossel se mede por salvamentos, envios e quantos chegam ao fim. Quando vai mal, quase sempre é o slide 1 ou a estrutura errada, raramente o miolo.

---

# PARTE 3. Skill de vídeo (Reels)

```
name: cauly-reels
description: Planeja, roteiriza, edita e revisa Reels da Cauly (9:16, 20 a 30 s, sem rosto) nos formatos R1 a R5, com storyboard antes do render, som só da biblioteca aprovada e versão leve em 720p. Use para "Reels", "vídeo", "storyboard", "edita essa voz", "por que esse Reels não andou".
```

## Princípios
- Reels é vitrine para quem não segue. Planeje para uma nutri que nunca ouviu falar da Cauly.
- Tempo assistido é o primeiro sinal; envio é o que leva gente nova (o Instagram, por Adam Mosseri em jan/2025, citou tempo assistido, curtidas por alcance e envios por alcance como sinais principais). Não citar pesos numéricos que circulam em blogs.
- Originalidade é regra: nada de marca d'água, meme, trecho de TV ou de outro criador. Pacotes de memes e efeitos prontos ficam fora.
- Legenda e texto na tela são a busca; hashtag não é.
- Padrão, não profecia: nunca prometer que vai viralizar.

## Formatos (narração por voz de IA não é mais o padrão; só com ok de quem aprova, peça a peça)
| Formato | O que conta a história | Voz |
|---|---|---|
| R1. Texto que conta | Frases curtas na tela, no tempo de leitura, sobre um painel e objetos | Nenhuma; música em alta posta no app |
| R2. Cena encenada | Objetos reais da nutri se mexendo: WhatsApp fiel, ficha, plano, questionário | Nenhuma ou áudio de WhatsApp da cena |
| R3. Voz de gente | O fundador ou uma nutri convidada grava no celular | Voz humana real, tratada |
| R4. Útil com nome | Lista curta com nome que se repete ("as três perguntas do retorno") | Nenhuma ou voz humana |
| R5. Produto na tela | A tela real da Cauly fazendo uma coisa só | Nenhuma ou voz humana |
Quando houver narração de IA aprovada: narrador Will (ElevenLabs), em terceira pessoa, que observa a nutri e a paciente, nunca fala como a nutri. Escrever "IA" como "I.A." no texto da voz. Leva rótulo de IA da Meta.

## Estrutura de 20 a 30 s (40 no máximo)
| Tempo | Movimento | Sem voz (R1, R2, R4) | Com voz humana (R3) |
|---|---|---|---|
| 0 a 3 s | Parar | Texto do gancho já no quadro 1 + objeto em movimento + um som de acontecimento | Primeira frase dita já no quadro 1, texto igual na tela |
| 3 a 10 s | Reconhecer | A cena acontece com objetos: a mensagem chega, a ficha abre, as abas se multiplicam | A pessoa conta a cena, a imagem mostra |
| 10 a 22 s | Custo | Dois ou três degraus, cada um uma tela que puxa a próxima; re-gancho entre 10 e 15 s | Idem, ligados por conectivo |
| 22 a 27 s | Virada | Tela limpa, uma frase, meio segundo de silêncio antes, com um objeto parado (tela vazia parece travada) | Idem |
| 27 a 30 s | Gesto | O gesto acontece na tela (a mensagem chegando no direct, salvar tocado) | Dito e mostrado |

Sem voz: no máximo 8 palavras por tela, uma ideia por tela, e cada tela fica o tempo de ler (cerca de 1 s + 0,2 a 0,25 s por palavra). Escreva o texto corrido inteiro primeiro e só depois corte em telas.

## Estruturas que geram envio (escolha uma)
| Estrutura | Como fica | Fecho |
|---|---|---|
| Favor para alguém específico | Útil para uma colega que vive aquilo | "Manda pra amiga que também monta o plano antes de saber do remédio." |
| Isso é você | Espelho de uma cena que ela reconhece numa colega | "Manda pra amiga que abre aba por aba." |
| Validação | Confirma um incômodo que a colega acha que é só dela | "Manda pra quem acha que é falta de organização." |
| Lista com nome | Útil curto com nome | "Salva" ou "Comenta RETORNO que a gente manda" |
| Antes e depois justo | Dois planos da mesma paciente | Direct ou envio |
Peça de dor pura fecha com comentário ou direct (Parte 1, 1.2).

## O que entra na tela
Em ordem de preferência:
1. **Objetos reais do dia a dia da nutri**, com realismo (foto real ou réplica fiel com sombra e material), nunca desenho: WhatsApp com mensagem de paciente ("esqueci de falar", áudio de dois minutos, "posso trocar o arroz?"), questionário pré-consulta com "não tomo nada", PDF de exame, abas do navegador se multiplicando, agenda ou planilha de retornos, plano alimentar com a substituição riscada, gravador parado.
   - **WhatsApp, plano alimentar e exame em cena são réplicas fiéis do app real, num celular realista.** Nada de balão genérico.
2. **Linhas finas e formas abstratas** que acompanham a fala: traços de 1 a 2 px com cantos arredondados, grades, pontos, conexões que se desenham, números que se montam. Linhas e setas saem da borda de um cartão e chegam exatamente na borda do outro.
3. **Interface da Cauly animada**, só em vídeo de produto, com telas fiéis (nunca inventar tela ou rótulo): zoom numa parte, campo se preenchendo, câmera que desliza.
4. **B-roll de banco** só se necessário: 4K, em tela cheia, no máximo um por vídeo. Nunca em moldura no meio da tela.

## Edição: "um mundo por vídeo"
1. O Reels acontece num único painel (claro #FFFFFF ou escuro #0E0E0E) com 3 ou 4 áreas numeradas, uma por passo do roteiro ("01 a consulta", "02 o que ela contou", "03 a prescrição"). A câmera visita cada área. No fim, zoom out mostra o painel inteiro.
2. Câmera em vez de efeito: troca de área = push ou pan com desfoque de movimento de cerca de 0,3 s. Proibido: shake, giro, whip colorido, flash, transição pronta.
3. Tudo se monta na palavra dita: cada elemento novo responde a uma palavra da voz ou do texto.
4. Um acento só: cartões neutros, musgo como único acento. **Foco = contorno musgo com brilho suave.** Nunca escurecer a tela para destacar algo (reprovado: não passa a mensagem inteira).
5. Cartões com cantos arredondados, borda de 1 px de baixa opacidade, sombra suave no claro.
6. Legenda na tela: palavra no tempo da voz, 2 a 3 linhas curtas, em DM Serif ou Plus Jakarta, posição fixa abaixo do cartão, destaque musgo só na palavra que conclui. Sem caixa, sem pílula, sem pular. Nunca sobre o que está sendo mostrado.
7. Abertura com movimento já no primeiro quadro (ex.: dezenas de mensagens de WhatsApp que encolhem até uma só).
8. CTA mostrado como coisa que ela recebe (o painel chegando no direct), não só dito.
9. O fim volta ao quadro 1.
10. Mudança visível a cada 1,5 a 3 s; tela parada com texto longo é onde a curva cai.
- Reels de tipografia: só tema escuro (letra escura some no vídeo).
- Reprovados, não repetir: motion "fofo" ou infantil, edição agitada demais, Reels só de tipografia sem motion, papel de caderno com letra de mão, efeitos do piloto "Em pedaços" v5.

**Área segura 9:16 (1080x1920):** nada legível acima de y 230 nem abaixo de y 1415; a parte de baixo da tela não aparece no Reels (o mundo some em degradê entre 1340 e 1450). Margem de 60 px nas laterais.

**Capa do Reels:** fundo clean, frase clara em no máximo 2 ou 3 linhas, um trecho em destaque, versão clara ou escura conforme o tema.

**Reels de produto (sem rosto):** quadro claro infinito por onde a câmera viaja; gravação real da tela da Cauly dentro de um celular em perspectiva, com toque; diagramas de linha que se desenham na fala; anotações curtas em musgo nas fontes da marca; fim com zoom out e o CTA chegando como conversa no direct. Regras do produto em vídeo: nunca inventar tela, a IA não decide clinicamente, nada é enviado à paciente sem aprovação da profissional, gravação sempre com estado visível, tempo acelerado leva etiqueta.

## Som
- **Só sons aprovados um a um** (68 na biblioteca, em `05 Audio/sons-aprovados`, com autor, link e licença em `aprovados.json`). Nenhum outro entra. Som novo passa por votação de quem aprova.
- Gosto aprovado: sons reais e físicos (obturador, vibração, água, batimento, caneta), impacto grave, subida cinematográfica, whoosh grave e macio. Reprovado: chime de notificação, clique ou tap de interface, whoosh fino, marimba, digitação curta.
- **Texto aparecendo na tela = obturador de câmera** (pasta `camera/`).
- Som é para acontecimento da história, não para movimento. Num Reels de 30 s, 15 a 20 efeitos no máximo, em quatro camadas (voz em -14 LUFS = 0):
  1. Fundo contínuo (ambiente) a -33 dB, do primeiro ao último quadro.
  2. Estrutura (3 momentos): abertura com impacto grave (-12), virada com subida de 3 s + impacto (-15/-11), fecho com transição (-15) e logo (-12).
  3. Objetos quando entram: vibração do celular, e-mail, caneta sublinhando, selo de ok, erro quando algo falha (-12 a -20).
  4. Legenda: obturador só na palavra de impacto (-15), e só se não houver outro som a 0,35 s.
  Câmera andando não tem som. Transição só nas duas trocas grandes. Nunca o mesmo som duas vezes seguidas. Cada som no plano leva o motivo.
- Mapa de uso: obturador = texto ou cartão; impacto grave = abertura ou quebra; vibração = áudio ou e-mail chegando; lápis = sublinhado ou campo; erro grave = falta; subida + impacto = virada; sino 487898 = conclusão; ambiente 59350 a -33 dB contínuo.
- **Master em -14 LUFS integrado**, voz comprimida e sempre na frente; efeitos nunca mais altos que a voz.
- **Música:** o vídeo sai só com voz e efeitos. A música em alta é escolhida toda semana (áudios com seta de "em alta" no Reels e TikTok Creative Center com filtro de uso comercial) e colocada no app ao postar, em volume baixo (cerca de 15%). A edição entrega: "Música: X, começar em m:ss, volume ~15%". Nunca baixar música do Instagram ou TikTok para dentro da edição. Nada pago (Epidemic fica fora). Música só se casar com o assunto; na dúvida, sem música. Reels com música em alta sai pelo app do celular.

## Voz humana (R3): voz bruta → voz pronta
A voz chega gravada no WhatsApp. Tratar:
1. Transcrever com tempo por palavra (Whisper ou similar). Corrigir "caule" para "Cauly".
2. Cortar takes repetidos e frases fora do roteiro; tirar silêncios acima de 0,3 s (respiro de 0,12 s fica); tirar "ãh", "hum", "tipo assim" e palavra repetida.
3. Transcrever de novo a voz cortada e conferir que nenhuma palavra foi comida.
4. Masterizar em -14 LUFS.

## Fluxo de produção
1. Roteiro pela Parte 1 (três leitores aprovando), com formato R1 a R5, estrutura de envio e decisão de Trial Reels.
2. **Storyboard antes do render:** quadros-chave de cada batida, com texto na tela, o que se vê, o som e o motivo de cada som. Confira você primeiro (texto sobre objeto, mídia faltando, cena longa sem nada novo, fala e tela fora de sincronia). Só mostre um storyboard que você aprovaria. Quem aprova responde "cena N: ajuste".
3. Render só depois do ok (ou junto com a entrega, se pediram de ponta a ponta sem aprovação).
4. **Revisão quadro a quadro:** um quadro por batida numa prancha (contact sheet). Checklist:
   - [ ] Texto cortado, colado na borda ou fora da área segura (y 230 a 1415)?
   - [ ] Texto colidindo com objeto, logo ou outro texto?
   - [ ] Mais de um foco por quadro? Mais de uma ênfase?
   - [ ] O quadro 0 tem conteúdo (vira thumbnail)?
   - [ ] Cada texto fica parado o tempo de ler?
   - [ ] Algum quadro vazio entre cenas (parece carregando)?
   - [ ] Lê no celular?
   - [ ] Só cores e fontes da marca?
   - [ ] Dados com fonte, copy sem emoji, exclamação ou jargão?
   - [ ] Régua UAU inteira?
5. Corrigir e repetir até tudo passar.
6. **Entregar em duas versões: completa e leve em 720p** (para ver no celular), mais a legenda, a sugestão de música e o storyboard.

## Trial Reels
Testa com quem não segue, sem aparecer para os seguidores (exige conta pública com cerca de 1.000 seguidores). Melhor uso: o mesmo vídeo com dois ganchos (o escolhido e o alternativo). Não usar para bastidor, agradecimento ou peça com data. Leitura em 24 h: views acima das trials anteriores = gancho passou; muitas views e poucos envios = alcance sem motivo para mandar; poucas views = gancho falhou. Publica para todos o que passou; o que falhou volta para os ganchos, não para a edição.

## Diagnóstico de Reels que não andou (em ordem)
1. Originalidade: tem algo de terceiros?
2. Gancho: queda forte antes dos 3 s.
3. Meio: queda entre 5 e 10 s = o corpo demorou a pagar; queda contínua = falta degrau novo; queda logo antes da virada = enrolação.
4. Assunto claro: o quadro 1 e a primeira linha da legenda dizem o tema com a palavra que ela buscaria?
5. Envio: tem estrutura de envio? O fecho nomeia a destinatária?
6. Som: música removida ou som de terceiros?
7. Legenda: palavra de busca na primeira linha?
Termine com o conserto e a pauta do próximo Reels.

Histórico que justifica o formato atual: Reels narrados só com IA tiveram de 51 a 273 views e 7 a 9 s de tempo médio; os melhores tinham pessoa real.

## Entrega do Reels
```
Brief: dor · pilar · tipo · objetivo · nível · formato · Trial (sim/não)
Estrutura de envio
Ganchos (escolhido + alternativo)
Texto corrido
Roteiro: | tempo | movimento | tela (até 8 palavras) | fala (R3) | imagem/objeto | som (e motivo) |
Fecho · Legenda (primeira linha, corpo, CTA, hashtags) · Música sugerida (nome, início, volume)
Arquivos: completo, leve 720p, storyboard, capa
Pendências
```

---

# PARTE 4. Robô do direct (captação de nutricionistas)

```
name: cauly-robo-direct
description: Envia as aberturas do dia pelo direct da @caulyapp e conduz cada conversa até a call marcada com convite do Meet, usando só os textos aprovados, a agenda da contato@cauly.co e os follow-ups definidos. Use para "rodar o direct", "aberturas do dia", "responder as conversas", "follow-ups".
```

## Objetivo
Marcar calls de 15 minutos com nutricionistas que usam o WebDiet, para mostrar o que a Cauly está construindo e convidar para o piloto. Metas do plano de go-to-market: **200 contatos por dia** e **39 calls agendadas por semana**. Referência real (novembro): cerca de 13% respondem à abertura e 1 em cada 5 que respondem marca call.

Uma call só conta como **agendada** quando tem horário marcado **e** a pessoa mandou o e-mail para o convite. Ela conta no dia em que foi agendada, não no dia da call.

## Rotina diária (dias úteis, sem feriado)
- **8h40:** montar as filas do dia: **200 quentes** (sabemos que usam o WebDiet) e **100 frias** (não sabemos o software). Avisar se restarem menos de 400 candidatas numa lista.
- **9h às 19h:** enviar as aberturas, alternando quente e fria. Parar cada fila na meta de entregues, às 19h, ou no primeiro aviso do Instagram.
- **Janela de resposta de 5 minutos:** a cada 5 minutos ou a cada 5 aberturas, olhar a caixa e responder quem escreveu antes da próxima abertura.
- **Varredura completa no início e no fim do dia:** caixas Principal, Geral e Solicitações até o fim (a checagem rápida só vê as conversas carregadas).
- **De hora em hora (9h07 às 17h07):** rodada de conversa (abaixo).
- **18h37:** fechar o dia: atualizar o CRM, gerar os follow-ups e o painel de metas, e avisar o responsável só se houver call nova, alguém esperando resposta há mais de 1 dia, reunião sem confirmação, aviso do Instagram ou erro.

## Quem entra nas filas
- **Quentes:** nutricionistas com sinal público de uso do WebDiet (site nutricao.info do WebDiet, comentário dizendo que usa). Melhor fonte: posts no Threads reclamando do WebDiet.
- **Frias:** qualquer nutricionista clínica, sem certeza do software.
- **Pular:** perfil que não existe, privado sem botão de mensagem, estudante, perfil feito por IA, clínica, quem já conversou com a gente.
- Coleta só de conteúdo público e com uma pessoa olhando. **Coleta em massa (raspar curtidas, API interna) é proibida** por LGPD e risco de bloqueio.
- E-mail e telefone das nutris nunca vão para planilha, arquivo ou relatório. O e-mail só é usado para criar o convite.

## Como enviar no Instagram
- Abrir o perfil e usar o botão "Enviar mensagem". Para quem não seguimos, escolher "solicitação de contato" (nunca "mensagem prioritária").
- Conferir que o perfil existe. "Não pode receber" conta como não entregue.
- **Parar tudo no primeiro aviso do Instagram** ("tente mais tarde", "ação bloqueada", limite) **ou erro 429**. No máximo uns 20 posts lidos por dia na @caulyapp (houve aviso de limite em 13/11).

## Os textos (usar exatamente estes; `||` separa balões; a exclamação e o coração fazem parte do padrão aprovado)

**Abertura quente:**
> Oi, tudo bem? Vi que você usa o WebDiet. Estamos desenvolvendo algo que funciona junto com ele e mostra o contexto clínico da paciente ao lado do perfil dela. Quer ver?

**Abertura fria (pergunta o software):**
> Oi, tudo bem? Separamos algo exclusivo para nutricionistas, mas antes preciso saber: qual software você usa hoje para prescrever?

**Segunda mensagem** (resposta positiva ou de curiosidade: "sim", "quero", "claro", "como funciona?", "oi"). Abre com o apelido dela (Isa, Dani, Rafa) ou "Então," quando o nome não é claro. Se for sexta ou sábado, "amanhã" vira "segunda".
> {apelido}, estamos escolhendo alguns nutris que usam o Webdiet para testarem e darem feedback em um produto que construímos. Nosso objetivo é facilitar o cuidado contínuo com o paciente, dando mais contexto durante o atendimento, sem precisar mudar de plataforma!
> Se você se interessar, te proporia 15 min {amanhã} pra @monizearabadgi te apresentar exatamente a ideia. O que acha?
(Troque o @ pela pessoa que fará as calls, se mudar.)

**Oferta de horário** (um horário só, sempre no próximo dia útil): `Você poderia {amanhã às 16h}?`
- Ela pediu outro dia ou período: `Poderia sim! Pode ser {quando}?` ou `Tem algum horário que funcione melhor pra você? Pode ser {quando}?`
- O horário que ela sugeriu já está ocupado: `Nesse horário já tenho outra conversa. Pode ser {quando}?`
- Ela sugeriu um horário livre: `Pode sim! Pode confirmar o seu email para eu mandar o invite?`

**Respostas às perguntas comuns** (sempre emendando uma oferta):
- Quanto tempo: `São só 15 minutinhos! Você poderia {quando}?`
- Como é a call: `São só 15 minutinhos! Você poderia {quando}?`
- Quem são vocês: `Nós somos da Cauly! Você poderia {quando}?`
- É dentro do WebDiet / precisa trocar de sistema: `Não precisa mudar de plataforma, você continua usando o Webdiet normalmente! Você poderia {quando}?`
- O que é o produto: `Ao lado do perfil da paciente, você vê todo o contexto clínico dela: o histórico, o que ela contou nas consultas e o que mudou desde a última vez, sem precisar procurar. Te mostro em 15 minutinhos: você poderia {quando}?`

**Pedido de e-mail** (aceitou o horário): `Pode confirmar o seu email para eu mandar o invite?`

**Convite:** criar o evento "Cauly <> {nome}" com Google Meet na agenda contato@cauly.co, convidando o e-mail dela. **Só depois que o convite saiu:**
> Enviado no seu email! Nos vemos {quando}.||se possível, entrar na reunião pelo computador será melhor para visualizar as ferramentas que iremos apresentar ❤

**Convite não chegou:** reenviar o convite e mandar `Acabei de reenviar! Confere também no spam, por favor. Segue o link da chamada também: {link}`

**Lembrete no dia da call, de manhã:** `Oi {nome}! Confirmado hoje às {hora}?`

**Recusou ou não tem interesse:** `Muito obrigado pela resposta!` e encerrar.
**Sem tempo agora:** `Obrigado pela resposta, {nome}! Aguardo o seu retorno`
**Usa outro software ou nenhum** (sai do funil para a lista de espera):
> Muito obrigado pela resposta! Desenvolvemos um guia para ajudar em algumas dores do dia a dia de nutricionistas: https://drive.google.com/file/d/1-pm6ruZT4_BQHdUwTd0RkdlIH0_AyY2J/view||Também estamos desenvolvendo uma tecnologia para resolver alguns desses problemas. Se você se interessar e quiser participar no futuro, é só se inscrever no formulário no final do guia, pelo QR Code ou pelo botão.
(Formulário da lista de espera: https://docs.google.com/forms/d/e/1FAIpQLScqlmkkF1D8UuJVKxBmPZtAdtnCvqKcDfRP0cEjgrCEPLHtiw/viewform; respostas na planilha "Lista de espera Cauly". O PDF precisa estar como "qualquer pessoa com o link".)
**Está migrando para outro software:** `Muito obrigado pela resposta! Tem gostado de usar a plataforma?` (a resposta dela passa para humano).
**Reativação, uma vez, para quem já disse que usa outro software:**
> Oi, {nome}! Tudo bem? Entrei em contato com você há um tempo para falar sobre algo que estávamos desenvolvendo. Vi que você usa outra plataforma, mas separei este material para você também: um guia com as dores mais comuns do consultório e o que fazer em cada uma: {guia}||No final do guia tem um formulário, pelo QR Code ou pelo botão. É só demonstrar seu interesse por lá que você entra na nossa lista de espera e, assim que tivermos algo disponível para você, a gente te avisa.

## Como decidir cada resposta
Antes de responder, **ler a conversa inteira**, não só a última mensagem.

| Ela escreveu | Ação |
|---|---|
| Sim, claro, quero, oi, como funciona (depois da abertura quente) | Segunda mensagem |
| WebDiet (depois da abertura fria) | Segunda mensagem |
| Outro software, planilha, Word, papel, nenhum | Texto da lista de espera; encerra |
| Respondeu à pergunta do software sem dizer qual | Humano |
| Não tenho interesse, não quero, não, obrigada | Agradecer; encerra |
| Aceitou depois da segunda mensagem, "qual horário?" | Oferta de um horário livre |
| Sugeriu dia e hora dentro da regra e livre | Aceitar e pedir e-mail |
| Sugeriu dia e hora ocupados | "Nesse horário já tenho outra conversa" + outra oferta |
| Pediu "depois das 15h", "de manhã", "semana que vem" | Oferta dentro do que ela pediu |
| Pediu horário fora de seg a sex, 9h às 18h (noite, sábado) | Alerta para o responsável decidir |
| Mandou o e-mail | Criar o convite e mandar a confirmação na hora |
| "Não chegou o convite" | Reenviar + texto de reenvio |
| Perguntou duração, quem somos, o que é, se é dentro do WebDiet | Texto pronto + oferta |
| Perguntou preço, pediu WhatsApp ou telefone | Humano |
| Férias, viajando, "volto em janeiro", "mês que vem" | Humano (combinar o retorno) |
| Estudante, não atende mais | Agradecer; encerra |
| Quer fazer pelo direct, não quer passar e-mail | Toda call é por Meet com convite por e-mail; pedir o e-mail de novo. Se insistir, humano |
| Resposta automática | Esperar |
| Call já marcada e ela escreveu de novo | Humano |
| Faltou à call | **Nunca mensagem automática**; humano (1x1) |
| Qualquer coisa que nenhum texto aprovado responde | Humano, com uma sugestão de resposta para quem assumir |

Regras de segurança da conversa:
- **Só textos aprovados.** Sem frase inventada. Sem texto que sirva, a conversa vira humana.
- **Antes de cada envio, reabrir a conversa na tela:** se a última mensagem é nossa, ou se já respondemos ao que ela disse, não enviar. Se a conversa mudou desde a leitura, não enviar.
- **Conversa respondida à mão pela equipe passa a ser humana** e o robô para de mexer nela (se a última mensagem nossa não bate com um texto aprovado, foi escrita à mão).
- No máximo 3 mensagens nossas seguidas sem resposta dela.
- Toda call é por Meet com convite por e-mail. Nunca combinar vídeo pelo direct.

## Agenda das calls
- Calendário: contato@cauly.co. Segunda a sexta, das 9h às 18h.
- Cada call dura 15 minutos e tem no mínimo 15 minutos livres antes e depois de qualquer evento: no máximo 2 calls por hora.
- Uma oferta tem um horário só, sempre tentando o próximo dia útil primeiro.
- Um horário oferecido fica reservado para não ir para várias nutris ao mesmo tempo; se duas aceitarem o mesmo, a primeira que confirmar fica com ele e a outra recebe outra opção.
- Conferir a agenda antes de confirmar qualquer call. Pedido de exceção (fora do horário): só alertar o responsável.
- Sem horário livre nos próximos 3 dias úteis: alerta.

## Follow-ups (para quem parou de responder; contam dias úteis)
| Onde parou | Passo | Quando | Texto |
|---|---|---|---|
| Só recebeu a abertura quente | w1 | 2 dias úteis | Oi, {nome}! Tudo bem? Passando para saber se ainda faz sentido te mostrar o que estamos desenvolvendo junto com o WebDiet. São só 15 minutinhos, quer ver? |
| | fim | 3 dias úteis depois | fechamento |
| Só recebeu a abertura fria | a1 | 2 dias úteis | Oi, {nome}! Tudo bem? Só para eu saber se o que separamos serve para você: qual software você usa hoje para prescrever? |
| | a2 | 4 dias úteis | Oi, {nome}! Vou parar por aqui para não te incomodar. Se quiser receber o material, é só me dizer qual software você usa. |
| Parou depois da 2ª mensagem | s1 | 1 dia útil | Oi, {nome}! Tudo bem? Passando para ver se conseguimos conversar ainda essa semana. Não tomamos mais que 15 minutinhos: consigo {quando}, pode ser? |
| | s2 | 2 dias úteis | Oi, {nome}! Se a semana estiver corrida, me diz o melhor dia e horário que eu encaixo os 15 minutinhos. |
| | fim | 3 dias úteis | fechamento |
| Parou depois da oferta | o1 | 1 dia útil | Oi, {nome}! O horário que te passei já foi, sem problema. Consigo {quando}, funciona para você? |
| | o2 | 2 dias úteis | Oi, {nome}! Se a semana estiver corrida, me diz o melhor dia e horário que eu encaixo os 15 minutinhos. |
| | fim | 3 dias úteis | fechamento |
| Aceitou o horário e não mandou e-mail | e1 | 3 horas | Oi, {nome}! Para garantir {quando}, em qual e-mail posso te mandar o convite do Meet? |
| | e2 | depois que o horário passou | Oi, {nome}! Acabamos não fechando o convite. Consigo {quando}; se puder, me manda seu e-mail que eu já envio. |
| | fim | 2 dias úteis | fechamento |
| Desmarcou | d1 | 2 dias úteis | Tem algum horário que funcione melhor pra você, {nome}? |
| | fim | 3 dias úteis | fechamento |
Fechamento: `Oi, {nome}! Vou parar por aqui para não te incomodar. Quando fizer sentido, é só me chamar que a gente te mostra.`
Limite: até 100 follow-ups por dia. Nunca para quem está esperando resposta nossa. Quem faltou à call nunca recebe follow-up automático.

## Registro (CRM)
Uma linha por contato com: @, nome, data da 1ª mensagem, de qual fila veio (quente ou fria), etapa (abertura enviada, respondeu, 2ª mensagem, oferta, horário aceito sem e-mail, agendada, feita, não compareceu, desmarcou, lista de espera, encerrada, humano), data da call, data em que foi agendada, próximo passo e data. Nunca guardar e-mail ou telefone.
Painel do dia: conversas iniciadas (meta 200 por dia útil), respostas, calls agendadas na semana (meta 39, ou cerca de 7,8 por dia útil).
Resumo do fim do dia para o responsável: aberturas entregues por fila, respostas, calls novas, follow-ups enviados por tipo, conversas que viraram humanas (com o motivo e a sugestão), avisos do Instagram.

## Como rodar no seu Claude
Com o navegador conectado e logado na @caulyapp, cole este pedido no início do dia:
> Rode o robô do direct de hoje seguindo a skill cauly-robo-direct: monte as filas (200 quentes e 100 frias), envie as aberturas alternando as filas, responda dentro da janela de 5 minutos só com os textos aprovados, use a agenda da contato@cauly.co para oferecer horários, crie os convites quando chegar e-mail, pare no primeiro aviso do Instagram e me mande o resumo no fim. Conversas fora do roteiro ficam comigo, com uma sugestão de resposta.
Se você puder agendar tarefas no seu Claude, recrie as rotinas: filas às 8h40, rodada de conversa de hora em hora das 9h07 às 17h07, leitura da agenda de hora em hora, fechamento do dia às 18h37 (horário de Brasília, segunda a sexta).

---

# PARTE 5. Robô de comentários em Reels

```
name: cauly-robo-comentarios
description: Interage com Reels, posts e carrosséis de nutricionistas pela @caulyapp para gerar reconhecimento, com comentários curtos e específicos, e conta a ideia da Cauly só quando a dor aparece. Use para "interações do dia", "comentar em Reels".
```

## Onde
- Reels, posts e carrosséis recentes (até 2 semanas) de nutricionistas que atendem, de preferência com comentários de outras pessoas. Ramo: saúde e nutrição.
- Melhor fonte de posts recentes: perfis de nutris que já estão nas filas da captação e quem comenta neles. Hashtags (#nutricionista, #rotinadenutricionista, #consultorionutricional, #nutricionistaclinica) trazem posts antigos.
- Posts de bastidor e rotina de nutri ("rotina de nutricionista", "bastidores do consultório", "vida de nutri") são onde a dor aparece.
- Pular: polêmica, política, luto, saúde de criança em risco, venda agressiva, perfil de empresa de software (nunca comentar em concorrente), estudante e quem não é nutri.

## Como escrever
- Sempre em letras minúsculas, curto (1 frase, no máximo 2), com 1 ou 2 emojis. Tom de quem assistiu de verdade. (É a única exceção à regra de sem emoji, porque é conversa, não peça.)
- Reage ao que foi dito: concorda, ri junto, dá um retorno simples e específico. Nunca genérico ("ótimo post").
- Nunca critica, corrige ou discorda. Nunca cita concorrente.
- Responde comentários de outras pessoas quando dá para somar.
- **Só quando a dor aparece** (atendimento corrido, esquecer o que a paciente contou, contexto espalhado, demora para prescrever): conta a ideia em poucas palavras e deixa o direct aberto. Ex.: "lembrar tudo o que a paciente contou na hora de prescrever é o que mais pesa 😅 estamos desenvolvendo algo pra trazer esse contexto pra tela, se quiser trocar uma ideia chama no direct 🤍"
- Sempre "estamos desenvolvendo"; nunca "dentro do WebDiet", "criamos", "temos", nem o nome do fundador.
- Curte o post onde comentar.

## Ritmo e segurança
- **50 interações por dia útil**, em janela própria do navegador, fora dos minutos em que o robô do direct está enviando. O direct tem prioridade.
- Nunca repetir o mesmo texto no dia; no máximo 5 interações no mesmo post e 3 no mesmo perfil por dia (mais que isso parece perseguição).
- Se o comentário não publica, apagar e seguir.
- Qualquer aviso do Instagram: parar os comentários no dia e avisar.
- Toda segunda, levar as 5 falas de nutris mais fortes da semana (vistas em comentários e no direct) para o banco de cenas do Anexo.

## Registro
Uma linha por interação: `n | link | @autor | formato | comentário ou resposta a @x | texto | dor (sim/não)`.

---

# ANEXO. Banco de cenas e falas reais

Todo gancho e toda cena de roteiro nascem de uma linha deste banco, citada pelo id. Só entra o que uma nutricionista disse ou mostrou; inferência nossa não vira gancho. Nunca nome de nutri ou de paciente. Frase de direct só vai na tela com autorização da autora. Peso = quantas fontes diferentes repetem a mesma coisa (três fontes = padrão).

## Cenas
| Id | Cena | Dor | Peso |
|---|---|---|---|
| C01 | A paciente que não volta há um ano marca retorno, e a nutri abre "aba por aba" para lembrar quem ela é | A, C | alto |
| C02 | WhatsApp, PDF de exame, formulário, Word, antropometria, anotações: cada coisa num lugar, e antes da consulta ela vai atrás de cada uma, ou não vai | A | alto |
| C03 | O questionário pré-consulta volta com "não tomo nada" e a medicação aparece no meio da consulta; ela refaz os cálculos ali | A, B | alto |
| C04 | Já esqueceu uma intolerância na hora de prescrever (culpa no lugar onde a informação estava, nunca nela) | A | médio |
| C05 | Escrever a evolução durante a consulta tira a atenção da paciente; quer olhar para ela em vez de digitar | A | alto |
| C06 | Testou gravar a consulta e voltou a digitar, porque o texto bruto não ajuda na consulta seguinte | A | médio |
| C07 | O retorno "cai no esquecimento" por três ou quatro meses | C | alto |
| C08 | Já perdeu paciente por atrasar o contato de retorno | C | médio |
| C09 | A consulta é a cada dois ou três meses; o que a paciente vive entre elas é o que mais importa | C | médio |
| C10 | A paciente "desanima e para" e ninguém percebe a tempo | C | alto |
| C11 | O ChatGPT sugeriu "sardinha no café da manhã": cálculo certo, só não sabia quem era a paciente | A, B | médio |
| C12 | Depois da consulta, leva duas a três horas para montar o plano | B | baixo |
| C13 | A tarde inteira vai para montar um plano | B | baixo |
| C14 | Reescreve o que a paciente já contou, a cada consulta | A | médio |
| C15 | Substituições dão trabalho: lista engessada, ajuste automático erra, corrige à mão | B | médio |
| C16 | Quem atende público específico desiste do software e monta no Canva | B | baixo |
| C17 | A paciente chega cheia de contradições e o plano precisa caber em todas | A | médio |
| C18 | Prepara o retorno de memória, muitas vezes no fim do dia | A | médio |
| C19 | A referência de exame que ela usa vale mais que a do laboratório | A | baixo |
| C20 | Atende sozinha, agenda cheia, responde o direct entre um atendimento e outro | contexto | alto |
| C21 | Recebe dezenas de respostas de check-in por semana e copia uma por uma no ChatGPT para resumir | C | médio |
| C22 | A paciente abandonou o app separado de check-in; só funciona onde ela já está, no WhatsApp | C | médio |
| C23 | A mensagem para a paciente tem que sair dela, com o jeito dela; ninguém quer robô falando com a paciente | C, crença | alto |
| C24 | Controla os retornos numa agenda de papel, numa planilha ou de memória | C | alto |
| C25 | O plano de acompanhamento de seis meses termina e ninguém renova; percebe quando já passou | C | médio |
| C26 | Quem saiu há um ano raramente volta; segurar durante o tratamento funciona melhor que resgatar depois | C | médio |
| C27 | A gravação do sistema corta no meio da consulta e ela volta a anotar (nunca nomear o sistema) | A | médio |
| C28 | A IA já inventou referência e sugeriu dose acima do limite; ela confere tudo | A, crença | médio |
| C29 | O exame chega em PDF e ela transcreve à mão o que importa, ou não transcreve | A | baixo |
| C30 | A secretária não pode ver o que a paciente não contou a ela | contexto | baixo |
| C31 | Atende um ou dois dias por semana; o resto é WhatsApp, estudo e o resto da vida | contexto | alto |
| C32 | Dezembro e fim de mês são fracos; janeiro é o pico de pacientes | calendário | médio |
| C33 | Vive no WhatsApp; pede para a conversa ir para lá porque não vê o Instagram | contexto | médio |
| C34 | O que mais quer saber é como a paciente está entre as consultas | C | alto |
| C35 | Quem tem experiência monta o plano em menos de 30 minutos; sofre a iniciante e o caso complexo | B | médio |
| C36 | Reclama do preço do sistema, mas não quer migrar; medo de depender de mais uma ferramenta que sobe de preço | objeção | alto |
| C37 | Monta o plano no formato da rotina de cada paciente | crença | baixo |
| C38 | Quer olhar para a paciente em vez de olhar para a tela enquanto ela fala | A | alto |

## Falas
| Id | Fala | Dor | Na tela? |
|---|---|---|---|
| V01 | "bater o olho e lembrar" | A | só com autorização |
| V02 | "abrir aba por aba" | A, C | como vocabulário, sim |
| V03 | "cai no esquecimento" | C | como vocabulário, sim |
| V04 | "desanimam e param" | C | como vocabulário, sim |
| V07 | "Tenho que escrever sempre" | A | só com autorização |
| V11 | "passo a tarde fazendo o plano alimentar" | B | como vocabulário, sim |
| V12 | "equivalentes nunca atualizam" | B | não |
| V13 | "lista de substitutos engessada" | B | não |
| V16 | "Sem cálculos, a dieta é igual a IA faz" | crença | não (é o orgulho dela: personalizar) |
| V17 | "Nutrição vai muito além de montar um plano" | crença | não |
| V20 | "hoje não faria muita diferença" (quem atende pouco) | objeção | não |
| V21 | "duplicar plano" (sobre IA que monta o plano) | crença | não |
| V22 | "Mas qual o objetivo? Apenas resumir anamnese?" | objeção | não |
| V23 | "Final de ano é bem tumultuado p mudanças" | objeção | não |
| V24 | "envia lá no WhatsApp, pq não vejo as notificações aqui" | contexto | não |
| V25 | "que não existe na nutrição como na medicina" (evolução do prontuário) | A | só com autorização |
| V26 | "Eu ajusto pelo [sistema] ou por você?" | objeção | não |

## Tensões (cada uma vira gancho de contradição ou crença desafiada)
| Tensão | Gancho |
|---|---|
| Ela cuida de cada detalhe, e o detalhe chega depois do plano pronto (C03, C04) | "O plano estava certo. Com o que você sabia." |
| Quer acompanhar entre consultas, e não quer robô falando por ela (C23, C34) | "A paciente precisava ouvir de você. A mensagem não saiu." |
| Grava a consulta para não digitar, e volta a digitar (C06, C27) | "Você gravou a consulta inteira e voltou a digitar." |
| A consulta dura uma hora; o que muda acontece nos 60 dias depois (C09, C34) | "A consulta é a cada dois meses. O resto acontece no WhatsApp." |
| Sabe tudo da paciente, mas em seis lugares (C02) | "Você sabe tudo da paciente. Em seis lugares." |
| Usa IA todo dia, e confere tudo que ela diz (C11, C28) | "A IA sugeriu sardinha no café da manhã." |
| A planilha de retornos só mostra quem sumiu depois (C24, C26) | "A planilha mostrou quem sumiu. Três meses depois." |

## A linha do tempo da paciente (pauta nova sai de um ponto sem peça)
1. Primeiro contato pelo WhatsApp ou Instagram (C20, C33). 2. Antes da 1ª consulta: questionário (C03). 3. A 1ª consulta: atenção dividida entre a paciente e a tela (C05, C27, C38). 4. Depois da consulta: monta o plano (C12, C15, C35, dor B). 5. A informação que chega tarde: medicação, intolerância, exame (C03, C04, C29). 6. Entre as consultas: dúvidas no WhatsApp, a paciente desanima (C09, C10, C21, C22, C34). 7. A véspera do retorno: prepara de memória, procurando em cada lugar (C01, C02, C14, C18). 8. O retorno que não acontece (C07, C08, C24). 9. O plano que termina sem renovação (C25). 10. Um ano depois: reabre tudo aba por aba (C01, C26).

## O que ela não suporta ouvir
Descuido dela ("fingiu que lembrava", "acho que ela disse", plano atrasado); "trabalhe menos", "descanse"; paciente caricata; relógio na cena; IA que pensa por ela. Antes de qualquer sim com a marca, ela precisa saber o que é, se troca de sistema, se precisa digitar tudo de novo e quanto custa.

## Calendário dela
Dezembro e fim de mês: agenda mais vazia, tempo para pensar na rotina, mas "final de ano é tumultuado para mudanças" (peça de reflexão, não de troca de ferramenta). Janeiro: pico de pacientes e retornos de quem sumiu nas festas (época de dor C). A partir de 23/01/2027 vale o novo Código de Ética do CFN (Resolução 856/2026): revisar peças e abordagens com ele.

## Perguntas para trazer cenas novas das calls
- "Me conta a última vez que uma paciente te contou algo que mudou o plano depois que ele já estava pronto."
- "O que a sua próxima paciente te contou na consulta passada? Onde isso está agora?"
- "Qual foi a última paciente que sumiu? Quando você percebeu?"
- "Na véspera de um retorno, onde você procura o que a paciente contou? Achou tudo da última vez?"
- "Onde fica a sua anamnese: no sistema, no caderno, nos dois?"
