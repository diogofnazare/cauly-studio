# Cauly — MOTION.md

> Regras de movimento com números. São padrões dos quais você desvia **de propósito**, nunca por
> acaso. Adaptado de `whaleyxbt/claude-motion` (taste rules), `howseen-ai/claude-motion-design`
> (engine `seek(t)`), `charlie947/motion-graphics-skills` (house rules) e
> `Vincentwei1021/video-shotcraft` / `video-talkcraft` (receitas de tomada e sincronia com voz),
> trocando a estética deles pela nossa.

## 0. O tom do nosso movimento

**Calmo, preciso, editorial.** Movimento que explica, não que enfeita.
Pense em revista de saúde premium que ganhou vida, não em vídeo de cripto.
- Base clara (branco/foto). Escuro (`--night`) só para contraste pontual ou cena-herói.
- Moss (`#606A57`) aparece **uma vez por cena**, no elemento que mudou ou na resposta — nunca em título.
- "Maluquice" (3D, câmera, morph) é permitida em **um momento-herói por vídeo**. Construa até ele.

## 1. Tempo vive no `timeline` do template

- Toda batida é um timestamp nomeado (segundos) no objeto `TIMELINE` do template.
- Nunca escreva um tempo solto dentro de um componente; use `T.s2.start + 0.1`.
- Tudo é função pura de `t`. **Proibido**: transição CSS, `setTimeout`, `Math.random()` (use
  `rand(seed)`), `Date`. Senão o render pisca.

## 2. Easing

| Curva | Valores | Uso |
|---|---|---|
| `easeOut` | `bezier(0.16, 1, 0.3, 1)` | entradas, revelações |
| `easeIn` | `bezier(0.6, 0, 0.9, 0.35)` | saídas: sai rápido, não fica |
| `easeInOut` | `bezier(0.65, 0, 0.35, 1)` | mover entre dois estados (morph, dock, câmera) |
| `overshoot` | `bezier(0.55, 0, 0.2, 1.12)` | valor que "assenta" (contador, barra) |

Linear só para movimento contínuo (drift, rotação lenta, grão).

## 3. Molas (`spring(t, start, preset)`)

| Sensação | damping / stiffness / mass | Uso |
|---|---|---|
| `settle` | 14 / 140 / 0.8 | UI entrando |
| `calm` | 18 / 180 / 1.0 | painéis grandes, telas inteiras |
| `notch` | 12 / 190 / 0.75 | toggle, check, seleção |
| `pop` | 10 / 220 / 0.7 | selo, badge, ponto de sucesso |
| `hero` | 8 / 200 / 1.0 | **um** momento por vídeo |

Mola para coisa física (UI, cards). Bezier para tipografia e câmera.

## 4. Timing

- Stagger: palavras **0,09 s**, itens de lista **0,2–0,25 s**, pontos **0,06 s**.
- Revelação de palavra (máscara subindo): **0,8 s**.
- Saída = **metade** da entrada (0,35–0,55 s vs 0,7–1,2 s), sempre `easeIn`.
- **Cenas se sobrepõem**: a próxima começa antes da anterior sair. Vazio lê como "carregando".
- Digitação: 0,035 s por caractere. Cursor pisca a 2,4 Hz.
- **Holds de leitura**: ≥ 1 s para frase curta, +0,25 s por palavra acima de 3, ≥ 2 s no gancho
  final. Na dúvida: segure mais, anime menos.
- **Os 3 primeiros segundos carregam o gancho.** Frame 0 nunca vazio (vira thumbnail no feed).

## 5. Tipografia em movimento

- Serifa (DM Serif Display): a frase que emociona. Grande (110–140 px em 1080), tracking
  `-0.02em`, entrelinha 1.0–1.05.
- Sans (Plus Jakarta Sans): o que informa. Labels em caixa alta, `letter-spacing: .2em`, `--muted`.
- **Uma ênfase por linha**: uma palavra em itálico serifado ou em moss (nunca o título inteiro).
- Teste de celular: a mensagem principal precisa ler com o vídeo a 360 px de largura.
- Texto não se mexe enquanto deve ser lido (no máximo drift de 1–2 px/s).

## 6. Textura — nada morto

- Grão de filme sutil (opacidade 0,05 em fundo claro, 0,09 em escuro).
- Fotos sempre com Ken Burns lento (escala 1.00 → 1.06 em 5 s, linear).
- Elementos ociosos respiram (cursor piscando, sombra que flutua 2 px).

## 7. Continuidade e transições (catálogo Cauly)

**Demos da plataforma** seguem o método do Cauly Video Studio (`context/platform-video-method.md`):
tela reconhecível → câmera uniforme até o controle → ação real com alvo estável (antes/no/depois do clique)
→ estado resultante visível → leitura com a UI **plana**. O 3D é um pico curto e volta ao plano.

Prefira **objetos persistentes** a cortes: o card de paciente vira o prontuário, o check vira o
selo final. Toda transição é motivada por algo na tela. Sem wipe genérico.

| Nome | O que é | Quando usar | Origem |
|---|---|---|---|
| `match-cut-card` | um card cresce e vira a próxima tela | app → app | shotcraft *UI Entrance* |
| `mask-reveal` | texto/foto revelado por máscara subindo | abertura, frase-chave | claude-motion |
| `zoom-through` | câmera entra num elemento e sai na próxima cena | troca de assunto | shotcraft *Camera* |
| `tilt-3d` | tela inclina em perspectiva e "explode" em camadas | momento-herói do app | shotcraft *exploded-view* |
| `color-flood` | círculo de `--night` cobre a tela a partir do último estado | botão → resultado | howseen |
| `word-swap` | uma palavra troca no lugar mantendo a frase | antes vs depois | shotcraft *Typography* |
| `count-up` | número rola até o valor real com overshoot | dado | shotcraft *Data* |
| `push` | cena empurra a anterior para fora (b-roll) | vídeo narrado | talkcraft *承接* |
| `cut-on-word` | corte seco na palavra-pivô da narração | vídeo narrado | talkcraft |

## 8. Anti-padrões (reprovam na revisão)

- Tudo entrando junto ou com a mesma duração.
- Linear em algo que começa ou para.
- Mais de um foco por frame.
- Texto a menos de 60 px da borda (ou fora da safe zone de Reels: y 285–1635 em 1080×1920).
- Efeitos banidos: typewriter em texto longo, glow, bounce exagerado, gradiente em texto,
  fundo roxo-azul, partículas genéricas, emoji animado.
- Fonte, cor ou logo que não estão em `tokens.css` / `brand/logo`.
- Número inventado sem etiqueta "Exemplo".

## 9. Som (quando houver)

- Música calma (piano leve, lo-fi suave), sem letra. Mixkit/Pixabay (licença livre).
- SFX discretos: clique em clique, "pop" em selo, whoosh curto em transição grande. Nada a cada frame.
- Master em −14 LUFS. Voz sempre acima da música (música −18 dB sob narração).
