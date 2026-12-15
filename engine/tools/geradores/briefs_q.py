"""Variação "quadro" dos Reels d1/d2 (02/11/2026): mesma voz e roteiro, edição no templates/reels-quadro
(folha branca quadriculada; cada frase vira figura e movimento: pessoas com expressão e objetos, figuras.js).
Texto na tela segue docs/copy-padrao.md (até 3 linhas, um marca-texto por bloco, sem rótulo no topo) e passa no copy_lint.py.
Sons: efeitos Kenney CC0 do acervo (audio/sfx/kenney) em cada entrada, mais whoosh e impacto gerados (sfx.py).

  python engine/tools/geradores/briefs_q.py [d1 d2]
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from roteiros_d import R
from briefs_d import FR, W, A, E, B as BD

def ln(t, at, s="big"): return {"t": t, "at": round(at, 2), "s": s}
def blo(linhas, out=None):
    d = {"at": linhas[0]["at"], "linhas": linhas}
    if out is not None: d["out"] = round(out, 2)
    return d
def beat(at, blocos, obj=None, **k):
    # a câmera nunca chega numa folha vazia: a primeira linha entra junto com a batida
    if blocos and at > 0 and blocos[0]["linhas"][0]["at"] > at + .2: blocos[0]["linhas"][0]["at"] = blocos[0]["at"] = round(at + .1, 2)
    d = {"at": round(at, 2), "blocos": blocos, "obj": obj or {"tipo": "nada"}}
    d.update(k); return d
def fig(f, x, y, s, at, **k):
    d = {"f": f, "x": x, "y": y, "s": s, "at": round(at, 2)}
    for key, v in k.items(): d[key] = round(v, 2) if isinstance(v, float) else v
    return d
def palco(*itens): return {"tipo": "palco", "itens": list(itens)}

def costura(beats):
    """Cortes no lugar (sem a câmera andar): o texto e as figuras de uma batida saem juntos, rápido, logo antes da próxima;
    figura com o mesmo "id" na batida seguinte fica no lugar e só desliza até a posição nova (as cenas se ligam)."""
    for b in beats:  # troca de bloco dentro da batida: o antigo termina de sair antes da primeira palavra do novo
        for x, y in zip(b["blocos"], b["blocos"][1:]):
            if x.get("out") is not None: x["out"] = round(min(x["out"], y["linhas"][0]["at"] - .3), 2)
    for i, b in enumerate(beats[:-1]):
        T = beats[i + 1]["at"]
        if b["blocos"] and b["blocos"][-1].get("out") is None: b["blocos"][-1]["out"] = round(T - .34, 2)
        if b["obj"]["tipo"] != "palco": continue
        prox = {it["id"]: it for it in beats[i + 1]["obj"].get("itens", []) if it.get("id")} if beats[i + 1]["obj"]["tipo"] == "palco" else {}
        for it in b["obj"]["itens"]:
            n = prox.get(it.get("id"))
            if n and it.get("sai") is None:
                fx, fy, fs = it["x"], it["y"], it["s"]
                for m in it.get("mov", []): fx, fy = m.get("x", fx), m.get("y", fy); fs = it["s"] * m.get("s", 1)
                nx, ny, ns = n["x"], n["y"], n["s"]
                n.update(x=fx, y=fy, s=fs, at=round(T - .3, 2), ent="fica", sobre=True)
                if (nx, ny, ns) != (fx, fy, fs): n["mov"] = [{"at": round(T, 2), "x": nx, "y": ny, "s": round(ns / fs, 3)}] + n.get("mov", [])
                it.update(sai=round(T - .3, 2), saida="corte")  # a figura antiga some no mesmo quadro em que a nova assume
            elif it.get("sai") is None: it.update(sai=round(T - .26, 2), saida="pop")
        # a cena nova já começa a entrar enquanto a antiga sai (sem quadro vazio entre as duas)
        for n in beats[i + 1]["obj"].get("itens", []) if beats[i + 1]["obj"]["tipo"] == "palco" else []:
            if n.get("ent") != "fica" and T - .5 < n["at"] < T + .25: n["at"] = round(T - .12, 2)
    return beats
def ex(*pares): return [{"at": round(a, 2), "e": e} for a, e in pares]

# pessoas (a mesma nutri em todas as batidas; pacientes com cara própria)
NUTRI = {"cabelo": "coque", "jaleco": True}
BIANCA = {"cabelo": "longo", "roupa": "clara", "cabeloCor": 2}
MARINA = {"cabelo": "curto", "pele": "b", "roupa": "clara"}

def fecho(r, ip):
    """Pergunta (frase ip), seleção (ip+1) e 'Quer testar? Chama a gente no direct.' (ip+2): iguais nos dois Reels."""
    a0, aq = A(r, ip), W(r, ip, "A gente")
    q = beat(a0 - .1, [
        blo([ln("Você também tem", a0, "med"), ln("esse ==problema?==", W(r, ip, "esse"))], out=aq - .12),
        blo([ln("A gente quer", aq, "med"), ln("==resolver isso.==", W(r, ip, "resolver"))])],
        palco(fig("pessoa", 540, 1400, 1.3, a0 - .1, ent="sobe", id="nutri", o=NUTRI, expr=ex((a0 - 1, "neutro"), (W(r, ip, "esse"), "duvida"), (aq, "sorri")))))
    tvoo = W(r, ip + 2, "direct") - .15; a1, a2 = A(r, ip + 1), A(r, ip + 2); ts = W(r, ip + 1, "pra testar")
    cara = [{"cabelo": "longo"}, {"cabelo": "coque", "pele": "b"}, {"cabelo": "curto", "cabeloCor": 2}, {"cabelo": "longo", "pele": "b", "roupa": "clara"}, {"cabelo": "coque", "roupa": "clara"}]
    gente = [fig("pessoa", 180 + k * 200, 1150, .48, a1 + .1 + k * .1, o=dict(cara[k], jaleco=True), sai=a2 - .05 + k * .04, saida="pop",
                 **({"circ": ts + (.25 if k == 3 else 0)} if k in (1, 3) else {}), expr=ex((a1, "neutro"), (ts + .2, "sorri"))) for k in range(4)]
    aviao = fig("aviao", 330, 1250, 1.5, a2 + .15, ent="esq", rot="Quero testar", mov=[{"at": round(tvoo, 2), "x": 780, "y": 880, "s": .6, "r": -18}],
                sai=round(tvoo + .75, 2), saida="sobe")
    c = beat(a1 - .1, [
        blo([ln("Poucas nutricionistas", a1, "med"), ln("para ==testar==", ts), ln("o que estamos construindo.", W(r, ip + 1, "o que estamos"), "med")], out=a2 - .12),
        blo([ln("Quer testar?", a2), ln("Chama a gente no ==direct.==", W(r, ip + 2, "Chama"), "med")])],
        palco(*gente, aviao))
    tf = round(tvoo + 1.3, 2)
    f = beat(tf, [], {"tipo": "fim", "at": tf - .1})
    return [q, c, f], round(tf + 1.9, 2)

Q = {}
# ---------------- d1 · dor A: o que ela contou ficou espalhado
r = "d1"
fim, dur = fecho(r, 6)
a1, a2, a3, a4, a5 = (A(r, k) for k in range(1, 6))
Q[r] = dict(dur=dur, beats=[
    # gancho: a Bianca falando; o que ela conta sai em balões com figura (leite, treino, janta, peixe)
    beat(0, [blo([ln("Ela te contou", -.6), ln("==tudo.==", W(r, 0, "tudo"))], out=a1 - .12),
             blo([ln("Você não prescreve", a1, "med"), ln("==na consulta.==", W(r, 1, "na consulta"))])],
         palco(fig("pessoa", 290, 1400, 1.2, -1, o=BIANCA, fala=[[0.1, 2.55]], expr=ex((-1, "neutro"), (3.05, "tchau")), sai=4.35, saida="dir"),
               fig("leite", 760, 900, .62, .35, balao={"lado": "e"}, circ=W(r, 0, "tudo", .15), sai=3.0),
               fig("haltere", 800, 1070, .5, .85, balao={"lado": "e"}, sai=3.08),
               fig("lua", 720, 1225, .5, 1.35, balao={"lado": "e"}, sai=3.16),
               fig("peixe", 830, 1385, .5, 1.85, balao={"lado": "e"}, risca=2.15, sai=3.24)),
         zoom0=1.3, foco=[436, 430], tzoom=1.0, punch=[W(r, 0, "tudo", .1), W(r, 1, "na consulta", .1)]),
    # depois: a nutri e a folha do plano em branco
    beat(a2 - .1, [blo([ln("Você prescreve", a2, "med"), ln("==depois.==", W(r, 2, "depois"))])],
         palco(fig("pessoa", 300, 1400, 1.2, a2 - .1, o=NUTRI, expr=ex((a2, "neutro"), (E(r, 2) - .3, "duvida"))),
               fig("folha", 740, 1330, 1.0, a2 + .25, ent="cai", r=4, o={"vazia": True}))),
    # o que ela contou se espalha: caderno, WhatsApp, memória; o que foi para a memória some
    beat(a3 - .1, [blo([ln("O que ela contou", a3, "med"), ln("ficou ==espalhado.==", W(r, 3, "ficou"))])],
         palco(fig("caderno", 210, 1220, .8, W(r, 3, "no caderno") - .1, rot="caderno"),
               fig("celular", 540, 1240, .68, W(r, 3, "no WhatsApp") - .1, rot="WhatsApp"),
               fig("nuvem", 790, 1190, .72, W(r, 3, "na sua") - .1, rot="memória"),
               fig("leite", 380, 900, .45, a3 + .1, z=9, sobre=True, mov=[{"at": W(r, 3, "no caderno"), "x": 214, "y": 1150, "s": .7, "r": -8}]),
               fig("haltere", 590, 830, .42, a3 + .2, z=9, sobre=True, mov=[{"at": W(r, 3, "no WhatsApp"), "x": 540, "y": 1130, "s": .7}]),
               fig("lua", 770, 900, .45, a3 + .3, z=9, sobre=True, mov=[{"at": W(r, 3, "na sua"), "x": 780, "y": 1120, "s": .7}], sai=E(r, 3) - .35, saida="some"),
               fig("peixe", 560, 1010, .42, a3 + .4, z=9, sobre=True, sai=W(r, 3, "na sua"), saida="some"))),
    # a dúvida: a caixa de leite; enjoo (intolerância) ou nojo (não gostava); a nutri sem saber
    beat(a4 - .1, [blo([ln("O leite era", W(r, 4, "o problema"), "med"), ln("==intolerância==", W(r, 4, "intolerância")),
                        ln("ou ela só não gostava?", W(r, 4, "ou ela"), "med")])],
         palco(fig("leite", 240, 1360, 1.15, a4 + .05, ent="cai", circ=W(r, 4, "leite"), tremer=[W(r, 4, "intolerância"), W(r, 4, "não gostava")]),
               fig("pessoa", 700, 1400, 1.1, W(r, 4, "intolerância") - .25, o=BIANCA, expr=ex((0, "neutro"), (W(r, 4, "intolerância"), "enjoo"), (W(r, 4, "não gostava"), "nojo")),
                   sai=E(r, 4) - .75, saida="some"),
               fig("pessoa", 700, 1400, 1.1, E(r, 4) - .6, id="nutri", o=NUTRI, expr=ex((0, "duvida"))))),
    # a ferroada: prescreve com o que deu pra lembrar
    beat(a5 - .1, [blo([ln("No fim, você prescreve", a5, "med"), ln("com o que deu", W(r, 5, "com o que")), ln("pra ==lembrar.==", W(r, 5, "pra lembrar"))])],
         palco(fig("pessoa", 300, 1400, 1.2, a5 - .1, id="nutri", o=NUTRI, expr=ex((0, "neutro"), (W(r, 5, "lembrar"), "cansada"))),
               fig("folha", 750, 1360, .95, a5 + .2, ent="cai", r=-3),
               fig("nuvem", 760, 960, .6, W(r, 5, "com o que"), sai=W(r, 5, "lembrar") + .2, saida="some"),
               fig("leite", 762, 910, .28, W(r, 5, "com o que") + .15, z=9, sobre=True, risca=W(r, 5, "lembrar") - .1, sai=W(r, 5, "lembrar") + .2, saida="some")),
         punch=[W(r, 5, "lembrar", .1)]),
] + fim)

# ---------------- d2 · dor B: um plano só
r = "d2"
fim, dur = fecho(r, 7)
a1, a2, a3, a4, a5, a6 = (A(r, k) for k in range(1, 7))
Q[r] = dict(dur=dur, beats=[
    # gancho: a Marina se despede, a porta fecha; o plano dela cai em branco
    beat(0, [blo([ln("A consulta", -.6), ln("==acabou.==", W(r, 0, "acabou"))], out=a1 - .12),
             blo([ln("O plano dela,", a1, "med"), ln("==não.==", W(r, 1, "não"))])],
         palco(fig("porta", 290, 1400, 1.25, -1, fecha=W(r, 0, "acabou", .05)),
               fig("pessoa", 290, 1400, 1.05, -1, sobre=True, o=MARINA, expr=ex((-1, "tchau")), sai=W(r, 0, "acabou") - .25, saida="some", z=5),
               fig("folha", 740, 1360, 1.0, a1 - .05, ent="cai", r=3, o={"vazia": True}, tremer=[W(r, 1, "não", .05)])),
         zoom0=1.3, foco=[436, 430], tzoom=1.0, punch=[W(r, 0, "acabou", .1), W(r, 1, "não", .05)]),
    # o modelo de outra paciente: a folha da Carla vira a da Marina
    beat(a2 - .1, [blo([ln("Você abre o modelo de", a2, "med"), ln("==outra paciente.==", W(r, 2, "outra"))])],
         palco(fig("folha", 310, 1320, 1.0, a2, ent="esq", r=-3, rot="Carla"),
               fig("folha", 310, 1320, 1.0, W(r, 2, "outra") - .1, r=-3, rot="Marina", z=5, sobre=True, mov=[{"at": W(r, 2, "outra"), "x": 740, "r": 3}]))),
    # troca, refaz, confere: pão vira tapioca, balança, livro com lupa
    beat(a3 - .1, [blo([ln("Troca.", W(r, 3, "troca")), ln("Refaz.", W(r, 3, "refaz")), ln("==Confere.==", W(r, 3, "confere"))])],
         palco(fig("pao", 230, 1130, .85, a3, risca=W(r, 3, "troca", .15), sai=W(r, 3, "troca", .6), saida="esq"),
               fig("tapioca", 230, 1130, .85, W(r, 3, "troca", .7), ent="dir"),
               fig("balanca", 545, 1250, .8, W(r, 3, "refaz") - .1, gira=[W(r, 3, "refaz"), W(r, 3, "confere") - .2]),
               fig("livro", 820, 1220, .68, W(r, 3, "confere") - .1),
               fig("lupa", 790, 1170, .55, W(r, 3, "confere"), z=9, sobre=True, mov=[{"at": W(r, 3, "confere", .3), "x": 870}, {"at": W(r, 3, "confere", .8), "x": 780}, {"at": W(r, 3, "confere", 1.3), "x": 860}]))),
    # parece que fechou; lembra que ela não come de manhã
    beat(a4 - .1, [blo([ln("Parece que", W(r, 4, "parece"), "med"), ln("==fechou.==", W(r, 4, "parece", .35))], out=W(r, 4, "lembra") - .12),
                   blo([ln("Lembra que ela", W(r, 4, "lembra"), "med"), ln("não come", W(r, 4, "não come")), ln("de ==manhã.==", W(r, 4, "de manhã"))])],
         palco(fig("folha", 300, 1380, 1.05, a4 - .05, ent="cai", r=-3, tremer=[W(r, 4, "não come")]),
               fig("selo", 330, 1150, 1.0, W(r, 4, "parece", .5), sobre=True, ent="zoom", r=-10, sai=W(r, 4, "lembra"), saida="pop", z=8),
               fig("sol", 790, 1000, .7, W(r, 4, "lembra"), z=3),
               fig("xicara", 780, 1360, .85, W(r, 4, "lembra") + .2, risca=W(r, 4, "não come"))),
         punch=[W(r, 4, "não come")]),
    # refaz o dia inteiro: manhã, almoço e noite de novo
    beat(a5 - .1, [blo([ln("Aí refaz", a5, "med"), ln("o dia ==inteiro.==", W(r, 5, "o dia"))])],
         palco(fig("sol", 220, 1060, .8, a5 + .05, tremer=[E(r, 5) - .1]), fig("tigela", 540, 1010, .8, a5 + .35, tremer=[E(r, 5) - .05]),
               fig("lua", 805, 1060, .72, a5 + .65, tremer=[E(r, 5)]),
               fig("folha", 540, 1400, .7, a5 + .9, ent="sobe", id="plano"))),
    # um plano só; os outros da semana esperando
    beat(a6 - .1, [blo([ln("E isso foi", a6, "med"), ln("==um plano só.==", W(r, 6, "um plano"))], out=W(r, 6, "Os outros") - .12),
                   blo([ln("Os outros da semana", W(r, 6, "Os outros"), "med"), ln("==esperando.==", W(r, 6, "esperando"))])],
         palco(fig("folha", 540, 1300, 1.1, a6, ent="pop", id="plano", rot="Marina", sai=W(r, 6, "Os outros") - .1, saida="pop"),
               *[fig("cadeira", 190 + k * 215, 1390, .78, W(r, 6, "Os outros", k * .28), ent="sobe") for k in range(4)],
               *[fig("pessoa", 190 + k * 215, 1300, .5, W(r, 6, "Os outros", .12 + k * .28), ent="cai", z=6 + k, sobre=True,
                     o=[{"cabelo": "longo"}, {"cabelo": "curto", "pele": "b"}, {"cabelo": "coque", "cabeloCor": 2}, {"cabelo": "longo", "pele": "b", "roupa": "clara"}][k],
                     expr=ex((0, "neutro"), (W(r, 6, "esperando", k * .1), "cansada"))) for k in range(4)])),
] + fim)

ALT = {
 "d1": "Reels em motion sobre uma folha branca quadriculada, com ilustrações e texto grande. A paciente Bianca fala, e o que ela conta aparece "
       "em balões: uma caixa de leite, um haltere, um prato com a lua e um peixe riscado. Ela se despede. A nutricionista fica com a folha do "
       "plano em branco. As figuras se espalham para um caderno, um celular e uma nuvem de memória, onde somem. Uma caixa de leite cai; a "
       "paciente aparece enjoada, depois com cara de nojo, e a nutricionista fica em dúvida. No fim, ela põe a mão na testa. Fecho: você "
       "também tem esse problema? A gente quer resolver isso. Cinco nutricionistas, duas escolhidas, e um avião de papel Quero testar.",
 "d2": "Reels em motion sobre uma folha branca quadriculada, com ilustrações e texto grande. A paciente Marina acena e a porta do consultório "
       "fecha. O plano dela cai em branco. A folha da Carla é copiada para a Marina. O pão é riscado e vira tapioca, o ponteiro da balança "
       "gira e uma lupa confere o livro. O selo fechou aparece, mas a xícara do café da manhã é riscada. Sol, almoço e lua voltam. Depois, "
       "quatro pacientes esperam sentadas. Fecho: você também tem esse problema? A gente quer resolver isso. Cinco nutricionistas, duas "
       "escolhidas, e um avião de papel Quero testar."}

K = "kenney/"
SOM = {"pop": (K + "interface-sounds/drop_002.ogg", .5), "cai": (K + "impact-sounds/impactSoft_medium_001.ogg", .7),
       "esq": (K + "rpg-audio/cloth1.ogg", .6), "dir": (K + "rpg-audio/cloth2.ogg", .6), "sobe": (K + "rpg-audio/cloth3.ogg", .5),
       "zoom": (K + "impact-sounds/impactPunch_medium_001.ogg", .7)}
FOLHA = (K + "rpg-audio/bookPlace1.ogg", .7)
EXPR = {"duvida": (K + "interface-sounds/question_002.ogg", .45), "enjoo": (K + "interface-sounds/error_006.ogg", .4),
        "nojo": (K + "interface-sounds/error_004.ogg", .35), "cansada": (K + "interface-sounds/minimize_006.ogg", .45),
        "tchau": (K + "interface-sounds/pluck_001.ogg", .4), "sorri": (K + "interface-sounds/confirmation_001.ogg", .35)}

def sfx(beats):
    s = [{"at": 0.0, "type": "whoosh", "g": .55, "d": .7}, {"at": 0.05, "type": "arq", "f": K + "impact-sounds/impactSoft_heavy_001.ogg", "g": .8}]
    add = lambda at, ty, g, **k: s.append(dict({"at": round(max(0, at), 2), "type": ty, "g": g}, **k))
    arq = lambda at, fg: add(at, "arq", fg[1], f=fg[0])
    for i, b in enumerate(beats):
        if i: add(b["at"] - .48, "whoosh", .45); arq(b["at"] - .45, (K + "rpg-audio/cloth4.ogg", .35))
        for a in b.get("punch", []): arq(a - .02, (K + "impact-sounds/impactSoft_medium_002.ogg", .6))
        o = b["obj"]; ti = o["tipo"]
        if ti == "palco":
            for it in o["itens"]:
                a = it["at"]
                if a > .05 and it.get("ent") != "fica": arq(a + (.1 if it.get("ent") == "cai" else .02), FOLHA if it["f"] == "folha" and it.get("ent") == "cai" else SOM[it.get("ent", "pop")])
                if it.get("risca") is not None: arq(it["risca"], (K + "interface-sounds/scratch_002.ogg", .8))
                if it.get("circ") is not None: add(it["circ"], "whoosh", .3, d=.3)
                for k in it.get("tremer", []): arq(k, (K + "impact-sounds/impactSoft_medium_003.ogg", .55))
                for m in it.get("mov", []): add(m["at"] - .05, "whoosh", .3, d=.35)
                prev = None
                for e in it.get("expr", []):
                    if e["at"] > .1 and e["e"] in EXPR and e["e"] != prev: arq(e["at"], EXPR[e["e"]])
                    prev = e["e"]
                if it.get("sai") is not None and it.get("saida") in ("esq", "dir", "sobe"): add(it["sai"], "whoosh", .4, d=.4)
                if it["f"] == "porta" and it.get("fecha") is not None: arq(it["fecha"], (K + "rpg-audio/doorClose_2.ogg", .9))
                if it["f"] == "balanca" and it.get("gira"):
                    g0, g1 = it["gira"]; k = 0
                    while g0 + k * .18 < g1: add(g0 + k * .18, "tick", .25); k += 1
                if it["f"] == "selo": arq(it["at"] + .05, (K + "impact-sounds/impactPunch_heavy_001.ogg", .7))
        if ti == "fim": arq(o["at"], (K + "interface-sounds/confirmation_002.ogg", .5))
    out = sorted(s, key=lambda x: x["at"])
    return out

if __name__ == "__main__":
    only = sys.argv[1:]
    for r, q in Q.items():
        if only and r not in only: continue
        f = f"briefs/2026-11-02-{r}-{R[r][0]}-quadro-reels.json"
        for i, b in enumerate(q["beats"][:-1]): b["end"] = q["beats"][i + 1]["at"]
        q["beats"][-1]["end"] = q["dur"]
        leg = dict(BD[r]["legenda"]); leg["alt"] = ALT[r]
        leg["instagram"] = leg["instagram"].replace("para testar o que a gente está construindo", "para testar o que estamos construindo")
        costura(q["beats"])
        out = {"_nota": "Variação quadro (02/11/2026) de " + BD[r]["nota"], "estilo": "quadro", "cortes": True, "size": [1080, 1920], "fps": 30,
               "duration": q["dur"], "vo": FR[r], "keywords": [], "sfx": sfx(q["beats"]), "segments": [], "beats": q["beats"], "legenda": leg}
        json.dump(out, open(f, "w"), ensure_ascii=False, indent=1)
        print(f, q["dur"])
