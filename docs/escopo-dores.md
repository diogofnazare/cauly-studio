# Escopo de conteúdo: as três dores da nutri

> **14/11/2026 (Diego):** as calls de 4 a 13/11 (síntese da Monize, 25 nutris) mostraram que a dor mais citada é a
> paciente que some entre uma consulta e outra. Ela entra como **terceira dor (C)**. As dores A e B continuam.
> Cenas e frases reais das calls: dossiê https://claude.ai/artifact/CoesYtNguWQGqHMm4F33oT (nunca nomear nutri ou paciente).

Decisão do Diego em 02/11/2026. **Vale acima de qualquer guia, pauta ou modelo anterior deste repositório.**
Quando outro documento disser o contrário (dor + tela da plataforma, "Comenta CAULY que a gente te mostra",
banco de dores D1 a D14), vale este.

## 1. Do que a gente fala
Todo conteúdo da Cauly (Reels, carrossel, post estático, post animado) trata de **uma** destas três dores, e de mais nada:

| # | Dor | Em uma frase que a nutri diz | Onde ela acontece |
|---|---|---|---|
| A | **Sem o contexto clínico da paciente na hora de prescrever** | "Ela me contou tudo na consulta. Na hora do plano, cadê?" | Depois da consulta, com o plano aberto: o que a paciente contou ficou no caderno, no WhatsApp, na memória |
| B | **A prescrição demora demais** | "A consulta acabou faz tempo. O plano dela, não." | O plano que leva a tarde ou a noite: modelo de outra paciente, troca, refaz quantidade, confere, volta |
| C | **A paciente some entre uma consulta e outra** (14/11) | "Ela ia voltar em 40 dias. Já faz quatro meses." | O retorno que "cai no esquecimento", o plano de meses que não renova, a paciente que "desanima e para" e ninguém percebe a tempo |

As três se puxam (sem contexto, a nutri refaz; refazendo, demora; entre consultas, o que a paciente vive não chega a ela e o retorno se perde). Uma peça pode tocar na outra numa frase, mas
cada peça tem **uma** dor como dona.

### Cenas que servem (exemplos)
- A: a paciente conta a rotina, a restrição, o que não gosta; depois, o plano aberto e a dúvida ("o problema com o
  leite era intolerância ou ela só não gostava?"); anotação com uma palavra sem contexto; a nutri prescreve com o que
  deu pra lembrar; o retorno em que ela não lembra o que mudou desde a última vez.
- B: o modelo de outra paciente copiado e adaptado; a troca de alimento que obriga a refazer quantidades; conferir na
  tabela; lembrar de uma restrição no fim e refazer o dia; a fila de planos da semana esperando; "o plano já saiu?".
  Pelas calls, B dói mais em caso complexo e em quem está começando; muitas nutris montam rápido.
- C: o retorno que era para daqui a 40 ou 60 dias e ninguém lembrou; a paciente que volta depois de um ano e a nutri
  abre aba por aba para lembrar quem ela é; a conversa parada no WhatsApp; o plano de seis meses que acabou sem renovar.
  Nunca culpar a nutri (descuido) nem a paciente (preguiça): o vilão é o caminho entre uma consulta e outra.

## 2. Do que a gente não fala mais
- **Nada da plataforma:** nenhuma tela da Cauly, demo, recurso, "na Cauly você...", "comenta CAULY que a gente te mostra".
  A Cauly aparece só como logo no fim e como quem assina o convite.
- **Nada de exames** (PDF de exame, valor fora da referência, laboratório) nem de outros temas: agenda, WhatsApp pessoal,
  financeiro, Instagram, trabalho que ninguém vê (paciente que some virou a dor C em 14/11). Esses briefs antigos ficam como histórico, não como pauta.
- Nada de opinião solta ("o que você achou"), dica técnica de nutrição ou conteúdo de mercado.
- Continuam valendo as regras de sempre: sem emoji, sem exclamação, número só com fonte, concorrente nunca nomeado,
  nunca sugerir que a nutri trabalhe menos, sem marcar hora (relógio), pronome com dono claro, confissão só do cuidado.

## 3. Como toda peça fecha
Duas partes, nesta ordem, curtas:
1. **A pergunta e a intenção:** "Você também tem esse problema? A gente quer resolver isso."
2. **O convite (CTA de direct):** a gente está trabalhando com poucas nutricionistas para testar o que estamos construindo.
   Versão padrão falada: "A gente está selecionando poucas nutricionistas pra testar o que estamos construindo. Quer testar?
   Chama a gente no direct." Na tela: "Quer testar? Chama a gente no direct." com a cena `direct` (a mensagem
   "Quero testar" é digitada e enviada para @caulyapp).
- Sem prometer data, preço, vaga em número ou o que o produto faz. O convite é para testar "o que estamos construindo".
- Legenda repete o convite e fecha com a mesma pergunta. Primeiro comentário: a pergunta da dor.

## 4. Formato dos Reels
- **30 s, 40 s no máximo** (cerca de 75 a 90 palavras faladas).
- Cinco tempos de `docs/reels-retencao.md`, adaptados: gancho que dói (0 a 3 s) → uma paciente com nome, uma cena →
  escada de dois ou três degraus da dor → ferroada (frase curta, com respiro antes) → pergunta + convite.
- Tipo do Reels: **comentar no direct** (o gesto na tela é a mensagem enviada).
- Motion em código conta a história; nada de tela da plataforma. Texto só na área segura (`docs/area-segura.md`).
- Roteiro fechado e fluido (skill `roteiro`, guia de copy 4b): texto corrido primeiro, conectivo em cada passagem.

Edição: a partir de 02/11 a variação em teste é `templates/reels-quadro` (folha branca quadriculada, câmera andando
pela folha, papel, caneta e marca-texto). Copy na tela: `docs/copy-padrao.md`. As cenas `form`, `metade`, `teclas`,
`repete` e os cards `plano` do reels-dinamico lembram a plataforma antiga e não entram mais.

## 4b. Topo de funil
Os Reels deste escopo são para quem ainda não conhece a Cauly. Por isso:
- O gancho fala da nutri e da paciente, nunca da marca. Quem vê precisa se reconhecer em 3 segundos.
- O meio é só a cena da dor, concreta, com uma paciente com nome. Nenhuma solução, nenhum "existe um jeito".
- A virada nomeia a dor numa frase curta. O fecho pergunta e convida; a única ação pedida é o direct.
- Cada Reels tem uma das duas dores como dona; os próximos alternam A e B, sem repetir a mesma cena.

## 4c. Pauta (próximos Reels, alternando as dores)
| # | Dor | Gancho falado | Cena |
|---|---|---|---|
| d3 | A | "Era a terceira consulta dela, e você não lembrava o que tinha mudado desde a segunda." | Retorno: ficha antiga, nota solta, a nutri relendo tudo antes de prescrever |
| d4 | B | "Ela pediu pra trocar o arroz. E a troca levou mais tempo que a consulta." | Uma substituição que obriga a refazer quantidades e conferir de novo |
| d5 | A | "Ela falou do remédio que toma. Só não lembro se era antes ou depois do café." | Detalhe clínico solto (medicação, horário de treino) que muda a prescrição |
| d6 | B | "Cada plano começa do zero, mesmo quando a paciente parece com outra." | O modelo copiado que precisa ser desmontado inteiro |
| d7 | A | "No áudio do WhatsApp ela explicou tudo. Agora acha o áudio." | A informação que chegou depois da consulta e se perdeu na conversa |
| d8 | B | "Ela saiu da consulta animada. O plano chegou dias depois." | A espera da paciente enquanto o plano não fecha |

## 5. Peças feitas neste escopo
| Data | Dor | Peça | Brief |
|---|---|---|---|
| 02/11/2026 | A | Reels "O que ela contou" | `briefs/2026-11-02-d1-o-que-ela-contou-reels.json` |
| 02/11/2026 | B | Reels "Um plano só" | `briefs/2026-11-02-d2-um-plano-so-reels.json` |
| 02/11/2026 | A | Reels "O que ela contou", variação quadro | `briefs/2026-11-02-d1-o-que-ela-contou-quadro-reels.json` |
| 02/11/2026 | B | Reels "Um plano só", variação quadro | `briefs/2026-11-02-d2-um-plano-so-quadro-reels.json` |
| 02/11/2026 | A | Reels "O que ela contou", editorial (meio termo, atual) | `briefs/2026-11-02-d1-o-que-ela-contou-editorial-reels.json` |
| 02/11/2026 | B | Reels "Um plano só", editorial (meio termo, atual) | `briefs/2026-11-02-d2-um-plano-so-editorial-reels.json` |

## 6. Próximo passo (ainda não começar)
**Programa de indicação:** marketing do programa em que só entra quem é indicado por outra nutricionista. Antes de
produzir, definir com o Diego: quem pode indicar, o que a nutri indicada recebe, o que quem indica recebe, quantas
entram e como se pede a indicação. Só depois disso vira pauta.
