"""Reels d1/d2 na direção editorial (templates/reels-editorial), 02/11/2026.

Diego, 22:56: "muito infantil. Quero algo mais clean, mais profissional, com um motion mais bem integrado que de fato
toque no problema. Conteúdo premium." Sem bonecos nem ícones desenhados: imagem real com cor única e grão, tipografia
no lugar de sempre, e o motion dentro da cena (falas da paciente que se apagam, painéis, a folha do plano trocada,
riscada e refeita, a fila da semana). Mesma voz (Fernanda) e mesmos tempos de assets/audio/<r>/voz.frases.json.

  python engine/tools/geradores/briefs_e.py [d1 d2]
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from roteiros_d import R
from briefs_d import FR, W, A, E, B as BD

V = "assets/acervo/video/pexels/"
K = "kenney/"

def ln(t, at, s="big"): return {"t": t, "at": round(at, 2), "s": s}
def blo(linhas, out=None, y=None):
    d = {"linhas": linhas}
    if out is not None: d["out"] = round(out, 2)
    if y: d["y"] = y
    return d
def cena(tipo, at, **k): d = {"tipo": tipo, "at": round(at, 2)}; d.update(k); return d
def fala(t, x, y, at, **k): d = {"t": t, "x": x, "y": y, "at": round(at, 2)}; d.update({a: round(b, 2) if isinstance(b, float) else b for a, b in k.items()}); return d

def fecho(r, ip, clip):
    a0, aq = A(r, ip), W(r, ip, "A gente")
    a1, a2 = A(r, ip + 1), A(r, ip + 2); ts = W(r, ip + 1, "pra testar"); tf = round(max(E(r, ip + 2) + .55, a2 + 2.4), 2)
    cs = [cena("clip", a0 - .3, src=V + clip[0], zoom=[1.04, 1.12], foco=clip[1], vel=clip[2] if len(clip) > 2 else 1),
          cena("selecao", a1 - .3, t0=a1, n=12, sel=[2, 7, 9], tsel=ts),
          cena("direct", a2 - .3, msg="Quero testar", tmsg=W(r, ip + 2, "Chama", .1), tenvia=round(E(r, ip + 2) + .05, 2)),
          cena("fim", tf, ent="funde")]
    bs = [blo([ln("Você também tem", a0, "med"), ln("esse ==problema?==", W(r, ip, "esse"))], out=aq - .32),
          blo([ln("A gente quer", aq, "med"), ln("==resolver isso.==", W(r, ip, "resolver"))], out=a1 - .45),
          blo([ln("Poucas nutricionistas", a1, "med"), ln("para ==testar==", ts), ln("o que estamos construindo.", W(r, ip + 1, "o que estamos"), "med")], out=a2 - .45),
          blo([ln("Quer testar?", a2), ln("Chama a gente no ==direct.==", W(r, ip + 2, "Chama"), "med")], out=tf - .4)]
    return cs, bs, round(tf + 1.9, 2)

def d1():
    r = "d1"; a1, a2, a3, a4, a5 = (A(r, i) for i in range(1, 6))
    # o que a paciente contou: aparece em cima da consulta e some quando a consulta acaba
    ditos = [("“O leite me faz mal.”", 96, 820, .35), ("“Não tomo café da manhã.”", 300, 1000, .8), ("“Treino à noite.”", 140, 1180, 1.25), ("“Durmo mal.”", 560, 1300, 1.7)]
    cs = [cena("clip", 0, src=V + "caderno-anotacao.webm", from_=0, zoom=[1.18, 1.06], foco=[50, 62], desfoca=7,
               falas=[fala(t, x, y, a, sai=a2 - .6 + k * .08) for k, (t, x, y, a) in enumerate(ditos)]),
          cena("clip", a2 - .15, src=V + "escrita-noite.webm", zoom=[1.06, 1.14], foco=[40, 55]),
          cena("paineis", W(r, 3, "no caderno", -.25), ent="cortina", itens=[
              {"src": V + "caderno-anotacao.webm", "from": 4.5, "lb": "caderno", "at": W(r, 3, "no caderno"), "desfoca": 6},
              {"src": V + "celular-mensagem.webm", "from": 1.0, "lb": "WhatsApp", "at": W(r, 3, "no WhatsApp")},
              {"src": V + "janela-sol.webm", "from": 2.0, "lb": "memória", "at": W(r, 3, "na sua")}]),
          cena("duvida", a4 - .2, cit="“O leite me faz mal.”", tcit=W(r, 4, "o problema"), y0=1000,
               ops=[{"lb": "era", "t": "intolerância?", "at": W(r, 4, "intolerância")}, {"lb": "ou", "t": "só não gostava?", "at": W(r, 4, "ou ela")}],
               alterna=[round(W(r, 4, "ou ela") + .55, 2), round(E(r, 4) - .6, 2), round(E(r, 4) - .1, 2), round(E(r, 4) + .3, 2)]),
          cena("clip", a5 - .2, src=V + "escrita-noite.webm", from_=4.0, zoom=[1.1, 1.22], foco=[35, 60],
               falas=[fala(t, x, y, a5 + .1 + k * .12, apaga=W(r, 5, "com o que") + .1, dur=1.4, resta=.2) for k, (t, x, y, a) in enumerate(ditos)])]
    bs = [blo([ln("A paciente te contou", A(r, 0) + .05, "med"), ln("==tudo.==", W(r, 0, "tudo"))], out=a1 - .3),
          blo([ln("Só que você não prescreve", a1, "med"), ln("na ==consulta.==", W(r, 1, "na consulta"))], out=a2 - .4),
          blo([ln("Você prescreve", a2, "med"), ln("==depois,==", W(r, 2, "depois")), ln("com o plano aberto.", W(r, 2, "com o plano"), "med")], out=A(r, 3) - .4),
          blo([ln("O que ela contou", A(r, 3), "med"), ln("ficou ==espalhado.==", W(r, 3, "ficou"))], out=a4 - .4),
          blo([ln("Aí bate a", a4, "med"), ln("==dúvida.==", W(r, 4, "dúvida"))], out=a5 - .45),
          blo([ln("No fim, você prescreve", a5, "med"), ln("com o que deu", W(r, 5, "com o que")), ln("==pra lembrar.==", W(r, 5, "pra lembrar"))], out=A(r, 6) - .55)]
    fc, fb, dur = fecho(r, 6, ("abajur.webm", [45, 50]))
    return cs + fc, bs + fb, dur

def d2():
    r = "d2"; a = [A(r, i) for i in range(10)]
    tr = W(r, 2, "outra paciente", .45)
    linhas = [{"l": "Café da manhã", "v": "pão, ovo, café", "novos": ["tapioca, ovo", "iogurte, fruta"], "em": [W(r, 3, "troca"), W(r, 5, "refaz", .3)],
               "risca": W(r, 4, "não come")},
              {"l": "Almoço", "v": "arroz, feijão, frango", "novos": ["120 g de frango"], "em": [W(r, 3, "refaz")]},
              {"l": "Lanche", "v": "fruta e castanhas", "novos": ["iogurte natural"], "em": [W(r, 3, "refaz", .35)]},
              {"l": "Jantar", "v": "sopa de legumes", "novos": ["omelete, salada"], "em": [W(r, 3, "refaz", .7)]}]
    doc = dict(titulo="Plano alimentar", nome0="Carla", nome1="Marina", ttroca=tr, linhas=linhas, t0=round(a[2], 2),
               confere=W(r, 3, "confere"), refaz=W(r, 5, "refaz"), tremer=[W(r, 4, "não come")])
    cs = [cena("clip", 0, src=V + "sala-escura.webm", zoom=[1.25, 1.06], foco=[50, 45], luz=1.35,
               falas=[fala("“Até a próxima.”", 96, 1180, .5, sai=1.9)]),
          cena("clip", a[1] - .15, src=V + "escrita-noite.webm", zoom=[1.06, 1.14], foco=[40, 55]),
          cena("doc", a[2] - .15, **doc)]
    names = ["Marina", "Paula", "Renata", "Júlia", "Camila", "Luiza"]
    cs.append(cena("fila", a[6] - .2, nomes=names, ok="pronto", esp="esperando", at1=a[6] + .1, atn=W(r, 6, "Os outros")))
    bs = [blo([ln("A consulta da Marina", a[0] + .05, "med"), ln("==acabou==", W(r, 0, "acabou")), ln("faz tempo.", W(r, 0, "faz tempo"), "med")], out=a[1] - .3),
          blo([ln("O plano dela,", a[1], "med"), ln("==não.==", W(r, 1, "não"))], out=a[2] - .4),
          blo([ln("Você abre o modelo de", a[2], "med"), ln("==outra paciente.==", W(r, 2, "outra"))], out=a[3] - .35),
          blo([ln("Troca.", W(r, 3, "troca")), ln("==Refaz.==", W(r, 3, "refaz")), ln("Confere.", W(r, 3, "confere"))], out=a[4] - .35),
          blo([ln("Quando parece", a[4], "med"), dict(ln("que ==fechou.==", W(r, 4, "que fechou")), risca=W(r, 4, "lembra", -.1))], out=W(r, 4, "lembra") - .3),
          blo([ln("ela não come", W(r, 4, "lembra"), "med"), ln("==de manhã.==", W(r, 4, "de manhã"))], out=a[5] - .35),
          blo([ln("Aí refaz", a[5], "med"), ln("o dia ==inteiro.==", W(r, 5, "o dia"))], out=a[6] - .45),
          blo([ln("E isso foi", a[6], "med"), ln("==um plano só.==", W(r, 6, "um plano"))], out=W(r, 6, "Os outros") - .3),
          blo([ln("Os outros da semana", W(r, 6, "Os outros"), "med"), ln("==esperando.==", W(r, 6, "esperando"))], out=a[7] - .55)]
    fc, fb, dur = fecho(r, 7, ("celular-maos.webm", [50, 50], .45))
    return cs + fc, bs + fb, dur

# ---------- meio termo (Diego, 02/11 23:46): passagens animadas que ligam as cenas e texto com mais vida ----------
ANIM_BIG = ["zoom", "letra", "desliza", "sobe"]
def fim_mk(B):
    L = [L for L in B["linhas"] if "==" in L["t"]][-1]; nw = len(L["t"].replace("==", "").split())
    return L["at"] + (nw * .09 + .3 if L.get("a") == "letra" else nw * .045 + .22) + .32
def liga(cs, bs):
    """Passagens: "marca" (o destaque do bloco que termina cresce até cobrir a tela e se abre para a cena nova) e
    "linha" (uma linha clara sobe revelando a cena nova), alternadas. Cada bloco ganha uma entrada diferente na
    linha forte, e a imagem dá um soco quando o destaque fecha."""
    for n, B in enumerate(bs):
        bigs = [L for L in B["linhas"] if L["s"] == "big"]
        if bigs and "a" not in bigs[0]: bigs[0]["a"] = ANIM_BIG[n % len(ANIM_BIG)]
        for L in B["linhas"]:
            if L["s"] == "med" and n % 2 and "a" not in L: L["a"] = "desliza"
    k = 0
    for i, c in enumerate(cs):
        if not i or c.get("ent") == "funde" or c["tipo"] == "fim":
            if c["tipo"] == "clip" and i: c["ent"] = "corte"; c["tr"] = "marca"  # pergunta do fecho entra pela marca
            else: continue
        T = c["at"]
        cand = [j for j, B in enumerate(bs) if B.get("out") is not None and T - 1.0 <= B["out"] <= T + .05 and any("==" in L["t"] for L in B["linhas"])]
        # a marca só vale se o destaque já terminou de pintar antes das palavras saírem
        cand = [j for j in cand if fim_mk(bs[j]) <= T - .4]
        if (k % 2 == 0 or c.get("tr") == "marca") and cand:
            j = cand[-1]; c["tr"] = "marca"; c["deBloco"] = j; bs[j]["out"] = round(T - .05, 2); bs[j]["fica"] = True; c.pop("ent", None)
        else:
            c["tr"] = "empurra" if (k // 2) % 2 == 0 else "linha"; c.pop("ent", None)
        k += 1
    punch = []
    for B in bs:
        for L in B["linhas"]:
            if "==" in L["t"]:
                nw = len(L["t"].replace("==", "").split()); punch.append(round(L["at"] + (nw * .09 + .58 if L.get("a") == "letra" else nw * .045 + .5), 2))
    return punch

# ---------- som: discreto, de estúdio (Kenney CC0 do acervo) ----------
def sfx(cs, bs, punch=()):
    s = []; add = lambda at, ty, g, **k: s.append(dict({"at": round(max(0, at), 2), "type": ty, "g": g}, **k))
    arq = lambda at, f, g: add(at, "arq", g, f=K + f)
    arq(0.02, "impact-sounds/impactSoft_heavy_001.ogg", .55); add(0, "whoosh", .3, d=.6)
    for a in punch: arq(a - .02, "impact-sounds/impactSoft_medium_002.ogg", .3)
    for B in bs:
        for L in B["linhas"]:
            if L.get("risca") is not None: arq(L["risca"], "interface-sounds/scratch_002.ogg", .45)
    for i, c in enumerate(cs):
        if i and c.get("tr") == "marca": add(c["at"] - .28, "whoosh", .4, d=.4); arq(c["at"] - .02, "impact-sounds/impactSoft_heavy_001.ogg", .35)
        elif i: add(c["at"] - .1, "whoosh", .3, d=.5); arq(c["at"] - .02, "rpg-audio/cloth4.ogg", .22)
        for f in c.get("falas", []):
            if f.get("apaga") is None: arq(f["at"], "interface-sounds/pluck_001.ogg", .22)
        if c["tipo"] == "paineis":
            for p in c["itens"]: arq(p["at"] - .02, "rpg-audio/cloth2.ogg", .4)
        if c["tipo"] == "duvida":
            for k, x in enumerate(c["alterna"]): arq(x, "interface-sounds/tick_00%d.ogg" % (1 + k % 2), .35)
        if c["tipo"] == "doc":
            arq(c["t0"], "rpg-audio/bookPlace1.ogg", .5); arq(c["ttroca"], "interface-sounds/scratch_002.ogg", .45)
            for l in c["linhas"]:
                for x in l.get("em", []): arq(x, "rpg-audio/bookFlip1.ogg", .3)
                if l.get("risca") is not None: arq(l["risca"], "interface-sounds/scratch_002.ogg", .6)
            arq(c["refaz"], "rpg-audio/bookFlip3.ogg", .45)
            for x in c.get("tremer", []): arq(x, "impact-sounds/impactSoft_medium_002.ogg", .5)
        if c["tipo"] == "fila": arq(c["at1"], "interface-sounds/confirmation_001.ogg", .3)
        if c["tipo"] == "selecao":
            for k in range(len(c["sel"])): arq(c["tsel"] + k * .18, "interface-sounds/select_00%d.ogg" % (1 + k), .35)
        if c["tipo"] == "direct": arq(c["tmsg"], "interface-sounds/pluck_002.ogg", .4); add(c["tenvia"], "whoosh", .35, d=.5)
        if c["tipo"] == "fim": arq(c["at"] + .1, "interface-sounds/confirmation_002.ogg", .35)
    return s

ALT = {
 "d1": "Reels com imagens reais em tom escuro e quente e texto branco. Mãos anotam numa consulta enquanto frases da paciente aparecem: "
       "o leite me faz mal, não tomo café da manhã, treino à noite, durmo mal. A consulta acaba e as frases somem. À noite, a nutricionista "
       "escreve sozinha. A tela se divide em três: caderno, WhatsApp e memória. Num fundo escuro, a frase o leite me faz mal e duas respostas "
       "que piscam: era intolerância ou só não gostava. As frases da paciente voltam com letras faltando. Fecho: você também tem esse problema? "
       "A gente quer resolver isso. Doze círculos, três escolhidos, e a mensagem Quero testar enviada.",
 "d2": "Reels com imagens reais em tom escuro e quente e texto branco. Um consultório vazio: a consulta da Marina acabou. À noite, alguém "
       "escreve. Uma folha impressa de plano alimentar com o nome Carla: o nome é riscado e vira Marina, as refeições são trocadas, as "
       "quantidades refeitas e uma faixa confere linha por linha. O café da manhã é riscado e o dia inteiro é reescrito. Depois, uma lista de "
       "pacientes da semana: Marina pronta, as outras esperando. Fecho: você também tem esse problema? A gente quer resolver isso. Doze "
       "círculos, três escolhidos, e a mensagem Quero testar enviada.",
}

if __name__ == "__main__":
    only = sys.argv[1:] or ["d1", "d2"]
    for r, fn in (("d1", d1), ("d2", d2)):
        if r not in only: continue
        cs, bs, dur = fn()
        for c in cs:
            if "from_" in c: c["from"] = c.pop("from_")
        punch = liga(cs, bs)
        leg = dict(BD[r]["legenda"]); leg["alt"] = ALT[r]
        leg["instagram"] = leg["instagram"].replace("para testar o que a gente está construindo", "para testar o que estamos construindo")
        f = f"briefs/2026-11-02-{r}-{R[r][0]}-editorial-reels.json"
        out = {"_nota": "Direção editorial (02/11/2026, 22:56) de " + BD[r]["nota"], "estilo": "editorial", "size": [1080, 1920], "fps": 30,
               "duration": dur, "vo": FR[r], "keywords": [], "sfx": sfx(cs, bs, punch), "segments": [], "cenas": cs, "blocos": bs, "punch": punch, "legenda": leg}
        json.dump(out, open(f, "w"), ensure_ascii=False, indent=1)
        print(f, dur)
