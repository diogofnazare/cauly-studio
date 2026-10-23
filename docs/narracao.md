# Narração — como gerar a voz e colocar no vídeo

O vídeo já tem tudo pronto para receber a voz: legendas, cortes e mixagem se ajustam sozinhos ao áudio.
Você só precisa de **um arquivo de áudio com a narração inteira, com uma pausa clara entre as frases**.

## 1. Escolha de onde vem a voz

| Opção | Custo | Pode usar em post da Cauly? | Qualidade |
|---|---|---|---|
| **Sua própria voz** (celular, lugar silencioso) | grátis | sim | a mais autêntica; recomendada no roteiro |
| **ElevenLabs, plano pago** (qualquer plano pago) | assinatura | sim (licença comercial) | alta, muitas vozes pt-BR |
| ElevenLabs, plano gratuito | grátis | **não** — sem licença comercial e exige crédito "elevenlabs.io" no título | alta, só para testes internos |
| Kokoro local (já instalado aqui) | grátis | sim (Apache-2.0) | testada e reprovada para este vídeo |

O estúdio Cauly Video Studio já tem integração com ElevenLabs (`config/voice-library.json`). Se a conta de vocês
for paga, use-a.

## 2. Texto para gerar (cole exatamente assim no ElevenLabs)

Modelo: Eleven Multilingual v2 (ou o mais novo multilíngue). Voz: biblioteca de vozes filtrada por
Português (Brasil), tom calmo de narração. Ajustes de partida: estabilidade ~50%, similaridade ~75%, estilo
0–15%, velocidade 0,95. As marcas `<break>` criam as pausas que a ferramenta usa para cortar as frases.

```
Lanche. Você anotou isso na consulta. Lanche o quê?
<break time="0.8s" />
Enquanto você escreve, a paciente continua falando. E o que ela disse fica pelo caminho.
<break time="0.8s" />
Na hora de prescrever, sobra um papel sem contexto.
<break time="0.8s" />
Com a Cauly, sua atenção fica na paciente.
<break time="0.8s" />
A consulta é transcrita em tempo real, palavra por palavra.
<break time="0.8s" />
Depois, o Resumo clínico organiza o que foi dito, para você revisar. Até o lanche: sem lanche no trabalho, fome à tarde.
<break time="0.8s" />
O que ela disse fica guardado. Cauly.
```

Se a voz ler "Cauly" errado, troque por "Cáuli" só no texto da voz (a legenda continua "Cauly").
Gravando no celular: leia uma frase por vez, conte até dois entre as frases.

## 3. Colocar no projeto

Salve o arquivo (mp3, wav ou m4a) em `assets/audio/` e rode:

```
python engine/tools/importar_voz.py assets/audio/SEU-ARQUIVO.mp3 briefs/2026-10-22-transcricao-broll.json \
  --also briefs/2026-10-22-transcricao-demo.json --out assets/audio/transcricao-voz --label "ElevenLabs · <nome da voz>"

python engine/render.py video templates/video-narrado    --data briefs/2026-10-22-transcricao-broll.json --out out/transcricao-broll.mp4 --audio assets/audio/transcricao-voz.wav
python engine/render.py video templates/transcricao-demo --data briefs/2026-10-22-transcricao-demo.json  --out out/transcricao-demo.mp4  --audio assets/audio/transcricao-voz.wav
```

A ferramenta corta nas pausas, encaixa cada frase na sua batida (acelera no máximo 1,12x a frase que não couber),
grava `transcricao-voz.wav`/`.mp3`/`.json` e atualiza os tempos das legendas nos dois briefs.
Adicione `--music assets/audio/trilha.mp3` no render para trilha: ela abaixa sozinha sob a voz.

## 4. Gravou mais de um take? Monte com o melhor de cada

1. Transcreva os takes (Whisper local, sem internet além do download do modelo no GitHub):
   `python engine/tools/transcrever_takes.py take-A.mp3 take-B.mp3` — ver `engine/tools/montar_narracao.py` para o formato da seleção.
2. Escreva `assets/audio/gravacoes/selecao-<video>.json` com take/início/fim de cada frase (exemplo real:
   `selecao-transcricao.json`).
3. `python engine/tools/montar_narracao.py assets/audio/gravacoes/selecao-<video>.json --out assets/audio/<video>-narracao-editada.wav`
   (encurta pausas longas, limpa ruído leve, comprime de leve) e depois o `importar_voz.py` do passo 3 com `--min-silence 0.6`.
