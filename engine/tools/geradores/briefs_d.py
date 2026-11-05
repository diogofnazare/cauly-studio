"""Briefs dos Reels d1-d2 (02/11/2026): escopo das duas dores (docs/escopo-dores.md). Só dor, pergunta e convite
para testar no direct; nada de tela da plataforma. Lê os tempos reais da voz em assets/audio/<r>/voz.frases.json.

  python engine/tools/geradores/briefs_d.py [d1 d2]
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from roteiros_d import R

FR = {r: json.load(open(f"assets/audio/{r}/voz.frases.json"))["vo"] for r in R}
def W(r, i, frag, off=0.0):
    """Quando a voz começa a dizer `frag` na frase i. Usa o tempo real de cada palavra ("w", de engine/tools/palavras.py);
    sem ele, estima pela posição do trecho na frase."""
    f = FR[r][i]; t = f["text"]; k = t.find(frag); assert k >= 0, (r, i, frag)
    if f.get("w"):
        n = len(t[:k].split()) if k == 0 or t[k - 1] == " " else len(t[:k].split()) - 1
        return round(f["w"][n][1] + off, 2)
    return round(f["at"] + (f["end"] - f["at"]) * k / len(t) + off, 2)
def WE(r, i, frag):
    """Quando a voz termina a última palavra de `frag` na frase i."""
    f = FR[r][i]; t = f["text"]; k = t.find(frag); assert k >= 0 and f.get("w"), (r, i, frag)
    n = len(t[:k + len(frag)].split()) - 1
    return round(f["w"][n][2], 2)
def A(r, i): return round(FR[r][i]["at"], 2)
def E(r, i): return round(FR[r][i]["end"], 2)
def L(t, at, size="big", y=250, **k): d = {"t": t, "at": round(at, 2), "size": size, "y": y}; d.update(k); return d
def cena(scene, at, **k):
    d = {"at": round(at, 2), "kind": "cena", "scene": scene, "caps": False, "in": k.pop("tin", "whip")}; d.update(k); return d
def tipo(at, lines, **k): d = {"at": round(at, 2), "kind": "type", "theme": "dark", "in": "cut", "lines": lines}; d.update(k); return d

def fecho(r, ip):
    """Pergunta + convite (iguais nos dois Reels): frase ip = pergunta, ip+1 = seleção, ip+2 = 'Quer testar? Chama a gente no direct.'"""
    a8 = A(r, ip + 2); ta = round(a8 + .55, 2); te = round(max(E(r, ip + 2) + .2, a8 + 2.0), 2)
    segs = [
        tipo(A(r, ip) - .2, [L("Você também tem", A(r, ip), "med", 640, dimAt=W(r, ip, "A gente")),
                             L("**esse problema?**", W(r, ip, "esse problema"), "big", 730, dimAt=W(r, ip, "A gente")),
                             L("A gente quer", W(r, ip, "A gente"), "med", 900), L("**resolver isso.**", W(r, ip, "resolver"), "big", 990)]),
        cena("direct", A(r, ip + 1) - .1, titulo="Selecionando poucas<br>nutricionistas<br>pra testar.", t2="Quer testar?<br>Chama a gente no direct.",
             at2=a8, nutris=["A", "C", "J", "L", "M"], sel=[1, 3], tsel=W(r, ip + 1, "pra testar"), ttoque=ta, tdig=[round(ta + .4, 2), round(ta + 1.2, 2)], tenvia=te, msg="Quero testar"),
    ]
    tf = round(te + 1.1, 2)
    segs.append({"at": tf, "kind": "end", "in": "zoom", "t": "", "tlogo": round(tf + .15, 2), "fade": 0.6})
    return segs, round(tf + 1.7, 2)

def sfx_auto(segs):
    s = [{"at": 0.03, "type": "thump", "g": 0.9}]
    add = lambda at, ty, g: s.append({"at": round(max(0, at), 2), "type": ty, "g": g})
    for g in segs:
        a = g["at"]; sc = g.get("scene")
        if a > 0 and g["kind"] != "end": add(a - .05, "whoosh" if g.get("in", "cut") != "cut" else "thump", .45 if g.get("in") != "cut" else .6)
        if sc == "fala":
            for c in g.get("falas", []): add(c["at"], "pop", .45)
        if sc == "form":
            for c in g.get("campos", []):
                cps = c.get("cps", 26)
                if cps < 100:
                    for k in range(0, min(len(c["v"]), 16), 2): add(c["at"] + k / cps, "tick", .28)
            for e in g.get("erros", []): add(e["at"], "buzz", .7)
            if g.get("contador"): add(g["contador"]["at"], "pop", .5)
        if sc == "teclas":
            for q in g.get("seq", []):
                for j, _ in enumerate(q["k"]): add(q["at"] + j * .1, "clack", .6)
        if sc == "apps":
            for c in g.get("cards", []): add(c.get("at", a), "whoosh", .35)
            if g.get("leque") is not None: add(g["leque"], "whoosh", .5)
        if sc == "notas": add(g["tcafe"], "tick", .5); add(g.get("tq", g["tcafe"] + .5), "pop", .6)
        if sc == "metade": add(g["tvolta"], "whoosh", .45); add(g["tmet"], "tick", .5)
        if sc == "repete":
            for v in g.get("vezes", []): add(v - .15, "whoosh", .35)
        if sc == "direct":
            add(g["ttoque"], "click", .55); t0, t1 = g["tdig"]; k = 0
            while t0 + k * .15 < t1: add(t0 + k * .15, "tick", .35); k += 1
            add(g["tenvia"], "pop", .8)
        if g["kind"] == "end": add(g["tlogo"], "plim", .6)
    out = []
    for x in sorted(s, key=lambda x: x["at"]):
        if out and abs(out[-1]["at"] - x["at"]) < .06 and out[-1]["type"] == x["type"]: continue
        out.append(x)
    return out

def leg(txt, alt, pc, tags):
    return dict(densidade="media", instagram=txt, hashtags=tags, alt=alt, primeiro_comentario=pc)
CONVITE = ("Você também tem esse problema? A gente quer resolver isso.\n\nEstamos selecionando poucas nutricionistas para testar "
           "o que estamos construindo. Quer testar? Chama a gente no direct.")
B = {}

# ---------------- d1 · dor A: sem o contexto clínico da paciente na hora de prescrever
r = "d1"
fim, dur = fecho(r, 6)
segs = [
 cena("fala", 0, tin="cut", nome="Bianca Rocha", sub="1ª consulta", ini="B", y=520, tcala=A(r, 1),
      falas=[{"t": "trabalho em pé o dia todo", "at": .15}, {"t": "não consigo comer cedo", "at": .75},
             {"t": "o <span class=\"mark\">leite</span> me faz mal", "at": 1.35}, {"t": "intestino preso", "at": 1.95}],
      marca={"i": 2, "at": 2.2},
      lines=[L("A paciente te contou", 0, "med", 250), L("**tudo.**", W(r, 0, "tudo"), "big", 330)]),
 tipo(A(r, 1) - .1, [L("Só que você", A(r, 1), "med", 700), L("**não prescreve**", W(r, 1, "não prescreve"), "big", 790),
                     L("na consulta.", W(r, 1, "na consulta"), "big", 910)]),
 cena("form", A(r, 2) - .1, titulo="Plano alimentar · Bianca", y=540,
      campos=[{"l": "Café da manhã", "v": "Pão integral com", "at": round(A(r, 2) + .3, 2), "cps": 9},
              {"l": "Almoço", "v": "", "at": 99}, {"l": "Lanche da tarde", "v": "", "at": 99}],
      lines=[L("Prescreve **depois,**", A(r, 2), "big", 250), L("com o plano aberto.", W(r, 2, "com o plano"), "med", 380)]),
 cena("apps", A(r, 3) - .1, y=520, leque=W(r, 3, "na sua memória", .45),
      cards=[{"tipo": "caderno", "rotulo": "Anotações", "at": round(A(r, 3) + .35, 2), "linhas": ["Bianca · 1ª consulta", "em pé o dia todo", "leite → ?", "não come cedo"]},
             {"tipo": "whatsapp", "rotulo": "Bianca", "at": W(r, 3, "no WhatsApp"), "linhas": [["Nutri, esqueci de falar"], ["o leite me deixa estufada"], ["Anotado", 1]]},
             {"tipo": "memoria", "rotulo": "Memória", "at": W(r, 3, "na sua memória"), "linhas": ["era leite ou queijo?", "almoço correndo", "intestino..."]}],
      lines=[L("O que ela contou", A(r, 3), "med", 250), L("ficou **espalhado.**", W(r, 3, "ficou espalhado"), "big", 330)]),
 cena("notas", A(r, 4) - .1, label="Anotações · Bianca", tcafe=W(r, 4, "leite"), tq=W(r, 4, "ou ela só"),
      notes=["em pé o dia todo", "<span class=\"mark\">leite</span> → ?", "não come cedo", "intestino preso"],
      lines=[L("Intolerância,", W(r, 4, "intolerância"), "med", 250), L("ou **não gostava?**", W(r, 4, "ou ela só"), "big", 330)]),
 tipo(A(r, 5) - .3, [L("No fim, você prescreve", A(r, 5), "med", 700), L("com o que", W(r, 5, "com o que"), "med", 790),
                     L("**deu pra lembrar.**", W(r, 5, "deu pra"), "big", 880)]),
] + fim
B[r] = dict(segs=segs, dur=dur,
 nota="Reels d1 (02/11/2026), dor A do escopo (docs/escopo-dores.md): a paciente conta tudo na consulta, mas a prescrição acontece depois, "
      "com o que ela contou espalhado entre caderno, WhatsApp e memória; fica a dúvida (leite: intolerância ou não gostava?) e a nutri prescreve "
      "com o que deu pra lembrar. Fecho: pergunta + convite para testar no direct. Sem tela da plataforma. Paciente fictícia. Voz Fernanda (ElevenLabs).",
 legenda=leg("A paciente te contou tudo na consulta. Só que você não prescreve na consulta.\n\nPrescreve depois, com o plano aberto, e o que ela "
             "contou ficou espalhado: no caderno, no WhatsApp, na sua memória. Aí bate a dúvida: o problema com o leite era intolerância, ou ela "
             "só não gostava? No fim, você prescreve com o que deu pra lembrar.\n\n" + CONVITE,
             "Reels em motion. A paciente Bianca fala na primeira consulta e as frases dela aparecem em balões: trabalho em pé o dia todo, não "
             "consigo comer cedo, o leite me faz mal, intestino preso. Depois, o plano alimentar dela aberto com o café da manhã pela metade. O "
             "que ela contou está num caderno, numa conversa de WhatsApp e numa nuvem de memória borrada. Nas anotações, leite está grifado com "
             "um ponto de interrogação. Frase: no fim, você prescreve com o que deu pra lembrar. Fecho: você também tem esse problema? A gente "
             "quer resolver isso. Uma mensagem Quero testar é enviada no direct da Cauly.",
             "Na hora de prescrever, onde está o que a paciente te contou?",
             ["#nutricionista", "#prescricaonutricional", "#planoalimentar", "#consultorionutricional", "#nutricao"]))

# ---------------- d2 · dor B: a prescrição demora demais
r = "d2"
fim, dur = fecho(r, 7)
t3 = [W(r, 3, "troca"), W(r, 3, "refaz"), W(r, 3, "confere")]
segs = [
 cena("metade", 0, tin="cut", label="Plano alimentar · Marina", tvolta=.7, tab=A(r, 1), tmet=W(r, 1, "não"),
      pile=["Consulta · Marina", "Anotações", "WhatsApp", "Agenda"],
      lines=[L("A consulta acabou", A(r, 0), "med", 250, out=A(r, 1) - .1), L("**faz tempo.**", W(r, 0, "faz tempo"), "big", 340, out=A(r, 1) - .1),
             L("O plano dela,", A(r, 1), "med", 250), L("**não.**", W(r, 1, "não"), "big", 340)]),
 cena("teclas", A(r, 2) - .1, y=780, seq=[{"at": W(r, 2, "abre"), "k": ["Ctrl", "C"]}, {"at": W(r, 2, "outra paciente"), "k": ["Ctrl", "V"]}],
      vezes={"at": A(r, 2) - .1, "t": "Carla → Marina"},
      lines=[L("O modelo de", A(r, 2), "med", 250), L("**outra paciente.**", W(r, 2, "outra"), "big", 340)]),
 cena("form", A(r, 3) - .1, titulo="Plano alimentar · Marina", y=520,
      campos=[{"l": "Café da manhã", "v": "Tapioca com ovo", "at": t3[0], "cps": 24},
              {"l": "Quantidades", "v": "2 col. de goma · 1 ovo", "at": t3[1], "cps": 30},
              {"l": "Conferir na tabela", "v": "energia, proteína, fibra", "at": t3[2], "cps": 30}],
      lines=[L("**Troca,**", t3[0], "big", 300, out=t3[1] - .05), L("**refaz,**", t3[1], "big", 300, out=t3[2] - .05), L("**confere.**", t3[2], "big", 300)]),
 cena("form", A(r, 4) - .1, tin="cut", titulo="Plano alimentar · Marina", y=640,
      campos=[{"l": "Café da manhã", "v": "Tapioca com ovo", "at": A(r, 4) - .1, "cps": 400},
              {"l": "Almoço", "v": "Arroz, feijão e frango", "at": A(r, 4) - .1, "cps": 400},
              {"l": "Jantar", "v": "Omelete e salada", "at": A(r, 4) - .1, "cps": 400}],
      contador={"at": W(r, 4, "parece que fechou", .3), "t": "✓ pronto"}, erros=[{"campo": 0, "at": W(r, 4, "não come")}],
      lines=[L("Parece que **fechou.**", W(r, 4, "parece"), "big", 250, out=W(r, 4, "lembra") - .05),
             L("Ela não come", W(r, 4, "lembra"), "med", 250), L("**de manhã.**", W(r, 4, "não come"), "big", 330)]),
 cena("repete", A(r, 5) - .1, y=440, vezes=[A(r, 5) - .05, round(A(r, 5) + .4, 2), round(A(r, 5) + .85, 2)],
      rotulos=["Plano alimentar · Marina"] * 3, frases=["Lanche da manhã: fruta e iogurte", "Almoço: arroz, feijão e frango", "Jantar: omelete e salada"],
      contador=False, cps=40, lines=[L("Refaz o **dia inteiro.**", A(r, 5), "big", 250)]),
 cena("apps", A(r, 6) - .3, y=640, leque=W(r, 6, "continuam"),
      cards=[{"tipo": "plano", "rotulo": "Marina", "at": A(r, 6) - .25}] + [{"tipo": "plano", "rotulo": n, "at": W(r, 6, "Os outros", k * .3)} for k, n in enumerate(["Bruna", "Paula", "Renata", "Carol"])],
      lines=[L("E isso foi", A(r, 6), "med", 250, out=W(r, 6, "Os outros") - .05), L("**um plano só.**", W(r, 6, "um plano"), "big", 340, out=W(r, 6, "Os outros") - .05),
             L("Os outros da semana", W(r, 6, "Os outros"), "med", 250), L("**continuam esperando.**", W(r, 6, "continuam"), "big", 340)]),
] + fim
B[r] = dict(segs=segs, dur=dur,
 nota="Reels d2 (02/11/2026), dor B do escopo (docs/escopo-dores.md): a consulta acabou e o plano não; modelo de outra paciente, troca, refaz "
      "quantidade, confere, e quando fecha lembra que ela não come de manhã e refaz o dia; um plano só, e a fila da semana esperando. Fecho: "
      "pergunta + convite para testar no direct. Sem tela da plataforma. Paciente fictícia. Voz Fernanda (ElevenLabs).",
 legenda=leg("A consulta da Marina acabou faz tempo. O plano dela, não.\n\nVocê abre o modelo de outra paciente, troca o café da manhã, refaz "
             "as quantidades, confere na tabela, e quando parece que fechou, lembra que ela não come de manhã. Aí refaz o dia inteiro. E isso "
             "foi um plano só. Os outros da semana continuam esperando.\n\n" + CONVITE,
             "Reels em motion. O plano alimentar da Marina aparece aberto pela metade. As teclas Ctrl C e Ctrl V copiam o modelo de outra paciente. "
             "No plano, o café da manhã vira tapioca com ovo, as quantidades e a conferência na tabela são digitadas. O plano ganha o selo pronto, "
             "mas o café da manhã fica vermelho e treme: ela não come de manhã. As refeições são digitadas de novo. Depois, cinco planos de "
             "pacientes diferentes se abrem em leque. Fecho: você também tem esse problema? A gente quer resolver isso. Uma mensagem Quero "
             "testar é enviada no direct da Cauly.",
             "Quanto tempo levou a sua última prescrição?",
             ["#nutricionista", "#prescricaonutricional", "#planoalimentar", "#consultorionutricional", "#nutricao"]))

if __name__ == "__main__":
    only = sys.argv[1:]
    for r, b in B.items():
        if only and r not in only: continue
        f = f"briefs/2026-11-02-{r}-{R[r][0]}-reels.json"
        out = {"_nota": b["nota"], "size": [1080, 1920], "fps": 30, "duration": b["dur"], "vo": FR[r], "keywords": [],
               "sfx": sfx_auto(b["segs"]), "segments": b["segs"], "legenda": b["legenda"]}
        json.dump(out, open(f, "w"), ensure_ascii=False, indent=1)
        print(f, b["dur"])
