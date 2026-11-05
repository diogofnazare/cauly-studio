---
name: imagem-ia
description: Gera no ChatGPT (pelo Chrome do Diego) a imagem específica que uma peça pede e que não existe em banco, como a foto do prato que a paciente manda no WhatsApp, o caderno com anotação em português, a agenda riscada ou a selfie da praia, e leva a imagem para o acervo. Use em post, carrossel e Reels sempre que a cena pedir algo concreto demais para Pexels.
---

# Imagem gerada no ChatGPT para a peça

Guia completo: `docs/imagens-ia.md`. Resumo do fluxo:

## 1. Decidir se é caso de IA
Ordem de preferência para cada imagem do roteiro:
1. **ChatGPT**: objeto ou cena específica da história (foto mandada no WhatsApp, papel com texto em português,
   foto de perfil fictícia, story, prato, conta, agenda). Desenho em código para isso está proibido desde 31/10/2026.
2. **Pexels**: pessoa e ambiente reais (nutri, consultório, praia), sem texto em inglês visível.
3. **Pinterest**: só referência de composição. Nunca entra na peça.

## 2. Escrever os prompts (um por imagem)
- Formato: vertical 2:3 para tela cheia ou foto de WhatsApp; quadrado para foto de perfil.
- Descreva a cena como foto de celular: objeto, lugar, luz, enquadramento, e o **texto exato em português** que deve aparecer.
- Sufixo fixo: "Foto realista, como tirada com celular, luz natural, sem logotipos, sem marcas d'água, todo texto
  visível em português do Brasil e escrito corretamente."
- Nada de horário no texto da imagem (post-it diz "Renata - retorno", não "Renata 14h"), marca real, rosto de pessoa
  conhecida ou número clínico que pareça dado real.
- Nomeie cada arquivo `rN-<assunto>.png` (N = número da peça na série).

## 3. Gerar pelo Chrome do Diego
- `start_remote_control` com as instruções: abrir chatgpt.com (já logado), conversa nova por imagem, colar o prompt,
  baixar o PNG na pasta temporária `C:\Users\Diogo Nazaré\Documents\nutrios\nutrios\cauly-ia-temp\`, mover da
  pasta Downloads se cair lá e apagar a cópia, listar os arquivos no fim. Autorizado pelo Diego em 27/10 e 31/10/2026.
- Enquanto a sessão roda, siga com voz, briefs e fotos de banco. Use placeholder com o mesmo nome no acervo para
  testar o layout (não comitar placeholder).

## 4. Trazer para o acervo e apagar do PC
1. `stop_remote_control` (devolve as ferramentas de pasta), depois `device_stage_files` da pasta temporária.
2. Abra cada PNG e confira: texto em português correto, sem logo, sem mão deformada, enquadramento serve à cena.
   Se errar, gere de novo só aquela.
3. `python3 engine/tools/acervo.py adicionar <png> --tipo foto --fonte ia --nome <nome> --tags ... --desc "<o que mostra>"`
   em `foto/ia/<série>/` e registre o prompt em `foto/ia/<série>/ORIGEM.md`.
4. `acervo.py salvar "msg"` e depois apague a pasta temporária no PC (pedir confirmação de exclusão).

## 5. Onde a imagem entra
- WhatsApp fiel: `{"k": "img", "src": "assets/acervo/foto/ia/<série>/<nome>.jpg", "txt": "legenda"}` e foto de
  perfil em `contato.foto` (ver `docs/whatsapp-replica.md`).
- Foto em tela cheia anotada à mão: cena `foto` do `reels-dinamico` (notas, carimbos, banners de notificação).
- Post e carrossel: como foto de fundo ou recorte, igual às do Pexels.
