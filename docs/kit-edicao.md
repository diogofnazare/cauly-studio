# Kit de edição: FFmpeg, Whisper, yt-dlp, HyperFrames e storyboard (11/11/2026)

Pedido do Diego (11/11): ter no projeto HyperFrames para callouts e motion, FFmpeg para cortes, Whisper para legendas,
yt-dlp para baixar e estudar referências, e um **storyboard antes do render** para validar o vídeo antes de gastar o
render completo. Tudo roda no servidor; nada é baixado ou salvo no computador do Diego.

Referência de método: os tutoriais de "editar vídeo com o Claude" (Matheus Gobi e outros) usam o Claude como
orquestrador, a transcrição como linha do tempo (corta-se o texto, não a onda), FFmpeg para os cortes e HyperFrames
para o motion em HTML/GSAP. Aqui o método foi encaixado no pipeline que já existe (templates `reels-*`, `seek(t)`,
`render.py`), sem trocar o motor: o HyperFrames entra como camada de callouts por cima.

## Instalação (uma vez por sessão na nuvem)

```
./setup.sh --edicao          # ou: ./engine/tools/edicao/instalar.sh
```
Instala yt-dlp, sherpa-onnx, librosa; baixa Whisper large-v3-turbo e Parakeet v3 (≈1,1 GB, releases do sherpa-onnx no
GitHub, em `~/tts-models`) e o HyperFrames 0.9.31 + GSAP em `engine/hyperframes/node_modules`.

## O fluxo

```
voz bruta (WhatsApp / ElevenLabs / take)
  → whisper.py        texto + tempo de cada palavra + .srt
  → cortes.py         tira silêncios, vícios e trechos ruins (legenda remapeada junto)
  → whisper.py --para-broll assets/audio/<r>   (voz pronta para o gerador)
  → gerador de brief  (engine/tools/geradores/briefs_b.py ...) com `callouts` do HyperFrames
  → storyboard.py     quadros-chave + fala + tela + motion + som   → Diego valida
  → render.py video   → hf.py aplicar (callouts)   → cortes.py leve (720p)
  → revisao-de-frames → entrega (completa + 720p + legenda)
```
Exemplo completo e testado: `engine/tools/edicao/teste_ponta_a_ponta.sh` (voz bruta de 40 s → Reels de 15,8 s).

## 1. Whisper (legendas e transcrição) · `engine/tools/edicao/whisper.py`

```
python engine/tools/edicao/whisper.py voz.ogg                       # voz.palavras.json, voz.srt, voz.txt
python engine/tools/edicao/whisper.py voz.wav --roteiro roteiro.txt # texto do roteiro, tempo da voz
python engine/tools/edicao/whisper.py voz.wav --para-broll assets/audio/r8   # voz.wav + voz.palavras.json do gerador
```
- Texto: Whisper large-v3-turbo (pt-BR, pontuação e maiúsculas). Tempo por palavra: Parakeet v3 casado com o texto
  (casou 33 de 33 e 93 de 95 palavras nos testes). Sem Parakeet, distribui pela energia da voz.
- Pedaços de até 25 s cortados no silêncio (o Whisper vê 30 s por vez).
- `GLOSSARIO` troca o que o Whisper não conhece ("caule" → Cauly). Acrescente termos lá.
- `.srt`: até 2 linhas de 32 caracteres, quebra na pontuação.

## 2. FFmpeg (cortes) · `engine/tools/edicao/cortes.py`

```
cortes.py silencios voz.ogg voz-limpa.wav [--min 0.35 --respiro 0.12]   # pausas longas fora, respiro de 0,12 s
cortes.py vicios    voz.wav voz-limpa.wav [--lista "ãh,hum,tipo assim"]  # vícios e gagueira ("que que")
cortes.py cortar    take.mp4 saida.mp4 --manter "0.4-3.2,4.1-9.8"        # ou --remover
cortes.py juntar    a.mp4 b.mp4 --out ab.mp4
cortes.py sobrepor  base.mp4 callout.mov --em 3.2 --out final.mp4
cortes.py leve      final.mp4                                            # final-720p.mp4 para o celular
cortes.py info      arquivo
```
- Um passe de FFmpeg por corte, com cruzamento de 10 ms (não estala). Nunca corta dentro de palavra quando existe
  `<entrada>.palavras.json`.
- Todo corte grava `<saida>.cortes.json` (trechos mantidos) e remapeia `palavras.json` e `.srt`: a legenda continua
  presa à voz sem transcrever de novo. Conferido no teste: a voz cortada, transcrita de novo, deu o mesmo texto.

## 3. HyperFrames (callouts e motion em HTML) · `engine/tools/edicao/hf.py`

Template: `templates/hyperframes-callouts/index.html` (HTML + GSAP, variáveis do HyperFrames). Cores e fontes vêm de
`brand/tokens.css` (copiado para `_vendor/` a cada render). Sete tipos:

| tipo | o que faz | campos |
|---|---|---|
| `anel` | círculo à mão se desenha em volta do alvo, rótulo musgo com pop embaixo | x, y, w, h, texto |
| `seta` | rótulo + seta curva desenhada até o alvo | x, y (rótulo), ax, ay (alvo), texto |
| `pilula` | pílula musgo 0 → 110 → 100 %, segunda pílula clara opcional | x, y, texto, sub |
| `contador` | cartão com número que conta e assenta + legenda (número sem fonte → `example`) | x, y, valor, sufixo, texto |
| `traco` | traço musgo que se desenha sob a palavra que conclui | x, y, w, h |
| `titulo` | cartão: rótulo em caixa alta + frase em serifa (`<em>` = musgo) | x, y, w, texto, sub |
| `palavras` | frase em serifa palavra a palavra (stagger 0,09 s); `*palavra` = musgo | x, y, w, texto |

Comuns: `dur` (padrão 2,6 s), `tema` (`claro`/`escuro`). Coordenadas no quadro 1080×1920, dentro da área útil
(y 230 a 1415). Saída `.mov` = ProRes 4444 com alfa; `.webm` = VP9 com alfa.

```
hf.py callout anel --texto "só isso" --x 292 --y 828 --w 196 --h 88 --out out/c.mov
hf.py quadro contador --valor 3 --sufixo " linhas" --texto "no papel" --t 1.6 --out out/c.png   # prévia
hf.py aplicar briefs/reels-broll/X.json out/X-sem-callout.mp4 --out out/X.mp4                  # callouts do brief
hf.py cli -- lint | catalog | beats | audio ...                                                  # CLI do HyperFrames
```
No brief: `"callouts": [{"tipo": "anel", "at": 1.0, "dur": 1.9, "x": 292, "y": 828, "w": 196, "h": 88, "texto": "só isso"}]`.
O render normal sai sem eles; `hf.py aplicar` renderiza cada um (com cache) e sobrepõe num passe só.

Regras: callout é pontual (no máximo um por cena, e não em toda cena); nunca cobre a legenda nem encosta em objeto; o
storyboard mostra onde ele cai antes do render. O catálogo do HyperFrames (`hf.py cli -- catalog`) é inspiração:
um bloco de lá só entra traduzido para a marca, como novo tipo no template.

## 4. yt-dlp (estudar referências) · `engine/tools/edicao/referencia.py`

```
referencia.py baixar URL [--slug nome] [--ate 90]     # → ../cauly-acervo/referencia/videos/<data>-<slug>/
referencia.py estudar ../cauly-acervo/referencia/videos/<pasta>/video.mp4
python engine/tools/acervo.py salvar "referência: <slug>"
```
Baixa no servidor (720p, os primeiros 90 s), direto no acervo, com `info.json` (link, autor) e `LEIA.md`. O estudo
detecta cada troca de plano (FFmpeg scene), tira um quadro por plano, monta `prancha.jpg`, transcreve com Whisper e
escreve `ESTUDO.md` (planos a cada 10 s, plano médio, primeiro corte, palavras por segundo, fala com tempo, e os campos
"o que copiar / o que trocar" para a skill `referencia-para-cauly`). Material de terceiros: só estudo, nada entra
numa peça.

**Rede:** o ambiente da nuvem bloqueia YouTube, Instagram e TikTok (proxy responde 403). Para o yt-dlp funcionar, o
ambiente precisa liberar, em Configurações do projeto → Ambiente → Acesso à rede → Domínios permitidos:
`youtube.com`, `*.youtube.com`, `*.googlevideo.com`, `*.ytimg.com` (YouTube); `instagram.com`, `*.instagram.com`,
`*.cdninstagram.com`, `*.fbcdn.net` (Instagram); `*.tiktok.com`, `*.tiktokcdn.com` (TikTok). A VM do Claude no
computador do Diego não tem rede, e baixar pelo Chrome dele deixaria arquivo no PC: por isso o caminho é liberar os
domínios. Enquanto não libera, `estudar` funciona com qualquer vídeo que já esteja no acervo.

## 5. Storyboard antes do render · `engine/tools/edicao/storyboard.py`

```
python engine/tools/edicao/storyboard.py briefs/reels-broll/X.json --palavras assets/audio/<r>/voz.palavras.json --titulo "Nome"
```
Saída em `out/storyboard/<brief>/`: `storyboard.png` (prancha, um cartão por cena), `index.html` (página com dois
quadros por cena e a legenda do post), `storyboard.json`, `quadros/`. Cada cena mostra **tempo, fala, texto na tela,
motion (transição, fundo, objeto), callouts, som e mídia** (mídia que falta no acervo aparece como FALTA NO ACERVO).

Os quadros saem do próprio template, com o mesmo `seek(t)` do vídeo final, e os callouts do HyperFrames entram por
cima: o que o Diego aprova é o que vai sair. Leva segundos (o render completo leva minutos).

Regra: **Reels novo passa pelo storyboard antes do render completo.** Publicar a pasta como página (Artifact,
`index.html` + `quadros/` + `fonts/`) e anexar o `storyboard.png` no thread; o Diego responde com o número da cena e o
ajuste. Só renderiza depois do ok, salvo quando ele pedir Reels de ponta a ponta sem aprovação (aí o storyboard
serve à revisão interna e vai junto com a entrega).

No teste de 11/11 o storyboard pegou dois erros antes do render: o anel fora da palavra e uma seta com rótulo em cima
do título. Os dois foram corrigidos só no brief.
