---
name: video-narrado
description: Monta vídeos narrados da Cauly (1080×1920) com b-roll, cards de frase, números e legendas palavra a palavra presas à voz. Use para "vídeo com narração", "voz + b-roll", "explicativo", "dica em vídeo sem rosto".
---

# Vídeo narrado com b-roll

Leia antes: `cauly-marca`. Edição mais simples que o motion no app, mas **nunca parada**: cada corte cai numa palavra, cada b-roll se move, legenda acompanha a voz.

## Entrada
1. **Roteiro** (até 150 palavras = ~60 s). Estrutura: gancho (1 frase) → dor → virada → prova → assinatura.
2. **Voz**: gravação própria ou TTS (ElevenLabs etc.) em `assets/audio/voz.wav`.
3. **B-roll**: fotos em `assets/fotos/` ou clipes em `assets/broll/` (rode `python engine/tools/prep_broll.py assets/broll/*.mp4` para converter em .webm).

## Legenda (obrigatória)
Reels narrado conta a história na voz: legenda curta, sem repetir a fala, com versão TikTok. Regras em `docs/legendas.md`; bloco `legenda` no brief,
`python engine/tools/legenda.py checar briefs/X.json` e `exportar` para entregar `out/X-legenda.md` junto da peça.

## Tempos (sincronia com a voz — técnica do video-talkcraft)
- Com voz: `python engine/tools/captions.py whisper assets/audio/voz.wav --merge briefs/X.json --keywords "nove,horas"`
- Com SRT: `... captions.py srt voz.srt --merge briefs/X.json`
- Sem voz (storyboard): deixe `words: null` e preencha `script` + `duration`.

## Segmentos (`segments[]`, campo `at` = segundo do corte)
| kind | uso | campos |
|---|---|---|
| `photo` | b-roll de foto | `src`, `move: in|out|pan` |
| `video` | b-roll de clipe | `src` (.webm), `from` (segundo inicial do clipe) |
| `card` | frase-chave em tela limpa (respiro) | `text`, `kicker?`, `theme: "dark"?` |
| `number` | dado | `number`, `unit`, `text`, `example?` |

Campos extras por segmento: `title` (título editorial no topo, aceita `**verde**`; sem itálico), `light: true` (vídeo de tela clara:
sem escurecer e legenda escura sobre placa branca), e no `card` final `cta` (logo + botão).
Sem voz ainda? Use `vo` (frases com `at`/`end` estimados) em vez de `script`; quando gravar, rode `captions.py whisper … --merge`.
Telas da plataforma como B-roll: renderize um template de demo com `--query clean=1` e converta com `prep_broll.py`
(exemplo completo: `briefs/2026-10-22-transcricao-broll.json`).

Motion próprio primeiro: para Reels, prefira `templates/reels-dinamico` com cenas desenhadas em código (cenários,
objetos, metáforas) e use b-roll só para clima, em no máximo um terço das batidas (`docs/reels-modelos.md`).

Regras: corte no início da palavra-pivô (veja os tempos em `words`); um card a cada 2–3 b-rolls; segmentos de 2–4 s; legenda some durante `card` (o card já diz).

## Render
`python engine/render.py video templates/video-narrado --data briefs/X.json --out out/X.mp4 --audio assets/audio/voz.wav --music assets/audio/trilha.mp3`
A música abaixa sozinha sob a voz e o master sai em −14 LUFS. Revise com `sheet --every 1` antes.
