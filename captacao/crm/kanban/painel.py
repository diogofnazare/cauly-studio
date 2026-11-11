"""Painel de metas da captação (plano de GTM: 200 conversas por dia, 39 calls agendadas por semana).

  python painel.py            gera painel.json nesta pasta, a partir do contatos.json
  python painel.py --resumo   também imprime o dia e a semana

Como cada número é contado (combinado com a thread de captação em 11/11/2026):
- Conversa iniciada no dia: contato com enviado_em naquele dia (ou primeiro_em, para conversas vindas da caixa),
  sem contar quem está em nao_entregue. Um nao_entregue lido no dia seguinte pode baixar o número de ontem.
- Call agendada no dia (REGRA do Diego, 10/11: horário aceito + e-mail do convite confirmado): o dia em que as duas
  coisas passaram a existir, email_confirmado_em (contatos.agendada). Sem e-mail confirmado não conta (sem_email).
  reuniao_marcada_em é o dia em que ela aceitou dia e hora. Reuniões anteriores ao campo
  ganham uma data estimada (a menor entre a 1ª leitura que achou a reunião e o dia da call) e saem com estimado=1.
  Remarcação não conta como novo agendamento.
- Call no dia: reuniao_em. Status: marcada, feita, nao_compareceu, desmarcou, remarcar; "a confirmar" quando a
  hora passou e ninguém registrou o resultado.
- Semana: segunda a domingo, horário de Brasília.
- Exportação do direct (painel/direct.json, gerado por painel/direct.py): quando existe, vale para os dias que ela
  cobre (até a data de "ate"): conversas, não entregues e o funil por coorte saem dela; calls agendadas = as do CRM
  mais as que só aparecem no direct (ligadas pelo nome). Depois dessa data, tudo vem do CRM.
"""
import json, os, re, sys, unicodedata
from datetime import date, datetime, timedelta, timezone

import contatos as C

META_DIA = 200
META_SEMANA = 39
BRT = timezone(timedelta(hours=-3))
SAIDA = os.path.join(C.AQUI, "painel.json")
SAIDA_DET = os.path.join(C.AQUI, "painel", "detalhe.json")   # tem mensagens: fora do git (.gitignore)
CONVERSAS = os.environ.get("DIRECT_CONVERSAS", "/mnt/project-files/captacao/direct-conversas.json")
INICIO = date(2026, 11, 1)   # o painel começa aqui (pedido do Diego, 10/11)
DIAS_PT = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]


def _d(s):
    return date.fromisoformat(s[:10]) if s and len(s) >= 10 else None


def _brt(iso_utc):
    try:
        return datetime.strptime(iso_utc, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(BRT).date()
    except (TypeError, ValueError):
        return None


def marcada_em(c):
    """(data, estimado) do agendamento da call."""
    if c.get("reuniao_marcada_em"):
        return _d(c["reuniao_marcada_em"]), 0
    cands = [_brt(h.get("em")) for h in c.get("historico", []) if h.get("etapa") in ("reuniao", "reuniao_feita")]
    cands = [x for x in cands if x]
    call = _d(c.get("reuniao_em"))
    if call:
        cands.append(call)
    return (min(cands), 1) if cands else (None, 0)


def _norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return " ".join("".join(ch if ch.isalnum() else " " for ch in s).split())


def direct():
    arq = os.path.join(C.AQUI, "painel", "direct.json")
    if not os.path.exists(arq):
        return None
    with open(arq, encoding="utf-8") as fh:
        return json.load(fh)


def _apelidos():
    """Nome da conversa no direct -> @ no CRM, quando o nome do perfil não tem o nome dela (painel/apelidos.json)."""
    arq = os.path.join(C.AQUI, "painel", "apelidos.json")
    return json.load(open(arq, encoding="utf-8")) if os.path.exists(arq) else {}


def so_no_direct(dx, crm_ag):
    """Calls agendadas no direct que não estão no CRM. crm_ag: [(dia, nome, @)] das agendadas do CRM."""
    livres = list(crm_ag)
    extras = []
    ap = _apelidos()
    for a in dx.get("agendadas", []):
        dia, t = a["agendado_em"][:10], _norm(a["nome"])
        par = next((x for x in livres if ap.get(a["nome"]) == x[2]), None) or \
              next((x for x in livres if x[0] == dia and _norm(x[1]).split()[:1] and
                    all(w in t.split() for w in _norm(x[1]).split()[:2])), None)
        if par is None and t == "usuario do instagram":   # perfil apagado: liga com uma do CRM no mesmo dia
            par = next((x for x in livres if x[0] == dia and not any(_norm(x[1]) in _norm(b["nome"]) for b in dx["agendadas"])), None)
        if par:
            livres.remove(par)
        else:
            extras.append(a)
    return extras


def coorte_crm(c):
    """(respondeu à 1ª, recebeu a 2ª, respondeu à 2ª, agendou) pelo CRM, mesmas regras do funil do CRM.
    2ª mensagem = a nossa depois que ela respondeu à 1ª; respondeu à 2ª = escreveu depois dela (contagens, não a ordem exata)."""
    reu = ("reuniao", "reuniao_feita")
    et = c.get("etapa") or ""
    r1 = bool(((c.get("n_dela") or 0) >= 1 and et != "enviada") or et in reu)
    s2 = r1 and ((c.get("n_nossas") or 0) >= 2 or (C.RANK.get(et) or -1) >= 2 or et in reu)
    r2 = s2 and ((c.get("n_dela") or 0) >= 2 or et in ("conversando",) + reu)
    return r1, bool(s2), bool(r2), bool(C.agendada(c))


def _par_direct(c, por_slug, por_nome, linhas):
    """A conversa do direct de um contato do CRM: pelo @ (a pasta da exportação às vezes é o @) ou pelo nome, se único."""
    k = _norm(c["h"]).replace(" ", "")
    if k in por_slug:
        return por_slug[k]
    ap = [n for n, h in _apelidos().items() if h == c["h"]]
    lst = [i for i, L in linhas.items() if L["fonte"] == "direct" and L["nome"] in ap]
    if len(lst) == 1:
        return lst[0]
    nome = _norm(c.get("nome"))
    lst = por_nome.get(nome, [])
    if len(lst) == 1:
        return lst[0]
    ws = nome.split()
    if len(ws) >= 2:
        lst = [i for i, L in linhas.items() if L["fonte"] == "direct" and all(w in _norm(L["nome"]).split() for w in ws)]
        if len(lst) == 1:
            return lst[0]
    if C.agendada(c):   # perfil apagado ("Usuário do Instagram"): a call do mesmo dia
        dia = (c.get("agendado_em") or c.get("email_confirmado_em") or "")[:10]
        lst = [i for i, L in linhas.items() if _norm(L["nome"]) == "usuario do instagram" and L["call"]
               and any(m[3] == "nosso marcado" and m[1][:10] == dia for m in L["msgs"])]
        if len(lst) == 1:
            return lst[0]
    return None


def detalhe(cs, dx, conv, ate, agora):
    """Uma linha por contato que entra em algum número do painel, com as mensagens de cada etapa quando há exportação.
    Mesmas regras de montar(): até a data da exportação, conversas e funil vêm do direct; depois, do CRM.
    Calls agendadas: as do CRM (dia de agendado_em) mais as que só aparecem no direct."""
    linhas = {}
    por_slug, por_nome = {}, {}
    for t in (conv or []):
        if t["inicio"][:10] < INICIO.isoformat():
            continue
        lid = "d:" + t["slug"] + ":" + t["inicio"]
        linhas[lid] = {"id": lid, "nome": t["nome"], "arroba": "", "inicio": t["inicio"], "fonte": "direct",
                       "conversa": "" if t["nao_entregue"] else t["inicio"][:10],
                       "r1": int(bool(t["r1"]) and not t["nao_entregue"]), "s2": int(bool(t["s2"]) and not t["nao_entregue"]),
                       "r2": int(bool(t["r2"]) and not t["nao_entregue"]), "call": int(bool(t["agendado"]) and not t["nao_entregue"]),
                       "agendada": "", "agendada_em": "", "resumo": "", "msgs": t["msgs"],
                       "call_em": "", "call_status": ""}
        por_slug.setdefault(t["slug"].replace("_", "").replace(".", ""), lid)
        por_nome.setdefault(_norm(re.split(r"[|•]", t["nome"])[0]), []).append(lid)
    por_slug = {_norm(k).replace(" ", ""): v for k, v in por_slug.items()}
    for c in cs.values():
        if C.primeiro(c) < C.DATA_INICIO:
            continue
        lid = _par_direct(c, por_slug, por_nome, linhas) if conv else None
        if lid:
            linhas[lid]["arroba"] = c["h"]
            if c.get("nome") and _norm(c["nome"]).split()[0] not in _norm(linhas[lid]["nome"]).split():
                linhas[lid]["nome"] = c["nome"] + " (perfil: " + linhas[lid]["nome"] + ")"
            if c.get("reuniao_em"):
                linhas[lid]["call_em"] = c["reuniao_em"][:16]
                linhas[lid]["call_status"] = status_call(c, agora)
            if not linhas[lid]["resumo"]:
                linhas[lid]["resumo"] = c.get("resumo", "")
        d = _d(c.get("enviado_em") or c.get("primeiro_em"))
        crm_conta = d and (ate is None or d > ate) and c.get("etapa") != "nao_entregue"
        ag_dia = None
        if (c.get("reuniao_em") or c.get("etapa") in ("reuniao", "reuniao_feita")) and C.agendada(c):
            ag_dia = _d(c.get("agendado_em")) or _d(c.get("reuniao_marcada_em")) or _d(c.get("email_confirmado_em")) or marcada_em(c)[0]
        if not (crm_conta or ag_dia):
            continue
        if not lid:
            lid = "c:" + c["h"]
            linhas[lid] = {"id": lid, "nome": c.get("nome", ""), "arroba": c["h"], "inicio": (c.get("enviado_em") or c.get("primeiro_em") or "")[:16],
                           "fonte": "CRM", "conversa": "", "r1": 0, "s2": 0, "r2": 0, "call": 0, "agendada": "", "agendada_em": "",
                           "resumo": c.get("resumo", ""), "msgs": [],
                           "call_em": (c.get("reuniao_em") or "")[:16], "call_status": status_call(c, agora) if c.get("reuniao_em") else ""}
        L = linhas[lid]
        if crm_conta:
            L["conversa"] = d.isoformat()
            L["r1"], L["s2"], L["r2"], L["call"] = map(int, coorte_crm(c))
        if ag_dia and ag_dia >= INICIO:
            L["agendada"] = ag_dia.isoformat()
            L["agendada_em"] = L["agendada_em"] or ag_dia.isoformat()
    if dx:
        crm_ag = [((_d(c.get("agendado_em")) or _d(c.get("email_confirmado_em"))).isoformat(), c.get("nome") or c["h"], c["h"])
                  for c in cs.values() if C.agendada(c) and (c.get("agendado_em") or c.get("email_confirmado_em"))]
        for a in so_no_direct(dx, crm_ag):
            if a["agendado_em"][:10] < INICIO.isoformat():
                continue
            L = next((x for x in linhas.values() if x["fonte"] == "direct" and x["nome"] == a["nome"] and x["inicio"] == a["inicio"]), None)
            if L:
                L["agendada"] = a["agendado_em"][:10]
    # hora exata do nosso "marcado" quando o direct a tem
    for L in linhas.values():
        if L["agendada"]:
            ts = next((m[1] for m in L["msgs"] if m[3] == "nosso marcado"), "")
            L["agendada_em"] = ts if ts[:10] == L["agendada"] else L["agendada"]
    return sorted((x for x in linhas.values() if x["conversa"] or x["agendada"]), key=lambda x: x["inicio"])


def status_call(c, agora):
    st = c.get("reuniao_status") or "marcada"
    if st == "marcada" and (c.get("reuniao_em") or "")[:16] <= agora:
        return "a_confirmar"
    return st


def semana(d):
    return d - timedelta(days=d.weekday())


def montar():
    cs = C.carregar()
    agora = C.hoje_iso()
    hoje = _d(agora)
    conversas, nao_ent, agendadas, calls = {}, {}, {}, []
    resp_coorte, seg_coorte, resp2_coorte, ag_coorte, sem_email = {}, {}, {}, {}, {}
    reu = ("reuniao", "reuniao_feita")
    for c in cs.values():
        if C.primeiro(c) < C.DATA_INICIO:
            continue
        d = _d(c.get("enviado_em") or c.get("primeiro_em"))
        if d:
            alvo = nao_ent if c.get("etapa") == "nao_entregue" else conversas
            alvo[d] = alvo.get(d, 0) + 1
            if c.get("etapa") != "nao_entregue":
                r1, s2, r2, ag = coorte_crm(c)
                for alvo_c, ok in ((resp_coorte, r1), (seg_coorte, s2), (resp2_coorte, r2), (ag_coorte, ag)):
                    if ok:
                        alvo_c[d] = alvo_c.get(d, 0) + 1
        if c.get("reuniao_em") or c.get("etapa") in ("reuniao", "reuniao_feita"):
            m, est = marcada_em(c)
            # REGRA (Diego, 10/11): agendada = horário aceito + e-mail do convite confirmado; conta no dia em que as duas coisas existem
            if C.agendada(c):
                # dia da call agendada = dia da nossa confirmação (agendado_em); sem ela, o dia do e-mail (ver painel/coleta-calls.md)
                dia_ag = _d(c.get("agendado_em")) or _d(c.get("reuniao_marcada_em")) or _d(c.get("email_confirmado_em")) or m
                if dia_ag:
                    agendadas[dia_ag] = agendadas.get(dia_ag, 0) + 1
            elif m:
                sem_email[m] = sem_email.get(m, 0) + 1
            calls.append({"contato": "@" + c["h"], "nome": c.get("nome", ""), "call_em": (c.get("reuniao_em") or "")[:16],
                          "dia": (c.get("reuniao_em") or "")[:10], "status": status_call(c, agora) if c.get("reuniao_em") else "sem_data",
                          "marcada_em": m.isoformat() if m else "", "estimado": est,
                          "email": "confirmado" if C.agendada(c) else (c.get("email") or "falta"), "obs": c.get("reuniao_obs", "")})
    dx = direct()
    ate = _d(dx["ate"]) if dx else None
    if dx:
        crm_ag = [((_d(c.get("agendado_em")) or _d(c.get("email_confirmado_em"))).isoformat(), c.get("nome") or c["h"], c["h"])
                  for c in cs.values() if C.agendada(c) and (c.get("agendado_em") or c.get("email_confirmado_em"))]
        for a in so_no_direct(dx, crm_ag):
            dia = _d(a["agendado_em"])
            if dia >= INICIO:
                agendadas[dia] = agendadas.get(dia, 0) + 1
                ini = _d(a["inicio"])
                ag_coorte[ini] = ag_coorte.get(ini, 0) + 1
                calls.append({"contato": a["nome"], "nome": a["nome"], "call_em": "", "dia": "", "status": "sem_data",
                              "marcada_em": dia.isoformat(), "estimado": 0, "email": "confirmado",
                              "obs": "só no direct (exportação); falta no CRM"})
        for k, v in dx["dias"].items():
            dd = _d(k)
            if dd < INICIO or dd > ate:
                continue
            conversas[dd], nao_ent[dd] = v.get("conversas", 0), v.get("nao_entregues", 0)
            resp_coorte[dd], seg_coorte[dd], resp2_coorte[dd] = v.get("respostas_coorte", 0), v.get("segunda_coorte", 0), v.get("respostas2_coorte", 0)
            ag_coorte[dd] = v.get("calls_coorte", 0)
        for dd in list(conversas):
            if INICIO <= dd <= ate and dd.isoformat() not in dx["dias"]:
                conversas[dd] = 0
                resp_coorte[dd] = seg_coorte[dd] = resp2_coorte[dd] = ag_coorte[dd] = 0
    calls.sort(key=lambda r: r["call_em"] or "9999")

    # dias: do 1º envio até 7 dias à frente (para ver as calls que vêm)
    inicio = INICIO
    fim = max([hoje + timedelta(days=7)] + [_d(r["dia"]) for r in calls if r["dia"]])
    dias = []
    d = inicio
    while d <= fim:
        do_dia = [r for r in calls if r["dia"] == d.isoformat()]
        conta = lambda st: sum(1 for r in do_dia if r["status"] == st)
        dias.append({"data": d.isoformat(), "dia_semana": DIAS_PT[d.weekday()], "util": int(d.weekday() < 5),
                     "futuro": int(d > hoje), "hoje": int(d == hoje),
                     "semana": semana(d).isoformat(),
                     "conversas": conversas.get(d, 0), "nao_entregues": nao_ent.get(d, 0),
                     "respostas_coorte": resp_coorte.get(d, 0), "segunda_coorte": seg_coorte.get(d, 0), "respostas2_coorte": resp2_coorte.get(d, 0), "calls_coorte": ag_coorte.get(d, 0),
                     "calls_agendadas": agendadas.get(d, 0), "sem_email": sem_email.get(d, 0),
                     "calls_no_dia": sum(1 for r in do_dia if r["status"] != "desmarcou"),
                     "feitas": conta("feita"), "faltou": conta("nao_compareceu"), "desmarcou": conta("desmarcou"),
                     "a_confirmar": conta("a_confirmar"), "marcadas": conta("marcada") + conta("remarcar")})
        d += timedelta(days=1)

    semanas = {}
    for r in dias:
        if r["futuro"]:
            continue
        s = semana(_d(r["data"])).isoformat()
        w = semanas.setdefault(s, {"semana": s, "fim": (semana(_d(r["data"])) + timedelta(days=6)).isoformat(),
                                   "conversas": 0, "calls_agendadas": 0, "calls_realizadas": 0, "dias_uteis": 0})
        w["conversas"] += r["conversas"]
        w["calls_agendadas"] += r["calls_agendadas"]
        w["calls_realizadas"] += r["feitas"]
        w["dias_uteis"] += r["util"]
    semanas = sorted(semanas.values(), key=lambda w: w["semana"])

    f = C.funil(C.visiveis(C.carregar()))
    st = [r["status"] for r in calls]
    funil = [
        {"ordem": 1, "etapa": "Abertura", "n": f["entregues"], "nota": "conversas iniciadas e entregues"},
        {"ordem": 2, "etapa": "Resposta", "n": f["responderam_1a"], "nota": "responderam à 1ª mensagem"},
        {"ordem": 3, "etapa": "Agendada", "n": len(calls), "nota": "call com dia e hora aceitos"},
        {"ordem": 4, "etapa": "Realizada", "n": st.count("feita"), "nota": "call confirmada como feita"},
        {"ordem": 5, "etapa": "Faltou", "n": st.count("nao_compareceu"), "nota": "não entrou na call"},
        {"ordem": 6, "etapa": "Desmarcou", "n": st.count("desmarcou"), "nota": "desmarcou a call"},
        {"ordem": 7, "etapa": "A confirmar", "n": st.count("a_confirmar"), "nota": "hora passou e o resultado não foi registrado"},
    ]
    fonte = {"direct_ate": dx["ate"] if dx else "", "email_sem_confirmacao": dx.get("email_sem_confirmacao", []) if dx else []}
    out = {"gerado_em": agora, "fonte": fonte, "hoje": hoje.isoformat(), "metas": {"conversas_dia": META_DIA, "calls_semana": META_SEMANA},
           "dias": dias, "semanas": semanas, "calls": calls, "funil": funil}
    with open(SAIDA, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    conv = None
    if dx and os.path.exists(CONVERSAS):
        with open(CONVERSAS, encoding="utf-8") as fh:
            conv = json.load(fh)["conversas"]
    det = detalhe(cs, dx, conv, ate if conv else None, agora)
    with open(SAIDA_DET, "w", encoding="utf-8") as fh:
        json.dump({"gerado_em": agora, "direct_ate": dx["ate"] if dx and conv else "", "contatos": det}, fh, ensure_ascii=False)
    out["detalhe"] = len(det)
    return out


if __name__ == "__main__":
    o = montar()
    print("painel.json gerado em", o["gerado_em"], "BRT")
    if "--resumo" in sys.argv:
        h = next(r for r in o["dias"] if r["hoje"])
        w = o["semanas"][-1]
        print(f"hoje {h['data']}: {h['conversas']}/{META_DIA} conversas, {h['calls_agendadas']} calls agendadas, {h['calls_no_dia']} calls no dia")
        print(f"semana {w['semana']}: {w['calls_agendadas']}/{META_SEMANA} calls agendadas, {w['conversas']} conversas")
        for x in o["funil"]:
            print(f"  {x['etapa']}: {x['n']}")
