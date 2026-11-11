---
name: editar-video
description: Edita vídeo e voz no servidor com o kit da Cauly (Whisper para legenda, FFmpeg para cortes, HyperFrames para callouts e motion, yt-dlp para estudar referências). Use para "corta os silêncios", "tira os vícios", "legenda essa voz", "coloca um callout", "baixa esse vídeo para estudar", ou ao montar qualquer Reels a partir de voz bruta.
---

# Editar vídeo com o kit (docs/kit-edicao.md)

Tudo roda no servidor. Nada vai para o computador do Diego. Comece a sessão com `./setup.sh --edicao`.

## Voz bruta → voz pronta
1. `python engine/tools/edicao/whisper.py <voz>`: texto, tempo por palavra e `.srt`. Leia o `.txt` e marque o que sai.
2. Cortes com `engine/tools/edicao/cortes.py`:
   - `cortar --manter/--remover` para os trechos ruins (take repetido, frase fora do roteiro);
   - `silencios --min 0.3` para as pausas longas (respiro de 0,12 s fica);
   - `vicios` para "ãh", "hum", "tipo assim" e palavra repetida.
   A legenda (`palavras.json`, `.srt`) é remapeada a cada corte.
3. Confira: transcreva a voz cortada de novo. O texto tem que bater com o esperado (nenhuma palavra comida).
4. `whisper.py <voz-limpa> --para-broll assets/audio/<r>` entrega `voz.wav` + `voz.palavras.json` aos geradores
   (`engine/tools/geradores/briefs_b.py` e afins).

## Callouts e motion em HTML (HyperFrames)
- Tipos: anel, seta, pilula, contador, traco, titulo, palavras (`engine/tools/edicao/hf.py`, template
  `templates/hyperframes-callouts`). No brief: lista `callouts` com `tipo`, `at` e campos.
- Prévia de um quadro: `hf.py quadro <tipo> ... --t 1.2 --out x.png`. Depois do render: `hf.py aplicar brief video --out final`.
- Um callout é pontual: no máximo um por cena, nunca sobre a legenda, dentro de y 230-1415. Motion próprio do template
  continua sendo o pilar; o callout aponta, não conta a história.
- Bloco novo inspirado no catálogo do HyperFrames entra como tipo novo no template, com tokens da marca, nunca copiado.

## Referências (yt-dlp)
`python engine/tools/edicao/referencia.py baixar URL` → acervo `referencia/videos/` com quadros, prancha, transcrição e
`ESTUDO.md`; depois `acervo.py salvar`. Se der erro de proxy/403, o domínio não está liberado no ambiente: avise o Diego
com a lista de domínios de `docs/kit-edicao.md` e siga com o resto. Referência é só estudo (skill `referencia-para-cauly`).

## Antes do render completo
Rode a skill `storyboard`. Depois do render: `revisao-de-frames`, `cortes.py leve` (versão 720p) e entrega.
