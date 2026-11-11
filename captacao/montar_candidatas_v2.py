"""Monta a lista ampliada de candidatas WebDiet (coleta de 11/11/2026 em diante) no MESMO formato da lista de 04/11.

  python montar_candidatas_v2.py

Lê os blocos brutos da coleta ampliada (brutos/v2/*.txt, formato do relatório do PC:
username|full_name|fonte|code|trecho|is_private) e grava 2026-11-12-candidatas-webdiet-v2.csv com as colunas
instagram,grupo,nutri_no_arroba,trecho_comentario,post,perfil,verificacao,status_envio.

Fica de fora quem já está na lista de 04/11, na lista de 03/11, em qualquer *fila*.csv, em brutos/excluidas.txt
ou no CRM (crm/kanban/contatos.json). Perfis privados vão para o fim (costumam não ter botão de mensagem).

Grupos (mesmos rótulos da lista de 04/11, para o fila_do_dia.py):
  A  comentário cita o próprio uso (webdiet, app, plano, paciente, assinatura...)
  B  nutri/CRN no @ ou no nome e comentou ou foi marcada/curtiu post da WebDiet
  C  sem nutri no @ nem no nome, comentário genérico (conferir no perfil)
Dentro de B, quem comentou vem antes de quem só curtiu.
"""
import csv, glob, json, os, re, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "2026-11-12-candidatas-webdiet-v2.csv")
GRUPOS = {"a": "A: falou do uso do software (forte)", "b": "B: nutri no @, comentou na WebDiet (média)",
          "bl": "B: nutri no @ ou nome, curtiu post da WebDiet (média-fraca)", "c": "C: sem nutri no @, verificar (fraca)"}
FORA = {"webdiet.com.br", "caulyapp"}
NUTRI = re.compile(r"nutri|crn|dietist")
USO = re.compile(r"web ?diet|\bapp\b|aplicativo|software|plataforma|sistema|plano|paciente|consult|assin|uso|utilizo|atendimento")
LOJA = re.compile(r"oficial|store|loja|shop|suplement|marmita|fit_?food")
norm = lambda x: x.strip().lstrip("@").lower()


def sem_acento(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def ja_usados():
    usados = set(FORA)
    for f in ("2026-11-03-nutris-webdiet.csv", "2026-11-04-candidatas-webdiet.csv"):
        for r in csv.DictReader(open(os.path.join(AQUI, f), encoding="utf-8")):
            usados.add(norm(r["instagram"]))
    for f in glob.glob(os.path.join(AQUI, "*fila*.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            usados.add(norm(r.get("instagram", "")))
    for l in open(os.path.join(AQUI, "brutos", "excluidas.txt"), encoding="utf-8"):
        if l.strip():
            usados.add(norm(l.split("|")[0]))
    try:
        usados |= {c["h"].lower() for c in json.load(open(os.path.join(AQUI, "crm", "kanban", "contatos.json"), encoding="utf-8"))}
    except (OSError, ValueError):
        pass
    return usados


def main():
    usados = ja_usados()
    pessoas = {}
    for p in sorted(glob.glob(os.path.join(AQUI, "brutos", "v2", "*.txt"))):
        for l in open(p, encoding="utf-8"):
            l = l.strip()
            if not l or l.upper().startswith("BLOCO") or "|" not in l:
                continue
            u, nome, fonte, code, trecho, priv = (l.split("|") + [""] * 6)[:6]
            u = norm(u)
            if not re.fullmatch(r"[a-z0-9._]{1,30}", u) or u in usados:
                continue
            nome_n = sem_acento(nome)
            if LOJA.search(u) or LOJA.search(nome_n):
                continue
            e = pessoas.setdefault(u, {"nome": nome, "fontes": set(), "code": "", "trecho": "", "priv": priv.strip() == "1"})
            e["fontes"].add(fonte.strip())
            if trecho.strip() and (not e["trecho"] or (USO.search(sem_acento(trecho)) and not USO.search(sem_acento(e["trecho"])))):
                e["trecho"], e["code"] = trecho.strip(), code.strip()
            elif not e["code"]:
                e["code"] = code.strip()
    linhas = []
    for u, e in pessoas.items():
        nutri = bool(NUTRI.search(u) or NUTRI.search(sem_acento(e["nome"])))
        comentou = "coment" in e["fontes"]
        if comentou and USO.search(sem_acento(e["trecho"])):
            g, ordem = "a", 0
        elif nutri and (comentou or "tag" in e["fontes"]):
            g, ordem = "b", 1
        elif nutri:
            g, ordem = "bl", 2
        elif comentou:
            g, ordem = "c", 3
        else:
            continue   # só curtiu e não tem sinal de nutri: fica de fora
        linhas.append((ordem + (10 if e["priv"] else 0), u, [
            "@" + u, GRUPOS[g], "sim" if NUTRI.search(u) else "não", e["trecho"],
            f"https://www.instagram.com/p/{e['code']}/" if e["code"] else "", f"https://www.instagram.com/{u}/",
            "a verificar" + (" (privado)" if e["priv"] else ""), "não enviado"]))
    linhas.sort(key=lambda x: (x[0], x[1]))
    with open(SAIDA, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["instagram", "grupo", "nutri_no_arroba", "trecho_comentario", "post", "perfil", "verificacao", "status_envio"])
        w.writerows(l[2] for l in linhas)
    cont = {}
    for l in linhas:
        cont[l[2][1]] = cont.get(l[2][1], 0) + 1
    print(len(linhas), "candidatas novas em", os.path.basename(SAIDA))
    for k, v in cont.items():
        print(f"  {v:5d}  {k}")


if __name__ == "__main__":
    main()
