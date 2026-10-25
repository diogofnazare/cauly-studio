# Carrossel editorial: os 6 modelos aprovados

Template: `templates/carrossel-editorial`. Variações dos modelos 1, 2 e 6 (diagramas, gráficos, notícias, 3 e 4 fotos): `docs/carrossel-variacoes.md`. Brief de referência de cada modelo em `briefs/modelos/`.
Para criar um carrossel novo, copie o brief do modelo, troque copy e fotos, e renderize:

```
python engine/render.py slides templates/carrossel-editorial --data briefs/X.json --outdir out/X --sheet
```

| # | Modelo | Brief | Quando usar | Tipos de slide |
|---|---|---|---|---|
| 1 | Foto com legenda | `1-foto-legenda.json` | Narrativa de dor ou rotina, uma cena por slide | `capa` → `legenda` → `fim` com foto |
| 2 | Duas fotos | `2-duas-fotos.json` | A mesma narrativa em pares de cena (antes/depois, causa/efeito) | `capa` → `duas` → `fim` com foto |
| 3 | Lista · preto | `3-lista-preto.json` | **Listas**: 3 perguntas, 5 dicas, 5 podcasts, 5 maneiras de... | `capa` → `topico` com `lado` → `topico` com `ui` (plataforma) → `fim` |
| 4 | Lista · branco | `4-lista-branco.json` | Igual ao 3, em fundo branco | igual ao 3, com `"tema": "claro"` |
| 5 | Foto de fundo | `5-foto-fundo.json` | Passo a passo ou perguntas com peso emocional, foto inteira | `capa` → `fototexto` → `topico` com `ui` (escuro) → `frase` com foto |
| 6 | Manchete com foto | `6-manchete-foto.json` | Tema clínico ou notícia, com dado e fonte | `manchete` → `fototexto` → `numero` (escuro) → `fim` com foto |

## Regras de cada modelo

**1 · Foto com legenda**
- Texto de cima alinhado à esquerda, o de baixo à direita.
- Os dois blocos nunca têm o mesmo tamanho: um curto (1 linha) e outro longo (2 a 3 linhas).
- Destaque verde (`**...**`) pode ir em cima e embaixo.

**Mockups no modelo 1** (`templates/mockup`): mensagem genérica de chat (sem visual de app de terceiros), anotação à mão
ou recorte real da Cauly, sobre foto desfocada, sempre na faixa do meio (y 470–840) para não encostar nos textos.
`python engine/render.py still templates/mockup --data briefs/mockups/X.json --out assets/fotos/mockups/X.png`
No slide, use `"veu": {"top": .72, "mid": .08, "bot": .78}` para o mockup não escurecer. Tela da Cauly leva
`"kicker": "Na Cauly · dados fictícios"`. Exemplo: `briefs/2026-10-24-retorno-paciente.json`.

**2 · Duas fotos**
- Legenda inteira em amarelo, sem contorno.
- O amarelo é exclusivo deste modelo (ver `brand/tokens.css`). Capa e fim seguem a paleta.
- As duas fotos de cada slide precisam ter a mesma família de cor.

**3 e 4 · Lista (preto e branco)**
- Formato dos carrosséis de lista da Tay na Vinci, nas fontes e cores da Cauly.
- Título em DM Serif, sem aspas e sem numeração.
- Imagem vertical à direita. Todo o texto fica na coluna à esquerda, centralizado na altura da imagem: 2 parágrafos no mesmo estilo, destaque verde só no segundo.
- Um item da lista por slide.
- O slide de plataforma (`"ui": true`) usa um recorte real da Cauly, leva a etiqueta "dados fictícios" e não inventa tela.

**5 · Foto de fundo**
- Rótulo pequeno sem caixa e título no topo à esquerda.
- Apoio embaixo em branco, com destaque verde só nas palavras-chave.

**6 · Manchete com foto**
- Mesma estrutura de texto do 5.
- Número com fonte citada na tela.
- O fim fica centralizado sobre a foto, com gradiente e logo logo abaixo da mensagem.

## Regras que valem para todos
- Rodapé com `@caulyapp` e seta. Sem marca nem contador de slides no topo; o topo só aparece com etiqueta obrigatória (ex.: "Na Cauly · dados fictícios").
- Fontes: DM Serif Display para títulos, Plus Jakarta Sans para o resto, **sem itálico** (nem na capa nem no fim). Cores só de `brand/tokens.css`.
- Nada de etiqueta verde em caixa no topo.
- Fim sempre na mesma linguagem visual do resto do carrossel: com foto nos modelos de foto, liso nos de lista.
- Fotos só de fontes livres (Pexels) ou do time.
- Abrir e conferir a contact sheet antes de entregar.
