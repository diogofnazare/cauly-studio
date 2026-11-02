# Padrão de copy (falada e na tela)

Decisão de 02/11/2026, junto com o escopo das duas dores (`docs/escopo-dores.md`). O Diego pediu copy padronizada e
"bem identada": a mesma estrutura em toda peça, aplicada sempre do mesmo jeito. `engine/tools/copy_lint.py` confere
tudo o que dá para conferir por código; o resto é revisão.

## 1. A copy falada (roteiro)
Sempre esta sequência, 30 s (40 no máximo), cerca de 75 a 90 palavras:

| Tempo | O que é | Forma | Exemplo (d1) |
|---|---|---|---|
| Gancho (0 a 3 s) | A cena dói na primeira frase | Frase curta, a nutri e a paciente, sem marca | "A paciente te contou tudo na consulta." |
| Contexto | Onde a dor acontece | Uma ou duas frases ligadas por conectivo | "Só que você não prescreve na consulta. Prescreve depois, com o plano aberto," |
| Escada | Dois ou três degraus concretos | Lista falada com vírgulas | "no caderno, no WhatsApp, na sua memória." |
| Ferroada | A dor nomeada | Frase curta, com respiro de 0,6 s antes | "No fim, você prescreve com o que deu pra lembrar." |
| Fecho | Pergunta e intenção | Fixo | "Você também tem esse problema? A gente quer resolver isso." |
| Convite | O direct | Fixo | "A gente está selecionando poucas nutricionistas pra testar o que está construindo. Quer testar? Chama a gente no direct." |

- A paciente tem nome (Bianca, Marina) e aparece uma vez por nome.
- Frases completas, conectivo em cada passagem ("só que", "e", "aí", "no fim").
- Nunca: plataforma, sistema, app, ferramenta, tela, recurso, IA, exame, "na Cauly", hora de relógio, emoji, exclamação.

## 2. O texto na tela (bloco padrão)
A tela não repete a fala inteira: mostra a ideia da frase em um **bloco**, sempre no mesmo lugar.

```
— RÓTULO (opcional)          y 292, 30 px, caixa alta, cinza, traço musgo antes
Linha de apoio               y 352, média: 66 px, até 26 caracteres
Linha forte                  grande: 108 px, até 16 caracteres
com ==marca-texto.==          um marca-texto por bloco, na palavra que dói
```

Regras:
1. **Recuo único:** todo texto começa em x 96. Nada centralizado, nada em diagonal. Fecho (pergunta) desce o bloco para
   y 760 (`meio`), mesmo recuo.
2. **No máximo 3 linhas por bloco.** Em geral, média primeiro (contexto) e grande depois (a dor). Exceções: lista curta
   de verbos ("Troca. Refaz. Confere.") e o convite ("Quer testar?" grande, "Chama a gente no direct." média).
3. **Um marca-texto por bloco** (`==...==`), na palavra que carrega a dor. Nunca em artigo, nunca a linha inteira de apoio.
4. **Pontuação:** o bloco termina com ponto ou interrogação, na última linha. Sem reticências, sem exclamação.
5. **Mesma palavra que a voz:** o texto usa as palavras faladas (pode cortar, não pode trocar o sentido).
   Cada linha entra no instante em que a voz diz a palavra.
6. **Rótulo** é lugar ou momento ("1ª consulta · Bianca", "Depois da consulta", "A dúvida", "Convite"), nunca frase.
7. **Anotação à mão** (Caveat) é só o que a nutri escreveria no papel: nomes, alimentos, "leite?", "fechou".
   Nunca texto de interface (botão, campo, aba, status).

## 3. O que não aparece em cena
O Diego vetou em 02/11 tudo que lembra a plataforma antiga. Na variação quadro (`templates/reels-quadro`) só existem
papel, caneta, marca-texto e traço:
- Proibido: campo de formulário, barra de app, card com cabeçalho de sistema, cursor de digitação, teclado de atalho,
  selo "pronto" de software, contador, aviso vermelho, tela de celular com interface.
- Permitido: folha de plano escrita à mão, risco e reescrita, círculo de caneta, rabisco, pilha de folhas, balão de fala,
  caderno, celular e nuvem em traço (só o contorno), bilhete que vira avião de papel no convite.

## 4. Conferência
```
python engine/tools/copy_lint.py briefs/X.json      # texto na tela (blocos) e legenda
```
Erros: linha longa, bloco com mais de 3 linhas, marca-texto ausente ou duplicado, pontuação final,
palavra proibida, emoji, exclamação, hora de relógio, fecho fora do padrão na legenda.
