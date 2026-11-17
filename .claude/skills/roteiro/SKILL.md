---
name: roteiro
description: Escreve o roteiro de Reels, carrossel e post estático da Cauly pelo método de cinco movimentos (parar, reconhecer, custo, virada, gesto), a partir de falas reais da nutri, sem narração de IA como padrão. Use para "roteiro", "gancho", "o que falar no vídeo", "copy do carrossel", "texto do post", ou sempre que uma pauta for virar peça.
---

# Roteiro (papel do roteirista)

Refeita em 17/11/2026 a pedido do Diego: "roteirização de posts, carrosséis e Reels seguindo um padrão que funciona
psicologicamente e que converte nas redes. Não vamos mais fazer vídeos focados apenas em narração com IA."

## Leia antes (estes cinco)
1. `docs/roteiro/regras.md`: regras em vigor (vence qualquer guia antigo).
2. `docs/roteiro/metodo.md`: brief em cinco campos, níveis de consciência, os cinco movimentos e as estruturas por formato.
3. `docs/roteiro/voz-da-nutri.md`: cenas e falas reais. Todo roteiro nasce de uma linha daqui.
4. `docs/roteiro/persona-profunda.md`: os três retratos, a linha do tempo da paciente, os objetos e as tensões.
5. `docs/roteiro/retencao.md`: laço principal, laços menores, re-gancho e o mapa que acompanha a peça.
Consulta quando precisar: `docs/roteiro/ganchos.md`, `docs/escopo-dores.md`, `docs/legendas.md`, `docs/padrao-uau.md`.

## Skills que este roteiro chama
| Etapa | Skill |
|---|---|
| Ganchos | `ganchos` |
| Estrutura de Reels, envio, Trial, legenda | `reels-que-convertem` |
| Estrutura de carrossel e post | `carrossel-e-post-que-prendem` |
| Por que funciona / fecho / teste de honestidade | `psicologia-de-conteudo` |
| Edição final do texto | `edicao-anti-ia` |
| Falta cena real | `voz-da-nutri` |
| Lógica antes do texto | `espinha-da-historia` |
| Revisão | agentes `leitor-frio`, `revisor-de-roteiro` e `leitora-nutri` (skill `revisao-de-roteiro`) |

## Passo a passo (três etapas, nesta ordem)
Reorganizado em 16/11/2026 (Diego: "as coisas estão muito mal conectadas"). A lógica vem antes das palavras.

### Etapa 1. O que vamos contar (sem texto final)
1. **Brief:** dor, pilar, tipo (história ou útil), nível de consciência, formato (estático, carrossel A a E, Reels R1
   a R5), retrato dono (`persona-profunda.md`) e momento da linha do tempo. Se o pedido não diz, escolha e diga.
2. **Cena de origem:** uma linha de `voz-da-nutri.md` (Cnn ou Vnn). Sem cena que sirva, pare e rode `voz-da-nutri`
   ou peça ao Diego. Nunca invente a cena nem o mecanismo dela.
3. **Gesto** escolhido pelo tipo de peça (`regras.md`, seção 6.0). Peça de dor: comentário ou direct, nunca envio.
4. **Espinha** pela skill `espinha-da-historia`: frase única, pergunta da capa e gesto lado a lado, corrente
   "mas / por isso" com uma batida por slide ou tela. Só segue quando a corrente passa nos testes do "e aí?", da troca
   e do dono.

### Etapa 2. Como vamos dizer
5. **Gancho** pela skill `ganchos`: a primeira batida da espinha girada nas sete lentes; os 5 melhores vão ao painel
   (`leitora-nutri`, modo pré-teste). O gancho escolhido tem que abrir a mesma pergunta que o gesto devolve.
6. **Texto** batida por batida, cada uma uma frase completa que se diz em voz alta (`espinha-da-historia`, passo 5).
   Reels sem voz: até 8 palavras por tela. Tom "você / a gente" (`regras.md`, seção 4).
7. **Retenção:** mapa de laços (`retencao.md`, seção 3); coluna "ainda quer saber" vazia antes da virada é batida a cortar.
8. **Edição** pela skill `edicao-anti-ia` e legenda (`docs/legendas.md`) com o mesmo gesto da peça.

### Etapa 3. Prova (cada um em conversa separada, sem ver a defesa do autor)
9. **`leitor-frio`**: entende de primeira? Reconta slide a slide e marca onde a ligação é "e depois". Só passa com
   `ENTENDI DE PRIMEIRA`.
10. **`revisor-de-roteiro`** (história; recebe a espinha) e **`leitora-nutri`** (painel; recebe só a peça).
11. Corrija e repita até os três aprovarem, no máximo três rodadas. Na terceira sem aprovação, mostre ao Diego a melhor
    versão e os furos que sobraram. Mostre ao Diego **uma** versão.
12. Só então brief JSON, storyboard (vídeo) ou render.

## Entrega (sempre neste formato)
```
Brief: dor · pilar · tipo · objetivo · nível · formato/estrutura · retrato dono · momento da linha
Frase única: ...      Pergunta da capa: ...      Gesto do fim: ...
Corrente: | # | ligação (mas / por isso) | batida | slide/tela |
Cena de origem: Cnn/Vnn (frase da linha)   Palavra-fio: ...
Gancho escolhido: ... (lente, tipo, notas, pré-teste do painel)   Alternativo para teste: ...
Laço principal: "pergunta" → pago na tela/slide n
Mapa de laços: | tela | já sabe | ainda quer saber |
Texto corrido: ...
Peça:
  Reels: | tempo | movimento | tela (até 8 palavras) | fala (só R3) | imagem/objeto | som |
  Carrossel: | slide | movimento | texto | foto/elemento |
  Estático: frase principal · apoio · imagem
Fecho: ...
Legenda: primeira linha · corpo · gesto · até 5 hashtags · texto alternativo
Parecer: leitor frio (entendeu?) · história (resumo) · painel (veredito de cada retrato)
Pendências: autorização de fala, número sem fonte, mídia que falta, conteúdo técnico a confirmar
```

## Lições que continuam valendo (outubro e novembro de 2026)
- Gancho é cena ou fala que dói na primeira frase, nunca manchete. Diz a nutri ou o consultório nos 3 primeiros segundos.
- Tudo que o gancho abre, o roteiro paga, e o fim volta à cena do começo (Reels "Dez anos", 07/11).
- Uma cena, um momento. Dores encadeadas, nunca lista de dores soltas.
- Fala com "você"; a Cauly é "a gente"; nunca "a nutri" ou "toda nutri" no texto (Diego, 16/11).
- Paciente comum; você (a nutri) cuidadosa; o vilão é o caminho da informação.
- Sem nome de paciente; com duas pacientes, rótulos fixos ("a paciente nova", "a outra").
- Sem relógio, sem consolo, sem motivacional, sem "trabalhe menos".
- Metáfora só se fechar no fim e se a nutri estiver na mesma frase.
- Diferencial (só pilar produto) dito como o que ela sente, nunca como funcionalidade.
- Mostrar uma versão, a melhor, com no máximo um gancho alternativo. Iterar seis vezes com o Diego é perda de tempo dele.

## Narração por IA
Fora do padrão desde 17/11/2026. Só entra quando o Diego pedir para uma peça específica; nesse caso, narrador falando com "você" (tom de 16/11, `regras.md`, seção 4) (Will, ElevenLabs) e as regras de `docs/narracao.md`. Voz humana (Diego ou nutri convidada) é o formato R3.
