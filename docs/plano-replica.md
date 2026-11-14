# Plano alimentar fiel nos vídeos

Regra do Diego (13/11/2026): quando a peça fala de plano alimentar, a cena mostra **um plano de verdade**, o documento
que a nutri entrega à paciente, nas nossas cores e fontes (fundo branco, Plus Jakarta Sans, verde musgo). Nada de cartão
genérico simulando um plano. Vale o mesmo para o WhatsApp (`docs/whatsapp-replica.md`).

- Código: `templates/_shared/plano.js` + `templates/_shared/plano.css` (API no topo do .js). Função pura de `t`.
- No `reels-painel`: elementos de rede `documento` (plano) e `celular` (WhatsApp fiel). Nos geradores, `DOC()`, `CEL()`,
  `doc_y()` e `cel_h()` em `engine/tools/geradores/briefs_linguagens.py`.
- O plano tem: cabeçalho (título, paciente sem nome, data de entrega, nutricionista e CRN fictício), resumo em pílulas,
  refeições com horário, ícone e kcal, tabela alimento · quantidade · medida caseira, substituições e observação "da consulta".
- Movimentos: `hl` (marca-texto musgo numa linha), `troca` (o valor vira outro), `risca`, `obs` (o que a paciente contou
  entra no plano), `rolar` (desce a página), `selo` ("Enviado"). Entrega pelo WhatsApp: mensagem `k: "doc"` com o PDF.
- Números do plano são exemplos: marque `"example": true` no brief quando aparecerem em peça publicada.
