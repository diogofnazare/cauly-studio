"""Monta a fila de novas abordagens do dia (meta: 160 enviadas; a fila leva 200 para cobrir ~20% de pulos).

  python fila_do_dia.py [AAAA-MM-DD] [--n 200] [--bloco 100]          # lista quente (A e B, usam o WebDiet)
  python fila_do_dia.py [AAAA-MM-DD] --fria [--n 200] [--bloco 100]   # lista fria (E): abertura que pergunta o software

Desde 18/11 (Diego): 200 quentes + 200 frias por dia útil, em filas separadas.

Pega as próximas candidatas do grupo B (mesma ordem das rodadas 701-1001) que ainda não estão em nenhuma
fila, em brutos/excluidas.txt ou no CRM. Grava AAAA-MM-DD-fila-INICIO-FIM.csv com a coluna bloco
(manha / tarde) para o PC enviar em dois blocos. Não envia nada: o envio é feito pelo PC com o ok do Diego.
Nunca monta fila para sábado ou domingo.
"""
import csv, glob, json, os, sys
from datetime import date, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
CAND = os.path.join(AQUI, "2026-11-04-candidatas-webdiet.csv")
TEXTO = ("Oi, tudo bem? Vi que você usa o WebDiet. Estamos desenvolvendo algo que funciona junto com ele "
         "e mostra o contexto clínico da paciente ao lado do perfil dela. Quer ver?")
# Abertura nova (pergunta o software). Fica vazia até o Diego escolher a versão 1, 2 ou 3; enquanto vazia,
# o grupo E (nutri clínica, software desconhecido) não entra na fila. A e B (já sabemos que usam o WebDiet)
# continuam com TEXTO; E recebe TEXTO_SOFTWARE e só entra depois que A e B acabarem (pedido do Diego, 16/11).
TEXTO_SOFTWARE = "Oi, tudo bem? Separamos algo exclusivo para nutricionistas, mas antes preciso saber: qual software você usa hoje para prescrever?"
HOJE = ""   # dia da fila; definido em montar()
norm = lambda x: x.strip().lstrip("@").lower()


def ja_usados():
    usados, ultima = set(), 0
    for f in glob.glob(os.path.join(AQUI, "*fila*.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            if r.get("status", "") in ("", "aguardando_aprovacao") and HOJE not in os.path.basename(f):
                continue   # sobrou de outro dia sem uso: volta para as candidatas (as de hoje seguem reservadas)
            usados.add(norm(r.get("instagram", "")))
            try:
                ultima = max(ultima, int(r.get("ordem") or 0))
            except ValueError:
                pass
    for l in open(os.path.join(AQUI, "brutos", "excluidas.txt"), encoding="utf-8"):
        if l.strip():
            usados.add(norm(l.split("|")[0]))
    try:
        usados |= {c["h"].lower() for c in json.load(open(os.path.join(AQUI, "crm", "kanban", "contatos.json"), encoding="utf-8"))}
    except (OSError, ValueError):
        pass
    return usados, ultima


def candidatas(usados, fria=False):
    """Lista de 04/11 (só grupo B) e depois as listas novas (*candidatas-webdiet-v*.csv, da thread de leads):
    grupo A primeiro, depois os B; grupo C fica de fora; privados ("a verificar (privado)") vão para o fim."""
    vistos, abertos, privados = set(usados), [], []
    arqs = [CAND] + sorted(glob.glob(os.path.join(AQUI, "*candidatas-webdiet-v*.csv")))
    for i, f in enumerate(arqs):
        rows = list(csv.DictReader(open(f, encoding="utf-8")))
        if i == 0:
            rows = [r for r in rows if r["grupo"].startswith("B")]
        else:
            rows = [r for r in rows if r["grupo"][:1] in ("ABE" if TEXTO_SOFTWARE else "AB")]
            rows.sort(key=lambda r: r["grupo"][:1])   # E (software desconhecido) depois de A e B   # estável: A antes de B, mantendo a ordem da coleta
        for r in rows:
            h = norm(r["instagram"])
            if not h or h in vistos:
                continue
            vistos.add(h)
            (privados if "privado" in r.get("verificacao", "").lower() else abertos).append(r)
    todos = abertos + privados
    todos.sort(key=lambda r: r.get("grupo", "")[:1] == "E")   # E (abertura nova) só depois de acabar A e B
    if fria:
        return [r for r in todos if r.get("grupo", "")[:1] == "E"]
    return [r for r in todos if r.get("grupo", "")[:1] != "E"]


def montar(dia, n=200, bloco=100, fria=False):
    if dia.weekday() >= 5:
        sys.exit(f"{dia} é fim de semana: sem fila (o Diego não quer disparo no sábado ou domingo).")
    global HOJE
    HOJE = dia.isoformat()
    usados, ultima = ja_usados()
    cand = candidatas(usados, fria)
    pega = cand[:n]
    if not pega:
        sys.exit("Acabaram as candidatas: é preciso uma nova coleta de perfis (thread Ampliar lista de leads WebDiet).")
    ini = ultima + 1
    tipo = "fila-fria" if fria else "fila"
    nome = os.path.join(AQUI, f"{dia.isoformat()}-{tipo}-{ini}-{ini + len(pega) - 1}.csv")
    existe = [x for x in glob.glob(os.path.join(AQUI, f"{dia.isoformat()}-fila-*.csv")) if ("-fila-fria-" in x) == fria]
    if existe and "--extra" not in sys.argv:
        sys.exit(f"Já existe fila para {dia}.")
    with open(nome, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ordem", "instagram", "link_perfil", "comentario", "mensagem", "status", "enviado_em", "bloco"])
        for i, r in enumerate(pega):
            h = norm(r["instagram"])
            w.writerow([ini + i, "@" + h, f"https://www.instagram.com/{h}/", r.get("trecho_comentario", ""), (TEXTO_SOFTWARE if r.get("grupo", "")[:1] == "E" else TEXTO), "aguardando_aprovacao",
                        "", "manha" if i < bloco else "tarde"])
    resto = len(cand) - len(pega)
    print(os.path.basename(nome), f"{len(pega)} perfis ({min(bloco, len(pega))} manhã, {max(0, len(pega) - bloco)} tarde).",
          f"Restam {resto} candidatas, cerca de {resto // max(1, n)} dias.")
    return nome


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if len(x) == 10 and x[4] == "-"]
    dia = date.fromisoformat(a[0]) if a else date.today()
    n = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 200
    b = int(sys.argv[sys.argv.index("--bloco") + 1]) if "--bloco" in sys.argv else 100
    montar(dia, n, b, "--fria" in sys.argv)
