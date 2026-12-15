# Cauly, conteúdo e captação: guia de passagem

Preparado em 15/12/2026 a pedido do Diego (fundador). Reúne o que foi construído de 25/10 a 15/12/2026 no estúdio de conteúdo da Cauly: marca, regras, modelos aprovados, sistema de roteiro, áudio, captação pelo direct e rotinas automáticas. Leia esta página primeiro; ela diz o que existe, onde está e o que ficou pendente.

## 1. A Cauly em quatro linhas

- **O que é:** uma camada de inteligência no dia a dia da nutricionista. Não é software nem serviço (tese completa em `02 Estrategia/tese.md`).
- **Para quem:** nutricionista clínica autônoma, formada há menos de 10 anos, 8 ou mais consultas por semana, que acompanha paciente por meses e hoje usa o WebDiet.
- **Sonho grande:** que nenhuma nutricionista precise prescrever sem conhecer a paciente inteira.
- **Perfil:** Instagram e Threads @caulyapp. Tudo é publicado no perfil da empresa.

## 2. O que todo conteúdo fala

Só três dores, e a nutricionista é a protagonista:
1. Não ter o contexto clínico da paciente na hora de prescrever.
2. A prescrição demora demais.
3. A paciente some entre uma consulta e outra.

A plataforma quase nunca aparece: a Cauly entra na logo do fim e no convite ("você também tem esse problema? a gente quer resolver isso", com chamada para o direct ou comentário com palavra-chave). Detalhes em `01 Marca e regras/escopo-dores.md`.

## 3. Regras que nunca quebram

- Português do Brasil, sem emoji, sem exclamação.
- Tom: a peça fala com "você" e a Cauly é "a gente". Nunca "a nutri" ou "toda nutri" no texto.
- Número sem fonte não entra. Concorrentes nunca são nomeados. Preço, planos e metas internas nunca em público.
- Roteiros sem nome de paciente ("a paciente", "outra paciente"). A nutricionista nunca narra a própria ação ("tô anotando", "tô gravando").
- Cores: base preta e branca, fonte principal preta. Verde e oliva só em destaque. Grifo sempre com fundo verde e texto branco, cantos levemente arredondados.
- Capa com gancho de no máximo 3 linhas. Uma camada de texto por vez; texto nunca encosta em imagem.
- Vídeos sem rosto. Fotos, música e efeitos só de fonte livre (Pexels, Pixabay sem Content ID) ou do time, com crédito registrado. Imagem de post publicado não volta em outro post.
- Só entram em vídeo os 68 sons aprovados um a um (`05 Audio`). Obturador de câmera é o som padrão de texto aparecendo.
- Conteúdo com voz ou imagem realista de IA precisa do rótulo de IA da Meta.
- Antes de dizer que está pronto, abrir e conferir cada PNG ou a contact sheet.

A lista completa, com o porquê de cada regra e o que já foi recusado, está em `09 Decisoes e reprovados`.

## 4. Mapa desta pasta

| Pasta | O que tem |
|---|---|
| 01 Marca e regras | brand.md, logo, cores (tokens.css), padrão UAU (régua de qualidade), guia de copy, ganchos, legendas e hashtags, área segura dos Reels |
| 02 Estrategia | Plano de GTM (interno), tese, estudo de dor e mercado, plano de rebranding do perfil, análises de referência (Figo Saúde, @matheusgobbi) |
| 03 Conteudo | Peças aprovadas por família: carrossel (modelos 1, 2 e 6, legenda amarela, linha contínua, manifesto, sonho grande), Reels (as oito das dores, completas e leves em 720p), stories de destaque e capas |
| 04 Roteiro e pautas | Sistema de roteiro (regras, método de cinco movimentos, persona, retenção), banca de ganchos e todas as pautas semanais do Radar de ideias |
| 05 Audio | Biblioteca de sons aprovados, com autor, link e licença em aprovados.json |
| 06 Captacao | Fluxo do direct, textos aprovados, follow-ups, indicação pós-call, guia de comentários e os materiais para nutris (guias em PDF) |
| 07 Rotinas automaticas | O que roda sozinho hoje e como assumir ou desligar |
| 08 Acervo de midia | Onde estão fotos, vídeos, músicas e referências, e como buscar |
| 09 Decisoes e reprovados | Linha do tempo das decisões do Diego e o que não repetir |

Arquivos com "INTERNO" no nome têm dados internos ou nomes de nutricionistas: não repassar para fora da empresa.

## 5. Onde o trabalho vive

- **Repositório `diogofnazare/cauly-studio`** (privado): é o sistema de produção. Marca, templates em código, motor de render, skills do agente, briefs, captação (CRM do direct) e pautas. **Atenção:** o ramo principal (main) hoje contém outro projeto (o postador da @garagemzerada). O sistema completo da Cauly foi reunido em 15/12/2026 no ramo `claude/project-thread-o8t6tp`. Comece por ele: `CLAUDE.md` explica tudo para o agente e `README.md` para a pessoa.
- **Repositório `diogofnazare/cauly-acervo`** (privado): fotos, vídeos, músicas, efeitos e referências, com `catalogo.json`. Ver `08 Acervo de midia`.
- **Repositório `diogofnazare/cauly-content-studio`**: só referência de marca e produto. Consultar, nunca importar código nem enviar nada.
- **Projeto "Cauly Content Studio" no Claude**: onde o trabalho foi feito, com memória das decisões. As instruções do projeto estão em `cauly-studio/projeto/INSTRUCOES-DO-PROJETO.md`.
- **Drive da Cauly**: conta contato@cauly.co (nunca a conta pessoal do Diego). Guia "82 de cada 100" e formulário da lista de espera estão lá.

## 6. Como uma peça é feita

pauta, roteiro (skill `roteiro`), revisão por três leitores (leitor frio, revisor de roteiro, leitora nutri), brief JSON, plano mostrado ao Diego, storyboard (vídeo), render em código, revisão quadro a quadro, correção, legenda conferida (`legenda.py checar`), entrega. Vídeos saem em duas versões: completa e leve em 720p.

Comandos principais (no cauly-studio, depois de `./setup.sh`):

```
python engine/render.py slides templates/carrossel-editorial --data briefs/X.json --outdir out/X --sheet
python engine/render.py video  templates/<familia> --data briefs/X.json --out out/X.mp4
python engine/tools/legenda.py checar briefs/X.json
python engine/tools/acervo.py buscar <termos>
```

Semana padrão no feed: 2 Reels e 2 estáticos (carrossel ou estático puro), mais stories e Threads.

## 7. Páginas publicadas (abrir com a conta do Diego no Claude)

Estratégia e método
- Estratégia de conteúdo e aquisição Cauly (apresentação): https://claude.ai/artifact/5pJGKgJrGfqAPFBz8NKuV5
- Roteiros da Cauly: diagnóstico, skills, referências e plano: https://claude.ai/artifact/NxYrrpHT3PaftqoAiXXJYG
- Quem é a nutri: dossiê do público: https://claude.ai/artifact/CoesYtNguWQGqHMm4F33oT
- Plano dos Reels: persona, dores e pauta: https://claude.ai/artifact/YN9VMS7YHhVjYK5RtGw2XW
- Ganchos e psicologia: 20 teses: https://claude.ai/artifact/ELwNfNTfLXcKPMvSsJDrNK
- Banca de ganchos: https://claude.ai/artifact/JotMyy4gmfsPRgF9BHSCMr
- Modelo de edição dos Reels: o que fica e o que muda: https://claude.ai/artifact/684Ge9UctNauP2T1Cbz6U5
- O que as nutris falam de cada ferramenta: https://claude.ai/artifact/SwdBfA24EybpND8HmRk4GY

Peças e validações
- Cinco carrosséis da legenda amarela (validados): https://claude.ai/artifact/FEkeMo359TpxhDC1gN7Lcf
- Prévia dos oito Reels: https://claude.ai/artifact/939fuCe4fN9PhJdSzmPbV2
- Post futuro: pilotos (linha contínua): https://claude.ai/artifact/3vdYgncMstuoHrotGwedpW
- Biblioteca de sons (votação): https://claude.ai/artifact/PGvowQptdageaz1ji2Kf5W

Captação
- Esteira do direct: como decide e o que muda: https://claude.ai/artifact/AR2qtegHGNkimtn4rrns6c
- Conversa automática no direct: fluxo, textos e follow-ups: https://claude.ai/artifact/TTte9MzzcxDRryLofVz7vc
- Fluxo do direct: https://claude.ai/artifact/HvzLDfNmjGBtQ67rv2EWse
- Growth da captação: novas fontes: https://claude.ai/artifact/CPUL9w1f9Kt7BHXgajMQ7N
- Painel de metas da captação: https://claude.ai/artifact/F5DdzcuSMLsFXSZj9mAd8s
- Quatro dores do consultório (guia): https://claude.ai/artifact/HM1Ms2w2NhDNk4Bnx8nsm3
- Monte sua semana (ferramenta para nutris): https://claude.ai/artifact/9kkBY5gWVmkQ5B8a2UmSZ3

Essas páginas são privadas do Diego; para outra pessoa abrir, ele precisa compartilhar cada uma.

## 8. Números de referência (até 18/11/2026)

- Metas do plano de GTM: 200 contatos por dia e 39 calls agendadas por semana.
- Cerca de 13% respondem à abertura e 1 em cada 5 que respondem agenda call.
- Call só conta como agendada com horário marcado e e-mail do convite confirmado, no dia em que foi agendada.
- Reels narrados só com IA tiveram 51 a 273 views e 7 a 9 s de tempo médio; os melhores tinham pessoa real. Por isso, desde 16/11, não se fazem mais vídeos só de narração de IA.

## 9. O que ficou em aberto

- Rebranding do perfil (bio, séries, destaques): plano pronto, decisões D1 a D9 do Diego pendentes.
- Modelo novo de carrossel "futurista" no nível Figo Saúde e Decade Wealth: pilotos feitos em 18/11, nenhum aprovado ainda.
- Peças das pautas de dezembro sem ok do Diego (R1 "O caderno de 2026", R4 "Antes de fechar o caderno"). Semana de 21 a 27/12 leve; feed volta em 4/1.
- Growth: Diego ainda precisa compartilhar o montador, aprovar as 4 respostas por dor e o texto da indicação, e gravar o vídeo para quem não marca call.
- Código de Ética do CFN (Res. 856/2026) entra em vigor em 23/01/2027: revisar peças e captação com ele.
- O sistema da Cauly precisa voltar para o main do cauly-studio (hoje está no ramo `claude/project-thread-o8t6tp`).
