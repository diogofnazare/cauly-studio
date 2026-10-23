---
name: motion-app
description: Cria vídeos de motion da plataforma Cauly (1080×1920) — UI da plataforma com câmera 2.5D, match-cut, digitação, exploded view 3D e color flood. Use para "mostrar a plataforma", "vídeo de feature", "motion do app", "demo animada".
---

# Motion no app (família-herói)

Leia antes: `cauly-marca` (MOTION.md inteiro). Este é o formato onde "maluquice" é permitida — **um** momento-herói por vídeo.

## Anatomia do template (`templates/motion-app/`)
- `ui.js` — kit da plataforma (sidebar, lista de pacientes, perfil com plano/prontuário/evolução, botão, toast).
  **É reconstrução.** Quando houver componentes reais (Figma via conector, código do produto ou screenshots), troque o
  visual mantendo os mesmos `id`s — o motion depende dos ids.
- `index.html` — `TIMELINE` (todas as batidas), `K` (keyframes de câmera em world-space, zoom em log-space),
  `CUR` (trajeto do cursor) e a coreografia em `seek(t)`.

## Receitas já implementadas (reaproveite/combine)
| Receita | Onde | Origem |
|---|---|---|
| Hook tipográfico com máscara | `T.hook` | claude-motion |
| App entra com mola + inclinação que assenta | `T.app` | shotcraft *UI Entrance* |
| Cards em stagger (mola `settle`) | `T.list` | claude-motion |
| Clique com anel + **match-cut** do card para a tela | `T.click` | shotcraft *Interaction* |
| Digitação no prontuário + câmera aproxima | `T.type` | claude-motion (typing 0,035 s/char) |
| **Exploded view 3D** com callouts | `T.tilt` | shotcraft *Camera · exploded-view* |
| Toast de sucesso (mola `pop`, verde) | `T.finish` | — |
| **Color flood** a partir do botão → assinatura | `T.end` | howseen |

## Para um vídeo novo
1. Escreva o roteiro em batidas (hook → contexto → ação → herói → resultado → assinatura), máx. 20 s.
2. Ajuste dados no brief (`hook`, `captions`, `patients`, `plan`, `note`, `toast`, `end`) — modelo em `briefs/_modelos/motion-app.json`.
3. Se mudar a história (outra tela/feature), duplique o template para `templates/motion-app-<feature>/` e edite `TIMELINE`, `K` e `seek`. Regras: cada transição motivada por um objeto na tela; nada de wipe genérico.
4. Revise com `sheet` (batidas) e depois `sheet --every 0.25 --from` no trecho do herói; renderize `--draft`, depois final.
5. Legendas na tela sempre (vídeo sem rosto é assistido sem som).

Limite honesto: rosto humano realista não sai em código — para isso, b-roll filmado ou o formato vídeo narrado.
