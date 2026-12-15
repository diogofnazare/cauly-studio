---
name: reels-que-convertem
description: Planeja, roteiriza e diagnostica Reels da Cauly para alcançar nutricionistas que ainda não seguem e gerar conversa no direct, sem narração de IA (formatos R1 a R5), com envios, Trial Reels, originalidade, legenda como busca e leitura dos números. Use para "Reels", "por que esse Reels não andou", "vale testar com Trial", "como fazer ela mandar para uma amiga", ou depois de publicar para ler o Insights.
---

# Reels que convertem

Adaptada em 17/11/2026 da skill pública `viral-instagram-reels` (vyralcontent/content-skills, MIT; créditos em
`docs/roteiro/CREDITOS.md`). Mudanças: português; formatos sem narração de IA (Diego, 17/11); pesos numéricos de sinais
que a fonte original não comprova foram retirados (regra: número só com fonte); a seção de propaganda da empresa autora
saiu; meta de conversão é a do nosso GTM (conversa no direct).

Leia antes: `docs/roteiro/regras.md` (formatos R1 a R5, fechos), `docs/roteiro/metodo.md` (cinco movimentos,
estrutura de tempo) e a skill `ganchos`. Visual e som: `docs/padrao-uau.md`, seção 6.

## Princípios
1. **Reels é vitrine para quem não segue.** Planeje cada Reels para uma nutri que nunca ouviu falar da Cauly.
2. **Tempo assistido é o primeiro sinal; envio é o que leva a gente nova.** O que o Instagram disse publicamente
   (Adam Mosseri, jan/2025): os sinais principais são tempo assistido, curtidas por alcance e envios por alcance;
   envios pesam mais para quem ainda não segue. Pesos exatos que circulam em blogs não têm fonte: não citar.
3. **Os 3 primeiros segundos são o penhasco.** Quem sai antes disso conta como gancho que falhou.
4. **Originalidade é regra, não conselho.** Reels com cara de repost (marca d'água, meme, trecho de TV ou de outro
   criador) sai da recomendação; uma sequência deles derruba a conta por semanas. Tudo nosso: motion, objetos, fotos
   de banco livre retrabalhadas, voz humana nossa.
5. **Legenda e texto na tela são a busca; hashtag não é.** Palavra que ela buscaria (nutricionista, retorno, anamnese,
   consultório, paciente) na primeira linha da legenda e na tela. Até 5 hashtags (`docs/legendas.md`).
6. **Padrão, não profecia.** "Isso tende a aumentar envios, porque..." Nunca "vai viralizar".

## Passo a passo
1. **Brief:** cinco campos (`metodo.md`, seção 1) + formato R1 a R5 + se vai por Trial Reels.
2. **Formato** (`regras.md`, seção 3). Sem voz humana disponível, escolha R1, R2 ou R4. R3 só com gravação do Diego
   ou de nutri convidada.
3. **Gancho** pela skill `ganchos`, pensando no quadro 1 sem som.
4. **Estruture para envio, não para curtida.** Escolha **uma** estrutura de envio (abaixo) e construa o roteiro em volta.
5. **Roteiro** nos cinco movimentos com tempos (`metodo.md`, seção 5). Sem voz: uma frase de até 8 palavras por tela;
   depois rode `python engine/tools/tempo_leitura.py briefs/X.json`.
6. **Originalidade e som:** nada de terceiros na peça; sons só da biblioteca aprovada; música em alta o Diego coloca no app.
7. **Legenda:** primeira linha com a palavra de busca e a cena; o mesmo gesto do fim do vídeo; até 5 hashtags.
8. **Teste:** decidir Trial Reels (abaixo).
9. **48 h depois:** ler os números (abaixo) e registrar em `docs/roteiro/ganchos.md`, seção Testados.

## Estruturas que geram envio (escolha uma)
| Estrutura | Como fica na Cauly | Fecho |
|---|---|---|
| Favor para alguém específico | A peça é útil para uma colega que vive aquilo ("as três perguntas que fazem a medicação aparecer antes do plano") | "Manda pra amiga que também monta o plano antes de saber do remédio." |
| Isso é você | Espelho de uma cena que toda nutri reconhece numa colega ("aba por aba antes do retorno") | "Manda pra amiga que abre aba por aba." |
| Validação | Confirma um incômodo que a colega sente e acha que é só dela ("ela não esqueceu, a informação estava longe") | "Manda pra quem acha que é falta de organização." |
| Lista com nome | Útil curto com nome que se repete na conversa | "Salva" ou "Comenta RETORNO que a gente manda" |
| Antes e depois justo | Dois planos da mesma paciente (tipo 10) | Direct ou envio |

O fecho de envio nomeia a destinatária. "Compartilha com uma amiga" sem dizer qual amiga quase não gera envio.

## O que derruba envios
- Fecho genérico ("curte e segue", "o que você acha?").
- Útil sem nome nem recipiente: três dicas soltas não viajam.
- Problema que nenhuma pessoa específica tem.
- Gancho que promete o que o corpo não entrega.
- Terminar na Cauly em vez de terminar no gesto.

## Trial Reels
Testa com quem não segue, sem aparecer para os seguidores. Exige conta pública com cerca de 1.000 seguidores.
- **Use** quando o Reels é para gente nova e a gente não tem certeza do gancho, ou para testar formato novo (R1 a R5).
  O melhor uso: o mesmo vídeo com dois ganchos (o escolhido e o alternativo da skill `ganchos`).
- **Não use** para peça de bastidor, agradecimento ou coisa com data.
- **Leitura em 24 h:** views acima das trials anteriores = gancho passou; envios e salvamentos acima do normal = o
  conteúdo é compartilhável; muitas views e poucos envios = alcance sem motivo para mandar; poucas views = o gancho
  falhou nos 3 primeiros segundos.
- **Decisão:** publica para todos o que passou; o que falhou volta para a skill `ganchos`, não para a edição.
- Publicar é ação no Instagram do Diego: só com ok dele, pelo Chrome dele.

## Diagnóstico de Reels que não andou (em ordem)
1. **Originalidade:** tem algo de terceiros? Cara de repost?
2. **Gancho:** queda forte antes dos 3 s = gancho. Volte para `ganchos`, modo crítica.
3. **Meio:** queda entre 5 e 10 s = o corpo demorou a pagar a promessa; queda contínua = falta degrau novo; queda logo
   antes da virada = enrolação, corte.
4. **Assunto claro:** views sem seguidores novos = o quadro 1 e a primeira linha da legenda não dizem o tema com a palavra
   que ela buscaria, ou o perfil não mostra "mais disso".
5. **Envio:** sem envios = falta uma estrutura de envio ou o fecho não nomeia a destinatária.
6. **Som:** música removida ou som de terceiros?
7. **Legenda:** palavra de busca na primeira linha?
Termine o diagnóstico com o conserto **e** a pauta do próximo Reels.

## Números que importam (Insights, 48 h)
Views, retenção nos 3 s, tempo médio, envios, salvamentos, comentários, seguidores vindos do Reels, conversas no direct
(contadas pela frente de captação). Meta do mês no GTM: conversas iniciadas por nutricionistas.

## Entrega
```
Brief: dor · pilar · tipo · objetivo · nível · formato · Trial (sim/não)
Estrutura de envio: ...
Ganchos: (tabela da skill ganchos, escolhido + alternativo)
Texto corrido: ...
Roteiro: | tempo | movimento | tela (até 8 palavras) | fala (R3) | imagem/objeto | som | 
Fecho: ...
Legenda: primeira linha · corpo · CTA · hashtags
Pendências: autorização de fala, número sem fonte, mídia que falta
```
