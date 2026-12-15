# Fluxos de uso — qual caminho para cada conteúdo

## Setup (uma vez)
```
git clone <este repo> && cd cauly-content-studio
./setup.sh            # instala playwright + chromium, pillow, numpy; checa ffmpeg
```
Depois: coloque o logo oficial em `brand/logo/` (`cauly-logo.svg` e `cauly-logo-light.svg`) e suas fotos em `assets/fotos/`.

## Onde rodar

| Ferramenta | Melhor para | Como |
|---|---|---|
| **Claude Code** (terminal ou desktop) | Tudo: criar, renderizar, revisar, iterar | Abra na pasta do repo. Ele lê `CLAUDE.md` e as skills sozinho. |
| **Claude (app) com computador conectado** | Pedir do celular e receber o arquivo pronto | Conecte a pasta do repo; peça normalmente. |
| **Codex** | Mesmo fluxo, se o time usar | Lê `AGENTS.md` (mesmo conteúdo). |
| **Navegador** | Ver e ajustar timing antes do render | `python engine/serve.py` e abra o link do template. |
| **CapCut / Premiere** | Só se quiser mexer à mão depois | Importe o MP4; não é obrigatório. |

## Por tipo de conteúdo

### "Tenho uma frase / um dado" → Post estático (≈ 2 min)
> Faz um post estático sobre prontuário depois das 22h, layout foto, com a foto assets/fotos/consultorio-03.jpg

O agente escreve o brief, renderiza, revisa e te mostra. Peça variações: "faz também em editorial".

### "Tenho um raciocínio / lista" → Carrossel (≈ 5 min)
> Carrossel de 6 slides: 4 sinais de que o paciente vai abandonar. Capa com foto, fechamento escuro com CTA.

### "Quero algo que se mexa, sem narração" → Post animado (≈ 5–10 min)
> Transforma o carrossel dos 4 sinais em post animado 9:16 de 12 segundos, com a trilha assets/audio/calma.mp3

### "Quero mostrar a plataforma" → Motion no app (≈ 20–40 min)
> Motion no app de 18s mostrando a busca de paciente e o envio do plano. Momento-herói: o plano "voando" para o celular do paciente.

Dica: envie screenshots reais das telas (ou o link do Figma, se o conector estiver ativo) — o agente
troca a UI reconstruída pela real. Peça primeiro só o roteiro em batidas; aprove; depois o render.

### "Quero explicar algo com voz" → Vídeo narrado (≈ 15–30 min)
1. Escreva/peça o roteiro (≤ 150 palavras).
2. Grave a voz (ou TTS) → `assets/audio/voz.wav`.
3. Separe 4–8 b-rolls (fotos ou clipes) em `assets/fotos/` / `assets/broll/`.
> Monta o vídeo narrado com a voz assets/audio/voz.wav e esses b-rolls. Corte nas palavras-chave, card na frase "duas horas por dia".

### "Vi uma referência e quero parecido"
> Olha esse post (print anexo). Faz no nosso padrão.

Usa a skill `referencia-para-cauly`: devolve a tabela "o que copiamos / o que trocamos" + a peça.

## Prompts que funcionam bem
- Comece pelo **objetivo e pela dor**, não pelo layout: "quero que a nutri sinta que o prontuário pode ficar pronto na consulta".
- Peça **o plano antes do render** em vídeos: "me mostra as batidas primeiro".
- Para ajustar, descreva como a um designer: "segura mais a segunda frase", "a câmera está rápida no 3D", "troca a foto da capa".
- Para lote: "gera 5 posts estáticos a partir destas 5 frases, alternando foto e editorial".

## Cadência sugerida (semana)
| Dia | Família |
|---|---|
| Seg | Carrossel educativo |
| Ter | Post estático (frase/dado) |
| Qua | Motion no app (quinzenal) ou post animado |
| Qui | Vídeo narrado |
| Sex | Post estático ou carrossel de prova |
