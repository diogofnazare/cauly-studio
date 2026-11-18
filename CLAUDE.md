# Cauly Content Studio — instruções para o agente

Este repositório produz todo o conteúdo visual da Cauly (posts, carrosséis, posts animados, motion da
plataforma e vídeos narrados) **em código**, com uma única identidade. Funciona com Claude Code, Codex ou
qualquer agente que leia este arquivo / `AGENTS.md`.

## Escopo do conteúdo (Diego, 02/11/2026: vale acima de tudo abaixo)
Todo conteúdo, e principalmente os **Reels de topo de funil**, fala só de três dores da nutricionista (a 3ª entrou em 14/11, pelas calls):
1. **Não ter o contexto clínico da paciente na hora de prescrever** (o que ela contou ficou no caderno, no WhatsApp, na memória).
2. **A prescrição demora demais** (modelo de outra paciente, troca, refaz quantidade, confere, refaz de novo).
3. **A paciente some entre uma consulta e outra** (retorno esquecido, plano que não renova, paciente que desanima e para).
A nutricionista é a protagonista; a dor é a história. **Nunca** falar da plataforma (telas, demo, recursos, "na Cauly"),
de exames ou de outros temas. A Cauly aparece só na logo do fim e no convite. Regras, pauta e exemplos: `docs/escopo-dores.md`.

## Roteiro (Diego, 17/11/2026: vale acima de qualquer guia de copy antigo)
Todo post, carrossel e Reels segue o método de cinco movimentos (parar, reconhecer, custo, virada, gesto) e nasce de
uma fala ou cena real de nutricionista. **Tom (Diego, 16/11): fala com "você" e a Cauly é "a gente"; nunca "a nutri"
ou "toda nutri" no texto da peça** (`docs/roteiro/regras.md`, seção 4). **Reels não são mais focados em narração de IA**: formatos R1 a R5 (texto que
conta, cena encenada, voz de gente, útil com nome, produto na tela). Leia antes de escrever:
`docs/roteiro/regras.md`, `docs/roteiro/metodo.md`, `docs/roteiro/voz-da-nutri.md`, `docs/roteiro/persona-profunda.md`
(três retratos da nutri, linha do tempo da paciente, tensões) e `docs/roteiro/retencao.md` (como prender).
Skills: `roteiro` (orquestra, em três etapas), `espinha-da-historia` (a lógica antes do texto), `ganchos`, `reels-que-convertem`, `carrossel-e-post-que-prendem`,
`psicologia-de-conteudo`, `edicao-anti-ia`, `voz-da-nutri`. Revisão: agentes `leitor-frio` (entende?), `revisor-de-roteiro` e `leitora-nutri`
(painel com os três retratos), cada um em conversa separada, os três aprovando. Calls com nutri: cinco minutos de
`docs/roteiro/entrevista-de-cenas.md` para trazer uma cena nova. Números 48 h depois: `docs/roteiro/ganchos.md`, seção Testados.

## Antes de qualquer peça (obrigatório)
00. Peças institucionais (quem somos, por que surgimos, big dream, destaques, bio, material de early adopter) seguem
   `docs/tese.md`: a Cauly é **uma camada de inteligência no dia a dia da nutricionista**, não um software nem um serviço.
   Stories de destaque: modelos 1, 2 e 6 do `templates/carrossel-editorial` com `"size": [1080, 1920]` (área segura de story).
0. Leia `docs/roteiro/regras.md` (roteiro e copy) e `docs/escopo-dores.md` (as três dores). Eles vencem qualquer guia antigo.
0b. Copy falada e texto na tela seguem `docs/copy-padrao.md` (bloco padrão, um marca-texto, recuo único); confira com
   `python engine/tools/copy_lint.py briefs/X.json`. Reels das dores: variação clean em `templates/reels-quadro`
   (folha quadriculada, só papel e caneta, nada que lembre tela de sistema).
1. Leia `brand/brand.md` e `brand/MOTION.md`. Valores em `brand/tokens.css`.
2. Identifique a família com a skill `pauta-para-brief` (se o usuário não disse).
3. Use a skill da família em `.claude/skills/`.

## As 5 famílias
| Família | Template | Saída | Skill |
|---|---|---|---|
| Post estático | `templates/post-estatico` | PNG 1080×1350 | `post-estatico` |
| Carrossel | `templates/carrossel-editorial` (modelos 1, 2 e 6 em `briefs/modelos/`, guia em `docs/carrossel-modelos.md`) | PNGs 1080×1350 | `carrossel` |
| Carrossel linha contínua (modelo futuro, 18/11) | `templates/carrossel-futuro` (`"direcao": "linha"`, guia `docs/carrossel-futuro.md`) | PNGs 2160×2700 | `carrossel` |
| Post animado | `templates/post-animado` | MP4 4:5 ou 9:16 | `post-animado` |
| Motion no app | `templates/motion-app` | MP4 9:16 | `motion-app` |
| Vídeo narrado com b-roll | `templates/video-narrado` | MP4 9:16 + áudio | `video-narrado` |

## Fluxo padrão
pauta → roteiro (skill `roteiro`) → **revisão por outras pessoas** (agentes `revisor-de-roteiro` e `leitora-nutri`, até os dois aprovarem) → brief JSON em `briefs/` (com o bloco `legenda`) → **mostrar o plano ao usuário** (copy, peça e legenda) → **vídeo: storyboard** (skill `storyboard`) → render →
`revisao-de-frames` → corrigir → `legenda.py checar` → entregar em `out/` a peça e `out/X-legenda.md`.

## Comandos
```
python engine/render.py still  templates/post-estatico --data briefs/X.json --out out/X.png
python engine/render.py slides templates/carrossel-editorial --data briefs/X.json --outdir out/X --sheet
python engine/render.py sheet  templates/<família>     --data briefs/X.json --out out/X-sheet.png [--every 0.5] [--from 9 --to 12]
python engine/render.py video  templates/<família>     --data briefs/X.json --out out/X.mp4 [--draft] [--audio voz.wav] [--music trilha.mp3]
python engine/tools/legenda.py checar briefs/X.json      # regras da legenda (docs/legendas.md)
python engine/tools/legenda.py exportar briefs/X.json    # out/X-legenda.md pronto para copiar
python engine/serve.py         # preview no navegador com play/scrub
```
- **Kit de edição** (11/11/2026, `docs/kit-edicao.md`, skills `editar-video` e `storyboard`; instale com `./setup.sh --edicao`):
  `engine/tools/edicao/whisper.py` (legenda e tempo por palavra), `cortes.py` (FFmpeg: silêncios, vícios, cortes, 720p),
  `hf.py` (callouts HyperFrames com alfa, `callouts` no brief), `referencia.py` (yt-dlp → acervo `referencia/videos/`),
  `storyboard.py` (quadros-chave para validar antes do render).
- **Início de sessão (nuvem ou local):** rode `./setup.sh`. Ele instala o que falta, clona o acervo, cria os atalhos
  `assets/acervo` e `assets/fotos/pexels`, lista fotos de briefs que faltam no acervo e faz um render de teste.
- Carrosséis com slides `layout`/`title` (anteriores aos 6 modelos) são do template legado `templates/carrossel`;
  os atuais (`t`/`titulo`) usam `templates/carrossel-editorial`. Brief no template errado sai em branco.
- Na nuvem, a rede só libera npm, PyPI e GitHub: Pexels, Unsplash, CDNs e Google Fonts não baixam por script.
  Mídia nova entra pelo Chrome do Diogo e vai para o acervo.

## Fonte da verdade
O repositório **Cauly Video Studio** (`diogofnazare/cauly-content-studio`) é a referência canônica de marca
(`context/brand.md`), produto (`skills/cauly-platform-content/references/product-map.md`) e UI da plataforma
(réplicas em `src/projects/*`). Consulte-o antes de demos; em conflito, ele vence. Não importe código dele.

## Acervo de mídia (nunca no computador do Diogo)
Vídeos, fotos, músicas e referências ficam no repositório privado `diogofnazare/cauly-acervo`, clonado ao lado
deste (`../cauly-acervo`; atalho local `assets/acervo`). **Procure primeiro:** `python engine/tools/acervo.py buscar <termos>`.
Se nada servir: pesquise (Pexels, Pixabay sem Content ID, Unsplash) e siga a skill `baixar-midia`: baixe pelo navegador do Diogo, traga com
`device_stage_files`, rode `acervo.py adicionar ... --url --tags --desc`, depois `acervo.py salvar "msg"` e **apague o
arquivo da pasta Downloads do Diogo**. Pinterest e posts de terceiros vão só para `referencia/` (inspiração, nunca na peça).
Registre sempre o link de origem de cada arquivo.

## Regras que nunca quebram
- Nada de hex, fonte ou logo fora de `brand/`. Logo nunca redesenhado de memória.
- Tudo é função pura de `t` (`seek(t)`): sem transição CSS, timers, `Math.random`, `Date`.
- Número sem fonte → `"example": true`. Copy sem emoji, sem exclamação.
- Toda peça sai com legenda (`docs/legendas.md`): tamanho inverso ao quanto a peça já explica, CTA igual ao da peça,
  fonte de todo número, até 5 hashtags de nutricionista e do tema. Nada de #reels, #viral, #explore.
- Não diga "pronto" sem ter aberto e checado o PNG / contact sheet.
- Reels: motion próprio (cenários, objetos, metáforas, não só a interface) conta a história; b-roll só dá clima e
  ocupa no máximo um terço das batidas. Ver `docs/reels-modelos.md` e `docs/motion-cenas.md`.
- Músicas, fotos e b-roll só de fontes livres ou do próprio time. Nunca reaproveite marca, voz ou música de referência.

## Esforço sugerido (Opus)
Roteiro/brief: baixo · montar cenas: médio · revisão e polimento: alto · "faz tudo sozinho": máximo.
