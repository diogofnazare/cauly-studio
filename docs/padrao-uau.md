# Padrão de conteúdo da Cauly (v2, novembro de 2026)

Status: **rascunho**, escrito a partir da entrevista com o Diego em 11/11/2026 (15 perguntas, respostas em
`/mnt/project-files/padrao-novo/respostas-diego.md`). A seção de edição e som será fechada depois da análise quadro a
quadro do vídeo de referência (Instagram `DflIbFny1zw`). Quando aprovado, este documento **vale acima** de
`padrao-edicao-broll.md`, `padrao-tipografia.md`, `reels-modelos.md`, `escopo-dores.md` e `carrossel-modelos.md`
onde houver conflito.

O que não muda: **fontes e cores** (`brand/tokens.css`, `brand/brand.md`). Todo o resto foi revisto.

---

## 1. A régua: efeito UAU

O Diego quer que as peças saiam sem passar por ele. A condição é o nível: **toda peça tem que causar "uau" na
nutricionista**. Clean e futurístico, no espírito de Apple e SpaceX: muito respiro, precisão, nada sobrando, nada
infantil, nada que pareça editado ou escrito por IA.

Uma peça só sai se passar nas 10 perguntas abaixo. Uma resposta "não" volta a peça para correção.

1. **Gancho:** uma nutricionista de verdade diria essa primeira frase? Ela para de rolar o feed nos 3 primeiros segundos?
2. **Fio:** começo, meio e fim contam uma coisa só? Tudo que o gancho abre é pago no fim?
3. **Palavra a palavra:** existe alguma palavra difícil, frase de efeito ou ordem ("você deve", "você não deve")? Se sim, sai.
4. **Imagem:** toda foto e vídeo tem nitidez de fotógrafo profissional na resolução final (sem ruído, sem upscale visível)?
5. **Nada infantil:** existe algum desenho, boneco, letra de mão falsa, ícone fofo ou animação "de brincadeira"? Se sim, sai.
6. **Casamento:** cada imagem, objeto ou linha na tela ilustra o que a voz diz naquele momento?
7. **Som:** voz, música e efeitos soam como uma coisa só? A música combina com o assunto e fica bem abaixo da voz?
   Algum efeito chama atenção para si mesmo? Se sim, sai.
8. **Respiro:** há no máximo um foco por tela? O texto nunca encosta em imagem ou objeto? Tudo legível está na área útil?
9. **Marca:** só cores e fontes de `brand/`, logo original, sem itálico, sem emoji, sem exclamação, número com fonte?
10. **Comparação:** colocada ao lado da referência do Diego, a peça parece do mesmo nível? Se a resposta honesta for
    "ainda não", não sai.

As perguntas 1 a 3 rodam no revisor de roteiro (skill `revisao-de-roteiro`) antes da voz. As 4 a 10 rodam na
contact sheet e no storyboard (skills `revisao-de-frames` e `storyboard`) antes de entregar.

---

## 2. Para quem falamos

A persona do plano de GTM (`docs/gtm/README.md`): **nutricionista clínica autônoma, formada há menos de 10 anos,
atende em consultório, online ou híbrido, usa o WebDiet, faz 8 ou mais consultas por semana e acompanha a paciente
por meses, com retornos.** Toda pauta começa perguntando: essa nutri se reconhece aqui?

## 3. Sobre o que falamos

Os pilares do GTM, com as **duas dores como fio que atravessa todos**:
- Dor A: não ter o contexto clínico da paciente na hora de prescrever.
- Dor B: demorar demais para montar a prescrição.

| Pilar | Peso | Temas | Como as dores entram |
|---|---|---|---|
| Educativo | 40% | anamnese, exames, WhatsApp, retenção | ensinar algo útil que reduz a dor A ou B |
| Dia a dia da nutri | 25% | situações reais de consulta e de rotina | história de uma paciente ou de uma consulta onde a dor aparece |
| Gente construindo | 20% | dados de abandono, aprendizados das conversas, nutris convidadas | o que aprendemos sobre as duas dores |
| Produto | 15% | uma funcionalidade por vez | a funcionalidade que resolve a dor, mostrada em interface |

Fora: precificação, gestão financeira, agenda, temas que não passem por uma das duas dores. Concorrentes nunca nomeados.
Preço, planos e projeções nunca em público.

## 4. Semana padrão

Quatro posts por semana:
- **2 Reels.**
- **2 estáticos:** um carrossel e um estático puro, ou dois carrosséis.

Cada formato tem modelo fixo e separado (seções 6 e 7). Variação vem do tema, nunca de inventar layout novo a cada peça.

---

## 5. Roteiro

### Dois tipos, e só dois
1. **História:** uma paciente ou uma consulta. Uma cena concreta, uma virada, uma consequência.
2. **Útil:** ensina uma coisa que a nutri aplica amanhã (uma pergunta de anamnese, um jeito de ler exame, uma mensagem
   de WhatsApp, um gesto de retenção).

Produto entra nos dois quando o pilar for produto: a história mostra a dor e a interface mostra a saída.

### Estrutura (Reels de 20 a 30 s)
| Tempo | Função | Regra |
|---|---|---|
| 0 a 3 s | Gancho | Frase que uma pessoa diria em voz alta, com movimento na tela desde o primeiro quadro |
| 3 a 10 s | Situação | Uma paciente, um momento. Sem nome próprio ("a paciente", "outra paciente") |
| 10 a 22 s | Desenvolvimento | Cada frase puxa a seguinte por um conectivo (mas, aí, só que, porque, por isso) |
| 22 a 27 s | Virada ou lição | O que muda. Paga o que o gancho abriu |
| 27 a 30 s | Fecho | Um dos dois fechos da seção 8 |

### O que soa como IA (proibido)
- Gancho que ninguém diria em voz alta ("Ninguém te conta isso sobre a anamnese").
- Ordem ou sermão: "você deve", "você não deve", "pare de", "o erro que toda nutri comete".
- Palavra difícil ou bonita só porque encaixa ("ressignificar", "jornada", "potencializar", "transformador").
- Frases soltas de efeito sem ligação entre si; lista de três adjetivos.
- Roteiro sem início, meio e fim, ou fim que não volta ao gancho.
- Motivacional, coach, urgência fabricada, promessa clínica.

### Processo
Roteiro (skill `roteiro`) → texto corrido inteiro primeiro → revisor separado (skill `revisao-de-roteiro`, até
aprovado) → régua 1 a 3 → voz.

### Voz e rosto
- Narrador em **terceira pessoa** que observa a nutri e a paciente; nunca fala como a nutri.
- Voz padrão: **Will** (ElevenLabs). Pode ser testada outra voz ou modelo; troca só com ok do Diego.
- Rosto: só em alguns estilos (por exemplo, produto), sem depender de uma pessoa fixa. Quando houver nutris convidadas,
  entram conteúdos com elas.

---

## 6. Reels

### O que entra na tela
Em ordem de preferência:
1. **Objetos reais do dia a dia da nutri:** ficha, plano alimentar, WhatsApp, exame, caderno. Com realismo (foto real ou
   réplica fiel com sombra e material), nunca desenho.
2. **Linhas finas e formas abstratas que acompanham a fala:** traços de 1 a 2 px, grades, pontos, conexões que se
   desenham, números que se montam. É o que dá o ar futurístico.
3. **Interface da Cauly animada** (só em vídeos de produto): zoom em uma parte, um campo se preenchendo, câmera que
   desliza, estilo apresentação da Apple. Telas fiéis (`docs/telas-da-plataforma.md`).
4. **B-roll de banco** só quando necessário: **4K ou a maior resolução disponível**, em **tela cheia**, como b-roll de
   verdade. **Nunca em moldura no meio da tela.**

Aposentado: bonecos, papel de caderno com letra de mão falsa, polaroides caindo, stickers, cards girando, ícones
desenhados, balões genéricos, qualquer coisa "fofa".

### O que fica do padrão atual
- Fundo: claro bem claro (`--paper`) na versão clara, escuro bem escuro (`--night`) na escura.
- Tipografia e a forma como a legenda aparece (palavra no tempo da voz, 2 a 3 linhas curtas por tela).
- A entrada das fotos do Reels "o plano dela tem leite".
- Área útil entre y 230 e 1415 (`engine/tools/area_segura.py`).

### Edição (a fechar com a análise da referência)
Direção dada pelo Diego a partir do vídeo `DflIbFny1zw`:
- Tudo correlacionado com a fala; fundo muito clean.
- Zoom in e zoom out para destacar uma parte; mostrar partes de forma animada, sem parecer infantil.
- Transições muito boas e inteligentes; entradas e saídas de imagem pensadas.
- Legenda que aparece muito bem.
- Não pode parecer edição de IA nem o padrão dos vídeos editados por IA.

A análise quadro a quadro vai definir aqui: tipos de transição e quando usar cada uma, curva e duração dos
movimentos, ritmo de cortes, comportamento de zoom, entrada e saída de imagem e de legenda. Também serão estudados
os vídeos mais vistos do mesmo criador (roteiro e estrutura), adaptando para produto em vez de pessoa.

### Som
O Diego gosta de efeitos (clique, digitação, transição, som de legenda) e de música. O problema hoje é a **curadoria e
o volume**: whoosh ruim, digitação fraca, som de legenda que não serve, música fora de contexto e alta demais.
Na referência, voz, roteiro, edição e som de fundo são uma coisa só. Regras:
- **Biblioteca nova e pequena**, escolhida a dedo: um som por função (transição, aparição de legenda-chave, clique,
  digitação, destaque), todos da mesma família sonora (limpos, curtos, graves suaves, sem cara de desenho animado).
  A biblioteca atual (Pixabay em `sfx/pixabay` do acervo) fica fora do padrão até ser refeita e ouvida pelo Diego.
- **Música só se casar com o assunto.** Na dúvida, sem música. Nada de batida marcada sob história de consulta.
- **Volume:** voz em -16 LUFS integrado; música entre 18 e 22 dB abaixo da voz quando há fala; efeitos discretos,
  nunca mais altos que a voz.
- Efeito só onde algo se move na tela. Nunca um efeito por palavra.

### Capa
Fica o padrão atual (`templates/capa-podcast`): fundo clean, frase clara em no máximo 2 ou 3 linhas, um trecho em
destaque, versão clara ou escura conforme o tema.

---

## 7. Estáticos

### Imagem
- Nível de **fotógrafo profissional**: nítida, bem iluminada, sem ruído.
- Pexels sempre na **maior resolução disponível** (original ou 4K). Nunca aproveitar quadro de vídeo como foto de fundo.
- Imagem de IA vale se tiver o mesmo nível e fizer sentido no contexto (skill `imagem-ia`).
- Foto de post publicado não volta em outro post (catálogo do acervo).

### Três tipos de estático puro
1. **Foto:** uma foto de fotógrafo dominando o quadro, frase curta.
2. **Produto:** interface da Cauly em destaque, estilo Apple, muito respiro, um detalhe por post.
3. **Tipografia:** frase forte sobre fundo claro ou escuro, sem imagem.

### Carrossel
- Capa na mesma linguagem da capa dos Reels, adaptada ao 4:5.
- Texto dos slides escrito como roteiro (seção 5): uma linha de raciocínio do primeiro ao último slide, cada slide puxa
  o próximo, ligado à dor e ao pilar do post.
- Imagem de fundo pelas regras de imagem acima.
- Modelos 1, 2 e 6 continuam como base até os pilotos (seção 9) dizerem o contrário.

---

## 8. Fechos

Dois fechos, escolhidos pelo objetivo da peça:
1. **Comentário:** "Comenta [palavra]" e a conversa continua nos comentários e no direct.
2. **Direct:** "Chama a gente no direct."

A métrica que importa é conversa iniciada (GTM: 30 DMs iniciadas por nutricionistas por mês), não curtida.

---

## 9. Aprovação

- O Diego aprova **uma vez** o padrão com **pilotos**: 2 Reels (um de história, um útil ou de produto), 1 carrossel e
  1 estático.
- Depois disso as peças saem sem passar por ele, desde que passem na régua da seção 1, com storyboard e contact sheet
  revisados internamente.
- Qualquer peça que falhe na régua não sai, mesmo com prazo.

## 10. Pendências
- Análise quadro a quadro do vídeo de referência e dos mais vistos do criador (precisa do @ ou do arquivo; o
  Instagram bloqueia o servidor).
- Biblioteca de sons nova, para o Diego ouvir.
- Pilotos.
