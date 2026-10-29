---
name: motion-app
description: Cria vídeos de demo da plataforma Cauly (1080×1920) sobre a réplica nativa da UI — câmera 2.5D até o controle, ação real, estado resultante, um pico 3D e fechamento. Use para "mostrar a plataforma", "vídeo de feature", "demo", "motion do app".
---

# Motion no app (demos da plataforma)

Leia antes: `cauly-marca` e `brand/MOTION.md` (principalmente §7 e o método de demo).

## A regra de ouro: verdade do produto
A UI do vídeo é uma **réplica nativa**, não um desenho livre. Fonte: as réplicas source-verified do
repositório **Cauly Video Studio** (referência, não dependência):
- cabeçalho/navegação: `src/projects/patient-registration-walkthrough/PlatformChrome.tsx`, `src/projects/cauly-university-roadshow/TourChrome.tsx`
- ficha + Painel de consulta: `src/projects/consultation-transcription-walkthrough/`
- agenda: `src/projects/agenda-consultation-registration/AgendaPlatform.tsx`
- Planner/WhatsApp: `src/projects/whatsapp-planner-kanban/`
- o que existe e com qual status: `skills/cauly-platform-content/references/product-map.md`

Nunca invente tela, rótulo, ordem de campo ou capacidade. Recurso `conditional`/`coming-soon` no product map
não vira demo sem verificação. Tempo acelerado e dados fictícios ganham etiqueta na tela.

## Método (do `context/platform-video-method.md` deles, aplicado aqui)
1. **Tela reconhecível** (overview com navegação visível) antes de qualquer zoom.
2. **Câmera uniforme** até o controle (`K` em `index.html`, zoom em log-space). Legibilidade por crop/zoom,
   nunca aumentando fonte nativa.
3. **Ação real com alvo estável**: cursor chega, para, clica (anel moss), espera o estado mudar.
4. **Estado resultante visível** e a mesma paciente/registro do começo ao fim (consequência, não montagem).
5. **3D é um pico curto** (camadas reais se separando) e **volta ao plano** antes de qualquer leitura.
6. Legendas editoriais em DM Serif preto (o vídeo é visto sem som) e etiqueta "Demonstração acelerada · dados fictícios".

## O template atual (`templates/motion-app/`)
Fluxo verificado: ficha da paciente → **Iniciar consulta** → **Painel de consulta** desliza e empurra a área
→ **Gravar** → "Preparando sessão de transcrição" → **gravando** + transcrição palavra a palavra → pico 3D →
**Finalizar** → Salvando transcrição · Analisando notas · Gerando resumo da consulta → **Consulta finalizada**
→ a consulta sai de Próximas Consultas e entra em **Consultas Anteriores** → assinatura (color flood).

- `ui.js`: réplica nativa (ids estáveis: `btn-start`, `btn-rec`, `cpanel`, `pcard`, `grid`, `hist-new`…).
- `index.html`: `TIMELINE` (todas as batidas), `K` (câmera), trajetória do cursor e estados em `seek(t)`.
- Brief (`briefs/_modelos/motion-app.json`): hook, legendas, paciente, formulários, histórico, falas da transcrição.

## Legenda (obrigatória)
Motion sem voz é peça enxuta: a legenda explica o que a tela mostra, sem inventar funcionalidade. Regras em `docs/legendas.md`; bloco `legenda` no brief,
`python engine/tools/legenda.py checar briefs/X.json` e `exportar` para entregar `out/X-legenda.md` junto da peça.

## Para uma feature nova
1. Confirme no product map que a feature é `available`. Leia a réplica correspondente no Cauly Video Studio.
2. Escreva o roteiro em batidas: tela → alvo → ação → estado → (pico) → resultado → assinatura. Máx. ~25 s.
3. Duplique para `templates/motion-app-<feature>/` e porte a réplica para `ui.js` (mesmos rótulos, ordem e
   hierarquia; tokens `--ui-*`). Ajuste `TIMELINE`, `K` e `seek`.
4. Revise: `sheet` nas batidas, `sheet --every 0.25 --from X --to Y` no pico; confira cada rótulo contra a fonte.
5. `--draft` → final. Rode `revisao-de-frames`.

Se a feature depende de algo que não dá para reproduzir com honestidade (ex.: extensão no WhatsApp Web),
use gravação de tela real — só quando o usuário escolher esse tratamento.
