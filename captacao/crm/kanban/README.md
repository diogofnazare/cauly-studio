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
