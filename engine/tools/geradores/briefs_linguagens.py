#!/usr/bin/env python3
"""Os 6 modelos de edição (Diego, 13/11/2026): mesma identidade, linguagem de cena diferente em cada Reels.
docs/padrao-uau.md, "Linguagens de cena". O mapa é o Em pedaços (briefs_rede.py); aqui ficam as outras cinco:
  rotina  -> B-roll encaixado (+ linha do dia)      pao     -> Objeto em close
  plano   -> Linha do tempo (+ close no plano)      retorno -> Foto real anotada (+ tipografia)
  troca   -> Tipografia grande (sem legenda no alto: a frase É a tela)
Uso: python engine/tools/geradores/briefs_linguagens.py [nome|todos] [--claro]   (tempos estimados, sem voz)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from briefs_serie import tempos, legenda, caixa, linha_y, sub, VIDEOS  # noqa: E402

AC = "assets/acervo/"


def janela(topo, base, cy):
    def fit(x0, x1, y0, y1, zmax=2.4, m=30):
        x0 -= m; x1 += m; y0 -= m; y1 += m
        z = min(920 / (x1 - x0), (base - topo) / (y1 - y0), zmax)
        return {"x": round((x0 + x1) / 2), "y": round((y0 + y1) / 2 - ((topo + base) / 2 - cy) / z), "z": round(z, 3)}
    return fit


def montar(nome, frases, telas, palavra, cena, cin=True, ini=0.0, janela_=None):
    pal = tempos(frases)
    for w in pal: w["t"] = round(w["t"] + ini, 2)                 # ini: abertura sem voz (gancho visual antes da primeira palavra)
    F, k = [], 0
    for f in frases: F.append(pal[k]["t"]); k += len(f.split())
    cta = F[-1] - 0.9
    cy, topo, base = janela_ or ((1060, 700, 1460) if cin else (930, 250, 1560))
    fit = janela(topo, base, cy)
    rede, LN, tom, ev = cena(F, fit, pal)
    cam = []
    for i, (t, b) in enumerate(tom):
        cam.append({"t": round(t, 3), **b})
        nxt = tom[i + 1][0] - 0.55 if i + 1 < len(tom) else cta
        if nxt > t + 0.1: cam.append({"t": round(nxt, 3), **b, "z": round(b["z"] * 1.04, 3), "curva": "out"})
    dur = round(max(pal[-1]["t"] + 3.2, cta + 3.6), 2)
    b = {"dur": dur, "poster": F[1] + 1, "tema": "claro" if "--claro" in sys.argv else "escuro", "cy": cy,
         "legendaEstilo": "cinetica" if cin else "nenhuma", "raio": 40, "veu": 0.95, "appsCor": True, "pulsos": "acento",
         "camera": cam, "cartoes": [], "rede": rede, "linhas": LN, "legenda": legenda(frases, telas, pal) if cin else [],
         "cta": {"at": cta, "palavra": palavra}, "linguagem": nome}
    S = []
    def som(t, f, g, por, **kw): S.append({"t": round(t, 3), "f": f, "g": g, "fade": kw.pop("fade", 0.08), **kw, "por": por})
    som(0.0, "ambiente-59350", -33, "fundo de consultório, contínuo e baixo", d=dur, fade=1.5)
    for e in ev: som(*e[:4], **(e[4] if len(e) > 4 else {}))
    if cin:
        for w in b["legenda"]:
            if w["tam"] == "x" and w["t"] < cta and all(abs(x["t"] - w["t"]) > 0.4 for x in S[1:]):
                som(w["t"] - 0.02, "camera-569825", -15, 'legenda: palavra de impacto "' + w["w"].strip('.,?"') + '"')
    som(cta - 0.05, "transicao-487667", -15, "véu do fecho")
    som(cta + 0.9, "digitacao-101683", -8, "digita " + palavra, d=0.75, fade=0.1)
    som(cta + 0.9 + 0.09 * len(palavra) + 0.15, "computador-290204", -12, "publicar")
    som(cta + 1.6, "camera-390310", -12, "logo")
    b["sons"] = sorted(S, key=lambda s: s["t"])
    out = Path(f"briefs/pilotos/modelo-{nome}" + ("-claro" if "--claro" in sys.argv else "") + ".json")
    out.write_text(json.dumps(b, ensure_ascii=False, indent=1))
    print("✓", out, "dur", dur, "sons", len(S), "quadros de câmera", len(cam))


def M(src, x, y, w, h, at, **kw): return {"tipo": "midia", "src": src, "x": x, "y": y, "w": w, "h": h, "at": at, **kw}
def R(txt, x, y, at, **kw): return {"tipo": "marca", "forma": "rotulo", "txt": txt, "x": x, "y": y, "at": at, **kw}
def C(x, y, w, h, at, **kw): return {"tipo": "marca", "forma": "circulo", "x": x, "y": y, "w": w, "h": h, "at": at, **kw}
def B(o): x0, x1, y0, y1 = caixa(o) if o["tipo"] not in ("midia",) else (o["x"], o["x"] + o["w"], o["y"], o["y"] + o["h"]); return x0, x1, y0, y1


# ============ 2. B-ROLL ENCAIXADO: Rotina ============
def rotina(F, fit, pal):
    V = AC + "video/pexels/"
    m1 = M(V + "janela-sol.webm", -450, -420, 900, 640, -1, cap="{ico:sun} 08:00 · consulta da paciente", capAt=F[0] + 0.6)
    tiles = [M(V + s, -450 + 305 * i, 330, 290, 420, F[2] + 0.1 + 0.18 * i, kb=[1.08, 1.2]) for i, s in
             enumerate(["celular-maos.webm", "planilha-laptop.webm", "relogio-ponteiros.webm"])]
    m2 = M(V + "caneta-papel.webm", -450, 920, 900, 640, F[3] + 0.2, cap="{ico:pencil-line} entre uma consulta e outra", capAt=F[3] + 0.6)
    m3 = M(V + "escrita-noite.webm", -450, 1720, 900, 640, F[4] + 0.1, cap="{ico:moon} 21:00 · o plano dela", capAt=F[4] + 0.5)
    pl = {"tipo": "plano", "x": -380, "y": 2520, "w": 760, "ico": "clipboard-pen", "t": "Plano alimentar", "s": "montado às 21:00", "at": F[5] + 0.2, "linhas": [
        {"ico": "coffee", "nome": "Café da manhã", "itens": "pão integral, ovo, fruta", "at": F[5] + 0.6},
        {"ico": "dumbbell", "nome": "Pré-treino", "itens": "não lembra o horário", "cls": "mut", "at": F[5] + 1.2},
        {"ico": "moon", "nome": "Jantar", "itens": "não lembra", "cls": "mut", "at": F[5] + 1.6, "pisca": [[F[5] + 1.9, F[6]]]}]}
    mk = [R("{ico:moon} o plano fica para a noite", -420, -380, F[1] + 0.6, sai=F[7] + 0.3),
          R("queixa: cansaço", -400, 1000, F[3] + 1.4, claro=True), R("objetivo: emagrecer", -400, 1090, F[3] + 1.9),
          R("jantar: ?", -400, 1800, F[4] + 0.8, claro=True, pisca=[[F[4] + 1.0, F[5]]]),
          R("treino: ?", -400, 1890, F[4] + 1.0, claro=True, pisca=[[F[4] + 1.2, F[5]]]),
          R("rotina: ?", -400, 1980, F[4] + 1.2, claro=True, pisca=[[F[4] + 1.4, F[5]]]),
          R("{ico:sun} o plano sai no mesmo dia", -420, -380, F[7] + 0.6)]
    fm = lambda o: fit(o["x"], o["x"] + o["w"], o["y"], o["y"] + o["h"])
    tom = [(0, fm(m1)), (F[2] + 0.1, fit(-450, 450, 330, 750)), (F[3] + 0.1, fm(m2)), (F[4] + 0.1, fm(m3)), (F[5] + 0.2, fit(*caixa(pl))),
           (F[6] + 0.1, fit(-470, 470, -440, 2900, zmax=1)), (F[7] + 0.2, fm(m1))]
    ev = [(0.05, "impacto-494833", -12, "abre na manhã de consultório"),
          (F[1] + 0.6, "impacto-291095", -10, "o plano vai para a noite"),
          (F[2] + 0.1, "transicao-383769", -15, "o dia passa em três janelas"),
          (F[3] + 1.4, "escrita-84424", -12, "anota o essencial", {"d": 0.9, "fade": 0.15}),
          (F[4] + 0.1, "transicao-561933", -16, "vira noite"),
          (F[4] + 0.8, "texto-515668", -15, "o que não foi anotado"),
          (F[5] + 0.3, "objeto-102967", -13, "monta o plano", {"d": 1.1, "fade": 0.2}),
          (F[5] + 1.9, "erro-126627", -19, "o jantar não chega"),
          (F[7] + 0.5, "destaque-487898", -15, "o plano sai no mesmo dia")]
    return [m1, *tiles, m2, m3, pl, *mk], [], tom, ev


# ============ 2b. B-ROLL + FOTO num modelo só (Diego 13/11 20h42): mídia de alta qualidade casada com cada frase ============
def rotina2(F, fit, pal):
    V, Fo = AC + "video/pexels/rotina/", AC + "foto/pexels/rotina/"
    W, H, X = 900, 960, -450
    Y = lambda k: k * 1120
    m1 = M(V + "consulta-manha.webm", X, Y(0), W, H, -1, kb=[1.0, 1.08], cap="{ico:sun} consulta de manhã", capAt=F[0] + 0.7)
    m2 = M(V + "pasta-fecha.webm", X, Y(1), W, H, F[1] - 0.3, kb=[1.0, 1.05], )
    m3 = M(V + "relogio-parede.webm", X, Y(2), W, H, F[2] - 0.3, kb=[1.1, 1.0], cap="{ico:users} uma consulta atrás da outra", capAt=F[2] + 0.8)
    m4 = M(V + "mao-anota.webm", X, Y(3), W, H, F[3] - 0.3, kb=[1.0, 1.1])
    m5 = M(Fo + "mesa-noite.jpg", X, Y(4), W, H, F[4] - 0.3, kb=[1.02, 1.12], cap="{ico:moon} 21:00", capAt=F[4] + 0.4)
    m6 = M(V + "noite-notebook.webm", X, Y(5), W, 760, F[5] - 0.3, kb=[1.0, 1.06])
    pl = {"tipo": "plano", "x": -400, "y": Y(5) + 860, "w": 800, "ico": "clipboard-pen", "t": "Plano alimentar", "s": "montado de memória", "at": F[5] + 0.9, "linhas": [
        {"ico": "coffee", "nome": "Café da manhã", "itens": "pão integral, ovo, fruta", "at": F[5] + 1.2},
        {"ico": "dumbbell", "nome": "Pré-treino", "itens": "não lembra o horário", "cls": "mut", "at": F[5] + 1.6},
        {"ico": "moon", "nome": "Jantar", "itens": "não lembra", "cls": "mut", "at": F[5] + 2.0, "pisca": [[F[5] + 2.2, F[6] + 0.5]]}]}
    p0, p1, p2, p3 = caixa(pl)
    m7 = M(V + "luminaria.webm", X, p3 + 160, W, H, F[6] - 0.3, kb=[1.0, 1.08])
    y8 = p3 + 160 + 1120
    m8 = M(Fo + "plano-na-consulta.jpg", X, y8, W, H, F[7] - 0.3, kb=[1.0, 1.0])
    mk = [R("{ico:moon} o plano fica para a noite", X + 40, Y(1) + 60, F[1] + 0.5, claro=True),
          R("queixa: cansaço", X + 40, Y(3) + 60, F[3] + 1.6, claro=True), R("objetivo: emagrecer", X + 40, Y(3) + 150, F[3] + 2.2, claro=True),
          R("jantar: ?", X + 40, Y(4) + 520, F[4] + 1.0, claro=True, pisca=[[F[4] + 1.2, F[5]]]),
          R("treino: ?", X + 40, Y(4) + 610, F[4] + 1.25, claro=True, pisca=[[F[4] + 1.45, F[5]]]),
          R("rotina: ?", X + 40, Y(4) + 700, F[4] + 1.5, claro=True, pisca=[[F[4] + 1.7, F[5]]]),
          C(X + 220, y8 + 360, 420, 480, F[7] + 0.9),
          R("{ico:sun} o plano sai na consulta", X + 230, y8 + H + 50, F[7] + 1.5)]
    LN = [{"pts": [[X + 430, y8 + 840], [X + 430, y8 + H + 50]], "at": F[7] + 1.2, "dur": 0.35, "ponto": False}]
    fm = lambda o, z=1.3: fit(o["x"], o["x"] + o["w"], o["y"], o["y"] + o["h"], zmax=z)
    tom = [(0, fm(m1)), (F[1] - 0.25, fm(m2)), (F[2] - 0.25, fm(m3)), (F[3] - 0.25, fm(m4)), (F[3] + 1.4, fit(X, X + 600, Y(3), Y(3) + 560, zmax=1.5)),
           (F[4] - 0.25, fm(m5)), (F[5] - 0.25, fm(m6)), (F[5] + 0.8, fit(-420, 420, Y(5) + 300, p3, zmax=1.3)),
           (F[6] - 0.25, fm(m7)), (F[7] - 0.25, fm(m8)), (F[7] + 0.8, fit(X + 200, X + 660, y8 + 340, y8 + 860, zmax=1.6)),
           (F[7] + 1.4, fit(X, X + W, y8, y8 + H + 140, zmax=1.3))]
    ev = [(0.05, "impacto-494833", -12, "abre na consulta de manhã"),
          (F[1] - 0.25, "transicao-561933", -16, "corta para a pasta fechando"),
          (F[1] + 0.5, "impacto-291095", -11, "o plano fica para a noite"),
          (F[2] - 0.25, "transicao-383769", -16, "o relógio do dia"),
          (F[3] + 1.6, "escrita-84424", -12, "anota o essencial", {"d": 0.9, "fade": 0.15}),
          (F[4] - 0.25, "transicao-561933", -17, "vira noite"),
          (F[4] + 1.0, "texto-515668", -15, "o que não foi anotado"),
          (F[5] + 1.0, "objeto-102967", -13, "monta o plano", {"d": 1.1, "fade": 0.2}),
          (F[5] + 2.2, "erro-126627", -19, "o jantar não chega"),
          (F[6] - 0.25, "transicao-376875", -16, "a luminária"),
          (F[7] + 0.9, "escrita-84424", -14, "circula o plano na consulta", {"d": 0.5, "fade": 0.1}),
          (F[7] + 1.5, "destaque-487898", -15, "o plano sai no mesmo dia")]
    return [m1, m2, m3, m4, m5, m6, pl, m7, m8, *mk], LN, tom, ev


# ============ 3. OBJETO EM CLOSE: Pão ============
def pao(F, fit, pal):
    falas = [("“pão todo dia de manhã”", -470, -760), ("“à noite, às vezes, pão de novo”", -60, -660), ("“o integral eu não gosto”", -470, -340),
             ("“sem pão eu fico com fome”", 0, -250), ("“café com leite e pão na chapa”", -300, -560)]
    he = {"tipo": "heroi", "x": 0, "y": -470, "tam": 200, "ico": "user", "t": "a paciente · 1 hora", "at": -1, "sai": F[1] + 0.4}
    fl = [R(t, x, y, F[0] + 0.5 + 0.38 * i, claro=True, sai=F[1] + 0.2) for i, (t, x, y) in enumerate(falas)]
    fi = {"tipo": "ficha", "x": -440, "y": 40, "w": 880, "ico": "clipboard-list", "t": "Anotação", "s": "da consulta", "at": F[1] + 0.1, "linhas": [
        {"l": "café", "v": "pão", "v2": "manter de manhã", "vira": F[5] + 0.9, "ac": True, "at": F[1] + 1.4},
        {"l": "noite", "v": "", "v2": "pão de novo, às vezes", "vira": F[5] + 1.2, "cls": "mut", "at": F[5] + 0.8},
        {"l": "não gosta", "v": "", "v2": "pão integral", "vira": F[5] + 1.5, "cls": "mut", "at": F[5] + 1.1}]}
    y0 = linha_y(fi, 0)
    cir = C(-440 + 30 + 168 - 30, y0 - 42, 150, 84, F[1] + 2.0, sai=F[5] + 0.5)
    cv = {"tipo": "conversa", "x": -420, "y": 760, "w": 840, "t": "A paciente", "at": F[3] + 0.1, "linhas": [
        {"de": "nutri", "txt": "Oi! Sobre o pão: era para cortar ou só trocar?", "at": F[3] + 0.5}]}
    ops = [R("{ico:scissors} cortar?", -260, y0 + 110, F[2] + 2.7, claro=True, sai=F[5] + 0.5), R("{ico:repeat} trocar?", 110, y0 + 110, F[2] + 3.4, claro=True, sai=F[5] + 0.5),
           R("{ico:clock} sem resposta, plano parado", -400, 1130, F[3] + 1.8, pisca=[[F[3] + 2.0, F[4]]])]
    LN = [{"pts": [[-170, y0 + 30], [-170, y0 + 108]], "at": F[2] + 2.5, "dur": 0.3, "ponto": False, "sai": F[5] + 0.5},
          {"pts": [[-170, y0 + 60], [180, y0 + 60], [180, y0 + 108]], "at": F[2] + 3.2, "dur": 0.4, "ponto": False, "sai": F[5] + 0.5}]
    tom = [(0, fit(-480, 480, -560, -380, zmax=1.4)), (F[0] + 0.4, fit(-480, 480, -780, -200, zmax=1.2)), (F[1] + 0.3, fit(-440, 440, 40, y0 + 60, zmax=1.6)), (F[1] + 1.6, fit(-330, 60, y0 - 60, y0 + 40, zmax=2.4)),
           (F[2] + 2.3, fit(-330, 560, y0 - 50, y0 + 200, zmax=1.9)), (F[3] + 0.3, fit(-420, 420, 760, 1200, zmax=1.7)),
           (F[4] + 0.1, fit(-470, 470, 40, 1200, zmax=1)), (F[5] + 0.3, fit(*caixa(fi), zmax=1.5))]
    ev = [(0.05, "impacto-494833", -12, "abre na paciente"),
          (F[0] + 0.5, "texto-411629", -16, "ela conta"),
          (F[1] + 0.3, "transicao-561933", -16, "mergulha na ficha"),
          (F[1] + 1.4, "escrita-84424", -12, "uma palavra só", {"d": 0.5, "fade": 0.12}),
          (F[2] + 2.7, "pop-197872", -16, "cortar?"), (F[2] + 3.4, "pop-197872", -17, "trocar?"),
          (F[3] + 0.5, "celular-37619", -14, "mensagem enviada"),
          (F[3] + 1.8, "erro-126627", -20, "sem resposta"),
          (F[5] + 0.9, "destaque-487898", -15, "a consulta inteira chega na ficha")]
    return [he, *fl, fi, cir, cv, *ops], LN, tom, ev


# ============ 3b. CLOSE v2: Pão (Diego 13/11 20h48, ref. DfnQwC2K6EA: scan, duas telas, foco, in/out, círculo, balança) ============
def pao2(F, fit, pal):
    co = {"tipo": "ficha", "x": -440, "y": -1200, "w": 880, "ico": "message-circle", "t": "Consulta", "s": "60 min de conversa", "at": -1, "linhas": [
        {"l": "min 03", "v": "café com leite e pão na chapa", "at": 0.15},
        {"l": "min 18", "v": "pão todo dia de manhã", "at": 0.35},
        {"l": "min 34", "v": "o integral eu não gosto", "at": 0.55},
        {"l": "min 47", "v": "à noite, às vezes, pão de novo", "at": 0.75},
        {"l": "min 58", "v": "sem pão eu fico com fome", "at": 0.95}]}
    c0, c1, c2, c3 = caixa(co)
    an = {"tipo": "ficha", "x": -440, "y": c3 + 140, "w": 880, "ico": "clipboard-list", "t": "Anotação", "s": "o que ficou", "at": F[1] - 0.1, "linhas": [
        {"l": "café", "v": "pão", "ac": True, "at": F[1] + 1.0}]}
    a0, a1, a2, a3 = caixa(an); ya = linha_y(an, 0)
    div = R("{ico:arrow-down} 60 min viram 1 palavra", -250, c3 + 40, F[1] + 0.4, claro=True, sai=F[2])
    fo1 = {"tipo": "foco", "x": -420, "y": round(ya - 50), "w": 840, "h": 100, "at": F[1] + 1.5, "sai": F[2] + 0.2}
    cir = C(-440 + 30 + 168 - 30, ya - 42, 150, 84, F[1] + 2.1, sai=F[5] + 0.4)
    ba = {"tipo": "balanca", "x": -300, "y": a3 + 160, "w": 600, "esq": "{ico:scissors} cortar", "dir": "{ico:repeat} trocar", "at": F[2] + 1.2, "esqAt": F[2] + 2.0, "dirAt": F[2] + 2.8,
          "incl": [{"t": 0, "a": 0}, {"t": F[2] + 2.3, "a": -11, "dur": 0.7}, {"t": F[2] + 3.1, "a": 11, "dur": 0.7},
                   {"t": F[2] + 3.9, "a": -6, "dur": 0.6}, {"t": F[2] + 4.5, "a": 4, "dur": 0.6}, {"t": F[3] - 0.1, "a": 0, "dur": 0.5}]}
    b0, b3 = ba["y"], ba["y"] + 720
    q = R("{ico:circle-help} qual dos dois?", -210, b3 - 60, F[2] + 4.2, sai=F[3] + 0.3)
    cv = {"tipo": "conversa", "x": -420, "y": b3 + 140, "w": 840, "t": "A paciente", "at": F[3] + 0.1, "linhas": [
        {"de": "nutri", "txt": "Oi, sobre o pão: era para cortar ou só trocar?", "at": F[3] + 0.4}]}
    v0, v1, v2, v3 = caixa(cv)
    pl = {"tipo": "plano", "x": -380, "y": v3 + 120, "w": 760, "ico": "clipboard-pen", "t": "Plano alimentar", "s": "esperando resposta", "at": F[3] + 1.0, "linhas": [
        {"ico": "coffee", "nome": "Café da manhã", "itens": "?", "itens2": "pão na chapa, sem integral", "vira": F[5] + 1.6, "ac": True, "at": F[3] + 1.3, "pisca": [[F[3] + 1.6, F[5] + 1.5]]},
        {"ico": "moon", "nome": "Jantar", "itens": "", "itens2": "às vezes pão, sem fome", "vira": F[5] + 2.0, "at": F[5] + 1.8}]}
    p0, p1, p2, p3 = caixa(pl); yp = linha_y(pl, 0)
    ss = R("{ico:clock} sem resposta", 60, v3 - 20, F[3] + 1.8, claro=True, sai=F[5])
    fo2 = {"tipo": "foco", "x": -400, "y": round(yp - 50), "w": 800, "h": 100, "at": F[3] + 2.2, "sai": F[4] + 0.1}
    sc = {"tipo": "scan", "x": c0, "y": c2, "w": c1 - c0, "h": c3 - c2, "at": F[0] + 0.9, "dur": 1.6}
    LN = [{"pts": [[440, linha_y(co, k)], [490 + 30 * j, linha_y(co, k)], [490 + 30 * j, linha_y(pl, d)], [382, linha_y(pl, d)]], "at": F[5] + 0.15 + 0.2 * j, "dur": 1.1,
           "cor": "acento", "ponto": False} for j, (k, d) in enumerate([(0, 0), (1, 0), (2, 0), (3, 1), (4, 1)])]
    tom = [(0, fit(-440, 440, c2, c2 + 380, zmax=1.5)), (F[0] + 0.8, fit(-440, 440, c2, c3, zmax=1.3)),
           (F[1] - 0.1, fit(-440, 440, c2 + 120, a3, zmax=1)), (F[1] + 1.4, fit(-440, 440, ya - 90, ya + 90, zmax=1.6)),
           (F[1] + 2.0, fit(-440, 200, ya - 70, ya + 60, zmax=1.9)),
           (F[2] + 1.0, fit(-470, 470, b0 - 40, b3, zmax=1.3)), (F[3] + 0.2, fit(-420, 420, v2, v3 + 80, zmax=1.6)),
           (F[3] + 1.1, fit(-420, 420, v2, p3, zmax=1.4)),
           (F[4] + 0.1, fit(-440, 440, a2, b3, zmax=1)), (F[5] - 0.1, fit(-440, 620, c2, c3, zmax=1.1)), (F[5] + 1.0, fit(-400, 620, p2, p3, zmax=1.4))]
    ev = [(0.05, "impacto-494833", -12, "abre na consulta de uma hora"),
          (F[0] + 0.9, "riser-415195", -16, "scan da conversa inteira", {"d": 1.6, "fade": 0.2}),
          (F[1] - 0.1, "transicao-561933", -16, "divide: conversa em cima, anotação embaixo"),
          (F[1] + 1.0, "escrita-84424", -12, "uma palavra só", {"d": 0.5, "fade": 0.12}),
          (F[2] + 1.2, "transicao-383769", -16, "entra a balança"),
          (F[2] + 2.3, "objeto-91925", -14, "pesa: cortar"), (F[2] + 3.1, "objeto-91925", -15, "pesa: trocar"),
          (F[3] + 0.4, "celular-37619", -14, "mensagem enviada"),
          (F[3] + 1.8, "erro-126627", -20, "sem resposta"),
          (F[4] + 0.1, "transicao-376875", -15, "volta para o pão e a balança"),
          (F[5] + 0.2, "riser-327342", -16, "a consulta desce até o plano", {"d": 1.0, "fade": 0.15}),
          (F[5] + 1.6, "destaque-487898", -15, "o plano sai do jeito dela")]
    return [co, sc, div, an, ba, q, cv, ss, pl, fo1, cir, fo2], LN, tom, ev


# ============ 4. LINHA DO TEMPO: Plano ============
def plano(F, fit, pal):
    dias = [{"t": "seg", "ico": "stethoscope"}, {"t": "ter", "ico": "copy"}, {"t": "qua", "ico": "repeat"}, {"t": "qui", "ico": "scale"}, {"t": "sex", "ico": "send"}]
    se = {"tipo": "semana", "x": -480, "y": -700, "w": 960, "dias": dias, "cont": "dias para o plano sair", "at": -1,
          "barra": [{"t": 0, "p": 0}, {"t": F[0] + 0.5, "p": 4, "dur": 2.3}, {"t": F[5] + 0.3, "p": 0, "dur": 1.1}, {"t": F[5] + 1.7, "p": 1.2, "dur": 2.2}]}
    xs = lambda k: -480 + 50 + 860 * k / 4
    mk = [R("{ico:send} plano enviado", xs(4) - 190, -310, F[0] + 2.9, claro=True),
          R("{ico:undo-2} voltou no mesmo dia", xs(4) - 380, -230, F[1] + 0.3, pisca=[[F[1] + 0.5, F[2]]])]
    pl = {"tipo": "plano", "x": -440, "y": 120, "w": 880, "ico": "copy", "t": "Plano alimentar", "s": "modelo de outra paciente", "at": F[2] + 0.1, "linhas": [
        {"ico": "coffee", "nome": "Café da manhã", "itens": "pão, ovo, fruta", "at": F[2] + 0.4, "ac": True, "pisca": [[F[3] + 2.0, F[4]]], "risca": F[7] + 1.0},
        {"ico": "utensils", "nome": "Almoço", "itens": "frango 120 g, arroz", "itens2": "frango 150 g, arroz", "vira": F[2] + 2.3, "at": F[2] + 0.6},
        {"ico": "apple", "nome": "Lanche", "itens": "iogurte 170 g", "itens2": "iogurte 200 g", "vira": F[2] + 2.6, "at": F[2] + 0.8}]}
    yc = linha_y(pl, 0)
    mk.append(R("{ico:coffee} ela não toma café da manhã", -440, pl["y"] - 110, F[3] + 2.0, pisca=[[F[3] + 2.2, F[4]]]))
    cv = {"tipo": "conversa", "x": -420, "y": caixa(pl)[3] + 160, "w": 840, "t": "A paciente", "at": F[4] + 0.1, "linhas": [
        {"de": "nutri", "txt": "Seu plano está pronto", "at": F[4] + 0.2}, {"de": "ela", "txt": "isso não é pra mim", "at": F[4] + 0.7}]}
    tom = [(0, fit(-480, 480, -720, -140, zmax=1)), (F[1] + 0.1, fit(-480, 480, -720, -140, zmax=1)), (F[2] + 0.2, fit(*caixa(pl), zmax=1.2)),
           (F[3] + 1.6, fit(-440, 440, pl["y"] - 130, yc + 80, zmax=1.4)), (F[4] + 0.2, fit(*caixa(cv), zmax=1.4)),
           (F[5] + 0.1, fit(-480, 480, -720, -140, zmax=1)), (F[6] + 0.1, fit(-480, 480, -720, caixa(cv)[3], zmax=1)), (F[7] + 0.3, fit(*caixa(pl), zmax=1.2))]
    ev = [(0.05, "impacto-494833", -12, "abre no contador"),
          (F[0] + 0.5, "riser-415195", -17, "os dias correm", {"d": 2.3, "fade": 0.2}),
          (F[0] + 2.9, "celular-37619", -15, "plano enviado"),
          (F[1] + 0.3, "impacto-291095", -10, "voltou"),
          (F[2] + 0.4, "objeto-336933", -13, "abre o modelo de outra paciente"),
          (F[2] + 2.3, "texto-411630", -16, "refaz a quantidade"),
          (F[3] + 2.0, "texto-515668", -15, "o café que ela não toma"),
          (F[4] + 0.7, "celular-96623", -12, "chega a mensagem dela"),
          (F[5] + 0.3, "transicao-454860", -13, "os dias voltam para segunda"),
          (F[7] + 1.0, "escrita-84424", -15, "risca o café da manhã", {"d": 0.5, "fade": 0.1})]
    return [se, *mk, pl, cv], [], tom, ev


# ============ 6. FOTO REAL ANOTADA: Retorno ============
def retorno(F, fit, pal):
    P = AC + "foto/pexels/"
    f1 = M(P + "6172482.jpg", -450, -560, 900, 640, -1, kb=[1.02, 1.1])
    f2 = M(P + "14909542.jpg", -450, 280, 900, 640, F[1] + 0.1, kb=[1.03, 1.12])
    f3 = M(P + "8518990.jpg", -450, 1120, 900, 640, F[2] + 0.1, kb=[1.0, 1.06])
    cx, cyy = -450 + 560, 1120 + 430                                    # canto da ficha na foto
    pl = {"tipo": "plano", "x": -420, "y": 2000, "w": 840, "ico": "clipboard-pen", "t": "Plano alimentar", "s": "da primeira consulta", "at": F[3] + 1.9, "linhas": [
        {"ico": "coffee", "nome": "Café da manhã", "itens": "pão, ovo, fruta", "at": F[3] + 2.0},
        {"ico": "moon", "nome": "Jantar", "itens": sub("às 19h", F[3] + 3.2), "itens2": "às 22h, leve", "vira": F[6] + 1.2, "ac": True, "at": F[3] + 2.2}]}
    yj = linha_y(pl, 1)
    fr = {"tipo": "frase", "x": -440, "y": 2560, "w": 900, "at": F[4], "linhas": [
        {"ws": [{"w": "14", "tam": "g", "at": F[4] + 0.3}, {"w": "dias", "tam": "x", "at": F[4] + 0.55}]},
        {"ws": [{"w": "num", "at": F[4] + 0.9}, {"w": "plano", "at": F[4] + 1.05}, {"w": "que", "at": F[4] + 1.2}, {"w": "não", "at": F[4] + 1.35},
                {"w": "era", "at": F[4] + 1.5}, {"w": "dela.", "at": F[4] + 1.7}]}]}
    mk = [C(-140, -330, 300, 200, F[0] + 0.7), R("semana 2 · travou", -60, -110, F[0] + 1.2),
          R("{ico:clock} janta às 22h", -400, 360, F[1] + 2.0), R("{ico:briefcase} trabalha até as 21h", -400, 450, F[1] + 2.8, claro=True),
          R("{ico:notebook-pen} primeira consulta", -400, 1160, F[2] + 0.5, claro=True),
          C(cx, cyy, 250, 130, F[3] + 0.7), R("janta tarde", cx - 40, cyy + 150, F[3] + 1.2)]
    LN = [{"pts": [[cx + 125, cyy + 230], [cx + 125, 1900], [480, 1900], [480, yj], [422, yj]], "at": F[3] + 2.6, "dur": 0.9, "ate": 0.4,
           "completa": F[6] + 0.3, "cor": "acento", "icone": "moon"}]
    fm = lambda o: fit(o["x"], o["x"] + o["w"], o["y"], o["y"] + o["h"])
    tom = [(0, fm(f1)), (F[1] + 0.2, fm(f2)), (F[2] + 0.2, fm(f3)), (F[3] + 0.3, fit(cx - 60, cx + 300, cyy - 40, cyy + 220, zmax=2.2)),
           (F[3] + 1.9, fit(-440, 520, cyy - 60, caixa(pl)[3], zmax=1)), (F[4] + 0.1, fit(-440, 460, 2560, 2900, zmax=1.1)),
           (F[5] + 0.1, fit(-470, 470, -560, 2900, zmax=1)), (F[6] + 0.2, fit(-440, 520, cyy - 60, caixa(pl)[3], zmax=1))]
    ev = [(0.05, "impacto-494833", -12, "abre na agenda"),
          (F[0] + 0.7, "escrita-84424", -14, "circula a semana 2", {"d": 0.6, "fade": 0.12}),
          (F[0] + 1.2, "impacto-291095", -11, "travou"),
          (F[1] + 2.0, "pop-197872", -16, "janta às 22h"),
          (F[2] + 0.2, "objeto-336933", -14, "volta à ficha da primeira consulta"),
          (F[3] + 0.7, "escrita-189086", -14, "circula a nota no canto", {"d": 0.7, "fade": 0.12}),
          (F[3] + 3.3, "erro-126627", -19, "jantar cedo: não chega"),
          (F[4] + 0.3, "impacto-302682", -12, "14 dias"),
          (F[6] + 0.4, "destaque-487898", -15, "o que ela conta chega ao plano")]
    return [f1, f2, f3, pl, fr, *mk], LN, tom, ev


# ============ 5. TIPOGRAFIA GRANDE: Troca ============
TROCA = (["Trocar um alimento no plano parece simples.", "Só que a nutri troca o arroz, e a conta muda.",
          "Refaz a quantidade, confere a proteína, confere de novo.", "Uma troca só, e o plano inteiro mexeu.",
          "Você também passa por isso?", "A gente quer que trocar seja só trocar.", "Poucas nutris vão testar primeiro.", "Comenta TROCA e a gente te chama."],
         ["#Trocar um alimento | no plano | parece *simples.", "Só que a nutri | troca o #arroz, | e a *conta | muda.",
          "#Refaz a quantidade, | #confere a proteína, | *confere | de novo.", "Uma #troca só, | e o plano *inteiro | mexeu.",
          "Você também | passa por *isso?", "A gente quer | que #trocar | seja só *trocar.", "Poucas nutris | vão #testar #primeiro.", "Comenta TROCA e a gente te chama."],
         "TROCA")


def troca(F, fit, pal):
    leg = legenda(TROCA[0], TROCA[1], pal)
    blocos, cur = [], None
    marcas = set(F)
    for w in leg:
        nova_frase = w["t"] in marcas
        if nova_frase: cur = {"linhas": []}; blocos.append(cur)
        if w.get("tela") or nova_frase: cur["linhas"].append({"ws": []})
        cur["linhas"][-1]["ws"].append({"w": w["w"], "tam": w["tam"], "at": w["t"]})
    blocos = blocos[:7]                                                   # a última frase é o fecho digitado
    R_, LN, tom, y = [], [], [], -600
    ICOS = {0: ("arrow-left-right", None), 1: ("wheat", "carrot"), 2: ("scale", None), 3: ("clipboard-list", None), 5: ("arrow-left-right", "check")}
    for i, bl in enumerate(blocos):
        x = -460 if i % 2 == 0 else -400
        h = sum(180 if any(w["tam"] != "p" for w in ln["ws"]) else 80 for ln in bl["linhas"])
        R_.append({"tipo": "frase", "x": x, "y": y, "w": 940, "at": F[i] - 0.1, "sai": (F[i + 1] + 0.6) if i + 1 < len(F) else None, "linhas": bl["linhas"]})
        top = y
        if i in ICOS:
            ic, tr = ICOS[i]; hy = y + h + 170
            R_.append({"tipo": "heroi", "x": 0, "y": hy, "tam": 220, "ico": ic, "at": F[i] + 0.6, **({"troca": {"ico": tr, "t": bl["linhas"][1]["ws"][-1]["at"] + 0.1}} if tr else {}),
                       "ativo": [[F[i] + 0.6, F[i + 1]]], "sai": F[i + 1] + 0.3})
            h += 420
        tom.append((F[i] - 0.25 if i else 0, fit(-470, 480, top - 20, top + h, zmax=1.05)))
        y += h + 260
    for o in R_:
        if o.get("sai") is None: o.pop("sai", None)
    ev = [(0.05, "impacto-494833", -12, "abre na frase"),
          (F[1] + 1.2, "transicao-561933", -16, "o arroz vira outra coisa"),
          (F[1] + 2.2, "erro-126627", -19, "a conta muda"),
          (F[2] + 0.1, "texto-411629", -17, "refaz"), (F[2] + 1.0, "texto-411630", -17, "confere"),
          (F[2] + 2.0, "pop-197872", -17, "confere de novo"),
          (F[3] + 1.3, "impacto-291095", -10, "o plano inteiro mexeu"),
          (F[4] + 0.05, "impacto-302682", -12, "a pergunta"),
          (F[5] + 1.2, "destaque-487898", -15, "trocar é só trocar")]
    for w in leg:
        if w["tam"] == "x" and all(abs(e[0] - w["t"]) > 0.4 for e in ev): ev.append((w["t"] - 0.02, "camera-569825", -15, f'palavra de impacto "{w["w"].strip(".,?")}"'))
    return R_, LN, tom, ev


# ============ 4. LINHA DO TEMPO (v2, Diego 13/11 20h42): a semana montada no começo e a história contada dia a dia ============
# Gancho: a barra corre de segunda a sexta, aparece "isso não é pra mim" e a barra volta para segunda (0-1,6 s, sem voz).
# Depois a linha encolhe para a base da tela e fica lá o vídeo todo; a câmera visita o dia que a voz diz; o ponto da barra acompanha.
TL = (["Segunda: a paciente conta que não toma café da manhã.", "Terça: a nutri parte do modelo de outra paciente.",
       "Quarta: refaz as quantidades.", "Quinta: confere tudo de novo.", "Sexta: o plano sai, com café da manhã.",
       'E volta no mesmo dia: "isso não é pra mim".', "Segunda de novo.", "Você também passa por isso?",
       "A gente quer que o plano saia do jeito de cada paciente.", "Poucas nutris vão testar primeiro.", "Comenta PLANO e a gente te chama."],
      ["#Segunda: | a paciente conta | que *não *toma | café da manhã.", "#Terça: | a nutri parte do #modelo | de outra paciente.",
       "#Quarta: | refaz as *quantidades.", "#Quinta: | confere tudo | de *novo.", "#Sexta: | o plano sai, | com *café da manhã.",
       'E volta no mesmo dia: | *"isso não é pra *mim".', "#Segunda de *novo.", "Você também passa por *isso?",
       "A gente quer que o #plano | saia do *jeito | de cada #paciente.", "Poucas nutris vão #testar #primeiro.", "Comenta *PLANO e a gente te chama."],
      "PLANO")
GAP = 1150


def linha_tempo(F, fit, pal):
    dias = [{"t": "seg", "ico": "stethoscope"}, {"t": "ter", "ico": "copy"}, {"t": "qua", "ico": "calculator"}, {"t": "qui", "ico": "scale"}, {"t": "sex", "ico": "send"}]
    encolhe = F[0] + 0.5
    se = {"tipo": "semana", "fixo": True, "x": 60, "y": 700, "w": 960, "dias": dias, "cont": "dias até o plano sair", "at": -1, "contSai": encolhe,
          "mov": [{"t": encolhe, "y": 560, "s": 0.62, "dur": 0.7}],
          "barra": [{"t": 0, "p": 0}, {"t": 0.1, "p": 4, "dur": 0.8}, {"t": 1.2, "p": 0, "dur": 0.45},
                    {"t": F[1] - 0.15, "p": 1}, {"t": F[2] - 0.15, "p": 2}, {"t": F[3] - 0.15, "p": 3}, {"t": F[4] - 0.15, "p": 4},
                    {"t": F[6] - 0.1, "p": 0, "dur": 1.0}, {"t": F[8] + 0.2, "p": 0.05, "dur": 0.2}]}
    gancho = [R('“isso não é pra mim”', 470, 1090, 0.85, fixo=True, sai=1.35)]
    X = lambda k: k * GAP
    # segunda: a consulta
    he = {"tipo": "heroi", "x": X(0), "y": -170, "tam": 190, "ico": "user", "t": "a paciente", "at": F[0] + 0.3,
          "ativo": [[F[0] + 0.3, F[0] + 2.5], [F[3 - 0] + 99, 0]]}
    fala = R("{ico:coffee} não toma café da manhã", X(0) - 330, 130, F[0] + 1.5)
    # terça: o modelo de outra paciente
    pl = {"tipo": "plano", "x": X(1) - 380, "y": -300, "w": 760, "ico": "copy", "t": "Plano alimentar", "s": "modelo de outra paciente", "at": F[1] - 0.45, "linhas": [
        {"ico": "coffee", "nome": "Café da manhã", "itens": "pão, ovo, fruta", "ac": True, "at": F[1] - 0.1, "pisca": [[F[4] + 99, 0]], "risca": F[8] + 1.4},
        {"ico": "utensils", "nome": "Almoço", "itens": "frango 120 g, arroz", "itens2": "frango 150 g, arroz", "vira": F[2] + 0.7, "at": F[1] + 0.2},
        {"ico": "apple", "nome": "Lanche", "itens": "iogurte 170 g", "itens2": "iogurte 200 g", "vira": F[2] + 1.0, "at": F[1] + 0.5}]}
    # quarta: refaz
    qua = [{"tipo": "heroi", "x": X(2), "y": -170, "tam": 190, "ico": "calculator", "at": F[2] - 0.45, "ativo": [[F[2] + 0.2, F[3]]]},
           R("frango 120 g {ico:arrow-right} 150 g", X(2) - 300, 80, F[2] + 0.3, claro=True), R("iogurte 170 g {ico:arrow-right} 200 g", X(2) - 300, 175, F[2] + 0.9, claro=True)]
    # quinta: confere de novo
    qui = [{"tipo": "heroi", "x": X(3), "y": -170, "tam": 190, "ico": "scale", "at": F[3] - 0.45, "ativo": [[F[3] + 0.2, F[4]]]},
           R("{ico:check} proteína", X(3) - 330, 80, F[3] + 0.3, claro=True), R("{ico:check} calorias", X(3) + 20, 80, F[3] + 0.75, claro=True),
           R("{ico:repeat} de novo", X(3) - 140, 175, F[3] + 1.1)]
    # sexta: sai e volta
    sex = [R("{ico:send} plano enviado, com {ico:coffee} café da manhã", X(4) - 420, -330, F[4] - 0.3, claro=True)]
    cv = {"tipo": "conversa", "x": X(4) - 400, "y": -190, "w": 800, "t": "A paciente", "at": F[4] + 0.3, "linhas": [
        {"de": "nutri", "txt": "Seu plano está pronto", "at": F[4] + 0.6}, {"de": "ela", "txt": "isso não é pra mim", "at": F[5] + 1.0}]}
    yc = linha_y(pl, 0)
    LN = [{"pts": [[X(0) + 30, 210], [X(0) + 30, 260], [X(1) - 460, 260], [X(1) - 460, yc], [X(1) - 382, yc]], "at": F[8] + 0.2, "dur": 1.0, "cor": "acento", "icone": "coffee"}]
    cena = lambda k, y0=-360, y1=260, z=1.25: fit(X(k) - 440, X(k) + 440, y0, y1, zmax=z)
    tom = [(0, cena(0)), (F[1] - 0.2, fit(X(1) - 400, X(1) + 400, -320, caixa(pl)[3], zmax=1.2)), (F[2] - 0.2, cena(2)), (F[3] - 0.2, cena(3)),
           (F[4] - 0.2, fit(X(4) - 440, X(4) + 440, -360, caixa(cv)[3], zmax=1.2)),
           (F[6] - 0.1, fit(X(0) - 440, X(4) + 440, -380, 360, zmax=1)), (F[6] + 1.0, cena(0)),
           (F[8] - 0.1, fit(X(0) - 380, X(1) + 400, -320, 300, zmax=1))]
    ev = [(0.1, "riser-327342", -15, "a semana corre de segunda a sexta", {"d": 0.8, "fade": 0.1}),
          (0.85, "celular-96623", -13, "isso não é pra mim"),
          (1.2, "transicao-454860", -14, "volta para segunda"),
          (F[0] + 1.5, "texto-411629", -16, "o que ela conta na consulta"),
          (F[1] + 0.25, "objeto-336933", -13, "abre o modelo de outra paciente"),
          (F[2] + 0.6, "texto-411630", -16, "refaz as quantidades"),
          (F[3] + 0.5, "pop-197872", -17, "confere"),
          (F[4] - 0.3, "celular-37619", -15, "plano enviado"),
          (F[5] + 1.0, "impacto-291095", -10, "isso não é pra mim"),
          (F[6] - 0.1, "transicao-376875", -14, "a semana volta para segunda"),
          (F[8] + 0.3, "destaque-487898", -15, "o que ela contou chega ao plano"),
          (F[8] + 1.4, "escrita-84424", -15, "risca o café da manhã", {"d": 0.5, "fade": 0.1})]
    return [se, *gancho, he, fala, pl, *qua, *qui, *sex, cv], LN, tom, ev


if __name__ == "__main__":
    qual = [a for a in sys.argv[1:] if not a.startswith("--")] or ["todos"]
    feitos = {"rotina": rotina, "pao": pao, "pao2": pao2, "rotina2": rotina2, "plano": plano, "retorno": retorno}
    for n in (["rotina", "pao", "plano", "retorno", "troca", "tempo"] if qual[0] == "todos" else qual):
        if n == "troca": montar("troca", *TROCA, troca, cin=False)
        elif n == "tempo": montar("tempo", *TL, linha_tempo, ini=1.6, janela_=(980, 700, 1260))
        else:
            fr, tl, pw, _ = VIDEOS[n.rstrip("2")]; montar(n, fr, tl, pw, feitos[n], janela_=(1100, 660, 1600) if n == "rotina2" else None)
