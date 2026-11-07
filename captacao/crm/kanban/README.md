# CRM kanban do Instagram (@caulyapp)

Cada card é uma pessoa abordada no direct. As colunas são as etapas da conversa.

## Rodar em localhost

```
cd captacao/crm/kanban
python servidor.py          # abre em http://localhost:8765 (no Windows: py -3 servidor.py)
```

Só precisa de Python 3 (nada para instalar).

## Etapas

| Etapa | Quando |
|---|---|
| 1ª mensagem enviada | Mandamos a 1ª e ela não respondeu (resposta automática não conta) |
| Respondeu a 1ª | Ela respondeu e a gente ainda não mandou a 2ª. Card com a etiqueta "responder" |
| Sem resposta à 2ª | Mandamos a 2ª e ela não respondeu. Fica vermelho depois de 3 dias: hora do follow-up |
| Conversando | Ela respondeu à 2ª |
| Reunião marcada | Call combinada |
| Reunião feita / testando | Já conversou e está testando |
| Sem interesse | Disse que não quer, ou não é nutri |
| Não usa WebDiet | Usa outra plataforma. A plataforma citada aparece no card |
| Não entregue | O perfil não aceita mensagem |

## De onde vêm os dados

- `contatos.json`: gerado pela automação. Não editar à mão.
  - `python contatos.py montar` junta as filas de envio (`captacao/*-fila*.csv`).
  - `python contatos.py caixa relatorio.txt` aplica a leitura da caixa de entrada.
    Uma linha por conversa: `@|nome|n_nossas|n_dela|ultima_de (nos/ela)|AAAA-MM-DD|sinais|resumo`.
    Os sinais possíveis são `reuniao_marcada`, `reuniao_feita`, `quer_testar`, `interessada`, `sem_interesse`, `outra_plataforma:NOME`, `nao_nutri` e `automatica`.
  - `python contatos.py resumo` imprime o funil.
- `ajustes.json`: o que você muda no navegador (arrastar card, notas, próximo passo). Fica só na sua máquina e não vai para o git.
  - Seu ajuste vale sobre o automático.
  - Exceção: se a automação levar o card mais à frente no funil depois do seu ajuste, vale a automação. Por exemplo, você marcou "Respondeu a 1ª" e depois a leitura da caixa encontrou a reunião marcada.

O botão **Recarregar** faz `git pull` e lê o `contatos.json` novo que a automação publicou.

## Automação

Todo dia, a sessão na nuvem faz quatro coisas:

1. Pede ao Claude no PC uma leitura da caixa de entrada. A leitura só lê: não envia nem salva nada.
2. Aplica o relatório com `contatos.py caixa`.
3. Roda `contatos.py montar` para incluir os envios novos das filas.
4. Faz commit e push.
