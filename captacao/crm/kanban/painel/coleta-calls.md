# Como achamos o dia em que cada call foi agendada

Regra do Diego (10/11/2026). A call está **agendada** quando três coisas aconteceram na conversa:

| Passo | O que acontece no direct | Campo no CRM |
|---|---|---|
| 1. Proposta | Nós propomos um horário e pedimos o e-mail dela | `proposta_em` |
| 2. Aceite com e-mail | Ela aceita o horário e manda o e-mail | `email_confirmado_em` |
| 3. Confirmação | Nós respondemos que está agendado ("agendado", "convite enviado", "quem vai falar com você é a Monize") | `agendado_em` |

**O dia da call agendada é o dia do passo 3** (`agendado_em`). Se a confirmação ainda não saiu, a call fica em "horário sem e-mail"
ou "aguardando nossa confirmação" e não conta para a meta.

Exemplo, @eunutriyasmin: na quinta 05/11 propusemos o horário e pedimos o e-mail; na sexta 06/11 ela mandou o e-mail e no mesmo dia
respondemos "agendado, quem vai falar com você é a Monize". Agendada em **06/11**; a call foi em 10/11 às 8h.

## De onde vem cada data

1. **Leitura da caixa pelo PC (todo dia, rotina das 18h37).** Para cada conversa com horário combinado, o PC abre a conversa e anota a
   data da mensagem de cada passo. Linha do relatório de reuniões:
   `@|AAAA-MM-DD HH:MM da call|status|fonte|obs|proposta_em|email|agendado_em`
   - `email`: data em que ela mandou o e-mail, ou `nao`. Quem aceitou horário sem e-mail fica na etapa `horario_aceito`.
   - `agendado_em`: data da nossa confirmação (vira também `reuniao_marcada_em`). Com e-mail e sem confirmação, o card vai para
     "Responder", com o Diego.
2. **Na hora do envio.** Quem confirma a call (o PC ou o Diego) registra na mesma rodada, para não depender da leitura.
3. **Exportação de mensagens do Instagram.** Traz a data e a hora de cada mensagem; serve para conferir e corrigir o histórico.

## Como o painel conta
- Calls agendadas no dia = `contatos.agendada(c)` contada no dia de `agendado_em`.
- Sem essa data mas com e-mail confirmado: usa `email_confirmado_em` e marca como estimado.
- Com horário e sem e-mail: aparece em "horário sem e-mail" e não conta.
