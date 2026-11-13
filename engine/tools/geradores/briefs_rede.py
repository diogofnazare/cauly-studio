#!/usr/bin/env python3
"""Gera o brief do "Em pedaços" em REDE DE ÍCONES (templates/reels-painel, elementos "rede") a partir dos tempos da voz.
Uso: python engine/tools/geradores/briefs_rede.py [--claro] [assets/audio/em-pedacos/voz.palavras.json]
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
    arq = [a for a in sys.argv[1:] if not a.startswith("--")]
    pal = json.load(open(arq[0]))["palavras"] if arq else palavras_estimadas()
    # início de cada frase
    ini, k = [], 0
    for f in FRASES:
        ini.append(pal[k]["t"]); k += len(f.split())
    fim = pal[-1]["t"] + 0.6
    F = dict(zip(range(len(FRASES)), ini))
    # legenda cinética: | troca de tela, #palavra grande, *palavra de impacto (serifada musgo); ícone ao lado de uma palavra por tela
    TELAS = [
     "A paciente contou #tudo.", "Só que em *pedaços.",
     "Na #consulta, | disse que não #janta, | *belisca até dormir.",
     "Dias depois, num #áudio, | avisou que começou um *remédio novo.",
     "E o #exame chegou por #e-mail, | com a *ferritina baixa.",
     "No #retorno, | a nutri abre a #ficha | para ajustar o #plano.",
     "Só o #primeiro *pedaço está lá.",
     "O *remédio ficou no #áudio.", "A *ferritina, no #e-mail.",
     "E a paciente conta #tudo de #novo.",
     "Com as suas #pacientes também é *assim?",
     "A gente quer *juntar esses #pedaços | antes do #plano.",
     "Poucas nutris vão #testar #primeiro.", "Comenta *PEDAÇOS e a gente te chama.",
    ]
    ICO2 = {"consulta": "stethoscope", "áudio": "mic", "remédio": "pill", "e-mail": "mail", "ferritina": "droplet", "ficha": "clipboard-list",
            "plano": "clipboard-check", "pacientes": "users", "pedaços": "puzzle", "retorno": "calendar-check", "pedaço": "puzzle", "testar": "flask-conical"}
    leg, k = [], 0
    for fi, (f, tl) in enumerate(zip(FRASES, TELAS)):
        toks = tl.split(); quebra = True; com_ico = False
        ws = [x for x in toks if x != "|"]
        assert [x.lstrip("#*") for x in ws] == f.split(), (f, tl)
        for x in toks:
            if x == "|": quebra = True; com_ico = False; continue
            w = x.lstrip("#*"); item = {"t": pal[k]["t"], "w": w, "tam": "x" if x[0] == "*" else ("g" if x[0] == "#" else "p")}
            if quebra: item["tela"] = True; quebra = False; com_ico = False
            ic = ICO2.get(w.strip(".,?:").lower())
            if ic and item["tam"] != "p" and not com_ico: item["ico"] = ic; com_ico = True
            leg.append(item); k += 1
    cta = F[13] - 0.9
    k = lambda t, o, **kw: {"t": round(t, 3), **o, **kw}
    # ---------- mundo: paciente no centro, 3 fontes nos cantos de cima e da esquerda, plano embaixo à direita ----------
    HX, HY = 0, -150                                   # herói: a paciente
    PX, PY = 760, 370                                  # herói: o plano (retorno)
    TL = (-1080, -900); TR = (520, -900); BL = (-1080, 420); BR = (560, 360)   # cantos das pastas (x, y)
    yi = lambda p, k: p[1] + 70 + 78 * (k + 1) - 20     # centro do item k de uma pasta
    CY = 1040; TOPO, BASE = 700, 1400                  # janela do desenho, abaixo da legenda do alto
    def fit(x0, x1, y0, y1, zmax=1.35):
        z = min(920 / (x1 - x0), (BASE - TOPO) / (y1 - y0), zmax)
        return {"x": round((x0 + x1) / 2), "y": round((y0 + y1) / 2 - ((TOPO + BASE) / 2 - CY) / z), "z": round(z, 3)}
    OV = fit(-1100, 1120, -1070, 820)
    Q_TL = fit(-1090, -470, -1060, -540); Q_TR = fit(500, 1110, -1060, -600)
    Q_BL = fit(-1090, -470, 260, 770); Q_BR = fit(560, 1110, 190, 810)
    COL = fit(480, 1120, -1070, 820); ROW = fit(-1100, 1120, 190, 820)
    ABRE = fit(-260, 260, -300, 60, zmax=1.5); LONGE = fit(-3300, 3300, -3300, 3000)
    b = {"dur": round(max(pal[-1]["t"] + 3.2, cta + 3.6), 2), "poster": F[2] + 2, "tema": "claro" if "--claro" in sys.argv else "escuro", "cy": CY, "legendaEstilo": "cinetica",
     "camera": [
      k(0, ABRE), k(F[1] - 0.05, ABRE, z=ABRE["z"] * 1.05, curva="inOut"),
      k(F[1] + 0.9, OV),
      k(F[2] - 0.1, OV, z=OV["z"] * 1.04, curva="out"),
      k(F[2] + 0.55, Q_TL), k(F[3] - 0.3, Q_TL, z=Q_TL["z"] * 1.04, curva="out"),
      k(F[3] + 0.3, Q_TR), k(F[4] - 0.3, Q_TR, z=Q_TR["z"] * 1.04, curva="out"),
      k(F[4] + 0.3, Q_BL), k(F[5] - 0.3, Q_BL, z=Q_BL["z"] * 1.04, curva="out"),
      k(F[5] + 0.45, Q_BR), k(F[6] - 0.2, Q_BR, z=Q_BR["z"] * 1.04, curva="out"),
      k(F[6] + 0.45, OV), k(F[7] - 0.2, OV, z=OV["z"] * 1.04, curva="out"),
      k(F[7] + 0.4, COL), k(F[8] - 0.2, COL, z=COL["z"] * 1.04, curva="out"),
      k(F[8] + 0.4, ROW), k(F[9] - 0.2, ROW, z=ROW["z"] * 1.04, curva="out"),
      k(F[9] + 0.45, OV), k(F[10] - 0.05, OV, z=OV["z"] * 1.03, curva="out"),
      k(F[10] + 1.1, LONGE), k(F[11] - 0.05, LONGE, z=LONGE["z"] * 1.05, curva="out"),
      k(F[11] + 0.9, OV), k(cta, OV, z=OV["z"] * 1.02, curva="out"),
     ],
     "cartoes": [],
    }
    R = []
    R.append({"tipo": "heroi", "x": HX, "y": HY, "tam": 240, "ico": "user", "t": "a paciente", "at": -1,
              "ativo": [[0, F[1]], [F[9], F[10]], [F[11] + 0.9, cta]]})
    fontes = [  # (canto, nó, pasta, item-chave, início da fala, ícone do nó)
     (TL, {"ico": "stethoscope", "t": "Consulta", "s": "anotação da consulta"}, "anotações",
      [{"ico": "utensils", "txt": "almoça no trabalho"},
       {"ico": "moon", "ac": True, "txt": f"não janta, <span class='sub2' data-at='{F[2]+1.9}'>belisca até dormir<i></i></span>", "at": F[2] + 0.9},
       {"ico": "dumbbell", "txt": "treina de manhã"}], 2),
     (TR, {"app": "whatsapp", "t": "WhatsApp", "s": "áudio · 0:42"}, "áudio",
      [{"ico": "audio-lines", "txt": "áudio de 0:42", "at": F[3] + 0.6},
       {"ico": "pill", "ac": True, "txt": f"comecei um <span class='sub2' data-at='{F[3]+2.2}'>remédio novo<i></i></span>", "at": F[3] + 1.3}], 3),
     (BL, {"app": "gmail", "t": "E-mail", "s": "exame.pdf · exemplo"}, "exame",
      [{"ico": "test-tube", "txt": "hemoglobina 12,9 g/dL"},
       {"ico": "droplet", "ac": True, "txt": f"<span class='sub2' data-at='{F[4]+1.7}'>ferritina 9 ng/mL<i></i></span>", "at": F[4] + 1.0},
       {"ico": "sun", "txt": "vitamina D 31 ng/mL"}], 4),
    ]
    for (cx, cy), no, nome, itens, fi in fontes:
        quando = F[1] + 0.35 + 0.12 * (fi - 2)
        R.append({"tipo": "no", "centro": True, "x": cx + 300, "y": cy - 100, "at": quando, **no,
                  "ativo": [[F[fi], F[fi + 1]], [F[9] + 0.1 + 0.4 * (fi - 2), F[9] + 0.6 + 0.4 * (fi - 2)]]})
        for it in itens: it.setdefault("at", F[fi] + 0.35)
        R.append({"tipo": "pasta", "x": cx, "y": cy, "t": nome, "ico": "folder-open", "at": F[fi] + 0.15, "itens": itens})
    # plano (retorno): herói que troca de prancheta para prancheta com check + campos vazios
    R.append({"tipo": "heroi", "x": PX, "y": PY - 70, "tam": 200, "ico": "clipboard-list", "t": "retorno", "s": "ajustar o plano",
              "at": F[5] + 0.15, "troca": {"ico": "clipboard-check", "t": F[11] + 1.95}, "ativo": [[F[5] + 0.4, F[6] + 1.6], [F[11] + 0.9, cta]]})
    R.append({"tipo": "pasta", "x": BR[0], "y": BR[1] + 140, "t": "plano", "ico": "folder-pen", "at": F[5] + 0.45, "itens": [
       {"ico": "utensils", "txt": "jantar: belisca até dormir", "vazio": True, "at": F[5] + 0.55, "enche": F[6] + 1.25},
       {"ico": "pill", "txt": "medicação: remédio novo", "vazio": True, "at": F[5] + 0.7, "enche": F[11] + 1.2, "alerta": F[6] + 1.5},
       {"ico": "test-tube", "txt": "exames: ferritina baixa", "vazio": True, "at": F[5] + 0.85, "enche": F[11] + 1.5, "alerta": F[6] + 1.5}]})
    # outras pacientes: 8 redes iguais em volta (herói + 3 fontes), no zoom out
    G = []
    for j, (gx, gy) in enumerate([(-2300, -2600), (0, -2700), (2300, -2600), (-2500, -150), (2500, -150), (-2300, 2300), (0, 2400), (2300, 2300)]):
        a = F[10] + 0.3 + j * 0.08
        G.append({"tipo": "heroi", "x": gx, "y": gy, "tam": 520, "ico": "user", "at": a, "sai": F[11] + 0.1})
        for (dx, dy), ic in zip([(-560, -420), (560, -420), (-560, 420)], [{"ico": "stethoscope"}, {"app": "whatsapp"}, {"app": "gmail"}]):
            G.append({"tipo": "heroi", "x": gx + dx, "y": gy + dy, "tam": 300, **ic, "at": a + 0.15, "sai": F[11] + 0.1})
    b["rede"] = R + G
    b["linhas"] = [
     # da paciente para as fontes (abrem no "em pedaços")
     {"pts": [[HX - 150, HY], [-420, HY], [-420, TL[1] - 100], [TL[0] + 300 - 215, TL[1] - 100]], "at": F[1] + 0.05, "dur": 0.6},
     {"pts": [[HX + 150, HY], [420, HY], [420, TR[1] - 100], [TR[0] + 300 - 215, TR[1] - 100]], "at": F[1] + 0.1, "dur": 0.6},
     {"pts": [[HX - 60, HY + 160], [HX - 60, BL[1] - 100], [BL[0] + 300 + 215, BL[1] - 100]], "at": F[1] + 0.15, "dur": 0.6},
     # dos pedaços para o plano
     {"pts": [[TL[0] + 600, yi(TL, 1)], [250, yi(TL, 1)], [250, PY - 70], [PX - 130, PY - 70]], "at": F[6] + 0.3, "dur": 0.95, "cor": "acento", "icone": "utensils"},
     {"pts": [[TR[0] + 260, yi(TR, 1) + 60], [TR[0] + 260, PY - 190]], "at": F[7] + 0.35, "dur": 0.8, "ate": 0.45, "completa": F[11] + 0.3, "icone": "pill"},
     {"pts": [[BL[0] + 600, yi(BL, 1)], [330, yi(BL, 1)], [330, PY - 30], [PX - 130, PY - 30]], "at": F[8] + 0.35, "dur": 0.8, "ate": 0.45, "completa": F[11] + 0.5, "icone": "test-tube"},
    ]
    b["nos"] = [{"ico": "repeat", "x": HX + 190, "y": HY - 190, "tam": 110, "at": F[9] + 0.1, "sai": F[10] - 0.1, "flut": 5}]
    b["legenda"] = leg
    b["cta"] = {"at": cta, "palavra": "PEDAÇOS"}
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
    # legenda cinética: obturador em cada palavra grande (texto aparecendo = obturador)
    for w in leg:
        if w["tam"] != "p" and w["t"] < cta: som(w["t"] - 0.02, "camera-569825", -16 if w["tam"] == "g" else -13)
    som(cta - 0.05, "transicao-487667", -15)                    # véu do fecho
    som(cta + 0.9, "digitacao-101683", -7, d=0.75, fade=0.1)    # digita PEDAÇOS
    som(cta + 0.9 + 0.09 * 7 + 0.15, "computador-290204", -12)  # publicar
    som(cta + 1.6, "camera-390310", -12)                        # logo
    b["sons"] = S
    out = Path("briefs/pilotos/reels-em-pedacos-rede" + ("-claro" if "--claro" in sys.argv else "") + ".json"); out.write_text(json.dumps(b, ensure_ascii=False, indent=1))
    print("✓", out, "dur", b["dur"], "cta", round(cta, 2))

main()
