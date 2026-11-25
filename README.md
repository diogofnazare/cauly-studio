# postador-gz

Publica os Reels da @garagemzerada sozinho, pela API oficial da Meta.

- `fila/GRADE.md`: horários, arquivos e legendas aprovados.
- `fila/*.mp4`: vídeos prontos (com música já embutida quando precisa).
- `postador/`: o agente. `config.json` define a conta e a partir de quando publicar.
- `.github/workflows/postar.yml`: roda a cada 10 min e publica o que venceu.
- `postador/log.json`: o que foi publicado, com link.

O token fica no segredo `IG_TOKEN` do repositório (Settings > Secrets and variables > Actions).
Stories com sticker de link não são suportados pela API e continuam manuais.
