# WhatsApp fiel nos vídeos

Regra do Diego (28/10/2026): quando a peça fala de WhatsApp (áudio, foto, figurinha, PDF, mensagem), a cena é a
**réplica fiel do app num celular realista**, sempre com o mesmo componente. Nada de balão genérico.

- Código: `templates/_shared/whatsapp.js` + `templates/_shared/whatsapp.css`.
- Cores: tokens `--wa-*` em `brand/tokens.css`.
- Fonte da UI: Inter (`--wa-font`, OFL), usada só dentro da tela do celular.
- O componente segue o Android, tema claro, porque é o aparelho da maioria das nutris no Brasil. Não usa a logo do WhatsApp nem o som do app; o aviso de mensagem é o som `notif` de `engine/tools/sfx.py`.
- Tudo é função de `t`, como o resto do estúdio.

## Como usar em um template

```html
<link rel="stylesheet" href="../_shared/whatsapp.css">
<script src="../../engine/runtime.js"></script>
<script src="../_shared/whatsapp.js"></script>
```

```js
const ph = WA.phone(parentEl, { x, y, w: 700, tela: "chat", ...opções });
// no seek(t):
ph.update(t);   // ph.el é o celular inteiro: anime posição, escala ou zoom nele
```

No `reels-dinamico` já existem duas cenas prontas:

- `zap2`: o celular com qualquer tela. Parâmetros:
  - `wa`: as opções do `WA.phone`.
  - `w` e `y`: tamanho e posição.
  - `cont: true`: continua do segmento anterior, sem entrada.
  - `zoom: [t0, t1, escala, foco_y]`: aproxima a câmera de um ponto da tela.
- `zaphook`: o gancho. Aceita `wa.tela: "bloqueio"` para abrir com as notificações chegando na tela bloqueada; sem `tgo`, o celular fica parado. Uma frase com uma palavra grifada em verde musgo (`<span class="mark">`) fica em cima e a lista de conversas embaixo. As conversas chegam uma a uma, e o toque numa delas leva o celular para a posição da conversa (`tgo`).

Use `"caps": false` nos segmentos de celular. Quem conta a história é a própria conversa, uma camada de texto por vez.

## Telas e campos

| Tela | Campos |
|---|---|
| todas | `hora: "10:42"` ou `false` (esconde a hora da barra de status) · `bateria` |
| `chat` | `contato: { nome, status }` · `data: "Hoje"` (selo no topo) · `msgs: [...]` · `digitando: [t0, t1]` (o status vira "digitando…") · `busca: { t0, t1, alvo }` (rola a conversa para cima até a mensagem `alvo`, como quem procura) |
| `lista` | `conversas: [{ nome, prev, ic: "foto" \| "audio" \| "doc", hora, n, at }]` (sem `at` = já estava lá, na ordem dada; com `at` = chega no topo com o selo de não lidas) · `toque: [t, índice]` |
| `story` | `story: { nome, foto, src, tempo: "2 min", texto, ty, tat, t0, dur, n, idx }`: story de rede social genérico, sem logo de app. Foto em tela cheia, `n` barras de progresso (a `idx` enche de `t0` a `t0 + dur`), autor, figurinha de texto opcional (`texto` em `ty`, entra em `tat`) e o campo "Enviar mensagem" |
| `bloqueio` | `relogio: "10:42"` ou `false` · `dia` · `notifs: [{ nome, txt, at, app }]` (empilham do topo, a mais nova em cima) |

Mensagens (`msgs`). O que vale para todas:

- `at` é o instante em que a mensagem chega. Sem `at`, ela já estava na conversa.
- `me: true` é mensagem da nutri (balão verde, com tique azul).
- `h` é a hora pequena do balão.
- `hl` é o instante em que a mensagem pisca em destaque.
- `de` e `cor` (1 a 4) fazem a conversa de grupo: o nome de quem mandou aparece colorido em cima do balão. No `contato` do grupo, `status` lista os participantes.

| `k` | O que é | Campos |
|---|---|---|
| `txt` (padrão) | texto | `txt` |
| `img` | foto que a paciente manda | `src: "../../assets/acervo/foto/chatgpt/whatsapp/<nome>.jpg"` (foto real gerada no ChatGPT, skill `imagem-ia`), `txt` (legenda opcional). **Regra do Diego (14/11/2026): nunca o desenho `pic`; prato, documento ou qualquer foto enviada é sempre foto realista que a paciente de fato mandaria.** |
| `aud` | áudio | `dur: "4:02"`, `play: [t0, t1]` (toca acelerado e mostra a posição), `vel: "2x"`, `trx: { at, txt }` (transcrição abrindo embaixo) |
| `doc` | arquivo | `nome`, `info` ("2 páginas • PDF • 182 kB") |
| `stk` | figurinha | `pic: "nervoso"` |
| `data` | selo de data no meio da conversa | `txt` ("Ontem", "Segunda-feira") |

As mensagens empilham de baixo para cima, como no app: a nova entra em cima da barra de digitação e empurra as
outras para cima. Foto mandada na conversa e foto de perfil são imagens geradas no ChatGPT (`docs/imagens-ia.md`,
skill `imagem-ia`), salvas em `assets/acervo/foto/ia/<série>/` e usadas com `src`. As fotos desenhadas em `PIC`
ficam só para peças antigas.

## Boas práticas

- O celular ocupa cerca de 700 px de largura com o topo em y 150. A barra de digitação termina perto de y 1600, dentro da área segura do Reels.
- O contador de lista fica à esquerda do celular (`contador.pos: "left"`).
- Para ler um detalhe, use `zoom` de 1,15 a 1,25 no ponto da mensagem. Não diminua a fonte. No gerador de briefs
  da série de 31/10, o `zap2` aproxima sozinho na última mensagem que chega.
- Nomes e conteúdo são sempre fictícios e comuns (Mariana Alves, Camila Rocha...). Nenhuma paciente caricata.
- Foto real em tela cheia com balão de fala de quem pergunta: cena `festa` (`src`, `fala`, `quem`, `tfala`, `fy`).
- Segundo uso: Reels "Só nutri escuta" (`briefs/2026-10-28-so-nutri-escuta-reels.json`), com tela bloqueada, grupo da família e story.
- Primeiro uso: Reels "Só quem é nutri entende" v2 (`briefs/2026-10-27-so-quem-e-nutri-reels.json`).

## Contatos e lista (Diego, 14/11/2026)
- Toda conversa tem nome e foto de perfil (perfis fictícios do ChatGPT em `foto/chatgpt/whatsapp/perfil-*.jpg`).
- Lista em que uma conversa "desce": as novas chegam por cima até ela ficar na última linha da tela, sem espaço em branco depois.
- Agenda vazia ou retorno não marcado: `tela: "agenda"` (visão de dia do calendário do Android), com `vazio` no horário que deveria estar marcado.
