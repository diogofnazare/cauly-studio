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
 "E a paciente conta de novo o que já tinha contado.",
 "Você também prescreve juntando pedaços?", "Comenta PEDAÇOS.",
]
DESTAQUE = {"pedaços", "primeiro", "de novo", "PEDAÇOS"}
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
    cta = F[10] - 0.1
    b = {"dur": round(fim + 2.6, 2) if fim + 2.6 > cta + 3.6 else round(cta + 3.6, 2), "poster": F[2] + 2,
     "camera": [
      {"t": 0, "x": 470, "y": -520, "z": 1.12},
      {"t": F[1] - 0.15, "x": 470, "y": -520, "z": 1.0, "curva": "out"},
      {"t": F[1] + 0.55, "x": 0, "y": 120, "z": 0.54},
      {"t": F[2] - 0.1, "x": 0, "y": 110, "z": 0.56, "curva": "out"},
      {"t": F[2] + 0.6, "x": -470, "y": -540, "z": 1.0},
      {"t": F[3] - 0.5, "x": -470, "y": -520, "z": 1.03, "curva": "out"},
      {"t": F[3] + 0.2, "x": 470, "y": -540, "z": 1.0},
      {"t": F[4] - 0.5, "x": 470, "y": -520, "z": 1.03, "curva": "out"},
      {"t": F[4] + 0.2, "x": -470, "y": 360, "z": 1.0},
      {"t": F[5] - 0.3, "x": -470, "y": 380, "z": 1.03, "curva": "out"},
      {"t": F[5] + 0.9, "x": 0, "y": 120, "z": 0.54},
      {"t": cta, "x": 0, "y": 130, "z": 0.56, "curva": "out"},
     ],
     "cartoes": [
      {"id": "c1", "x": -470, "y": -520, "w": cw, "h": ch, "num": "01", "rotulo": "ficha", "at": -1, "ativo": [[F[2], F[3]], [F[6], F[7]]],
       "itens": [{"cls": "lin mut", "html": "anotação da consulta", "at": -1},
                 {"cls": "lin", "html": "almoça no trabalho", "at": -1},
                 {"cls": "lin", "html": f"não janta, <span class='sub' data-at='{F[2]+1.6}'>belisca até dormir<i></i></span>", "at": F[2] + 0.9},
                 {"cls": "lin", "html": "treina de manhã", "at": -1}]},
      {"id": "c2", "x": 470, "y": -520, "w": cw, "h": ch, "num": "02", "rotulo": "whatsapp", "at": -1, "ativo": [[F[3], F[4]], [F[7], F[8]], [F[9], F[10]]],
       "itens": [{"cls": "lin mut", "html": "áudio", "at": -1},
                 {"cls": "", "html": f"<div class='audio'><div class='play'></div><div class='onda' data-j='{F[3]+0.4},{F[4]-0.4};{F[9]},{F[10]-0.3}'></div><div class='dur'>0:42</div></div>", "at": -1},
                 {"cls": "trans", "html": f"<span class='q'>“</span>comecei um <span class='sub' data-at='{F[3]+2.2}'>remédio novo<i></i></span> essa semana<span class='q'>”</span>", "at": F[3] + 1.4}]},
      {"id": "c3", "x": -470, "y": 380, "w": cw, "h": ch, "num": "03", "rotulo": "e-mail", "tag": "exemplo", "at": -1, "ativo": [[F[4], F[5]], [F[8], F[9]]],
       "itens": [{"cls": "lin mut", "html": "resultado de exame", "at": -1},
                 {"cls": "row", "html": "<span>hemoglobina</span><span class='v'>12,9 g/dL</span>", "at": -1},
                 {"cls": "row alvo", "html": f"<span class='sub' data-at='{F[4]+1.7}'>ferritina<i></i></span><span class='v'>9 ng/mL</span>", "at": -1},
                 {"cls": "row", "html": "<span>vitamina D</span><span class='v'>31 ng/mL</span>", "at": -1}]},
      {"id": "rx", "x": 470, "y": 380, "w": cw, "h": ch, "rotulo": "retorno · ajustar plano", "at": F[5] + 0.5, "ativo": [[F[5] + 0.8, cta]],
       "itens": [{"cls": "lin", "html": "não janta, belisca até dormir", "at": F[6] + 0.9},
                 {"cls": "esq", "html": "", "at": F[5] + 0.8}, {"cls": "esq", "html": "", "at": F[5] + 0.9}, {"cls": "esq", "html": "", "at": F[5] + 1.0}]},
     ],
     "linhas": [
      {"pts": [[-200, -210], [-200, -70], [200, -70], [200, 70]], "at": F[6] - 0.1, "dur": 1.0, "cor": "acento"},
      {"pts": [[560, -210], [560, 70]], "at": F[6] + 0.1, "dur": 1.2, "ate": 0.5},
      {"pts": [[-80, 500], [80, 500]], "at": F[6] + 0.2, "dur": 1.2, "ate": 0.5},
     ],
     "legenda": leg,
     "cta": {"at": cta, "palavra": "PEDAÇOS"},
    }
    out = Path("briefs/pilotos/reels-em-pedacos.json"); out.write_text(json.dumps(b, ensure_ascii=False, indent=1))
    print("✓", out, "dur", b["dur"], "cta", round(cta, 2))

main()
