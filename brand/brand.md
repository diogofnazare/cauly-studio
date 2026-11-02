# Cauly — brand.md

> Todo agente lê este arquivo antes de escrever, desenhar ou animar qualquer coisa.
> Ele descreve **quem somos e como falamos**. O "como se move" está em `MOTION.md`.
> Os valores exatos (hex, fontes, escala) estão em `tokens.css`.

> **Fonte canônica:** o repositório Cauly Video Studio (`context/brand.md`, `context/product.md`,
> `skills/cauly-platform-content/references/product-map.md`). Em caso de conflito, ele vence este arquivo.

## O que permanece (não se mexe sem decisão do time)

- **Cores, logo e fontes** do brandbook — já estão bem desenhadas.
- **Jeito de falar**: sereno, confiante, anti-hype.
- **Sobre o que falamos**: as dores reais da nutricionista e como a plataforma tira peso da rotina.
- **Como falamos dessas dores**: concreto, sem jargão, sem promessa vazia.

## O que muda

- Produção deixa de ser "um layout por vez" e passa a ter **5 famílias** com templates fixos.
- Posts ficam **mais limpos**: menos texto, foto ou branco dominando, copy curta e bem posicionada.
- Vídeos sem rosto ganham **edição dinâmica** (motion de verdade, transições motivadas, 3D pontual).
- Tudo sai do mesmo repositório, com as mesmas regras, revisado frame a frame antes de publicar.

## Quem somos

Cauly é a plataforma que unifica o fluxo de atendimento da nutricionista: pacientes, planos,
prontuário e acompanhamento num lugar só.

Posicionamento (desde 02/11/2026): **uma camada de inteligência no dia a dia da nutricionista.** Não é um software nem um serviço. Tese completa em `docs/tese.md`; o antigo "sistema operacional da nutrição" está aposentado.
Assinatura: **Tudo que você precisa, nada que você não precisa.**
Valores: Simplicidade · Conexão · Inteligência.

## Com quem falamos

**Carolina, 28 anos, nutricionista com consultório próprio.** Atende bem, mas perde noite com
planilha, prontuário atrasado, mensagem de paciente e financeiro. Quer eficiência sem perder
o cuidado. Desconfia de software "revolucionário".
Persona detalhada, mapa de dores e mercado: `docs/estudo-dor-e-mercado.md`. Como escrever: `docs/guia-de-copy.md`.

## Dores que usamos (banco de temas)

1. Prontuário feito depois que a casa já dormiu.
2. Paciente que some antes do 3º retorno.
3. Plano alimentar refeito do zero toda consulta.
4. Agenda, WhatsApp, planilha e PDF espalhados.
5. Financeiro "de cabeça".
6. Tempo de consulta indo para burocracia.
7. Sensação de que o consultório depende só dela.

## Voz

| Somos | Não somos |
|---|---|
| Serenos | Eufóricos |
| Diretos | Técnicos demais |
| Acolhedores | Paternalistas |
| Concretos (números, situações) | Vagos ("transforme seu negócio") |

Regras de escrita:
- Português do Brasil. Frases curtas. Uma ideia por frase.
- **Sem emoji. Sem exclamação.** Setas e pontos (`→`, `·`) são os únicos "ícones" de texto.
- Nada de "inovador", "revolucionário", "best-in-class", "ecossistema", "potencialize".
- Número só se for real e tiver fonte. Dado ilustrativo leva a etiqueta "Exemplo" na tela.
- Fala com "você" (a nutri). Paciente é "paciente", nunca "cliente".

| Não escrever | Escrever assim |
|---|---|
| Plataforma inovadora e revolucionária | Uma camada de inteligência no dia a dia da nutricionista |
| Transforme seu negócio com IA | Menos planilha. Mais paciente. |
| Ecossistema integrado de gestão | Pacientes. Planos. Financeiro. |
| Otimize sua produtividade! | Prontuário pronto antes do próximo paciente. |

## Copy para posts (regra de bolso)

- Capa/post único: **até 8 palavras** na frase principal + no máximo 1 linha de apoio.
- Slide de carrossel: **até 25 palavras** somando tudo.
- **Uma palavra-chave por peça** pode ir em moss (`**...**`). Só uma.
- **Sem itálico** em nenhuma peça (capa, CTA, título, legenda, Reels). Decisão do Diogo em 24/10/2026. `*...*` não tem mais efeito.
  Moss (`#606A57`) é para ênfase curta — **nunca em título inteiro nem em cabeçalho**. Títulos são pretos.
- CTA de feed: uma ação só (`→ cauly.co`, "Salve para a próxima consulta").

## Cores (canônico)

| Token | Valor | Uso |
|---|---|---|
| Ink | `#000000` | Wordmark, títulos, texto editorial |
| Canvas | `#FFFFFF` | Fundo principal (o creme `#F7F3E8` é arquivado — não usar) |
| Moss | `#606A57` | Único acento: ênfase curta, progresso, ação nativa |
| Soft moss | `#DDE3D7` | Painéis e estados secundários |
| Muted ink | `#697064` | Apoio |

A UI da plataforma mantém seus tokens nativos (`--ui-*` em `tokens.css`).

## Logo

- Lockup oficial = folha (`brand/logo/cauly-logo-mark.png` / `-light.png`, copiadas do produto) + "Cauly"
  em DM Serif Display, como no cabeçalho da plataforma. Proporção preservada. **Nunca redesenhe.**

## Plataforma (para motion no app) — verdade do produto

- Navegação **no topo**: Início · Atendimento · Agenda · Pacientes · Planner (sem sidebar).
- Ficha da paciente: card com nome/idade, botões **Portal** e **Iniciar consulta** (primário moss); abas
  Visão Geral · Prescrições · Exames · Antropometria · Arquivos; Visão Geral com Próximas Consultas,
  Formulários preenchidos e Consultas Anteriores.
- **Painel de consulta** (300 px, à direita): Gravar → "gravando" + Finalizar (vermelho) → abas Notas /
  Transcrição → Salvando transcrição · Analisando notas · Gerando resumo da consulta → Consulta finalizada.
- `templates/motion-app/ui.js` replica isso a partir das réplicas source-verified do Cauly Video Studio.
- Regras do produto em vídeo: nunca inventar tela/rótulo; IA não decide clinicamente; nada é enviado à
  paciente sem aprovação da profissional; gravação sempre com estado visível; tempo acelerado = etiqueta.
