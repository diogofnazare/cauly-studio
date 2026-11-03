"""Reels d1 em motion design próprio (templates/reels-motion), 03/11/2026.

Diego, 03/11 23:27: "sinto falta de ter animações e mais motion design. Essas entradas de texto laterais não são
boas. Dá pra melhorar muito a interatividade, as transições. A gente aproveita muito conteúdo da internet e faz pouca
coisa criativa com motion para o nosso público, a nossa dor."
Nada de vídeo de banco nem boneco: papel claro, formas da marca, e cada cena nasce da anterior.
  balões da consulta -> viram um ponto -> o ponto puxa a linha do tempo até "depois" -> a folha do plano nasce ali ->
  os balões se espalham em caderno, celular e memória -> a memória abre e devolve um balão só -> a dúvida se divide em
  dois caminhos -> o balão vira pó e a folha volta quase vazia -> no fecho a folha se completa -> vira a seleção ->
  a seleção vira a mensagem "Quero testar".
Mesma voz (Fernanda) e tempos de assets/audio/d1/voz.frases.json.

  python engine/tools/geradores/briefs_m.py
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from roteiros_d import R
from briefs_d import FR, W, A, E, B as BD

K = "kenney/"
r2 = lambda v: round(v, 2)
def kf(t, d=.5, e="inOut", **p): return dict({"t": r2(t), "d": d, "e": e}, **{k: r2(v) if isinstance(v, float) else v for k, v in p.items()})
def el(tipo, ini, *kfs, **a): return dict({"tipo": tipo, "ini": ini, "kf": list(kfs)}, **a)
def ln(t, at, s="big", a=None):
    d = {"t": t, "at": r2(at), "s": s}
    if a: d["a"] = a
    return d
def blo(linhas, out=None, **k):
    d = {"linhas": linhas}
    if out is not None: d["out"] = r2(out)
    d.update(k); return d

def d1():
    r = "d1"; a = [A(r, i) for i in range(9)]; e = [E(r, i) for i in range(9)]
    els, poeira, sfx = [], [], []
    som = lambda t, f, g: sfx.append({"at": r2(max(0, t)), "type": "arq", "f": K + f, "g": g})
    who = lambda t, g=.35: sfx.append({"at": r2(max(0, t)), "type": "whoosh", "g": g, "d": .5})

    # 1. a consulta: um ponto pulsa e o que ela conta sai em balões, até virar "tudo"
    T1 = W(r, 0, "tudo")
    els.append(el("ponto", {"x": 540, "y": 1300, "s": 0, "o": 1}, kf(0, .5, "pop", s=1), kf(2.85, .3, "in", s=0), dia=56))
    ditos = [("O leite me faz mal.", 330, 700), ("Não tomo café da manhã.", 560, 845), ("Treino à noite.", 300, 990),
             ("Durmo mal.", 700, 1120), ("Tomo um remédio de manhã.", 480, 1255)]
    vaz = [(820, 700, .62, 180), (215, 845, .5, 140), (820, 985, .58, 200), (250, 1130, .55, 160), (790, 1265, .5, 150), (540, 1385, .45, 170)]
    D1 = (220, 1000); DY = 330  # a linha do tempo nasce no meio e desce quando a folha chega
    for k, (t, x, y) in enumerate(ditos):
        at = -.05 + k * .3
        els.append(el("bal", {"x": 540, "y": 1300, "s": .15, "o": 0}, kf(at, .2, "out", o=1), kf(at, .7, "mola", x=x, y=y, s=1),
                      kf(at + .7, 2.0, "inOut", y=y - 18, x=x + (8 if k % 2 else -8)),
                      kf(2.85 + k * .05, .5, "in", x=D1[0], y=D1[1], s=.05, o=0), t=t, z=20 + k))
        som(at, "interface-sounds/pluck_001.ogg" if k % 2 == 0 else "interface-sounds/pluck_002.ogg", .35)
    for k, (x, y, s, w) in enumerate(vaz):
        at = T1 + k * .06
        els.append(el("bal", {"x": 540, "y": 1300, "s": .1, "o": 0, "b": 2}, kf(at, .2, "out", o=.9), kf(at, .6, "mola", x=x, y=y, s=s),
                      kf(2.85 + k * .03, .45, "in", x=D1[0], y=D1[1], s=.03, o=0), lw=w, z=10 + k))
    som(T1, "impact-sounds/impactSoft_medium_002.ogg", .45)

    tp = W(r, 2, "com o plano")
    # 2. "não prescreve na consulta": tudo vira um ponto; a linha do tempo começa ali
    who(2.75, .4)
    els.append(el("ponto", {"x": D1[0], "y": D1[1], "s": 0}, kf(3.2, .5, "pop", s=1), kf(tp, .6, "inOut", y=D1[1] + DY), kf(7.3, .4, "in", s=0, o=0), dia=44))
    els.append(el("rot", {"x": D1[0], "y": D1[1] + 72, "o": 0}, kf(3.35, .4, "out", o=1), kf(tp, .6, "inOut", y=D1[1] + 72 + DY), kf(7.3, .3, o=0), t="consulta"))
    som(3.2, "interface-sounds/tick_001.ogg", .45)
    D2 = (800, 1000)
    els.append(el("linha", {"p": 0}, kf(W(r, 1, "na consulta"), .9, "inOut", p=.42), kf(a[2], 1.1, "inOut", p=1), kf(tp, .6, "inOut", dy=DY), kf(7.3, .3, o=0),
                  x1=D1[0] + 30, y1=D1[1], x2=D2[0] - 30, y2=D2[1], z=5))
    # 3. "prescreve depois, com o plano aberto": o ponto do depois, e a folha nasce dele
    td = W(r, 2, "depois")
    els.append(el("ponto", {"x": D2[0], "y": D2[1], "s": 0}, kf(td, .5, "pop", s=1), kf(tp, .6, "inOut", y=D2[1] + DY), kf(7.3, .4, "in", s=0, o=0), dia=44, cor="ink"))
    els.append(el("rot", {"x": D2[0], "y": D2[1] + 72, "o": 0}, kf(td + .15, .4, "out", o=1), kf(tp, .6, "inOut", y=D2[1] + 72 + DY), kf(7.3, .3, o=0), t="depois"))
    som(td, "interface-sounds/tick_002.ogg", .45)
    linhas = [{"l": "Café da manhã", "w": 230}, {"l": "Almoço", "w": 270}, {"l": "Lanche", "w": 210}, {"l": "Jantar", "w": 250}]
    tl = W(r, 5, "com o que")
    linhas[0]["enche"] = r2(tl + .1); linhas[1]["enche"] = r2(tl + .45)
    tok = W(r, 6, "resolver")
    for k, L in enumerate(linhas[2:]): L["ok"] = r2(tok + .1 + k * .22)
    els.append(el("folha", {"x": D2[0], "y": D2[1], "s": .08, "o": 0},
                  kf(tp, .25, "out", o=1), kf(tp, .8, "mola", x=540, y=910, s=.98),
                  kf(7.3, .45, "in", y=820, s=.7, o=0, b=8),
                  kf(18.62, .3, "out", o=1, b=0), kf(18.62, .8, "mola", y=980, s=1.02),
                  kf(a[6] - .15, .7, "inOut", y=1030, s=.95),
                  kf(a[7] - .15, .45, "in", s=.1, o=0, y=1040),
                  linhas=linhas, nome="", w=720, z=8))
    som(tp, "rpg-audio/bookPlace1.ogg", .5)

    # 4. "ficou espalhado": os balões voltam e cada um vai parar num lugar
    who(7.25, .35)
    lugares = [("cad", "caderno", 225, W(r, 3, "no caderno")), ("cel", "WhatsApp", 515, W(r, 3, "no WhatsApp")), ("mem", "memória", 790, W(r, 3, "na sua"))]
    for k, (tipo, rot, x, at) in enumerate(lugares):
        els.append(el(tipo, {"x": x, "y": 1000, "s": 0, "o": 1}, kf(at - .1, .7, "mola", s=1),
                      *( [kf(12.45, .8, "inOut", x=540, y=960, s=9, o=.7), kf(13.1, .6, o=0)] if tipo == "mem" else [kf(12.45, .4, "in", s=.6, o=0, y=1120)] ), z=6))
        els.append(el("rot", {"x": x, "y": 1000 + 215, "o": 0}, kf(at + .15, .4, "out", o=1), kf(12.4, .3, o=0), t=rot, z=7))
        som(at - .05, "rpg-audio/cloth2.ogg", .45); som(at + .1, "interface-sounds/select_00%d.ogg" % (k + 1), .3)
    ta = A(r, 3) + .05
    destinos = [0, 1, 2, 0, 1]
    for k, (t, x, y) in enumerate(ditos):
        dst = lugares[destinos[k]]; tt = dst[3] + .15 + (.25 if k >= 3 else 0)
        els.append(el("bal", {"x": 540, "y": 900, "s": .2, "o": 0}, kf(ta + k * .08, .2, "out", o=1), kf(ta + k * .08, .6, "mola", x=[310, 760, 310, 760, 540][k], y=[650, 650, 750, 750, 850][k], s=.62),
                      kf(tt, .55, "in", x=dst[2], y=1000, s=.12, o=0, b=6 if dst[1] == "memória" else 0), t=t, z=30 + k))
    # 5. a dúvida: a memória se abre e devolve um balão só, que se divide em dois caminhos
    who(12.4, .4)
    tb = r2(a[4] + .2)
    els.append(el("bal", {"x": 540, "y": 790, "s": .6, "o": 0, "b": 14}, kf(tb - .15, .6, "out", o=1, b=0, s=1.08),
                  kf(18.62, .25, "in", o=0, s=1.15), t="O leite me faz mal.", z=40))
    ti, tn = W(r, 4, "intolerância"), W(r, 4, "ou ela")
    CA, CB = (310, 1110), (740, 1270)
    els.append(el("linha", {"p": 0}, kf(ti - .25, .45, "out", p=1), kf(18.55, .3, o=0), d=f"M540 850 C 540 960, {CA[0]} 960, {CA[0]} {CA[1] - 60}", z=9))
    els.append(el("linha", {"p": 0}, kf(tn - .2, .45, "out", p=1), kf(18.55, .3, o=0), d=f"M540 850 C 540 1000, {CB[0]} 1080, {CB[0]} {CB[1] - 60}", z=9))
    alt = [r2(tn + .55 + k * .5) for k in range(int((e[4] + .3 - tn - .55) / .5))]
    els.append(el("chip", {"x": CA[0], "y": CA[1], "s": 0}, kf(ti, .6, "mola", s=1), kf(18.55, .35, "in", s=.6, o=0), t="intolerância?", liga=sorted([r2(ti + .1)] + alt), z=12))
    els.append(el("chip", {"x": CB[0], "y": CB[1], "s": 0}, kf(tn, .6, "mola", s=1), kf(18.55, .35, "in", s=.6, o=0), t="não gostava?", liga=alt, z=12))
    # ponto que fica indo e voltando entre as duas respostas
    pk = [kf(ti + .1, .01, "linear", x=CA[0], y=CA[1] - 95, o=1)]
    for k, x in enumerate(alt): c = CB if k % 2 == 0 else CA; pk.append(kf(x - .2, .35, "inOut", x=c[0], y=c[1] - 95))
    pk.append(kf(18.55, .3, o=0))
    els.append(el("ponto", {"x": CA[0], "y": CA[1] - 95, "o": 0}, *pk, dia=26, z=13))
    som(ti, "interface-sounds/select_002.ogg", .4); som(tn, "interface-sounds/select_003.ogg", .4)
    for x in alt: som(x - .05, "interface-sounds/tick_001.ogg", .3)
    # 6. "com o que deu pra lembrar": o balão vira pó, a folha volta com duas linhas e o resto vazio
    poeira.append({"x": 540, "y": 790, "w": 520, "h": 90, "t": 18.62, "dur": .5, "n": 46})
    who(18.55, .4); som(18.75, "rpg-audio/bookPlace2.ogg", .45)
    som(tl + .1, "interface-sounds/scratch_002.ogg", .3); som(tl + .45, "interface-sounds/scratch_002.ogg", .3)
    # 7. fecho: a folha se completa em verde quando "a gente quer resolver isso"
    for k in range(2): som(tok + .1 + k * .22, "interface-sounds/confirmation_001.ogg", .25)
    # 8. seleção: a folha vira doze nutricionistas, três escolhidas
    ts = W(r, 7, "pra testar")
    sel = [2, 5, 11]
    for k in range(12):
        x, y = 225 + (k % 4) * 210, 820 + (k // 4) * 200
        at = a[7] - .1 + k * .035
        els.append(el("anel", {"x": 540, "y": 1040, "s": .1, "o": 0}, kf(at, .2, "out", o=1), kf(at, .6, "mola", x=x, y=y, s=1),
                      *( [] if k in sel else [kf(ts, .4, o=.3)] ), kf(a[8] - .25, .4, "in", s=.4, o=0), dia=120, z=20))
        if k in sel:
            j = sel.index(k)
            els.append(el("ponto", {"x": x, "y": y, "s": 0}, kf(ts + j * .16, .5, "pop", s=1), kf(a[8] - .2, .5, "in", x=540, y=1060, s=.3),
                          kf(a[8] + .3, .2, o=0), dia=120, z=21))
            som(ts + j * .16, "interface-sounds/select_00%d.ogg" % (4 + j), .4)
    who(a[7] - .2, .3)
    # 9. "chama a gente no direct": a seleção vira a mensagem e ela é enviada
    tc = W(r, 8, "Chama"); te = r2(e[8] + .1)
    els.append(el("bal", {"x": 540, "y": 1060, "s": .2, "o": 0}, kf(a[8] + .25, .2, "out", o=1), kf(a[8] + .25, .7, "mola", s=1.45),
                  kf(te, .5, "in", x=860, y=640, s=.3, o=0), t="Quero testar", z=30))
    som(a[8] + .3, "interface-sounds/pluck_002.ogg", .45); who(te, .4)
    tf = r2(te + .35)
    som(tf, "interface-sounds/confirmation_002.ogg", .35)

    camera = [kf(0, .01, "linear", s=1.1, y=1040), kf(0, 2.6, "out", s=1, y=960),
              kf(7.25, .6, "inOut", s=1.04), kf(12.4, .9, "inOut", s=1.0), kf(18.5, .6, "inOut", s=1.03), kf(21.8, .8, "inOut", s=1)]

    # texto (copy padrão; entradas por máscara, nunca de lado)
    bs = [blo([ln("A paciente te contou", a[0] + .05, "med"), ln("==tudo.==", T1, a="letra")], out=a[1] - .3),
          blo([ln("Só que você não prescreve", a[1], "med"), ln("na ==consulta.==", W(r, 1, "na consulta"))], out=a[2] - .3),
          blo([ln("Você prescreve", a[2], "med"), ln("==depois,==", td, a="letra"), ln("com o plano aberto.", tp, "med")], out=A(r, 3) - .35),
          blo([ln("O que ela contou", A(r, 3), "med"), ln("ficou ==espalhado.==", W(r, 3, "ficou"))], out=a[4] - .4),
          blo([ln("Aí bate a", a[4], "med"), ln("==dúvida.==", W(r, 4, "dúvida"), a="letra")], out=a[5] - .4),
          blo([ln("No fim, você prescreve", a[5], "med"), ln("com o que deu", tl), ln("==pra lembrar.==", W(r, 5, "pra lembrar"))], out=a[6] - .45),
          blo([ln("Você também tem", a[6], "med"), ln("esse ==problema?==", W(r, 6, "esse"))], out=W(r, 6, "A gente") - .3),
          blo([ln("A gente quer", W(r, 6, "A gente"), "med"), ln("==resolver isso.==", tok)], out=a[7] - .4),
          blo([ln("Poucas nutricionistas", a[7], "med"), ln("para ==testar==", ts, a="letra"), ln("o que estamos construindo.", W(r, 7, "o que está"), "med")], out=a[8] - .4),
          blo([ln("Quer testar?", a[8]), ln("Chama a gente no ==direct.==", tc, "med")], out=tf - .4)]
    punch = []
    for B in bs:
        for L in B["linhas"]:
            if "==" in L["t"]:
                nw = len(L["t"].replace("==", "").replace(" ", "")) if L.get("a") == "letra" else len(L["t"].split())
                punch.append(r2(L["at"] + (nw * .028 if L.get("a") == "letra" else nw * .05) + .55))
    for p in punch: som(p - .02, "impact-sounds/impactSoft_medium_002.ogg", .25)
    sfx.insert(0, {"at": 0.02, "type": "arq", "f": K + "impact-sounds/impactSoft_heavy_001.ogg", "g": .5})
    return els, poeira, bs, camera, punch, sfx, tf, r2(tf + 1.9)

ALT = ("Reels em motion design sobre fundo claro. Um ponto verde pulsa e dele saem balões com o que a paciente contou: o leite "
       "me faz mal, não tomo café da manhã, treino à noite, durmo mal, tomo um remédio de manhã, e muitos outros. Todos se "
       "juntam num ponto chamado consulta, e uma linha do tempo vai até outro ponto, depois, de onde nasce a folha do plano "
       "alimentar em branco. Os balões se espalham para um caderno, um celular e uma memória. A memória se abre e devolve "
       "um balão só, o leite me faz mal, que se divide em duas respostas que piscam: intolerância ou não gostava. O balão "
       "vira pó e a folha volta com só duas linhas preenchidas. Fecho: você também tem esse problema? As linhas vazias se "
       "completam em verde. Doze círculos, três escolhidos, e a mensagem Quero testar enviada.")

if __name__ == "__main__":
    r = "d1"
    els, poeira, bs, camera, punch, sfx, tf, dur = d1()
    leg = dict(BD[r]["legenda"]); leg["alt"] = ALT
    leg["instagram"] = leg["instagram"].replace("para testar o que a gente está construindo", "para testar o que estamos construindo")
    out = {"_nota": "Motion design próprio (03/11/2026) de " + BD[r]["nota"], "estilo": "motion", "size": [1080, 1920], "fps": 30,
           "duration": dur, "vo": FR[r], "keywords": [], "sfx": sfx, "segments": [], "els": els, "poeira": poeira, "blocos": bs,
           "camera": camera, "punch": punch, "fim": tf, "legenda": leg}
    f = f"briefs/2026-11-03-{r}-{R[r][0]}-motion-reels.json"
    json.dump(out, open(f, "w"), ensure_ascii=False, indent=1)
    print(f, dur)
