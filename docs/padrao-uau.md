# Padrão de conteúdo da Cauly (v2, novembro de 2026)

Status: **rascunho**, escrito a partir da entrevista com o Diego em 11/11/2026 (15 perguntas, respostas em
`/mnt/project-files/padrao-novo/respostas-diego.md`). A seção de edição e som será fechada depois da análise quadro a
quadro do vídeo de referência (Instagram `DflIbFny1zw`, feita em 12/11, seção 6). Quando aprovado, este documento **vale acima** de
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

Aposentado: bonecos, papel de caderno, qualquer letra de mão ou cursiva (anotação só nas fontes da marca), polaroides caindo, stickers, cards girando, ícones
desenhados, balões genéricos, qualquer coisa "fofa".

### O que fica do padrão atual
- Fundo: claro bem claro (`--paper`) na versão clara, escuro bem escuro (`--night`) na escura.
- Tipografia e a forma como a legenda aparece (palavra no tempo da voz, 2 a 3 linhas curtas por tela).
- A entrada das fotos do Reels "o plano dela tem leite".
- Área útil entre y 230 e 1415 (`engine/tools/area_segura.py`).

### Edição
Base: análise quadro a quadro do Reels `DflIbFny1zw` de @matheusgobbi e dos dois mais vistos dele (cauly-acervo,
branch `referencia/matheusgobbi-2026-11-11`, `referencia/videos/matheusgobbi/ANALISE.md`). O que o Diego quer dele:
tudo correlacionado com a fala, fundo clean, zoom para destacar, animação sem infantilizar, transições e entradas
inteligentes, legenda bonita, nada com cara de edição de IA.

1. **Um mundo por vídeo.** O Reels acontece num único painel (claro ou escuro) com 3 ou 4 áreas numeradas, uma por
   passo do roteiro ("01 a consulta", "02 o que ela contou", "03 a prescrição"). A câmera visita cada área. No fim, zoom
   out mostra o painel inteiro e recapitula a história. Nada de cenas soltas sem relação entre si.
2. **Câmera em vez de efeito.** Troca de área = push ou pan com desfoque de movimento de cerca de 0,3 s. Dentro da área,
   câmera parada ou deriva lenta. Proibido: shake, giro, whip colorido, flash, transição pronta.
3. **Tudo se monta na palavra dita.** Linhas finas (1 a 2 px, cantos arredondados) que se desenham ligando um objeto ao
   outro; itens que brotam um a um; texto digitado num campo; um controle que se move. Cada elemento novo responde a
   uma palavra da voz (tempo por palavra do Parakeet/Whisper).
4. **Um acento só.** Fundo e cartões neutros (`--paper`/`--surface` no claro, `--night`/`--ink-2` no escuro); musgo como
   único acento, com brilho suave e um pulso de luz quando o elemento é o assunto. Rótulos pequenos com número em musgo.
5. **Cartões.** Cantos arredondados, borda de 1 px de baixa opacidade, sombra suave no claro. Dentro deles, os objetos
   reais da nutri (ficha, plano, WhatsApp, exame) ou a interface da Cauly.
6. **Legenda.** Fica a nossa (palavra no tempo da voz, 2 a 3 linhas curtas) em DM Serif/Plus Jakarta, posição fixa
   abaixo do cartão. Destaque em musgo só na palavra que conclui. Sem caixa, sem pílula, sem pular.
7. **B-roll** em tela cheia, 4K, no máximo um por vídeo, sempre ligado ao painel (a câmera "entra" na foto ou sai dela).
8. **Abertura (0 a 3 s)** com movimento já no primeiro quadro: a câmera chega no painel vindo de um detalhe ou de um
   muro de elementos (ex.: dezenas de mensagens de WhatsApp que encolhem até uma só).
9. **CTA mostrado como coisa que a nutri recebe** (ex.: o painel inteiro chegando no direct), não só dito.

### Reels de produto (sem rosto)
Referência: Reels "Dia 1: o que é o Pumpy?" de @matheusgobbi (`DfknCwrPY5m`). O mesmo jeito de mostrar produto, sem o rosto:
- Quadro claro infinito; a câmera viaja por ele.
- Gravação real da tela da Cauly dentro de um celular em perspectiva, com toque.
- Diagramas de linha (celulares, ficha, paciente, setas) que se desenham na fala e explicam como a coisa funciona.
- Anotações curtas e contornos no acento musgo em volta do que importa, **sempre nas fontes da marca** (Plus Jakarta Sans
  ou DM Serif). Letra de mão, cursiva ou caderno nunca entram (Diego, 12/11).
- Fim: zoom out com o quadro inteiro e o CTA chegando como conversa no direct.

### Som
O Diego gosta de efeitos (clique, digitação, transição, som de legenda) e de música. O problema hoje é a **curadoria e
o volume**: whoosh ruim, digitação fraca, som de legenda que não serve, música fora de contexto e alta demais.
Na referência, voz, roteiro, edição e som de fundo são uma coisa só. Regras:
- **Só sons aprovados pelo Diego um a um** (12-13/11/2026): 70 sons em `sfx/aprovados/` do acervo (branch
  claude/project-thread-gc7oon), pastas por função e `aprovados.json` com autor, link e licença. Nenhum outro entra.
  Gosto dele: sons reais e físicos (obturador, vibração, água, batimento, caneta), impacto grave e subida cinematográfica;
  nada de chime de notificação, tap de interface ou whoosh fino.
- **Texto aparecendo na tela = obturador de câmera** (pasta `camera/`), o som de referência do Diego.
- **Música de fundo em alta, colocada no app** (Diego, 13/11): o vídeo sai só com voz e efeitos; toda semana montamos a
  lista de músicas em alta (TikTok Creative Center com filtro de uso comercial, áudios com seta de em alta no Reels) para
  ele aprovar, e ele coloca a música no Instagram ao postar, em volume baixo. Nunca baixar música do Instagram ou TikTok
  para dentro da edição. Reels com música em alta sai pelo app do celular (o Business Suite não tem essa biblioteca).
- **Música só se casar com o assunto.** Na dúvida, sem música. Nada de batida marcada sob história de consulta.
- **Volume:** master em -14 LUFS integrado (a referência mede -14,2), voz comprimida e sempre na frente (LRA perto de
  2 LU); fundo sonoro contínuo cerca de 12 dB abaixo da voz, nunca silêncio total; efeitos discretos, nunca mais altos
  que a voz.
- **Mapa de som (Diego, 13/11): som é para acontecimento da história, não para movimento.** Referências: Gobbi
  (fundo contínuo, efeitos raros) e a legenda de DfpzfXXSRmf. Num Reels de 30 s, de 15 a 20 efeitos no máximo, em quatro
  camadas e volumes fixos (voz em -14 LUFS = 0):
  1. **Fundo** contínuo (ambiente), -33 dB, do primeiro ao último quadro.
  2. **Estrutura** (3 momentos): abertura (impacto grave, -12), virada (subida de 3 s + impacto, -15/-11), fecho
     (transição do véu, -15; logo, -12).
  3. **Objetos da história**, quando o objeto entra: vibração do celular, e-mail, caneta sublinhando, selo de ok,
     erro quando algo falha (-12 a -20).
  4. **Legenda**: obturador só na palavra de impacto (a serifada em musgo), -15, e só se não houver outro som a 0,35 s.
  Câmera andando de um quadro a outro não tem som. Transição só nas duas trocas grandes (volta à visão geral). Nunca o
  mesmo som duas vezes seguidas. Cada som do brief tem `por` (o motivo), e o mapa aparece na prévia antes do render.

### Ver antes de renderizar (Diego, 13/11)
1. **Prévia ao vivo:** `python engine/tools/previa.py --nome X --template templates/reels-painel --versao "Preto:briefs/X.json:out/X-sons.wav" --versao "Branco:..."`
   e publicar `out/previa/X/` como página (index.html + arquivos). Play, barra de tempo, versões, mapa de sons e legenda
   tela a tela, sem render. Render completo (cerca de 10 min por versão) só na versão final.
2. **Quadros do que mudou:** a cada pedido, mandar primeiro só os segundos afetados em imagem
   (`render.py still --t` ou `render.py sheet --from A --to B --every 0.5`), em cerca de 1 min.

### Capa
Fica o padrão atual (`templates/capa-podcast`): fundo clean, frase clara em no máximo 2 ou 3 linhas, um trecho em
destaque, versão clara ou escura conforme o tema.

---

### Regras do Diego para Reels (12/11, depois da prévia do painel)
- **Fecho:** dor + uma frase curta com a intenção da solução, sem mostrá-la ("A gente quer juntar esses pedaços antes
  do plano.") + convite com motivo ("Poucas nutris vão testar primeiro. Comenta PEDAÇOS e a gente te chama." ou direct).
  Só "comenta X" não dá motivo para comentar.
- **Linhas e setas** saem da borda de um cartão e chegam exatamente na borda do outro.
- **Legenda** nunca fica sobre o que está sendo mostrado.
- **Área segura 9:16:** nada no topo (y < 220) nem na base (y > 1420). Conferir com
  `python engine/tools/area_segura.py briefs/X.json --template templates/<template>`.

### 6.x Destaque e área útil (Diego, 14/11/2026, vale acima do que estiver diferente acima)
- **Nunca escurecer a tela para destacar.** O assunto ganha contorno musgo com brilho (`foco` sem `veu`) e a câmera chega
  perto dele. O resto do mundo continua visível, porque a mensagem é o conjunto (o combinado E a agenda vazia), não um recorte.
- **História no tempo = um mundo com áreas numeradas** (01 a consulta, 02 40 dias depois...). A câmera visita cada área,
  abre no fim para mostrar todas, e uma linha musgo liga a causa ao efeito (ex.: "combinado na despedida" até o horário vazio).
- **Área útil:** legenda no alto, mundo entre y 780 e 1340 (cinética) ou 230 e 1340 (sem legenda). O mundo some em degradê de
  1340 a 1450, porque a faixa de baixo fica sob a interface do Instagram. Nada que precisa ser lido mora abaixo de 1340.
- Rótulo de um objeto (sem o remédio, com o remédio) fica encostado no topo do próprio objeto, nunca solto acima dele.
- Tipografia sobre vídeo (modelo do Sardinha) sai **só com a legenda clara** (Diego, 14/11): no tema claro a letra escurece e some no vídeo. Esse modelo tem uma versão só.
- Objeto real no lugar de desenho: foto de prato do ChatGPT, agenda no estilo do calendário do celular, conversa com nome e foto.

## 7. Estáticos e carrosséis

Decisão do Diego (12/11/2026): o carrossel estilo Figo Saúde foi **recusado** (a foto sobressai sobre o texto).
Figo não é referência de carrossel. Os carrosséis continuam nos modelos que já funcionavam; só a capa mudou.

### Carrossel: modelos em uso
- **Modelo 2**: foto de fundo com legenda amarela (a nutri fala em amarelo, a paciente entre aspas em branco),
  duas fotos por slide. Template `templates/carrossel-editorial`, slides `duas`.
- **Modelo 1**: texto alinhado à esquerda em cima e à direita embaixo, sobre foto.
- Guia dos modelos: `docs/carrossel-modelos.md`. Exemplos: `briefs/2026-11-11-as-antigas-sumiam.json`.

### Capa do carrossel (nova)
Só tipografia, na mesma linguagem da capa dos Reels (`templates/capa-podcast`):
- Fundo **papel** (estilo A) ou **noite** (estilo B), alternando entre posts no feed.
- Frase de 2 a 4 linhas em DM Serif Display, centralizada; **um** trecho de destaque sublinhado
  (musgo no papel, verde suave no noite). Logo pequeno embaixo, seta de carrossel no rodapé.
- Sem foto na capa. A foto entra do slide 2 em diante.
- Brief: `{"t": "capa", "estilo": "papel" | "noite", "titulo": "linha\nlinha que **destaque**."}`.
  Os estilos `foto` e `metade` existem no template, mas não foram aprovados.
- Exemplos: `/mnt/project-files/padrao-novo/pilotos/capas-carrossel/` (A e B aprovados).

### Imagem (vale para os slides com foto)
- Foto em nível de fotógrafo, na **maior resolução disponível** (Pexels original ou IA no mesmo nível, skill `imagem-ia`).
  Nunca quadro de vídeo como foto. Foto de post publicado não volta em outro post.
- O texto sempre vence a foto: sombra ou recorte suficiente para a legenda ler de primeira.

### Estático puro
Tipografia forte sobre papel ou noite, frase curta com um trecho sublinhado
(piloto: `briefs/pilotos/estatico-tres-semanas.json`, em validação).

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
- Biblioteca de sons nova, para o Diego ouvir.
- Pilotos.
