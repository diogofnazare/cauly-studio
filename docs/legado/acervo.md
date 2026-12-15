# Acervo de mídia

Fotos, vídeos (b-roll), músicas, efeitos sonoros, vozes geradas e referências ficam no repositório privado `diogofnazare/cauly-acervo`, nunca em computador pessoal.

- Em 15/12/2026 toda a mídia, antes espalhada em uns 50 ramos, foi reunida no ramo `claude/project-thread-o8t6tp`, com um catálogo único (`catalogo.json`, 761 itens: arquivo, fonte, link, autor, licença, etiquetas e onde foi usado). O main do acervo ainda tem só a parte antiga.
- Pastas: `foto/` (pexels, chatgpt, ia), `video/` e `broll/` (b-roll), `musica/`, `sfx/` (a biblioteca oficial é `sfx/aprovados/`, 68 sons), `audio/` (vozes do ElevenLabs, narrador Will), `referencia/` (inspiração, nunca entra em peça), `publicados/` (o que já saiu).
- Buscar antes de baixar: `python engine/tools/acervo.py buscar <termos>` no cauly-studio (com o acervo clonado ao lado, em `../cauly-acervo`).

## Regras

- Fontes livres: Pexels (foto e vídeo), Pixabay só sem Content ID e não gerado por IA, Unsplash. Pinterest e posts de terceiros só em `referencia/`.
- Todo arquivo entra com o link de origem e o crédito.
- Foto de post publicado nunca volta em outro post do mesmo modelo ou tema: o campo `usado_em` do catálogo registra onde cada uma já saiu.
- Imagens de IA: geradas no ChatGPT em nível de fotógrafo, com a origem anotada (ORIGEM.md na pasta). Peça com imagem realista de IA leva o rótulo de IA da Meta.
- Música de fundo: o vídeo sai só com voz e efeitos aprovados; a música em alta é escolhida e aplicada no próprio Instagram ao postar (decisão de 13/11; nada pago, Epidemic fora).
- Na nuvem do Claude, Pexels e Pixabay não baixam por script: a mídia nova entra pelo navegador e vai direto para o acervo.

O pack de efeitos "Alan Designer" que está na pasta do projeto foi recusado (fora da marca e com risco de licença) e não faz parte do acervo.
