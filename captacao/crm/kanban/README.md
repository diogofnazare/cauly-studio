# CRM kanban do Instagram (@caulyapp)

Cada card é uma pessoa abordada no direct. As colunas são as etapas da conversa.

## Rodar em localhost

```
cd captacao/crm/kanban
python servidor.py          # abre em http://localhost:8765 (no Windows: py -3 servidor.py)
```

Só precisa de Python 3 (nada para instalar).

## Período

O quadro mostra só contatos cuja 1ª mensagem foi em 26/10/2026 ou depois. A data fica em `DATA_INICIO`, no arquivo `contatos.py`.

## Etapas e regras de movimentação

Funil: 1ª mensagem enviada → Respondeu a 1ª → Sem resposta à 2ª → Conversando → Reunião marcada → Reunião feita.
Não convertem: Sem interesse, Não usa WebDiet, Não entregue.

| Etapa | Entra quando | Quem move |
|---|---|---|
| 1ª mensagem enviada | A mensagem saiu e ela não respondeu (resposta automática não conta) | Fila de envio |
| Respondeu a 1ª | Ela respondeu e a gente ainda não mandou a 2ª | Leitura diária da caixa |
| Sem resposta à 2ª | Mandamos a 2ª e ela respondeu só uma vez | Leitura diária da caixa |
| Conversando | Ela respondeu à 2ª (2 ou mais mensagens dela) | Leitura diária da caixa |
| Reunião marcada | Os dois lados aceitaram dia e hora. Proposta de horário sem aceite continua em Conversando | Leitura da caixa ou você, preenchendo a data da reunião no card |
| Reunião feita | A data da reunião passou. O card fica com "confirmar se aconteceu" até a situação ser marcada como Feita | Automático pela data. A confirmação é sua |
| Sem interesse / Não usa WebDiet | Ela disse isso na conversa | Leitura diária da caixa |
| Não entregue | O perfil não aceita mensagem | Fila de envio |

Mais três regras:
- Se a situação da reunião for "Não compareceu", o card volta para Reunião marcada com o aviso "remarcar".
- O card só anda para a frente sozinho. Para voltar uma etapa, arraste o card. Seu ajuste vale até a automação encontrar algo mais à frente.
- A leitura do PC não enxerga a agenda da Monize nem o WhatsApp. Reunião combinada fora do direct entra preenchendo a data no card.

## De onde vêm os dados

- `contatos.json`: gerado pela automação. Não editar à mão.
  - `python contatos.py montar` junta as filas de envio (`captacao/*-fila*.csv`).
  - `python contatos.py caixa relatorio.txt` aplica a leitura da caixa de entrada.
    Uma linha por conversa: `@|nome|n_nossas|n_dela|ultima_de (nos/ela)|AAAA-MM-DD|sinais|resumo`.
    Os sinais possíveis são `reuniao_marcada`, `reuniao_feita`, `quer_testar`, `interessada`, `sem_interesse`, `outra_plataforma:NOME`, `nao_nutri` e `automatica`.
  - `python contatos.py resumo` imprime o funil.
- `ajustes.json`: o que você muda no navegador (arrastar card, notas, próximo passo). Fica só na sua máquina e não vai para o git.
  - Seu ajuste vale sobre o automático.
  - Exceção: se a automação levar o card mais à frente no funil depois do seu ajuste, vale a automação. Por exemplo, você marcou "Respondeu a 1ª" e depois a leitura da caixa encontrou a reunião marcada.

O botão **Recarregar** faz `git pull` e lê o `contatos.json` novo que a automação publicou.

## Automação

Todo dia, a sessão na nuvem faz quatro coisas:

1. Pede ao Claude no PC uma leitura da caixa de entrada. A leitura só lê: não envia nem salva nada.
2. Aplica o relatório com `contatos.py caixa`.
3. Roda `contatos.py montar` para incluir os envios novos das filas.
4. Faz commit e push.

## Follow-up (regras lidas na hora, sem trabalho manual)
| Etapa | Gatilho | Ação |
|---|---|---|
| Respondeu a 1ª | ela escreveu por último | responder no mesmo dia |
| Sem resposta à 2ª | 5 dias sem resposta | FU1; mais 5 dias, FU2; mais 5 dias, vai para Sem interesse ("sumiu após 2 follow-ups") |
| Conversando | 2 dias parada do lado dela | follow-up de contexto (até 2), depois Sem interesse |
| Reunião marcada | véspera | lembrete; se não compareceu, remarcar |
| Reunião feita | horário passou | confirmar se aconteceu e registrar o resultado |

Os textos-modelo (FU1, FU2, lembrete, remarcar) ficam em `MODELOS` no `contatos.py`; em Conversando o texto
vem do rascunho de contexto (`rascunho_fu`) quando existe.

## Números
Os KPIs do topo são **acumulados** (quem passou pelo passo), as colunas mostram **onde a pessoa está agora**.
Ex.: quem está em Conversando conta em "Responderam a 1ª" e em "Responderam a 2ª". A aba Números mostra a
composição de cada passo.

## Mercado e Notion
- `python mercado.py` gera `mercado.json` (aba Mercado) e `mercado.csv` (Notion).
- `python contatos.py exportar` gera `contatos-notion.csv`, uma linha por contato com etapa, dias sem resposta,
  follow-ups e próxima ação, pronta para importar como base no Notion.

## Filtros (etiquetas)

Cada contato recebe etiquetas fixas, calculadas na leitura (`flags()` em `contatos.py`). Entre grupos o filtro é E; dentro de um grupo é OU.

- **Bola com**: Quem deve a próxima mensagem.
    - **Com a gente**: Ela escreveu por último e pediu algo, ou há reunião para confirmar ou remarcar. Ação nossa hoje.
    - **Com ela**: Nós escrevemos por último, ou a última fala dela só fecha o assunto ("perfeito", "vou analisar"). Esperamos ou fazemos follow-up.
    - **Reunião marcada**: Há reunião marcada ou que já passou. A conversa segue pela reunião.
    - **Sem resposta à 1ª**: Recebeu só a 1ª mensagem e não respondeu.
    - **Encerrado**: Está em Sem interesse, Não usa WebDiet ou Não entregue.
- **Interesse**: Temperatura do contato, pelo que ela fez ou disse.
    - **Quente**: Tem reunião, pediu para testar, perguntou o preço ou deu dia e horário.
    - **Morno**: Respondeu com interesse ("sim", "quero ver", "pode"), sem pedido concreto.
    - **Frio**: A bola está com ela há 10 dias ou mais.
    - **Não**: Está numa etapa encerrada.
- **O que ela pediu**: O que aparece nas falas dela. Um contato pode ter vários.
    - **Ver em call**: "quero ver", "pode mostrar", "topou", "aceitou", "seria uma call?".
    - **Testar sozinha**: Pediu link, teste, cadastro ou "por aqui mesmo".
    - **Entender o que é**: "o que seria?", "como funciona?", "com quem falo?".
    - **Preço**: Perguntou valor, custo, se é gratuito ou quanto custa.
    - **Se funciona com o WebDiet**: Perguntou se é dentro do WebDiet, se há parceria ou a diferença para ele.
    - **Dúvida de produto**: Cálculo, app do paciente, alimentos, receitas, anotações ou se é uma IA.
    - **Deu horário ou data**: Citou dia da semana, amanhã, um horário ou "semana que vem".
- **Objeção**: Motivo que trava o sim.
    - **Preço**: Comparou com o que já paga ou disse que é caro.
    - **Sem tempo**: Agenda cheia, correria, bebê, trabalha o dia todo.
    - **Acabou de trocar**: Acabou de assinar ou migrar para outra ferramenta.
    - **Usa outra ferramenta**: Está em Não usa WebDiet.
    - **Estudante**: Citou faculdade, formação ou plano de estudante.
    - **Tem software próprio**: Disse que tem o próprio sistema.
- **Reunião**: Situação da reunião.
    - **Horário em negociação**: Em Conversando, com horário proposto ou disponibilidade em aberto.
    - **Marcada**: Reunião com dia e hora aceitos pelos dois lados.
    - **Remarcar**: Ela não compareceu.
    - **Confirmar se aconteceu**: O horário passou e ninguém registrou o resultado.
    - **Feita**: Registrada como feita.
- **Follow-up**: Cadência: em Sem resposta à 2ª a cada 5 dias, em Conversando após 2 dias parada, no máximo 2.
    - **Vence hoje**: O próximo follow-up sai hoje às 18h37, automático.
    - **Nenhum enviado**: Ainda não recebeu follow-up.
    - **FU1 enviado**: Recebeu o 1º follow-up.
    - **FU2 enviado**: Recebeu o 2º; sem resposta em mais 5 dias, vai para Sem interesse.
- **Agente de FU**: Qual agente escreve os follow-ups dessa pessoa. A divisão é por sorteio fixo pelo @.
- **Tempo parado**: Dias desde a última mensagem, só para quem já respondeu.
    - **0-1 d**: Até 1 dia.
    - **2-4 d**: De 2 a 4 dias.
    - **5-9 d**: De 5 a 9 dias.
    - **10+ d**: 10 dias ou mais.
- **Ferramenta**: Ferramenta que ela usa. WebDiet quando veio das listas de quem usa WebDiet e não disse outra.
- **Abordagem**: Texto da 1ª mensagem que ela recebeu.

## Agentes de follow-up

Definidos em `agentes.json` (estilo, quando funciona melhor, textos FU1 e FU2). Cada pessoa em Sem resposta à 2ª recebe um agente por sorteio fixo pelo @ entre os agentes aprovados e fica com ele depois do 1º follow-up. Quem está em Conversando fica sempre com o Padrão, que retoma o ponto exato da conversa. A rotina registra cada envio com `python contatos.py fus arquivo.txt` (linhas `@|agente|fu1|AAAA-MM-DD`). A aba Agentes de FU compara: pessoas com FU, quantas responderam depois do 1º FU e quantas chegaram a reunião.

- **Padrão** (em uso): Os textos aprovados em 07/11. Em Conversando, retoma o ponto exato em que a conversa parou (rascunho escrito para cada contato).
- **Direta** (aguardando aprovação): Curta e objetiva: pula a explicação e pede dia e horário.
- **Dor** (em uso desde 07/11): Abre pela cena da dor (lembrar o que a paciente contou na hora de prescrever) e só depois convida.
- **Leve** (aguardando aprovação): Sem pressão: oferece um vídeo curto para ver quando puder, em vez de call.

## Ritmo de 160 por dia (desde 10/11)
- **Fila do dia:** `python ../../fila_do_dia.py AAAA-MM-DD` grava `captacao/AAAA-MM-DD-fila-INICIO-FIM.csv` com 200 perfis
  do grupo B (meta de 160 enviados; ~20% são pulados ou não entregues), divididos em bloco `manha` e `tarde`.
  Não monta fila no sábado nem no domingo. Quando as candidatas acabarem, ele avisa: é hora de nova coleta.
- **Envio:** o PC envia um bloco de cada vez, só com o ok escrito do Diego na conversa ("pode enviar o bloco da manhã").
- **Respostas (agente de respostas):** `respostas.py` + `respostas.json` (playbook). Para quem está em "Responder agora",
  o card mostra um rascunho escolhido pela última mensagem dela (sim curto, o que é, dentro do WebDiet, quem são,
  sem tempo, propôs horário, WhatsApp, preço, outra plataforma, estudante, sem interesse) com **2 horários livres**:
  seg-sex 9h-18h, fora de 11h30-13h30, pelo menos 2 h à frente, sem conflito com `agenda.json` e com as reuniões do CRM.
  O rascunho escrito pela leitura da conversa (`rascunho_fu`) vale mais que o do playbook. Preço e WhatsApp ficam com o Diego.
- **Aprendizado:** resposta enviada é registrada com `contatos.py fus` usando `n = resp:<jogada>`; `resultados_jogadas`
  mostra por jogada quantas responderam e quantas marcaram.
- `python respostas.py horarios` lista os horários livres; `python respostas.py teste "texto dela"` mostra a jogada e o rascunho.

## Fluxo de follow-up do plano de GTM (10/11)
Quatro fluxos em `followups.json`: sem resposta à abertura (A1 +3 d, A2 +4 d, recontato em 180 d), parou depois da 1ª resposta (P1 +2 d com 2 horários, P2 +3 d, P3 +5 d), não compareceu (N1 no dia, N2 +2 d, N3 +4 d) e desmarcou (D1 no dia, D2 +3 d, D3 +4 d). `python3 contatos.py fila_fu` lista os que vencem hoje, na prioridade do plano e até `limite_dia`. Textos e decisões em `captacao/follow-up-gtm.md`.

## Quando uma call conta como agendada (regra do Diego, 11/11)
Agendada = ela aceitou um horário E mandou o e-mail para o convite, e nós confirmamos ("agendado"). O dia do agendamento é o dia
em que ela manda o e-mail e nós confirmamos, não o dia em que propusemos o horário (ex.: horário proposto na quinta, e-mail e
"agendado" na sexta = agendada na sexta). Quem conversa pode ser o Diego ou a Monize.
- Leitura da caixa: no relatório de reuniões, 6ª coluna `marcada_em` = dia da nossa confirmação depois do e-mail; 7ª coluna `email` =
  dia em que ela mandou o e-mail (ou `nao`). Sem e-mail, o card fica em "Horário aceito, falta e-mail" e a fila pede o e-mail.
- No card, a caixa "Ela confirmou o e-mail do convite" faz o mesmo à mão.
- `contatos.agendada(c)` é a definição única usada pelo CRM e pelo painel.

## 2ª mensagem automática (regra do Diego, 11/11)
Quando ela responde à abertura e ninguém responde em até 15 minutos, o PC manda a 2ª mensagem: o que a Cauly faz (curto) e o
pedido de uma call rápida de 15 minutos com 2 horários livres. Daí em diante a conversa é do Diego ou da Monize.
`py -3 captacao/crm/kanban/respostas.py segunda @perfil "texto dela"` devolve ENVIAR|jogada|texto, HUMANO|jogada|motivo (preço,
WhatsApp) ou IGNORAR (resposta automática). Textos em `respostas.json` (jogadas `sim`, `o_que_e` etc.; chave `segunda_mensagem`).
Se ela já propôs horário, a resposta aceita e pede o e-mail para o convite.
