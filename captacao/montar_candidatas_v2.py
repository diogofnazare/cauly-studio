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
  D  saiu ou está saindo do WebDiet: fica fora da fila de aberturas (o fila_do_dia.py só pega A e B)
Dentro de B, quem comentou vem antes de quem só curtiu.
"""
import csv, glob, json, os, re, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "2026-11-12-candidatas-webdiet-v2.csv")
GRUPOS = {"a": "A: falou do uso do software (forte)", "b": "B: nutri no @, comentou na WebDiet (média)",
          "bl": "B: nutri no @ ou nome, curtiu post da WebDiet (média-fraca)", "c": "C: sem nutri no @, verificar (fraca)",
          "d": "D: saiu ou está saindo do WebDiet (só perguntas, sem abertura padrão)",
          "e": "E: nutri clínica, software desconhecido (abertura que pergunta o software)"}
FORA = {"webdiet.com.br", "caulyapp",
        # parceiros/embaixadores da WebDiet (lista de 03/11) e perfis sem cara de nutri
        "lunanutri", "igorcalebnutri", "thiagomonteiro", "ursulamaas_", "luanlicionutri", "barosendo", "pedroperim",
        "taymaranutri", "barbara.oliveiranutri", "daurmarina", "annavvitoria", "anarocino", "laisgmota", "radha.nutri"}
# saiu ou está saindo do WebDiet: não recebe a abertura "vi que você usa o WebDiet" (regra do Diego: só perguntas)
SAIU = re.compile(r"migrei|mudei|sai do|saindo|troquei|deixei de usar|transicao|tchau|nao me adaptei|detestei|usava|agora estou em outro|ja era|vou migrar|mudando do|pretendo mudar|ja usei|^usei|comecei no webdiet mas|\bsair\b|\bsai\b|migrar|migrou|parar de usar|procurando outro|pesquisando outr|outras opcoes|livrei|saiu do webdiet|desisti|cancelei|abandonar|nunca mais volto|nao vou mais renovar|me recuso a pagar|nao vai renovar|deixou o webdiet|deixando o webdiet|migrando|\bsaiu\b|quer sair|pensa sair|quer migrar")
# frases de quem segue no WebDiet apesar de palavras como "troquei" ou "nao me adaptei"
FICA = re.compile(r"nunca troquei|tem meu coracao|ja era fa|migrar os pacientes do 2.0")
NUTRI = re.compile(r"nutri|crn|dietist")
USO = re.compile(r"web ?diet|\bapp\b|aplicativo|software|plataforma|sistema|plano|paciente|consult|assin|uso|utilizo|atendimento")
LOJA = re.compile(r"store|loja|shop|suplement|marmita|fit_?food")
norm = lambda x: x.strip().lstrip("@").lower()


def sem_acento(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def ja_usados():
    usados = set(FORA)
    for f in ("2026-11-03-nutris-webdiet.csv", "2026-11-04-candidatas-webdiet.csv"):
        for r in csv.DictReader(open(os.path.join(AQUI, f), encoding="utf-8")):
            usados.add(norm(r["instagram"]))
    for f in glob.glob(os.path.join(AQUI, "*candidatas-curtidas*.csv")):   # coleta de curtidas da thread de disparos
        for r in csv.DictReader(open(f, encoding="utf-8")):
            usados.add(norm(r.get("instagram") or r.get("@") or ""))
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


def origem(e):
    """De onde veio o contato: comentario, pedido de material (comente a palavra), palestrante do evento, marcacao."""
    t = sem_acento(e["trecho"])
    if "threads" in t:
        return "post_threads" + ("_geral" if "geral" in e["fontes"] else "")
    if "nutricao.info" in t or "site webdiet" in t:
        return "site_webdiet"
    if "comente a palavra" in t:
        return "comentario_pedindo_material"
    if "palestrante" in t:
        return "palestrante_conference"
    if "coment" in e["fontes"]:
        return "comentario_post_webdiet"
    if "tag" in e["fontes"]:
        return "post_que_marca_webdiet"
    return "+".join(sorted(e["fontes"]))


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
            fonte_ant = set(e["fontes"])
            e["fontes"].add(fonte.strip())
            # trecho de quem cita o WebDiet vence o trecho "geral" (mesma pessoa vista em rodadas diferentes)
            vira_coment = fonte.strip() == "coment" and "coment" not in fonte_ant and "geral" in fonte_ant
            if trecho.strip() and (not e["trecho"] or vira_coment or (fonte.strip() == "coment" and SAIU.search(sem_acento(trecho)) and not SAIU.search(sem_acento(e["trecho"]))) or (USO.search(sem_acento(trecho)) and not USO.search(sem_acento(e["trecho"])))):
                e["trecho"], e["code"] = trecho.strip(), code.strip()
            elif not e["code"]:
                e["code"] = code.strip()
    linhas = []
    for u, e in pessoas.items():
        nutri = bool(NUTRI.search(u) or NUTRI.search(sem_acento(e["nome"])))
        comentou = "coment" in e["fontes"]
        if "geral" in e["fontes"] and "coment" not in e["fontes"] and not re.search(r"web ?diet", sem_acento(e["trecho"])):
            g, ordem = "e", 5   # nutri clínica sem sinal de WebDiet (escopo ampliado em 16/11)
        elif "nutricao.info" in e["trecho"] or "site webdiet" in sem_acento(e["trecho"]):
            g, ordem = "a", 0   # tem site feito pelo WebDiet: usa com certeza
        elif SAIU.search(sem_acento(e["trecho"])) and not FICA.search(sem_acento(e["trecho"])):
            g, ordem = "d", 4
        elif (comentou or "tag" in e["fontes"]) and USO.search(sem_acento(e["trecho"])):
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
            (f"https://www.threads.com/@{u}/post/{e['code']}" if "threads" in sem_acento(e["trecho"]) else f"https://www.instagram.com/p/{e['code']}/") if e["code"] else "", f"https://www.instagram.com/{u}/",
            "a verificar" + (" (privado)" if e["priv"] else ""), "não enviado", origem(e)]))
    linhas.sort(key=lambda x: (x[0], x[1]))
    with open(SAIDA, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["instagram", "grupo", "nutri_no_arroba", "trecho_comentario", "post", "perfil", "verificacao", "status_envio", "origem"])
        w.writerows(l[2] for l in linhas)
    cont = {}
    for l in linhas:
        cont[l[2][1]] = cont.get(l[2][1], 0) + 1
    print(len(linhas), "candidatas novas em", os.path.basename(SAIDA))
    for k, v in cont.items():
        print(f"  {v:5d}  {k}")


if __name__ == "__main__":
    main()
