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
    """v4 (04/11 00:22, Diego: "o leite me faz mal jogado e a onda de áudio não agregam; fundo e legenda estão no nível,
    as interações e os artefatos ainda não"). Objetos com volume e luz, cada um faz o que a voz diz:
    o caderno da consulta se escreve sozinho (tudo) e fecha (não prescreve na consulta); a folha do plano se levanta da
    mesa (prescreve depois, com o plano aberto); a câmera corre pela mesa até onde ficou cada coisa: o caderno com a
    anotação grifada, o WhatsApp (réplica fiel) com a mensagem dela, e a lembrança, que se desfaz letra a letra; da
    lembrança sobra um cartão que vira entre as duas respostas; a folha volta e a caneta só preenche o que deu pra
    lembrar; na pergunta, o resto se completa em verde; seleção; cartão do direct."""
    r = "d1"; P = lambda i, frag: W(r, i, frag)
    els = []
    entra = lambda t, y, d=.9: [kf(t, .6, "out", o=1), kf(t, d, "out", y=y)]
    sai = lambda t, d=.5: kf(t, d, "inOut", o=0)
    TELA = 1080
    notas = ["Treino à noite.", "O leite me faz mal.", "Não tomo café da manhã.", "Belisco à tarde.",
             "Durmo pouco.", "Não gosto de peixe.", "Muito café no dia.", "Doce depois do jantar."]
    # 1. gancho: o caderno da consulta, inclinado sobre a mesa, se escreve sozinho enquanto se endireita; fecha na consulta
    fecha = r2(P(1, "na consulta") - .1)
    els.append(el("livro", {"x": 560, "y": 1150, "o": 1, "s": 1.45, "rx": 46, "r": -4}, kf(0, 2.9, "out", x=540, y=1010, s=1.04, rx=10, r=0),
                  kf(2.8, 1.2, "inOut", rx=0), kf(fecha + 1.0, .7, "inOut", x=330, s=.84), sai(r2(P(2, "Prescreve") - .1), .6),
                  fita=False, nome="Ana Paula", notas=[{"t": n, "at": r2(.12 + k * .27)} for k, n in enumerate(notas)], fecha=fecha, w=840, h=580,
                  id="caderno", livre=True, z=10))
    # 2. a folha do plano se levanta da mesa, vazia
    linhas = [{"l": "Café da manhã", "w": 220}, {"l": "Almoço", "w": 260}, {"l": "Lanche", "w": 200}, {"l": "Jantar", "w": 240}]
    tpl = P(2, "Prescreve")
    tpf = r2(A(r, 3) - .2)  # a folha pousa quando a variação escura (vídeo) termina
    els.append(el("folha", {"x": 540, "y": 1110, "o": 0, "rx": 62}, kf(tpf, .5, "out", o=1), kf(tpf, 1.1, "out", y=1000, rx=0),
                  kf(r2(P(3, "no caderno") - .4), .7, "inOut", o=0, s=.9), linhas=linhas, nome="", w=790, id="plano", z=8))
    # 3. onde ficou (v7, fotos de verdade, cada uma no seu canto): caderno no alto à esquerda, WhatsApp à direita,
    #    cérebro embaixo à esquerda. Nada se sobrepõe.
    FP = "assets/acervo/foto/pexels/"
    tc, tw, tm = P(3, "no caderno"), P(3, "no WhatsApp"), P(3, "na sua")
    t4 = A(r, 4); a5, a7, a8 = A(r, 5), A(r, 7), A(r, 8); G = 0
    pousa = lambda t, x, y, s=1, r_=0: ({"x": x, "y": y - 40, "o": 0, "s": s * 1.08, "r": r_ * 2},
                                        [kf(t, .35, "out", o=1), kf(t, .75, "out", y=y, r=r_), kf(t, 1.0, "mola", s=s)])
    i_, k_ = pousa(tc - .15, 325, 800, 1, -2)
    els.append(el("foto", i_, *k_, sai(r2(t4 + .05), .6), src=FP + "caderno-aberto-4554344.png", w=520, h=464,
                  notas=["Treino à noite.", "O leite me faz mal.", "Não tomo café", "da manhã.", "Belisco à tarde."], nx=9, ny=11, nf=21, nl=34,
                  grifo=[[0, r2(tc + .35)]], id="caderno2", z=10))
    msgs = [{"me": True, "txt": "Oi, Ana. Como está indo o plano?", "h": ""},
            {"txt": "Oi! Tudo certo por aqui.", "h": ""},
            {"txt": "Só esqueci de falar uma coisa", "h": ""},
            {"txt": "Não tomo café da manhã.", "h": "", "at": r2(tw + .25), "hl": r2(tw + .6)}]
    i_, k_ = pousa(tw - .2, 780, 990, 1, 2)
    els.append(el("zap", i_, *k_, sai(r2(t4 + .05), .6), w=320,
                  wa={"tela": "chat", "contato": {"nome": "Ana Paula", "status": "online"}, "data": "Hoje", "msgs": msgs}, id="whatsapp", livre=True, z=12))
    tl0 = P(3, "memória"); tap = r2(P(4, "o problema") - .2)
    ti, tn = P(4, "intolerância"), P(4, "ou ela"); s5 = r2(a5 - .45)
    T = [r2(ti + .3)]; x = tn
    while x < E(r, 4) - .1: T.append(r2(x)); x += .2
    # o cérebro (foto) pousa com a lembrança; na dúvida vai para o centro, a frase se desfaz e ele pulsa enquanto as respostas alternam
    i_, k_ = pousa(tm - .15, 315, 1205, .8)
    els.append(el("foto", i_, *k_, kf(r2(t4 + .1), 1.1, "inOut", x=540, y=820, s=1.15), sai(s5, .5), src=FP + "cerebro-15410078.png", w=560, h=445,
                  t="O leite me faz mal.", qt=40, tq=r2(tl0), apaga=tap, halo=True, pulsa=[r2(ti), r2(E(r, 4))], id="cerebro", z=11))
    # 4. a dúvida: as duas respostas embaixo do cérebro, o destaque pulando rápido entre elas
    i_, k_ = pousa(ti - .25, 540, 1185)
    els.append(el("carta", i_, *k_, sai(s5, .5), t="Intolerância?", cw=700, chh=130, tam=58, liga=T, vel=.06, id="op1", z=12))
    i_, k_ = pousa(tn - .15, 540, 1335)
    els.append(el("carta", i_, *k_, sai(s5, .5), t="Ou só não gostava?", cw=700, chh=130, tam=58, liga=T[1:], vel=.06, id="op2", z=12))
    # 5. a nutri confusa (foto) e balões de pensamento na cabeça: café da manhã, almoço, lanche, jantar; dois se apagam em "pra lembrar"
    tl, tpl2 = P(5, "com o que"), P(5, "pra lembrar")
    els.append(el("foto", {"x": 540, "y": 1080, "o": 0, "s": 1.04}, kf(a5 - .15, .5, "out", o=1), kf(a5 - .15, 1.2, "out", y=1040, s=1),
                  sai(r2(A(r, 6) - .2), .5), modo="cartao", src=FP + "nutri-confusa-8837774.jpg", w=800, h=740, pos="50% 22%", id="nutri", z=8))
    bals = [("Café da manhã", 300, 720, [90, 110]), ("Almoço", 760, 700, [-80, 120]), ("Lanche", 230, 905, [120, 30]), ("Jantar", 800, 900, [-120, 30])]
    for k, (t, x, y, cd) in enumerate(bals):
        at = r2(a5 + .35 + k * .38)
        kfs = [kf(at, .25, "out", o=1), kf(at, .6, "pop", s=1)]
        if k >= 2: kfs += [kf(r2(tpl2 + .1 + (k - 2) * .2), .7, "inOut", o=0, b=8, y=y - 40)]
        else: kfs += [sai(r2(A(r, 6) - .2), .5)]
        els.append(el("balao", {"x": x, "y": y, "o": 0, "s": .4}, *kfs, t=t, cauda=cd, id=f"balao{k}", sobre=True, z=14))
    # 6-7. corta para a seleção: rostos aparecendo nos círculos em "a gente quer resolver isso"; três ganham o anel verde
    tg, tp_, ts = P(6, "A gente"), P(7, "poucas"), P(7, "pra testar"); sel = [2, 5, 11]
    rostos = ["10375983", "15641079", "18828741", "29852895", "30004322", "30781747", "3958872", "3714743", "40062811", "4173248", "7904416", "34381970"]
    for k in range(12):
        x, y = 215 + (k % 4) * 210, 830 + (k // 4) * 215
        at = r2(tg + .05 + ((k * 5) % 12) * .09)
        a = dict(src=FP + f"rosto-{rostos[k]}.jpg", dia=176, id=f"rosto{k}", z=20)
        if k in sel: a["sel"] = r2(tp_ + .1 + sel.index(k) * .3)
        else: a["apaga"] = r2(ts + .1)
        els.append(el("rosto", {"x": x, "y": y + 30, "o": 0, "s": .6}, kf(at, .3, "out", o=1), kf(at, .7, "pop", s=1, y=y), sai(a8 - .3, .5), **a))
    # 8. CTA
    tch = P(8, "Chama"); te = r2(E(r, 8) + .15)
    els.append(el("cta", {"x": G + 96, "y": 940, "o": 0, "s": .97}, kf(a8 - .05, .7, "out", o=1), kf(a8 - .05, 1.0, "out", y=900, s=1),
                  t="Chama a gente<br>no direct.", msg="Quero testar", dig=[r2(tch + .2), r2(tch + 1.1)], envia=te, ancora="esq", id="cta", z=30))
    tf = r2(te + .7)
    K = "kenney/"
    sx = lambda at, f, g=1.0: {"at": r2(at), "type": "arq", "f": K + f, "g": g}
    sg = lambda at, ty, g=1.0, **k: dict({"at": r2(at), "type": ty, "g": g}, **k)
    sfx = [sx(0.02, "rpg-audio/bookOpen.ogg", .55), sg(.14, "caneta", .5, d=2.15),
           sx(fecha + .55, "rpg-audio/bookClose.ogg", .8),
           sg(4.7, "whoosh", .2, d=.6), sx(tpf - .05, "rpg-audio/bookFlip1.ogg", .45),
           sx(tc - .1, "rpg-audio/bookPlace1.ogg", .6), sg(tc + .35, "caneta", .35, d=.5),
           sx(tw - .15, "impact-sounds/impactGeneric_light_001.ogg", .45), sg(tw + .25, "notif", .45),
           sx(tm - .1, "impact-sounds/impactGeneric_light_003.ogg", .35), sg(tap, "whoosh", .3, d=1.2),
           sx(ti - .25, "interface-sounds/drop_002.ogg", .35), sx(tn - .15, "interface-sounds/drop_002.ogg", .35),
           *[sx(x, "interface-sounds/tick_002.ogg", .22) for x in T],
           sg(a5 - .15, "whoosh", .2, d=.5), *[sg(a5 + .35 + k * .38, "pop", .35) for k in range(4)], sg(tpl2 + .1, "whoosh", .2, d=.7),
           sg(A(r, 6) - .35, "whoosh", .2, d=.6)]
    sfx += [sx(tg + .05 + ((k * 5) % 12) * .09, "interface-sounds/drop_001.ogg", .12) for k in range(12)]
    sfx += [sx(tp_ + .1 + j * .3, "interface-sounds/select_001.ogg", .3) for j in range(3)]
    sfx += [sx(a8 - .05, "interface-sounds/maximize_001.ogg", .35)]
    sfx += [sx(tch + .2 + k * .9 / 12, "interface-sounds/click_002.ogg", .12) for k in range(12)]
    sfx += [sx(te, "interface-sounds/confirmation_002.ogg", .5)]
    cam = lambda t, x, d=.95: kf(t, d, "inOut", x=x)
    camera = [kf(0, .01, "linear", x=540, y=960, s=1)]
    escuro = [{"de": 4.95, "ate": r2(A(r, 3) - .05), "src": "assets/acervo/video/pexels/escrita-noite.webm", "from": 1.0},
              {"de": r2(A(r, 6) - .15), "ate": r2(P(6, "A gente") - .1), "src": "assets/acervo/video/pexels/noite-teclado.webm", "from": 4.0}]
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
    return els, [], bs, camera, escuro, sfx, tf, r2(tf + 2.6)

ALT = ("Reels em motion design sobre fundo claro, com dois trechos escuros em vídeo. Abre com um caderno de capa verde "
       "inclinado sobre a mesa, onde as anotações da consulta da Ana Paula se escrevem uma a uma. O caderno fecha. Em vídeo, "
       "escuro, uma mão escreve à noite: você prescreve depois. A folha do plano alimentar pousa vazia. O caderno volta com "
       "treino à noite grifado, um celular com o WhatsApp recebe não tomo café da manhã, e um cérebro desenhado em traço "
       "verde guarda a frase o leite me faz mal, que se desfaz. Duas opções, intolerância? e ou só não gostava?, com o "
       "destaque pulando rápido entre elas. A caneta preenche só duas linhas da folha. Em vídeo escuro, mãos num teclado à "
       "noite: você também tem esse problema? A luz volta e as linhas vazias se completam em verde. Doze círculos, três "
       "escolhidos. No fim, um cartão verde: chama a gente no direct, com quero testar sendo escrito e enviado, e a logo.")

if __name__ == "__main__":
    r = "d1"
    els, poeira, bs, camera, escuro, sfx, tf, dur = d1(); punch = []
    leg = dict(BD[r]["legenda"]); leg["alt"] = ALT
    leg["instagram"] = leg["instagram"].replace("para testar o que a gente está construindo", "para testar o que estamos construindo")
    out = {"_nota": "Motion design próprio (03/11/2026) de " + BD[r]["nota"], "estilo": "motion", "size": [1080, 1920], "fps": 30,
           "duration": dur, "vo": FR[r], "keywords": [], "sfx": sfx, "segments": [], "els": els, "poeira": poeira, "blocos": bs,
           "camera": camera, "punch": punch, "escuro": escuro, "fim": tf, "fimY": 1250, "fimTam": 84, "legenda": leg}
    f = f"briefs/2026-11-03-{r}-{R[r][0]}-motion-reels.json"
    json.dump(out, open(f, "w"), ensure_ascii=False, indent=1)
    print(f, dur)
