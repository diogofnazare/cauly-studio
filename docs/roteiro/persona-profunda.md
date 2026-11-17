# A nutri por dentro: retratos, linha do tempo da paciente e tensões

Feito em 17/11/2026, a pedido do Diego ("seguir com um conhecimento profundo da nossa persona"). Lido junto com
`docs/roteiro/voz-da-nutri.md`: o banco guarda as falas e cenas; este arquivo mostra **onde cada cena acontece na vida
dela** e **o que ela sente ali**, para que o roteiro nasça do lugar certo.

Fontes: síntese das 25 calls de 4 a 13/11 (Monize, confidencial: nunca nome de nutri nem de paciente em peça ou em
arquivo público), 141 conversas do direct, cerca de 400 comentários públicos (`captacao/crm/kanban/persona.json`),
o plano de GTM e o feedback do Diego. O que é dedução nossa vem marcado **(inferência)**.

---

## 1. Três retratos (é para elas que a gente escreve)
A persona do GTM é uma só, mas as calls mostram três jeitos de vivê-la. Cada roteiro diz para qual retrato fala.
O painel da `leitora-nutri` lê a peça como as três.

### Retrato 1. A cheia (cliente ideal do piloto)
- Seis a dez anos de consultório, nicho firme (esportiva, estética, saúde da mulher, bariátrica), 20 ou mais
  pacientes por mês, planos de acompanhamento de meses. Sozinha ou com secretária remota.
- **Dor que manda:** C, a paciente some (C07, C08, C10, C24, C25). Logo atrás, A (C01, C02).
- **Quer:** lembrar o retorno sem planilha, saber como a paciente está entre as consultas (C34), mandar a mensagem
  certa na hora certa, escrita do jeito dela (C23).
- **Já tentou:** check-in por formulário, app separado que a paciente abandonou (C22), copiar respostas no ChatGPT (C21).
- **Não suporta:** robô falando com a paciente; sugestão genérica; mais uma ferramenta que sobe de preço (C36).
- **Frase que diria:** "cai no esquecimento", "desanimam e param".

### Retrato 2. A sozinha de quatro anos
- Dois a cinco anos de consultório, só particular, 10 a 20 pacientes por mês, atende um a três dias por semana (C31).
  Faz agenda, financeiro, WhatsApp e consulta sozinha.
- **Dor que manda:** A, o que a paciente contou não está na frente dela (C02, C03, C04, C14, C18). Quer "bater o olho
  e lembrar" (V01).
- **Quer:** olhar para a paciente em vez de digitar (C05, C38); não reescrever o que a paciente já contou.
- **Já tentou:** gravar a consulta (corta no meio, C27; ou o texto bruto não serve, C06).
- **Não suporta:** sentir que não deu conta; conteúdo que diz "trabalhe menos".
- **Frase que diria:** "abro aba por aba", "tenho que escrever sempre".

### Retrato 3. A recém-formada (segundo grupo, foco em indicação)
- Até dois anos, 0 a 15 pacientes por mês, montando a rotina agora, sensível a preço, aberta a testar.
- **Dor que manda:** insegurança no caso complexo e a prescrição que demora (B, C35); captação, que está fora do escopo.
- **Quer:** fazer certo desde o começo, olhar a paciente.
- **Risco para a peça:** não reconhece cena de quem tem muitos retornos. Peça de dor C quase não fala com ela.

Regra: **peça de dor C fala com o retrato 1; peça de dor A, com o 2; o 3 é público de envio** ("manda pra amiga que
está começando").

## 2. A linha do tempo de uma paciente (onde mora cada dor)
Toda cena real cabe num ponto desta linha. Pauta nova sai de um ponto que ainda não tem peça.

| Momento | O que acontece | Objetos em cena | Cenas | Dor | O que ela sente |
|---|---|---|---|---|---|
| 1. Primeiro contato | A paciente chega pelo WhatsApp ou pelo Instagram | WhatsApp, direct | C20, C33 | contexto | Pressa: responde entre atendimentos |
| 2. Antes da 1ª consulta | Manda o questionário pré-consulta | Google Forms, questionário | C03 | A | Confia no que voltou ("não tomo nada") |
| 3. A 1ª consulta | Anamnese, antropometria, conversa | Sistema aberto, caderno, gravação | C05, C27, C38 | A | Divide a atenção entre a paciente e a tela |
| 4. Depois da consulta | Monta o plano: 30 minutos a três horas | Sistema, modelos, Canva, planilha | C12, C13, C15, C16, C35, C37 | B | Orgulho de personalizar; irritação com retrabalho |
| 5. A informação que chega tarde | A medicação, a intolerância, o exame aparece depois do plano pronto | WhatsApp, PDF de exame | C03, C04, C29 | A | Refaz; culpa que não é dela |
| 6. Entre as consultas | Dúvidas no WhatsApp, check-in, a paciente desanima | WhatsApp, formulário, app | C09, C10, C21, C22, C34 | C | Quer saber como ela está e não tem como |
| 7. A véspera do retorno | Prepara de memória, no fim do dia, procurando em cada lugar | Abas, PDF, WhatsApp, anotações | C01, C02, C14, C18 | A | Medo de não lembrar (inferência) |
| 8. O retorno que não acontece | 40, 60 dias passam; ninguém marcou | Agenda de papel, planilha | C07, C08, C24 | C | Percebe tarde |
| 9. O plano que termina | O acompanhamento de seis meses acaba sem renovação | Contrato, planilha | C25 | C | Perdeu a paciente sem saber quando |
| 10. Um ano depois | A paciente volta, ou não volta | Ficha antiga, abas | C01, C26 | A, C | Reabre tudo "aba por aba" |

Lacunas na linha (pauta para as calls, ver `docs/roteiro/entrevista-de-cenas.md`): o que ela faz no momento 5 quando
o plano já foi entregue; o que ela escreve para a paciente no momento 8; o que ela sente no momento 10 quando a
paciente não lembra o que tinha contado.

## 3. Objetos da vida dela (o elenco dos Reels R2)
Toda peça mostra um destes, real e fiel, nunca uma tela da Cauly:
- **WhatsApp** com mensagem de paciente (réplica fiel, celular realista): "esqueci de falar", áudio de dois minutos,
  foto do prato, "posso trocar o arroz?".
- **Questionário pré-consulta** (formulário) com a resposta "não tomo nada".
- **PDF de exame** e o print de exame mandado no WhatsApp.
- **Abas** do navegador se multiplicando: sistema, WhatsApp Web, PDF, formulário, planilha.
- **Caderno** e post-it com a anotação da consulta.
- **Agenda de papel ou planilha de retornos** com a linha de quem não voltou.
- **O plano alimentar** impresso ou em PDF, com a substituição riscada.
- **O gravador** do celular parado no meio da consulta.

## 4. Tensões (cada uma é um gancho do tipo 5 ou 12)
Tensão é quando duas coisas verdadeiras da vida dela brigam. É a matéria-prima mais forte que temos. Os ganchos
estão no tom da peça: "você" para ela, "a gente" para a Cauly (`regras.md`, seção 4).

| Tensão | De onde | Gancho que nasce |
|---|---|---|
| Ela cuida de cada detalhe, e o detalhe chega depois do plano pronto | C03, C04 | "O plano estava certo. Com o que você sabia." |
| Ela quer acompanhar a paciente entre as consultas, e não quer um robô falando por ela | C23, C34 | "A paciente precisava ouvir de você. A mensagem não saiu." |
| Ela grava a consulta para não digitar, e volta a digitar | C06, C27 | "Você gravou a consulta inteira e voltou a digitar." |
| A consulta dura uma hora; o que muda a paciente acontece nos 60 dias depois | C09, C34 | "A consulta é a cada dois meses. O resto acontece no WhatsApp." |
| Ela sabe tudo sobre a paciente, mas espalhado em seis lugares | C02 | "Você sabe tudo da paciente. Em seis lugares." |
| Ela usa IA todo dia, e confere tudo que a IA diz | C11, C28 | "A IA sugeriu sardinha no café da manhã." |
| Quem saiu há um ano raramente volta, e a planilha de retornos só mostra isso depois | C24, C26 | "A planilha mostrou quem sumiu. Três meses depois." |

## 5. Crenças, medos e orgulho (o que não se pode ferir)
- **Orgulho:** personalizar ("Sem cálculos, a dieta é igual a IA faz", V16). Peça que sugere plano pronto ofende.
- **Crença:** nutrição vai além do plano (V17); o cuidado é a relação com a paciente. A mensagem tem que ser dela (C23).
- **Medo:** perder paciente sem perceber (C08); errar por falta de informação (C04); depender de ferramenta cara (C36).
- **Ferida:** ser vista como descuidada. Toda peça põe a culpa no caminho da informação, nunca nela.
- **Desconfiança:** empresa nova, IA que inventa (C28), "mais um sistema". Antes de qualquer sim ela precisa saber o
  que é, se troca de sistema, se precisa digitar tudo de novo e quanto custa.

## 6. Como ela vê conteúdo (inferência, com pistas)
- Rola o feed entre um atendimento e outro e à noite (pista: horários das respostas no direct, C20, V19).
- Segue o sistema que usa, nutris do nicho dela e perfis técnicos (pista: os perfis onde ela comenta, na frente de
  engajamento: proteína, creatina, menopausa, canetas).
- Comenta para concordar e acolher, quase nunca para discordar (pista: os comentários da rodada de 10/11).
- Manda para a amiga nutri quando a peça diz em voz alta algo que as duas reclamam juntas (inferência, a medir pelos
  envios na seção Testados de `ganchos.md`).
- Vive no WhatsApp; o direct ela vê tarde (C33). Por isso o fecho de direct precisa de motivo forte.

## 7. Calendário dela (pauta por época)
- **Fim de mês e dezembro:** agenda mais vazia, tempo para pensar na rotina e em mudança (C32). Mas "final de ano é
  tumultuado para mudanças" (V23): peça de reflexão, não de troca de ferramenta.
- **Janeiro:** pico de pacientes; retornos de quem sumiu nas festas (inferência). Época de dor C e de lembrete de retorno.
- **Semana:** dias de atendimento cheios; dias sem atendimento para planos, estudo e WhatsApp (C31).

## 8. Como manter isto vivo
- Toda call da Monize traz pelo menos uma cena nova pelo roteiro de `docs/roteiro/entrevista-de-cenas.md`.
- Toda segunda, a skill `voz-da-nutri` (modo Coleta semanal) junta as cenas e atualiza o peso das que se repetem.
- Uma cena que aparece em três fontes diferentes sobe para "alto" e vira candidata a série de peças.
- Mudou o que a gente sabe de um retrato? Atualize a seção 1 e avise a leitora-nutri (o agente lê este arquivo).
