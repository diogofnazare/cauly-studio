"""Variação "quadro" dos Reels d1/d2 (02/11/2026): mesma voz e roteiro, edição nova no templates/reels-quadro
(folha branca quadriculada, só papel, caneta e marca-texto; nada que lembre tela de sistema).
Texto na tela segue docs/copy-padrao.md (rótulo, até 3 linhas, um marca-texto por bloco) e passa no copy_lint.py.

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
def beat(at, blocos, obj=None, rotulo=None, **k):
    # a câmera nunca chega numa folha vazia: a primeira linha entra junto com a batida
    if blocos and at > 0 and blocos[0]["linhas"][0]["at"] > at + .2: blocos[0]["linhas"][0]["at"] = blocos[0]["at"] = round(at + .1, 2)
    d = {"at": round(at, 2), "blocos": blocos, "obj": obj or {"tipo": "nada"}}
    if rotulo: d["rotulo"] = rotulo
    d.update(k); return d

def fecho(r, ip):
    """Pergunta (frase ip), seleção (ip+1) e 'Quer testar? Chama a gente no direct.' (ip+2): iguais nos dois Reels."""
    q = beat(A(r, ip) - .1, [
        blo([ln("Você também tem", A(r, ip), "med"), ln("esse ==problema?==", W(r, ip, "esse"))], out=W(r, ip, "A gente") - .12),
        blo([ln("A gente quer", W(r, ip, "A gente"), "med"), ln("==resolver isso.==", W(r, ip, "resolver"))])], meio=True)
    tvoo = W(r, ip + 2, "direct") - .15
    c = beat(A(r, ip + 1) - .1, [
        blo([ln("Poucas nutricionistas", A(r, ip + 1), "med"), ln("pra ==testar.==", W(r, ip + 1, "pra testar"))], out=A(r, ip + 2) - .12),
        blo([ln("Quer testar?", A(r, ip + 2)), ln("Chama a gente no ==direct.==", W(r, ip + 2, "Chama"), "med")])],
        {"tipo": "convite", "nutris": ["A", "C", "J", "L", "M"], "sel": [1, 3], "at": A(r, ip + 1) + .1, "tsel": W(r, ip + 1, "pra testar"),
         "tnota": A(r, ip + 2) + .15, "tvoo": round(tvoo, 2), "msg": "Quero testar", "para": "@caulyapp"}, rotulo="Convite")
    tf = round(tvoo + 1.5, 2)
    f = beat(tf, [], {"tipo": "fim", "at": tf + .1})
    return [q, c, f], round(tf + 1.9, 2)

Q = {}
# ---------------- d1 · dor A: o que ela contou ficou espalhado
r = "d1"
fim, dur = fecho(r, 6)
Q[r] = dict(dur=dur, beats=[
    beat(0, [blo([ln("Ela te contou", -.6), ln("==tudo.==", W(r, 0, "tudo"))], out=A(r, 1) - .12),
             blo([ln("Você não prescreve", A(r, 1), "med"), ln("==na consulta.==", W(r, 1, "na consulta"))])],
         {"tipo": "citacoes", "itens": [
             {"t": "O leite me faz mal.", "x": 110, "y": 790, "at": .3, "r": -3},
             {"t": "Treino cedo.", "x": 470, "y": 935, "at": .75, "r": 2.5},
             {"t": "Janto tarde.", "x": 150, "y": 1080, "at": 1.2, "r": 1.5},
             {"t": "Peixe, não.", "x": 500, "y": 1225, "at": 1.65, "r": -2}]},
         rotulo="1ª consulta · Bianca", zoom0=1.3, foco=[436, 430], tzoom=1.0, punch=[W(r, 0, "tudo", .1), W(r, 1, "na consulta", .1)]),
    beat(A(r, 2) - .1, [blo([ln("Você prescreve", A(r, 2), "med"), ln("==depois.==", W(r, 2, "depois"))])],
         {"tipo": "folha", "at": A(r, 2) - .05, "titulo": "Plano da Bianca", "linhas": [{}, {}, {}, {}]}, rotulo="Com o plano aberto"),
    beat(A(r, 3) - .1, [blo([ln("O que ela contou", A(r, 3), "med"), ln("ficou ==espalhado.==", W(r, 3, "ficou"))])],
         {"tipo": "espalha", "inicio": A(r, 3) + .1, "itens": [
             {"tipo": "caderno", "pos": [250, 860], "at": W(r, 3, "no caderno"), "rotulo": "caderno", "frag": "leite?"},
             {"tipo": "celular", "pos": [810, 880], "at": W(r, 3, "no WhatsApp"), "rotulo": "WhatsApp", "frag": "me faz mal"},
             {"tipo": "memoria", "pos": [500, 1180], "at": W(r, 3, "na sua"), "rotulo": "memória", "frag": "era o leite?", "apaga": E(r, 3) - .3}]}),
    beat(A(r, 4) - .1, [blo([ln("O leite era", W(r, 4, "o problema"), "med"), ln("==intolerância==", W(r, 4, "intolerância")),
                             ln("ou ela só não gostava?", W(r, 4, "ou ela"), "med")])],
         {"tipo": "duvida", "palavra": "leite", "pw": 230, "y": 820, "at": A(r, 4) + .1,
          "opcoes": [{"t": "intolerância", "at": W(r, 4, "intolerância")}, {"t": "não gostava", "at": W(r, 4, "não gostava")}],
          "troca": [W(r, 4, "intolerância", .5), W(r, 4, "não gostava", .3), round(E(r, 4) - .7, 2), round(E(r, 4) - .35, 2)],
          "tq": round(E(r, 4) - .05, 2)}, rotulo="A dúvida", punch=[W(r, 4, "intolerância", .1)]),
    beat(A(r, 5) - .1, [blo([ln("No fim, você prescreve", A(r, 5), "med"), ln("com o que deu", W(r, 5, "com o que")),
                             ln("pra ==lembrar.==", W(r, 5, "pra lembrar"))])],
         {"tipo": "folha", "at": A(r, 5) - .1, "titulo": "Plano da Bianca", "y": 830, "h": 540, "tremer": [W(r, 5, "lembrar", .25)], "linhas": [
             {"t": "café: pão e ovo", "at": A(r, 5) + .2},
             {"t": "leite: ?", "w": 170, "at": A(r, 5) + .55, "circ": W(r, 5, "lembrar") - .1},
             {"t": "lanche: fruta", "at": A(r, 5) + .9}, {}]}, punch=[W(r, 5, "lembrar", .1)]),
] + fim)

# ---------------- d2 · dor B: um plano só
r = "d2"
fim, dur = fecho(r, 7)
FEITO = [{"t": "café: tapioca e ovo", "w": 470}, {"t": "almoço: arroz e frango"}, {"t": "jantar: sopa"}]
Q[r] = dict(dur=dur, beats=[
    beat(0, [blo([ln("A consulta", -.6), ln("==acabou.==", W(r, 0, "acabou"))], out=A(r, 1) - .12),
             blo([ln("O plano dela,", A(r, 1), "med"), ln("==não.==", W(r, 1, "não"))])],
         {"tipo": "folha", "at": .35, "titulo": "Plano da Marina", "linhas": [{}, {}, {}, {}], "tremer": [W(r, 1, "não", .05)]},
         rotulo="Depois da consulta", zoom0=1.3, foco=[436, 430], tzoom=1.0, punch=[W(r, 0, "acabou", .1), W(r, 1, "não", .05)]),
    beat(A(r, 2) - .1, [blo([ln("Você abre o modelo de", A(r, 2), "med"), ln("==outra paciente.==", W(r, 2, "outra"))])],
         {"tipo": "folha", "at": A(r, 2) - .1, "titulo": "Plano da Carla", "titulo_w": 360, "titulo_risca": W(r, 2, "paciente", .1),
          "titulo_novo": {"t": "Marina", "at": W(r, 2, "paciente", .35)},
          "linhas": [{"t": "café: pão e ovo", "at": A(r, 2) + .1}, {"t": "almoço: arroz e frango", "at": A(r, 2) + .3}, {"t": "jantar: sopa", "at": A(r, 2) + .5}, {}]},
         rotulo="O modelo"),
    beat(A(r, 3) - .1, [blo([ln("Troca.", W(r, 3, "troca")), ln("Refaz.", W(r, 3, "refaz")), ln("==Confere.==", W(r, 3, "confere"))])],
         {"tipo": "folha", "at": -1, "titulo": "Plano da Marina", "linhas": [
             {"t": "café: pão e ovo", "w": 360, "at": -1, "risca": W(r, 3, "troca", .2), "novo": {"t": "tapioca", "at": W(r, 3, "troca", .45)}},
             {"t": "arroz: 4 colheres", "w": 400, "at": -1, "risca": W(r, 3, "refaz", .2), "novo": {"t": "3", "at": W(r, 3, "refaz", .45)}},
             {"t": "confere na tabela", "w": 400, "at": W(r, 3, "confere"), "tique": W(r, 3, "confere", .5)}, {}]}),
    beat(A(r, 4) - .1, [blo([ln("Parece que", W(r, 4, "parece"), "med"), ln("==fechou.==", W(r, 4, "parece", .35))], out=W(r, 4, "lembra") - .12),
                        blo([ln("Lembra que ela", W(r, 4, "lembra"), "med"), ln("não come", W(r, 4, "não come")), ln("de ==manhã.==", W(r, 4, "de manhã"))])],
         {"tipo": "folha", "at": -1, "titulo": "Plano da Marina", "y": 860, "h": 520,
          "linhas": [dict(FEITO[0], at=-1, circ=W(r, 4, "não come")), dict(FEITO[1], at=-1), dict(FEITO[2], at=-1)],
          "selo": {"t": "fechou", "at": W(r, 4, "parece", .5), "some": W(r, 4, "lembra")}, "tremer": [W(r, 4, "não come")]}, punch=[W(r, 4, "não come")]),
    beat(A(r, 5) - .1, [blo([ln("Aí refaz", A(r, 5), "med"), ln("o dia ==inteiro.==", W(r, 5, "o dia"))])],
         {"tipo": "folha", "at": -1, "titulo": "Plano da Marina", "linhas": [dict(x, at=-1) for x in FEITO] + [{}],
          "rabisco": A(r, 5) + .15, "nova": round(A(r, 5) + .8, 2), "nova_titulo": "Plano da Marina"}),
    beat(A(r, 6) - .1, [blo([ln("E isso foi", A(r, 6), "med"), ln("==um plano só.==", W(r, 6, "um plano"))], out=W(r, 6, "Os outros") - .12),
                        blo([ln("Os outros da semana", W(r, 6, "Os outros"), "med"), ln("==esperando.==", W(r, 6, "esperando"))])],
         {"tipo": "pilha", "itens": [{"t": "Marina", "at": A(r, 6) - .05}] +
          [{"t": n, "at": W(r, 6, "Os outros", k * .32)} for k, n in enumerate(["Bruna", "Paula", "Renata", "Carol"])]}, rotulo="A semana"),
] + fim)

ALT = {
 "d1": "Reels em motion sobre uma folha branca quadriculada, com texto grande e anotações. O que a paciente Bianca contou entra em "
       "cartões, entre aspas: o leite me faz mal, treino cedo, janto tarde, peixe não. Depois, a folha do plano da Bianca, vazia. "
       "O que ela contou se espalha num caderno, num celular e na memória, onde a frase se desfoca. A palavra leite é circulada e o marca-texto "
       "pula entre intolerância e não gostava, até virar um ponto de interrogação. No plano, a linha do leite fica com interrogação. "
       "Fecho: você também tem esse problema? A gente quer resolver isso. Um bilhete Quero testar vira avião de papel e voa para a Cauly.",
 "d2": "Reels em motion sobre uma folha branca quadriculada, com texto grande e anotações. A folha do plano da Marina aparece vazia. "
       "O plano da Carla tem o nome riscado e trocado por Marina. Itens são riscados e reescritos: troca, refaz, confere. O plano ganha o "
       "selo fechou, mas o café da manhã é circulado, porque ela não come de manhã, e a folha inteira é riscada com um X e trocada por outra em "
       "branco. Depois, folhas com nomes de pacientes caem numa pilha. Fecho: você também tem esse problema? A gente quer resolver isso. "
       "Um bilhete Quero testar vira avião de papel e voa para a Cauly."}

def sfx(beats):
    s = [{"at": 0.03, "type": "thump", "g": .8}]
    add = lambda at, ty, g, **k: s.append(dict({"at": round(max(0, at), 2), "type": ty, "g": g}, **k))
    for i, b in enumerate(beats):
        if i: add(b["at"] - .48, "whoosh", .4)
        for a in b.get("shake", []): add(a, "thump", .7)
        for a in b.get("punch", []): add(a - .03, "thump", .45)
        if b.get("zoom0"): add(b["at"] + .02, "whoosh", .5, d=.7)
        o = b["obj"]; ti = o["tipo"]
        if ti == "citacoes":
            for it in o["itens"]: add(it["at"], "pop", .45)
        if ti == "folha":
            for rw in o.get("linhas", []):
                if rw.get("risca") is not None: add(rw["risca"], "whoosh", .25, d=.18)
                if rw.get("novo"): add(rw["novo"]["at"], "tick", .3)
                if rw.get("tique") is not None: add(rw["tique"], "pop", .4)
                if rw.get("circ") is not None: add(rw["circ"], "whoosh", .3, d=.3)
            if o.get("titulo_risca") is not None: add(o["titulo_risca"], "whoosh", .25, d=.18)
            if o.get("selo"): add(o["selo"]["at"], "thump", .55)
            if o.get("rabisco") is not None: add(o["rabisco"], "whoosh", .4, d=.2); add(o["rabisco"] + .18, "whoosh", .4, d=.2)
            for k in o.get("tremer", []): add(k, "thump", .6)
            if o.get("nova") is not None: add(o["nova"] - .1, "whoosh", .35)
        if ti == "espalha":
            for it in o["itens"]: add(it["at"], "pop", .4)
        if ti == "duvida":
            for k in o["troca"]: add(k, "tick", .4)
            add(o["tq"], "pop", .5)
        if ti == "pilha":
            for it in o["itens"]: add(it["at"] + .12, "thump", .35)
        if ti == "convite":
            add(o["tsel"], "pop", .4); add(o["tsel"] + .25, "pop", .4); add(o["tnota"], "whoosh", .3)
            add(o["tvoo"], "whoosh", .55, d=.8)
        if ti == "fim": add(o["at"], "plim", .6)
    return sorted(s, key=lambda x: x["at"])

if __name__ == "__main__":
    only = sys.argv[1:]
    for r, q in Q.items():
        if only and r not in only: continue
        f = f"briefs/2026-11-02-{r}-{R[r][0]}-quadro-reels.json"
        for i, b in enumerate(q["beats"][:-1]): b["end"] = q["beats"][i + 1]["at"]
        q["beats"][-1]["end"] = q["dur"]
        leg = dict(BD[r]["legenda"]); leg["alt"] = ALT[r]
        out = {"_nota": "Variação quadro (02/11/2026) de " + BD[r]["nota"], "estilo": "quadro", "size": [1080, 1920], "fps": 30,
               "duration": q["dur"], "vo": FR[r], "keywords": [], "sfx": sfx(q["beats"]), "segments": [], "beats": q["beats"], "legenda": leg}
        json.dump(out, open(f, "w"), ensure_ascii=False, indent=1)
        print(f, q["dur"])
