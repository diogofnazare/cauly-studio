"""Mapa de calor do mercado: o que nutricionistas elogiam, criticam e pedem, por plataforma e por tema.

Fontes:
  1. Comentários públicos no perfil da WebDiet (captacao/2026-11-04-candidatas-webdiet.csv e 2026-11-03-nutris-webdiet.csv)
  2. Conversas do direct da @caulyapp (caixa/*conversas*.jsonl): só as mensagens delas

  python mercado.py            gera mercado.json (lido pela aba Mercado do CRM) e mercado.csv (para o Notion)

A classificação é por palavras-chave (regras abaixo), transparente e revisável. Cada célula guarda as citações
que a sustentam, para conferir à mão.
"""
import csv, glob, json, os, re
from collections import defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
CAPT = os.path.dirname(os.path.dirname(AQUI))

TEMAS = [
    ("geral", "Satisfação geral", r"confian|capta[cç][aã]o de pacientes|poucos pacientes|alcance"),   # recebe falas com tom claro e sem tema
    ("suporte", "Suporte", r"suporte|atendimento ao cliente|n[aã]o consigo contato|sem resposta|me respond"),
    ("estabilidade", "Estabilidade", r"instab|fora do ar|\bca(iu|i)\b|lent|parou|n[aã]o carrega|trav|imposs[ií]vel trabalhar|d[aá] problema|problemas? na plataforma|login|fica fora|n[aã]o (est[aá]|t[aá]) (dando|funcionando|incluindo)|bug|erro"),
    ("preco", "Preço e cobrança", r"cobr|\bpag|car[oa]\b|valor|pre[cç]o|renova|estorno|desconto|black ?friday|promo|custo|cr[eé]dito|debitar|mensalidade|assinatura de \d|plano anual"),
    ("dados", "Dados e migração", r"dados|migr|transferir|exportar|baixar (plano|anamnese|os)|extens[aã]o|bloque|cadastros|trocar de (sistema|plataforma)"),
    ("app_paciente", "App do paciente", r"app(licativo)? (do|dos|para|pro) pacientes?|diário alimentar|di[aá]rio|check-?in|chat com o paciente|acesso (para|aos) pacientes|gamifica|como o paciente|meta de [aá]gua|glicemia no aplicativo|app.{0,20}paciente|\bapp\b|aplicativo"),
    ("app_nutri", "App da nutri", r"app (da|para) nutri|app para nutris|o app da nutri"),
    ("plano", "Plano e prescrição", r"c[aá]lcul|prescri[cç][aã]o personalizada|variedade de alimentos|plano alimentar|prescri|equivalent|substitu|card[aá]pio|macro|\bvet\b|manipulad|personaliza|montagem|receita|alimentos"),
    ("anamnese", "Anamnese e avaliação", r"anamnese|avalia|antropometr|bioimped|gesta|infantil|materno"),
    ("documentos", "PDF, layout e documentos", r"pdf|timbrado|layout|formata|folha|qr ?code|contrato|assinatura digital|atestado|\blogo\b|template"),
    ("ia", "IA e gravação", r"\bia\b|intelig[eê]ncia|grava[cç][aã]o|[aá]udio|transcri"),
    ("contexto", "Contexto clínico e histórico", r"escrever sempre|organiza[cç][aã]o de notas|hist[oó]rico|contexto|exame|evolu[cç]|anota[cç]|\bnotas\b|o que (ela|o paciente) (contou|falou)|lembrar d|esque[cç]"),
    ("tempo", "Tempo para prescrever", r"demorad|tempo|demor|r[aá]pid|agilid|praticidade|pr[aá]tico|facilita|otimiz"),
    ("agenda", "Agenda e notificações", r"agend|notifica|aviso|lembrete|whats"),
    ("conteudo", "Cursos e conteúdo", r"curso|aula|mentoria|encontro|evento"),
]
POS = r"\bam(o|ei|ando|amos)\b|anjo|hist[oó]ria de amor|parab[eé]ns|amei|ador(o|ei)|melhor|excelente|favorit|facilita|feliz|gratid|[oó]tim|maravilh|n[aã]o (largo|abro m[aã]o|troco)|perfeit|complet|me ajuda|ajuda a|gost(o|ei) (muito|de)|satisfeit|elogi|top\b|incr[ií]vel|sempre voltava|me atende|organizad"
NEG = r"n[aã]o (consigo|funciona|recebi|est[aá]|gosto|tem)|n[aã]o [eé] a primeira vez|n[aã]o avisam|problema|p[eé]ssim|insatisf|fraco|\bcaiu\b|fora do ar|lent|instab|dif[ií]cil|mancada|cobrando|debitaram|bloque|imposs[ií]vel|sem suporte|deixando|quer(o|endo)? sair|pesando|reclama|critica|decepcion|ruim|pior|absurdo|vergonh|cad[eê]|uso, mas|por comodidade|s[oó] n[aã]o troco|\bcar[oa]\b|bola fora|desagrad|constrang|exorbitant|sem autoriza|n[aã]o devem|tirar a cobran|parar de|retirar|desabilitar|reavaliar|mais uma coisa que|j[aá] paga|tudo tem que pagar|dificuldade"
PEDIDO = r"falta|sinto falta|sugest|poderia|deveria|\bquer\b|\bpede\b|queria|que (a|o) |tem que ter|op[cç][aã]o|quando vai|seria [oó]tim|precis|gostaria|voltem|voltar a"
PLATAFORMAS = {"webdiet": "WebDiet", "dietbox": "Dietbox", "gaia": "Gaia", "nutrium": "Nutrium", "dietitian": "Dietitian",
               "zenklub": "Zenklub", "word": "Word", "planilha": "Planilha", "dietpro": "DietPro", "dietsmart": "DietSmart"}


def tem(rx, t):
    return re.search(rx, t, re.I) is not None


def classificar(texto):
    t = texto.lower()
    temas = [k for k, _, rx in TEMAS if tem(rx, t)]
    if tem(NEG, t):
        tom = "neg"
    elif tem(PEDIDO, t):
        tom = "pedido"
    elif tem(POS, t):
        tom = "pos"
    else:
        tom = "pedido" if temas else None   # citar um recurso sem elogio nem crítica costuma ser pedido
    if tom and not temas:
        temas = ["geral"]
    return temas, tom


def fontes():
    out = []
    f1 = os.path.join(CAPT, "2026-11-04-candidatas-webdiet.csv")
    for r in csv.DictReader(open(f1, encoding="utf-8")):
        t = r["trecho_comentario"].strip()
        if t and not t.startswith("(") and "parece nutri" not in t:
            out.append({"plataforma": "WebDiet", "texto": t, "origem": "comentário no perfil da WebDiet", "h": r["instagram"].lstrip("@")})
    f2 = os.path.join(CAPT, "2026-11-03-nutris-webdiet.csv")
    for r in csv.DictReader(open(f2, encoding="utf-8")):
        t = r["evidencia"].strip()
        if t and not t.startswith("segue a") and "#webdiet" not in t and "comentou" not in t:
            out.append({"plataforma": "WebDiet", "texto": t, "origem": "comentário no perfil da WebDiet", "h": r["instagram"].lstrip("@")})
    cs = {}
    try:
        cs = {c["h"]: c for c in json.load(open(os.path.join(AQUI, "contatos.json"), encoding="utf-8"))}
    except OSError:
        pass
    for f in sorted(glob.glob(os.path.join(AQUI, "caixa", "*conversas*.jsonl"))):
        for linha in open(f, encoding="utf-8"):
            try:
                conv = json.loads(linha)
            except ValueError:
                continue
            h = conv.get("h", "")
            plat_contato = (cs.get(h, {}).get("plataforma") or "")
            for m in conv.get("msgs", []):
                if m.get("de") != "ela" or not m.get("t") or m["t"].startswith("["):
                    continue
                t = m["t"]
                citadas = [v for k, v in PLATAFORMAS.items() if k in t.lower()]
                plat = citadas[0] if citadas else (plat_contato if plat_contato and plat_contato != "não disse qual" else "WebDiet" if h in cs and cs[h].get("etapa") != "outra_plataforma" else "")
                if plat:
                    out.append({"plataforma": plat, "texto": t, "origem": "conversa no direct", "h": h})
    # resumo por contato das conversas do direct (aprovado por Diego em 07/11): @|plataforma|gosta|nao_gosta|dores|citacao
    for f in sorted(glob.glob(os.path.join(AQUI, "caixa", "*mercado*.txt"))):
        for linha in open(f, encoding="utf-8"):
            if linha.startswith("#"):
                continue
            p = [x.strip() for x in linha.rstrip("\n").split("|")]
            if len(p) < 6:
                continue
            h, plat, cit = p[0].lstrip("@"), p[1], p[5].strip('"')
            plat = "Não disse qual" if plat in ("?", "", "-") else plat
            for col, tom in ((2, "pos"), (3, "neg"), (4, "neg")):
                for parte in re.split(r";", p[col]):
                    parte = parte.strip()
                    if not parte or parte == "-":
                        continue
                    out.append({"plataforma": plat, "texto": f"{parte}: {cit}" if cit and cit != "-" else parte, "classif": parte,
                                "tom": tom, "origem": "conversa no direct", "h": h})
    return out


def gerar():
    mapa = defaultdict(lambda: defaultdict(lambda: {"pos": 0, "neg": 0, "pedido": 0, "citacoes": []}))
    contagem = defaultdict(int)
    usadas = 0
    for x in fontes():
        if x.get("tom"):
            temas, tom = classificar(x["classif"])[0] or ["geral"], x["tom"]
            temas = [t for t in temas if t != "geral"] or ["geral"]
        else:
            temas, tom = classificar(x["texto"])
        if not temas or not tom:
            continue
        usadas += 1
        contagem[x["plataforma"]] += 1
        for k in temas:
            cel = mapa[x["plataforma"]][k]
            cel[tom] += 1
            if len(cel["citacoes"]) < 12:
                cel["citacoes"].append({"t": x["texto"][:220], "tom": tom, "origem": x["origem"], "h": x["h"]})
    res = {"temas": [{"id": k, "nome": n} for k, n, _ in TEMAS], "plataformas": sorted(contagem, key=lambda p: -contagem[p]),
           "falas": dict(contagem), "mapa": {p: dict(v) for p, v in mapa.items()}, "usadas": usadas}
    json.dump(res, open(os.path.join(AQUI, "mercado.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(AQUI, "mercado.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Plataforma", "Tema", "Elogios", "Críticas", "Pedidos", "Exemplo"])
        for p in res["plataformas"]:
            for k, n, _ in TEMAS:
                c = mapa[p].get(k)
                if c and (c["pos"] or c["neg"] or c["pedido"]):
                    w.writerow([p, n, c["pos"], c["neg"], c["pedido"], c["citacoes"][0]["t"] if c["citacoes"] else ""])
    return res


if __name__ == "__main__":
    r = gerar()
    print(r["usadas"], "falas classificadas;", r["falas"])
    for p in r["plataformas"]:
        linha = []
        for t in r["temas"]:
            c = r["mapa"][p].get(t["id"])
            if c:
                linha.append(f'{t["nome"]} +{c["pos"]} -{c["neg"]} ?{c["pedido"]}')
        print(p, "|", "; ".join(linha))
