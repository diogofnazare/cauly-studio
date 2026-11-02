# Escopo de conteúdo: só as duas dores da prescrição

Decisão do Diego em 02/11/2026. **Vale acima de qualquer guia, pauta ou modelo anterior deste repositório.**
Quando outro documento disser o contrário (dor + tela da plataforma, "Comenta CAULY que a gente te mostra",
banco de dores D1 a D14), vale este.

## 1. Do que a gente fala
Todo conteúdo da Cauly (Reels, carrossel, post estático, post animado) trata de **uma** destas duas dores, e de mais nada:

| # | Dor | Em uma frase que a nutri diz | Onde ela acontece |
|---|---|---|---|
| A | **Sem o contexto clínico da paciente na hora de prescrever** | "Ela me contou tudo na consulta. Na hora do plano, cadê?" | Depois da consulta, com o plano aberto: o que a paciente contou ficou no caderno, no WhatsApp, na memória |
| B | **A prescrição demora demais** | "A consulta acabou faz tempo. O plano dela, não." | O plano que leva a tarde ou a noite: modelo de outra paciente, troca, refaz quantidade, confere, volta |

As duas se puxam (sem contexto, a nutri refaz; refazendo, demora). Uma peça pode tocar na outra numa frase, mas
cada peça tem **uma** dor como dona.

### Cenas que servem (exemplos)
- A: a paciente conta a rotina, a restrição, o que não gosta; depois, o plano aberto e a dúvida ("o problema com o
  leite era intolerância ou ela só não gostava?"); anotação com uma palavra sem contexto; a nutri prescreve com o que
  deu pra lembrar; o retorno em que ela não lembra o que mudou desde a última vez.
- B: o modelo de outra paciente copiado e adaptado; a troca de alimento que obriga a refazer quantidades; conferir na
  tabela; lembrar de uma restrição no fim e refazer o dia; a fila de planos da semana esperando; "o plano já saiu?".

## 2. Do que a gente não fala mais
- **Nada da plataforma:** nenhuma tela da Cauly, demo, recurso, "na Cauly você...", "comenta CAULY que a gente te mostra".
  A Cauly aparece só como logo no fim e como quem assina o convite.
- **Nada de exames** (PDF de exame, valor fora da referência, laboratório) nem de outros temas: agenda, WhatsApp pessoal,
  financeiro, Instagram, paciente que some, trabalho que ninguém vê. Esses briefs antigos ficam como histórico, não como pauta.
- Nada de opinião solta ("o que você achou"), dica técnica de nutrição ou conteúdo de mercado.
- Continuam valendo as regras de sempre: sem emoji, sem exclamação, número só com fonte, concorrente nunca nomeado,
  nunca sugerir que a nutri trabalhe menos, sem marcar hora (relógio), pronome com dono claro, confissão só do cuidado.

## 3. Como toda peça fecha
Duas partes, nesta ordem, curtas:
1. **A pergunta e a intenção:** "Você também tem esse problema? A gente quer resolver isso."
2. **O convite (CTA de direct):** a gente está trabalhando com poucas nutricionistas para testar o que está construindo.
   Versão padrão falada: "A gente está selecionando poucas nutricionistas pra testar o que está construindo. Quer testar?
   Chama a gente no direct." Na tela: "Quer testar? Chama a gente no direct." com a cena `direct` (a mensagem
   "Quero testar" é digitada e enviada para @caulyapp).
- Sem prometer data, preço, vaga em número ou o que o produto faz. O convite é para testar "o que a gente está construindo".
- Legenda repete o convite e fecha com a mesma pergunta. Primeiro comentário: a pergunta da dor.

## 4. Formato dos Reels
- **30 s, 40 s no máximo** (cerca de 75 a 90 palavras faladas).
- Cinco tempos de `docs/reels-retencao.md`, adaptados: gancho que dói (0 a 3 s) → uma paciente com nome, uma cena →
  escada de dois ou três degraus da dor → ferroada (frase curta, com respiro antes) → pergunta + convite.
- Tipo do Reels: **comentar no direct** (o gesto na tela é a mensagem enviada).
- Motion em código conta a história; nada de tela da plataforma. Texto só na área segura (`docs/area-segura.md`).
- Roteiro fechado e fluido (skill `roteiro`, guia de copy 4b): texto corrido primeiro, conectivo em cada passagem.

## 5. Peças feitas neste escopo
| Data | Dor | Peça | Brief |
|---|---|---|---|
| 02/11/2026 | A | Reels "O que ela contou" | `briefs/2026-11-02-d1-o-que-ela-contou-reels.json` |
| 02/11/2026 | B | Reels "Um plano só" | `briefs/2026-11-02-d2-um-plano-so-reels.json` |

## 6. Próximo passo (ainda não começar)
**Programa de indicação:** marketing do programa em que só entra quem é indicado por outra nutricionista. Antes de
produzir, definir com o Diego: quem pode indicar, o que a nutri indicada recebe, o que quem indica recebe, quantas
entram e como se pede a indicação. Só depois disso vira pauta.
