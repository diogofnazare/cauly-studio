# Rotinas automáticas ativas em 15/12/2026

Todas rodam como tarefas agendadas no projeto "Cauly Content Studio" do Claude, na conta do Diego. As de captação dependem do PC do Diego ligado, com Remote Control aberto e o Instagram da @caulyapp logado no Chrome dele. Na passagem, decidir com o Diego quais continuam, quais passam para a conta da pessoa nova e quais são desligadas.

| Rotina | Quando (horário de Brasília) | O que faz |
|---|---|---|
| Radar de ideias Cauly | sábado e segunda, 7h38 | Pesquisa o que mudou no Instagram, TikTok e Threads e entrega a pauta da semana (sábado) ou o reforço (segunda) em `cauly-studio/pautas/AAAA-MM-DD.md`. Só sugere; produzir peça é pedido separado. |
| Captação: aberturas quentes e frias do dia | seg a sex, 8h41 | Monta as filas do dia (200 quentes que usam WebDiet e 100 frias que recebem a pergunta do software) e manda o PC enviar as aberturas pelo direct. |
| Rodada do direct automático | seg a sex, de hora em hora das 9h07 às 17h07 | Lê a caixa do direct e responde com os textos aprovados: segunda mensagem, oferta de horário, pedido de e-mail, confirmação, lista de espera e follow-ups. Conversa respondida à mão passa a ser humana e o automático para. |
| Sincronizar agenda das calls | seg a sex, de hora em hora das 8h47 às 17h47 | Copia só os horários ocupados da agenda da contato@cauly.co para o direct propor horários livres (calls de 15 min, seg a sex das 9h às 18h, intervalo mínimo de 15 min, tentando sempre o dia seguinte primeiro). |
| Atualizar CRM kanban do Instagram | todo dia, 18h37 | Lê o direct, atualiza o CRM (`captacao/crm/kanban`), gera os follow-ups do dia, republica o painel de metas e avisa o Diego só se houver call nova ou alguém esperando resposta. |

## Regras da captação que as rotinas seguem

- Abertura fria: "Oi, tudo bem? Separamos algo exclusivo para nutricionistas, mas antes preciso saber: qual software você usa hoje para prescrever?" Quem usa WebDiet segue para a call; quem usa outro software recebe o guia em PDF e o formulário da lista de espera.
- Só textos aprovados pelo Diego por escrito. Sem texto que sirva, a conversa vira humana.
- Antes de cada envio, reabrir a conversa e conferir que a última mensagem não é nossa (evita duplicar).
- Parar em qualquer aviso do Instagram ou erro 429. Ler no máximo uns 20 posts por dia na @caulyapp (aviso de limite em 13/11).
- Quem faltou à call nunca recebe mensagem automática.
- Coleta de leads só de conteúdo público. Coleta em massa (curtidas, API interna) foi recusada por LGPD e risco de bloqueio.
- Comentários em Reels de nutris: 50 por dia, só em posts relevantes, sem polêmica.

Código e textos: `cauly-studio/captacao/` (fila_do_dia.py, crm/kanban/conversa.py, fluxo-conversa.json, followups.json, painel.py).
