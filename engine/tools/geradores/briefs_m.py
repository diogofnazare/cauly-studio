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

def tempos(r, i, frag, n):
    """Tempo de cada uma das n palavras mostradas na tela, tirado das palavras que a voz fala em `frag` (frase i)."""
    f = FR[r][i]; t = f["text"]; k = t.lower().find(frag.lower()); assert k >= 0 and f.get("w"), (r, i, frag)
    a = len(t[:k].split()); b = a + len(frag.split()); ts = [w[1] for w in f["w"][a:b]]
    if len(ts) == n: return ts
    if len(ts) > n: return ts[:n]
    return [r2(ts[0] + (ts[-1] - ts[0] + .12 * (n - len(ts))) * j / max(1, n - 1)) for j in range(n)]

def lv(t, r, i, frag=None, s="big"):
    """Linha de texto que entra palavra por palavra junto com a voz."""
    plain = t.replace("==", "")
    ws = tempos(r, i, frag or plain.rstrip(".,?:"), len(plain.split()))
    return {"t": t, "at": ws[0], "s": s, "w": ws}

def d1():
    """v3 (04/11, Diego: "o texto tem que entrar sincronizado com a voz; o destaque tem que durar; a edição muito dinâmica
    está antinatural; esses bullet points são feios; não quero 'depois' escrito; o CTA mais claro, óbvio e bonito").
    Câmera parada. Cada tela troca por dissolução lenta no mesmo lugar. A paciente fala por uma onda de voz e pela frase
    dela entre aspas, uma de cada vez. Nada de rótulo, linha tracejada ou marcador de lista."""
    r = "d1"; P = lambda i, frag: W(r, i, frag)
    els = []
    entra = lambda t, y, d=.8, dy=40: [kf(t, .6, "out", o=1), kf(t, d, "out", y=y)]
    sai = lambda t, d=.5: kf(t, d, "inOut", o=0)
    # 1. a consulta: a voz dela (onda) e o que ela contou, uma frase por vez
    els.append(el("onda", {"x": 540, "y": 1190, "o": 0, "p": 0}, kf(.05, .5, "out", o=1), kf(.05, .8, "inOut", p=1),
                  kf(4.45, .5, "inOut", p=0), sai(4.65, .4), id="onda", alt=150, z=5))
    ditos = [("O leite me faz mal.", .15, 1.75), ("Não tomo café da manhã.", 1.75, 3.3), ("Treino à noite.", 3.3, 4.7)]
    for k, (t, a0, a1) in enumerate(ditos):
        els.append(el("fala", {"x": 540, "y": 950, "o": 0}, *entra(a0, 920), sai(a1 - .35, .4), t=t, tam=70, id=f"fala{k}", z=10))
    # 2. o plano aberto, depois da consulta: a folha nasce no mesmo lugar, vazia
    linhas = [{"l": "Café da manhã", "w": 220}, {"l": "Almoço", "w": 260}, {"l": "Lanche", "w": 200}, {"l": "Jantar", "w": 240}]
    els.append(el("folha", {"x": 540, "y": 1040, "o": 0}, *entra(P(2, "Prescreve") - .05, 1000, 1.0), sai(9.35, .6),
                  linhas=linhas, nome="", w=790, id="plano", z=8))
    # 3. onde ficou o que ela contou: cada lugar aparece quando a voz diz, já com a frase dentro
    lugares = [("caderno", 250, 900, "Treino à noite.", P(3, "no caderno")), ("celular", 510, 1070, "Não tomo café da manhã.", P(3, "no WhatsApp")),
               ("memoria", 790, 880, "O leite me faz mal.", P(3, "na sua"))]
    t4 = P(4, "Aí")
    for tipo, x, y, t, at in lugares:
        kfs = entra(at, y)
        if tipo == "memoria": kfs += [kf(t4 + .1, 1.1, "inOut", x=540, y=1010, s=1.2), sai(P(4, "intolerância") - .45, .5)]
        else: kfs += [sai(t4 + .05, .6)]
        extra = {"borra": [[P(3, "memória"), 6, 1.0], [P(4, "o problema"), 2.5, 1.2]]} if tipo == "memoria" else {}
        els.append(el(tipo, {"x": x, "y": y + 40, "o": 0}, *kfs, t=t, id="lugar-" + tipo, z=10, **extra))
    # 4. a dúvida: as duas respostas no lugar da memória; uma fica nítida, a outra apaga, e trocam devagar
    ti, tn = P(4, "intolerância"), P(4, "ou ela"); tv = r2(E(r, 4) - .45); s5 = r2(A(r, 5) - .5)
    nitida, borrada = dict(o=1, b=0), dict(o=.28, b=5)
    els.append(el("fala", {"x": 540, "y": 930, "o": 0}, *entra(ti - .05, 900), kf(tn, .7, "inOut", **borrada), kf(tv, .7, "inOut", **nitida),
                  sai(s5, .5), t="Intolerância?", aspas=False, tam=84, id="op1", z=12))
    els.append(el("fala", {"x": 540, "y": 1130, "o": 0}, *entra(tn - .05, 1100), kf(tv, .7, "inOut", **borrada), sai(s5, .5),
                  t="Ou só não gostava?", aspas=False, tam=84, id="op2", z=12))
    # 5. no fim, a folha volta com o que deu pra lembrar; 6. na pergunta, as linhas que faltam se completam em verde
    tl = P(5, "com o que"); tok = P(6, "resolver")
    l2 = [dict(L) for L in linhas]
    l2[0]["enche"] = r2(tl + .1); l2[1]["enche"] = r2(tl + .6)
    for k, L in enumerate(l2[2:]): L["ok"] = r2(tok + .15 + k * .35)
    els.append(el("folha", {"x": 540, "y": 1040, "o": 0}, *entra(A(r, 5) - .1, 1000, 1.0), sai(A(r, 7) - .25, .6),
                  linhas=l2, nome="", w=790, id="plano2", z=8))
    # 7. poucas nutricionistas: doze círculos, três escolhidos
    tp_, ts = P(7, "poucas"), P(7, "pra testar"); sel = [2, 5, 11]; a7 = A(r, 7); a8 = A(r, 8)
    for k in range(12):
        x, y = 225 + (k % 4) * 210, 860 + (k // 4) * 210
        els.append(el("anel", {"x": x, "y": y + 30, "o": 0}, *entra(a7 + .1 + k * .05, y, .8), *([] if k in sel else [kf(ts + .2, .8, o=.22)]),
                      sai(a8 - .3, .5), dia=120, id=f"anel{k}", z=20))
        if k in sel:
            j = sel.index(k)
            els.append(el("ponto", {"x": x, "y": y, "s": 0}, kf(tp_ + .1 + j * .3, .7, "out", s=1), sai(a8 - .3, .5), dia=120, id=f"sel{j}", sobre=True, z=21))
    # 8. CTA: cartão verde grande, a mensagem "Quero testar" é escrita e enviada; fica até o fim com a logo embaixo
    tc = P(8, "Chama"); te = r2(E(r, 8) + .15)
    els.append(el("cta", {"x": 96, "y": 940, "o": 0, "s": .97}, kf(a8 - .05, .7, "out", o=1), kf(a8 - .05, 1.0, "out", y=900, s=1),
                  t="Chama a gente<br>no direct.", msg="Quero testar", dig=[r2(tc + .2), r2(tc + 1.1)], envia=te, ancora="esq", id="cta", z=30))
    tf = r2(te + .7)
    camera = [kf(0, .01, "linear", x=540, y=960, s=1)]

    bs = [blo([lv("A paciente te contou", r, 0, s="med"), lv("==tudo.==", r, 0)], out=A(r, 1) - .3),
          blo([lv("Só que você não prescreve", r, 1, s="med"), lv("na ==consulta.==", r, 1)], out=A(r, 2) - .3),
          blo([lv("Você prescreve", r, 2, "Prescreve", "med"), lv("==depois,==", r, 2), lv("com o plano aberto.", r, 2, s="med")], out=A(r, 3) - .25),
          blo([lv("O que ela contou", r, 3, s="med"), lv("ficou ==espalhado.==", r, 3)], out=t4 - .3),
          blo([lv("Aí bate a", r, 4, s="med"), lv("==dúvida.==", r, 4)], out=A(r, 5) - .3),
          blo([lv("No fim, você prescreve", r, 5, s="med"), lv("com o que deu", r, 5), lv("==pra lembrar.==", r, 5)], out=A(r, 6) - .3),
          blo([lv("Você também tem", r, 6, s="med"), lv("esse ==problema?==", r, 6)], out=P(6, "A gente") - .3),
          blo([lv("A gente quer", r, 6, s="med"), lv("==resolver isso.==", r, 6)], out=A(r, 7) - .3),
          blo([lv("Poucas nutricionistas", r, 7, s="med"), lv("para ==testar==", r, 7, "pra testar"), lv("o que estamos construindo.", r, 7, s="med")], out=a8 - .3),
          blo([lv("Quer ==testar?==", r, 8, "Quer testar")])]
    return els, [], bs, camera, [], [], tf, r2(tf + 2.6)

ALT = ("Reels em motion design sobre fundo claro. Uma onda de voz se move enquanto as frases da paciente aparecem uma "
       "de cada vez, entre aspas: o leite me faz mal, não tomo café da manhã, treino à noite. No lugar delas nasce a folha "
       "do plano alimentar, vazia. Depois surgem um caderno, um celular e uma memória, cada um com uma das frases; na "
       "memória a frase fica borrada. A memória vai para o centro e dá lugar a duas perguntas que alternam de foco: "
       "intolerância? ou só não gostava? A folha volta com só duas linhas preenchidas. Na pergunta você também tem esse "
       "problema, as linhas que faltam se completam em verde. Doze círculos, três escolhidos. No fim, um cartão verde: "
       "chama a gente no direct, com a mensagem quero testar sendo escrita e enviada, e a logo da Cauly.")

if __name__ == "__main__":
    r = "d1"
    els, poeira, bs, camera, punch, sfx, tf, dur = d1()
    leg = dict(BD[r]["legenda"]); leg["alt"] = ALT
    leg["instagram"] = leg["instagram"].replace("para testar o que a gente está construindo", "para testar o que estamos construindo")
    out = {"_nota": "Motion design próprio (03/11/2026) de " + BD[r]["nota"], "estilo": "motion", "size": [1080, 1920], "fps": 30,
           "duration": dur, "vo": FR[r], "keywords": [], "sfx": sfx, "segments": [], "els": els, "poeira": poeira, "blocos": bs,
           "camera": camera, "punch": punch, "fim": tf, "fimY": 1250, "fimTam": 84, "legenda": leg}
    f = f"briefs/2026-11-03-{r}-{R[r][0]}-motion-reels.json"
    json.dump(out, open(f, "w"), ensure_ascii=False, indent=1)
    print(f, dur)
