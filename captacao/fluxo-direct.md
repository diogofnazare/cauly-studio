# Fluxo do direct da @caulyapp (a partir de 17/11/2026)

Pedido do Diego em 16/11, às 22h11: eu faço o disparo para os leads e sigo a conversa a partir de 17/11. Quando os leads do WebDiet acabarem, começa a nova abordagem, com outra primeira pergunta para quem não temos certeza que usa o WebDiet. As calls têm 15 minutos, com 15 minutos de intervalo entre uma e outra.

Textos da conversa: `direct-sequencia-real.md`. Motor: `crm/kanban/conversa.py` + `fluxo-conversa.json`.

## Desenho

```mermaid
flowchart TD
    subgraph Fila["Fila do dia (200 entregues, seg a sex, até 19h)"]
        L1["Leads com WebDiet certo<br/>site nutricao.info ou comentário de uso"] --> A1["Abertura WebDiet<br/>'Vi que você usa o WebDiet... Quer ver?'"]
        L2["Leads sem certeza do WebDiet<br/>(depois que L1 acabar)"] --> A2["Abertura nova<br/>pergunta qual software usa"]
    end

    A1 --> R{"Resposta dela"}
    A2 --> S{"Qual software?"}
    S -->|WebDiet| R
    S -->|outro ou nenhum| LE["Agradecer + guia das 4 dores<br/>+ convite para a lista de espera<br/>(sai do funil)"]
    S -->|não respondeu| ESP

    R -->|sim, claro, oi, como funciona| M2["2ª mensagem padrão<br/>15 min com @monizearabadgi"]
    R -->|não quer, não atende| AG["'Muito obrigado pela resposta!'<br/>encerrada"]
    R -->|não usa o WebDiet| LE
    R -->|não respondeu| ESP["Esperar<br/>(follow-up só com ok do Diego)"]

    M2 --> H{"Aceitou?"}
    H -->|sim, qual horário| OF["Oferta: um horário livre<br/>no próximo dia útil"]
    H -->|pergunta preço, quem somos, WhatsApp| HU["Alerta para o Diego"]
    OF --> H2{"Horário?"}
    H2 -->|aceitou| EM["'Pode confirmar o seu email...'"]
    H2 -->|outro dia ou hora| OF
    H2 -->|fora de seg-sex 9h-18h| HU
    EM --> CV["CONVITE: o coordenador cria o Meet<br/>na agenda contato@cauly.co"]
    CV --> OK["'Enviado no seu email! Nos vemos...'<br/>+ entrar pelo computador"]
    OK --> DIA["No dia, de manhã:<br/>'Oi {nome}! Confirmado hoje às {hora}?'"]
    DIA --> CALL{"Call"}
    CALL -->|feita| FEITA["Diego e Monize seguem"]
    CALL -->|não entrou| NC["link + 'Deve ter havido algum imprevisto...'<br/>volta para a oferta"]
    NC --> OF
```

## Agenda das calls

- Seg a sex, das 9h às 18h, no calendário contato@cauly.co.
- Cada call dura 15 minutos e tem 15 minutos livres antes da próxima: no máximo 2 calls por hora.
- Um horário oferecido fica reservado por 24 h (`reservas.json`), para não ir para duas nutris.
- Uma oferta tem um horário só, sempre no próximo dia útil.

## Ordem dos leads (contagem de 16/11)

| Ordem | Lista | Quantas | Abertura |
|---|---|---|---|
| 1 | `2026-11-16-fila-2280-2429.csv`, status aguardando_aprovacao | 59 | WebDiet |
| 2 | `2026-11-12-candidatas-webdiet-v2.csv`, grupo A (site nutricao.info) | 609 | WebDiet |
| 3 | mesma lista, grupo B (nutri no @, comentou na WebDiet) | 168 | WebDiet |
| 4 | mesma lista, grupo C (sem nutri no @) | 21 | nova |
| 5 | `2026-11-13-candidatas-webdiet-v3.csv` (curtiu e segue o WebDiet) | 47 | nova |
| 6 | `crm/leads.json` fora das filas (109 engajadas, 21 frias) | 130 | nova |
| 7 | `2026-11-12-candidatas-curtidas.csv` | 105 | nova |
| — | grupo D (saiu ou está saindo do WebDiet) | 20 | só perguntas, o Diego decide |

Com 200 por dia, as ordens 1 a 3 (836 leads) acabam por volta de 23/11. A nova abordagem começa logo depois.

## Abertura nova (rascunho, precisa do ok do Diego)

Baseada em `lista-de-espera/quem-nao-usa-webdiet.md`: uma abertura só, que serve para todas, e a resposta dela decide o caminho.

> Oi, tudo bem? Estamos conversando com nutricionistas sobre como preparam o retorno das pacientes. Qual software você usa hoje no consultório?

Se ela responder WebDiet, a próxima mensagem é a 2ª mensagem padrão. Se responder outro software ou nenhum, vai o texto `lista_de_espera` do motor e a conversa sai do funil.

## Regras que não mudam

- Sem emoji além dos textos padrão, sem nomear concorrentes, sem número sem fonte.
- Pular: perfil que não existe, perfil privado sem botão de mensagem, estudante, perfil feito por IA, clínica e quem já conversou com a gente.
- "Não pode receber" não conta como entregue.
- Parar tudo no primeiro aviso do Instagram ou erro 429.
- Follow-up (2ª tentativa para quem não respondeu) só com ok específico do Diego.
- E-mail e telefone das nutris nunca vão para arquivo nem relatório. A exceção é o pedido de convite ao coordenador.
