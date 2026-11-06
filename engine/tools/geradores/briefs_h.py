"""Briefs do templates/reels-historia (06/11/2026): história em motion no visual da referência "Você cuida do paciente.".

  python engine/tools/geradores/briefs_h.py [r1 r2]

Usa a voz cortada (voz_eleven_d.py) e o tempo das palavras (palavras.py) de assets/audio/<r>/voz.frases.json.
Telas de texto por frase: " / " separa telas; "+" acumula na tela anterior; "~" consome as palavras sem mostrar
(a cena conta sozinha); **musgo**, __traço__, {não falado}. pos "topo" quando há objeto em cena, "centro" no texto puro.
Cenas: folha (plano), conversa (falas da paciente; desfaz e a palavra voa até a nota), cartas (A/B), direct, texto.
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

limpa = lambda s: re.sub(r"\{[^}]*\}", "", s).replace("**", "").replace("__", "").lstrip("+~^")
palavras = lambda s: [w for w in limpa(s).split() if re.search(r"\w", w)]

class B:
    def __init__(s, r):
        s.r = r; s.vo = json.load(open(f"assets/audio/{r}/voz.frases.json")); s.V = s.vo["vo"]; s.telas = []; s.cenas = []; s.sfx = []; s.g = 0
    def W(s, p, w=0): return s.V[p]["w"][w][1]
    def E(s, p): return s.V[p]["end"]
    def frase(s, p, spec, pos="topo", escuro=False):
        Wd = s.V[p]["w"]; k = 0
        for part in [x.strip() for x in spec.split(" / ")]:
            n = len(palavras(part)); at = round(Wd[k][1] - .03, 3)
            if part.startswith("^"): pass
            elif part.startswith("~"):
                if s.telas and "ate" not in s.telas[-1]: s.telas[-1]["ate"] = at
            elif part.startswith("+") and s.telas:
                a = s.telas[-1]
                if a.get("grupo") is None: s.g += 1; a["grupo"] = s.g
                t = {k2: v for k2, v in a.items() if k2 != "ate"}; t.update(at=at, linhas=a["linhas"] + [part[1:]], novo=len(a["linhas"])); s.telas.append(t)
            else:
                s.telas.append({"at": at, "linhas": [part], "pos": pos, **({"escuro": True} if escuro else {})})
            k += n
        assert k == len(Wd), f"{s.r} frase {p}: {k} palavras no spec, {len(Wd)} na voz {[w[0] for w in Wd]}"
    def fim_telas(s, at):
        if s.telas and "ate" not in s.telas[-1]: s.telas[-1]["ate"] = round(at, 3)
    def cena(s, **c):
        if s.cenas: s.cenas[-1]["ate"] = c["de"]
        c["de"] = round(c["de"], 3); s.cenas.append(c)
        if c.get("entra") in ("empurra", "zoom", "afasta", "sobe"): s.sfx.append({"at": max(0, c["de"] - .25), "type": "whoosh", "g": .55})
        if c.get("entra") == "mascara": s.sfx.append({"at": max(0, c["de"] - .2), "type": "whoosh", "g": .4})
        return c
    def salvar(s, nome, legenda, logo_at):
        dur = round(s.E(len(s.V) - 1) + 1.4, 2); s.cenas[-1]["ate"] = dur
        b = {"duration": dur, "fps": 30, "example": True, "voz": s.vo["voz"], "roteiro": s.r, "segments": [], "sfx": s.sfx,
             "vo": [{"at": v["at"], "end": v["end"], "text": v["text"]} for v in s.V], "cenas": s.cenas, "telas": s.telas,
             "logo": {"at": round(logo_at, 3)}, "legenda": legenda}
        p = Path(f"briefs/reels-historia/{nome}.json"); p.parent.mkdir(parents=True, exist_ok=True)
        json.dump(b, open(p, "w"), ensure_ascii=False, indent=1); print(p, dur, "s,", len(s.cenas), "cenas,", len(s.telas), "telas")

def fecho(b, p0):
    """Fecho padrão: duas frases em texto claro (máscara), convite no cartão musgo do direct."""
    b.cena(tipo="texto", de=b.W(p0) - .05, entra="mascara", fundo="claro")
    b.frase(p0, "Você também / tem esse / problema? / A gente quer / +resolver **isso**.", "centro")
    b.frase(p0 + 1, "A gente está / selecionando / poucas / nutricionistas / pra testar / o que estamos / construindo.", "centro")
    b.cena(tipo="direct", de=b.W(p0 + 2) - .05, entra="sobe", titulo="Chama a gente\nno direct.", msg="Quero testar",
           digita=b.W(p0 + 2, 2), envia=b.E(p0 + 2) + .1)
    b.frase(p0 + 2, "Quer testar? / ^Chama a gente no direct.")
    b.sfx += [{"at": b.W(p0 + 2, 2) + i * .1, "type": "tick", "g": .25} for i in range(6)] + [{"at": b.E(p0 + 2) + .1, "type": "pop", "g": .6}]
    return b.E(p0 + 2) + .25

LEG = json.load(open(Path(__file__).parent / "legendas_t.json")) if (Path(__file__).parent / "legendas_t.json").exists() else {}

def r1():
    b = B("r1")
    linhas = [["Café", [{"at": -1, "h": "&nbsp;"}, {"at": b.W(5, 0), "h": "pão, ovo, café com leite"},
                         {"at": b.W(5, 5), "h": "~~pão, ovo, café com leite~~", "risca": b.W(5, 5)}]],
              ["Almoço", "arroz, feijão, frango"], ["Lanche", "iogurte, fruta"], ["Jantar", "sopa de legumes"]]
    # 1. gancho: a câmera sai de bem perto do café vazio, com a dúvida piscando
    b.cena(tipo="folha", de=0, nome="Marina", linhas=linhas,
           camera=[{"at": 0, "s": 1.4, "x": 110, "y": 190, "r": -3}, {"at": .05, "d": 1.5, "s": 1, "x": 0, "y": 0, "r": 0}], cabeca=.8,
           duvida=[{"row": 0, "de": b.W(0, 7), "ate": 99}], aparece=[None, .8, .9, 1.0],
           destaque=[{"at": 0, "row": 0, "o": 0}, {"at": b.W(0, 14), "d": .3, "row": 0, "o": 1}])
    b.sfx.append({"at": 0, "type": "whoosh", "g": .7})
    b.frase(0, "Ela falou / do remédio / que toma. / Só não lembro / se era antes / ou depois / do café.")
    # 2. a consulta: o que ela contou, em falas
    b.cena(tipo="conversa", de=b.W(1) - .05, entra="zoom",
           falas=[{"at": b.W(1, 4), "txt": "Tomo **remédio** pra tireoide todo dia.", "y": 740, "lado": "esq"},
                  {"at": b.W(1, 11), "txt": "E treino antes do trabalho.", "y": 1010, "lado": "dir"}],
           desfaz={"at": b.W(2, 1), "voa": True, "alvo": "nota", "dur": .85})
    b.sfx += [{"at": b.W(1, 4), "type": "pop", "g": .4}, {"at": b.W(1, 11), "type": "pop", "g": .4}, {"at": b.W(2, 1) + .1, "type": "whoosh", "g": .5}]
    b.frase(1, "A Marina contou / ~que toma remédio pra tireoide todo dia, e treina antes do trabalho.")
    # 3. corte casado: a palavra pousa como nota no canto da folha
    b.frase(2, "Você anotou / ~remédio, no canto da folha.")
    t3 = b.W(2, 1) + .95
    b.cena(tipo="folha", de=t3, entra="corte", nome="Marina", linhas=linhas, nota={"at": t3, "txt": "remédio", "voa": True, "anel": t3 + .15},
           camera=[{"at": t3, "s": 1, "x": 0, "y": 0}, {"at": b.W(3, 1), "d": 2.2, "s": 1.07, "x": 0, "y": 40}],
           destaque=[{"at": t3, "row": 0, "o": 0}, {"at": b.W(3, 4), "d": .3, "row": 0, "o": 1}],
           duvida=[{"row": 0, "de": b.W(3, 5), "ate": 99}])
    b.sfx.append({"at": t3 + .15, "type": "click", "g": .5})
    b.frase(3, "Agora / o plano dela / está aberto.")
    # 4. a pergunta para quem assiste: A ou B, alternando rápido no respiro
    b.cena(tipo="cartas", de=b.W(4) - .05, entra="empurra", a="antes do café", b="depois do café",
           alterna={"de": b.W(4, 2), "ate": b.W(5) - .15, "hz": 5})
    b.sfx += [{"at": b.W(4, 2) + i * .2, "type": "tick", "g": .3} for i in range(int((b.W(5) - .15 - b.W(4, 2)) / .2))]
    b.frase(4, "E aí: / ~antes do café, ou depois?")
    # 5. muda o café inteiro: a linha se escreve e é riscada
    b.cena(tipo="folha", de=b.W(5) - .05, entra="empurra", nome="Marina", linhas=linhas, nota={"at": 0, "txt": "remédio", "voa": True, "anel": -1},
           camera=[{"at": b.W(5), "s": 1.15, "x": 0, "y": 60}],
           destaque=[{"at": 0, "row": 0, "o": 1}])
    b.frase(5, "Isso muda / o café da manhã / inteiro. / ~E a resposta ficou na consulta.")
    # 6. a resposta ficou na consulta: a fala volta, mas borrada
    b.cena(tipo="conversa", de=b.W(5, 7) - .05, entra="afasta",
           falas=[{"at": b.W(5, 7), "txt": "Tomo %%antes do café%%.", "y": 860, "lado": "esq"}])
    b.telas[-1]["ate"] = b.W(5, 7) - .05
    b.telas.append({"at": round(b.W(5, 9) - .03, 3), "linhas": ["Ficou na consulta."], "pos": "topo"})
    # 7. a virada, no escuro
    b.cena(tipo="texto", de=b.W(6) - .05, entra="mascara", fundo="escuro")
    b.frase(6, "Ela contou. / +Só não chegou / +até o **__plano__**.", "centro", escuro=True)
    lg = fecho(b, 7)
    b.salvar("2026-11-09-antes-ou-depois-do-cafe-historia", LEG.get("r1"), lg)

def r2():
    b = B("r2")
    J0 = b.W(0, 5)
    linhas = [["Almoço", "arroz, feijão, frango"],
              ["Lanche", [{"at": -1, "h": "iogurte, fruta"}, {"at": b.W(5, 3), "h": "iogurte, fruta ++e aveia++"}, {"at": b.W(7, 6), "h": "iogurte, fruta ++e aveia++"}]],
              ["Jantar", [{"at": -1, "h": "arroz, carne, salada"}, {"at": J0, "h": "~~arroz~~, carne, salada", "risca": J0},
                          {"at": b.W(0, 9), "h": "++batata++, carne, salada"}, {"at": b.W(3, 4), "h": "++batata 2 col.++, carne, salada"},
                          {"at": b.W(6, 7), "h": "batata 2 col., ++carne 150 g++"}, {"at": b.W(7, 6), "h": "batata 2 col., ++carne 150 g++"}]],
              ["Dia", [{"at": -1, "h": "carboidrato 210 g"}, {"at": b.W(4, 3), "h": "carboidrato ~~210 g~~ ++185 g++", "risca": b.W(4, 3)}, {"at": b.W(7, 6), "h": "carboidrato ++185 g++"}]]]
    b.cena(tipo="folha", de=0, nome="Renata", linhas=linhas,
           camera=[{"at": 0, "s": 1.4, "x": 110, "y": -200, "r": 3}, {"at": .05, "d": 1.6, "s": 1, "x": 0, "y": 0, "r": 0}], cabeca=.8,
           aparece=[.9, 1.0, None, 1.1],
           destaque=[{"at": 0, "row": 2, "o": 0}, {"at": b.W(0, 3), "d": .3, "row": 2, "o": 1}, {"at": b.W(0, 9), "d": .3, "row": 2, "o": 0}])
    b.sfx += [{"at": 0, "type": "whoosh", "g": .7}, {"at": J0, "type": "click", "g": .4}]
    b.frase(0, "Ela pediu / pra trocar o arroz. / E a troca levou / mais tempo / que a consulta.")
    b.cena(tipo="conversa", de=b.W(1) - .05, entra="zoom",
           falas=[{"at": b.W(1, 2), "txt": "À noite eu não como arroz.", "y": 760, "lado": "esq"},
                  {"at": b.W(1, 8), "txt": "Pode ser batata?", "y": 1010, "lado": "dir"}])
    b.sfx += [{"at": b.W(1, 2), "type": "pop", "g": .4}, {"at": b.W(1, 8), "type": "pop", "g": .4}]
    b.frase(1, "A Renata / ~não come arroz à noite, e pediu batata no lugar.")
    b.cena(tipo="texto", de=b.W(2) - .05, entra="empurra")
    b.frase(2, "Parece / uma troca só. / Conta comigo.", "centro")
    # a contagem: cada coisa que a troca muda acende um número e liga na anterior
    bd = [{"at": b.W(3, 2), "row": 2, "n": 1}, {"at": b.W(4, 1), "row": 3, "n": 2}, {"at": b.W(5, 1), "row": 1, "n": 3}, {"at": b.W(6, 7), "row": 2, "n": 4, "dx": 70}]
    b.cena(tipo="folha", de=b.W(3) - .05, entra="empurra", nome="Renata", linhas=linhas, badges=bd,
           liga=[{"at": b.W(4, 1) - .2, "de": 2, "para": 3}, {"at": b.W(5, 1) - .2, "de": 3, "para": 1}, {"at": b.W(6, 7) - .2, "de": 1, "para": 2}],
           camera=[{"at": b.W(3), "s": 1.06, "x": -20, "y": 0}, {"at": b.W(4), "d": .5, "s": 1.06, "x": -20, "y": -20},
                   {"at": b.W(5), "d": .5, "s": 1.06, "x": -20, "y": 30}, {"at": b.W(6), "d": .5, "s": 1.06, "x": -20, "y": 0},
                   {"at": b.W(7), "d": .6, "s": 1, "x": 0, "y": 0}],
           destaque=[{"at": b.W(3), "row": 2, "o": 1}, {"at": b.W(4, 1), "d": .3, "row": 3, "o": 1}, {"at": b.W(5, 1), "d": .3, "row": 1, "o": 1},
                     {"at": b.W(6, 7), "d": .3, "row": 2, "o": 1},
                     {"at": b.W(7, 1), "d": .25, "row": 0, "o": 1}, {"at": b.W(7, 2), "d": .25, "row": 1, "o": 1}, {"at": b.W(7, 3), "d": .25, "row": 2, "o": 1},
                     {"at": b.W(7, 4), "d": .25, "row": 3, "o": 1}, {"at": b.W(7, 6), "d": .3, "row": 3, "o": 0}])
    b.sfx += [{"at": x["at"], "type": "pop", "g": .7} for x in bd] + [{"at": b.W(7, k), "type": "tick", "g": .3} for k in range(1, 5)]
    b.frase(3, "A batata muda / +a quantidade,")
    b.frase(4, "que muda / +o carboidrato do dia,")
    b.frase(5, "que muda / +o lanche da tarde,")
    b.frase(6, "e como ela treina à noite, / +muda o jantar também.")
    b.frase(7, "Aí você confere / +na tabela, / +e refaz.")
    b.cena(tipo="texto", de=b.W(8) - .05, entra="mascara", fundo="escuro")
    b.frase(8, "Uma troca. / +O plano inteiro / +de **__novo__**.", "centro", escuro=True)
    lg = fecho(b, 9)
    b.salvar("2026-11-12-trocar-o-arroz-historia", LEG.get("r2"), lg)

for r in (sys.argv[1:] or ["r1", "r2"]): {"r1": r1, "r2": r2}[r]()
