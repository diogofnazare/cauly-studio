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
| Revisão | agentes `revisor-de-roteiro` e `leitora-nutri` (skill `revisao-de-roteiro`) |

## Passo a passo
1. **Brief em cinco campos** (`metodo.md`, seção 1): dor, pilar, tipo (história ou útil), objetivo (direct, comentário,
   envio, salvar), nível de consciência. Mais o formato: estático, carrossel (estrutura A a E) ou Reels (R1 a R5).
   Se o pedido não diz, escolha e diga o que escolheu. Mais dois campos: **retrato dono** (1, 2 ou 3 de
   `persona-profunda.md`) e **momento da linha do tempo** (1 a 10).
2. **Cena de origem:** uma linha de `voz-da-nutri.md` (Cnn ou Vnn). Sem cena que sirva, pare e rode a skill
   `voz-da-nutri` (modo 3) ou peça ao Diego. Nunca invente a cena.
3. **Palavra-fio:** a palavra que volta no gancho, na virada e no gesto ("aba", "retorno", "não tomo nada").
4. **Ganchos** pela skill `ganchos`: a cena girada nas sete lentes, 8 a 10 ganchos, pré-teste dos 5 melhores com o
   painel (`leitora-nutri`, modo pré-teste), escolhe um e guarda um alternativo de outro tipo.
4b. **Laço principal:** a pergunta que o gancho abre e a tela onde ela é paga (`retencao.md`, seção 2).
5. **Texto corrido** da peça inteira, como alguém contaria a cena de uma vez (regra de fluidez, Diego 29/10):
   - cada frase pega algo da anterior por conectivo (mas, aí, só que, porque, por isso, e quando) ou palavra repetida;
   - teste do "e aí?": a frase seguinte responde a pergunta que a anterior deixou;
   - teste da troca: se duas frases trocam de lugar sem perda, não estão ligadas;
   - nota de 1 a 5 em cada transição; só segue com todas em 4 ou mais.
6. **Corte em telas, slides ou batidas** pela estrutura do formato (`metodo.md`, seção 5). Sem voz: até 8 palavras por
   tela. O corte cai onde a frase respira.
6b. **Mapa de laços** (`retencao.md`, seção 3): para cada tela, o que ela já sabe e o que ainda quer saber. Coluna vazia
   antes da virada é tela a cortar ou reescrever. Confira a escada de especificidade, o micro-pagamento cedo e o
   re-gancho no meio.
7. **Fecho** com um gesto só (`regras.md`, seção 6) e a legenda (`docs/legendas.md`).
8. **Edição** pela skill `edicao-anti-ia`.
9. **Teste de honestidade** (`psicologia-de-conteudo`, fim).
10. **Revisão:** `revisor-de-roteiro` e `leitora-nutri`, cada um em conversa separada, sem ver este processo nem a defesa
    do autor. Corrija e repita até os dois aprovarem (no máximo três rodadas; na terceira sem aprovação, mostre ao Diego
    as duas melhores versões e os furos que sobraram).
11. Só então brief JSON, storyboard (vídeo) ou render.

## Entrega (sempre neste formato)
```
Brief: dor · pilar · tipo · objetivo · nível · formato/estrutura · retrato dono · momento da linha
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
Parecer dos revisores: história (resumo) · painel (veredito de cada retrato)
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
