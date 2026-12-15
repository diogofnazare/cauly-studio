"""Junta os blocos brutos (captacao/brutos/grupo-*.txt, formato @|post|trecho) num CSV único de candidatas."""
import csv, glob, os, re
GRUPOS = {"a": "A: falou do uso do software (forte)", "b": "B: nutri no @, comentou na WebDiet (média)", "c": "C: sem nutri no @, verificar (fraca)"}
base = os.path.dirname(os.path.abspath(__file__))
ja = set()
with open(os.path.join(base, "2026-11-03-nutris-webdiet.csv")) as f:
    for r in csv.DictReader(f): ja.add(r["instagram"].lstrip("@").lower())
vistos, linhas = set(), []
for p in sorted(glob.glob(os.path.join(base, "brutos", "grupo-*.txt"))):
    g = re.search(r"grupo-([abc])", p).group(1)
    for l in open(p, encoding="utf-8"):
        l = l.strip()
        if not l: continue
        arr, post, trecho = (l.split("|", 2) + ["", ""])[:3]
        k = arr.lower()
        if k in vistos or k in ja: continue
        vistos.add(k)
        nutri = "sim" if re.search(r"nutri|crn", k) else "não"
        linhas.append(["@" + arr, GRUPOS[g], nutri, trecho, f"https://www.instagram.com/p/{post}/" if post else "", f"https://www.instagram.com/{arr}/", "a verificar", "não enviado"])
with open(os.path.join(base, "2026-11-04-candidatas-webdiet.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["instagram", "grupo", "nutri_no_arroba", "trecho_comentario", "post", "perfil", "verificacao", "status_envio"]); w.writerows(linhas)
print(len(linhas), "candidatas")
