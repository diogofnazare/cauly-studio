# Painel de metas da captação

Link: https://claude.ai/artifact/F5DdzcuSMLsFXSZj9mAd8s (dashboard do tipo "Data", privado do Diego).

Mostra as metas do plano de GTM (docs/gtm): **200 conversas iniciadas por dia** e **39 calls agendadas por semana**.
- Desde 01/11, com filtro de período (hoje, ontem, esta semana, semana passada, 7 dias, datas livres) e visão por dia ou semana.
- Só dois números (pedido do Diego, 10/11): conversas iniciadas (200/dia útil) e calls agendadas (7,8/dia útil = 39/semana).
- Gráficos somando dia a dia contra a meta acumulada; funil das conversas do período: iniciadas, responderam à 1ª,
  responderam à 2ª, marcaram call (a etapa que mais perde fica em destaque); tabela dia a dia ou semana a semana.

## Como os números são contados
Ver o cabeçalho de `../painel.py`. Resumo:
- Conversa iniciada = `enviado_em` (ou `primeiro_em`), sem `nao_entregue`.
- Call agendada no dia = `reuniao_marcada_em` (preenchido por `contatos.py` quando o card entra em Reunião, ou pela 6ª coluna
  do relatório de reuniões: `@|AAAA-MM-DD HH:MM|status|fonte|obs|marcada_em`). Sem o campo, data estimada (marcada com *).
- Call no dia = `reuniao_em`; desmarcadas não contam.

## Exportação do direct
Quando o Diego mandar uma exportação nova do Instagram (zip em /mnt/project-files, nunca no repositório): descompacte fora do
repositório e rode `python -I painel/direct.py <pasta>`. Isso gera `painel/direct.json`, com contagens por dia e as calls
agendadas. O painel.py usa esse arquivo para os dias que ele cobre e, depois disso, o CRM. Calls que só aparecem no direct
entram com a obs "falta no CRM".

## Atualizar (ao fim de cada rodada de envio ou leitura da caixa)
1. `python captacao/crm/kanban/painel.py` gera `painel.json`.
2. Artifact publish com `url` do painel, `asset: true`, `file_path` = o `painel.json`. Guarde o `/_blob/<id>` devolvido.
3. ArtifactData `get` de `datasets/dias` (o único dataset; pega a `version`) e um `update` nele com
   `source.url` = o blob novo, `updated: {at: <UTC agora>, by: "CRM da captação (painel.py)"}` e `edit: {via: "claude", at: <UTC agora>}`,
   com o `if_version`.
   Faça o mesmo com `painel/detalhe.json` (fora do git, tem mensagens) no dataset `datasets/contatos`: é a lista de quem
   está em cada número, que abre ao clicar numa barra ou etapa do funil. Ela usa /mnt/project-files/captacao/direct-conversas.json.
4. Apague os blobs antigos (Artifact `delete` com `url` e `path` = id antigo), já que nenhum dataset aponta mais para ele.
5. Commit de `painel.json` junto com o `contatos.json`.

A página (`index.html` aqui) fica guardada no banco do dashboard (`files/index.html`); esta cópia é só referência.
