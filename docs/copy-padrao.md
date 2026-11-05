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
| Convite | O direct | Fixo | "A gente está selecionando poucas nutricionistas pra testar o que estamos construindo. Quer testar? Chama a gente no direct." (na tela: "para testar o que estamos construindo.") |

- A paciente tem nome (Bianca, Marina) e aparece uma vez por nome.
- Frases completas, conectivo em cada passagem ("só que", "e", "aí", "no fim").
- Nunca: plataforma, sistema, app, ferramenta, tela, recurso, IA, exame, "na Cauly", hora de relógio, emoji, exclamação.

## 2. O texto na tela (bloco padrão)
A tela não repete a fala inteira: mostra a ideia da frase em um **bloco**, sempre no mesmo lugar.

```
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
6. **Sem rótulo no topo** (Diego, 02/11: o traço com rótulo em caixa alta deixa cara de vídeo feito por IA).
7. **Sem letra cursiva** (Caveat): fica feia no vídeo. Falas da paciente em serifa entre aspas; nomes e itens na sans.

## 2b. Cada frase vira figura (Diego, 02/11/2026)
O texto não conta a história sozinho: **toda frase falada ganha uma figura que se move** (`templates/reels-quadro/figuras.js`,
objeto `palco` no brief). Exemplo dado pelo Diego: "leite" → caixa de leite; "faz mal" → a paciente enjoada; "era o leite?"
→ a nutri em dúvida. Pessoas têm expressões (`fala`, `enjoo`, `nojo`, `duvida`, `cansada`, `tchau`, `sorri`) e objetos
entram (`pop`, `cai`, `esq`, `dir`, `sobe`, `zoom`), se movem (`mov`), são riscados (`risca`), circulados (`circ`),
tremem (`tremer`) e saem (`sai`). Figura nova vai para `figuras.js` com cores só de `brand/tokens.css` (`--ilu-*`).

### Posição, destaques e passagens (Diego, 02/11, 22:26: "mais PRO")
- **Nada fora da área do Reels nem encavalado:** figura não entra no topo (y < 220), na base (y > 1420), na coluna de
  botões (x > 940 e y > 940) nem nas margens; não encosta em texto; duas figuras não se cobrem, salvo sobreposição de
  propósito marcada com `"sobre": true`. Confira com `python engine/tools/layout_q.py briefs/X.json`.
- **Destaques:** marca-texto é um bloco verde-musgo arredondado que corre da esquerda e deixa a palavra branca; círculo é
  anel redondo que entra com mola e solta uma onda; o X é quadrado e de traço fino. Nada de traço tremido.
- **Cortes no lugar** (`"cortes": true`): a câmera não anda pela folha; texto e figuras saem juntos, rápido, e a cena nova
  já entra enquanto a antiga sai. Figura que continua (mesmo `id` na batida seguinte) fica e só desliza. O gerador faz
  isso sozinho (`costura` em `briefs_q.py`). A grade fica parada (sem moiré).

## 2c. Som
Cada entrada de figura tem som (efeitos Kenney CC0 do acervo, `audio/sfx/kenney`): folha caindo = livro pousando, porta =
porta fechando, risco = rabisco, dúvida = som de pergunta, soco de câmera = impacto suave, passagem = whoosh + tecido.
Trilha lofi leve CC0 (acervo `musica/cc0-aeris`), a -17 dB da voz, volta rápido nas pausas (`--music-db -17 --release 500`). As trilhas cinematográficas antigas não combinam com este modelo (Diego, 02/11). O gerador `briefs_q.py` mapeia tudo.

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
python engine/tools/layout_q.py briefs/X.json       # figuras: zonas do Reels, texto e encavalamento
```
Erros: linha longa, bloco com mais de 3 linhas, marca-texto ausente ou duplicado, pontuação final,
palavra proibida, emoji, exclamação, hora de relógio, fecho fora do padrão na legenda.
