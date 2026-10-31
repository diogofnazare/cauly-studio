# Imagens geradas no ChatGPT

Desde 31/10/2026 (pedido do Diego), toda imagem que a história pede e que não existe em banco é gerada no
ChatGPT pelo Chrome do Diego e entra no acervo. Vale para post, carrossel e Reels. A skill que executa o fluxo é
`.claude/skills/imagem-ia`.

## Quando usar

| Precisa de | Fonte |
|---|---|
| Foto que a paciente manda no WhatsApp (prato, porção no quiosque, ceia, pizza) | ChatGPT |
| Papel com texto em português (caderno, ficha de anamnese, plano alimentar, agenda, boletos) | ChatGPT |
| Foto de perfil de paciente fictícia, story, selfie | ChatGPT |
| Pessoa e ambiente reais (nutri no consultório, praia, festa de empresa) | Pexels |
| Ideia de composição | Pinterest, só referência |

Imagem desenhada em código para representar foto (o prato em SVG do WhatsApp) não é mais usada em peça nova.

## Prompt

Uma imagem por conversa. O prompt descreve a foto como se fosse tirada com o celular:

> Vertical. Vista de cima de uma mesa de consultório de nutricionista no Brasil: exames de sangue impressos (folha
> com os títulos 'Hemograma', 'Ferritina', 'Vitamina D'), um plano alimentar impresso com o título 'Plano alimentar',
> caneta, marca-texto verde e um post-it amarelo escrito à mão 'Renata - retorno'. Sem pessoas. Foto realista, como
> tirada com celular, luz natural, sem logotipos, sem marcas d'água, todo texto visível em português do Brasil e
> escrito corretamente.

Regras: texto exato entre aspas; nada de horário, marca, pessoa conhecida ou número que pareça dado clínico real;
vertical 2:3 para tela cheia e WhatsApp, quadrado para foto de perfil.

## Fluxo

1. Escrever os prompts junto com o brief (uma lista `rN-assunto.png`).
2. Remote Control no PC do Diego gera e baixa tudo na pasta temporária `cauly-ia-temp` (autorizada) e lista os arquivos.
3. Parar o Remote Control, trazer os PNGs com `device_stage_files`, revisar um por um.
4. `acervo.py adicionar ... --fonte ia` em `foto/ia/<série>/`, prompt registrado em `ORIGEM.md`, `acervo.py salvar`.
5. Apagar a pasta temporária no PC.

Enquanto as imagens não chegam, use placeholder com o mesmo caminho para montar e revisar o layout. O render final
só sai com a imagem real.

## Primeiro uso

Série "10 Reels dinâmicos" (31/10/2026, `briefs/2026-10-31-n01..n10`): 16 imagens em `foto/ia/reels-10/`
(mesa com exames, agenda riscada, caderno antigo, ficha de anamnese, plano com troca de peixe, pizza de sábado,
ceia de Natal, confraternização, celular nos livros, story da nutri, contas do mês, praia, porção no quiosque e
duas fotos de perfil).
