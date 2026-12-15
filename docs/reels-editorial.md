# Reels editorial (direção premium)

Decisão de 02/11/2026, 22:56. Diego: "a edição que a gente tá fazendo é muito infantil. Quero algo mais clean, mais
profissional, com um motion mais bem integrado que de fato toque no problema. Conteúdo premium."
Substitui o modelo quadro (`templates/reels-quadro`, bonecos e ícones) nos Reels das duas dores. A copy segue
`docs/copy-padrao.md` e o escopo `docs/escopo-dores.md`.

## O que muda
- **Nada de boneco, ícone ou desenho.** A cena é imagem real (b-roll do acervo) ou fundo noite com tipografia.
- **Uma cor só:** toda imagem passa pelo mesmo tratamento (quente, escuro, dessaturado, grão de filme). Nada de imagem
  crua. Imagem com texto estrangeiro ou detalhe que distrai entra desfocada (`desfoca`).
- **Motion dentro da cena**, ligado à dor e não enfeite:
  - `falas`: o que a paciente contou aparece em serifa sobre a consulta e some desfocando; na ferroada volta com letras
    faltando (`apaga`), a memória falhando.
  - `paineis`: a tela se divide no ritmo da fala (caderno, WhatsApp, memória).
  - `duvida`: a fala da paciente e duas respostas que alternam o foco, com uma barra que marca a resposta da vez.
  - `doc`: a folha impressa do plano (papel, não tela): nome de outra paciente riscado, refeição trocada, quantidades
    refeitas, faixa que confere linha a linha, café da manhã riscado, dia inteiro reescrito.
  - `fila`: a paciente pronta e as outras da semana esperando.
  - `selecao` e `direct`: doze círculos, três escolhidos; a mensagem "Quero testar" enviada.
- **Texto** no lugar de sempre (x 96, y 300), branco; destaque é bloco verde claro com letra escura.
- **Corte seco** com empurrão curto; fundidos só no fecho. Sem câmera passeando.
- **Som discreto:** tecido e whoosh baixos nos cortes, papel na folha, tique na dúvida. Trilha ambiente CC0
  (acervo `musica/cc0-aeris`: quiet-room, old-photos-outlands) a -19 dB da voz.

## Comandos
```
python engine/tools/geradores/briefs_e.py d1 d2
bash engine/tools/geradores/refazer_e.sh d1 d2      # briefs, sfx, trilha, render e 720p em out/e/
python engine/render.py sheet templates/reels-editorial --data briefs/X.json --out out/X-sheet.png --every 1
python engine/tools/area_segura.py briefs/X.json --template templates/reels-editorial
```

## Meio termo (Diego, 02/11, 23:46)
"Ainda sinto falta de um motion que faz a conexão entre os vídeos, que faz animações de partes dos textos." Mantida a
imagem real; voltou a energia do modelo quadro:
- **Passagens que ligam as cenas** (`tr`, escolhidas por `liga()` em `briefs_e.py`): `marca` (o destaque do bloco que
  termina cresce até cobrir a tela e se abre para a cena nova), `empurra` (a cena nova empurra a antiga, com rastro) e
  `linha` (uma linha clara sobe revelando a cena nova). Alternadas, nunca a mesma três vezes seguidas.
- **Texto com mais vida:** a linha forte de cada bloco entra de um jeito (`a`: zoom, letra, desliza, sobe); o destaque
  dá um soco quando termina de pintar; `risca` corta uma linha quando a voz desmente ("que fechou.").
- **Soco na imagem** nas palavras com destaque (`punch`), com impacto baixo no som.
