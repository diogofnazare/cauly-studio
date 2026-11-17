---
name: edicao-anti-ia
description: Edita um roteiro, copy de carrossel, post ou legenda da Cauly em sete passadas e tira tudo que soa escrito por IA, sem reescrever do zero. Use depois do texto corrido e antes dos revisores, ou quando o Diego disser "está com cara de IA", "está robótico", "aperta esse texto", "revisa essa legenda".
---

# Edição anti-IA

Adaptada em 17/11/2026 da skill pública `copy-editing` e da seção "No AI Tells" da skill `social`
(coreyhaines31/marketingskills, MIT; créditos em `docs/roteiro/CREDITOS.md`). Mudanças: português, exemplos da Cauly,
a passada de "prova" segue nossa regra (número só com fonte, nunca inventar especificidade), e a passada de emoção
respeita os vetos do Diego (sem culpa, sem medo clínico, sem motivacional).

Princípio: **editar não é reescrever.** Mantenha a cena, a palavra-fio e a estrutura que o roteirista escolheu.
Pedido para mexer numa frase = mexa só naquela frase.

## As sete passadas (nesta ordem; depois de cada uma, confira se a anterior não quebrou)
1. **Clareza.** Uma nutri entende de primeira? Pronome com dono claro ("ela" é a nutri ou a paciente?), uma ideia por
   frase, sem termo nosso ("contexto clínico", "fluxo").
2. **Voz.** Soa como gente falando, do começo ao fim? Leia em voz alta. Não começa conversa e termina corporativo.
   Registro de `docs/roteiro/regras.md`, seção 4.
   Tom (16/11): fala com "você", a Cauly é "a gente". Troque todo "a nutri", "ela" (nutricionista), "toda nutri",
   "nutricionistas" por "você"; "a Cauly"/"nós da empresa" por "a gente". Confira que "você" nunca é sujeito de
   esquecer, errar ou não perceber (`regras.md`, seção 4).
3. **E daí?** Cada frase responde "e daí para ela?". Frase que só informa e não move a história ou o custo, sai.
4. **Prova.** Toda afirmação é cena real (`voz-da-nutri.md`) ou tem fonte. Sem prova: suavize ou corte.
   Nunca invente número ou detalhe para parecer preciso; marque `[FALTA: ...]`.
5. **Especificidade.** Troque abstrato por objeto: "informação espalhada" vira "o WhatsApp, o PDF, o formulário".
   Adjetivo fazendo o trabalho do substantivo sai.
6. **Emoção na medida.** A cena carrega a emoção; o adjetivo não ("frustrante", "exaustivo" saem). Irritação com
   retrabalho e cuidado que ninguém vê, sim. Culpa, medo clínico e consolo, não.
7. **Risco zero no gesto.** O fecho pede uma coisa pequena e clara, com a palavra exata, sem prazo, preço ou promessa.

## Checagem de IA (rode em todo texto, depois das passadas)
| Padrão | Exemplo | Conserto |
|---|---|---|
| Revelação por contraste | "Não é falta de organização. É excesso de lugar." | Diga a segunda parte direto, com o motivo: "A informação está em cinco lugares." |
| Lista de negações | "Sem caderno, sem aba, sem esquecer." | Diga o que acontece |
| Frase que se arrasta | "Você abre o plano, revisa tudo, garantindo que nada falte." | Termine na afirmação; o benefício ganha frase própria |
| Pergunta respondida | "O resultado? Um plano incompleto." | Apague a pergunta |
| Revelação com dois-pontos | "O pior: ela nem percebe." | Frase normal |
| Frase pronta | "No mundo de hoje", "a verdade é que", "e tá tudo bem", "imagine se" | Corte e comece pela cena |
| Uma frase por linha o texto todo | Legenda em escadinha | Parágrafos de 1 a 3 frases; quebre onde uma pessoa respira |
| Isca de engajamento | "Concorda?", "Leia de novo", "Pensa nisso" | Termine no ponto ou numa pergunta real |
| Vulnerabilidade fabricada | "Vou ser sincero..." sem história atrás | Corte |
| Travessão | qualquer "—" | Ponto, vírgula ou dois-pontos |
| Palavra de enfeite | jornada, ressignificar, potencializar, transformar, incrível, poderoso, inovador | Troque pelo fato que ela representa |

Limites por peça: uma frase sem verbo e uma lista de três. Mais que isso, reescreva a partir dos fatos.

**Pode ficar:** uma pergunta na voz dela ("Quantas abas você abre antes de um retorno?"); uma lista de três quando são
mesmo três coisas; uma vírgula que traz fato novo.

## Checagens rápidas de palavra
Corte: muito, realmente, extremamente, simplesmente, basicamente, só (quando é enchimento), "que" sobrando,
"coisas". Troque: utilizar → usar; realizar → fazer; implementar → começar; "tomar uma decisão" → decidir.
Voz ativa. Frases de até 15 palavras na fala e de até 8 na tela.

## Ferramentas
- `python engine/tools/copy_lint.py briefs/X.json` (bloco padrão de copy) e
  `python engine/tools/legenda.py checar briefs/X.json` (legenda).

## Entrega
O texto editado primeiro, inteiro. Depois uma lista curta: frase original → frase nova → passada que pegou.
