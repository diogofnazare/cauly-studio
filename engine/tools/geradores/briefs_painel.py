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
ICONE = {"remédio": "pill", "ferritina": "test-tube", "áudio": "mic", "e-mail": "mail", "pedaços": "puzzle", "pedaço": "puzzle", "ficha": "clipboard-list"}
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
    leg, n, k, bloco_ico = [], 0, 0, False
    for f in FRASES:
        ws = f.split()
        for i, w in enumerate(ws):
            novo = i == 0 or n >= QUEBRA or re.search(r"[,:]$", ws[i - 1] if i else "")
            if novo: n = 0
            item = {"t": pal[k]["t"], "w": w}
            if novo: item["novo"] = True
            if w.strip(".,?:") in DESTAQUE: item["k"] = True
            if novo: bloco_ico = False
            ic = ICONE.get(w.strip(".,?:").lower())
            if ic and not bloco_ico: item["ico"] = ic; bloco_ico = True   # no máximo um ícone por bloco
            leg.append(item); n += 1; k += 1
    cw, ch = 780, 620
    X = 540                       # meia distância horizontal entre colunas (vão de 300 px entre cartões)
    cta = F[13] - 0.9
    OV = {"x": 15, "y": 270, "z": 0.45}            # visão geral
    COL = {"x": X, "y": 220, "z": 0.58}           # coluna da direita: whatsapp + retorno
    ROW = {"x": 0, "y": 1150, "z": 0.5}           # linha de baixo: e-mail + retorno
    k = lambda t, o, **kw: {"t": round(t, 3), **o, **kw}
    b = {"dur": round(fim + 2.6, 2) if fim + 2.6 > cta + 3.6 else round(cta + 3.6, 2), "poster": F[2] + 2,
     "camera": [
      {"t": 0, "x": 0, "y": 100, "z": 0.86},
      {"t": F[1] - 0.05, "x": 0, "y": 90, "z": 0.92, "curva": "inOut"},
      k(F[1] + 0.8, OV),
      k(F[2] - 0.1, OV, z=0.48, curva="out"),
      {"t": F[2] + 0.6, "x": -X, "y": -640, "z": 1.0},
      {"t": F[3] - 0.3, "x": -X, "y": -620, "z": 1.04, "curva": "out"},
      {"t": F[3] + 0.3, "x": X, "y": -640, "z": 1.0},
      {"t": F[4] - 0.3, "x": X, "y": -620, "z": 1.04, "curva": "out"},
      {"t": F[4] + 0.3, "x": -X, "y": 500, "z": 1.0},
      {"t": F[5] - 0.3, "x": -X, "y": 520, "z": 1.04, "curva": "out"},
      # "No retorno, a nutri abre a ficha para ajustar o plano": close no cartão do retorno, com os 3 campos vazios
      {"t": F[5] + 0.45, "x": X, "y": 540, "z": 1.0},
      {"t": F[6] - 0.2, "x": X, "y": 520, "z": 1.04, "curva": "out"},
      # "Só o primeiro pedaço está lá": abre para o painel, a linha da ficha chega e preenche o 1º campo
      k(F[6] + 0.45, OV),
      k(F[7] - 0.2, OV, z=0.48, curva="out"),
      # "O remédio ficou no áudio": coluna whatsapp + retorno, a linha para no meio
      k(F[7] + 0.4, COL),
      k(F[8] - 0.2, COL, z=0.6, curva="out"),
      # "A ferritina, no e-mail": linha e-mail + retorno, a linha para no meio
      k(F[8] + 0.4, ROW),
      k(F[9] - 0.2, ROW, z=0.51, curva="out"),
      # "E a paciente conta tudo de novo": painel inteiro, as fontes acendem em sequência
      k(F[9] + 0.45, OV),
      k(F[10] - 0.05, OV, z=0.47, curva="out"),
      {"t": F[10] + 1.1, "x": 0, "y": -500, "z": 0.19},
      {"t": F[11] - 0.05, "x": 0, "y": -500, "z": 0.20, "curva": "out"},
      k(F[11] + 0.9, OV),
      k(cta, OV, z=0.45, curva="out"),
     ],
     "fantasmas": [{"x": gx, "y": gy, "s": gs, "at": F[10] + 0.35 + j * 0.12, "sai": F[11] + 0.1} for j, (gx, gy, gs) in enumerate(
       [(-2150, -2050, .9), (2150, 0, .95), (0, -2150, .85), (-2150, 0, .95), (2150, -2050, .9)])],
     "cartoes": [
      {"id": "c1", "x": -X, "y": -620, "w": cw, "h": ch, "num": "01", "rotulo": "ficha", "at": -1, "icone": "clipboard-list", "chipAt": F[1] + 0.7, "zi": 3, "de": {"x": -40, "y": -40, "r": -7, "t0": F[1] - 0.05, "t1": F[1] + 0.75},
       "ativo": [[F[2], F[3]], [F[6], F[7]], [F[9] + 0.1, F[9] + 0.6]],
       "itens": [{"cls": "lin mut", "html": "anotação da consulta", "at": -1},
                 {"cls": "lin", "html": "{ico:utensils}almoça no trabalho", "at": -1},
                 {"cls": "lin", "html": f"{{ico:moon}}não janta, <span class='sub' data-at='{F[2]+1.9}'>belisca até dormir<i></i></span>", "at": F[2] + 0.6, "rev": 1.1},
                 {"cls": "lin", "html": "{ico:heart-pulse}treina de manhã", "at": -1}]},
      {"id": "c2", "x": X, "y": -620, "w": cw, "h": ch, "num": "02", "rotulo": "whatsapp", "at": -1, "icone": "mic", "chipAt": F[1] + 0.75, "de": {"x": 30, "y": -60, "r": 4, "t0": F[1], "t1": F[1] + 0.8},
       "notif": {"t": F[3] + 0.25, "txt": "{ico:mic} novo áudio · 0:42", "d": 2.2}, "ativo": [[F[3], F[4]], [F[7], F[8]], [F[9] + 0.5, F[9] + 1.0]],
       "itens": [{"cls": "lin mut", "html": "áudio", "at": -1},
                 {"cls": "", "html": f"<div class='audio'><div class='play'></div><div class='onda' data-j='{F[3]+0.4},{F[4]-0.4};{F[9]+0.5},{F[10]-0.3}'></div><div class='dur'>0:42</div></div>", "at": -1},
                 {"cls": "trans", "html": f"<span class='q'>“</span>comecei um <span class='sub' data-at='{F[3]+2.2}'>remédio novo<i></i></span> essa semana<span class='q'>”</span>", "at": F[3] + 1.2, "rev": 1.2}]},
      {"id": "c3", "x": -X, "y": 520, "w": cw, "h": ch, "num": "03", "rotulo": "e-mail", "tag": "exemplo", "at": -1, "icone": "mail", "chipAt": F[1] + 0.8, "de": {"x": 0, "y": -20, "r": 9, "t0": F[1] + 0.05, "t1": F[1] + 0.85},
       "notif": {"t": F[4] + 0.25, "txt": "{ico:mail} novo e-mail · resultado de exame", "d": 2.2}, "ativo": [[F[4], F[5]], [F[8], F[9]], [F[9] + 0.9, F[9] + 1.4]],
       "itens": [{"cls": "lin mut", "html": "resultado de exame", "at": -1},
                 {"cls": "row", "html": "<span>{ico:test-tube}hemoglobina</span><span class='v'>12,9 g/dL</span>", "at": -1},
                 {"cls": "row alvo", "html": f"<span>{{ico:test-tube}}<span class='sub' data-at='{F[4]+1.7}'>ferritina<i></i></span></span><span class='v'>9 ng/mL</span>", "at": -1},
                 {"cls": "row", "html": "<span>{ico:test-tube}vitamina D</span><span class='v'>31 ng/mL</span>", "at": -1}]},
      {"id": "rx", "x": X, "y": 520, "w": cw, "h": ch, "num": "", "rotulo": "retorno · ajustar plano", "at": F[5] + 0.15, "icone": "clipboard-list", "icone2": "clipboard-check", "icone2At": F[11] + 1.95,
       "notif": {"t": F[9] + 0.15, "txt": "{ico:repeat} a paciente conta tudo de novo", "d": 1.9},
       "ativo": [[F[5] + 0.5, F[6] + 1.6], [F[11] + 0.9, cta]],
       "itens": [{"cls": "slot", "html": "<span class='ic'>{ico:utensils}</span><span class='l'>jantar</span><span class='v'>não janta, belisca até dormir</span><span class='vz'></span><span class='st'><b class='a'>{ico:circle-alert}</b><b class='ok'>{ico:check}</b></span>", "at": F[5] + 0.5,
                  "enche": F[6] + 1.25, "pisca": []},
                 {"cls": "slot", "html": "<span class='ic'>{ico:pill}</span><span class='l'>medicação</span><span class='v'>começou um remédio novo</span><span class='vz'></span><span class='st'><b class='a'>{ico:circle-alert}</b><b class='ok'>{ico:check}</b></span>", "at": F[5] + 0.65,
                  "enche": F[11] + 1.2, "pisca": [[F[6] + 1.5, F[7] - 0.1], [F[7] + 1.0, F[8]]]},
                 {"cls": "slot", "html": "<span class='ic'>{ico:test-tube}</span><span class='l'>exames</span><span class='v'>ferritina baixa</span><span class='vz'></span><span class='st'><b class='a'>{ico:circle-alert}</b><b class='ok'>{ico:check}</b></span>", "at": F[5] + 0.8,
                  "enche": F[11] + 1.5, "pisca": [[F[6] + 1.5, F[7] - 0.1], [F[8] + 1.0, F[9]]]}]},
     ],
     "linhas": [
      {"pts": [[-X, -310], [-X, -50], [X - 100, -50], [X - 100, 210]], "at": F[6] + 0.3, "dur": 0.95, "cor": "acento", "de": "c1", "icone": "utensils"},
      {"pts": [[X + 100, -310], [X + 100, 210]], "at": F[7] + 0.35, "dur": 0.8, "ate": 0.45, "de": "c2", "completa": F[11] + 0.3, "icone": "pill"},
      {"pts": [[-X + 390, 520], [X - 390, 520]], "at": F[8] + 0.35, "dur": 0.8, "ate": 0.45, "completa": F[11] + 0.5, "icone": "test-tube"},
     ],
     # abertura: a paciente (ícone) se parte em três pedaços que voam para o chip de cada cartão
     "nos": [{"ico": "user", "cls": "hero", "anel": True, "x": 0, "y": -560, "tam": 170, "at": -1, "sai": F[1] - 0.02, "saiD": 0.25, "cresceSai": 0.4, "flut": 6}] + [
       {"ico": ic, "x": 0, "y": -560, "tam": 90, "at": F[1] - 0.2,
        "para": {"x": cx - 390 + 36 + 33, "y": cy - 310 + 26 + 33, "s": 66 / 90, "t0": F[1] - 0.05, "t1": t1}, "sai": t1 - 0.02, "saiD": 0.12}
       for ic, cx, cy, t1 in (("clipboard-list", -X, -620, F[1] + 0.75), ("mic", X, -620, F[1] + 0.8), ("mail", -X, 520, F[1] + 0.85))],
     "legenda": leg,
     "cta": {"at": cta, "palavra": "PEDAÇOS"},
    }
    # ---------- trilha de efeitos (sem voz): t = instante do impacto; o mix desconta o início de cada arquivo ----------
    S = []
    def som(t, f, g, d=None, fade=0.08): S.append({"t": round(t, 3), "f": f, "g": g, **({"d": d} if d else {}), "fade": fade})
    # Só sons aprovados pelo Diego (acervo sfx/aprovados). Texto aparecendo = obturador de câmera.
    som(0.0, "ambiente-59350", -33, d=round(b["dur"], 2), fade=1.5)   # fundo de escritório contínuo, bem baixo
    som(0.05, "impacto-494833", -11)                            # entrada do bloco
    som(F[1] - 0.05, "impacto-291095", -8)                      # "em pedaços": o bloco se parte
    som(F[1] + 0.55, "camera-569825", -13)                      # cartões assentam
    for k, t in enumerate((F[2] + 0.1, F[3] + 0.0, F[4] + 0.0, F[5] - 0.15)):
        som(t, ("transicao-351043", "transicao-383769")[k % 2], -17)   # câmera entre cartões
    som(F[2] + 0.6, "digitacao-101683", -7, d=1.1, fade=0.15)   # digitando "não janta, belisca..."
    som(F[2] + 1.9, "escrita-84424", -11, d=0.7, fade=0.15)     # sublinhado
    som(F[3] + 0.25, "celular-96623", -11)                      # chega o áudio (vibração)
    som(F[3] + 1.2, "digitacao-101683", -7, d=1.2, fade=0.15)   # transcrição
    som(F[3] + 2.2, "escrita-84424", -11, d=0.7, fade=0.15)
    som(F[4] + 0.25, "celular-37619", -13)                      # chega o e-mail
    som(F[4] + 1.7, "escrita-84424", -11, d=0.7, fade=0.15)
    som(F[5] + 0.15, "camera-6305", -10)                        # nasce o cartão do retorno
    for k, t in enumerate((F[5] + 0.5, F[5] + 0.65, F[5] + 0.8)): som(t, "camera-494026", -20 - k)   # campos vazios
    som(F[6] + 0.0, "transicao-561933", -16)
    som(F[6] + 1.25, "texto-411629", -12)                       # a linha da ficha chega
    som(F[6] + 1.3, "escrita-84424", -10, d=0.6, fade=0.12)     # 1º campo preenche
    som(F[7] + 0.0, "transicao-382724", -16)
    som(F[7] + 0.95, "erro-126627", -19)                        # linha para no meio: falta
    som(F[8] + 0.0, "transicao-561933", -16)
    som(F[8] + 0.95, "erro-126627", -19)
    som(F[9] + 0.1, "camera-272599", -15, d=1.0, fade=0.2)      # fontes acendem em sequência
    som(F[10] - 3.5, "riser-414575", -14, d=3.55, fade=0.1)     # subida até a câmera se afastar
    som(F[10] + 0.0, "impacto-302682", -11)                     # outras pacientes
    for k in range(5): som(F[10] + 0.35 + k * 0.12, "camera-569825", -24)
    som(F[11] - 0.05, "transicao-454860", -12)                  # volta ao painel
    som(F[11] + 0.3, "destaque-487898", -15)                    # as linhas completam
    som(F[11] + 1.2, "escrita-84424", -12, d=0.5, fade=0.1); som(F[11] + 1.5, "escrita-84424", -12, d=0.5, fade=0.1)
    # ícones (13/11): selo de ok em cada campo que enche
    for t in (F[6] + 1.6, F[11] + 1.55, F[11] + 1.85): som(t, "pop-185287", -16)
    som(cta - 0.05, "transicao-487667", -15)                    # véu do fecho
    som(cta + 0.9, "digitacao-101683", -7, d=0.75, fade=0.1)    # digita PEDAÇOS
    som(cta + 0.9 + 0.09 * 7 + 0.15, "computador-290204", -12)  # publicar
    som(cta + 1.6, "camera-390310", -12)                        # logo
    b["sons"] = S
    out = Path("briefs/pilotos/reels-em-pedacos.json"); out.write_text(json.dumps(b, ensure_ascii=False, indent=1))
    print("✓", out, "dur", b["dur"], "cta", round(cta, 2))

main()
