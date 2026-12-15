# Agendamento no Instagram

Peça aprovada pelo Diogo → agendada no @caulyapp no horário da grade, com a legenda do `legenda.md`,
sem subir à mão no Meta Business Suite.

## Caminho escolhido (28/10/2026)
Meta Business Suite pelo Chrome do Diogo (Remote Control). Ele diz no thread qual peça e quando publicar.
1. `agendar.py checar <pasta>` para validar legenda e mídia.
2. Copiar os arquivos da peça para uma pasta temporária no PC dele (única exceção à regra de nada no PC).
3. No Business Suite: criar post, Instagram, subir os arquivos na ordem, colar a legenda do Instagram, agendar no dia e hora (Brasília).
4. Apagar a pasta temporária e mandar print da lista de agendados.

O Postiz abaixo fica como plano B, se o volume crescer.

## Comparação
| Caminho | Agenda sozinho | Carrossel e Reels | Arquivo no PC | Manutenção |
|---|---|---|---|---|
| **Postiz (nuvem)** | sim, nos servidores dele | sim | não | conta paga, uma chave de API |
| API do Instagram direta | não: alguém precisa publicar na hora certa | sim, mas a mídia precisa estar numa URL pública | não | app na Meta, token que expira, agendador próprio |
| Meta Business Suite pelo Chrome | sim | sim | **sim**: o upload passa pelo PC | frágil, depende da tela |

A sessão na nuvem é temporária, então o agendamento tem de morar fora dela: o Postiz guarda o post e publica
na hora, mesmo com tudo desligado.

## Configuração (uma vez, feita pelo Diogo)
1. @caulyapp como conta profissional (Empresa ou Criador).
2. Conta no Postiz (postiz.com), conectar Instagram (e Threads, se quiser).
3. Settings → Public API → gerar a chave; guardar como segredo `POSTIZ_API_KEY` no ambiente da nuvem.
4. Liberar na rede do ambiente os domínios do Postiz (`api.postiz.com` e o domínio de upload que ele usar).

## Uso
```
python engine/tools/agendar.py checar  <pasta-de-entrega>
python engine/tools/agendar.py agendar <pasta-de-entrega> --quando "2026-11-19 19:00" [--canais instagram,threads]
python engine/tools/agendar.py agendar <pasta-de-entrega> --quando "2026-11-19 19:00" --enviar
```
- A pasta é a da entrega: `slide-NN.png` (carrossel, 2 a 10) ou um `.mp4` completo (Reels; o `-720p` é ignorado).
- Legenda: seção `## Instagram` do `legenda.md`; Threads usa `## Threads` sem a linha `Tópico:`.
- `checar` barra exclamação, emoji, mais de 5 hashtags e legenda acima do limite.
- Sem `--enviar` nada sai do servidor. **Só usar `--enviar` com o ok explícito do Diogo para aquela peça e horário.**
- Cada envio fica em `agenda/agendados.jsonl`; depois de publicado, marcar `usado_em` das fotos no acervo.
- Horário sempre de Brasília.
