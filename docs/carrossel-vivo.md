# Carrossel vivo (piloto, 17/11/2026)

Carrossel dos modelos aprovados (capa nova + modelo 1) em que a capa e os slides de foto viram **vídeos curtos em loop**.
A pessoa lê no próprio ritmo, como num carrossel, mas o post se mexe e tem som, como um Reels.

## Regras do formato
- **Capa (slide 1):** capa nova (`estilo` papel ou noite). O gancho já está inteiro e legível no primeiro quadro (é o
  que aparece no feed e no perfil). O movimento é só o traço do destaque, em pedaços que se juntam (`"pedacos": true`)
  e se soltam no fim do loop. 6 s.
- **Slides 2 em diante:** modelo 1 (texto à esquerda em cima, à direita embaixo) sobre **vídeo em tela cheia** no lugar
  da foto (`"foto": "assets/acervo/video/....webm"`, início em `"de"`). O texto fica parado do primeiro ao último quadro,
  para a leitura ser pausada. O vídeo dá a volta sem pulo (fusão de 0,6 s no fim). 5 a 7 s por slide.
- **Fecho:** imagem parada (`fim`), convite com motivo.
- **Som de cada slide:** fundo de consultório baixo + **um** som de objeto da biblioteca aprovada, no momento em que o
  objeto aparece (celular vibrando, página virando, caneta no papel). Capa: um impacto grave quando o traço se junta.
  Só sons de `sfx/aprovados/` do acervo.
- **Música:** como no padrão de 13/11, entra pelo app ao postar (música em alta, volume baixo). Na prévia usamos a
  música ambiente aprovada (`musica-591981`). Conferir no app se a música mantém o som dos slides em vídeo.
- Vídeo só do acervo, na maior resolução que houver, nunca em moldura.

## Como fazer
```
python engine/render.py video templates/carrossel-editorial --data briefs/carrossel-vivo/X.json --query vivo=N --out out/X-slide-N.mp4
python engine/render.py slides templates/carrossel-editorial --data briefs/carrossel-vivo/X.json --outdir out/X --sheet
```
`vivo=N` renderiza só o slide N (0 = capa) com a duração do campo `dur`. O som é mixado depois com FFmpeg
(fundo -36 LUFS, efeito em torno de -18 LUFS, limitador).

Piloto: `briefs/carrossel-vivo/em-pedacos.json`; entregas em `/mnt/project-files/carrosseis/carrossel-vivo/piloto-em-pedacos/`.
