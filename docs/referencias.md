# Referências estudadas e o que aproveitamos

Nenhum código desses repositórios foi copiado: reimplementamos as técnicas no nosso engine e com o
nosso brandbook. Licenças conferidas em out/2026.

| Repositório | O que é | O que trouxemos | Onde está |
|---|---|---|---|
| [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion) (MIT) | Camada de "gosto" sobre Remotion: regras com números, revisão por contact sheet, timeline única | Curvas de easing, presets de mola, stagger, holds de leitura, anti-padrões, `timeline` como fonte única, contact sheet por batida, tabela de esforço | `brand/MOTION.md`, `engine/runtime.js`, `render.py sheet`, skill `revisao-de-frames` |
| [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) (MIT) | Motion em HTML puro + Playwright + ffmpeg, sem licença | Arquitetura inteira do engine (`seek(t)` puro → captura frame a frame), câmera com zoom em log-space, color flood, regras de honestidade (etiqueta "Exemplo"), mix de áudio −14 LUFS | `engine/`, `templates/motion-app` |
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) (Apache-2.0) | 150 receitas de tomada para vídeo de produto | Vocabulário de receitas: UI entrance, match-cut de card, exploded view 3D, câmera 2.5D, count-up, word-swap; QA de frame | catálogo em `MOTION.md §7`, `templates/motion-app` |
| [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) (PolyForm NC — só técnica) | Vídeo narrado com sincronia por palavra | Cortes na palavra-pivô, legendas palavra a palavra, "anti-PPT" (nada parado), fontes de b-roll livres | `templates/video-narrado`, `engine/tools/captions.py` |
| [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) (MIT) | 15 skills: brand-intake, reference-to-motion, house rules | Separação `brand.md` + `MOTION.md` lidos antes de tudo; "facts first"; gancho nos 3 primeiros segundos; referência → prompt cena a cena | `brand/`, skills `cauly-marca`, `referencia-para-cauly` |
| [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | Lista de 300+ repos com teste e nota de segurança | Conclusão do teste: skill só vale se trouxer **look, fluxo ou material**; Claude sem skill já faz o básico. Por isso nosso diferencial é marca + templates + revisão | decisão de arquitetura |
| **Cauly Video Studio** (repositório interno `diogofnazare/cauly-content-studio`) | O estúdio de vídeo atual em Remotion: marca canônica, product map, réplicas nativas da plataforma, método de demo, governança | **Fonte da verdade.** Paleta canônica (moss `#606A57`), logo oficial, navegação/ficha/Painel de consulta/rótulos reais, método de demo (tela reconhecível → ação → estado → leitura plana), regras de honestidade do produto | `brand/`, `templates/motion-app/ui.js`, skill `motion-app` |
| Instagram @figosaude | Perfil de saúde com estética editorial | Foto dominante, copy curta, palavras que se conectam no espaço | layouts `foto`, `foto-split`, `conectada` |

## Para ir além (quando quiserem)
- Mais receitas de transição: navegar a [galeria do video-shotcraft](https://vincentwei1021.github.io/video-shotcraft/) e pedir ao agente "porta a receita X para o nosso engine".
- Sons gerados por código: o motor de SFX em Python do claude-motion pode ser adicionado em `engine/sfx/`.
- Remotion: se a Cauly ficar abaixo do limite de empresa da licença, dá para usar o template do shotcraft em paralelo.
