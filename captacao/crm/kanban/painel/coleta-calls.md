# Como achamos o dia em que cada call foi agendada

Regra do Diego (10/11/2026). A conversa sempre termina com o e-mail dela e a nossa resposta de "marcado". A call está **agendada** quando três coisas aconteceram:

| Passo | O que acontece no direct | Campo no CRM |
|---|---|---|
| 1. Horário | O horário é combinado: nós sugerimos, ela sugere e aceitamos, ou negociamos. Quem sugere não importa | `proposta_em` (primeira menção a horário, de qualquer lado; só informativo) |
| 2. E-mail | Ela manda o e-mail para o convite | `email_confirmado_em` |
| 3. Confirmação | Recebido o e-mail, respondemos que está marcado ("marcado", "feito", "agendado", "convite enviado", "quem vai falar com você é a Monize") | `agendado_em` |

**O dia da call agendada é o dia do passo 3** (`agendado_em`). Se a confirmação ainda não saiu, a call fica em "horário sem e-mail"
ou "aguardando nossa confirmação" e não conta para a meta.

Exemplo, @eunutriyasmin: na quinta 05/11 propusemos o horário e pedimos o e-mail; na sexta 06/11 ela mandou o e-mail e no mesmo dia
respondemos "agendado, quem vai falar com você é a Monize". Agendada em **06/11**; a call foi em 10/11 às 8h.

## De onde vem cada data

1. **Leitura da caixa pelo PC (todo dia, rotina das 18h37).** Para cada conversa com horário combinado, o PC abre a conversa e anota a
   data da mensagem de cada passo. Linha do relatório de reuniões:
   `@|AAAA-MM-DD HH:MM da call|status|fonte|obs|proposta_em|email|agendado_em`
   - `email`: data em que ela mandou o e-mail, ou `falta`.
   - `agendado_em`: data da nossa mensagem de confirmação, ou vazio se ainda não confirmamos.
2. **Na hora do envio.** Quem confirma a call (o PC ou o Diego) registra na mesma rodada, para não depender da leitura.
3. **Exportação de mensagens do Instagram.** Traz a data e a hora de cada mensagem; serve para conferir e corrigir o histórico.

## Como o painel conta
(No CRM, reuniao_marcada_em = agendado_em; o painel lê reuniao_marcada_em.)
- Calls agendadas no dia = contatos com `agendado_em` naquele dia.
- Sem `agendado_em` mas com e-mail confirmado: usa `email_confirmado_em` e marca como estimado.
- Com horário e sem e-mail: aparece em "horário sem e-mail" e não conta.
