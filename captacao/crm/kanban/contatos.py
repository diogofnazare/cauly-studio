"""CRM kanban dos contatos do Instagram (@caulyapp).

Fonte da verdade: contatos.json, nesta pasta. Cada contato é um card com uma etapa.

  python contatos.py montar [--db PASTA]   junta as filas de envio (../../*-fila*.csv) e, se dado, o dump do banco antigo
  python contatos.py caixa RELATORIO.txt    aplica a leitura da caixa de entrada (linhas @|nome|n_nossas|n_dela|ultima_de|data|sinais|resumo)
  python contatos.py resumo                 imprime o funil

Regra de mesclagem: a etapa automática só substitui a atual se o card não foi movido à mão,
ou se a nova etapa está mais à frente no funil. Movimento manual sempre vale.
"""
import csv, glob, json, os, re, sys
from datetime import date, datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
CAPT = os.path.dirname(os.path.dirname(AQUI))
ARQ = os.path.join(AQUI, "contatos.json")          # gerado pela automação (vai para o git)
AJUSTES = os.path.join(AQUI, "ajustes.json")       # o que você muda no navegador (fica só na sua máquina)

# id, nome na coluna, ordem no funil (None = fora do funil)
ETAPAS = [
    ("enviada", "1ª mensagem enviada", 0),
    ("respondeu", "Respondeu a 1ª", 1),
    ("followup", "Sem resposta à 2ª", 2),
    ("conversando", "Conversando", 3),
    ("reuniao", "Reunião marcada", 4),
    ("reuniao_feita", "Reunião feita", 5),
    ("sem_interesse", "Sem interesse", None),
    ("outra_plataforma", "Não usa WebDiet", None),
    ("nao_entregue", "Não entregue", None),
]
RANK = {e: r for e, _, r in ETAPAS}
TERMINAIS = {"sem_interesse", "outra_plataforma", "nao_entregue"}
DATA_INICIO = "2026-10-26"   # o quadro mostra só contatos iniciados a partir desta data
AGORA = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def carregar():
    if os.path.exists(ARQ):
        cs = {c["h"]: c for c in json.load(open(ARQ, encoding="utf-8"))}
        for c in cs.values():
            if c.get("etapa") == "testando":
                c["etapa"] = "reuniao_feita"
        return cs
    return {}


def salvar(cs):
    lista = sorted(cs.values(), key=lambda c: (c.get("enviado_em") or "", c["h"]))
    tmp = ARQ + ".tmp"
    json.dump(lista, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, ARQ)


def carregar_ajustes():
    try:
        return json.load(open(AJUSTES, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def salvar_ajustes(aj):
    tmp = AJUSTES + ".tmp"
    json.dump(aj, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, AJUSTES)


def hoje_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")


def primeiro(c):
    return (c.get("primeiro_em") or c.get("enviado_em") or "")[:10]


def regras_de_leitura(c):
    """Regras aplicadas sempre que o quadro é lido (não precisam de ninguém):
    1. Tem data de reunião e ainda não chegou -> Reunião marcada.
    2. A data da reunião já passou -> Reunião feita (exceto se marcada como não compareceu).
    """
    r = c.get("reuniao_em")
    if not r or c.get("etapa") in ("sem_interesse", "outra_plataforma", "nao_entregue"):
        return c
    passou = r <= hoje_iso()
    if c.get("reuniao_status") == "nao_compareceu":
        alvo = "reuniao"
    elif passou or c.get("reuniao_status") == "feita":
        alvo = "reuniao_feita"
    else:
        alvo = "reuniao"
    if (RANK.get(c.get("etapa")) or 0) < RANK[alvo] or (c.get("etapa") == "reuniao_feita" and alvo == "reuniao" and c.get("reuniao_status") == "nao_compareceu"):
        c["etapa"] = alvo
    return c


def visiveis(cs):
    return {h: regras_de_leitura(c) for h, c in cs.items() if primeiro(c) >= DATA_INICIO}


def com_ajustes():
    """Contatos com os ajustes manuais por cima. A etapa manual vale, a não ser que a automação
    tenha levado o card mais à frente no funil depois do ajuste."""
    cs, aj = carregar(), carregar_ajustes()
    for h, a in aj.items():
        c = cs.get(h)
        if not c:
            continue
        c = cs[h] = dict(c)
        for k in ("notas", "proximo_passo", "proximo_em", "reuniao_em", "reuniao_status"):
            if a.get(k) is not None:
                c[k] = a[k]
        if a.get("etapa"):
            ult_auto = max((x["em"] for x in c.get("historico", []) if x.get("por") == "auto"), default="")
            ra, rm = RANK.get(c.get("etapa")), RANK.get(a["etapa"])
            auto_venceu = ult_auto > a.get("em", "") and ra is not None and (rm is None or ra > rm)
            if not auto_venceu:
                c["etapa"] = a["etapa"]
                c["historico"] = c.get("historico", []) + [{"etapa": a["etapa"], "em": a.get("em", ""), "por": "manual"}]
    return visiveis(cs)


def mover(c, etapa, origem="auto", motivo=""):
    """Muda a etapa respeitando a regra de mesclagem. Devolve True se mudou."""
    atual = c.get("etapa")
    if etapa == atual:
        return False
    if origem == "auto" and c.get("manual") and atual:
        ra, rn = RANK.get(atual), RANK.get(etapa)
        if not (ra is not None and rn is not None and rn > ra):
            return False
    c["etapa"] = etapa
    if origem == "manual":
        c["manual"] = True
    c.setdefault("historico", []).append({"etapa": etapa, "em": AGORA(), "por": origem, **({"motivo": motivo} if motivo else {})})
    return True


def montar(db_dir=None):
    cs = carregar()
    nomes = {}
    lj = os.path.join(CAPT, "crm", "leads.json")
    if os.path.exists(lj):
        for l in json.load(open(lj, encoding="utf-8")):
            if l.get("n"):
                nomes[l["h"].lower()] = l["n"]
    # filas de envio: quem recebeu (ou tentou receber) a 1ª mensagem
    for f in sorted(glob.glob(os.path.join(CAPT, "2026-*-fila*.csv"))):
        dia = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f)).group(1)
        rodada = os.path.basename(f).replace(".csv", "").split("fila-")[-1]
        for r in csv.DictReader(open(f, encoding="utf-8")):
            s = r["status"].split(" ")[0]
            if s not in ("enviado", "nao_entregue", "outra_plataforma"):
                continue
            h = r["instagram"].lstrip("@").strip()
            c = cs.setdefault(h, {"h": h})
            c.setdefault("nome", nomes.get(h.lower(), ""))
            c.setdefault("rodada", rodada)
            c.setdefault("ordem", int(r["ordem"]) if r["ordem"].isdigit() else None)
            c.setdefault("texto", r.get("segmento") or "webdiet-curto")
            c.setdefault("enviado_em", dia + "T12:00:00Z")
            if not c.get("etapa"):
                mover(c, {"enviado": "enviada"}.get(s, s), motivo="fila de envio")
    # banco antigo do CRM (dump do ArtifactData): datas, variante e respostas já registradas
    if db_dir:
        mapa = {"enviado": "enviada", "respondeu": "respondeu", "interessada": "conversando", "reuniao": "reuniao",
                "testando": "reuniao_feita", "outra_plataforma": "outra_plataforma", "nao_entregue": "nao_entregue",
                "sem_interesse": "sem_interesse"}
        for f in glob.glob(os.path.join(db_dir, "*.json")):
            h = os.path.basename(f)[:-5]
            d = json.load(open(f, encoding="utf-8"))
            if d.get("st") == "ja_conversou":
                continue  # já tinha conversa antes da captação: não entra no funil
            c = cs.setdefault(h, {"h": h, "nome": nomes.get(h.lower(), "")})
            if d.get("v"):
                c["texto"] = d["v"]
            if d.get("sent"):
                c["enviado_em"] = d["sent"]
            elif d.get("at") and not c.get("enviado_em"):
                c["primeiro_em"] = d["at"][:10]
            if d.get("resp"):
                if "automática" in d["resp"]:
                    c["auto_resposta"] = True
                else:
                    c["resumo"] = c.get("resumo") or d["resp"]
                    c["n_dela"] = max(c.get("n_dela", 0), 1)
            e = mapa.get(d.get("st"))
            if e and e != "enviada":
                mover(c, e, motivo="CRM anterior")
            elif e and not c.get("etapa"):
                mover(c, e)
    salvar(cs)
    return cs


def classificar(n_nossas, n_dela, ultima, sinais):
    s = set(sinais)
    if "reuniao_feita" in s:
        return "reuniao_feita"
    if "reuniao_marcada" in s:
        return "reuniao"
    if any(x.startswith("outra_plataforma") for x in s):
        return "outra_plataforma"
    if "sem_interesse" in s or "nao_nutri" in s:
        return "sem_interesse"
    if n_dela == 0 or s == {"automatica"}:
        return "enviada"
    if n_nossas <= 1:
        return "respondeu"            # ela respondeu e a gente ainda não mandou a 2ª
    if ultima == "nos":
        return "conversando" if n_dela >= 2 else "followup"
    return "conversando"              # ela respondeu à nossa 2ª


def caixa(rel):
    cs = carregar()
    novos, mudou = [], []
    for linha in open(rel, encoding="utf-8"):
        p = [x.strip() for x in linha.rstrip("\n").split("|")]
        if len(p) < 7 or not p[0].lstrip("@"):
            continue
        h = p[0].lstrip("@")
        if h.startswith("(") or " " in h:
            # conversa sem @ visível (conta apagada ou "Usuário do Instagram"): id estável pelo nome e data
            base = p[1] if p[1] not in ("", "-") else "usuario"
            h = "sem-arroba-" + re.sub(r"[^a-z0-9]+", "-", (base + "-" + p[5]).lower()).strip("-")
        try:
            nn, nd = int(re.sub(r"\D", "", p[2]) or 0), int(re.sub(r"\D", "", p[3]) or 0)
        except ValueError:
            continue
        ultima = "nos" if p[4].lower().startswith("n") else "ela"
        sinais = [x.strip() for x in p[6].split(",") if x.strip()]
        c = cs.get(h)
        if not c:
            # conversa fora das filas (ex.: já existia): entra marcada como origem caixa
            c = cs[h] = {"h": h, "nome": p[1] if p[1] != "-" else "", "rodada": "caixa", "texto": "anterior", "enviado_em": ""}
            novos.append(h)
        if p[1] and not c.get("nome"):
            c["nome"] = p[1]
        c.update({"n_nossas": nn, "n_dela": nd, "ultima_de": ultima, "ultima_em": p[5] if re.match(r"\d{4}-\d{2}-\d{2}$", p[5]) else c.get("ultima_em", ""), "sinais": sinais,
                  "resumo": p[7] if len(p) > 7 and p[7] else c.get("resumo", ""), "lido_em": AGORA()})
        if "automatica" in sinais:
            c["auto_resposta"] = True
        plat = [x.split(":", 1)[1] for x in sinais if x.startswith("outra_plataforma:")]
        if plat:
            c["plataforma"] = plat[0].capitalize() if plat[0].isupper() else (plat[0] if plat[0] not in ("?", "") else "não disse qual")
        if mover(c, classificar(nn, nd, ultima, sinais), motivo="leitura da caixa"):
            mudou.append(h)
    salvar(cs)
    print(f"{len(mudou)} cards mudaram de etapa, {len(novos)} contatos novos vindos da caixa")
    return cs


def datas(rel):
    """@|AAAA-MM-DD : data da primeira mensagem da conversa."""
    cs = carregar()
    n = 0
    for l in open(rel, encoding="utf-8"):
        p = [x.strip() for x in l.split("|")]
        if len(p) >= 2 and re.match(r"\d{4}-\d{2}-\d{2}", p[1]):
            h = achar(cs, p[0])
            if h:
                cs[h]["primeiro_em"] = p[1][:10]
                n += 1
    salvar(cs)
    print(n, "datas aplicadas")
    return cs


def achar(cs, chave):
    k = chave.strip().lstrip("@")
    if k in cs:
        return k
    kl = k.lower()
    for h, c in cs.items():
        if (c.get("nome") or "").lower() == kl or kl in h.lower() and len(kl) > 4:
            return h
    return None


def reunioes(rel):
    """@ ou nome|AAAA-MM-DD HH:MM|marcada/feita/nao_compareceu/remarcar|fonte|obs"""
    cs = carregar()
    sem = []
    for l in open(rel, encoding="utf-8"):
        p = [x.strip() for x in l.split("|")]
        if len(p) < 3 or not re.match(r"\d{4}-\d{2}-\d{2}", p[1]):
            continue
        h = achar(cs, p[0])
        if not h:
            sem.append(p[0])
            continue
        c = cs[h]
        c["reuniao_em"] = p[1][:16]
        c["reuniao_status"] = p[2]
        if len(p) > 4 and p[4]:
            c["reuniao_obs"] = p[4]
        mover(c, "reuniao_feita" if p[2] == "feita" else "reuniao", motivo="reunião encontrada (" + (p[3] if len(p) > 3 else "") + ")")
    salvar(cs)
    print("reuniões sem contato no quadro:", sem)
    return cs


def funil(cs):
    lista = list(cs.values())
    entregues = [c for c in lista if c.get("etapa") != "nao_entregue"]
    resp1 = [c for c in entregues if (c.get("n_dela") or 0) >= 1 and c.get("etapa") != "enviada"]
    seg = [c for c in entregues if (c.get("n_nossas") or 0) >= 2 or (RANK.get(c.get("etapa") or "") or -1) >= 2]
    resp2 = [c for c in seg if c.get("etapa") in ("conversando", "reuniao", "reuniao_feita") or (c.get("n_dela") or 0) >= 2]
    conta = lambda e: sum(1 for c in lista if c.get("etapa") == e)
    return {
        "abordadas": len(lista), "entregues": len(entregues), "responderam_1a": len(resp1),
        "receberam_2a": len(seg), "responderam_2a": len(resp2),
        "reunioes": conta("reuniao") + conta("reuniao_feita"), "reunioes_feitas": conta("reuniao_feita"),
        "nao_usam_webdiet": conta("outra_plataforma"), "sem_interesse": conta("sem_interesse"),
        "nao_entregues": conta("nao_entregue"), "auto_resposta": sum(1 for c in lista if c.get("auto_resposta")),
        "por_etapa": {e: conta(e) for e, _, _ in ETAPAS},
    }


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "resumo"
    if cmd == "montar":
        db = sys.argv[sys.argv.index("--db") + 1] if "--db" in sys.argv else None
        cs = montar(db)
    elif cmd == "caixa":
        cs = caixa(sys.argv[2])
    elif cmd == "datas":
        cs = datas(sys.argv[2])
    elif cmd == "reunioes":
        cs = reunioes(sys.argv[2])
    else:
        cs = carregar()
    print(json.dumps(funil(visiveis(cs)), ensure_ascii=False, indent=1))
