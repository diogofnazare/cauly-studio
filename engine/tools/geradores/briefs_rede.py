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
            leg.append(item); k += 1
    cta = F[13] - 0.9
    k = lambda t, o, **kw: {"t": round(t, 3), **o, **kw}
    # ---------- mundo (v3, 13/11): árvore conectada. Paciente no alto; 3 zonas numeradas (consulta, áudio, e-mail); plano embaixo ----------
    ZW, ZH = 640, 540; ZX = [-720, 0, 720]; ZT = -270                # zonas das fontes: centro x, topo
    PW, PH, PT = 820, 590, 485                                       # zona do retorno (plano)
    HY = -640                                                        # herói: a paciente
    CY = 1040; TOPO, BASE = 700, 1400                                # janela do desenho, abaixo da legenda do alto
    def fit(x0, x1, y0, y1, zmax=1.35):
        z = min(920 / (x1 - x0), (BASE - TOPO) / (y1 - y0), zmax)
        return {"x": round((x0 + x1) / 2), "y": round((y0 + y1) / 2 - ((TOPO + BASE) / 2 - CY) / z), "z": round(z, 3)}
    OV = fit(-1060, 1060, -760, PT + PH + 10)
    Z = [fit(x - ZW / 2 - 25, x + ZW / 2 + 25, ZT - 20, ZT + ZH + 20) for x in ZX]
    PL = fit(-PW / 2 - 25, PW / 2 + 25, PT - 20, PT + PH + 20)
    COL = fit(-PW / 2 - 20, 560, ZT - 20, PT + PH + 20); DIR = fit(-PW / 2 - 20, ZX[2] + ZW / 2 + 20, ZT - 20, PT + PH + 20)
    ABRE = fit(-300, 300, HY - 130, HY + 190, zmax=1.5); LONGE = fit(-3100, 3100, -2850, 2950)
    b = {"dur": round(max(pal[-1]["t"] + 3.2, cta + 3.6), 2), "poster": F[2] + 2, "tema": "claro" if "--claro" in sys.argv else "escuro", "cy": CY,
     "legendaEstilo": "cinetica", "raio": 40, "veu": 0.95, "appsCor": True, "pulsos": "acento",
     "camera": [
      k(0, ABRE), k(F[1] - 0.05, ABRE, z=ABRE["z"] * 1.05, curva="inOut"),
      k(F[1] + 0.9, OV), k(F[2] - 0.1, OV, z=OV["z"] * 1.04, curva="out"),
      k(F[2] + 0.55, Z[0]), k(F[3] - 0.3, Z[0], z=Z[0]["z"] * 1.04, curva="out"),
      k(F[3] + 0.3, Z[1]), k(F[4] - 0.3, Z[1], z=Z[1]["z"] * 1.04, curva="out"),
      k(F[4] + 0.3, Z[2]), k(F[5] - 0.3, Z[2], z=Z[2]["z"] * 1.04, curva="out"),
      k(F[5] + 0.45, PL), k(F[6] - 0.2, PL, z=PL["z"] * 1.04, curva="out"),
      k(F[6] + 0.45, OV), k(F[7] - 0.2, OV, z=OV["z"] * 1.04, curva="out"),
      k(F[7] + 0.4, COL), k(F[8] - 0.2, COL, z=COL["z"] * 1.04, curva="out"),
      k(F[8] + 0.4, DIR), k(F[9] - 0.2, DIR, z=DIR["z"] * 1.04, curva="out"),
      k(F[9] + 0.45, OV), k(F[10] - 0.05, OV, z=OV["z"] * 1.03, curva="out"),
      k(F[10] + 1.1, LONGE), k(F[11] - 0.05, LONGE, z=LONGE["z"] * 1.05, curva="out"),
      k(F[11] + 0.9, OV), k(cta, OV, z=OV["z"] * 1.02, curva="out"),
     ],
     "cartoes": [],
    }
    R, LN = [], []
    R.append({"tipo": "heroi", "x": 0, "y": HY, "tam": 210, "ico": "user", "t": "a paciente", "at": -1,
              "ativo": [[0, F[1]], [F[9], F[10]], [F[11] + 0.9, cta]]})
    fontes = [  # (num, rótulo da zona, nó, pasta, itens, frase)
     ("01", "na consulta", {"ico": "stethoscope", "t": "Consulta", "s": "anotação da consulta"}, "anotações",
      [{"ico": "utensils", "txt": "almoça no trabalho"},
       {"ico": "moon", "ac": True, "txt": f"não janta, <span class='sub2' data-at='{F[2]+1.9}'>belisca até dormir<i></i></span>", "at": F[2] + 0.9},
       {"ico": "dumbbell", "txt": "treina de manhã"}], 2),
     ("02", "no áudio", {"app": "whatsapp", "t": "WhatsApp", "s": "áudio · 0:42"}, "áudio",
      [{"ico": "audio-lines", "txt": "áudio de 0:42", "at": F[3] + 0.6},
       {"ico": "pill-bottle", "ac": True, "txt": f"comecei um <span class='sub2' data-at='{F[3]+2.2}'>remédio novo<i></i></span>", "at": F[3] + 1.3}], 3),
     ("03", "no e-mail", {"app": "gmail", "t": "E-mail", "s": "exame.pdf · exemplo"}, "exame",
      [{"ico": "test-tube", "txt": "hemoglobina 12,9 g/dL"},
       {"ico": "droplet", "ac": True, "txt": f"<span class='sub2' data-at='{F[4]+1.7}'>ferritina 9 ng/mL<i></i></span>", "at": F[4] + 1.0},
       {"ico": "sun", "txt": "vitamina D 31 ng/mL"}], 4),
    ]
    for j, (num, rot, no, nome, itens, fi) in enumerate(fontes):
        cx = ZX[j]; x0 = cx - ZW / 2; quando = F[1] + 0.3 + 0.1 * j
        R.append({"tipo": "zona", "x": x0, "y": ZT, "w": ZW, "h": ZH, "num": num, "t": rot, "at": quando,
                  "ativo": [[F[fi], F[fi + 1]], [F[9] + 0.1 + 0.4 * j, F[9] + 0.6 + 0.4 * j]]})
        R.append({"tipo": "no", "x": x0 + 36, "y": ZT + 84, "at": quando + 0.15, **no})
        for it in itens: it.setdefault("at", F[fi] + 0.35)
        R.append({"tipo": "pasta", "x": x0 + 61, "y": ZT + 236, "t": nome, "ico": "folder-open", "at": F[fi] + 0.15, "passo": 66, "itens": itens})
        LN.append({"pts": [[x0 + 36 + 60, ZT + 206], [x0 + 36 + 60, ZT + 238]], "at": F[fi] + 0.05, "dur": 0.25, "ponto": False})   # nó -> pasta
        LN.append({"pts": [[0, HY + 175], [0, -380]] + ([[cx, -380]] if cx else []) + [[cx, ZT - 2]], "at": F[1] + 0.05 + 0.08 * j, "dur": 0.6})
    # retorno: zona 04 com o nó do plano (prancheta vira prancheta com check) e os campos vazios
    R.append({"tipo": "zona", "x": -PW / 2, "y": PT, "w": PW, "h": PH, "num": "04", "t": "no retorno", "at": F[5] + 0.1,
              "ativo": [[F[5] + 0.4, F[6] + 1.6], [F[11] + 0.9, cta]]})
    R.append({"tipo": "no", "x": -PW / 2 + 36, "y": PT + 84, "ico": "clipboard-list", "t": "Retorno", "s": "ajustar o plano", "at": F[5] + 0.25,
              "troca": {"ico": "clipboard-check", "t": F[11] + 1.95}})
    R.append({"tipo": "pasta", "x": -PW / 2 + 61, "y": PT + 236, "t": "plano", "ico": "folder-pen", "at": F[5] + 0.45, "passo": 66, "itens": [
       {"ico": "utensils", "txt": "jantar: belisca até dormir", "vazio": True, "at": F[5] + 0.55, "enche": F[6] + 1.25},
       {"ico": "pill-bottle", "txt": "medicação: remédio novo", "vazio": True, "at": F[5] + 0.7, "enche": F[11] + 1.2, "alerta": F[6] + 1.5},
       {"ico": "test-tube", "txt": "exames: ferritina baixa", "vazio": True, "at": F[5] + 0.85, "enche": F[11] + 1.5, "alerta": F[6] + 1.5}]})
    LN.append({"pts": [[-PW / 2 + 96, PT + 206], [-PW / 2 + 96, PT + 238]], "at": F[5] + 0.35, "dur": 0.25, "ponto": False})
    # pedaços -> retorno: cada linha chega no SEU campo do plano (consulta -> jantar, áudio -> medicação, e-mail -> exames)
    sy = [PT + 236 + 70 + 66 * (j + 1) - 20 for j in range(3)]       # centro de cada campo do plano
    LN.append({"pts": [[ZX[0], ZT + ZH + 2], [ZX[0], sy[0]], [-PW / 2 - 2, sy[0]]], "at": F[6] + 0.3, "dur": 0.95, "cor": "acento", "icone": "utensils"})
    LN.append({"pts": [[ZX[1], ZT + ZH + 2], [ZX[1], 380], [540, 380], [540, sy[1]], [PW / 2 + 2, sy[1]]], "at": F[7] + 0.35, "dur": 0.9, "ate": 0.42,
               "completa": F[11] + 0.3, "icone": "pill-bottle"})
    LN.append({"pts": [[ZX[2], ZT + ZH + 2], [ZX[2], sy[2]], [PW / 2 + 2, sy[2]]], "at": F[8] + 0.35, "dur": 0.9, "ate": 0.45, "completa": F[11] + 0.5, "icone": "droplet"})
    # outras pacientes: a mesma árvore em miniatura, com os mesmos pedaços soltos
    G = []
    for j, (gx, gy) in enumerate([(-2500, -1300), (2500, -1300), (-2500, 1450), (2500, 1450), (0, -2250), (0, 2350)]):
        a = F[10] + 0.3 + j * 0.09; sai = F[11] + 0.1
        G.append({"tipo": "heroi", "x": gx, "y": gy - 470, "tam": 380, "ico": "user", "at": a, "sai": sai})
        for dx, ic in zip((-480, 0, 480), ({"ico": "stethoscope"}, {"app": "whatsapp"}, {"app": "gmail"})):
            G.append({"tipo": "heroi", "x": gx + dx, "y": gy, "tam": 260, **ic, "at": a + 0.12, "sai": sai})
            LN.append({"pts": [[gx, gy - 280], [gx, gy - 210]] + ([[gx + dx, gy - 210]] if dx else []) + [[gx + dx, gy - 132]], "at": a + 0.05, "dur": 0.4, "sai": sai, "esp": 8})
            LN.append({"pts": [[gx + dx, gy + 132], [gx + dx, gy + 230]] + ([[gx, gy + 230]] if dx else []) + [[gx, gy + 340]], "at": a + 0.3, "dur": 0.45,
                       "ate": 1 if dx < 0 else 0.4, "sai": sai, "esp": 8, **({"cor": "acento"} if dx < 0 else {})})
        G.append({"tipo": "heroi", "x": gx, "y": gy + 470, "tam": 260, "ico": "clipboard-list", "at": a + 0.25, "sai": sai})
    b["rede"] = R + G
    b["linhas"] = LN
    b["nos"] = [{"ico": "repeat", "x": 190, "y": HY - 110, "tam": 110, "at": F[9] + 0.1, "sai": F[10] - 0.1, "flut": 5}]
    b["legenda"] = leg
    b["cta"] = {"at": cta, "palavra": "PEDAÇOS"}
    # ---------- trilha de efeitos (v4, 13/11, docs/padrao-uau.md "Som"): só acontecimentos da história; câmera andando não tem som ----------
    S = []
    def som(t, f, g, d=None, fade=0.08, por=""): S.append({"t": round(t, 3), "f": f, "g": g, **({"d": d} if d else {}), "fade": fade, **({"por": por} if por else {})})
    som(0.0, "ambiente-59350", -33, d=round(b["dur"], 2), fade=1.5, por="fundo de consultório, contínuo e baixo")    # fundo de consultório, contínuo e baixo
    som(0.05, "impacto-494833", -12, por="abre na paciente")                                  # abre na paciente
    som(F[1] - 0.05, "impacto-291095", -9, por='"em pedaços": a história se parte')                            # "em pedaços": a história se parte
    som(F[2] + 1.9, "escrita-84424", -12, d=0.7, fade=0.15, por='sublinha "belisca até dormir"')           # sublinha "belisca até dormir"
    som(F[3] + 0.25, "celular-96623", -12, por="chega o áudio (vibração)")                            # chega o áudio (vibração)
    som(F[4] + 0.25, "celular-37619", -14, por="chega o e-mail")                            # chega o e-mail
    som(F[5] + 0.15, "camera-6305", -11, por="abre o retorno")                              # abre o retorno
    som(F[6] + 0.0, "transicao-561933", -17, por="câmera volta à árvore inteira")
    som(F[6] + 1.25, "texto-411629", -13, por="o primeiro pedaço chega ao plano")                             # o primeiro pedaço chega ao plano
    som(F[6] + 1.6, "pop-185287", -16, por="selo de ok")                                # selo de ok
    som(F[7] + 0.95, "erro-126627", -19, por="o remédio não chega")                              # o remédio não chega
    som(F[8] + 0.95, "erro-101308", -20, por="a ferritina não chega")                              # a ferritina não chega
    som(F[10] - 3.5, "riser-414575", -15, d=3.55, fade=0.1, por="sobe até a câmera se afastar")           # sobe até a câmera se afastar
    som(F[10] + 0.0, "impacto-302682", -11, por="outras pacientes")                           # outras pacientes
    som(F[11] - 0.05, "transicao-454860", -14, por="volta à árvore")                        # volta à árvore
    som(F[11] + 0.3, "destaque-487898", -15, por="os pedaços se juntam")                          # os pedaços se juntam
    for t in (F[11] + 1.55, F[11] + 1.85): som(t, "pop-185287", -17, por="selo de ok nos campos que enchem")
    # legenda: obturador só na palavra de impacto e só quando não há outro som perto
    for w in leg:
        if w["tam"] == "x" and w["t"] < cta and all(abs(x["t"] - w["t"]) > 0.35 for x in S[1:]): som(w["t"] - 0.02, "camera-569825", -15, por="legenda: palavra de impacto \"" + w["w"].strip(".,?") + "\"")
    som(cta - 0.05, "transicao-487667", -15, por="véu do fecho")                          # véu do fecho
    som(cta + 0.9, "digitacao-101683", -8, d=0.75, fade=0.1, por="digita PEDAÇOS")          # digita PEDAÇOS
    som(cta + 0.9 + 0.09 * 7 + 0.15, "computador-290204", -12, por="publicar")        # publicar
    som(cta + 1.6, "camera-390310", -12, por="logo")                              # logo
    b["sons"] = S
    out = Path("briefs/pilotos/reels-em-pedacos-rede" + ("-claro" if "--claro" in sys.argv else "") + ".json"); out.write_text(json.dumps(b, ensure_ascii=False, indent=1))
    print("✓", out, "dur", b["dur"], "cta", round(cta, 2))

main()
