---
name: midia-por-fala
description: Escolhe e traz o vídeo, a foto ou a imagem de IA de cada cena de um Reels a partir do que a voz diz naquele trecho (padrão reels-broll). Use ao montar ou refazer qualquer Reels com b-roll, encaixe, polaroide ou fundo em vídeo.
---

# Mídia casada com a fala

Regra do Diego (07/11/2026): cada vídeo encaixado, foto e fundo em vídeo **ilustra literalmente** o que a voz diz
naquele trecho. Mídia "de clima" que serve para qualquer frase (luminária, janela, teclado) não entra. Pode buscar
na internet; não precisa ficar só no que o acervo já tem.

## 1. Lista de cenas (antes de buscar qualquer coisa)
Para cada cena do roteiro, uma linha em `briefs/reels-broll/<nome>.midia.md`:

| cena | o que a voz diz | o que a imagem mostra (literal) | formato | busca (inglês) | fonte |
|---|---|---|---|---|---|
| 1 | "Ela falou do remédio que toma" | mão tirando um comprimido da cartela | vídeo, fundo tingido | `taking pill hand`, `medicine blister` | Pexels vídeo |

- **Literal:** substantivo + ação da frase (remédio → comprimido na mão; café → xícara na mesa com o comprimido ao lado).
  Se a frase é abstrata ("a resposta ficou na consulta"), mostre o lugar ou o gesto (cadeira vazia do consultório, porta fechando).
- **Formato por função:** gancho e virada = vídeo em tela cheia tingido de musgo; meio = vídeo encaixado ou polaroide;
  conceito que não existe em banco (comprimido do lado da xícara com bilhete) = imagem de IA.
- No máximo um terço das cenas com b-roll; o resto é motion em código (folha escrita, pílulas, texto).

## 2. Ordem de busca
1. Acervo: `python3 engine/tools/acervo.py buscar <termos>`. Só reutilize se a imagem for literal para a frase
   e não estiver em peça publicada do mesmo tema (regra de não repetir fotos).
2. **Pexels vídeo** e **Pixabay vídeo** (licença livre, sem Content ID). Busque em inglês e em português.
3. **Pexels / Pixabay foto** para polaroides e retratos.
4. **Imagem de IA (ChatGPT, conta do Diego)** quando o banco não tem a cena exata. Siga a skill `imagem-ia`
   (fotografia realista, luz natural, sem texto, sem marca, mãos naturais). Nunca rosto de pessoa real.

A nuvem não baixa desses sites (proxy 403): o download passa pelo Chrome do Diego numa sessão Remote Control, numa
pasta temporária, sobe direto para o acervo (branch própria, depois merge) e a pasta é apagada no fim. Ver `baixar-midia`.

## 3. Critérios para aceitar um clipe ou foto
- Mostra a ação da frase nos primeiros 2 s do clipe (o encaixe fica 2 a 4 s na tela).
- Vertical 9:16 ou horizontal com o assunto no centro (o encaixe é 810×620 e corta as bordas).
- Mundo da nutricionista brasileira: consultório claro, mesa com comida de verdade, mulheres de 25 a 45 anos.
  Nada de jaleco de hospital, seringa, laboratório, código, gráfico de bolsa.
- Sem texto legível em outra língua, sem marca, sem tela de sistema, sem logotipo de app.
- Luz suave e cor neutra (o fundo em vídeo vai a preto e branco tingido de musgo; o encaixe fica em cor).
- Pessoa sem olhar para a câmera, sem pose de banco de imagem.
- Guardar 2 opções por cena; escolher olhando a contact sheet com o texto da cena ao lado.

## 4. Registro
Cada arquivo entra no acervo com `acervo.py adicionar ... --url <página de origem> --tags --desc` e o `.midia.md`
ganha a coluna "arquivo escolhido". Vídeo: corte o trecho útil (até 6 s, 1080 de largura, webm VP9) antes de subir.

## 5. Conferir na edição
Contact sheet do Reels com a frase de cada cena: se tapar o texto e a imagem sozinha não lembrar a frase, troque.
