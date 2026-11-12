#!/usr/bin/env python3
"""Gera o brief do piloto "Em pedaços" (templates/reels-painel) a partir dos tempos da voz.
Uso: python engine/tools/geradores/briefs_painel.py [assets/audio/em-pedacos/voz.palavras.json]
Sem arquivo de palavras, usa tempos estimados (3 palavras por segundo)."""
import json, sys, re
from pathlib import Path

FRASES = [
 "A paciente contou tudo.", "Só que em pedaços.",
 "Na consulta, disse que não janta, belisca até dormir.",
 "Dias depois, num áudio, avisou que começou um remédio novo.",
 "E o exame chegou por e-mail, com a ferritina baixa.",
 "No retorno, a nutri abre a ficha para ajustar o plano.",
 "Só o primeiro pedaço está lá.",
 "O remédio ficou no áudio.", "A ferritina, no e-mail.",
 "E a paciente conta tudo de novo.",
 "Com as suas pacientes também é assim?",
 "A gente quer juntar esses pedaços antes do plano.",
 "Poucas nutris vão testar primeiro.", "Comenta PEDAÇOS e a gente te chama.",
]
DESTAQUE = {"pedaços", "primeiro", "juntar", "PEDAÇOS"}
QUEBRA = 4  # palavras por bloco de legenda (no máximo)

def palavras_estimadas():
    out, t = [], 0.25
    for f in FRASES:
        for w in f.split():
            out.append({"w": w, "t": round(t, 2)}); t += 0.31
        t += 0.35
    return out

def main():
    pal = json.load(open(sys.argv[1]))["palavras"] if len(sys.argv) > 1 else palavras_estimadas()
    # início de cada frase
    ini, k = [], 0
    for f in FRASES:
        ini.append(pal[k]["t"]); k += len(f.split())
    fim = pal[-1]["t"] + 0.6
    F = dict(zip(range(len(FRASES)), ini))
    # legenda: blocos de até 4 palavras, quebrando em pontuação
    leg, n, k = [], 0, 0
    for f in FRASES:
        ws = f.split()
        for i, w in enumerate(ws):
            novo = i == 0 or n >= QUEBRA or re.search(r"[,:]$", ws[i - 1] if i else "")
            if novo: n = 0
            item = {"t": pal[k]["t"], "w": w}
            if novo: item["novo"] = True
            if w.strip(".,?:") in DESTAQUE: item["k"] = True
            leg.append(item); n += 1; k += 1
    cw, ch = 780, 620
    cta = F[13] - 0.9
    b = {"dur": round(fim + 2.6, 2) if fim + 2.6 > cta + 3.6 else round(cta + 3.6, 2), "poster": F[2] + 2,
     "camera": [
      {"t": 0, "x": 0, "y": 100, "z": 0.86},
      {"t": F[1] - 0.05, "x": 0, "y": 90, "z": 0.92, "curva": "inOut"},
      {"t": F[1] + 0.8, "x": 20, "y": 270, "z": 0.48},
      {"t": F[2] - 0.1, "x": 20, "y": 260, "z": 0.50, "curva": "out"},
      {"t": F[2] + 0.6, "x": -470, "y": -640, "z": 1.0},
      {"t": F[3] - 0.3, "x": -470, "y": -620, "z": 1.04, "curva": "out"},
      {"t": F[3] + 0.3, "x": 470, "y": -640, "z": 1.0},
      {"t": F[4] - 0.3, "x": 470, "y": -620, "z": 1.04, "curva": "out"},
      {"t": F[4] + 0.3, "x": -470, "y": 500, "z": 1.0},
      {"t": F[5] - 0.3, "x": -470, "y": 520, "z": 1.04, "curva": "out"},
      {"t": F[5] + 0.9, "x": 20, "y": 270, "z": 0.48},
      {"t": F[6] - 0.05, "x": 20, "y": 265, "z": 0.49, "curva": "out"},
      {"t": F[6] + 0.35, "x": 20, "y": 230, "z": 0.55, "curva": "out"},
      {"t": F[7] - 0.1, "x": 20, "y": 230, "z": 0.56, "curva": "out"},
      {"t": F[7] + 0.5, "x": 20, "y": 200, "z": 0.52},
      {"t": F[8] + 0.5, "x": 20, "y": 330, "z": 0.52},
      {"t": F[9] + 0.4, "x": 20, "y": 270, "z": 0.48},
      {"t": F[10] - 0.05, "x": 20, "y": 265, "z": 0.49, "curva": "out"},
      {"t": F[10] + 1.1, "x": 0, "y": -500, "z": 0.19},
      {"t": F[11] - 0.05, "x": 0, "y": -500, "z": 0.20, "curva": "out"},
      {"t": F[11] + 0.9, "x": 20, "y": 270, "z": 0.48},
      {"t": cta, "x": 20, "y": 255, "z": 0.52, "curva": "out"},
     ],
     "fantasmas": [{"x": gx, "y": gy, "s": gs, "at": F[10] + 0.35 + k * 0.12, "sai": F[11] + 0.1} for k, (gx, gy, gs) in enumerate(
       [(-1950, -2050, .9), (1950, 0, .95), (0, -2150, .85), (-1950, 0, .95), (1950, -2050, .9)])],
     "cartoes": [
      {"id": "c1", "x": -470, "y": -620, "w": cw, "h": ch, "num": "01", "rotulo": "ficha", "at": -1, "zi": 3, "de": {"x": -40, "y": -40, "r": -7, "t0": F[1] - 0.05, "t1": F[1] + 0.75}, "ativo": [[F[2], F[3]], [F[6], F[7]], [F[9], F[9] + 0.5]],
       "itens": [{"cls": "lin mut", "html": "anotação da consulta", "at": -1},
                 {"cls": "lin", "html": "almoça no trabalho", "at": -1},
                 {"cls": "lin", "html": f"não janta, <span class='sub' data-at='{F[2]+1.9}'>belisca até dormir<i></i></span>", "at": F[2] + 0.6, "rev": 1.1},
                 {"cls": "lin", "html": "treina de manhã", "at": -1}]},
      {"id": "c2", "x": 470, "y": -620, "w": cw, "h": ch, "num": "02", "rotulo": "whatsapp", "at": -1, "de": {"x": 30, "y": -60, "r": 4, "t0": F[1], "t1": F[1] + 0.8}, "notif": {"t": F[3] + 0.25, "txt": "novo áudio · 0:42", "d": 2.2}, "ativo": [[F[3], F[4]], [F[7], F[8]], [F[9], F[10]]],
       "itens": [{"cls": "lin mut", "html": "áudio", "at": -1},
                 {"cls": "", "html": f"<div class='audio'><div class='play'></div><div class='onda' data-j='{F[3]+0.4},{F[4]-0.4};{F[9]},{F[10]-0.3}'></div><div class='dur'>0:42</div></div>", "at": -1},
                 {"cls": "trans", "html": f"<span class='q'>“</span>comecei um <span class='sub' data-at='{F[3]+2.2}'>remédio novo<i></i></span> essa semana<span class='q'>”</span>", "at": F[3] + 1.2, "rev": 1.2}]},
      {"id": "c3", "x": -470, "y": 520, "w": cw, "h": ch, "num": "03", "rotulo": "e-mail", "tag": "exemplo", "at": -1, "de": {"x": 0, "y": -20, "r": 9, "t0": F[1] + 0.05, "t1": F[1] + 0.85}, "notif": {"t": F[4] + 0.25, "txt": "novo e-mail · resultado de exame", "d": 2.2}, "ativo": [[F[4], F[5]], [F[8], F[9] + 1.0]],
       "itens": [{"cls": "lin mut", "html": "resultado de exame", "at": -1},
                 {"cls": "row", "html": "<span>hemoglobina</span><span class='v'>12,9 g/dL</span>", "at": -1},
                 {"cls": "row alvo", "html": f"<span class='sub' data-at='{F[4]+1.7}'>ferritina<i></i></span><span class='v'>9 ng/mL</span>", "at": -1},
                 {"cls": "row", "html": "<span>vitamina D</span><span class='v'>31 ng/mL</span>", "at": -1}]},
      {"id": "rx", "x": 470, "y": 520, "w": cw, "h": ch, "rotulo": "retorno · ajustar plano", "at": F[5] + 0.5, "ativo": [[F[5] + 0.8, F[7]], [F[11], cta]],
       "itens": [{"cls": "lin", "html": "não janta, belisca até dormir", "at": F[6] + 0.9, "rev": 0.6},
                 {"cls": "lin", "html": "começou um remédio novo", "at": F[11] + 1.1, "rev": 0.6},
                 {"cls": "lin", "html": "ferritina baixa", "at": F[11] + 1.5, "rev": 0.5},
                 {"cls": "esq", "html": "", "at": F[5] + 0.8}, {"cls": "esq", "html": "", "at": F[5] + 0.9}]},
     ],
     "linhas": [
      {"pts": [[-470, -310], [-470, -50], [370, -50], [370, 210]], "at": F[6] - 0.1, "dur": 1.0, "cor": "acento"},
      {"pts": [[570, -310], [570, 210]], "at": F[6] + 0.1, "dur": 1.2, "ate": 0.45, "completa": F[11] + 0.3},
      {"pts": [[-80, 520], [80, 520]], "at": F[6] + 0.2, "dur": 1.2, "ate": 0.45, "completa": F[11] + 0.5},
     ],
     "legenda": leg,
     "cta": {"at": cta, "palavra": "PEDAÇOS"},
    }
    out = Path("briefs/pilotos/reels-em-pedacos.json"); out.write_text(json.dumps(b, ensure_ascii=False, indent=1))
    print("✓", out, "dur", b["dur"], "cta", round(cta, 2))

main()
