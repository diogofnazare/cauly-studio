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
- Curte o post onde comentar.

## Ritmo
- Teste de 09/11: 30 interações (cerca de 20 comentários em posts e 10 respostas a comentários).
- Desde 10/11 (escolha do Diego, ciente do risco de bloqueio): **500 interações por dia**, todos os dias, em 4 blocos de 125:
  9h-11h30, 13h30-16h, 16h-18h30 e 19h-21h30, cerca de 1 interação por minuto.
- Ramo: saúde e nutrição (nutris, médicos, educadores físicos, perfis de bem-estar). Prioridade para posts com muitos
  comentários: neles, responder vários comentários sobre o tema.
- Nunca repetir o mesmo texto no dia; nunca mais de 5 interações no mesmo post e no máximo 3 no mesmo perfil por dia (no teste, 5 caíram na @anainutri: parece perseguição).
- Qualquer aviso do Instagram ("tente mais tarde", "ação bloqueada", limite): parar os comentários no dia e avisar.
  As aberturas por direct têm prioridade sobre os comentários quando os dois disputarem o PC.

## Registro
Uma linha por interação em `comentarios/AAAA-MM-DD.txt`:
`n|link|@autor|formato (reels/post/carrossel)|tipo (comentario/resposta a @x)|texto|dor (sim/nao)`
