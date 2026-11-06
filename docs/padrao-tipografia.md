# Padrão visual a partir de 06/11/2026 (referência do Diego)

Referência: o Reels "Você cuida do paciente." do @caulyapp (instagram.com/reel/Dc1E9MYRyAH/). Nas palavras do
Diego: cores claras, fundo muito claro, mensagem clara, edição muito boa, vídeo muito lean.

## Reels (`templates/reels-tipografia`, brief por `engine/tools/geradores/briefs_t.py`)
- Uma ideia por tela, centrada, em DM Serif grande; frase com ponto final.
- Corte seco no tempo da voz: cada tela entra na primeira palavra dela (palavras.py). Entrada de 3 a 4 quadros, sem transição.
- Fundo de papel muito claro (radial `--surface` no centro, `--paper` nas bordas) com grão leve.
  Escuro (`--night`) só numa batida: a virada da história.
- Musgo só na palavra que conclui, com um traço que se desenha embaixo. Uma ou duas por vídeo.
- No fim as linhas acumulam ("Quer testar? / Chama a gente / no direct.") e a logo entra embaixo.
- Interação na própria tipografia: A/B em musgo (r1), número grande que conta (r2).
- Sem foto, ícone, celular, folha ou tela de sistema. Trilha calma de fonte livre, nunca o áudio da referência.
- Texto até 780 px de largura e entre y 260 e 1220 (área segura conferida com area_segura.py).

## Capas (`templates/capa-podcast`)
Mesmo papel e serifa; rótulo pequeno da série em cima, a frase no meio, logo pequena embaixo, tudo dentro do
recorte da grade (y 240 a 1680).

## Reels de história (`templates/reels-historia`, `briefs_h.py`, `refazer_h.sh`) — Diego, 06/11 00:54
A referência vale pelas cores, fontes e fundos. Reels que conta história precisa de motion: gancho visual no
primeiro segundo, objetos que se mexem e transições bem feitas. Não basta só texto na tela.
- Cenas: `folha` (plano que se escreve, risca, destaca linha, dúvida "?", nota com anel, números que contam e se
  ligam), `conversa` (falas da paciente; desfaz em borrão e a palavra-chave voa até a folha), `cartas` (A/B que
  alternam no respiro), `direct` (cartão musgo, "Quero testar" digitado e enviado), `texto`.
- Transições: `corte`, `empurra`, `zoom`, `afasta`, `mascara` (círculo; usada para o escuro da virada), `sobe`.
- Gancho: câmera sai de perto da linha da dor, inclinada, e abre a folha em 1,5 s, com som.
- Texto em cena com objeto fica no topo (até 96 px); texto puro fica no centro.
