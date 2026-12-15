"""Agente de respostas do direct: escolhe a jogada pela última mensagem dela e escreve o rascunho
com 2 horários livres da agenda (seg-sex 9h-18h, fora do almoço 11h30-13h30).

O rascunho escrito pela leitura da conversa (rascunho_fu) sempre vale mais que este; este é o
rascunho do playbook, para nenhuma resposta ficar sem texto.

  python respostas.py horarios            mostra os próximos horários livres
  python respostas.py teste "texto dela"  mostra a jogada e o rascunho para uma mensagem
"""
import hashlib, json, os, re, sys
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
PLAYBOOK = os.path.join(AQUI, "respostas.json")
AGENDA = os.path.join(AQUI, "agenda.json")   # horários ocupados da agenda da Cauly (ocupados: [[inicio, fim]], fixos)
try:
    from zoneinfo import ZoneInfo
    BRT = ZoneInfo("America/Sao_Paulo")
except Exception:  # Windows sem tzdata
    BRT = timezone(timedelta(hours=-3))

DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]


def carregar_playbook():
    try:
        return json.load(open(PLAYBOOK, encoding="utf-8"))
    except (OSError, ValueError):
        return {"jogadas": [], "agenda": {}}


def carregar_agenda():
    try:
        return json.load(open(AGENDA, encoding="utf-8"))
    except (OSError, ValueError):
        return {"ocupados": [], "fixos": []}


def _hm(s):
    h, m = s.split(":")
    return int(h) * 60 + int(m)


def _ocupado(ini, fim, ocupados):
    return any(ini < b and a < fim for a, b in ocupados)


def ocupados(cs=None, ag=None, de=None, ate=None):
    """Intervalos ocupados: agenda.json + reuniões já marcadas no CRM + compromissos fixos semanais."""
    ag = ag or carregar_agenda()
    out = []
    for a, b in ag.get("ocupados", []):
        out.append((datetime.fromisoformat(a).replace(tzinfo=BRT), datetime.fromisoformat(b).replace(tzinfo=BRT)))
    for c in (cs or {}).values():
        r = c.get("reuniao_em")
        if r and len(r) >= 16:
            ini = datetime.strptime(r[:16], "%Y-%m-%d %H:%M").replace(tzinfo=BRT)
            out.append((ini, ini + timedelta(minutes=30)))
    if de and ate:
        d = de.date()
        while d <= ate.date():
            for f in ag.get("fixos", []):   # {"dia": 1, "inicio": "09:00", "fim": "10:00", "nome": "Produto"}
                if d.weekday() == f["dia"]:
                    base = datetime(d.year, d.month, d.day, tzinfo=BRT)
                    out.append((base + timedelta(minutes=_hm(f["inicio"])), base + timedelta(minutes=_hm(f["fim"]))))
            d += timedelta(days=1)
    return out


def horarios_livres(cs=None, agora=None, pb=None, a_frente=None):
    """Todos os blocos livres nos próximos dias úteis da regra."""
    pb = pb or carregar_playbook()
    r = dict(pb.get("agenda") or {})
    if a_frente:
        r["dias_a_frente"] = a_frente
    agora = agora or datetime.now(BRT)
    passo = r.get("bloco_min", 30)
    cedo = agora + timedelta(hours=r.get("antecedencia_horas", 2))
    dias, d = [], agora.date()
    while len(dias) < r.get("dias_a_frente", 2) + 1:
        if d.weekday() in r.get("dias", [0, 1, 2, 3, 4]):
            dias.append(d)
        d += timedelta(days=1)
    occ = ocupados(cs, de=datetime(dias[0].year, dias[0].month, dias[0].day, tzinfo=BRT),
                   ate=datetime(dias[-1].year, dias[-1].month, dias[-1].day, 23, tzinfo=BRT))
    al = [_hm(x) for x in r.get("almoco", ["11:30", "13:30"])]
    out = []
    for d in dias:
        base = datetime(d.year, d.month, d.day, tzinfo=BRT)
        m = _hm(r.get("inicio", "09:00"))
        while m + passo <= _hm(r.get("fim", "18:00")):
            ini, fim = base + timedelta(minutes=m), base + timedelta(minutes=m + passo)
            if not (m < al[1] and al[0] < m + passo) and ini >= cedo and not _ocupado(ini, fim, occ):
                out.append(ini)
            m += passo
    return out


def falar(dt, agora=None):
    agora = agora or datetime.now(BRT)
    dia = "hoje" if dt.date() == agora.date() else "amanhã" if dt.date() == agora.date() + timedelta(days=1) else DIAS[dt.weekday()]
    hora = f"{dt.hour}h" + (f"{dt.minute:02d}" if dt.minute else "")
    return f"{dia} às {hora}"


def duas_opcoes(chave, livres, agora=None):
    """Duas opções em dias diferentes (uma de manhã, outra à tarde quando der). A escolha varia pelo @,
    para pessoas diferentes não receberem o mesmo horário no mesmo dia."""
    if not livres:
        return []
    n = int(hashlib.md5(chave.encode()).hexdigest(), 16)
    dias = sorted({x.date() for x in livres})
    d1 = [x for x in livres if x.date() == dias[0]]
    d2 = [x for x in livres if x.date() == dias[1]] if len(dias) > 1 else []
    manha = [x for x in d1 if x.hour < 12] or d1
    a = manha[n % len(manha)]
    tarde = [x for x in (d2 or d1) if x.hour >= 14 and x != a] or [x for x in (d2 or d1) if x != a]
    if not tarde:
        return [a]
    return [a, tarde[(n // 7) % len(tarde)]]


def texto_opcoes(op, agora=None):
    if len(op) == 2 and op[0].date() == op[1].date():
        return falar(op[0], agora) + " ou " + falar(op[1], agora).split(" às ", 1)[1].join(["às ", ""])
    return " ou ".join(falar(x, agora) for x in op)


# ------------------------------------------------------------ leitura da última mensagem dela
R = {
    "dentro": r"dentro do web ?diet|parceria|é do web ?diet|e do web ?diet|integra",
    "quem": r"s[aã]o novos|quem s[aã]o|com quem (eu )?falo|quem (é|e) voc|é rob[oô]|e rob[oô]",
    "preco": r"quanto (custa|é|e|fica)|valor|pre[cç]o|mensalidade|assinatura",
    "whatsapp": r"whats|zap|wpp|meu n[uú]mero",
    "sem_tempo": r"sem tempo|agenda (est[aá] )?cheia|corrid|n[aã]o consigo agora|beb[eê]|depois eu vejo|mais pra frente",
    "o_que_e": r"o que (seria|é|e)\b|como funciona|qual (seria )?o app|qual (é|e) o app|explica|do que se trata|seria o que",
}
DIA_RE = r"(hoje|amanh[aã]|segunda|ter[cç]a|quarta|quinta|sexta)"
HORA_RE = r"(\d{1,2})\s*(?:h|:)\s*(\d{2})?|(\d{1,2})\s*horas"


def ultima_dela(c):
    dela = [m for m in c.get("trecho") or [] if m.get("de") == "ela"]
    return (dela[-1].get("t") if dela else "") or ""


def proposta(txt, agora=None):
    """Lê 'quinta às 14h', 'amanhã 10:30', 'segunda de manhã'. Devolve (datetime ou None, tem_proposta)."""
    agora = agora or datetime.now(BRT)
    t = txt.lower()
    md, mh = re.search(DIA_RE, t), re.search(HORA_RE, t)
    if not md and not mh and not re.search(r"de manh[aã]|à tarde|a tarde|pela manh[aã]|pela tarde", t):
        return None, False
    d = agora.date()
    if md:
        w = md.group(1)
        if w.startswith("amanh"):
            d = d + timedelta(days=1)
        elif w != "hoje":
            alvo = ["segunda", "terça", "quarta", "quinta", "sexta"].index(w.replace("terca", "terça"))
            d = d + timedelta(days=(alvo - d.weekday()) % 7 or 7)
    if not mh:
        return None, True
    h = int(mh.group(1) or mh.group(3))
    m = int(mh.group(2) or 0)
    if h < 8:
        h += 12
    return datetime(d.year, d.month, d.day, h, m, tzinfo=BRT), True


def jogada(c):
    s = " ".join(c.get("sinais") or [])
    if "automatica" in s or "auto_resposta" in s:
        return None
    if "outra_plataforma" in s or "software_proprio" in s:
        return "outra_plataforma"
    if "nao_nutri" in s:
        return "estudante"
    if "sem_interesse" in s:
        return "sem_interesse"
    t = ultima_dela(c).lower() or (c.get("resumo") or "").lower()
    if proposta(t)[1] and not re.search(r"o que|como funciona|qual", t) or re.search(r"podemos (tentar )?marcar|pode ser (na|no|às|as)", t):
        return "horario_proposto"
    for j, rx in R.items():
        if re.search(rx, t):
            return j
    return "sim"


def rascunho(c, cs=None, agora=None, pb=None, livres=None):
    """{'jogada', 'texto', 'opcoes', 'passa_para_diego', 'motivo'} para quem está esperando resposta."""
    pb = pb or carregar_playbook()
    agora = agora or datetime.now(BRT)
    j = jogada(c)
    if not j:
        return None
    J = next((x for x in pb["jogadas"] if x["id"] == j), None)
    if not J:
        return None
    livres = livres if livres is not None else horarios_livres(cs, agora, pb)
    n = int(hashlib.md5(c["h"].encode()).hexdigest(), 16)
    op = duas_opcoes(c["h"], livres, agora)
    textos = J.get("textos") or []
    if j == "horario_proposto":
        dt, _ = proposta(ultima_dela(c), agora)
        md = re.search(DIA_RE, ultima_dela(c).lower())
        if not dt and md:   # propôs o dia sem hora: duas opções nesse dia
            dia = proposta(ultima_dela(c).lower() + " 9h", agora)[0]
            nesse = [x for x in horarios_livres(cs, agora, pb, a_frente=7) if dia and x.date() == dia.date()]
            if nesse:
                manha = [x for x in nesse if x.hour < 12] or nesse
                tarde = [x for x in nesse if x.hour >= 14 and x not in manha[:1]]
                op = [manha[n % len(manha)]] + ([tarde[(n // 7) % len(tarde)]] if tarde else [])
                return {"jogada": j, "texto": "Pode ser sim. " + texto_opcoes(op, agora)[0].upper() + texto_opcoes(op, agora)[1:] + "?",
                        "opcoes": [x.strftime("%Y-%m-%d %H:%M") for x in op], "passa_para_diego": False}
        if dt:
            livre = any(x == dt or (x <= dt < x + timedelta(minutes=30)) for x in horarios_livres(cs, agora, pb, a_frente=7))
            textos = J["textos_livre"] if livre else J["textos_ocupado"]
            if livre:
                return {"jogada": j, "texto": textos[0].replace("{quando}", falar(dt, agora)), "horario": dt.strftime("%Y-%m-%d %H:%M"),
                        "passa_para_diego": False}
    if not textos:
        return {"jogada": j, "texto": "", "passa_para_diego": True, "motivo": J.get("motivo", "")}
    t = textos[n % len(textos)]
    if "{opcoes}" in t:
        if not op:
            return {"jogada": j, "texto": "", "passa_para_diego": True, "motivo": "sem horário livre nos próximos dias"}
        t = t.replace("{opcoes}", texto_opcoes(op, agora))
    return {"jogada": j, "texto": t, "opcoes": [x.strftime("%Y-%m-%d %H:%M") for x in op] if "{opcoes}" in (textos[n % len(textos)]) else [],
            "passa_para_diego": bool(J.get("passa_para_diego")), "motivo": J.get("motivo", "")}


def resultados_jogadas(cs):
    """Por jogada: quantas respostas saíram, quantas pessoas responderam depois e quantas marcaram reunião.
    Uma resposta enviada é registrada em fus com n='resp:<jogada>'."""
    out = {}
    for c in cs.values():
        for f in c.get("fus") or []:
            if not f.get("n", "").startswith("resp:"):
                continue
            j = f["n"][5:]
            r = out.setdefault(j, {"jogada": j, "enviadas": 0, "responderam": 0, "reunioes": 0})
            r["enviadas"] += 1
            if c.get("ultima_de") == "ela" and (c.get("ultima_em") or "") >= f["em"]:
                r["responderam"] += 1
            if c.get("etapa") in ("reuniao", "reuniao_feita"):
                r["reunioes"] += 1
    return sorted(out.values(), key=lambda r: -r["enviadas"])


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "horarios":
        for x in horarios_livres()[:30]:
            print(x.strftime("%a %d/%m %H:%M"), "-", falar(x))
    elif len(sys.argv) > 3 and sys.argv[1] == "segunda":
        # 2ª mensagem (regra do Diego, 11/11): python respostas.py segunda @perfil "texto dela"
        # Imprime ENVIAR|jogada|texto, HUMANO|jogada|motivo ou IGNORAR|motivo.
        pb = carregar_playbook()
        sm = pb.get("segunda_mensagem", {})
        h = sys.argv[2].lstrip("@")
        try:
            import contatos as C
            cs = C.carregar()
        except Exception:
            cs = {}
        c = dict(cs.get(h) or {"h": h})
        c["trecho"] = (c.get("trecho") or []) + [{"de": "ela", "t": sys.argv[3]}]
        c["sinais"] = list(c.get("sinais") or [])
        t3 = sys.argv[3].lower()
        if re.search(r"n[aã]o uso (o )?web ?diet|uso (o |a )?(dietbox|dietpro|nutrium|dietsystem|avanutri|outr[oa])|n[aã]o (trabalho|atendo) com (o )?web ?diet", t3):
            c["sinais"].append("outra_plataforma")
        elif re.search(r"n[aã]o tenho interesse|sem interesse|n[aã]o quero|n[aã]o, obrigad", t3):
            c["sinais"].append("sem_interesse")
        elif re.search(r"estudante|ainda (estou|t[oô]) na faculdade|n[aã]o sou nutri", t3):
            c["sinais"].append("nao_nutri")
        if re.search(r"resposta autom[aá]tica|mensagem autom[aá]tica|retornarei|em breve retorno|obrigad[ao] pelo contato", sys.argv[3], re.I):
            print("IGNORAR|resposta automática")
        else:
            j = jogada(c) or "sim"
            r = rascunho(c, cs or None, pb=pb)
            if j in sm.get("para_humano", []) or not r or r.get("passa_para_diego") or not r.get("texto"):
                print(f"HUMANO|{j}|{(r or {}).get('motivo') or 'fica com o Diego ou a Monize'}")
            else:
                print(f"ENVIAR|{j}|{r['texto']}")
    elif len(sys.argv) > 2 and sys.argv[1] == "teste":
        c = {"h": "teste", "trecho": [{"de": "ela", "t": sys.argv[2]}]}
        print(json.dumps(rascunho(c), ensure_ascii=False, indent=1))
    else:
        print(__doc__)
