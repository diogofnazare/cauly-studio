# Tese e posicionamento da Cauly

Documento de referência para qualquer peça que fale de **quem a Cauly é**: destaques do Instagram, bio, apresentação
para early adopters, página do programa, conversa de venda. Extraído do planejamento da sprint de 3 a 9/11/2026
(pré-leitura interna do time) e do pedido do Diego em 02/11/2026 ("não um software nem um serviço, e sim uma camada de
inteligência em negócios de nutrição"). **Substitui** o posicionamento antigo "o sistema operacional da nutrição".

Peças de dor do dia a dia (Reels, carrossel) continuam seguindo `docs/escopo-dores.md`. Este documento rege a voz
institucional: o que a Cauly é, por que existe e aonde quer chegar.

## 1. Posicionamento em uma frase

**A Cauly é uma camada de inteligência no dia a dia da nutricionista.**

Não é mais um software para ela aprender, nem um serviço que faz o trabalho por ela. É tecnologia colocada no ponto
certo da rotina que ela já tem, para que ela saiba quem é a paciente na hora em que precisa decidir.

| A Cauly é | A Cauly não é |
|---|---|
| Uma camada de inteligência sobre a rotina que a nutri já tem | Mais um sistema para migrar e aprender do zero |
| Quem conhece a paciente inteira, numa base só | Um lugar a mais para guardar informação |
| Contexto na hora certa, a decisão com a nutri | IA que prescreve ou decide no lugar dela |
| Construída junto com poucas nutricionistas | Produto pronto empurrado para todo mundo |

Frase de bio sugerida: **Uma camada de inteligência no dia a dia da nutricionista.**

## 2. Por que a Cauly existe (o problema)

A paciente conta tudo na consulta: rotina, hábitos, o que não gosta, o que sente, o que mudou. Esse contexto se
espalha (caderno, memória, WhatsApp, exames, o sistema de prescrição) e, na hora de montar o plano, quase nada
dele está na tela. A nutricionista reconstrói a paciente de memória, e é aí que a prescrição perde qualidade e demora.

As duas dores que a Cauly resolve primeiro são as mesmas de `docs/escopo-dores.md`:
- **A.** Sem o contexto clínico da paciente na hora de prescrever.
- **B.** A prescrição demora demais.

## 3. A tese

> "Com o contexto clínico da paciente na tela no momento da prescrição, a nutricionista prescreve com mais qualidade e em menos tempo."

Hipótese em teste desde a sprint de 3/11/2026. Ainda é hipótese: nada de número de tempo economizado ou de qualidade
nas peças até existir medição (regra de número com fonte).

Como a camada funciona, em linguagem de marca:
1. **A Cauly conhece a paciente.** Cada fonte alimenta a mesma paciente, numa base só: o que ela contou na consulta
   (transcrição), o cadastro, as medidas e os planos anteriores. Depois: WhatsApp, exames, formulários.
2. **Na hora da prescrição, a paciente inteira aparece.** Histórico, rotina, hábitos e o que mudou desde a última
   consulta, antes de a nutri prescrever.
3. **A decisão continua com ela.** A Cauly organiza e lembra; quem prescreve é a nutricionista.
4. **Toda interface nova usa a mesma inteligência.** A camada entra onde a nutri já trabalha, sem pedir que ela troque
   de sistema. A plataforma volta integrada a essa mesma base.

## 4. O big dream

**Que nenhuma nutricionista precise prescrever sem conhecer a paciente inteira.**

Tecnologia tão bem colocada na rotina que ela não percebe a ferramenta, só percebe que conhece melhor cada paciente
e que o plano sai com mais cuidado e menos esforço. Começa na prescrição e se estende ao negócio de nutrição inteiro,
sempre como a mesma camada.

## 5. Como a Cauly constrói (o jeito)

- **Um caso de uso por vez.** Hoje: contexto clínico na hora da prescrição. Nada fora disso antes de validar.
- **Com poucas nutricionistas, de perto.** Programa de early adopters: elas usam de verdade, dizem o que muda na
  prescrição e recebem cada versão nova primeiro. Entrada por convite ou indicação.
- **Medindo dependência, não vaidade.** O sinal que importa é ela voltar toda semana sem a gente pedir.

## 6. Regras de uso nas peças

- Falar sempre "camada de inteligência", "conhece a paciente", "na hora da prescrição", "a decisão é sua".
  Evitar "software", "sistema", "plataforma completa", "serviço", "sistema operacional da nutrição".
- Nunca nomear o sistema de prescrição que a nutri usa nem concorrente. Dizer "o sistema que você já usa".
- Nunca vender como pronto o que está em teste: "estamos construindo", "com poucas nutricionistas".
- Nada de nomes de early adopters, metas internas (5, 10, WAU), preço ou freemium em peça pública.
- Continuam valendo: sem emoji, sem exclamação, número só com fonte, nunca sugerir que a nutri trabalhe menos.

## 7. Onde está aplicado

- **Destaque "Cauly" v2 (atual, 02/11/2026):** sem capa, 3 blocos (o que fazemos, por que fazemos, nosso sonho) + convite.
  Stories: `briefs/stories/2026-11-02-destaque-cauly-camada.json`; carrossel igual: `briefs/2026-11-03-camada-de-inteligencia.json`.
  Modelo 1 com o degradê escuro padrão e a série `foto/ia/escuro` do acervo (6 cenas diferentes, low key, luz âmbar).
  Regra do Diego (02/11): fundo escuro com degradê, imagem aesthetic e uma cena diferente por slide, nunca a mesma imagem repetida.
  A série clara `foto/ia/camada` (papel vegetal, `"luz": "natural"`) foi reprovada: clara demais e repetida.
- Versões anteriores (histórico): modelo 1 com fotos de consultório (`briefs/stories/2026-11-02-destaque-cauly-modelo1.json`)
  e só tipografia (`templates/stories-destaque`). O Diego achou as fotos de consultório "muito na cara" e sem conexão.
