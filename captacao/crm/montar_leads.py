"""Gera captacao/crm/leads.json (lista do CRM) a partir dos dois CSVs da captação."""
import csv, json, os, re
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGRAS = [
    ("sair", r"trocar|migr|sair|mudar|deixando|cancel|outro (software|sistema)|baixar dados|dados|registros|exportar|decepcion|arrepend|vergonh|péssim|lamentável"),
    ("cobranca", r"cobr|pag|caro|preço|valor|anuidade|mercen|lucr|vend|cupom|desconto|estorno|renov"),
    ("suporte", r"suporte|fora do ar|caiu|cai |trav|lento|instab|não (está )?(abr|func|carreg)|problema|sem funcionar|não consigo|login|impossível"),
    ("recursos", r"app|paciente|\bia\b|anamnese|pdf|diário|equivalent|substitu|contrato|agend|notifica|antropometr|avaliação|foto|receita|macro|prescri|extensão|whatsapp|sugest|falta|poderia|deveria"),
]
def seg_de(texto):
    t = texto.lower()
    return next((k for k, p in REGRAS if re.search(p, t)), "engajadas")
leads = []
for r in csv.DictReader(open(os.path.join(base, "2026-11-03-nutris-webdiet.csv"), encoding="utf-8")):
    s = "sair" if "quer sair" in r["sinal"] or "saindo" in r["sinal"] else ("frias" if r["sinal"].startswith("fraca") else "engajadas")
    leads.append({"h": r["instagram"].lstrip("@"), "n": r["nome"], "c": r["cidade_uf"], "f": r["seguidores"], "t": r["evidencia"], "l": r["link"].split(" ")[0], "s": s})
for r in csv.DictReader(open(os.path.join(base, "2026-11-04-candidatas-webdiet.csv"), encoding="utf-8")):
    g = r["grupo"][0]
    s = seg_de(r["trecho_comentario"]) if g == "A" else "frias"
    leads.append({"h": r["instagram"].lstrip("@"), "n": "", "c": "", "f": "", "t": r["trecho_comentario"], "l": r["post"], "s": s})
# verificação de perfil (brutos/verificadas-*.txt: @|nome|local|seguidores|foco) e exclusões
import glob
ver = {}
for f in sorted(glob.glob(os.path.join(base, "brutos", "verificadas-*.txt"))):
    for l in open(f, encoding="utf-8"):
        if l.strip():
            h, n, c, fol, foco = (l.rstrip("\n").split("|") + [""] * 5)[:5]
            ver[h.lower()] = (n, c, fol, foco)
exc = {l.split("|")[0].lower() for l in open(os.path.join(base, "brutos", "excluidas.txt"), encoding="utf-8") if l.strip()}
leads = [x for x in leads if x["h"].lower() not in exc]
for x in leads:
    v = ver.get(x["h"].lower())
    if v:
        x["n"], x["c"], x["f"], x["fo"], x["ok"] = v[0] or x["n"], v[1] or x["c"], v[2] or x["f"], v[3], 1
# segmento frio: alterna as duas mensagens para o teste A/B
i = 0
for x in leads:
    if x["s"] == "frias":
        x["v"] = "frias-a" if i % 2 == 0 else "frias-b"; i += 1
    else:
        x["v"] = x["s"]
json.dump(leads, open(os.path.join(base, "crm", "leads.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
from collections import Counter
print(len(leads), Counter(x["v"] for x in leads), "verificadas:", sum(1 for x in leads if x.get("ok")))
