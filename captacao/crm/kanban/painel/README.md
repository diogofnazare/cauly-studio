# Painel de metas da captação

Link: https://claude.ai/artifact/F5DdzcuSMLsFXSZj9mAd8s (dashboard do tipo "Data", privado do Diego).

Mostra as metas do plano de GTM (docs/gtm): **200 conversas iniciadas por dia** e **39 calls agendadas por semana**.
- Hoje: conversas iniciadas, calls agendadas no dia, calls marcadas para o dia; meta da semana e ritmo que falta.
- Gráfico de conversas por dia (14 dias), tabela dia a dia (14 dias para trás, 7 para a frente), semanas, agenda de calls, funil.

## Como os números são contados
Ver o cabeçalho de `../painel.py`. Resumo:
- Conversa iniciada = `enviado_em` (ou `primeiro_em`), sem `nao_entregue`.
- Call agendada no dia = `reuniao_marcada_em` (preenchido por `contatos.py` quando o card entra em Reunião, ou pela 6ª coluna
  do relatório de reuniões: `@|AAAA-MM-DD HH:MM|status|fonte|obs|marcada_em`). Sem o campo, data estimada (marcada com *).
- Call no dia = `reuniao_em`; desmarcadas não contam.

## Atualizar (ao fim de cada rodada de envio ou leitura da caixa)
1. `python captacao/crm/kanban/painel.py` gera `painel.json`.
2. Artifact publish com `url` do painel, `asset: true`, `file_path` = o `painel.json`. Guarde o `/_blob/<id>` devolvido.
3. ArtifactData `get` de `datasets/dias`, `semanas`, `calls`, `funil` (para pegar a `version`) e um `batch` de `update` em cada um com
   `source.url` = o blob novo, `updated: {at: <UTC agora>, by: "CRM da captação (painel.py)"}` e `edit: {via: "claude", at: <UTC agora>}`,
   cada um com seu `if_version`.
4. Apague o blob antigo (Artifact `delete` com `url` e `path` = id antigo), já que nenhum dataset aponta mais para ele.
5. Commit de `painel.json` junto com o `contatos.json`.

A página (`index.html` aqui) fica guardada no banco do dashboard (`files/index.html`); esta cópia é só referência.
