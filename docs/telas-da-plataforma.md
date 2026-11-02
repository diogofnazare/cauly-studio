

> **Escopo em vigor desde 02/11/2026: `docs/escopo-dores.md`.** Todo conteúdo trata só de duas dores (sem o contexto
> clínico da paciente na hora de prescrever; a prescrição demora demais). Nada de tela da plataforma, exames ou outros temas.
> Fecho padrão: "Você também tem esse problema? A gente quer resolver isso." + convite para testar no direct.
> Onde este arquivo disser outra coisa, vale o escopo.
## Cena `tela` no Reels (31/10/2026)

Para mostrar a Cauly dentro de um Reels, use a cena `tela` do `templates/reels-dinamico` com `"theme": "light"`.
Ela toca `assets/broll/cauly/demo-plataforma.webm`, que é a demo aprovada de 27/10 convertida para VP9, porque o Chromium do render não toca h264.
A cena mostra o vídeo num cartão de navegador com a etiqueta "Demonstração com paciente fictícia".

- `from` é o segundo da demo onde começa. `cuts: [{at, from}]` pula para outro trecho, e `speed` desacelera, como em `speed: 0.3` para a tela de Cobranças, que só aparece por uns 2 s na demo.
- `quadros: [{at, x, y, w, dur}]` enquadra regiões em pixels da demo (1920x1080). A altura vista é `w * ch / 960`, então com `ch` 1100 o `w` máximo é cerca de 940. Para um corte seco, use `dur: 0.01`.
- `ch` é a altura do cartão (padrão 1100) e `cy` é o topo dele (padrão 470). A etiqueta fica sempre abaixo do cartão.
- Trechos úteis: envio de exame em ~52,4 s, revisão dos exames em ~58,3 s, ficha da paciente em ~68,6 s, transcrição em ~80 s, contexto após a consulta em ~91,6 s, ativar prescrição em ~119,9 s, portal da paciente em ~124,9 s, Meu Negócio em ~135 s e Cobranças em ~138,5 s.
- Os exemplos são os 5 Reels "a dor e a Cauly" de 31/10, nos briefs `2026-10-31-r1` a `r5`.
