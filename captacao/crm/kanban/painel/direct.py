"""Lê a exportação de mensagens do Instagram (@caulyapp) e gera painel/direct.json, usado pelo painel.py.

  python painel/direct.py <pasta descompactada da exportação>   (a que contém your_instagram_activity/)

O zip tem dados pessoais: fica em /mnt/project-files, nunca no repositório. O direct.json só guarda contagens
por dia e o nome das calls agendadas. As conversas com as mensagens de cada etapa (e-mails trocados por [e-mail])
vão para /mnt/project-files/captacao/direct-conversas.json, que o painel.py usa para a lista de quem está em cada número.

Regras (Diego, 10/11/2026):
- Conversa iniciada: thread cuja 1ª mensagem é nossa, no dia dessa mensagem. Não entregue ("can't receive") não conta.
- Respondeu à 1ª: ela escreveu depois da nossa 1ª (resposta automática não conta).
- Recebeu a 2ª: mandamos mensagem depois dessa resposta. Respondeu à 2ª: ela escreveu depois da nossa 2ª.
- Call agendada: ela mandou o e-mail e depois respondemos "marcado / agendado / enviado / convite..."; conta no dia
  da nossa confirmação (painel/coleta-calls.md).
"""
import glob, json, os, re, sys
from datetime import datetime, timezone, timedelta

BRT = timezone(timedelta(hours=-3))
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "direct.json")
# conversas com as mensagens (dados pessoais): fora do git, na pasta do projeto; o painel.py lê daqui
CONVERSAS = os.environ.get("DIRECT_CONVERSAS", "/mnt/project-files/captacao/direct-conversas.json")
SEM_EMAIL = lambda t: EMAIL.sub("[e-mail]", t)
EMAIL = re.compile(r"[\w.+-]+ ?@ ?[\w-]+\.[a-zA-Z]{2,}[\w.]*")   # aceita "nome @gmail.com"
AUTO = re.compile(r"mensagem autom|resposta autom|obrigad[ao] (pelo|por) (seu )?contato|retornarei|em breve (te )?(retorno|responder)"
                  r"|hor[aá]rio de atendimento|no momento n[aã]o|agradeço (o|seu) contato|assim que poss[ií]vel", re.I)
CONF = re.compile(r"agendad|marcad|feito|combinad|confirmad|convite|invite|monize|te vejo|enviei|enviado|link"
                  r"|at[ée] (amanh|segunda|ter[çc]a|quarta|quinta|sexta|s[aá]bado|domingo|l[aá])", re.I)
NAO_ENTREGUE = re.compile(r"can't receive your message|não pode receber", re.I)


def _fx(s):
    try:
        return s.encode("latin1").decode("utf8")
    except Exception:
        return s


def threads(base):
    pastas = glob.glob(os.path.join(base, "**", "messages", "inbox", "*"), recursive=True) + \
             glob.glob(os.path.join(base, "**", "messages", "message_requests", "*"), recursive=True)
    for d in sorted(pastas):
        msgs, title = [], ""
        for f in sorted(glob.glob(os.path.join(d, "message_*.json"))):
            j = json.load(open(f, encoding="utf-8"))
            msgs += j["messages"]
            title = _fx(j.get("title", ""))
        msgs.sort(key=lambda m: m["timestamp_ms"])
        yield title, os.path.basename(d).rsplit("_", 1)[0], [{"nos": m["sender_name"] == "Cauly",
                       "ts": datetime.fromtimestamp(m["timestamp_ms"] / 1000, BRT).strftime("%Y-%m-%d %H:%M"),
                       "t": _fx(m.get("content") or "")} for m in msgs]


def analisar(m):
    def prox(i, nos, ok=lambda x: True):
        return next((j for j in range(i, len(m)) if m[j]["nos"] == nos and ok(m[j])), None)
    r1 = prox(1, False, lambda x: not AUTO.search(x["t"]))
    s2 = prox(r1 + 1, True) if r1 is not None else None
    r2 = prox(s2 + 1, False) if s2 is not None else None
    em = prox(0, False, lambda x: EMAIL.search(x["t"]) and "cauly" not in x["t"].lower())
    ag = prox(em + 1, True, lambda x: CONF.search(x["t"])) if em is not None else None
    ts = lambda i: m[i]["ts"] if i is not None else None
    marcas = {0: "1ª mensagem", r1: "respondeu à 1ª", s2: "2ª mensagem", r2: "respondeu à 2ª", em: "mandou o e-mail", ag: "nosso marcado"}
    marcas.pop(None, None)
    return {"r1": ts(r1), "s2": ts(s2), "r2": ts(r2), "email": ts(em), "agendado": ts(ag), "marcas": marcas,
            "fim": max([i for i in (r1, s2, r2, em, ag) if i is not None] + [0])}


def mensagens(m, a):
    """Sequência até a última etapa (mais 2 mensagens de contexto), com a etapa marcada em cada mensagem."""
    ate = min(len(m), a["fim"] + 3) if a["fim"] else 1
    return [["nos" if x["nos"] else "ela", x["ts"], SEM_EMAIL(x["t"])[:400], a["marcas"].get(i, "")] for i, x in enumerate(m[:ate])]


def main(base):
    dias, agendadas, email_sem_conf, fim, conversas = {}, [], [], "", []
    for title, slug, m in threads(base):
        if not m:
            continue
        fim = max(fim, m[-1]["ts"])
        if not m[0]["nos"]:
            continue
        a = analisar(m)
        dia = m[0]["ts"][:10]
        ne = any(NAO_ENTREGUE.search(x["t"]) for x in m)
        conversas.append({"nome": title, "slug": slug, "inicio": m[0]["ts"], "nao_entregue": int(ne),
                          **{k: a[k] or "" for k in ("r1", "s2", "r2", "email", "agendado")}, "msgs": mensagens(m, a)})
        if ne:
            dias.setdefault(dia, {}).setdefault("nao_entregues", 0)
            dias[dia]["nao_entregues"] += 1
            continue
        r = dias.setdefault(dia, {})
        for k, cond in (("conversas", True), ("respostas_coorte", a["r1"]), ("segunda_coorte", a["s2"]),
                        ("respostas2_coorte", a["r2"]), ("calls_coorte", a["agendado"])):
            if cond:
                r[k] = r.get(k, 0) + 1
        if a["agendado"]:
            agendadas.append({"nome": title, "agendado_em": a["agendado"], "email_em": a["email"], "inicio": m[0]["ts"]})
        elif a["email"]:
            email_sem_conf.append({"nome": title, "email_em": a["email"]})
    out = {"fonte": "exportação do Instagram @caulyapp", "ate": fim, "dias": dict(sorted(dias.items())),
           "agendadas": sorted(agendadas, key=lambda x: x["agendado_em"]),
           "email_sem_confirmacao": sorted(email_sem_conf, key=lambda x: x["email_em"])}
    with open(SAIDA, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    os.makedirs(os.path.dirname(CONVERSAS), exist_ok=True)
    with open(CONVERSAS, "w", encoding="utf-8") as fh:
        json.dump({"ate": fim, "conversas": conversas}, fh, ensure_ascii=False)
    return out


if __name__ == "__main__":
    o = main(sys.argv[1])
    print("direct.json até", o["ate"], "|", len(o["agendadas"]), "agendadas |",
          sum(d.get("conversas", 0) for k, d in o["dias"].items() if k >= "2026-11-01"), "conversas desde 01/11")
