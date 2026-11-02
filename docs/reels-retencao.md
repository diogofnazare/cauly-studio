# Reels que prendem: estrutura de cinco tempos e os quatro objetivos

> **Escopo em vigor desde 02/11/2026: `docs/escopo-dores.md`.** Todo conteúdo trata só de duas dores (sem o contexto
> clínico da paciente na hora de prescrever; a prescrição demora demais). Nada de tela da plataforma, exames ou outros temas.
> Fecho padrão: "Você também tem esse problema? A gente quer resolver isso." + convite para testar no direct.
> Onde este arquivo disser outra coisa, vale o escopo.

Estudo de 30/10/2026 (doc "Reels que prendem": https://claude.ai/artifact/9FpUcijHk5GKD5apTVevAb). Vale para todo Reels
narrado da Cauly, junto com `docs/guia-de-copy.md` (fluidez, 4b) e a skill `roteiro`.

## 1. Antes de escrever: o objetivo do vídeo
Todo Reels tem um objetivo só, e a estrutura inteira serve a ele.

| Tipo | O gesto | Por que a pessoa faz | Gancho | Meio | Fecho |
|---|---|---|---|---|---|
| Salvar | Guarda para usar depois | Levou algo prático que não dá para decorar | Dor que promete uma saída | Lista curta e concreta, com o texto pronto na tela | "Salva pra sua próxima paciente." com o ícone de salvar tocado na tela |
| Compartilhar | Manda para uma amiga | "Isso sou eu": identidade | Fala que só quem é nutri reconhece | Cenas do dia que a amiga também vive | "Manda pra aquela amiga nutri que..." com o envio feito na tela |
| Curtir | Toca no coração | Emoção ou orgulho da profissão | Cena pequena e afetiva | Uma história só, 15 a 25 s | Frase que fecha a emoção; só a logo |
| Comentar | Escreve | Tem uma resposta pessoal ou opinião | Pergunta ou afirmação que divide | Dois lados ou lista incompleta | Pergunta de uma palavra, ou palavra-chave para o direct |

O que o Instagram diz (Adam Mosseri, jan/2025): os três sinais principais são tempo assistido, curtidas por alcance e
envios por alcance. Curtidas pesam um pouco mais com quem segue; envios, com quem ainda não segue. Pesos em número que
circulam em blogs não têm fonte oficial: não usar. Alcance de gente nova = priorizar compartilhar; base = curtir e comentar;
salvar quando a dor tem um antídoto prático.

## 2. Os cinco tempos (25 a 35 s, 70 a 95 palavras)
| Tempo | Segundos | Fala | Tela | Som |
|---|---|---|---|---|
| 1. Promessa | 0 a 3 | Frase que dói e deixa uma pergunta no ar (escrever a pergunta ao lado do gancho) | Algo real já no quadro 1 (WhatsApp fiel, foto), gancho escrito em cima | Impacto ou notificação no quadro 1 |
| 2. Uma nutri, um momento | 3 a 8 | Uma paciente com nome, uma cena | Foto real ou réplica, anotação à mão | Trilha baixa |
| 3. Escada | 8 a 22 | Três degraus ligados por conectivo; re-gancho a cada 6 a 8 s | Imagem muda a cada 2 s; etapas "1 de 3 · ..." no alto (`D.etapas`) | Um som por degrau |
| 4. Virada | 22 a 27 | Uma frase que nomeia a dor | Tela limpa, frase grande | Meio segundo de silêncio antes |
| 5. Fecho | 27 a 35 | Responde a pergunta do gancho, ferroada, CTA do objetivo | O gesto do CTA acontece na tela (cenas `envia`, `salva`) | Trilha volta e fecha no fim da música |

## 3. Peças feitas assim
- "Só quem é nutri entende", versão retenção (compartilhar), 30/10: `briefs/2026-10-30-so-nutri-entende-retencao.json`.
- "Três mensagens" (salvar), 30/10: `briefs/2026-10-30-tres-mensagens-reels.json`.
- "Nenhuma era sobre comida" (comentar), 30/10: `briefs/2026-10-30-nenhuma-era-sobre-comida-reels.json`. Lista incompleta
  (três trocas) e CTA de uma palavra com o comentário digitado na tela (cena `comenta`). Pausas entre falas de 0,2 a 0,45 s:
  pausa longa no meio da fala derruba o ritmo (feedback de 30/10); o único respiro maior é o corte da música antes da virada.
Medir 48 h depois de publicar (views, retenção em 3 s, tempo médio, envios, salvamentos) e registrar em `docs/ganchos.md`.

## 4. O que os números de 09 a 30/10 mostraram (31/10/2026)
Lidos no Insights do Instagram e do Business Suite (diagnóstico completo: https://claude.ai/artifact/9hDiWYAfA78e6HFQU5HnhH).
Os Reels narrados em motion de 25 a 30/10 tiveram 51 a 273 views e tempo médio de 7 a 9 s em vídeos de 57 a 79 s;
os três melhores da conta (761 a 1.053 views) têm uma pessoa real falando. Daqui em diante:
- 30 a 33 s, nunca acima de 40 s.
- Quadro 1 é uma foto real com o gancho já escrito (cena `foto` com `cont: true` e `lines` com `at` negativo). Nada de
  caixa vazia, linha-esqueleto ou silhueta: chat e WhatsApp com texto de verdade (`escada` aceita `texto`).
- Gente na tela: mãos, mesa, rosto de foto de banco; anotação à mão por cima (`notas`: nota, chip, post-it, check; `setas`).
- CTA de uma palavra ou de envio, com o gesto na tela. Sem pitch de produto em Reels de dor.
- Não repetir o mesmo tema dois dias seguidos.
Refações feitas assim: `briefs/2026-10-31-parei-de-prescrever-ia-v2-reels.json` (comentar) e
`briefs/2026-10-31-ela-tinha-o-que-mesmo-v2-reels.json` (compartilhar).
