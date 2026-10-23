# Cauly — brand.md

> Todo agente lê este arquivo antes de escrever, desenhar ou animar qualquer coisa.
> Ele descreve **quem somos e como falamos**. O "como se move" está em `MOTION.md`.
> Os valores exatos (hex, fontes, escala) estão em `tokens.css`.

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

Posicionamento: **o sistema operacional da nutrição.**
Assinatura: **Tudo que você precisa, nada que você não precisa.**
Valores: Simplicidade · Conexão · Inteligência.

## Com quem falamos

**Carolina, 28 anos, nutricionista com consultório próprio.** Atende bem, mas perde noite com
planilha, prontuário atrasado, mensagem de paciente e financeiro. Quer eficiência sem perder
o cuidado. Desconfia de software "revolucionário".

## Dores que usamos (banco de temas)

1. Prontuário feito depois das 22h.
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
| Plataforma inovadora e revolucionária | O sistema operacional da nutrição |
| Transforme seu negócio com IA | Menos planilha. Mais paciente. |
| Ecossistema integrado de gestão | Pacientes. Planos. Financeiro. |
| Otimize sua produtividade! | Prontuário pronto antes do próximo paciente. |

## Copy para posts (regra de bolso)

- Capa/post único: **até 8 palavras** na frase principal + no máximo 1 linha de apoio.
- Slide de carrossel: **até 25 palavras** somando tudo.
- **Uma palavra-chave por peça** pode ir em verde ou em itálico serifado. Só uma.
- CTA de feed: uma ação só (`→ cauly.co`, "Salve para a próxima consulta").

## Logo

- Arquivo oficial vai em `brand/logo/` (`cauly-logo.svg`, `leaf-dark.svg`, `leaf-light.svg`).
- Enquanto não estiver lá, os templates usam um **placeholder tipográfico** ("Cauly" em DM Serif
  Display). Troque pelo arquivo real antes de publicar. **Nunca redesenhe o logo de memória.**

## Plataforma (para motion no app)

- Interface clara, fundo branco/`--surface`, cards com borda `--border` e raio 20 px.
- Botão primário: fundo `--ink`, texto branco, raio pill. Secundário: borda `--ink`.
- Estados de sucesso em `--green`.
- **Prioridade: screenshots reais ou componentes reais** (Figma/código). O kit em
  `templates/motion-app/ui.js` é uma reconstrução para storyboard e deve ser substituído
  pelos componentes de verdade assim que o time exportar.
