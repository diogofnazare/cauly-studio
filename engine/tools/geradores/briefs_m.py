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
    """v2 (03/11 23:45, Diego: "confuso, coisas se sobrepõem, setas incoerentes, barulhos de fundo, grifo rápido demais").
    Uma ideia por tela, tudo na mesma margem do texto (x 96), uma coluna só; a câmera anda de uma tela para a outra
    (consulta -> plano -> onde ficou -> dúvida -> volta ao plano -> seleção). Sem setas, sem balão solto, sem efeito sonoro."""
    r = "d1"; a = [A(r, i) for i in range(9)]; e = [E(r, i) for i in range(9)]
    els = []
    X = 96; TELA = 1080
    sobe = lambda t, y, d=.6: [kf(t, .35, "out", o=1), kf(t, d, "out", y=y)]
    # tela 1 (x 0): a consulta. Três falas entram uma a uma; um painel "Consulta" cresce por trás e as reúne.
    ditos = ["O leite me faz mal.", "Não tomo café da manhã.", "Treino à noite."]
    ys = [820, 960, 1100]
    T1 = W(r, 0, "tudo")
    for k, (t, y) in enumerate(zip(ditos, ys)):
        at = .05 + k * .45
        els.append(el("bal", {"x": X + 24, "y": y + 50, "o": 0}, *sobe(at, y), t=t, ancora="esq", id=f"fala{k}", z=20 + k))
    els.append(el("painel", {"x": X - 36, "y": 960, "w": 0, "h": 0, "o": 0},
                  kf(a[1] - .1, .25, "out", o=1), kf(a[1] - .1, .7, "inOut", w=876, h=560), id="consulta", sobre=True, ancora="esq", z=10))
    els.append(el("rot", {"x": X + 24, "y": 730, "o": 0}, kf(a[1] + .3, .5, "out", o=1), t="consulta", ancora="esq", id="rot-consulta", z=11))
    # tela 2 (x 1080): o plano aberto, depois. Uma linha liga a consulta ao plano enquanto a câmera anda.
    tp = W(r, 2, "com o plano"); tl = W(r, 5, "com o que"); tok = W(r, 6, "resolver")
    linhas = [{"l": "Café da manhã", "w": 230}, {"l": "Almoço", "w": 270}, {"l": "Lanche", "w": 210}, {"l": "Jantar", "w": 250}]
    linhas[0]["enche"] = r2(tl + .2); linhas[1]["enche"] = r2(tl + .7)
    for k, L in enumerate(linhas[2:]): L["ok"] = r2(tok + .2 + k * .3)
    els.append(el("linha", {"p": 0}, kf(a[2] - .2, 1.0, "inOut", p=1), x1=540, y1=1290, x2=TELA + 540, y2=1290, cls="tracejado", z=4))
    els.append(el("rot", {"x": 540, "y": 1340, "o": 0}, kf(a[2] - .2, .4, o=1), t="consulta", id="rot-a", z=5))
    els.append(el("rot", {"x": TELA + 540, "y": 1340, "o": 0}, kf(a[2] + .5, .4, o=1), t="depois", id="rot-b", z=5))
    els.append(el("folha", {"x": TELA + X, "y": 920, "o": 0}, *sobe(tp - .1, 900, .7), linhas=linhas, nome="", w=836, ancora="esq", id="plano", z=8))
    # tela 3 (x 2160): onde ficou o que ela contou. Um lugar por vez, na hora em que a voz fala.
    lugares = [("caderno", "caderno", "Treino à noite.", W(r, 3, "no caderno")), ("celular", "WhatsApp", "Não tomo café da manhã.", W(r, 3, "no WhatsApp")),
               ("memoria", "memória", "O leite me faz mal.", W(r, 3, "na sua"))]
    td = r2(a[4] - .05)
    for k, (ico, rot, t, at) in enumerate(lugares):
        y = 760 + k * 190
        # a fala chega solta nesta tela e, quando a voz diz o lugar, vira o item daquele lugar
        els.append(el("bal", {"x": 2 * TELA + X + 24, "y": y + 50, "o": 0}, *sobe(A(r, 3) + .1 + k * .35, y), kf(at - .05, .3, "in", o=0),
                      t=t, ancora="esq", id=f"solta{k}", z=9))
        kfs = sobe(at - .05, y)
        if ico == "memoria": kfs += [kf(td + .1, .7, "inOut", y=760)]
        else: kfs += [kf(td, .35, "in", o=0)]
        els.append(el("item", {"x": 2 * TELA + X, "y": y + 50, "o": 0}, *kfs, ico=ico, rot=rot, t=t, ancora="esq", id="lugar-" + ico,
                      borra=[[0, 0]] + ([[at, 6], [td + .5, 2.5]] if ico == "memoria" else []), z=10))
    # dúvida: a memória sobe e as duas respostas aparecem embaixo, em lista; o marcador alterna devagar
    ti, tn = W(r, 4, "intolerância"), W(r, 4, "ou ela")
    alt = [r2(x) for x in [tn + .6, tn + 1.6, tn + 2.6]]
    sai5 = r2(a[5] - .25)
    els.append(el("opcao", {"x": 2 * TELA + X, "y": 1000, "o": 0}, *sobe(ti - .1, 960), kf(sai5, .35, "in", o=0), t="Intolerância?",
                  liga=[r2(ti + .3)] + alt, ancora="esq", id="op1", z=12))
    els.append(el("opcao", {"x": 2 * TELA + X, "y": 1150, "o": 0}, *sobe(tn - .1, 1110), kf(sai5, .35, "in", o=0), t="Ou só não gostava?",
                  liga=alt, ancora="esq", id="op2", z=12))
    # tela 4 (x 4320): seleção; depois a mensagem
    ts = W(r, 7, "pra testar"); sel = [2, 5, 11]
    G = 4 * TELA
    for k in range(12):
        x, y = G + 225 + (k % 4) * 210, 820 + (k // 4) * 210
        at = a[7] + .1 + k * .04
        els.append(el("anel", {"x": x, "y": y + 30, "o": 0}, *sobe(at, y, .5), *([] if k in sel else [kf(ts + .3, .5, o=.25)]),
                      kf(a[8] - .3, .4, "in", o=0), dia=120, id=f"anel{k}", z=20))
        if k in sel:
            j = sel.index(k)
            els.append(el("ponto", {"x": x, "y": y, "s": 0}, kf(ts + .2 + j * .25, .6, "out", s=1), kf(a[8] - .3, .4, "in", o=0), dia=120, id=f"sel{j}", sobre=True, z=21))
    tc = W(r, 8, "Chama"); te = r2(e[8] + .1)
    els.append(el("bal", {"x": G + 540, "y": 1080, "o": 0, "s": .9}, kf(a[8] + .05, .4, "out", o=1, s=1.3), kf(te, .55, "in", y=820, o=0),
                  t="Quero testar", id="msg", z=30))
    tf = r2(te + .4)

    cam = lambda t, x, d=.9: kf(t, d, "inOut", x=x)
    camera = [kf(0, .01, "linear", x=540, y=960, s=1),
              cam(a[2] - .25, TELA + 540, 1.0),           # consulta -> plano
              cam(A(r, 3) - .1, 2 * TELA + 540),          # plano -> onde ficou
              cam(a[5] - .2, TELA + 540),                 # volta ao plano: "no fim, você prescreve..."
              cam(a[7] - .25, 4 * TELA + 540)]            # plano -> seleção

    bs = [blo([ln("A paciente te contou", a[0] + .05, "med"), ln("==tudo.==", T1)], out=a[1] - .35),
          blo([ln("Só que você não prescreve", a[1], "med"), ln("na ==consulta.==", W(r, 1, "na consulta"))], out=a[2] - .45),
          blo([ln("Você prescreve", a[2], "med"), ln("==depois,==", W(r, 2, "depois")), ln("com o plano aberto.", tp, "med")], out=A(r, 3) - .45),
          blo([ln("O que ela contou", A(r, 3), "med"), ln("ficou ==espalhado.==", W(r, 3, "ficou"))], out=a[4] - .45),
          blo([ln("Aí bate a", a[4], "med"), ln("==dúvida.==", W(r, 4, "dúvida"))], out=a[5] - .45),
          blo([ln("No fim, você prescreve", a[5], "med"), ln("com o que deu", tl), ln("==pra lembrar.==", W(r, 5, "pra lembrar"))], out=a[6] - .45),
          blo([ln("Você também tem", a[6], "med"), ln("esse ==problema?==", W(r, 6, "esse"))], out=W(r, 6, "A gente") - .35),
          blo([ln("A gente quer", W(r, 6, "A gente"), "med"), ln("==resolver isso.==", tok)], out=a[7] - .45),
          blo([ln("Poucas nutricionistas", a[7], "med"), ln("para ==testar==", ts), ln("o que estamos construindo.", W(r, 7, "o que está"), "med")], out=a[8] - .45),
          blo([ln("Quer testar?", a[8]), ln("Chama a gente no ==direct.==", tc, "med")], out=tf - .4)]
    return els, [], bs, camera, [], [], tf, r2(tf + 1.9)

ALT = ("Reels em motion design sobre fundo claro. Três falas da paciente entram uma a uma: o leite me faz mal, não tomo café "
       "da manhã, treino à noite, e um painel chamado consulta as reúne. A tela anda por uma linha tracejada até depois, onde "
       "está a folha do plano alimentar em branco. Em seguida, onde cada fala foi parar: caderno, WhatsApp e memória, esta "
       "desfocada. A memória sobe e aparecem duas respostas em lista, intolerância ou só não gostava, com o marcador "
       "alternando entre elas. A tela volta à folha, que fica com só duas linhas preenchidas. Fecho: você também tem esse "
       "problema? As linhas vazias se completam em verde. Doze círculos, três escolhidos, e a mensagem Quero testar enviada.")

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
