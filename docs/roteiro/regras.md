# Regras de roteiro em vigor (fonte única)

Versão de 17/11/2026, pedida pelo Diego: "roteirização de posts, carrosséis e Reels seguindo um padrão que funciona
psicologicamente e que converte nas redes. Não vamos mais fazer vídeos focados apenas em narração com IA."

**Este arquivo vale acima de qualquer outro guia de copy ou roteiro do repositório.** Os guias antigos
(`docs/guia-de-copy.md`, `docs/ganchos.md`, `docs/reels-retencao.md`, `docs/reels-modelos.md`, `docs/pauta-reels.md`,
`docs/estudo-dor-e-mercado.md`) ficam como histórico e consulta. Onde disserem outra coisa, vale este.
Escopo de temas: `docs/escopo-dores.md` (três dores). Padrão visual: `docs/padrao-uau.md`.

O roteirista lê cinco arquivos antes de escrever: **este**, `docs/roteiro/metodo.md` (o padrão psicológico e as
estruturas por formato), `docs/roteiro/voz-da-nutri.md` (as falas reais), `docs/roteiro/persona-profunda.md` (os três
retratos, a linha do tempo da paciente e as tensões) e `docs/roteiro/retencao.md` (como prender do gancho ao gesto).

---

## 1. Para quem
Nutricionista clínica autônoma, formada há menos de 10 anos (foco em 2 a 4 anos de consultório), atende em consultório,
online ou híbrido, usa o WebDiet, faz 8 ou mais consultas por semana e acompanha a paciente por meses, com retornos.
Atende sozinha, de agenda cheia, e tem orgulho de personalizar. Não é estudante.
Detalhe com fontes: `captacao/crm/kanban/persona.json` e `docs/gtm/README.md`. Três retratos reais dela (a cheia, a
sozinha de quatro anos, a recém-formada): `docs/roteiro/persona-profunda.md`. Toda peça diz para qual retrato fala.

Teste de toda frase: **uma nutri dessas diria "sou eu" ou "eu falo assim"?** Se a resposta é "talvez", reescreva.

## 2. Sobre o que
Uma das três dores é dona de cada peça (`docs/escopo-dores.md`):

| Dor | A frase dela | Peso hoje (calls de 4 a 13/11) |
|---|---|---|
| A. O que a paciente contou não está na frente dela na hora de prescrever | "Tenho que escrever sempre", "abrir aba por aba" | Aparece em quase todas as calls: dor principal |
| C. A paciente some entre uma consulta e outra | "cai no esquecimento", "desanimam e param" | A mais citada (cerca de 13 de 25 calls) |
| B. A prescrição demora | "passo a tarde fazendo o plano alimentar" | Fraca sozinha; forte em caso complexo e ligada à A |

Pilares do GTM (peso no mês): educativo 40%, dia a dia 25%, gente construindo 20%, produto 15%.
Fora: precificação, financeiro, agenda, concorrente (nunca nomeado), preço e planos da Cauly.

## 3. Formatos de Reels (sem narração de IA como padrão)
Desde 17/11/2026 a narração por voz sintética deixa de ser o padrão. Ela só entra com ok do Diego para uma peça específica.
Os Reels saem num destes cinco formatos (detalhe em `docs/roteiro/metodo.md`, seção 5):

| Formato | O que conta a história | Voz | Template de partida |
|---|---|---|---|
| R1. Texto que conta | Frases curtas na tela, no tempo de leitura, sobre o painel e os objetos | Nenhuma; música em alta posta no app | `reels-painel`, `reels-tipografia` |
| R2. Cena encenada | Objetos reais da nutri se mexendo: WhatsApp fiel, ficha, plano, questionário | Nenhuma ou áudio de WhatsApp da cena | `reels-painel`, `reels-historia` |
| R3. Voz de gente | O Diego (fundador) ou uma nutri convidada fala, gravando no celular | Voz humana real, tratada no kit de edição | `reels-broll`, `editar-video` |
| R4. Útil com nome | Uma lista curta com nome que se repete ("as três perguntas do retorno") | Nenhuma ou voz humana | `reels-painel`, `carrossel-video` |
| R5. Produto na tela | A tela real da Cauly fazendo uma coisa só (pilar produto) | Nenhuma ou voz humana | `motion-app` |

Regras de todo Reels:
- **20 a 30 s**, 40 no máximo. Texto na tela segue a régua de leitura (`engine/tools/tempo_leitura.py`): 0,2 s por palavra.
- Sem voz, o texto é o roteiro: **no máximo 8 palavras por tela**, uma ideia por tela, e cada tela puxa a próxima.
- Gancho com movimento e texto já no primeiro quadro; funciona sem som.
- Som por acontecimento da história, só da biblioteca aprovada (`docs/padrao-uau.md`, seção 6, Som).
- Música em alta é colocada pelo Diego no app ao postar; nunca baixada para dentro da edição.
- Nada de meme, cena de TV ou trecho de vídeo de terceiros: derruba a distribuição por falta de originalidade
  e tem dono. Pacotes de edição com memes ficam fora da peça.

## 4. Voz do texto
**Tom: "você" e "a gente" (Diego, 16/11/2026, 22h41: "sempre falamos 'nutri...'; quero que seja mais no âmbito de
você/nós, para criar uma conexão maior com quem assiste").** Vale para tela, legenda, capa, fecho e fala do R3.
- **Quem assiste é "você".** A cena acontece com ela: "Você anotou o retorno na data certa." Nada de "a nutri",
  "ela" (para a nutricionista), "toda nutri", "nutricionistas" no texto da peça.
- **A Cauly é "a gente".** Quem fala é gente do time que ouviu, conversou e está construindo: "A gente ouviu isso
  em quase toda conversa." "A gente está construindo isso com poucas nutricionistas." Nunca "a Cauly" em terceira
  pessoa no texto (a marca aparece só na logo do fim).
- **"Nós" de quem atende só na boca de quem atende:** a nutricionista da Cauly ou uma nutri convidada, em R3.
  O time não finge ser nutricionista.
- **Pertencimento sem rótulo:** em vez de "Toda nutri que já...", "Se você já...", "Você que manda questionário
  antes da consulta...", "Quem atende retorno sabe..." (este último só quando "você" não couber).
- **"Você" sem acusar.** A cena acontece com você; a falha é do caminho da informação. Pode: "Você anotou. A página
  virou." Nunca: "Você esqueceu", "você errou", "você não percebeu". Verbo de descuido nunca tem "você" como sujeito.
- **A paciente continua "a paciente"** (terceira pessoa, sem nome). Com "você" e "ela", "ela" é sempre a paciente.
- **Onde "nutri" ainda aparece:** na destinatária do envio, porque é outra pessoa ("Manda pra amiga que..."; sem
  "nutri" se a cena já diz quem é), em hashtag e na palavra de busca da legenda (nutricionista). Em nenhum outro lugar.
- O fundador fala em primeira pessoa ("eu") só em R3 e no pilar "gente construindo".

Como converter:
| Antes | Agora |
|---|---|
| A nutri abre aba por aba antes do retorno. | Você abre aba por aba antes do retorno. |
| Toda nutri que já atendeu um retorno depois de um ano... | Se você já atendeu um retorno depois de um ano... |
| Ela gravou a consulta e voltou a digitar. | Você gravou a consulta e voltou a digitar. |
| A nutri não soube. | Você não ficou sabendo. (a falha é do caminho, não sua) |
| Estamos construindo isso com poucas nutris. | A gente está construindo isso com poucas nutricionistas. |
| Manda pra amiga nutri que vai atender retorno amanhã. | Manda pra amiga que atende retorno amanhã. |
- **Sem nome de paciente** ("a paciente", "a paciente nova", "a outra"). Sem nome de nutri real na peça.
- Palavras dela, não nossas: "o que a paciente me contou", nunca "contexto clínico", "fluxo", "otimizar",
  "produtividade", "gestão", "demandas" (`voz-da-nutri.md`, Vocabulário).
- Frase completa, curta, que se diz em voz alta. "Pra", "tá", "né" só em fala de personagem.
- Sem relógio ("às 21h"), sem consolo, sem motivacional, sem "trabalhe menos".
- Você (a nutri) é boa e cuidadosa; o vilão é o caminho que a informação faz. A paciente é comum, nunca caricata.
- **Nada de fala que narra o que a nutri está fazendo** (Diego, 17/11/2026, 21h05): "tô anotando", "tô prestando
  atenção", "tô gravando", "tô transcrevendo", "eu só vou te ouvir", "tô olhando pra você". Ninguém diz isso para a
  paciente; deixa o roteiro engessado. A ação aparece na foto; a fala é a resposta natural ("Claro. O quê?").
- Sem emoji, sem exclamação, sem itálico, sem travessão. Número só com fonte, escrita na legenda.

### Capa e gancho
- **Capa = gancho de no máximo 3 linhas** (Diego, 17/11/2026, 21h19: "ganchos muito grandes não prendem"). Até 12 palavras, uma ideia, sem explicar a história; o resto fica para os slides. O template marca em vermelho a capa com mais de 3 linhas e o `copy_lint.py` acusa linhas e palavras.

## 5. Proibido (soa como IA)
Corte cada ocorrência (lista completa e como consertar: skill `edicao-anti-ia`):
- "Não é X, é Y." / "Não porque X. Porque Y." Diga Y direto, com o motivo.
- "Sem X, sem Y, sem Z." Diga o que acontece.
- Pergunta que se responde sozinha ("O resultado? ...") e revelação com dois-pontos ("O melhor: ...").
- Frase que termina e continua com vírgula repetindo a ideia.
- Ordem ou sermão: "você deve", "pare de", "o erro que toda nutri comete".
- Palavras de enfeite: ressignificar, jornada, potencializar, transformar, revolucionário, inovador, incrível,
  "no mundo de hoje", "a verdade é que", "e tá tudo bem".
- Engajamento oco no fim: "Concorda?", "Leia de novo", "Pensa nisso".
- Lista de três adjetivos. No máximo uma frase sem verbo e uma lista de três por peça.

## 6. Fechos (um gesto por peça)

### 6.0 O fio do gesto (Diego, 16/11/2026, 22h49: "muito desconexo o início, meio e fim; esse CTA é ruim com o meio
e não é o tipo de conteúdo que se envia a alguém")
O gesto é escolhido **antes** de escrever, pelo tipo de peça, e a peça inteira é construída para chegar nele:
1. **A capa (ou o gancho) e o CTA são a mesma pergunta ou a mesma palavra.** Se a capa pergunta "quantas abas você
   abre?", o CTA pede o número. Se a capa diz "Comenta RETORNO", o meio entrega o que justifica pedir RETORNO.
2. **O meio entrega o que o CTA pede.** Cada slide ou tela é um passo da mesma conta, da mesma cena ou da mesma lista
   que o CTA retoma. Slide que não serve ao gesto do fim sai.
3. **Teste de uma linha:** leia só o primeiro e o último slide. O último responde ou devolve a pergunta do primeiro?
   Se não, a peça está desconexa.

Que gesto cada tipo de peça pede (é o conteúdo que gera o gesto, não o pedido):
| Tipo de peça | Gesto natural | Por que ela faz | Não pedir |
|---|---|---|---|
| Espelho de dor (história, nível 1 e 2) | Comentar com um número, um sim ou uma palavra dela ("quantas abas você abre?") | Ela se reconhece e quer dizer "eu também", com o caso dela | Envio: ninguém manda a dor para a amiga |
| Espelho de dor com intenção (nível 2+) | Direct, com o que estamos construindo em uma frase | Quer saber se é para ela | Envio |
| Útil (lista com nome, pergunta pronta, mensagem para a paciente) | Salvar, ou enviar para quem vai usar amanhã | Vai usar; a amiga também | Comentário sem material para mandar |
| Identidade e humor ("somos nós") | Enviar ou marcar a amiga | Quer que a amiga veja que é igual | Direct |
| Produto ou intenção | Direct | Quer testar | Envio |

Envio só entra quando a peça **dá alguma coisa à amiga** (útil) ou **fala por ela** (identidade). Peça de dor
fecha com comentário ou direct.

| Objetivo | Fecho na tela e na legenda | Quando |
|---|---|---|
| Direct (conversa) | dor + intenção curta + convite com motivo: "A gente está construindo isso com poucas nutris. Quer testar? Chama no direct." | Peça de dor com público frio; métrica do GTM |
| Comentário | palavra com motivo: "Comenta RETORNO que a gente te manda as três perguntas." | R4 e peças úteis com material de verdade para mandar |
| Envio | destinatária que vai usar o que a peça dá: "Manda pra amiga que atende retorno amanhã." | Útil, identidade e humor (seção 6.0); nunca peça de dor |
| Salvar | "Salva pra usar no próximo retorno." | Útil, lista, roteiro de anamnese |

"Comenta X" sem motivo não entra (Diego, 12/11). Nada de produto, preço, prazo ou vaga em número.

Lições do primeiro teste com a leitora-nutri (17/11):
- **Fecho de direct diz em uma frase o que estamos construindo**, como intenção e sem tela: "um lugar só para o que a
  paciente conta, junto do sistema que você já usa". Antes do sim ela precisa entender o que é e saber que não troca
  de sistema (`persona.json`, "antes_do_sim"). "Construindo isso" sem dono não serve.
- Fecho de direct é nível 2 em diante; peça de nível 1 fecha com envio ou comentário.
- Fecho de envio nomeia uma colega reconhecível pela cena ("a amiga que ouve 'não tomo nada'"), não "quem já passou por isso".
- Nada que sugira preparo na última hora ("ela chega em dez minutos"): a nutri prepara na véspera ou no fim do dia.
- Exemplo clínico que não está na cena de origem entra como pendência até uma nutri real confirmar. Detalhe técnico
  errado derruba a peça inteira (a leitora notou que mudar o horário do café não obriga a recalcular).
- Frase esperta que pede segunda leitura sai ("fora de qualquer aba", "nenhum era o plano").
- A história fecha: se a peça mostra uma busca, diz se ela achou. Custo em condicional ("se...") fica vago.
- O que ela precisa saber antes de qualquer gesto com a marca: o que é, se troca de sistema, se precisa digitar tudo de
  novo e quanto custa. Peça que não responde isso fecha com envio, não com direct.
Lições do teste com o painel de três retratos (17/11, `docs/roteiro/testes/2026-11-17-teste-persona.md`):
- O gancho que toca o trabalho dela (o plano que ela montou) parou as três leitoras; o que só nomeia a falha, não.
- O mecanismo da cena (onde ela anota, se liga ou manda mensagem) não se inventa: errado, vira culpa dela.
- "A nutri" em terceira pessoa soa como reportagem (virou regra do tom, seção 4).
- Fecho de envio que recorta demais ("que anota no papel") soa como indireta para a amiga.
Métrica que importa: conversa iniciada por nutricionista (meta do GTM: 30 por mês), depois envios por alcance.

## 7. Processo (todo formato)
Detalhe na skill `roteiro`. Em três etapas:
1. **O que vamos contar:** brief, cena real de `voz-da-nutri.md`, gesto escolhido pelo tipo de peça (seção 6.0) e a
   espinha (skill `espinha-da-historia`: frase única, pergunta e gesto lado a lado, corrente "mas / por isso", uma
   batida por slide). Nenhum texto final antes disso.
2. **Como vamos dizer:** gancho (skill `ganchos`, com pré-teste do painel), texto batida por batida em frases
   completas, mapa de laços (`retencao.md`), `edicao-anti-ia`, legenda.
3. **Prova:** `leitor-frio` (entende de primeira?), `revisor-de-roteiro` (história) e `leitora-nutri` (painel dos
   três retratos), cada um em conversa separada. Só segue com os três aprovando.
Depois: brief, storyboard ou render, entrega. 48 horas depois de publicar, números e curva no registro
(`ganchos.md`, seção Testados; `retencao.md`, seção 10). Toda call traz uma cena nova (`entrevista-de-cenas.md`).
