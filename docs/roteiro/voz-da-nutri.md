# Voz da nutri: banco de falas e cenas reais

Todo gancho e toda cena de roteiro nascem de uma linha deste banco, citada pelo id (V01, C01...). Sem linha de origem,
o roteiro não segue (`docs/roteiro/regras.md`, seção 7). Quem atualiza: skill `voz-da-nutri`.

Regras do banco:
- Só entra o que uma nutricionista disse ou mostrou. Inferência nossa vai marcada como **(inferência)** e não vira gancho.
- Nunca nome de nutri ou de paciente. Frase de direct só vai **na tela** com autorização da autora; como vocabulário e
  inspiração de cena, pode.
- Origem sempre: call (síntese da Monize, 4 a 13/11, confidencial), direct, comentário público, Threads, Reels de nutri.
- Peso: quantas fontes diferentes repetem a mesma coisa. Uma fala isolada é pista; três fontes são padrão.

Fontes da primeira carga (17/11/2026): dossiê do público (https://claude.ai/artifact/CoesYtNguWQGqHMm4F33oT),
`captacao/crm/kanban/persona.json` (141 conversas do direct, cerca de 400 comentários públicos), síntese das calls.

---

## Cenas (o que aconteceu)
| Id | Cena | Dor | Origem | Peso |
|---|---|---|---|---|
| C01 | A paciente que não volta há um ano marca retorno, e a nutri abre "aba por aba" para lembrar quem ela é | A, C | call (nutri de estética, 11 anos) | alto: a palavra "aba" se repete em várias calls |
| C02 | WhatsApp, PDF de exame, formulário, Word, antropometria, anotações: cada coisa num lugar, e antes da consulta ela vai atrás de cada uma, ou não vai | A | calls (quase todas) | alto |
| C03 | O questionário pré-consulta volta com "não tomo nada" e a medicação aparece no meio da consulta; ela refaz os cálculos ali mesmo | A, B | Reels de nutri com comentários de outras nutris | alto |
| C04 | Já esqueceu uma intolerância na hora de prescrever (culpa no lugar onde a informação estava, nunca nela) | A | call | médio |
| C05 | Escrever a evolução durante a consulta tira a atenção da paciente; ela quer olhar para a paciente em vez de digitar | A | calls (4 nutris) | alto |
| C06 | Testou gravar a consulta e voltou a digitar, porque o texto bruto da conversa não ajuda na consulta seguinte | A | call | médio |
| C07 | O retorno "cai no esquecimento" por três ou quatro meses | C | calls | alto |
| C08 | Já perdeu paciente por atrasar o contato de retorno | C | call | médio |
| C09 | A consulta é a cada dois ou três meses; o que a paciente vive entre elas é o que mais importa | C | call | médio |
| C10 | A paciente "desanima e para" e ninguém percebe a tempo | C | calls | alto |
| C11 | O ChatGPT sugeriu "sardinha no café da manhã": nada errado no cálculo, só que não sabia quem era a paciente | A, B | call | médio |
| C12 | Depois da consulta, ela leva duas a três horas para montar o plano | B | call (nutri com cerca de 10 anos) | baixo: quase ninguém reclamou do tempo |
| C13 | A tarde inteira vai para montar um plano | B | comentário público | baixo |
| C14 | Ela reescreve o que a paciente já contou, a cada consulta | A | direct | médio |
| C15 | As substituições dão trabalho: lista engessada, ajuste automático erra, ela corrige à mão | B | comentários públicos (vários) | médio |
| C16 | Quem atende público específico desiste do software e monta no Canva | B | comentário público | baixo |
| C17 | A paciente chega cheia de contradições e o plano precisa caber em todas | A | Reels de nutri muito visto (outubro) | médio |
| C18 | Ela prepara o retorno de memória, muitas vezes no fim do dia | A | plano de GTM (gatilho da cliente ideal) | médio |
| C19 | A referência de exame que ela usa vale mais que a do laboratório (B12, vitamina D) | A | call | baixo (exames fora do escopo de Reels) |
| C20 | Atende sozinha, de agenda cheia, responde o direct entre um atendimento e outro | contexto | directs | alto |

## Falas literais (como chegaram)
| Id | Fala | Dor | Origem | Na tela? |
|---|---|---|---|---|
| V01 | "bater o olho e lembrar" | A | call | só com autorização |
| V02 | "abrir aba por aba" | A, C | calls | como vocabulário, sim |
| V03 | "cai no esquecimento" | C | call | como vocabulário, sim |
| V04 | "desanimam e param" | C | calls | como vocabulário, sim |
| V05 | "secretária sem ter secretária" | contexto | call | só com autorização |
| V06 | "um WebDiet resumido" | A | call | não (nome de produto de terceiro) |
| V07 | "Tenho que escrever sempre" | A | direct | só com autorização |
| V08 | "que a anamnese por áudio venha" | A | comentário | não, só inspiração |
| V09 | "salvamento automático da anamnese" | A | comentário | não |
| V10 | "IA para fazer os prontuários" | A | comentário | não |
| V11 | "passo a tarde fazendo o plano alimentar" | B | comentário | como vocabulário, sim |
| V12 | "equivalentes nunca atualizam" | B | comentário | não |
| V13 | "lista de substitutos engessada" | B | comentário | não |
| V14 | "Faço individual no Canva porque atendo um público muito seletivo que não cabe em prescrição de software" | B | comentário | não |
| V15 | "otimiza meu tempo" (o elogio mais comum a qualquer ferramenta) | B | comentários | não |
| V16 | "Sem cálculos, a dieta é igual a IA faz" | crença | comentário | não, mas é a crença dela: personalização é orgulho |
| V17 | "Nutrição vai muito além de montar um plano" | crença | comentário | não |
| V18 | "Eu q cuido" | contexto | direct | não |
| V19 | "estava em atendimento hoje" / "só depois de 17:30" | contexto | directs | não |

## O que ela sente
- **Orgulho de personalizar.** Defende contra IA genérica e modelo pronto. Dor que ameaça a personalização dói mais. (V16, V17)
- **Irritação com retrabalho.** Reescrever, refazer cálculo, corrigir substituto. Emoção de alta ativação. (C03, C14, C15)
- **Cuidado que ninguém vê.** Lembra detalhes da paciente e isso não aparece no papel. (feedback do Diego, outubro)
- **Desconfiança de novidade.** Empresa nova, IA genérica, mais um custo. (persona.json, objeções)
- **Medo de parecer despreparada no retorno.** (inferência, confirmar em call)

## Vocabulário
**Ela usa:** anamnese, retorno, equivalentes, substituições, plano, prescrever, atendimento, "minha paciente",
agenda cheia, aba, "o que ela me contou", evolução, questionário.
**Ela nunca usa (palavras nossas):** contexto clínico, fluxo, otimizar processos, produtividade, gestão, demandas,
jornada, solução, ecossistema.

## O que ela não suporta ouvir
Descuido dela (plano atrasado, "fingiu que lembrava", "acho que ela disse"); "trabalhe menos", "descanse";
paciente caricata; relógio na cena; IA que pensa por ela.

## Buracos (o que ainda não sabemos)
- Em que momento do dia ela monta o plano de verdade.
- Onde fica, fisicamente, o que a paciente contou (caderno, notas do celular, campo do software, memória).
- A última vez que uma informação chegou tarde, contada inteira.
- Perguntas para as próximas calls (estilo The Mom Test, caso passado e específico):
  "Me conta a última vez que uma paciente te contou algo que mudou o plano depois que ele já estava pronto."
  "O que a sua próxima paciente te contou na consulta passada? Onde isso está agora? Me mostra."
  "Qual foi a última paciente que sumiu? Quando você percebeu?"
  "Na véspera de um retorno, onde você procura o que a paciente contou? Achou tudo da última vez?" (teste de 17/11)
  "Onde fica a sua anamnese: no sistema, no caderno, nos dois?"

## Entradas novas
Formato: `| Cnn ou Vnn | cena ou fala | dor | origem e data | peso |`. A frente de captação e a de engajamento trazem
as melhores falas da semana toda segunda (skill `voz-da-nutri`, modo Coleta semanal).
