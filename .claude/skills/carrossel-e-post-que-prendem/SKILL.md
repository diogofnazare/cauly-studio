---
name: carrossel-e-post-que-prendem
description: Escolhe a estrutura e escreve slide a slide o carrossel (modelos 1, 2 e 6) ou o post estático da Cauly para prender até o último slide e terminar num gesto (salvar, enviar, comentar, direct). Use para "roteiro de carrossel", "copy dos slides", "texto do post", "capa do carrossel", ou quando a skill roteiro cair em carrossel ou estático. A parte visual e o render continuam nas skills carrossel e post-estatico.
---

# Carrossel e post que prendem

Adaptada em 17/11/2026 da skill pública `social` e da sua referência de estruturas de carrossel
(coreyhaines31/marketingskills, MIT; créditos em `docs/roteiro/CREDITOS.md`). Mudanças: português; as cinco estruturas
originais viraram quatro, encaixadas nos modelos 1, 2 e 6 que o Diego mantém (12/11); a estrutura "desabafo assinado"
saiu (tom de briga não é nosso) e a "demonstração de produto" ficou só para o pilar produto.

Leia antes: `docs/roteiro/regras.md`, `docs/roteiro/metodo.md` (seções 3 a 5), skill `ganchos` (a capa é o gancho),
`docs/carrossel-modelos.md` (regras visuais de cada modelo).

## Regras que valem para todo carrossel
1. **O slide 1 é a capa e compete sozinho no feed.** Escreva para funcionar mesmo que ninguém deslize. Capa nova
   (Diego, 12/11): só tipografia, estilo papel ou noite, destaque sublinhado (`docs/padrao-uau.md`, seção 7).
1b. **Capa = gancho de no máximo 3 linhas** (Diego, 17/11/2026, 21h19: "ganchos muito grandes não prendem"). Até 12 palavras, uma ideia, sem explicar a história; o resto fica para os slides. O template marca em vermelho a capa com mais de 3 linhas e o `copy_lint.py` acusa linhas e palavras.
2. **Uma ideia por slide.** Se um slide pede duas frases de explicação, vire dois slides.
3. **A última frase de um slide pede o próximo.** Conectivo, pergunta aberta ou frase pela metade.
4. **Número prometido na capa é número entregue.** "Três perguntas" são três. Nunca encher para dar número maior.
5. **Mesmo modelo visual do primeiro ao último slide.** Variações só de `docs/carrossel-variacoes.md`, no máximo duas.
6. **Um gesto só no último slide**, igual ao da legenda.
7. **A legenda é outro gancho**, não repete a capa: cena com outras palavras, a palavra de busca na primeira linha.

## Antes da estrutura: o gesto
Escolha o gesto pelo tipo de peça (`docs/roteiro/regras.md`, seção 6.0) e escreva a capa e o último slide juntos,
como a mesma pergunta ou a mesma palavra. Só depois escreva o meio, um slide por passo até o gesto. Espelho de dor
fecha com comentário (número, sim, palavra dela) ou direct, nunca com envio.

## Escolha a estrutura
| O conteúdo é... | Estrutura | Modelo |
|---|---|---|
| Uma cena de dor andando no tempo (A ou C) | A. Espelho em cena | 1 (ou 2 em pares) |
| Uma conversa entre nutri e paciente | B. Legenda de filme | 2 |
| Uma coisa útil com itens (perguntas, gestos, mensagens) | C. Lista com nome | 1 ou 6 |
| Uma crença comum da profissão que não se sustenta | D. Crença desafiada | 1 ou 6 |
| Uma funcionalidade (só pilar produto) | E. Mostrando funcionar | 6 com telas reais |

### A. Espelho em cena (6 a 8 slides)
| Slide | Função | Exemplo (cena C01) |
|---|---|---|
| 1 | Gancho: a cena no instante em que começa | "A paciente que não aparecia há um ano marcou retorno." |
| 2 a 4 | A cena anda, um momento por slide, sempre o que você faz e vê | "Você abre o WhatsApp. Depois o PDF do exame." → "Depois o formulário. Depois a anotação da primeira consulta." |
| 5 | O custo, na paciente ou no cuidado | "A paciente chega em dez minutos. A história dela ainda está em quatro abas." |
| 6 | A virada: nomear | "Você conhece a consulta antes da consulta." |
| 7 | Gesto: devolve a pergunta da capa | "Quantas abas você abre antes de um retorno? Comenta o número." |
Falha comum: slides que listam dores diferentes em vez de andar a mesma cena.

### B. Legenda de filme (modelo 2)
Só a nutri fala em amarelo; a fala da paciente entre aspas, em branco. Até 12 palavras por legenda. Quem fala fica
claro sem rótulo. A última fala de um slide pede a resposta do próximo. Detalhe: `docs/guia-de-copy.md`, seção 8.

### C. Lista com nome (6 a 8 slides)
| Slide | Função |
|---|---|
| 1 | Promessa com número exato e nome: "As três perguntas que fazem o remédio aparecer antes do plano" |
| 2 | Por que importa, em uma cena (C03) |
| 3 a N-1 | Um item por slide, com nome curto e a frase exata para usar |
| N-1 | A frase que amarra os itens |
| N | Salvar ou comentar com motivo ("Comenta RETORNO que a gente manda as três num arquivo") |
O conteúdo técnico dos itens vem de nutri real ou de fonte, nunca inventado por nós. Sem isso, pendência para o Diego.
Falha comum: itens que dizem a mesma coisa com palavras diferentes. Funda e encurte.

### D. Crença desafiada (6 a 7 slides)
| Slide | Função |
|---|---|
| 1 | A crença como ela é dita: "Gravar a consulta resolve." |
| 2 a 4 | O que acontece de verdade, com detalhe (C06: gravou, leu, voltou a digitar) |
| 5 | O lado justo: o que a crença acerta ("Gravar guarda tudo. O texto bruto é que não volta para o plano.") |
| 6 | A virada |
| 7 | Gesto |
O slide justo é o que impede a peça de soar como ataque. Nunca nomear ferramenta ou concorrente.

### E. Mostrando funcionar (pilar produto)
Resultado primeiro, depois a dor que ele troca, depois o mapa ("três passos"), um passo por slide com tela real
recortada no gesto, e o resultado final. Só com telas fiéis (`docs/telas-da-plataforma.md`) e ok do Diego.

## Post estático
Uma tela. A frase principal junta o gancho e a virada (até 12 palavras); um apoio opcional dá o custo. A legenda
(densidade `enxuta`) carrega a cena, o custo e o gesto. Exemplo (C07):
"O retorno era em quarenta dias. Caiu no esquecimento." · apoio: "Ninguém percebeu quando ela desanimou."

## Checklist de entrega
- [ ] O slide 1 pararia o dedo sem nenhum slide atrás?
- [ ] Uma ideia por slide; cada slide sobrevive sozinho; o último de cada um puxa o próximo
- [ ] Número da capa entregue exatamente
- [ ] Toda cena e todo item têm origem (`voz-da-nutri.md` ou fonte)
- [ ] Um gesto só, igual na arte e na legenda
- [ ] Legenda escrita como gancho próprio, com palavra de busca
- [ ] Passou na skill `edicao-anti-ia` e nos revisores

## Como medir
Carrossel se mede por salvamentos, envios e por quantos chegam ao fim; curtida diz pouco. Quando vai mal, quase sempre
é o slide 1 (não parou o dedo) ou a estrutura errada para o conteúdo, raramente o miolo. Registrar em
`docs/roteiro/ganchos.md`, seção Testados.
