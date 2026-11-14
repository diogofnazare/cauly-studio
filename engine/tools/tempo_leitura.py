#!/usr/bin/env python3
"""Régua de tempo de leitura dos Reels (Diego, 13/11/2026: "uns trechos passam rápido demais, outros demoram demais").

Para cada plano de câmera (de um quadro-chave ao próximo), mede:
  - o que entra de informação nova (palavras de rótulos, linhas de ficha/plano, mensagens, frases, legendas de mídia);
  - quanto tempo essa informação fica na tela, inteira e parada, antes da câmera ir embora;
  - o maior trecho sem nenhum acontecimento (entrada, troca, marca-texto, risco, som, movimento de câmera).
Regras:
  RÁPIDO  a leitura em sequência (0,2 s por palavra, cada pedaço depois de aparecer) não termina 0,4 s antes da cena sair.
  LENTO   tudo já foi lido e a cena fica mais de 3 s.
  PARADO  mais de 2,5 s sem nenhum acontecimento na tela.
  CORRIDO plano com menos de 0,9 s (a câmera mal chega e já sai).
Uso: python engine/tools/tempo_leitura.py briefs/pilotos/modelo-pao2.json [...]
Os tempos vêm da voz estimada até existir a voz real: rode de novo depois do Whisper."""
import json, re, sys

PALAVRA = 0.2
MIN_LER = 1.2
ANIM = 0.35
PARADO = 2.5


def palavras(txt):
    return len([w for w in re.sub(r"\{ico:[^}]+\}|<[^>]+>", " ", str(txt or "")).split() if w.strip("·?,.:")])


def infos(o):
    """(instante em que fica inteiro, palavras) de cada pedaço de informação de um elemento."""
    at = o.get("at", 0) or 0
    t = o.get("tipo")
    out = []
    if t == "marca" and o.get("forma") == "rotulo": out.append((at, palavras(o.get("txt"))))
    elif t in ("ficha", "agenda"):
        for r in o.get("linhas", []): out.append((r.get("at", at), palavras(r.get("l", "")) + palavras(r.get("v", r.get("txt", "")))))
    elif t == "plano":
        for r in o.get("linhas", []): out.append((r.get("at", at), palavras(r.get("nome")) + palavras(r.get("itens"))))
    elif t == "documento":
        out.append((at, 6))
        for rf in o.get("refeicoes", []):
            ra = rf.get("at", at); out.append((ra, palavras(rf.get("nome")) + 1))
            for it in rf.get("itens", []): out.append((it.get("at", ra), palavras(it.get("a")) + palavras(it.get("q")) + palavras(it.get("c"))))
            if rf.get("obs"): out.append((rf.get("obsAt", ra), palavras(rf["obs"])))
    elif t == "celular":
        for m in o.get("wa", {}).get("msgs", []):
            if m.get("at") is not None: out.append((m["at"], palavras(m.get("txt") or m.get("nome")) + 1))
    elif t == "frase":
        for ln in o.get("linhas", []):
            for w in ln.get("ws", []): out.append((w["at"], 1))
    elif t == "midia" and o.get("cap"): out.append((o.get("capAt", at), palavras(o["cap"])))
    elif t == "heroi" and o.get("t"): out.append((at, palavras(o["t"])))
    return out


def eventos(b):
    ev = [k["t"] for k in b.get("camera", [])] + [s["t"] for s in b.get("sons", [])]
    for o in b.get("rede", []):
        ev += [a for a, _ in infos(o)] + [o.get("at", 0) or 0]
        for rf in o.get("refeicoes", []):
            for it in rf.get("itens", []):
                ev += [x for x in [(it.get("troca") or {}).get("t"), it.get("risca"), (it.get("hl") or [None])[0]] if x is not None]
        for r in o.get("linhas", []):
            if isinstance(r, dict): ev += [x for x in [r.get("vira"), r.get("risca")] if x is not None] + [p[0] for p in r.get("pisca", [])]
        ev += [k["t"] for k in o.get("incl", [])] + [k["t"] for k in o.get("rolar", [])]
        if (o.get("troca") or {}).get("t") is not None: ev.append(o["troca"]["t"])
    ev += [w["t"] for w in b.get("legenda", [])]
    return sorted(e for e in ev if e is not None and e >= 0)


def checar(caminho):
    b = json.load(open(caminho))
    cam = sorted(b.get("camera", []), key=lambda k: k["t"])
    # planos: só os quadros que mudam o enquadramento (ignora o "respiro" de 4% que o montar acrescenta)
    planos = [cam[0]] if cam else []
    for k in cam[1:]:
        p = planos[-1]
        if abs(k["x"] - p["x"]) > 20 or abs(k["y"] - p["y"]) > 20 or abs(k["z"] / p["z"] - 1) > .06: planos.append(k)
    fim = b.get("cta", {}).get("at", b["dur"])
    alertas = []
    for i, k in enumerate(planos):
        t1 = planos[i + 1]["t"] if i + 1 < len(planos) else fim
        if k["t"] < fim and t1 - k["t"] < 0.9: alertas.append(f"CORRIDO  {k['t']:5.1f}-{t1:5.1f}s  plano de {t1 - k['t']:.1f}s")
    # cena = planos seguidos sobre o mesmo lugar (zoom ou ajuste no mesmo objeto): a informação continua visível
    cenas = []
    for k in planos:
        if cenas and abs(k["x"] - cenas[-1][-1]["x"]) < 520 and abs(k["y"] - cenas[-1][-1]["y"]) < 520: cenas[-1].append(k)
        else: cenas.append([k])
    tudo = sorted((a, w) for o in b.get("rede", []) if o.get("tipo") != "frase" for a, w in infos(o) if w)
    for i, c in enumerate(cenas):
        t0, t1 = c[0]["t"], (cenas[i + 1][0]["t"] if i + 1 < len(cenas) else fim)
        if t0 >= fim: break
        novos = [(a, w) for a, w in tudo if t0 - 0.3 <= a < t1]
        if not novos: continue
        lido = t0                                   # leitura em sequência: cada pedaço depois de aparecer e depois do anterior
        for a, w in novos: lido = max(lido, a + ANIM) + max(0.35, PALAVRA * w)
        sobra = t1 - lido
        if sobra < 0.4:
            alertas.append(f"RÁPIDO   {t0:5.1f}-{t1:5.1f}s  {sum(w for _, w in novos)} palavras pedem até {lido:.1f}s; a cena sai em {t1:.1f}s ({sobra:+.1f}s)")
        elif sobra > 3.0 and i + 1 < len(cenas):
            alertas.append(f"LENTO    {t0:5.1f}-{t1:5.1f}s  tudo lido em {lido:.1f}s e a cena fica mais {sobra:.1f}s")
    ev = [e for e in eventos(b) if e < fim]
    for a, c in zip(ev, ev[1:]):
        if c - a > PARADO: alertas.append(f"PARADO   {a:5.1f}-{c:5.1f}s  {c - a:.1f}s sem nada acontecendo")
    print(f"\n{caminho}  ({len(planos)} planos até o fecho em {fim:.1f}s)")
    for x in alertas or ["ok: ritmo dentro da régua"]: print("  " + x)
    return len(alertas)


if __name__ == "__main__":
    n = sum(checar(c) for c in sys.argv[1:])
    sys.exit(1 if n else 0)
