#!/usr/bin/env python3
"""Os 8 Reels de 14/11/2026 (plano dos Reels: persona, dores e pauta). Cenas reais das calls de 4 a 13/11, narrador Will,
fecho de direct. Cada vídeo usa uma das 5 linguagens de cena (mapa, linha do tempo, close, tipografia, b-roll).
Uso: python engine/tools/geradores/briefs_oito.py [nome|todos] [--claro]
Tempos: assets/audio/oito/<nome>.palavras.json (Whisper, {"palavras":[{w,t}]}) quando existir; senão estimados."""
import json, sys, re, difflib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from briefs_serie import tempos, caixa, linha_y  # noqa: E402
from briefs_linguagens import janela, M, R, CEL, cel_h, DOC, doc_y  # noqa: E402

AC = "assets/acervo/"
FECHO = ["Você também tem esse problema?", "A gente quer resolver isso.",
         "A gente está chamando poucas nutris pra testar o que estamos construindo.", "Chama a gente no direct."]
FECHO_D = {"problema?", "resolver", "poucas", "direct."}
WA_IA = AC + "foto/chatgpt/whatsapp/"   # fotos reais geradas no ChatGPT (pratos e perfis), pelo Chrome do Diego


def ia(padrao, i=0):
    """i-ésima foto do ChatGPT que casa com o padrão (ordem alfabética), ou None se ainda não chegou"""
    import glob
    achadas = sorted(glob.glob(WA_IA + padrao))
    return "../../" + achadas[i % len(achadas)] if achadas else None   # o WhatsApp lê a foto a partir da pasta do template


def foto_msg(padrao, txt, **kw):
    """mensagem de foto no WhatsApp: foto real do ChatGPT; sem ela, o desenho provisório"""
    src = ia(padrao)
    return {"k": "img", **({"src": src} if src else {"pic": "prato"}), "txt": txt, **kw}


def contato(cel, i=0, nome=None):
    """põe nome e foto de perfil (ChatGPT) no cabeçalho do WhatsApp"""
    c = cel["wa"].setdefault("contato", {}); c["nome"] = nome or NOMES[i]
    f = ia("perfil-*", i)
    if f: c["foto"] = f
    return cel


NOMES = ["Camila Rocha", "Fernanda Lima", "Beatriz Souza", "Patrícia Alves", "Renata Gomes", "Luana Martins", "Aline Costa", "Carla Mendes"]


def marcar(frase, dest, maxw=4):
    """legenda cinética: blocos de até maxw palavras (quebra em vírgula e dois-pontos), destaque * nas palavras-chave (1 por frase)"""
    ws, out, n, usou = frase.split(), [], 0, False
    if maxw > 4:  # fecho (Diego, 14/11): a frase inteira na tela; a longa quebra em duas metades
        partes = [ws] if len(ws) <= maxw else [ws[:len(ws) // 2 + 1], ws[len(ws) // 2 + 1:]]
        for j, pt in enumerate(partes):
            if j: out.append("|")
            for w in pt:
                k = w.strip(".,?:").lower(); tok = ("*" + w) if (not usou and (k in dest or w in dest)) else w
                if tok[0] == "*": usou = True
                out.append(tok)
        return " ".join(out)
    for i, w in enumerate(ws):
        k = w.strip(".,?:").lower()
        tok = ("*" + w) if (not usou and (k in dest or w in dest)) else w
        if tok[0] == "*": usou = True
        if n == 4 or (out and out[-1].endswith((",", ":")) and n >= 2): out.append("|"); n = 0
        out.append(tok); n += 1
    return " ".join(out)


def palavras(nome, frases):
    est = tempos(frases)
    arq = Path(f"assets/audio/oito/{nome}.palavras.json")
    if not arq.exists(): return est, False
    wh = [w if isinstance(w, dict) else {"w": w[0], "t": w[1]} for w in json.load(open(arq))["palavras"]]
    norm = lambda s: re.sub(r"[^\wà-ú]", "", s.lower())
    a, b = [norm(w["w"]) for w in est], [norm(w["w"]) for w in wh]
    out = [None] * len(est)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for j in range(blk.size): out[blk.a + j] = wh[blk.b + j]["t"]
    # palavras sem par: interpola entre vizinhas conhecidas
    for i in range(len(out)):
        if out[i] is None:
            p = next((j for j in range(i - 1, -1, -1) if out[j] is not None), None)
            q = next((j for j in range(i + 1, len(out)) if out[j] is not None), None)
            if p is None: out[i] = (out[q] if q is not None else 0.25) - 0.3 * (q - i if q is not None else 0)
            elif q is None: out[i] = out[p] + 0.3 * (i - p)
            else: out[i] = out[p] + (out[q] - out[p]) * (i - p) / (q - p)
    return [{"w": w["w"], "t": round(t, 2)} for w, t in zip(est, out)], True


def legenda(frases, telas, pal):
    leg, k = [], 0
    for f, tl in zip(frases, telas):
        quebra = True
        for x in tl.split():
            if x == "|": quebra = True; continue
            item = {"t": pal[k]["t"], "w": x.lstrip("#*"), "tam": "x" if x[0] == "*" else ("g" if x[0] == "#" else "p")}
            if quebra: item["tela"] = True; quebra = False
            leg.append(item); k += 1
    return leg


def montar(nome, corpo, dest, cena, cin=True, ini=0.0, janela_=None):
    frases = corpo + FECHO
    telas = [marcar(f, dest) for f in corpo] + [marcar(f, FECHO_D, maxw=7) for f in FECHO]
    pal, real = palavras(nome, frases)
    if not real:
        for w in pal: w["t"] = round(w["t"] + ini, 2)
    F, k = [], 0
    for f in frases: F.append(pal[k]["t"]); k += len(f.split())
    cta = F[-2] - 0.15                                     # o convite entra quando a voz diz "a gente está chamando poucas nutris"
    cy, topo, base = janela_ or ((1060, 790, 1330) if cin else (880, 250, 1330))   # área útil do Reels: nada legível abaixo de y 1415
    fit = janela(topo, base, cy)
    rede, LN, tom, ev = cena(F, fit, pal, frases, telas, cta)
    cam = []
    for i, (t, b) in enumerate(tom):
        cam.append({"t": round(t, 3), **b})
        nxt = tom[i + 1][0] - 0.55 if i + 1 < len(tom) else cta
        if nxt > t + 0.1: cam.append({"t": round(nxt, 3), **b, "z": round(b["z"] * 1.04, 3), "curva": "out"})
    dur = round(max(pal[-1]["t"] + 1.6, cta + 4.2), 2)
    claro = "--claro" in sys.argv and nome != "sardinha"   # Diego 14/11: tipografia sobre vídeo só com legenda clara (o tema claro escurece a letra)
    b = {"dur": dur, "poster": F[1] + 1, "tema": "claro" if claro else "escuro", "cy": cy,
         "legendaEstilo": "cinetica" if cin else "nenhuma", "raio": 40, "veu": 0.95, "appsCor": True, "pulsos": "acento",
         "camera": cam, "cartoes": [], "rede": rede, "video": any(o.get("fundo") for o in rede), "linhas": LN,
         "legenda": legenda(frases, telas, pal) if cin else [], "cta": {"at": round(cta, 2), "palavra": "Quero testar", "modo": "direct"},
         "linguagem": nome, "vozReal": real, "frases": frases}
    S = []
    def som(t, f, g, por, **kw): S.append({"t": round(t, 3), "f": f, "g": g, "fade": kw.pop("fade", 0.08), **kw, "por": por})
    som(0.0, "ambiente-59350", -34, "fundo de consultório, contínuo e baixo", d=dur, fade=1.5)
    for e in ev: som(*e[:4], **(e[4] if len(e) > 4 else {}))
    if cin:
        for w in b["legenda"]:
            if w["tam"] == "x" and w["t"] < cta and all(abs(x["t"] - w["t"]) > 0.4 for x in S[1:]):
                som(w["t"] - 0.02, "camera-569825", -16, 'legenda: palavra de impacto "' + w["w"].strip('.,?:"') + '"')
    som(cta - 0.05, "transicao-487667", -15, "véu do fecho")
    som(cta + 0.9, "digitacao-101683", -8, "digita Quero testar", d=1.15, fade=0.1)
    som(cta + 0.9 + 0.09 * 12 + 0.15, "computador-290204", -12, "enviar no direct")
    som(cta + 1.6, "camera-390310", -12, "logo")
    b["sons"] = sorted(S, key=lambda s: s["t"])
    out = Path(f"briefs/oito/{nome}" + ("-claro" if "--claro" in sys.argv else "") + ".json"); out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(b, ensure_ascii=False, indent=1))
    print("✓", out, "dur", dur, "voz", "real" if real else "estimada", "sons", len(S), "câmera", len(cam))


def FI(x, y, w, ico, t, s, at, linhas):
    return {"tipo": "ficha", "x": x, "y": y, "w": w, "ico": ico, "t": t, "s": s, "at": at, "linhas": linhas}


def HE(x, y, ico, at, t=None, tam=190, **kw):
    o = {"tipo": "heroi", "x": x, "y": y, "tam": tam, "ico": ico, "at": at, **kw}
    if t: o["t"] = t
    return o


def ZO(x, y, w, h, num, t, at, ativo):
    return {"tipo": "zona", "x": x, "y": y, "w": w, "h": h, "num": num, "t": t, "at": at, "ativo": ativo}


# ============ 1. ABA POR ABA · dor A · MAPA ============
ABA = ["A paciente que não aparecia há um ano marcou retorno.", "Então a nutri abre aba por aba para lembrar dela.",
       "Numa, o que a paciente contou pelo WhatsApp.", "Na outra, o formulário da primeira consulta.",
       "Em mais uma, a anotação sobre o intestino.", "Cada aba guarda um pedaço da paciente.",
       "Só que nenhuma conta o que mudou nesse ano.", "E o plano novo vai sair para a paciente de um ano atrás."]


def aba(F, fit, pal, *_):
    ZW, ZH, ZT = 640, 1000, -260; ZX = [-720, 0, 720]; HY = -760
    he = HE(0, HY, "user", -1, "a paciente", tam=210, ativo=[[0, F[1]], [F[5], F[6]]])
    r0 = R("{ico:calendar-clock} última consulta: há um ano", -300, HY + 220, F[0] + 1.2)
    Z, objs, LN = [], [], []
    hc = cel_h(440)
    conteudo = [
        ("01", "WhatsApp", contato(CEL(-720 - 220, ZT + 100, 440, F[2] - 0.2, [
            {"txt": "Oi! Comecei a treinar de manhã cedo", "h": "07:10", "at": F[2] + 0.2},
            foto_msg("prato-almoco*", "meu almoço hoje", h="12:31", at=F[2] + 0.6),
            {"txt": "Que ótimo, me conta como foi a semana", "me": True, "h": "12:40", "lido": True, "at": F[2] + 1.0}]), 2)),
        ("02", "formulário", FI(-280, ZT + 110, 560, "clipboard-list", "Formulário", "primeira consulta", F[3] - 0.2, [
            {"l": "objetivo", "v": "emagrecer", "at": F[3] + 0.1}, {"l": "rotina", "v": "trabalha em casa", "at": F[3] + 0.4},
            {"l": "treino", "v": "não treina", "at": F[3] + 0.7}, {"l": "alergias", "v": "nenhuma", "at": F[3] + 1.0}])),
        ("03", "anotação", FI(720 - 280, ZT + 110, 560, "pencil-line", "Anotação", "da consulta", F[4] - 0.2, [
            {"l": "intestino", "v": "preso", "ac": True, "at": F[4] + 0.3}, {"l": "melhora", "v": "com mamão", "at": F[4] + 0.7},
            {"l": "água", "v": "pouca", "at": F[4] + 1.0}])),
    ]
    for j, (num, rot, ob) in enumerate(conteudo):
        x0 = ZX[j] - ZW / 2
        Z.append(ZO(x0, ZT, ZW, ZH, num, rot, F[1] + 0.2 + 0.15 * j, [[F[2 + j], F[3 + j]], [F[5] + 0.2 * j, F[6]]]))
        objs += [ob, R("{ico:puzzle} um pedaço", ZX[j] - 130, ZT + ZH - 120, F[5] + 0.3 + 0.25 * j, sai=F[7])]
        LN.append({"pts": [[0, HY + 170], [0, -400]] + ([[ZX[j], -400]] if ZX[j] else []) + [[ZX[j], ZT - 2]], "at": F[1] + 0.1 + 0.1 * j, "dur": 0.6})
    # retorno: o que mudou nesse ano não está em aba nenhuma, e o plano sai para a paciente de um ano atrás
    PT, PW, PH = ZT + ZH + 220, 840, 880
    z4 = ZO(-PW / 2, PT, PW, PH, "04", "o plano novo", F[6] - 0.2, [[F[6], F[8]]])
    q = R("{ico:circle-help} o que mudou nesse ano?", -260, PT + 100, F[6] + 0.3, pisca=[[F[6] + 0.6, F[7]]])
    pl = DOC(-PW / 2 + 40, PT + 200, PW - 80, PH - 240, F[7] - 0.3, [
        {"h": "07:30", "nome": "Café da manhã", "ico": "coffee", "kcal": "", "at": F[7] - 0.1, "itens": [{"a": "Pão integral", "q": "50 g", "c": "2 fatias"}]},
        {"h": "12:30", "nome": "Almoço", "ico": "utensils", "kcal": "", "at": F[7] + 0.1, "itens": [{"a": "Frango grelhado", "q": "120 g", "c": "1 filé"}]}],
        paciente="Paciente · retorno", entregue="Feito com a consulta de um ano atrás")
    fo = {"tipo": "foco", "x": -PW / 2 + 40, "y": PT + 200 + 70, "w": PW - 80, "h": 90, "at": F[7] + 0.9, "sai": F[8] + 0.2}
    for j in range(3): LN.append({"pts": [[ZX[j], ZT + ZH], [ZX[j], PT - 110], [0, PT - 110], [0, PT]], "at": F[7] + 0.05 * j, "dur": 0.5, "ponto": False})
    OV = fit(-1060, 1060, HY - 140, ZT + ZH + 20, zmax=1)
    yb = ZT + 100 + hc   # base do celular da aba 01
    zf = lambda j: (fit(-720 - 220, -720 + 220, yb - 440, yb - 20, zmax=2.2) if j == 0 else
                    fit(ZX[j] - 300, ZX[j] + 300, ZT + 60, ZT + 110 + 90 + 4 * 70, zmax=2.0))
    tom = [(0, fit(-330, 330, HY - 150, HY + 290, zmax=1.6)), (F[1] - 0.1, OV), (F[2] - 0.2, zf(0)), (F[3] - 0.2, zf(1)), (F[4] - 0.2, zf(2)),
           (F[5] - 0.1, OV), (F[6] - 0.2, fit(-PW / 2, PW / 2, PT - 30, PT + PH, zmax=1.2)), (F[7] + 0.8, fit(-PW / 2, PW / 2, PT + 150, PT + 520, zmax=1.5)),
           (F[8] - 0.1, fit(-1060, 1060, HY - 140, PT + PH, zmax=1))]
    ev = [(0.05, "impacto-494833", -12, "a paciente volta depois de um ano"),
          (F[1] + 0.1, "riser-327342", -16, "as abas se abrem", {"d": 0.7, "fade": 0.1}),
          (F[2] + 0.2, "celular-37619", -15, "aba do WhatsApp"),
          (F[3] - 0.2, "transicao-561933", -17, "aba do formulário"),
          (F[4] - 0.2, "transicao-383769", -17, "aba da anotação"),
          (F[5] + 0.3, "pop-197872", -17, "um pedaço"), (F[5] + 0.8, "pop-197872", -18, "outro pedaço"),
          (F[6] + 0.3, "erro-126627", -19, "o que mudou não está em aba nenhuma"),
          (F[7] + 0.9, "destaque-487898", -15, "feito com a consulta de um ano atrás")]
    return [he, r0, *Z, *objs, z4, q, pl, fo], LN, tom, ev


# ============ 2. QUARENTA DIAS · dor C · LINHA DO TEMPO ============
QUA = ["A paciente ia voltar em quarenta dias.", "A consulta foi boa, o plano saiu caprichado e o retorno ficou combinado na despedida.",
       "Só que os quarenta dias passaram, e nada avisou.", "Passaram dois meses, e a paciente seguiu com um plano pensado para quarenta dias.",
       "Já são quatro meses quando a nutri recebe a mensagem: oi, sumi, né?", "O retorno estava combinado.",
       "Só que na despedida, e em nenhum outro lugar."]
GAP = 1150


def quarenta(F, fit, pal, *_):
    """Um mundo só (padrão UAU, seção 6): quatro áreas numeradas lado a lado, uma por momento da história.
    01 a consulta · 02 40 dias depois (a agenda) · 03 2 meses depois (o mesmo plano) · 04 4 meses depois (a mensagem).
    Sem escurecer a tela (Diego 14/11): o assunto ganha contorno musgo, e a câmera chega perto dele.
    No fim, a linha sai do "combinado na despedida" e chega no horário vazio da agenda: o combinado nunca chegou lá."""
    ZW, ZH, ZY, PASSO = 760, 1240, -620, 920
    X = lambda k: k * PASSO
    Z = [ZO(X(k) - ZW / 2, ZY, ZW, ZH, f"0{k + 1}", t, a, at) for k, (t, a, at) in enumerate([
        ("a consulta", -1, [[0, F[2] - 0.3], [F[5], F[7]]]), ("40 dias depois", F[2] - 0.5, [[F[2] - 0.3, F[3] - 0.3], [F[6], F[7] + 2]]),
        ("2 meses depois", F[3] - 0.5, [[F[3] - 0.3, F[4] - 0.3]]), ("4 meses depois", F[4] - 0.5, [[F[4] - 0.3, F[5]]])])]
    # 01 a consulta
    he = HE(0, ZY + 110, "user", 0.05, "a paciente", tam=200, ativo=[[0, F[1]]])
    r0 = R("{ico:calendar-check} volta em 40 dias", -250, ZY + 400, F[0] + 1.0)
    pl = DOC(-300, ZY + 500, 600, 500, F[1] - 0.2, [
        {"h": "07:30", "nome": "Café da manhã", "ico": "coffee", "kcal": "", "at": F[1], "itens": [{"a": "Iogurte natural", "q": "170 g", "c": "1 pote"}, {"a": "Aveia", "q": "15 g", "c": "1 colher"}]},
        {"h": "12:30", "nome": "Almoço", "ico": "utensils", "kcal": "", "at": F[1] + 0.2, "itens": [{"a": "Frango grelhado", "q": "120 g", "c": "1 filé"}]}],
        paciente="Paciente · 41 anos", entregue="Revisão em 40 dias", selo={"t": F[1] + 1.4, "txt": "Enviado"})
    yd = ZY + 1060
    desp = R("{ico:hand} combinado na despedida", -300, yd, F[1] + 2.4, claro=True)
    # 02 a agenda do dia do retorno: o horário dela está vazio
    AW = 520; B = round(AW * .021); AK = (AW - 2 * B) / 412; AY = ZY + 110
    ag = {"tipo": "celular", "x": X(1) - AW / 2, "y": AY, "w": AW, "at": F[2] - 0.3,
          "wa": {"tela": "agenda", "hora": False, "dia": {"sem": "SEX", "n": "19", "mes": "Dezembro"}, "horas": [12, 18],
                 "vazio": {"h": 14, "dur": 1.5, "at": F[2] + 0.4, "txt": "Retorno", "s": "nada marcado"}}}
    vx0, vy0 = X(1) - AW / 2 + B + 70 * AK, AY + B + (34 + 64 + 86 + 2 * 62) * AK
    vw, vh = AW - 2 * B - 80 * AK, 1.5 * 62 * AK
    fz = {"tipo": "foco", "x": round(vx0 - 6), "y": round(vy0 - 6), "w": round(vw + 12), "h": round(vh + 12), "at": F[2] + 1.1, "sai": F[3] - 0.3}
    fz2 = {**fz, "at": F[6] + 1.0, "sai": F[7] + 2}
    # 03 o mesmo plano continua valendo
    pl2 = DOC(X(2) - 320, ZY + 140, 640, 560, F[3] - 0.3, [
        {"h": "07:30", "nome": "Café da manhã", "ico": "coffee", "kcal": "", "at": F[3] - 0.2, "itens": [{"a": "Iogurte natural", "q": "170 g", "c": "1 pote"}, {"a": "Aveia", "q": "15 g", "c": "1 colher"}]},
        {"h": "12:30", "nome": "Almoço", "ico": "utensils", "kcal": "", "at": F[3] - 0.1, "itens": [{"a": "Frango grelhado", "q": "120 g", "c": "1 filé"}]}],
        paciente="Paciente · 41 anos", entregue="Revisão em 40 dias", kicker="O mesmo plano")
    fo = {"tipo": "foco", "x": X(2) - 320, "y": ZY + 140 + 60, "w": 640, "h": 100, "at": F[3] + 1.4, "sai": F[4] - 0.3}
    r3 = R("{ico:hourglass} pensado para 40 dias", X(2) - 270, ZY + 760, F[3] + 1.6)
    # 04 a mensagem
    CW = 520; hc = cel_h(CW)
    ce = contato(CEL(X(3) - CW / 2, ZY + 110, CW, F[4] - 0.4, [
        {"txt": "Seu plano está pronto", "me": True, "h": "10:02", "lido": True},
        {"k": "data", "txt": "4 meses depois"},
        {"txt": "oi, sumi, né?", "h": "19:47", "at": F[4] + 1.6}], status="online"), 4)
    yb = ZY + 110 + hc
    # fim: a linha do combinado sai da despedida e chega no horário vazio
    fd = {"tipo": "foco", "x": -310, "y": yd - 10, "w": 620, "h": 100, "at": F[5] + 0.3, "sai": F[7] + 2}
    LN = [{"pts": [[300, yd + 40], [X(1) - ZW / 2 - 40, yd + 40], [X(1) - ZW / 2 - 40, round(vy0 + vh / 2)], [round(vx0), round(vy0 + vh / 2)]],
           "at": F[6] + 0.3, "dur": 1.0, "cor": "acento", "icone": "x"}]
    dupla = fit(-ZW / 2, X(1) + ZW / 2, ZY, ZY + ZH, zmax=1)
    tom = [(0, fit(-330, 330, ZY + 60, ZY + 480, zmax=1.5)), (F[1] - 0.2, fit(-320, 320, ZY + 480, ZY + 1010, zmax=1.5)),
           (F[1] + 2.2, fit(-340, 340, ZY + 380, yd + 110, zmax=1.4)),
           (F[2] - 0.3, fit(X(1) - AW / 2, X(1) + AW / 2, ZY + 40, round(vy0 + vh + 60), zmax=1.5)),
           (F[2] + 0.9, fit(X(1) - AW / 2 + 10, X(1) + AW / 2 - 10, round(vy0 - 150), round(vy0 + vh + 110), zmax=2.2)),
           (F[3] - 0.3, fit(X(2) - 340, X(2) + 340, ZY + 40, ZY + 840, zmax=1.4)),
           (F[4] - 0.3, fit(X(3) - CW / 2, X(3) + CW / 2, yb - 420, yb - 20, zmax=2.0)),
           (F[5] - 0.1, fit(-ZW / 2, X(3) + ZW / 2, ZY - 20, ZY + ZH + 20, zmax=1)), (F[6] - 0.1, dupla)]
    ev = [(0.05, "impacto-494833", -12, "a paciente"), (F[0] + 1.0, "pop-197872", -16, "volta em 40 dias"),
          (F[1] + 0.2, "objeto-336933", -14, "o plano caprichado"), (F[1] + 1.4, "pop-197872", -16, "plano enviado"),
          (F[2] - 0.3, "transicao-561933", -16, "02: 40 dias depois, a agenda"), (F[2] + 1.1, "erro-126627", -19, "o horário do retorno está vazio"),
          (F[3] - 0.3, "transicao-383769", -16, "03: dois meses depois"), (F[3] + 1.4, "texto-411629", -17, "o mesmo plano"),
          (F[4] - 0.3, "transicao-376875", -16, "04: quatro meses depois"), (F[4] + 1.6, "celular-96623", -12, "oi, sumi, né?"),
          (F[5] - 0.1, "transicao-454860", -15, "o painel inteiro"), (F[6] + 0.3, "riser-327342", -16, "a linha sai da despedida", {"d": 1.0, "fade": 0.2}),
          (F[6] + 1.3, "destaque-487898", -15, "e não chega a lugar nenhum")]
    return [*Z, he, r0, pl, desp, ag, fz, fz2, pl2, fo, r3, ce, fd], LN, tom, ev


# ============ 3. A INTOLERÂNCIA · dor A · CLOSE ============
INT = ["A intolerância ao leite estava escrita, só não no plano.", "A paciente contou pelo WhatsApp, entre um áudio e uma foto de prato.",
       "A nutri leu com atenção e respondeu na hora.", "Só que a mensagem ficou na conversa, e a conversa seguiu andando.",
       "Quando a nutri abre o plano para o retorno, nada ali fala da intolerância.", "E o leite fica no café da manhã de novo.",
       "Estava escrita.", "Só que na conversa."]


def intolerancia(F, fit, pal, *_):
    W = 720; hc = cel_h(W); yc = -hc / 2
    seguidas = [{"txt": t, "h": h, "at": F[3] + 0.6 + 0.35 * i, **({"me": True} if m else {})} for i, (t, h, m) in enumerate([
        ("Bom dia! Hoje vou almoçar fora", "08:14", False), ("Pode sim, escolhe o prato do jeito que a gente conversou", "08:20", True),
        ("Consegui treinar 3x essa semana", "18:02", False), ("Que ótimo", "18:10", True), ("Posso trocar a fruta do lanche?", "16:31", False),
        ("Pode, qualquer fruta da lista", "16:40", True)])]
    ce = contato(CEL(-W / 2, yc, W, -1, [
        {"k": "aud", "dur": "0:48", "h": "20:11", "at": 0.1},
        foto_msg("prato-jantar*", "jantar de hoje", h="20:13", at=0.4),
        {"txt": "Ah, descobri que tenho intolerância ao leite", "h": "20:14", "at": 0.8, "hl": [1.2, F[3]]},
        {"txt": "Obrigada por me contar", "me": True, "h": "20:16", "lido": True, "at": F[2] + 0.6},
        *seguidas]), 1)
    sc = {"tipo": "scan", "x": -W / 2, "y": yc, "w": W, "h": hc, "at": 0.1, "dur": 1.2}
    yd = yc + hc + 260
    pl = DOC(-380, yd, 760, 760, F[4] - 0.3, [
        {"h": "07:30", "nome": "Café da manhã", "ico": "coffee", "kcal": "", "at": F[4] - 0.1, "itens": [
            {"a": "Café com leite", "q": "200 ml", "c": "1 xícara", "hl": [F[5] + 0.1, F[6]]}, {"a": "Pão francês", "q": "50 g", "c": "1 unidade"}]},
        {"h": "12:30", "nome": "Almoço", "ico": "utensils", "kcal": "", "at": F[4] + 0.2, "itens": [{"a": "Frango grelhado", "q": "120 g", "c": "1 filé"}]}],
        paciente="Paciente · retorno", entregue="Ajuste do retorno")
    sca = {"tipo": "scan", "x": -380, "y": yd, "w": 760, "h": 760, "at": F[4] + 0.6, "dur": 1.4}
    nada = R("{ico:search-x} intolerância: nada", -230, yd + 780, F[4] + 1.9, claro=True, sai=F[6])
    y_l = doc_y(pl, 0, 0)
    fo = {"tipo": "foco", "x": -380, "y": round(y_l - 42), "w": 760, "h": 84, "at": F[5] + 0.2, "sai": F[6] - 0.1}
    LN = [{"pts": [[W / 2, 0], [W / 2 + 80, 0], [W / 2 + 80, y_l], [380, y_l]], "at": F[6] + 0.2, "dur": 0.9, "cor": "acento", "icone": "milk-off"}]
    msg = fit(-W / 2, W / 2, yc + hc - 760, yc + hc - 120, zmax=1.4)
    tom = [(0, msg), (F[1] - 0.1, fit(-W / 2, W / 2, yc + hc - 1000, yc + hc - 60, zmax=1.2)), (F[3] - 0.2, fit(-W / 2, W / 2, yc + 150, yc + hc, zmax=1.05)),
           (F[4] - 0.3, fit(-380, 380, yd, yd + 760, zmax=1.2)), (F[5] - 0.1, fit(-380, 380, y_l - 200, y_l + 200, zmax=1.6)),
           (F[6] - 0.1, fit(-W / 2, W / 2 + 120, yc + 300, y_l + 120, zmax=1)), (F[7] + 0.2, msg)]
    ev = [(0.1, "riser-415195", -16, "scan na conversa", {"d": 1.2, "fade": 0.2}),
          (F[1] + 0.2, "celular-37619", -16, "chega um áudio"), (F[1] + 0.8, "celular-37619", -17, "chega a foto do prato"),
          (F[1] + 1.6, "celular-96623", -12, "a intolerância no meio da conversa"), (F[2] + 0.6, "celular-37619", -16, "a nutri responde"),
          (F[3] + 0.6, "texto-411629", -18, "a conversa segue andando"), (F[3] + 1.6, "texto-411630", -18, "e anda"),
          (F[4] - 0.3, "transicao-376875", -15, "abre o plano do retorno"), (F[4] + 0.6, "riser-327342", -17, "scan no plano", {"d": 1.4, "fade": 0.2}),
          (F[4] + 1.9, "erro-126627", -19, "nada da intolerância"), (F[5] + 0.2, "impacto-291095", -11, "o leite continua no café"),
          (F[6] + 0.2, "destaque-487898", -15, "estava escrita, lá na conversa")]
    return [ce, sc, pl, sca, nada, fo], LN, tom, ev


# ============ 4. SARDINHA · dor A · TIPOGRAFIA ============
SAR = ["A IA sugeriu sardinha no café da manhã.", "E a conta fecha: proteína certa, caloria certa.",
       "Só que a IA não sabe que a paciente acorda enjoada.", "Nem que ela toma café em pé, já saindo para o trabalho.",
       "Isso a paciente contou na consulta, e ficou anotado no caderno da nutri, longe da conta.",
       "Então a sardinha cabe no cálculo, mas não cabe na manhã da paciente."]


def sardinha(F, fit, pal, frases, telas, cta):
    leg = legenda(frases, telas, pal)
    blocos, cur, marcas = [], None, set(F)
    for w in leg:
        nova = w["t"] in marcas
        if nova: cur = {"linhas": []}; blocos.append(cur)
        if w.get("tela") or nova: cur["linhas"].append({"ws": []})
        cur["linhas"][-1]["ws"].append({"w": w["w"], "tam": w["tam"], "at": w["t"]})
    blocos = blocos[:len(SAR) + 2]                         # corpo + "Você também...?" + "A gente quer resolver isso."
    A = AC + "video/pexels/aura/"
    R_ = [M(A + "ceu.webm", 0, 0, 1080, 1920, -1, fixo=True, fundo=True, kb=[1.0, 1.06], sai=F[2] - 0.3),
          M(A + "mar.webm", 0, 0, 1080, 1920, F[2] - 0.4, fixo=True, fundo=True, kb=[1.02, 1.08], sai=F[4] - 0.3),
          M(A + "campo.webm", 0, 0, 1080, 1920, F[4] - 0.4, fixo=True, fundo=True, kb=[1.0, 1.07])]
    ICOS = {0: ("fish", None), 1: ("calculator", "check"), 2: ("frown", None), 3: ("footprints", None), 4: ("notebook-pen", None), 5: ("fish", "x")}
    for i, bl in enumerate(blocos):
        h = sum(120 if any(w["tam"] != "p" for w in ln["ws"]) else 66 for ln in bl["linhas"])
        tem = i in ICOS
        y = round((760 if tem else 820) - h / 2)
        sai = F[i + 1] - 0.25 if i + 1 < len(blocos) else cta - 0.05
        R_.append({"tipo": "frase", "fixo": True, "mini": True, "centro": True, "x": 90, "y": y, "w": 900, "at": F[i] - 0.1, "linhas": bl["linhas"], "sai": sai})
        if tem:
            ic, tr = ICOS[i]
            he = {"tipo": "heroi", "fixo": True, "vidro": True, "x": 540, "y": y + h + 190, "tam": 170, "ico": ic, "at": F[i] + 0.5, "ativo": [[F[i] + 0.5, F[i + 1] - 0.3]], "sai": sai - 0.05}
            if tr: he["troca"] = {"ico": tr, "t": bl["linhas"][-1]["ws"][-1]["at"] + 0.1}
            R_.append(he)
    tom = [(0, {"x": 0, "y": 0, "z": 1})]
    ev = [(0.05, "impacto-494833", -12, "abre na sugestão"), (F[1] + 1.4, "pop-197872", -17, "a conta fecha"),
          (F[2] - 0.4, "transicao-383769", -18, "o fundo vira mar"), (F[2] + 1.6, "erro-126627", -19, "acorda enjoada"),
          (F[4] - 0.4, "transicao-376875", -18, "o fundo vira campo"), (F[4] + 2.4, "escrita-84424", -15, "anotado no caderno", {"d": 0.6, "fade": 0.1}),
          (F[5] + 2.2, "impacto-291095", -11, "não cabe na manhã dela")]
    for w in leg:
        if w["tam"] == "x" and w["t"] < cta and all(abs(e[0] - w["t"]) > 0.4 for e in ev): ev.append((w["t"] - 0.02, "camera-569825", -16, f'palavra de impacto "{w["w"].strip(".,?:")}"'))
    return R_, [], tom, ev


# ============ 5. ESSA SEMANA NÃO DEU · dor C · B-ROLL + WHATSAPP ============
SEM = ["A última mensagem da paciente foi: essa semana não deu.", "A nutri respondeu na hora, com carinho, e deixou a porta aberta.",
       "Só que a paciente não escreveu mais, e a conversa foi descendo, embaixo de tantas outras.",
       "A paciente desanimou e parou o plano em silêncio, e o silêncio não avisa.",
       "Quando a nutri reencontra a conversa, meses depois, a última mensagem da paciente ainda é: essa semana não deu."]


def semana(F, fit, pal, *_):
    V = AC + "video/pexels/"; W, H, X = 912, 900, -456
    q = lambda y0, h: fit(X, X + W, y0, y0 + h, zmax=1, m=4)
    m1 = M(V + "celular-maos.webm", X, 0, W, H, -1, kb=[1.0, 1.08], cap="{ico:message-circle} a última mensagem dela", capAt=F[0] + 0.5)
    yc = H + 200; hc = cel_h(W)
    msgs = [{"txt": "Oi, essa semana não deu", "h": "21:03", "at": F[0] + 1.4, "hl": [F[0] + 2.0, F[1] - 0.2]},
            {"txt": "Tudo bem, acontece. Quando quiser, me chama que a gente ajusta junto", "me": True, "h": "21:05", "lido": True, "at": F[1] + 0.6}]
    ce = contato(CEL(X, yc, W, F[0] + 0.9, msgs, status="visto por último há 3 dias"), 0)
    yl = yc + hc + 200
    # lista (Diego 14/11): nomes e fotos; as conversas novas chegam por cima e empurram a dela até a última linha da tela
    novas = [("Fernanda Lima", "Bom dia, posso trocar o lanche?", "09:12", 2), ("Beatriz Souza", "Confirmado para quinta", "08:40", 1),
             ("Patrícia Alves", "Consegui seguir tudo essa semana", "08:05", 1), ("Renata Gomes", "Mandei a foto do almoço", "ontem", 0),
             ("Luana Martins", "Obrigada pelo plano", "ontem", 0), ("Aline Costa", "Posso tomar café à tarde?", "ontem", 0),
             ("Carla Mendes", "Segunda eu volto pro treino", "ontem", 0)]
    antigas = [("Simone Prado", "Até a próxima consulta", "segunda"), ("Juliana Reis", "Fiz a receita que você mandou", "segunda"),
               ("Tatiane Lopes", "Combinado", "domingo"), ("Márcia Duarte", "Bom dia", "domingo"), ("Vanessa Rios", "Recebi, obrigada", "sábado"),
               ("Daniela Freitas", "Vou tentar", "sábado"), ("Priscila Nunes", "Até mais", "sexta")]
    li = {"tipo": "celular", "x": X, "y": yl, "w": W, "at": F[2] - 0.3, "wa": {"tela": "lista", "conversas": [
        *[{"nome": n, "prev": p, "hora": h, "n": c, "at": F[2] + 0.3 + 0.42 * i, **({"foto": ia("perfil-*", i + 1)} if ia("perfil-*") else {})}
          for i, (n, p, h, c) in enumerate(novas)],
        {"nome": NOMES[0], "prev": "Você: Tudo bem, acontece. Quando quiser...", "hora": "21:05", **({"foto": ia("perfil-*", 0)} if ia("perfil-*") else {})},
        *[{"nome": n, "prev": p, "hora": h} for n, p, h in antigas]]}}
    KL = (W - 2 * round(W * .021)) / 412
    y_ult = yl + round(W * .021) + (34 + 168 + 7 * 76) * KL      # topo da linha 8, a última da tela
    fl = {"tipo": "foco", "x": X + 6, "y": round(y_ult), "w": W - 12, "h": round(76 * KL), "at": F[2] + 0.3 + 0.42 * 7 + 0.2, "sai": F[3] - 0.4}
    m3 = M(V + "sala-escura.webm", X, yl + hc + 200, W, H, F[3] - 0.3, kb=[1.0, 1.05], cap="{ico:bell-off} o silêncio não avisa", capAt=F[3] + 2.2)
    y4 = yl + hc + 200 + H + 200
    ce2 = contato(CEL(X, y4, W, F[4] - 0.3, [{"txt": "Oi, essa semana não deu", "h": "21:03", "hl": [F[4] + 2.6, F[5]]},
                                      {"txt": "Tudo bem, acontece. Quando quiser, me chama que a gente ajusta junto", "me": True, "h": "21:05", "lido": True},
                                      {"k": "data", "txt": "meses depois"}], status="visto por último há 3 meses"), 0)
    tom = [(0, q(0, H)), (F[0] + 0.9, q(yc + hc - 1000, 900)), (F[2] - 0.3, q(yl + 80, 900)), (F[2] + 1.8, q(round(y_ult + 76 * KL + 64 * KL + 24 * KL + round(W * .021)) - 900, 900)),
           (F[3] - 0.3, q(yl + hc + 200, H)), (F[4] - 0.3, q(y4 + hc - 1000, 900))]
    ev = [(0.05, "impacto-494833", -12, "abre no celular"), (F[0] + 1.4, "celular-96623", -13, "essa semana não deu"),
          (F[1] + 0.6, "celular-37619", -15, "a nutri responde com carinho"), (F[2] - 0.3, "transicao-561933", -16, "a lista de conversas"),
          (F[2] + 0.3, "celular-37619", -18, "outras conversas chegam"), (F[2] + 1.0, "celular-37619", -19, "e mais uma"),
          (F[3] - 0.3, "transicao-376875", -16, "corta para o silêncio"), (F[4] - 0.3, "transicao-383769", -16, "meses depois"),
          (F[4] + 2.6, "impacto-291095", -11, "a mesma última mensagem")]
    return [m1, ce, li, fl, m3, ce2], [], tom, ev


# ============ 6. DOIS PLANOS · dor B · CLOSE COM TELA DIVIDIDA ============
DOI = ["Mesma paciente, dois planos.", "O da esquerda foi feito com o questionário, que dizia: não toma remédio.",
       "O da direita veio depois, quando, no meio da consulta, a paciente lembrou do remédio que toma todo dia.",
       "Por causa dele, o café da manhã, o lanche e as contas tinham que mudar.", "Então a nutri refez o plano inteiro.",
       "E o que demorou não foram as contas.", "Foi a informação, que chegou depois delas."]


def dois(F, fit, pal, *_):
    # Diego 14/11: planos cheios como um plano de verdade, câmera perto, e marcação clara de qual é sem e qual é com o remédio
    DW, DH, DY, XL, XR = 470, 1180, 0, -530, 60
    qf = FI(-450, -640, 900, "clipboard-list", "Questionário", "antes da consulta", F[1] + 0.9, [
        {"l": "objetivo", "v": "emagrecer", "at": F[1] + 1.1}, {"l": "remédios", "v": "não toma", "ac": True, "at": F[1] + 1.5}])
    def ref(h, nome, ico, at, itens, **kw): return {"h": h, "nome": nome, "ico": ico, "kcal": "", "at": at, "itens": itens, **kw}
    base = lambda a: [
        ref("07:00", "Café da manhã", "coffee", a, [{"a": "Café com leite", "q": "200 ml", "c": "1 xícara"}, {"a": "Pão integral", "q": "50 g", "c": "2 fatias"},
                                                    {"a": "Ovo mexido", "q": "50 g", "c": "1 unidade"}]),
        ref("10:00", "Lanche da manhã", "apple", a + 0.1, [{"a": "Mamão", "q": "150 g", "c": "1 fatia"}]),
        ref("12:30", "Almoço", "utensils", a + 0.2, [{"a": "Arroz integral", "q": "100 g", "c": "4 colheres"}, {"a": "Feijão", "q": "80 g", "c": "1 concha"},
                                                     {"a": "Frango grelhado", "q": "120 g", "c": "1 filé"}, {"a": "Salada verde", "q": "à vontade", "c": ""}]),
        ref("16:00", "Lanche da tarde", "apple", a + 0.3, [{"a": "Iogurte natural", "q": "170 g", "c": "1 pote"}, {"a": "Aveia", "q": "15 g", "c": "1 colher"}]),
        ref("20:00", "Jantar", "soup", a + 0.4, [{"a": "Omelete com legumes", "q": "150 g", "c": "2 ovos"}, {"a": "Salada", "q": "à vontade", "c": ""}])]
    esq = DOC(XL, DY, DW, DH, F[0] - 0.1, base(F[0] + 0.1), kicker="Plano 1", titulo="Plano alimentar individual", paciente="Paciente · com o questionário",
              entregue="Antes da consulta", resumo=["5 refeições"])
    rd = base(F[0] + 0.3)
    rd[0] = ref("07:00", "Café da manhã", "coffee", F[0] + 0.3, [
        {"a": "Café com leite", "q": "200 ml", "c": "1 xícara", "risca": F[3] + 0.5},
        {"a": "Pão integral", "q": "50 g", "c": "2 fatias", "troca": {"t": F[3] + 0.8, "a": "Remédio em jejum", "q": "30 min", "c": "antes de comer"}},
        {"a": "Ovo mexido", "q": "50 g", "c": "1 unidade"}], obs="da consulta: toma o remédio todo dia, em jejum", obsAt=F[2] + 1.8)
    rd[3] = ref("16:00", "Lanche da tarde", "apple", F[0] + 0.6, [
        {"a": "Iogurte natural", "q": "170 g", "c": "1 pote", "troca": {"t": F[3] + 1.4, "a": "Fruta", "q": "1 un.", "c": "média"}, "hl": [F[3] + 1.3, F[4]]},
        {"a": "Aveia", "q": "15 g", "c": "1 colher"}])
    dir_ = DOC(XR, DY, DW, DH, F[0] + 0.1, rd, kicker="Plano 2", titulo="Plano alimentar individual", paciente="Paciente · depois da consulta",
               entregue="Refeito", resumo=["5 refeições"])
    esq["sai"] = dir_["sai"] = F[5] - 0.3
    sem = R("{ico:file-x} sem o remédio", XL + DW / 2, DY - 66, F[1] + 0.1, sai=F[5] - 0.3, centro=True)   # Diego 14/11: centrado, logo acima do plano, sem encostar
    com = R("{ico:pill} com o remédio", XR + DW / 2, DY - 66, F[2] + 0.2, claro=True, sai=F[5] - 0.3, centro=True)
    s1 = {"tipo": "scan", "x": XL, "y": DY, "w": DW, "h": DH, "at": F[1] + 0.2, "dur": 1.1}
    s2 = {"tipo": "scan", "x": XR, "y": DY, "w": DW, "h": DH, "at": F[2] + 0.4, "dur": 1.1}
    s3 = {"tipo": "scan", "x": XR, "y": DY, "w": DW, "h": DH, "at": F[4] + 0.1, "dur": 1.3}
    # uma tela acesa e a outra apagada: o foco escurece o resto
    f1 = {"tipo": "foco", "x": XL, "y": DY, "w": DW, "h": DH, "at": F[1] + 0.1, "sai": F[1] + 0.9}
    fq = {"tipo": "foco", "x": -450, "y": round(linha_y(qf, 1) - 45), "w": 900, "h": 90, "at": F[1] + 1.7, "sai": F[2] - 0.1}
    f2 = {"tipo": "foco", "x": XR, "y": DY, "w": DW, "h": DH, "at": F[2] + 0.1, "sai": F[4] - 0.2}
    rf = R("{ico:repeat} refez o plano inteiro", XR + 40, DY + DH + 40, F[4] + 0.6, claro=True, sai=F[5] - 0.3)
    ba = {"tipo": "balanca", "x": -300, "y": DY + 200, "w": 600, "esq": "{ico:calculator} as contas", "dir": "{ico:clock} a informação", "at": F[5] - 0.2,
          "esqAt": F[5] + 0.6, "dirAt": F[6] + 0.3, "incl": [{"t": 0, "a": 0}, {"t": F[5] + 0.6, "a": -6, "dur": 0.6}, {"t": F[6] + 0.3, "a": 12, "dur": 0.7}]}
    S = DW / 620; yc = lambda k: DY + doc_y(dir_, 0, k) if False else None  # noqa
    y_caf = DY + 34 * S + 123 * S + 58 * S          # topo do café da manhã
    duas = fit(XL - 10, XR + DW + 10, DY - 130, DY + DH + 10, zmax=1)
    tom = [(0, duas), (F[1] - 0.2, fit(XL, XL + DW, DY - 130, DY + 190, zmax=1.9)), (F[1] + 1.5, fit(-460, 460, -650, -350, zmax=1.6)),
           (F[2] - 0.2, fit(XR, XR + DW, DY - 130, DY + 190, zmax=1.9)), (F[3] - 0.1, fit(XR, XR + DW, y_caf - 20, y_caf + 380, zmax=2.0)),
           (F[3] + 1.2, fit(XR, XR + DW, y_caf + 360, y_caf + 760, zmax=2.0)),
           (F[4] - 0.1, duas), (F[5] - 0.3, fit(-460, 460, DY + 80, DY + 700, zmax=0.95))]
    ev = [(0.05, "impacto-494833", -12, "dois planos lado a lado"), (F[1] + 0.1, "texto-411629", -16, "sem o remédio"),
          (F[1] + 1.5, "transicao-561933", -17, "o questionário: não toma remédio"), (F[2] + 0.2, "impacto-291095", -11, "com o remédio"),
          (F[3] + 0.5, "escrita-84424", -14, "risca o café com leite", {"d": 0.5, "fade": 0.1}), (F[3] + 1.4, "texto-411630", -16, "troca o lanche"),
          (F[4] + 0.1, "riser-327342", -16, "refaz tudo", {"d": 1.2, "fade": 0.2}), (F[5] + 0.6, "objeto-91925", -14, "pesa: as contas"),
          (F[6] + 0.3, "objeto-91925", -13, "pesa mais: a informação")]
    LN = []   # Diego 14/11: os pontinhos da linha entre os planos ficavam no meio da balança; a marcação sem/com já diz isso
    return [qf, esq, dir_, sem, com, s1, s2, s3, f1, fq, f2, rf, ba], LN, tom, ev


# ============ 7. OLHAR OU ESCREVER · dor A · B-ROLL ============
OLH = ["A nutri anota tudo o que a paciente conta, porque depois só vai ter o que ficou escrito.",
       "A paciente fala do sono, do intestino, da mãe que está doente.", "E, para não perder nada, a nutri escreve de olhos no papel.",
       "Só que, sem o olhar da nutri, a paciente encurta a história.", "Ela ia contar que, desde que a mãe adoeceu, almoça no hospital.",
       "Isso nunca chega ao plano."]


def olhar(F, fit, pal, *_):
    V = AC + "video/pexels/"; W, H, X = 912, 900, -456
    q = lambda y0, h: fit(X, X + W, y0, y0 + h, zmax=1, m=4)
    m1 = M(V + "rotina/consulta-manha.webm", X, 0, W, H, -1, kb=[1.0, 1.08], cap="{ico:stethoscope} na consulta", capAt=F[0] + 0.6)
    y = H + 200
    pal_w = {w["w"].strip(".,").lower(): w["t"] for w in pal}
    ev_ = FI(X, y, W, "pencil-line", "Evolução", "o que ficou escrito", F[1] - 0.3, [
        {"l": "sono", "v": "dorme mal", "at": F[1] + 0.6}, {"l": "intestino", "v": "preso", "at": F[1] + 1.2},
        {"l": "família", "v": "mãe doente", "at": F[1] + 2.0}, {"l": "almoço", "v": "?", "cls": "mut", "at": F[4] + 0.6, "pisca": [[F[4] + 0.9, F[5] + 1.5]]}])
    e0, e1, e2, e3 = caixa(ev_); y = e3 + 200
    m3 = M(V + "rotina/mao-anota.webm", X, y, W, H, F[2] - 0.3, kb=[1.0, 1.1], cap="{ico:pencil} de olhos no papel", capAt=F[2] + 1.2); y3 = y; y += H + 200
    m4 = M(V + "caneta-papel.webm", X, y, W, H, F[3] - 0.3, kb=[1.02, 1.08], cap="{ico:message-circle-off} a história fica mais curta", capAt=F[3] + 1.4); y4 = y; y += H + 200
    ia = R("{ico:building-2} almoça no hospital", X + 230, linha_y(ev_, 3) + 70, F[4] + 1.6, claro=True, sai=F[6])
    pl = DOC(X, y, W, 800, F[5] - 0.3, [
        {"h": "12:30", "nome": "Almoço", "ico": "utensils", "kcal": "", "at": F[5] - 0.1, "itens": [
            {"a": "Arroz e feijão", "q": "150 g", "c": "4 colheres", "hl": [F[5] + 0.3, F[6]]}, {"a": "Frango grelhado", "q": "120 g", "c": "1 filé"}]}],
        paciente="Paciente · 38 anos", entregue="Feito com o que ficou escrito")
    yp = y
    nc = R("{ico:x} o hospital não está aqui", X + 200, yp + 560, F[5] + 0.9)
    tom = [(0, q(0, H)), (F[1] - 0.3, q(e2, e3 - e2)), (F[2] - 0.3, q(y3, H)), (F[3] - 0.3, q(y4, H)), (F[4] - 0.2, q(e2, e3 - e2)), (F[5] - 0.3, q(yp, 800))]
    ev = [(0.05, "impacto-494833", -12, "abre na consulta"), (F[1] - 0.3, "transicao-561933", -16, "a evolução sendo escrita"),
          (F[1] + 0.6, "escrita-84424", -14, "sono", {"d": 0.4}), (F[1] + 1.2, "escrita-84424", -15, "intestino", {"d": 0.4}), (F[1] + 2.0, "escrita-84424", -15, "mãe doente", {"d": 0.4}),
          (F[2] - 0.3, "transicao-383769", -16, "a mão no papel"), (F[3] - 0.3, "transicao-376875", -16, "a história encurta"),
          (F[4] - 0.2, "transicao-561933", -17, "volta para a evolução"), (F[4] + 0.6, "erro-126627", -19, "o almoço ficou sem resposta"),
          (F[4] + 1.6, "texto-411629", -16, "o que ela ia contar"), (F[5] - 0.3, "objeto-336933", -14, "o plano"), (F[5] + 0.9, "impacto-291095", -11, "nunca chega ao plano")]
    return [m1, ev_, m3, m4, ia, pl, nc], [], tom, ev


# ============ 8. A CONSULTA ANTES DA CONSULTA · dor A · MAPA CURTO ============
CON = ["Antes de cada retorno, a nutri faz outra consulta, só que sozinha.", "Ela abre a anamnese no formulário.",
       "Depois, a rotina que a paciente contou no WhatsApp.", "E, por fim, a anotação com o que mais importava da última conversa.",
       "Só assim o plano novo começa de onde a paciente parou.", "É a consulta antes da consulta.",
       "E, no próximo retorno, essa consulta sozinha começa do zero de novo."]


def consulta(F, fit, pal, *_):
    zera = F[6] + 1.6
    he = HE(0, -1080, "stethoscope", -1, "a nutri, sozinha", tam=200, ativo=[[0, F[1]], [F[5], F[6]]])
    ZW, ZH = 600, 760
    zs = [(-660, -760, "01", "formulário", F[1]), (660, -760, "02", "WhatsApp", F[2]), (0, 140, "03", "anotação", F[3])]
    Z, objs, LN = [], [], []
    for j, (cx, zy, num, t, a) in enumerate(zs):
        Z.append({**ZO(cx - ZW / 2, zy, ZW, ZH, num, t, a - 0.3, [[a, a + 2.2], [F[5], F[6]]]), "sai": zera})
    objs.append({**FI(-660 - 260, -650, 520, "clipboard-list", "Anamnese", "formulário", F[1] + 0.1, [
        {"l": "objetivo", "v": "ganhar massa", "at": F[1] + 0.4}, {"l": "treino", "v": "5x por semana", "at": F[1] + 0.7}, {"l": "restrição", "v": "glúten", "at": F[1] + 1.0}]), "sai": zera})
    objs.append({**contato(CEL(660 - 210, -660, 420, F[2] + 0.1, [{"txt": "Essa semana mudei de turno, agora trabalho à noite", "h": "22:40", "at": F[2] + 0.5},
                                                          {"txt": "Entendi, a gente ajusta no retorno", "me": True, "h": "22:45", "lido": True, "at": F[2] + 1.1}]), 3), "sai": zera})
    objs.append({**FI(-260, 250, 520, "pencil-line", "Anotação", "última conversa", F[3] + 0.1, [
        {"l": "o que mais importa", "v": "come pouco à noite", "ac": True, "at": F[3] + 1.3}]), "sai": zera})
    pl = {**DOC(-400, 1100, 800, 560, F[4] - 0.3, [{"h": "", "nome": "Plano novo", "ico": "clipboard-list", "kcal": "", "at": F[4] - 0.1, "itens": [
        {"a": "começa de onde ela parou", "q": "", "c": "", "hl": [F[4] + 0.6, F[5]]}]}], paciente="Paciente · retorno", entregue="Em montagem"), "sai": zera}
    for j, (cx, zy, *_r) in enumerate(zs):
        LN.append({"pts": [[0, -900], [cx, -900] if cx else [0, -900], [cx, zy]] if zy < 0 else [[0, -900], [0, zy]], "at": zs[j][4] - 0.2, "dur": 0.5, "ate": zera})
        LN.append({"pts": [[cx, zy + ZH], [cx, 1040], [0, 1040], [0, 1100]] if cx else [[0, zy + ZH], [0, 1100]], "at": F[4] + 0.1 * j, "dur": 0.6, "cor": "acento", "ponto": False, "ate": zera})
    zero = R("{ico:rotate-ccw} próximo retorno: do zero", -300, 300, zera + 0.1)
    OV = fit(-980, 980, -1200, 1700, zmax=1)
    zf = lambda cx, zy: fit(cx - ZW / 2 - 20, cx + ZW / 2 + 20, zy - 20, zy + ZH + 20, zmax=1.3)
    yb = -660 + cel_h(420)   # base do celular (Diego 14/11: zoom para ler o WhatsApp)
    tom = [(0, fit(-320, 320, -1220, -820, zmax=1.6)), (F[1] - 0.2, fit(-930, -390, -670, -320, zmax=2.0)),
           (F[2] - 0.2, fit(660 - 215, 660 + 215, yb - 340, yb - 10, zmax=2.1)), (F[3] - 0.2, fit(-280, 280, 230, 450, zmax=2.0)),
           (F[4] - 0.2, fit(-420, 420, 1060, 1680, zmax=1.3)), (F[5] - 0.1, OV), (zera - 0.2, fit(-450, 450, 100, 500, zmax=1.3))]
    ev = [(0.05, "impacto-494833", -12, "a nutri sozinha antes do retorno"), (F[1] - 0.2, "transicao-561933", -17, "abre o formulário"),
          (F[2] - 0.2, "transicao-383769", -17, "abre o WhatsApp"), (F[2] + 0.5, "celular-37619", -16, "a rotina que ela contou"),
          (F[3] - 0.2, "transicao-376875", -17, "abre a anotação"), (F[3] + 1.3, "escrita-84424", -15, "o que mais importava", {"d": 0.5}),
          (F[4] + 0.1, "riser-327342", -16, "tudo desce para o plano", {"d": 0.8, "fade": 0.1}), (F[5] + 0.2, "destaque-487898", -15, "a consulta antes da consulta"),
          (zera - 0.1, "transicao-454860", -13, "tudo some: do zero")]
    return [he, *Z, *objs, pl, zero], LN, tom, ev


VIDEOS = {
    "aba-por-aba": (ABA, {"aba", "pedaço", "mudou", "atrás."}, aba),
    "quarenta-dias": (QUA, {"quarenta", "avisou.", "pensado", "sumi,", "combinado.", "despedida,"}, quarenta),
    "a-intolerancia": (INT, {"escrita,", "whatsapp,", "atenção", "andando.", "intolerância.", "leite", "escrita.", "conversa."}, intolerancia),
    "sardinha": (SAR, {"sardinha", "fecha:", "enjoada.", "pé,", "longe", "manhã"}, sardinha),
    "essa-semana-nao-deu": (SEM, {"deu.", "aberta.", "descendo,", "silêncio", "ainda"}, semana),
    "dois-planos": (DOI, {"dois", "remédio.", "depois,", "mudar.", "inteiro.", "contas.", "informação,"}, dois),
    "olhar-ou-escrever": (OLH, {"escrito.", "mãe", "papel.", "encurta", "hospital.", "nunca"}, olhar),
    "consulta-antes-da-consulta": (CON, {"sozinha.", "formulário.", "whatsapp.", "importava", "parou.", "antes", "zero"}, consulta),
}

if __name__ == "__main__":
    qual = [a for a in sys.argv[1:] if not a.startswith("--")] or ["todos"]
    for n in (list(VIDEOS) if qual[0] == "todos" else qual):
        corpo, dest, cena = VIDEOS[n]
        if n == "sardinha": montar(n, corpo, dest, cena, cin=False)
        elif n == "quarenta-dias": montar(n, corpo, dest, cena, ini=1.2)
        elif n in ("essa-semana-nao-deu", "olhar-ou-escrever"): montar(n, corpo, dest, cena, janela_=(1000, 670, 1330))
        else: montar(n, corpo, dest, cena)
