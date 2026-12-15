---
name: gerar-imagem
description: Gera fotos com IA no ChatGPT do Diogo (pelo Chrome dele) quando a peça precisa das MESMAS pessoas em várias imagens, como a conversa nutri-paciente do carrossel modelo 2, e o Pexels não tem uma sessão consistente. Use para "gerar imagem", "mesma pessoa em todas", "simular conversa", "cena de consulta".
---

# Gerar imagens no ChatGPT

Banco livre não entrega duas pessoas iguais em 10 a 14 quadros. Quando a peça depende de continuidade
(mesma nutri, mesma paciente, mesmo consultório), gere no ChatGPT do Diogo e traga para o acervo.
Fora desses casos, continue preferindo foto real (skill `baixar-midia`).

## 0. Antes de gerar
- Roteiro aprovado slide a slide. Liste os quadros: quem aparece, o plano e a emoção de cada um.
- Defina planos fixos. Para conversa no modelo 2:
  - **PLANO N**: a nutri falando, por cima do ombro desfocado da paciente (foto de cima).
  - **PLANO P**: a paciente respondendo, por cima do ombro desfocado da nutri (foto de baixo).
  - Formato 3:2 horizontal para as metades do modelo 2; 2:3 vertical para capa e fim.

## 1. Abrir o ChatGPT
- Use **Claude in Chrome** (o login do ChatGPT está no Chrome do Diogo; o navegador do app não tem conta).
- `tabs_context_mcp` → navegar para `https://chatgpt.com/` numa aba do grupo do Claude.
- **Uma conversa só por peça.** A consistência vem do histórico da conversa.

## 2. Primeira mensagem: a bíblia visual
Mande tudo numa mensagem só, **sem quebras de linha** (Enter envia no ChatGPT), com:
- PERSONAGENS fixos: idade, pele, cabelo, roupa, acessório de cada pessoa.
- CENÁRIO fixo: móveis, objetos na mesa, parede, planta, janela, hora do dia.
- ESTILO fixo: fotografia realista documental, 35mm, profundidade rasa, cores quentes levemente dessaturadas,
  granulação fina, sem texto, logo, marca ou tela legível, sem cara de banco de imagem ou de IA.
- ENQUADRAMENTOS (os planos acima) e "gere UMA imagem por vez".
- O pedido da imagem 1.

Exemplo usado no carrossel `2026-10-25-perguntas` (nutri ~34 anos, coque baixo, camisa de linho off-white;
paciente ~40 anos, cabelo ondulado nos ombros, suéter verde-oliva; mesa de madeira clara, caderno, copo d'água,
luz de janela no fim da tarde).

## 3. Gerar e baixar em fila (sem travar a ferramenta)
A chamada de JavaScript expira em 45 s e cada imagem leva 1 a 2 min. Rode a fila em segundo plano e consulte o log.

```js
window.__dl = async (name) => {               // baixa a última imagem gerada
  const imgs = [...document.querySelectorAll('main img')].filter(i => i.naturalWidth > 500);
  const im = imgs[imgs.length - 1], b = await (await fetch(im.src)).blob();
  const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
  return `${name} ${b.size} ${im.naturalWidth}x${im.naturalHeight}`;
};
// o botão "Parar" existe escondido no DOM: só conta se estiver visível
window.__busy = () => [...document.querySelectorAll('button[aria-label="Parar"], button[aria-label*="Stop"]')]
  .some(b => b.getBoundingClientRect().width > 0);
// o ChatGPT descarrega imagens antigas do DOM: compare a src da última imagem, não a contagem
window.__last = () => { const im = [...document.querySelectorAll('main img')].filter(i => i.naturalWidth > 500); return im.length ? im[im.length - 1].src : ''; };
window.__gen = async (prompt, name) => {
  const before = window.__last(), eds = document.querySelectorAll('.ProseMirror'), ed = eds[eds.length - 1];
  ed.focus(); document.execCommand('insertText', false, prompt);
  await new Promise(r => setTimeout(r, 800));
  document.querySelector('button[aria-label*="nviar"], button[aria-label*="Send"]')?.click();
  for (let i = 0; i < 75; i++) { await new Promise(r => setTimeout(r, 4000)); if (window.__last() !== before && !window.__busy()) break; }
  await new Promise(r => setTimeout(r, 3000));
  return window.__last() !== before ? await window.__dl(name) : `${name}: SEM IMAGEM`;
};
// fila: [[nome, prompt], ...]  →  depois consulte window.__log até aparecer "FIM"
window.__log = [];
(async () => { for (const [n, p] of jobs) { try { window.__log.push(await window.__gen(p, n)); } catch (e) { window.__log.push(n + ' ERR ' + e.message); } } window.__log.push('FIM'); })();
```
- Comece todo prompt da fila com: "Mantenha exatamente as mesmas duas pessoas, roupas, mesa, objetos e luz das
  imagens anteriores." e depois plano + emoção do quadro.
- Nomes: `cauly-<peça>-<nn>-<N|P|capa>.png`.
- Se o ChatGPT responder com texto em vez de imagem, ou pedir confirmação, leia a tela e responda antes de seguir.

## 4. Trazer, conferir e catalogar
- Igual à skill `baixar-midia` (passos 2 a 4): `device_list_dir` em Downloads → `device_stage_files` →
  contact sheet → olhar cada quadro.
- Reprovar e gerar de novo o quadro em que rosto, cabelo, roupa ou cenário mudaram, mão deformada, texto legível
  ou cara de IA. Peça o ajuste na mesma conversa citando o número da imagem.
- Catalogar: `acervo.py adicionar <arq> --tipo foto --fonte chatgpt --licenca "gerada por IA (ChatGPT) para a Cauly"
  --url <link da conversa> --tags ... --desc "..."`, depois `acervo.py salvar`.
- Apagar os `cauly-*` da pasta Downloads do Diogo (`device_request_delete_permission` + `rm`).

## Regras
- Pessoas geradas são fictícias: nunca descreva uma pessoa real nem peça semelhança com alguém.
- Nada de jaleco com logo, tela legível, receita ou texto na imagem: o texto da peça vem do template.
- A imagem nunca mostra a plataforma Cauly. Tela do produto só por recorte real (`"ui": true`).
