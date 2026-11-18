# Agente de comentários (@caulyapp)

Pedido do Diego em 09/11/2026: interagir com Reels, posts e carrosséis de nutricionistas para gerar awareness.

## Onde
- Reels, posts e carrosséis de nutricionistas que atendem (hashtags #nutricionista, #rotinadenutricionista,
  #consultorionutricional, #nutricionistaclinica, #nutricionistaempreendedora e o explorar da conta).
- Só posts recentes (até 2 semanas), de preferência com comentários de outras pessoas.
- Pular: polêmica, política, luto, saúde de criança em risco, venda agressiva, perfil de empresa de software
  (nunca comentar em perfil de concorrente), estudante e quem não é nutri.

## Onde achar posts (aprendido no teste de 09/11)
- As hashtags trazem posts antigos. A melhor fonte de posts recentes são os perfis de nutris que já estão nas nossas listas
  (`captacao/2026-11-04-candidatas-webdiet.csv`) e quem comenta nesses posts.
- Dor do tipo da Cauly é rara (1 em 30): as nutris postam para pacientes. Para falar da Cauly, procurar posts de
  bastidores e rotina de nutri ("rotina de nutricionista", "bastidores do consultório", "vida de nutri") e comentários
  de nutris reclamando da rotina.
- Se a resposta não publica (Enter e Postar sem efeito), apagar o texto e seguir: é restrição do lado de quem comentou.

## Como
- Sempre em letras minúsculas, curto (1 frase, no máximo 2), com 1 ou 2 emojis. Tom de quem assistiu de verdade.
- Reage ao que foi dito: concorda, ri junto, dá um feedback simples e específico. Nunca genérico ("ótimo post").
- Nunca critica, corrige, discorda ou fala algo desnecessário. Nunca cita concorrente.
- Responde comentários de outras pessoas quando dá para somar (concordar, completar, rir junto).
- **Dor à vista** (atendimento corrido, esquecer o que a paciente contou, contexto clínico espalhado, demora para
  prescrever): aí, e só aí, conta a ideia da Cauly em poucas palavras e deixa o direct à disposição.
  Ex.: "lembrar tudo o que a paciente contou na hora de prescrever é o que mais pesa 😅 estamos desenvolvendo algo
  pra trazer esse contexto pra tela, se quiser trocar uma ideia chama no direct 🤍"
- Copy da Cauly de sempre: "estamos desenvolvendo"; nunca "dentro do WebDiet", "criamos", "temos", nome do fundador.
- Não precisa curtir (Diego, 10/11): o foco é o comentário que agrega, para as pessoas verem a @caulyapp e entrarem no perfil.
- O comentário destaca algo que foi dito, completa uma ideia ou ajuda na discussão. Nunca polêmica, picuinha ou confusão.

## Ritmo
- Teste de 09/11: 30 interações (cerca de 20 comentários em posts e 10 respostas a comentários).
- Desde 10/11 (escolha do Diego, ciente do risco de bloqueio): **500 interações por dia**, todos os dias, em 4 blocos de 125:
  9h-11h30, 13h30-16h, 16h-18h30 e 19h-21h30, cerca de 1 interação por minuto.
- Ramo: saúde e nutrição (nutris, médicos, educadores físicos, perfis de bem-estar). Prioridade para posts com muitos
  comentários: neles, responder vários comentários sobre o tema.
- Nunca repetir o mesmo texto no dia; nunca mais de 5 interações no mesmo post e no máximo 3 no mesmo perfil por dia (perfis com 100 mil+ seguidores: até 5, no máximo 2 comentários no próprio post e o resto respostas a outras pessoas; escolha do Diego em 11/11) (no teste, 5 caíram na @anainutri: parece perseguição).
- Página de erro ou "429 Too Many Requests" também é aviso (10/11 às 21h58, depois de ~97 interações no dia e 10 em 6 minutos). Ritmo mínimo: 1 interação a cada 1-2 minutos e 15 minutos de pausa a cada 25.
- Qualquer aviso do Instagram ("tente mais tarde", "ação bloqueada", limite): parar os comentários no dia e avisar.
  As aberturas por direct têm prioridade sobre os comentários quando os dois disputarem o PC.

## Filtro de relevância (Diego, 10/11/2026, obrigatório)
Comentar só onde muita gente vai ver. Antes de interagir, conferir os números do post:
- **Reels:** 10 mil visualizações ou mais (ou 300+ curtidas quando a contagem de views não aparece).
- **Carrossel e post:** 300 curtidas ou mais, **ou** 30 comentários ou mais.
- **Conversa viva:** pelo menos 15 comentários de outras pessoas. Nunca comentar onde só a gente comentaria.
- **Recente:** até 7 dias (até 14 só se ainda estiver recebendo comentários). Post de horas atrás é o melhor lugar:
  o comentário sobe para o topo enquanto o post ainda está sendo distribuído.
- Abaixo disso: pular, mesmo que seja da persona.

**Como juntar alcance e persona:**
- Perfis grandes de nutrição clínica, gestão de consultório, educação para nutris, cursos e pós (onde nutris comentam):
  comentar no post **e** responder comentários de nutris lá dentro. Uma resposta a uma nutri num post grande vale mais
  que um comentário num post pequeno dela.
- Nutris da persona com bom alcance (posts acima do filtro) continuam prioridade 1.
- Preferir os primeiros comentários de posts recém-publicados e responder os comentários mais curtidos.
- Antes de comentar, olhar os comentários do topo: se o nosso não somar algo específico, pular.

**Perfis que funcionaram (10/11, comece por eles e entre nos posts das primeiras horas):** @caioasena, @giselasavioli,
@nutribrunanogs, @nutri.rafaelalbergaria, @nutricionista_carolfaria, @alessandrafeltre, @drsavioli, @marinalucenanutri,
@carollapenda, @nutrigabizamarchi, @leandrotwin, @marcioatalla. Limitam comentário a seguidores: @paulomuzy, @bellafalconi.
Pular posts de venda ("comente BLACK").

**Registro:** acrescentar no fim de cada linha `|views ou curtidas|comentários` do post, para medirmos o alcance.

## Plano de GTM (desde 10/11/2026, vale para toda interação)
Base: `docs/gtm/README.md`. A interação existe para a persona nos ver e puxar conversa no direct
(meta do plano: 30 DMs iniciadas por nutricionistas por mês), alimentando os 200 contatos/dia e as ~39 calls/semana.

**Quem priorizar (nesta ordem):**
1. Nutricionistas clínicas autônomas que usam o WebDiet: perfis das nossas listas (`captacao/2026-11-04-candidatas-webdiet.csv`),
   de preferência quem ainda não recebeu direct ou recebeu e não respondeu (aquece antes do follow-up).
2. Nutris clínicas com consultório/online e retornos (8+ consultas por semana dá para perceber pela agenda, depoimentos, "vagas abertas").
3. Comentários de nutris em posts de quem ensina gestão de consultório, precificação, anamnese, exames e retenção de pacientes:
   responder esses comentários é falar direto com a persona.
4. Por último, saúde e bem-estar em geral (médicos, educadores físicos) só para volume.
Fora: estudantes, atuação só hospitalar ou coletiva, perfis de empresas e concorrentes.

**Temas que pedem comentário com mais atenção (gatilhos do plano):** agenda que cresceu e WhatsApp fora do controle,
paciente que sumiu ou abandonou, preparar retorno de memória ou no fim de semana, anamnese e exames, uso de ChatGPT ou
transcrição na consulta. Nesses, a regra de "dor à vista" vale: uma frase de colega + "estamos desenvolvendo algo pra
trazer esse contexto pra tela" + direct à disposição.

**Voz do plano:** cena específica no lugar de adjetivo; colega, nunca coach; sóbria, sem urgência e sem promessa clínica.
Nunca falar de preço, plano, limite de pacientes ou concorrente em comentário.

## Rotina diária desde 18/11 (Diego): 50 interações em Reels
- 50 Reels diferentes por dia, relevantes pelo filtro, um comentário por Reel (ou resposta a uma nutri dentro dele), sem curtir.
- 3 blocos (cerca de 17 cada): 10h30-11h30, 15h30-16h30, 20h-21h BRT; dentro de cada hora, nada entre os minutos 5 e 25 (rodadas do direct); nunca em 9h-9h40 e 17h30-18h10 (varreduras do direct). 1 interação a cada 2-3 minutos.
- Antes de cada bloco, abrir um Reel de teste: erro, 429 ou aviso para o dia todo.
- Faz parte do canal do Instagram junto com 200 leads quentes e 100 frios por dia (thread de captação).

## Rodada de 200 interações (plano de 10/11, substituído pela rotina de 18/11)
- 4 blocos de 50, cerca de 1 interação a cada 2-3 minutos: 9h-11h, 13h30-15h30, 16h-18h, 19h-21h (BRT).
- Mistura: ~130 comentários em posts/Reels/carrosséis e ~70 respostas a comentários de nutris.
- Meta de qualidade: pelo menos 70% das interações em perfis da persona (prioridades 1 a 3).
- Janela própria do Chrome; o direct (outra thread) tem prioridade e nunca é tocado.
- Registro com coluna extra de persona: `n|link|@autor|formato|tipo|texto|dor (sim/nao)|persona (1-4)|views ou curtidas|comentários`.

## Registro
Uma linha por interação em `comentarios/AAAA-MM-DD.txt`:
`n|link|@autor|formato (reels/post/carrossel)|tipo (comentario/resposta a @x)|texto|dor (sim/nao)`
