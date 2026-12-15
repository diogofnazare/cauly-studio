#!/usr/bin/env python3
"""Série "dores" no modelo do Em pedaços (13/11/2026): o mesmo padrão de edição, com objetos do consultório no lugar de pastas.

Padrão (docs/padrao-uau.md, "Modelo Em pedaços"):
  - a paciente no alto (herói); embaixo, os objetos que a nutri usa de verdade: agenda, ficha, conversa, plano alimentar;
  - linhas ligam cada informação ao lugar exato do plano; a que não chega para no meio, tracejada;
  - câmera vai de objeto em objeto, um por frase; "Você também passa por isso?" abre para outras pacientes;
  - no fecho as linhas que pararam se completam; véu, CTA digitado, logo;
  - legenda cinética no alto; sons só para acontecimentos (cada um com `por`).

Uso: python engine/tools/geradores/briefs_serie.py [rotina|pao|plano|retorno|todos] [--claro]
Gera briefs/pilotos/serie-<nome>[-claro].json. Sem voz ainda: tempos estimados (0,31 s por palavra)."""
import json, sys
from pathlib import Path

CY = 1060; TOPO, BASE = 700, 1460; HY = -640; AT = -330
X0, W, GAP = -320, 640, 130          # uma coluna só (13/11, v2): cada objeto ou par vizinho enche a tela, texto legível


# ---------- medidas estimadas dos objetos (o template mede igual: cabeçalho + linhas) ----------
def _linhas_txt(txt, larg, px):
    import re
    n = len(re.sub(r"<[^>]+>|\{ico:[^}]+\}", "", str(txt)))
    return max(1, -(-n * px * 0.52 // larg))


def alturas(o):
    """altura de cada linha do objeto e o deslocamento do topo da primeira"""
    w = o.get("w", W); hs = []
    if o["tipo"] == "conversa":
        top = 96 + 22
        for r in o["linhas"]:
            hs.append((66 if r.get("audio") else 32 + 36.4 * _linhas_txt(r.get("txt", ""), w * .82 - 44, 28)) + 14)
        return top, hs, 26
    top = 26 + 58 + 14
    for r in o["linhas"]:
        if o["tipo"] == "ficha": hs.append(29.5 + 37.5 * _linhas_txt(r.get("v", ""), w - 60 - 168, 30))
        elif o["tipo"] == "plano": hs.append(29.5 + 35 + 4 + 30 * _linhas_txt(r.get("itens", "") or "x", w - 60 - 64, 24))
        else: hs.append(10 + 34 + 33)
    return top, hs, 22


def caixa(o):
    top, hs, pb = alturas(o)
    return o["x"], o["x"] + o.get("w", W), o["y"], o["y"] + top + sum(hs) + pb


def linha_y(o, k):
    top, hs, _ = alturas(o)
    return o["y"] + top + sum(hs[:k]) + hs[k] / 2


def fit(x0, x1, y0, y1, zmax=1.35, m=30):
    x0 -= m; x1 += m; y0 -= m; y1 += m
    z = min(920 / (x1 - x0), (BASE - TOPO) / (y1 - y0), zmax)
    return {"x": round((x0 + x1) / 2), "y": round((y0 + y1) / 2 - ((TOPO + BASE) / 2 - CY) / z), "z": round(z, 3)}


def junta(*objs):
    bs = [caixa(o) if isinstance(o, dict) and "tipo" in o and o["tipo"] != "heroi" else o for o in objs]
    return fit(min(b[0] for b in bs), max(b[1] for b in bs), min(b[2] for b in bs), max(b[3] for b in bs))


HEROI_BOX = (-200, 200, HY - 120, HY + 190)


# ---------- legenda e tempos ----------
def tempos(frases):
    out, t = [], 0.25
    for f in frases:
        for w in f.split(): out.append({"w": w, "t": round(t, 2)}); t += 0.31
        t += 0.35
    return out


def legenda(frases, telas, pal):
    leg, k = [], 0
    for f, tl in zip(frases, telas):
        toks = tl.split(); quebra = True
        assert [x.lstrip("#*") for x in toks if x != "|"] == f.split(), (f, tl)
        for x in toks:
            if x == "|": quebra = True; continue
            item = {"t": pal[k]["t"], "w": x.lstrip("#*"), "tam": "x" if x[0] == "*" else ("g" if x[0] == "#" else "p")}
            if quebra: item["tela"] = True; quebra = False
            leg.append(item); k += 1
    return leg


def montar(nome, frases, telas, palavra, cena):
    """cena(F) devolve rede, linhas, tomadas [(t, enquadramento)], sons [(t, f, g, por, extra)] e o índice da frase 'Você também...'"""
    pal = tempos(frases)
    ini, k = [], 0
    for f in frases: ini.append(pal[k]["t"]); k += len(f.split())
    F = ini
    leg = legenda(frases, telas, pal)
    cta = F[-1] - 0.9
    rede, LN, tomadas, eventos, iq, icone = cena(F)
    # outras pacientes: mesmo herói em miniatura com o objeto do vídeo, na frase "Você também passa por isso?"
    G = []; a0 = F[iq] + 0.25; sai = F[iq + 1] + 0.1
    for j, (gx, gy) in enumerate([(-1350, -700), (1350, -700), (-1350, 900), (1350, 900), (-1350, 2500), (1350, 2500)]):
        a = a0 + 0.09 * j
        G.append({"tipo": "heroi", "x": gx, "y": gy - 260, "tam": 520, "ico": "user", "at": a, "sai": sai})
        G.append({"tipo": "heroi", "x": gx, "y": gy + 330, "tam": 420, "ico": icone, "at": a + 0.15, "sai": sai})
        LN.append({"pts": [[gx, gy + 10], [gx, gy + 120]], "at": a + 0.1, "dur": 0.4, "ate": 0.5, "sai": sai, "esp": 8})
    LONGE = fit(-1700, 1700, -1150, 2900)
    volta = [] if any(t > F[iq] + 1.0 for t, _ in tomadas) else [(F[iq + 1] + 0.6, None)]
    tomadas = sorted(tomadas + [(F[iq] + 1.0, LONGE)] + volta, key=lambda x: x[0])
    OV = junta(*[o for o in rede if o["tipo"] != "heroi"], HEROI_BOX)
    cam, k_ = [], lambda t, o, **kw: {"t": round(t, 3), **o, **kw}
    tomadas = [(t, b or OV) for t, b in tomadas]
    for i, (t, b) in enumerate(tomadas):
        cam.append(k_(t, b))
        nxt = tomadas[i + 1][0] - 0.55 if i + 1 < len(tomadas) else cta
        if nxt > t + 0.1: cam.append(k_(nxt, b, z=round(b["z"] * 1.04, 3), curva="out"))
    dur = round(max(pal[-1]["t"] + 3.2, cta + 3.6), 2)
    b = {"dur": dur, "poster": F[1] + 1, "tema": "claro" if "--claro" in sys.argv else "escuro", "cy": CY,
         "legendaEstilo": "cinetica", "raio": 40, "veu": 0.95, "appsCor": True, "pulsos": "acento",
         "camera": cam, "cartoes": [], "rede": rede + G, "linhas": LN, "legenda": leg, "cta": {"at": cta, "palavra": palavra}}
    S = []
    def som(t, f, g, por, **kw): S.append({"t": round(t, 3), "f": f, "g": g, "fade": kw.pop("fade", 0.08), **kw, "por": por})
    som(0.0, "ambiente-59350", -33, "fundo de consultório, contínuo e baixo", d=dur, fade=1.5)
    som(0.05, "impacto-494833", -12, "abre na paciente")
    for ev in eventos: som(*ev[:4], **(ev[4] if len(ev) > 4 else {}))
    som(F[iq] - 2.6, "riser-414575", -16, "sobe até a câmera se afastar", d=2.65, fade=0.1)
    som(F[iq] + 0.05, "impacto-302682", -11, "outras pacientes")
    som(F[iq + 1] + 0.05, "transicao-454860", -15, "volta à paciente")
    for w in leg:
        if w["tam"] == "x" and w["t"] < cta and all(abs(x["t"] - w["t"]) > 0.4 for x in S[1:]):
            som(w["t"] - 0.02, "camera-569825", -15, 'legenda: palavra de impacto "' + w["w"].strip('.,?"') + '"')
    som(cta - 0.05, "transicao-487667", -15, "véu do fecho")
    som(cta + 0.9, "digitacao-101683", -8, "digita " + palavra, d=0.75, fade=0.1)
    som(cta + 0.9 + 0.09 * len(palavra) + 0.15, "computador-290204", -12, "publicar")
    som(cta + 1.6, "camera-390310", -12, "logo")
    b["sons"] = sorted(S, key=lambda s: s["t"])
    out = Path(f"briefs/pilotos/serie-{nome}" + ("-claro" if "--claro" in sys.argv else "") + ".json")
    out.write_text(json.dumps(b, ensure_ascii=False, indent=1))
    print("✓", out, "dur", dur, "sons", len(S))


def heroi(F, ativo):
    return {"tipo": "heroi", "x": 0, "y": HY, "tam": 200, "ico": "user", "t": "a paciente", "at": -1, "ativo": ativo}


def desce(o, x, at, **kw):
    """linha do herói até o topo do objeto"""
    return {"pts": [[0, HY + 165], [0, -440]] + ([[x, -440]] if x else []) + [[x, o["y"] - 2]], "at": at, "dur": 0.6, **kw}


def sub(txt, t): return f"<span class='sub2' data-at='{round(t, 2)}'>{txt}<i></i></span>"



def meio(o1, o2, a=300, b=330):
    """enquadra a passagem entre dois objetos vizinhos: o fim do de cima e o começo do de baixo"""
    return fit(X0 - 90, X0 + W + 90, caixa(o1)[3] - a, o2["y"] + b)


def pilha(objs, y=AT):
    for o in objs:
        o.setdefault("x", X0); o.setdefault("w", W); o["y"] = y; y = caixa(o)[3] + GAP
    return objs


def ly(o, k): return o["y"] + 52 if k is None else linha_y(o, k)


def trilho(o1, k1, o2, k2, lado, rx=380, **kw):
    """linha pela lateral: sai da linha k1 de o1, corre no trilho e entra na linha k2 de o2 (k None = cabeçalho)"""
    ex = (W / 2 + 2) * lado; y1, y2 = ly(o1, k1), ly(o2, k2)
    return {"pts": [[ex, y1], [rx * lado, y1], [rx * lado, y2], [ex, y2]], "dur": 0.8, **kw}


def desce1(o, at): return {"pts": [[0, HY + 165], [0, o["y"] - 2]], "at": at, "dur": 0.5}


# =====================================================================================================
def rotina(F):
    ag = {"tipo": "agenda", "ico": "calendar-days", "t": "Hoje", "s": "agenda da nutri", "at": F[0] + 0.4, "linhas": [
        {"ico": "sun", "txt": "08:00 · a paciente", "ac": True, "at": F[0] + 1.0},
        *[{"ico": "user", "txt": f"{h} · {c}", "at": F[2] + 0.25 + 0.16 * i} for i, (h, c) in
          enumerate([("09:30", "consulta"), ("11:00", "retorno"), ("14:00", "consulta"), ("16:30", "retorno")])],
        {"ico": "moon", "txt": "21:00 · plano da paciente", "cls": "noite", "at": F[1] + 0.7, "risca": F[7] + 1.2}]}
    fi = {"tipo": "ficha", "ico": "clipboard-list", "t": "Ficha", "s": "anotada entre consultas", "at": F[3] + 0.5, "linhas": [
        {"l": "queixa", "v": "cansaço à tarde", "at": F[3] + 1.4},
        {"l": "objetivo", "v": sub("emagrecer", F[3] + 3.0), "ac": True, "at": F[3] + 1.8},
        {"l": "jantar", "v": "—", "v2": "janta às 22h", "vira": F[7] + 0.9, "cls": "mut", "at": F[4] + 0.7, "pisca": [[F[4] + 0.8, F[5] + 0.3]]},
        {"l": "treino", "v": "—", "v2": "musculação às 19h", "vira": F[7] + 1.05, "cls": "mut", "at": F[4] + 0.85},
        {"l": "rotina", "v": "—", "v2": "trabalha até as 20h", "vira": F[7] + 1.2, "cls": "mut", "at": F[4] + 1.0}]}
    pl = {"tipo": "plano", "ico": "clipboard-pen", "t": "Plano alimentar", "s": "montado às 21:00", "at": F[5] + 0.3, "linhas": [
        {"ico": "coffee", "nome": "Café da manhã", "itens": "pão integral, ovo, fruta", "at": F[5] + 0.7},
        {"ico": "utensils", "nome": "Almoço", "itens": "arroz, feijão, frango, salada", "at": F[5] + 1.0},
        {"ico": "dumbbell", "nome": "Pré-treino", "itens": "não lembra o horário", "itens2": "lanche às 18h", "vira": F[7] + 1.7, "cls": "mut", "at": F[5] + 1.4},
        {"ico": "moon", "nome": "Jantar", "itens": "não lembra", "itens2": "leve, às 22h", "vira": F[7] + 1.9, "cls": "mut", "at": F[5] + 1.7,
         "pisca": [[F[5] + 2.0, F[6] - 0.1]]}]}
    pilha([ag, fi, pl])
    LN = [desce1(ag, F[0] + 0.35),
          trilho(ag, 0, fi, None, 1, at=F[3] + 0.8, icone="pencil-line"),
          trilho(ag, 5, pl, 0, -1, at=F[5] + 0.3, icone="moon"),
          trilho(fi, 2, pl, 3, 1, rx=400, at=F[5] + 1.6, ate=0.45, completa=F[7] + 1.1, cor="acento", icone="clipboard-list")]
    rede = [heroi(F, [[0, F[0] + 0.5], [F[6] - 0.1, F[6] + 0.3]]), ag, fi, pl]
    tom = [(0, fit(*HEROI_BOX, zmax=1.5)), (F[0] + 0.6, junta(ag)), (F[3] + 0.3, meio(ag, fi)), (F[3] + 1.6, junta(fi)),
           (F[5] + 0.3, meio(fi, pl)), (F[5] + 1.8, junta(pl)), (F[7] + 0.4, meio(fi, pl, 380, 520))]
    ev = [(F[0] + 1.0, "pop-197872", -16, "a consulta das 08:00 entra na agenda"),
          (F[1] + 0.7, "impacto-291095", -10, "o plano vai para a noite"),
          (F[2] + 0.25, "texto-88047", -17, "a agenda enche"),
          (F[3] + 0.9, "escrita-84424", -12, "anota o essencial", {"d": 0.9, "fade": 0.15}),
          (F[4] + 0.75, "texto-515668", -15, "campos vazios"),
          (F[5] + 0.35, "objeto-102967", -13, "monta o plano", {"d": 1.1, "fade": 0.2}),
          (F[5] + 2.4, "erro-126627", -19, "o jantar não chega"),
          (F[7] + 0.9, "destaque-487898", -15, "o que ela contou chega ao plano"),
          (F[7] + 1.9, "pop-185287", -17, "plano completo")]
    return rede, LN, tom, ev, 6, "calendar-days"


# =====================================================================================================
def pao(F):
    falas = ["“pão todo dia de manhã”", "“à noite, às vezes, pão de novo”", "“o integral eu não gosto”", "“sem pão eu fico com fome”"]
    co = {"tipo": "agenda", "ico": "stethoscope", "t": "Consulta", "s": "1 hora · o que ela contou", "at": F[0] + 0.4,
          "linhas": [{"ico": "message-circle", "txt": f, "at": F[0] + 1.0 + 0.35 * i} for i, f in enumerate(falas)]}
    fi = {"tipo": "ficha", "ico": "clipboard-list", "t": "Anotação", "s": "da consulta", "at": F[1] + 0.2, "linhas": [
        {"l": "café", "v": sub("pão", F[1] + 2.1), "v2": "manter de manhã, trocar à noite", "vira": F[5] + 1.0, "ac": True, "at": F[1] + 1.5}]}
    pl = {"tipo": "plano", "ico": "clipboard-pen", "t": "Plano alimentar", "s": "rascunho", "at": F[2] + 0.4, "linhas": [
        {"ico": "coffee", "nome": "Café da manhã", "itens": "pão: cortar ou trocar?", "itens2": "pão de forma, mantido", "vira": F[5] + 1.5, "ac": True,
         "at": F[2] + 0.8, "pisca": [[F[2] + 2.6, F[3] + 2.6]]},
        {"ico": "utensils", "nome": "Almoço", "itens": "arroz, feijão, frango, salada", "at": F[2] + 1.0},
        {"ico": "moon", "nome": "Jantar", "itens": "esperando resposta", "itens2": "troca o pão por tapioca", "vira": F[5] + 1.7, "cls": "mut", "at": F[3] + 1.6}]}
    cv = {"tipo": "conversa", "t": "A paciente", "at": F[3] + 0.2, "linhas": [
        {"de": "nutri", "txt": "Oi! Sobre o pão: era para cortar ou só trocar?", "at": F[3] + 0.6}]}
    pilha([co, fi, pl, cv])
    LN = [desce1(co, F[0] + 0.3)]
    for i in range(4):
        LN.append(trilho(co, i, fi, 0, 1, rx=370 + 22 * i, at=F[1] + 0.3 + 0.12 * i, ponto=i == 0,
                         **({} if i == 0 else {"ate": 0.4, "completa": F[5] + 0.4 + 0.1 * i, "esp": 8})))
    LN.append(trilho(fi, 0, pl, 0, -1, at=F[2] + 0.9, cor="acento", icone="wheat"))
    LN.append(trilho(pl, 0, cv, None, 1, at=F[3] + 0.3, dur=0.6, icone="send", ponto=False))
    LN.append(trilho(co, 1, pl, 2, -1, rx=420, at=F[5] + 0.3, cor="acento", icone="message-circle"))
    rede = [heroi(F, [[0, F[0] + 0.4], [F[4] - 0.1, F[4] + 0.3]]), co, fi, pl, cv]
    tom = [(0, fit(*HEROI_BOX, zmax=1.5)), (F[0] + 0.5, junta(co)), (F[1] + 0.3, meio(co, fi, 400)), (F[2] + 0.3, meio(fi, pl, 200, 420)),
           (F[3] + 0.3, meio(pl, cv, 260)), (F[5] + 0.3, meio(fi, pl, 250, 480))]
    ev = [(F[0] + 1.0, "texto-411629", -16, "ela começa a contar"),
          (F[1] + 1.2, "erro-101308", -21, "as outras falas não chegam"),
          (F[1] + 1.6, "escrita-84424", -12, "a anotação: uma palavra", {"d": 0.6, "fade": 0.15}),
          (F[2] + 2.6, "texto-515668", -15, "a dúvida no plano"),
          (F[3] + 0.6, "celular-37619", -14, "mensagem enviada"),
          (F[3] + 1.7, "erro-126627", -20, "o plano fica esperando"),
          (F[5] + 0.5, "destaque-487898", -15, "a consulta inteira chega"),
          (F[5] + 1.7, "pop-185287", -17, "plano completo")]
    return rede, LN, tom, ev, 4, "message-circle"


# =====================================================================================================
def plano(F):
    ag = {"tipo": "agenda", "ico": "calendar-days", "t": "Semana", "s": "do plano", "at": F[0] + 0.3, "linhas": [
        {"ico": "stethoscope", "txt": "seg · consulta", "ac": True, "at": F[0] + 0.6},
        {"ico": "copy", "txt": "ter · copia um modelo", "at": F[0] + 0.85, "pisca": [[F[5] + 0.3, F[6] - 0.1]]},
        {"ico": "repeat", "txt": "qua · troca e refaz", "at": F[0] + 1.1, "pisca": [[F[5] + 0.4, F[6] - 0.1]]},
        {"ico": "scale", "txt": "qui · confere quantidades", "at": F[0] + 1.35, "pisca": [[F[5] + 0.5, F[6] - 0.1]]},
        {"ico": "send", "txt": "sex · plano enviado", "at": F[0] + 1.6, "risca": F[5] + 0.3},
        {"ico": "undo-2", "txt": "sex · o plano voltou", "cls": "noite", "at": F[1] + 0.3}]}
    cv = {"tipo": "conversa", "t": "A paciente", "at": F[0] + 1.7, "linhas": [
        {"de": "nutri", "txt": "Seu plano está pronto", "at": F[0] + 1.9},
        {"de": "ela", "txt": "isso não é pra mim", "at": F[4] + 0.7},
        {"de": "ela", "txt": "eu não tomo café da manhã", "at": F[4] + 1.3}]}
    pl = {"tipo": "plano", "ico": "copy", "t": "Plano alimentar", "s": "modelo de outra paciente", "at": F[2] + 0.2, "linhas": [
        {"ico": "coffee", "nome": "Café da manhã", "itens": "pão, ovo, fruta", "at": F[2] + 0.5, "ac": True, "pisca": [[F[3] + 2.0, F[4] + 0.2]], "risca": F[7] + 1.2},
        {"ico": "utensils", "nome": "Almoço", "itens": "frango 120 g, arroz", "itens2": "frango 150 g, arroz", "vira": F[2] + 2.3, "at": F[2] + 0.7},
        {"ico": "apple", "nome": "Lanche", "itens": "iogurte 170 g", "itens2": "iogurte 200 g", "vira": F[2] + 2.6, "at": F[2] + 0.9},
        {"ico": "moon", "nome": "Jantar", "itens": "omelete e salada", "at": F[2] + 1.1}]}
    fi = {"tipo": "ficha", "ico": "clipboard-list", "t": "Ficha", "s": "desta paciente", "at": F[3] + 0.9, "linhas": [
        {"l": "objetivo", "v": "ganhar disposição", "at": F[3] + 1.1},
        {"l": "café", "v": sub("não toma café da manhã", F[3] + 2.4), "ac": True, "at": F[3] + 1.4}]}
    pilha([ag, cv, pl, fi])
    LN = [desce1(ag, F[0] + 0.2),
          trilho(ag, 4, cv, None, 1, at=F[0] + 1.7, dur=0.6, icone="send", ponto=False),
          trilho(cv, None, pl, None, -1, at=F[2] + 0.1, dur=0.6, ponto=False),
          trilho(fi, 1, pl, 0, 1, at=F[3] + 1.6, ate=0.5, completa=F[7] + 0.4, cor="acento", icone="coffee")]
    rede = [heroi(F, [[0, F[0] + 0.3], [F[6] - 0.1, F[6] + 0.3]]), ag, cv, pl, fi]
    tom = [(0, fit(*HEROI_BOX, zmax=1.5)), (F[0] + 0.5, junta(ag)), (F[1] + 0.2, meio(ag, cv, 200, 260)), (F[2] + 0.3, junta(pl)),
           (F[3] + 0.6, meio(pl, fi, 380, 250)), (F[4] + 0.3, junta(cv)), (F[5] + 0.3, junta(ag)), (F[7] + 0.3, meio(pl, fi, 380, 250))]
    ev = [(F[0] + 0.6, "pop-197872", -16, "os dias passam na agenda"),
          (F[0] + 1.9, "celular-37619", -15, "plano enviado"),
          (F[1] + 0.3, "impacto-291095", -10, "o plano voltou"),
          (F[2] + 0.5, "objeto-336933", -13, "abre o modelo de outra paciente"),
          (F[2] + 2.3, "texto-411630", -16, "refaz a quantidade"),
          (F[3] + 2.0, "texto-515668", -15, "o café da manhã que ela não toma"),
          (F[4] + 0.7, "celular-96623", -12, "chega a mensagem dela"),
          (F[5] + 0.3, "erro-126627", -18, "os dias começam de novo"),
          (F[7] + 0.5, "destaque-487898", -15, "o que ela contou chega ao plano"),
          (F[7] + 1.3, "escrita-84424", -15, "risca o café da manhã", {"d": 0.5, "fade": 0.1})]
    return rede, LN, tom, ev, 6, "clipboard-list"


# =====================================================================================================
def retorno(F):
    ag = {"tipo": "agenda", "ico": "calendar-days", "t": "Duas semanas", "s": "seguindo o plano", "at": F[0] + 0.3, "linhas": [
        {"ico": "circle-check", "txt": "semana 1 · seguindo", "at": F[0] + 0.6, "pisca": [[F[4] + 0.3, F[5] - 0.1]]},
        {"ico": "circle-x", "txt": "semana 2 · travou", "cls": "noite", "at": F[0] + 1.3, "pisca": [[F[4] + 0.4, F[5] - 0.1]]},
        {"ico": "calendar-check", "txt": "retorno", "ac": True, "at": F[1] + 0.3}]}
    rt = {"tipo": "ficha", "ico": "message-circle", "t": "No retorno", "s": "o que ela explicou", "at": F[1] + 0.4, "linhas": [
        {"l": "jantar", "v": sub("janta tarde", F[1] + 2.4), "ac": True, "at": F[1] + 1.4},
        {"l": "por quê", "v": "trabalha até as 21h", "at": F[1] + 2.0}]}
    fi = {"tipo": "ficha", "ico": "clipboard-list", "t": "Primeira consulta", "s": "ficha", "at": F[2] + 0.3, "linhas": [
        {"l": "queixa", "v": "cansaço", "at": F[2] + 0.5},
        {"l": "objetivo", "v": "emagrecer", "at": F[2] + 0.65},
        {"l": "obs.", "v": "<span style='font-size:22px'>janta tarde (trabalho)</span>", "cls": "mut", "at": F[3] + 0.5, "pisca": [[F[3] + 0.8, F[3] + 2.6]]}]}
    pl = {"tipo": "plano", "ico": "clipboard-pen", "t": "Plano alimentar", "s": "da primeira consulta", "at": F[3] + 1.6, "linhas": [
        {"ico": "coffee", "nome": "Café da manhã", "itens": "pão, ovo, fruta", "at": F[3] + 1.8},
        {"ico": "utensils", "nome": "Almoço", "itens": "arroz, feijão, frango", "at": F[3] + 1.95},
        {"ico": "moon", "nome": "Jantar", "itens": sub("às 19h", F[3] + 3.4), "itens2": "às 22h, leve", "vira": F[6] + 1.3, "ac": True, "at": F[3] + 2.1}]}
    pilha([ag, rt, fi, pl])
    LN = [desce1(ag, F[0] + 0.2),
          trilho(ag, 2, rt, None, 1, at=F[1] + 0.5, icone="calendar-check"),
          trilho(rt, 0, fi, None, -1, at=F[2] + 0.2, cor="acento", icone="undo-2"),
          trilho(fi, 2, pl, 2, 1, at=F[3] + 2.3, ate=0.45, completa=F[6] + 0.5, cor="acento", icone="moon")]
    rede = [heroi(F, [[0, F[0] + 0.3], [F[5] - 0.1, F[5] + 0.3]]), ag, rt, fi, pl]
    tom = [(0, fit(*HEROI_BOX, zmax=1.5)), (F[0] + 0.5, junta(ag)), (F[1] + 0.4, meio(ag, rt, 200, 300)), (F[2] + 0.3, meio(rt, fi, 260, 330)),
           (F[3] + 0.3, junta(fi)), (F[3] + 1.7, meio(fi, pl, 160, 420)), (F[4] + 0.3, junta(ag)), (F[6] + 0.3, meio(fi, pl, 160, 420))]
    ev = [(F[0] + 1.3, "impacto-291095", -10, "travou na segunda semana"),
          (F[1] + 0.3, "pop-197872", -16, "o retorno entra na agenda"),
          (F[1] + 2.4, "escrita-84424", -13, "sublinha janta tarde", {"d": 0.6, "fade": 0.15}),
          (F[2] + 0.2, "transicao-561933", -16, "volta à primeira consulta"),
          (F[3] + 0.8, "texto-515668", -16, "a anotação no canto"),
          (F[3] + 1.8, "objeto-102967", -14, "o plano sai", {"d": 0.8, "fade": 0.15}),
          (F[3] + 3.1, "erro-126627", -19, "jantar cedo: não chega"),
          (F[6] + 0.6, "destaque-487898", -15, "o que ela conta chega ao plano"),
          (F[6] + 1.3, "pop-185287", -17, "jantar ajustado")]
    return rede, LN, tom, ev, 5, "calendar-check"


VIDEOS = {
 "rotina": (["A paciente saiu da consulta de manhã.", "O plano dela ficou para a noite.", "A nutri atendeu o dia inteiro,",
             "e entre uma consulta e outra só deu tempo de anotar o essencial.", "Só que, à noite, o essencial não basta.",
             "Aí ela monta o plano tentando lembrar o que a paciente contou.", "Você também passa por isso?",
             "A gente quer que o plano saia no dia da consulta.", "Poucas nutris vão testar primeiro.", "Comenta ROTINA e a gente te chama."],
            ["A paciente saiu da #consulta | de *manhã.", "O #plano dela | ficou para a *noite.", "A nutri atendeu | o #dia *inteiro,",
             "e entre uma consulta e outra | só deu #tempo | de anotar o *essencial.", "Só que, à #noite, | o essencial *não *basta.",
             "Aí ela monta o #plano | tentando *lembrar | o que a paciente contou.", "Você também passa por *isso?",
             "A gente quer que o #plano | saia no *dia da #consulta.", "Poucas nutris vão #testar #primeiro.", "Comenta *ROTINA e a gente te chama."],
            "ROTINA", rotina),
 "pao": (["A paciente passou uma hora contando como come.", "Na anotação, ficou uma palavra: pão.",
          "Só que, na hora do plano, a nutri não sabe se era para cortar ou só trocar.",
          "Aí ela manda mensagem perguntando, e o plano fica esperando.", "Você também passa por isso?",
          "A gente quer que a consulta inteira chegue no plano.", "Poucas nutris vão testar primeiro.", "Comenta PÃO e a gente te chama."],
         ["A paciente passou | uma #hora | contando como *come.", "Na #anotação, | ficou uma palavra: | *pão.",
          "Só que, na hora do #plano, | a nutri não sabe | se era para #cortar | ou só *trocar.",
          "Aí ela manda #mensagem perguntando, | e o plano fica *esperando.", "Você também passa por *isso?",
          "A gente quer que a #consulta *inteira | chegue no #plano.", "Poucas nutris vão #testar #primeiro.", "Comenta *PÃO e a gente te chama."],
         "PÃO", pao),
 "plano": (["O plano ficou pronto quatro dias depois da consulta.", "E voltou no mesmo dia.",
            "A nutri partiu do modelo de outra paciente e refez as quantidades.",
            "Só que o modelo tinha café da manhã, e essa paciente contou que não toma.", 'Aí veio a mensagem: "isso não é pra mim".',
            "E os quatro dias começaram de novo.", "Você também passa por isso?", "A gente quer que o plano saia do jeito de cada paciente.",
            "Poucas nutris vão testar primeiro.", "Comenta PLANO e a gente te chama."],
           ["O #plano ficou pronto | *quatro *dias | depois da consulta.", "E #voltou | no mesmo *dia.",
            "A nutri partiu do #modelo | de outra paciente | e refez as #quantidades.",
            "Só que o modelo tinha | #café da manhã, | e essa paciente | contou que *não *toma.", 'Aí veio a #mensagem: | *"isso não é pra *mim".',
            "E os #quatro #dias | começaram de *novo.", "Você também passa por *isso?", "A gente quer que o #plano | saia do *jeito | de cada #paciente.",
            "Poucas nutris vão #testar #primeiro.", "Comenta *PLANO e a gente te chama."],
           "PLANO", plano),
 "retorno": (["A paciente travou na segunda semana do plano.", "No retorno, explicou por quê: janta tarde por causa do trabalho.",
              "Ela tinha dito isso na primeira consulta.", "Só que ficou numa anotação no canto da ficha, e o plano saiu com o jantar cedo.",
              "Foram duas semanas tentando seguir um plano que não era dela.", "Você também passa por isso?",
              "A gente quer que o que ela conta chegue no plano.", "Poucas nutris vão testar primeiro.", "Comenta RETORNO e a gente te chama."],
             ["A paciente #travou | na segunda *semana | do plano.", "No #retorno, | explicou por quê: | janta *tarde | por causa do #trabalho.",
              "Ela tinha dito isso | na #primeira *consulta.", "Só que ficou numa #anotação | no *canto da ficha, | e o plano saiu | com o jantar *cedo.",
              "Foram duas #semanas | tentando seguir um plano | que não era *dela.", "Você também passa por *isso?",
              "A gente quer que o que ela #conta | chegue no *plano.", "Poucas nutris vão #testar #primeiro.", "Comenta *RETORNO e a gente te chama."],
             "RETORNO", retorno),
}

if __name__ == "__main__":
    qual = [a for a in sys.argv[1:] if not a.startswith("--")] or ["todos"]
    for n in (VIDEOS if qual[0] == "todos" else qual):
        fr, tl, pw, cena = VIDEOS[n]
        montar(n, fr, tl, pw, cena)
