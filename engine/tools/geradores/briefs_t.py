"""Briefs do templates/reels-tipografia (06/11/2026), no estilo do Reels "Você cuida do paciente.".

  python engine/tools/geradores/briefs_t.py [r1 r2 ...]

Cada frase do roteiro (roteiros_d.py) é quebrada em telas com " / ". Cada tela entra na primeira palavra dela,
pelo tempo de palavras.py (assets/audio/<r>/voz.frases.json, campo "w").
Marcação nas telas:
  "+texto"   acumula: a linha entra embaixo das da tela anterior (mesmo grupo, mesmo corpo de letra)
  **x**      musgo (só na palavra que conclui)
  __x__      traço que se desenha embaixo
  {x}        aparece na tela mas não é falado (não conta palavra)
Opções da frase: fundo ("escuro" só na virada), n (número grande em musgo acima), logo.
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from roteiros_d import R

FECHO = [
 ("Você também / tem esse / problema? / A gente quer / +resolver **isso**.", {}),
 ("A gente está / selecionando / poucas / nutricionistas / pra testar / o que estamos / construindo.", {}),
 ("Quer testar? / +Chama a gente / +no **__direct__**.", {"logo": True}),
]

TELAS = {
"r1": ("2026-11-09-antes-ou-depois-do-cafe", [
 ("Ela falou / do remédio / que toma. / Só não lembro / se era antes / ou depois / do café.", {}),
 ("A Marina / contou / que toma remédio / pra tireoide / todo dia, / e treina / antes do trabalho.", {}),
 ("Você anotou / {“}remédio{”}, / no canto / da folha.", {}),
 ("Agora / o plano dela / está aberto.", {}),
 ("E aí: / {**A**} antes do café, / +{**B**} ou depois?", {}),
 ("Isso muda / o café da manhã / inteiro. / E a resposta / ficou na consulta.", {}),
 ("Ela contou. / +Só não chegou / +até o **__plano__**.", {"fundo": "escuro"}),
] + FECHO, {
 "densidade": "explicativa",
 "instagram": "Antes do café ou depois? A paciente contou na consulta, e a resposta muda o café da manhã inteiro.\n\nO que ela diz na conversa nem sempre chega até o plano. Você também tem esse problema? A gente quer resolver isso. Estamos selecionando poucas nutricionistas para testar o que estamos construindo: chama a gente no direct.\n\nE você, lembraria? Comenta A ou B. Sem chutar.",
 "hashtags": ["#nutricionista", "#nutricaoclinica", "#prescricaonutricional", "#consultorionutricional", "#vidadenutricionista"],
 "alt": "Vídeo só com texto em serifa sobre fundo claro, no ritmo da voz: uma paciente contou do remédio da tireoide e a nutricionista não lembra se era antes ou depois do café na hora de montar o plano.",
}),
"r2": ("2026-11-12-trocar-o-arroz", [
 ("Ela pediu / pra trocar / o arroz. / E a troca levou / mais tempo / que a consulta.", {}),
 ("A Renata / não come arroz / à noite, / e pediu batata / no lugar.", {}),
 ("Parece / uma troca só. / Conta comigo.", {}),
 ("A batata muda / a quantidade,", {"n": 1}),
 ("que muda / o carboidrato / do dia,", {"n": 2}),
 ("que muda / o lanche da tarde,", {"n": 3}),
 ("e como ela treina / à noite, / muda o jantar / também.", {"n": 4}),
 ("Aí você confere / na tabela, / e refaz.", {}),
 ("Uma troca. / +O plano inteiro / +de **__novo__**.", {"fundo": "escuro"}),
] + FECHO, {
 "densidade": "explicativa",
 "instagram": "Ela pediu batata no lugar do arroz. Parece uma troca só.\n\nMas mexe na quantidade, no carboidrato do dia, no lanche e no jantar de quem treina à noite.\n\nVocê também tem esse problema? A gente quer resolver isso. Estamos selecionando poucas nutricionistas para testar o que estamos construindo: chama a gente no direct.\n\nQuantas coisas uma troca muda no seu plano? Comenta o número.",
 "hashtags": ["#nutricionista", "#prescricaonutricional", "#planoalimentar", "#consultorionutricional", "#vidadenutricionista"],
 "alt": "Vídeo só com texto em serifa sobre fundo claro, no ritmo da voz: uma troca de arroz por batata pedida pela paciente obriga a nutricionista a refazer quatro partes do plano, contadas de um a quatro na tela.",
}),
}

limpa = lambda s: re.sub(r"\{[^}]*\}", "", s).replace("**", "").replace("__", "").lstrip("+")
palavras = lambda s: [w for w in limpa(s).split() if re.search(r"\w", w)]

def brief(r):
    nome, frases, leg = TELAS[r]
    vo = json.load(open(f"assets/audio/{r}/voz.frases.json"))["vo"]
    assert len(vo) == len(frases), f"{r}: {len(vo)} frases na voz, {len(frases)} no brief"
    telas, g = [], 0
    for (spec, op), v in zip(frases, vo):
        W = v["w"]; k = 0; partes = [p.strip() for p in spec.split(" / ")]
        for p in partes:
            n = len(palavras(p)); at = W[k][1] if n else (telas[-1]["at"] + .4)
            if p.startswith("+") and telas:
                ant = telas[-1]; t = dict(ant, at=round(at - .03, 3), linhas=ant["linhas"] + [p[1:]], novo=len(ant["linhas"]))
                if ant.get("grupo") is None: g += 1; ant["grupo"] = g; t["grupo"] = g
                t.pop("logoAt", None)
            else:
                t = {"at": round(at - .03, 3), "linhas": [p], "novo": 0, "fundo": op.get("fundo", "claro")}
                if "n" in op: t["n"] = op["n"]; t["nNovo"] = p == partes[0]
            if op.get("logo"): t["logo"] = True
            telas.append(t); k += n
        assert k == len(W), f"{r}: '{spec}' tem {k} palavras e a voz {len(W)} ({[w[0] for w in W]})"
    telas[0]["at"] = 0
    # o número fica parado nas telas seguintes da mesma frase; logo entra na última tela
    dur = round(vo[-1]["end"] + 1.4, 2)
    b = {"duration": dur, "fps": 30, "voz": json.load(open(f"assets/audio/{r}/voz.frases.json"))["voz"], "roteiro": r,
         "vo": [{"at": v["at"], "end": v["end"], "text": v["text"]} for v in vo], "telas": telas, "legenda": leg}
    p = Path(f"briefs/reels-tipografia/{nome}.json"); p.parent.mkdir(parents=True, exist_ok=True)
    json.dump(b, open(p, "w"), ensure_ascii=False, indent=1); print(p, dur, "s,", len(telas), "telas")

for r in (sys.argv[1:] or TELAS): brief(r)
