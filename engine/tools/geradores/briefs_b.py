"""Briefs do templates/reels-broll (07/11/2026): edição no estilo da referência do Diego (docs/padrao-edicao-broll.md).

  python engine/tools/geradores/briefs_b.py

Tempo de cada palavra: Parakeet sobre a narração inteira (sem depender do corte em frases), em
assets/audio/<r>/voz.palavras.json (gerado aqui na primeira vez). A legenda consome as palavras na ordem da fala.
Bloco: linhas separadas por " | ", cada uma "nivel:texto" (setup, titulo, destaque). **musgo**, **__musgo com traço__**.
A contagem de palavras de cada bloco tem que bater com a fala; pula(n) consome palavras sem mostrar.
"""
import json, os, re, sys
from pathlib import Path

PK = os.path.expanduser("~/tts-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/")
V = "assets/acervo/video/pexels/"; F = "assets/acervo/foto/pexels/"

def palavras_voz(r, troca=()):
    p = Path(f"assets/audio/{r}/voz.palavras.json")
    if p.exists(): return json.load(open(p))
    import soundfile as sf, sherpa_onnx, scipy.signal as ss
    a, sr = sf.read(f"assets/audio/{r}/voz.wav"); a = a if a.ndim == 1 else a.mean(1)
    rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=PK + "encoder.int8.onnx", decoder=PK + "decoder.int8.onnx",
          joiner=PK + "joiner.int8.onnx", tokens=PK + "tokens.txt", model_type="nemo_transducer", num_threads=4)
    s = rec.create_stream(); s.accept_waveform(16000, ss.resample_poly(a, 160, sr // 100).astype("float32")); rec.decode_stream(s)
    rw = []
    for tok, ts in zip(s.result.tokens, s.result.timestamps):
        if tok.startswith(" ") or not rw: rw.append([tok.strip(), round(float(ts), 2)])
        else: rw[-1][0] += tok
    rw = [w for w in rw if re.search(r"\w", w[0])]
    J = {"fonte": "Parakeet TDT 0.6b v3 (sherpa-onnx), narração inteira", "dur": round(len(a) / sr, 2), "w": rw}
    json.dump(J, open(p, "w"), ensure_ascii=False, indent=0); return J

class B:
    def __init__(s, r, juntar=()):
        s.r = r; J = palavras_voz(r); s.dur_voz = J["dur"]; w = J["w"]
        # "para a" lido como "pra": junta para a legenda bater com a fala
        out, i = [], 0
        while i < len(w):
            if w[i][0].lower() == "para" and i + 1 < len(w) and w[i + 1][0].lower() == "a" and i in juntar: out.append(["pra", w[i][1]]); i += 2; continue
            out.append(w[i]); i += 1
        s.w = out; s.k = 0; s.cenas = []; s.sfx = []
    def t(s, k=None): return s.w[s.k if k is None else k][1]
    def pula(s, n): s.k += n
    LEG = ("texto", "linha", "pergunta", "marca", "conclui")
    def som(s, at, tipo, g, gap=.35):
        """Som de legenda: no máximo um a cada `gap` s."""
        if all(abs(at - e["at"]) > gap for e in s.sfx if e["type"] in s.LEG): s.sfx.append({"at": round(max(0, at), 3), "type": tipo, "g": g})
    def bloco(s, spec, at=None):
        linhas = []
        for part in spec.split(" | "):
            n, txt = part.split(":", 1)
            toks = txt.split(); p = []; em = 0
            for tk in toks:
                if tk.startswith("-") and len(tk) > 1: s.k += 1; continue   # falada, mas fora da tela (legenda enxuta)
                k = 2 if tk.startswith("**__") else 1 if tk.startswith("**") else em
                raw = tk.replace("**", "").replace("__", "")
                p.append([raw, round(s.t() - .02, 3), k] if k else [raw, round(s.t() - .02, 3)]); s.k += 1
                if tk.startswith("**") and not tk.endswith("**"): em = k
                if tk.endswith("**"): em = 0
            linhas.append({"n": n, "p": p})
            # som de legenda por tipo de destaque (Diego, 07/11 14:33; docs/padrao-edicao-broll.md): palavra comum entra
            # seca; linha grande ganha um sopro baixo; palavra em musgo, um pop; "?" em musgo, pop duplo; traço, sopro + pop tonal
            if n in ("titulo", "destaque") and p and not any(l["n"] in ("titulo", "destaque") for l in linhas[:-1]):
                s.som(p[0][1] + .02, "linha", .22)
            runs = [x for j, x in enumerate(p) if len(x) > 2 and (j == 0 or len(p[j - 1]) < 3)]
            if n in ("titulo", "destaque"):
                for x in runs:
                    fim = next((y for y in p[p.index(x):] if len(y) > 2 and y[0].endswith("?")), None)
                    s.som(x[1] + .02, "pergunta" if fim is not None and fim is x else "texto", .5)
                    if x[2] == 2: s.sfx.append({"at": round(x[1] + .19, 3), "type": "marca", "g": .3}); s.sfx.append({"at": round(x[1] + .55, 3), "type": "conclui", "g": .4})
        b = {"linhas": linhas}
        if at is not None: b["at"] = round(at, 3)
        return b
    def cena(s, **c):
        if s.cenas: s.cenas[-1]["ate"] = round(c["de"], 3)
        c["de"] = round(c["de"], 3); s.cenas.append(c)
        e = c.get("entra"); d = c["de"]
        if e == "flash": s.sfx.append({"at": max(0, d - .12), "type": "whoosh", "g": .35, "d": .3})
        if e == "mergulho": s.sfx.append({"at": max(0, d - .05), "type": "thump", "g": .55})
        if e == "fusao": s.sfx.append({"at": max(0, d - .1), "type": "whoosh", "g": .3, "d": .7})
        if c.get("fundo") == "musgo": s.sfx.append({"at": d, "type": "thump", "g": .45})
        for g in ([c["giro"]] if isinstance(c.get("giro"), dict) else c.get("giro") or []): s.sfx.append({"at": g.get("at", d), "type": "pop", "g": .35, "st": 3})
        for i, p in enumerate((c.get("obj") or {}).get("itens", [])): s.sfx.append({"at": p["at"], "type": "pop", "g": .5, "st": i})
        if (c.get("obj") or {}).get("tipo") == "polaroide": s.sfx.append({"at": c["obj"].get("at", d) + .32, "type": "clack", "g": .25})
        return c
    def salvar(s, nome, legenda, logo_at, extra=None, fim=None, voz="ElevenLabs · Fernanda"):
        assert s.k == len(s.w), f"{s.r}: legenda usou {s.k} de {len(s.w)} palavras ({s.w[s.k:][:5]})"
        outros = [e["at"] for e in s.sfx if e["type"] not in s.LEG + ("tick",)]
        s.sfx = [e for e in s.sfx if e["type"] not in ("texto", "linha", "pergunta") or all(abs(e["at"] - o) > .45 for o in outros)]
        dur = round(max(s.dur_voz + 1.4, fim or 0), 2); s.cenas[-1]["ate"] = dur
        b = {"duration": dur, "fps": 30, "voz": voz, "roteiro": s.r, "segments": [], "sfx": s.sfx,
             "vo": [{"at": s.w[0][1], "end": s.dur_voz, "text": " ".join(x[0] for x in s.w)}],
             "cenas": s.cenas, "logo": {"at": round(logo_at, 3)}, "legenda": legenda, **(extra or {})}
        p = Path(f"briefs/reels-broll/{nome}.json"); p.parent.mkdir(parents=True, exist_ok=True)
        json.dump(b, open(p, "w"), ensure_ascii=False, indent=1); print(p, dur, "s,", len(s.cenas), "cenas")

M = {  # mídia por cena (briefs/reels-broll/*.midia.md); trocar pelo que vier do banco
    "c01": V + "escrita-noite.webm", "c02": F + "15774255.jpg", "c03": V + "caneta-papel.webm", "c03b": V + "janela-sol.webm",
    "c05": V + "abajur.webm", "c07": V + "pratos-mesa.webm", "c08": V + "caderno-anotacao.webm", "c09": V + "luminaria.webm",
    "c11": [F + "12899142.jpg", F + "30215680.jpg", F + "5473879-jpg.jpg"]}
MP = Path("assets/acervo/midia-cafe-v2.json")
if MP.exists(): M.update(json.load(open(MP)))

def r1():
    b = B("r1", juntar={22})
    tp = lambda *bl: {"pos": "topo", "blocos": list(bl)}
    ct = lambda *bl: {"pos": "centro", "blocos": list(bl)}
    # 1. gancho: o comprimido na mão, em tela cheia tingida de musgo, frase grande já no primeiro quadro
    b1 = b.bloco("titulo:Ela falou | titulo:do **remédio** -que -toma.", at=0); b1["linhas"][0]["p"][0][1] = -1
    b.cena(de=0, fundo="video", src=M["c01"], texto=ct(b1))
    # 2. a dúvida: flash para o papel, a polaroide do café com o comprimido cai
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "polaroide", "src": M["c02"], "legenda": "café da manhã", "rot": -3, "at": d + .05},
           texto=tp(b.bloco("setup:-só não lembro | titulo:-se -era antes ou depois | destaque:do **__café.__**")))
    # 3. o que ela contou (consulta) e o treino cedo
    d = b.t() - .1
    b.cena(de=d, fundo="escuro", obj={"tipo": "encaixe", "src": M["c03"], "tag": "na consulta", "pos": "50% 18%"},
           texto=tp(b.bloco("setup:a Marina contou | titulo:-que -toma remédio pra **tireoide**")))
    d = b.t() - .1
    b.cena(de=d, fundo="escuro", obj={"tipo": "encaixe", "src": M["c03b"], "tag": "antes do trabalho"},
           texto=tp(b.bloco("setup:-todo -dia, -e treina | titulo:antes do **trabalho.**")))
    # 4. a anotação: folha de verdade sendo escrita, "remédio" no canto e circulado
    d = b.t() - .1; tr = b.t(b.k + 3)
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "nota", "linhas": [{"txt": "Marina", "at": d + .3, "d": .35}, {"txt": "almoça fora", "at": d + .6, "d": .5},
                                                                               {"txt": "treina cedo", "at": d + 1.0, "d": .4}],
                                                     "canto": {"txt": "remédio", "at": tr, "d": .4}, "anel": tr + .5},
           texto=tp(b.bloco("setup:você anotou | titulo:-o -remédio, no canto | titulo:da **folha.**")))
    b.sfx.append({"at": tr, "type": "caneta", "g": .35})
    # 5. o plano aberto: mergulho no escuro
    d = b.t() - .08
    b.cena(de=d, entra="mergulho", fundo="escuro", obj={"tipo": "encaixe", "src": M["c05"], "tag": "o plano dela", "at": d + .1},
           texto=tp(b.bloco("setup:agora | titulo:o plano dela | destaque:-está **aberto.**")))
    # 6. a pergunta, no musgo: duas pílulas
    d = b.t() - .1; ta, tb = b.t(b.k + 2), b.t(b.k + 5)
    b.cena(de=d, fundo="musgo", obj={"tipo": "pilulas", "itens": [{"txt": "antes do café", "at": ta, "y": 860, "x": -70, "rot": -3},
                                                                 {"txt": "depois do café", "at": tb, "y": 1040, "x": 60, "rot": 2, "clara": True}]},
           texto=tp(b.bloco("setup:e aí, | titulo:antes do café?"), b.bloco("titulo:ou **depois?**")))
    # 7. muda o café inteiro
    d = b.t() - .1
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "encaixe", "src": M["c07"], "tag": "café da manhã"},
           texto=tp(b.bloco("setup:isso muda | titulo:o café da manhã | destaque:**__inteiro.__**")))
    # 8. a resposta ficou na consulta: a cadeira vazia
    d = b.t() - .1
    b.cena(de=d, fundo="escuro", obj={"tipo": "encaixe", "src": M["c08"], "tag": "depois da consulta"},
           texto=tp(b.bloco("setup:-e -a resposta | titulo:ficou na **consulta.**")))
    # 9. a virada: fusão para a saída dela, tingida
    d = b.t() - .15
    b.cena(de=d, entra="fusao", fundo="video", src=M["c09"],
           texto=ct(b.bloco("titulo:Ela contou."), b.bloco("setup:só não chegou | titulo:até o **__plano.__**")))
    # 10. fecho
    d = b.t() - .1
    b.sfx.append({"at": round(d - 1.6, 3), "type": "riser", "g": .3, "d": 1.6})  # riser só antes da virada (estudo de som)
    b.cena(de=d, entra="mergulho", fundo="claro",
           texto=ct(b.bloco("titulo:Você também | titulo:tem esse | destaque:**problema?**"), b.bloco("setup:a gente quer | titulo:resolver **isso.**")))
    d = b.t() - .08; tt = [b.t(b.k + i) for i in (3, 4, 5)]
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "polaroides", "itens": [
               {"src": M["c11"][0], "at": tt[0], "x": 50, "y": 790, "rot": -5}, {"src": M["c11"][1], "at": tt[1], "x": 330, "y": 750, "rot": 3},
               {"src": M["c11"][2], "at": tt[2], "x": 600, "y": 820, "rot": -2}]},
           texto=tp(b.bloco("setup:-a -gente -está selecionando | titulo:**poucas** nutricionistas"),
                    b.bloco("titulo:pra **testar.** -o -que -estamos -construindo.")))
    b.sfx += [{"at": x + .32, "type": "clack", "g": .22} for x in tt]
    # 12. convite: "Quer testar?" grande no centro; depois o direct do Instagram de verdade, inteiro na área visível
    #     (y 230 a 1415), "Quero testar" digitado e enviado; o celular sai e a logo fica no centro.
    d = b.t() - .08; b1 = b.bloco("titulo:Quer **testar?**"); tp_ = b.t() - .15; b1["ate"] = round(tp_, 3)
    td = b.t(b.k + 1) + .05; te = b.t(b.k + 4) + .35; b.pula(5); sai = te + .75; lg = sai + .25
    b.cena(de=d, fundo="musgo", obj={"tipo": "direct", "texto": "Quero testar", "digita": [td, td + .75], "envia": te, "at": tp_, "sai": sai, "top": 230, "w": 560},
           texto={"pos": "centro", "blocos": [b1]})
    b.sfx += [{"at": td + i * .07, "type": "tick", "g": .18} for i in range(11)] + [{"at": te, "type": "notif", "g": .45}, {"at": sai, "type": "whoosh", "g": .3, "d": .4}]
    leg = dict(LEG.get("r1", {}))
    if leg: leg["instagram"] = leg["instagram"].replace("E você, lembraria? Comenta A ou B. Sem chutar.", "E você, lembraria? Comenta antes ou depois.")
    leg["alt"] = ("Vídeo com fundo de papel quadriculado, cenas no escuro e vídeos em moldura branca, texto em serifa entrando no tempo da voz: "
                  "uma paciente contou do remédio da tireoide e a nutricionista não lembra se era antes ou depois do café na hora de montar o plano.")
    b.salvar("2026-11-07-antes-ou-depois-do-cafe-broll", leg, lg, extra={"logo": {"at": round(lg, 3), "y": 880, "fs": 104}}, fim=lg + 1.6)

FP = "assets/acervo/foto/pexels/"; VP = "assets/acervo/video/pexels/"

def PLANO_JULIA(grifa, at=-1):
    """Plano alimentar entregável (objeto `plano`, Diego 07/11 15:03): referência para os próximos planos em cena."""
    return {"tipo": "plano", "at": at, "nome": "Júlia", "rotulo": "semana 1", "sub": "Plano individual · revisão em 30 dias",
            "refeicoes": [{"titulo": "Café da manhã", "nota": "refeição 1", "itens": [
                              {"txt": "Ovo mexido", "qtd": "2 unidades <em>· 100 g</em>", "ic": "ovo"},
                              {"txt": "Pão integral", "qtd": "2 fatias <em>· 50 g</em>", "ic": "pao"},
                              {"txt": "Leite integral", "qtd": "1 copo <em>· 200 ml</em>", "ic": "copo", "grifa": grifa},
                              {"txt": "Mamão", "qtd": "1 fatia <em>· 150 g</em>", "ic": "fruta"}],
                           "obs": "<b>Pode trocar:</b> pão integral por tapioca (40 g)."}]}
def r2():
    """"O plano dela tem leite" (07/11 14:40): 25-30 s, gancho de uma frase com corte seco, Will narra e Roberta é a nutri."""
    b = B("r2")
    tp = lambda *bl: {"pos": "topo", "blocos": list(bl)}
    ct = lambda *bl: {"pos": "centro", "blocos": list(bl)}
    W = lambda i: b.w[i][1]
    # 1. gancho (Will): a folha do plano já no quadro 1, "1 copo de leite" circulado quando ele diz "leite"; impacto no quadro 1
    b1 = b.bloco("titulo:O plano dela | destaque:tem **leite.**", at=0)
    for x in b1["linhas"][0]["p"]: x[1] = -1   # a primeira linha já está escrita no quadro 1
    b.cena(de=0, fundo="escuro", obj=PLANO_JULIA(grifa=W(4) - .05),
           giro={"src": FP + "leite-copo-garrafa-mesa-5946733.jpg", "at": W(4) - .05, "x": 780, "y": 575, "w": 175, "rot": 8, "pos": "30% 60%"}, texto={**tp(b1), "top": 240, "altura": 330})
    b.sfx += [{"at": 0.02, "type": "thump", "g": .5}]
    # 2. corte seco (flash) para a Júlia falando na consulta; o copo de leite gira no canto
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "encaixe", "src": VP + "conversa-mesa-mulher-falando-10374303.webm", "tag": "a Júlia", "from": 1.0, "pos": "60% 30%"},
           giro={"src": FP + "leite-copo-garrafa-mesa-5946733.jpg", "at": W(11) - .05, "pos": "30% 60%"},
           texto=tp(b.bloco("setup:e a Júlia te contou | titulo:que **leite** estufa.")))
    # 3. a terceira do dia: três fichas caem, a Júlia é a terceira
    d = b.t() - .1; tt = [W(14) + .05, W(17) - .1, W(19)]
    b.cena(de=d, fundo="escuro", obj={"tipo": "polaroides", "itens": [
               {"src": FP + "retrato-mulher-negra-sueter-branco-32222185.jpg", "at": tt[0], "x": 60, "y": 800, "rot": -6},
               {"src": FP + "retrato-mulher-idosa-sorrindo-16852335.jpg", "at": tt[1], "x": 610, "y": 770, "rot": 5},
               {"src": FP + "julia-conversa-still-10374303.jpg", "at": tt[2], "x": 335, "y": 820, "rot": -2, "legenda": "Júlia"}]},
           texto=tp(b.bloco("setup:-foi no meio da consulta, | titulo:a **terceira** do dia.")))
    b.sfx += [{"at": x + .32, "type": "clack", "g": .22} for x in tt]
    # 4. depois dela, mais quatro: fichas empilham por cima, um pop por ficha subindo meio tom
    d = b.t() - .1; t4 = [d + .2 + i * .32 for i in range(4)]
    fotos = ["retrato-mulher-cachos-camisa-xadrez-14603125", "retrato-mulher-ruiva-fundo-bege-8727454",
             "retrato-mulher-trancas-oculos-31062143", "retrato-mulher-oculos-jaqueta-jeans-16937143"]
    pos = [(90, 780, -7), (560, 760, 6), (180, 900, 3), (470, 880, -4)]
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "polaroides", "itens": [
               {"src": FP + f + ".jpg", "at": t, "x": x, "y": y, "rot": r} for f, t, (x, y, r) in zip(fotos, t4, pos)]},
           texto=tp(b.bloco("setup:depois dela, | titulo:vieram mais **quatro.**")))
    b.sfx += [{"at": t + .3, "type": "pop", "g": .4, "st": i} for i, t in enumerate(t4)]
    # 5. na hora do plano: a ficha de anotação da consulta (impressa, preenchida à mão), quase vazia; "leite" no canto, circulado
    d = b.t() - .08; tl = W(39) - .05
    b.cena(de=d, entra="mergulho", fundo="escuro", obj={"tipo": "ficha", "rotulo": "consulta de hoje", "campos": [
               {"rot": "Paciente", "val": "Júlia", "at": d + .25, "d": .3}, {"rot": "Ordem", "val": "3ª do dia", "at": d + .55, "d": .35},
               {"rot": "Queixa"}, {"rot": "Rotina"}, {"rot": "Restrições"}],
               "canto": {"txt": "leite", "at": tl - .1, "d": .3}, "anel": tl + .15},
           texto={**tp(b.bloco("setup:na hora do plano, | titulo:só sobrou | titulo:uma **palavra.** -no -canto -da -folha"),
                       b.bloco("destaque:**__leite.__**")), "top": 240, "altura": 360})
    b.sfx += [{"at": d + .25, "type": "caneta", "g": .25, "d": .3}, {"at": d + .55, "type": "caneta", "g": .25, "d": .35}, {"at": tl - .1, "type": "caneta", "g": .35, "d": .3}]
    # 6. a dúvida (Roberta, pensamento da nutri): cartão com as duas opções alinhadas; o foco alterna entre elas e nenhuma fica marcada
    d = b.t() - .1; ta, tb = W(40), W(43); fl = [tb + .38 + i * .17 for i in range(4)]
    b.cena(de=d, fundo="musgo", obj={"tipo": "duvida", "rotulo": "Leite · na hora de prescrever", "opcoes": [
               {"txt": "Intolerância", "sub": "tira o leite e troca por sem lactose", "at": ta + .05},
               {"txt": "Só não gosta", "sub": "troca por outro lácteo que ela aceite", "at": tb}], "alt": fl, "solta": fl[-1] + .17, "q": W(45)},
           texto={**tp(b.bloco("titulo:**intolerância?**"), b.bloco("setup:ou ela | titulo:só não **gosta?**")), "top": 240, "altura": 400})
    b.sfx += [{"at": ta + .05, "type": "pop", "g": .4, "st": 0}, {"at": tb, "type": "pop", "g": .4, "st": 2}] + [{"at": x, "type": "tick", "g": .22} for x in fl]
    # 7. ferroada: riser antes, mergulho no escuro, texto no centro
    d = b.t() - .1
    b.sfx.append({"at": round(d - 1.4, 3), "type": "riser", "g": .3, "d": 1.4})
    b.cena(de=d, entra="mergulho", fundo="escuro",
           texto=ct(b.bloco("titulo:Ela te **contou.**"), b.bloco("setup:quem não ficou sabendo | titulo:foi **__o plano.__**")))
    # 8. pergunta e intenção
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro",
           texto=ct(b.bloco("titulo:Você também | titulo:tem esse | destaque:**problema?**"), b.bloco("setup:a gente quer | titulo:resolver **isso.**")))
    # 9. convite: poucas nutricionistas; o copo de leite gira de novo no canto
    d = b.t() - .08
    b.cena(de=d, fundo="escuro", texto=ct(b.bloco("setup:e está chamando | titulo:**poucas** | titulo:nutricionistas | titulo:pra **testar.**")))
    # 10. direct: "Chama a gente no direct." com o celular inteiro na área útil; a logo fica no centro
    d = b.t() - .08; td = d + .45; te = td + 1.05; b.pula(5); sai = te + .7; lg = sai + .25
    b.cena(de=d, entra="flash", fundo="musgo", obj={"tipo": "direct", "texto": "Quero testar", "digita": [td, td + .75], "envia": te, "at": d, "sai": sai, "top": 230, "w": 560})
    b.sfx += [{"at": td + i * .07, "type": "tick", "g": .18} for i in range(11)] + [{"at": te, "type": "notif", "g": .45}, {"at": sai, "type": "whoosh", "g": .3, "d": .4}]
    leg = {"densidade": "explicativa",
           "instagram": ("O plano dela tem leite. E ela tinha contado, no meio da consulta, que leite estufa.\n\n"
                         "Depois dela vieram outras consultas, e na hora do plano sobrou uma palavra no canto da folha. "
                         "Você também tem esse problema? A gente quer resolver isso. Estamos chamando poucas nutricionistas "
                         "para testar o que estamos construindo: chama a gente no direct.\n\nO que fica no canto da sua folha? Comenta."),
           "hashtags": ["#nutricionista", "#nutricaoclinica", "#prescricaonutricional", "#consultorionutricional", "#vidadenutricionista"],
           "alt": ("Vídeo com fundo de papel quadriculado e cenas no escuro: a folha do plano com um copo de leite circulado, a paciente "
                   "falando na consulta, fichas de pacientes caindo e a anotação com a palavra leite no canto; termina no direct do Instagram.")}
    b.salvar("2026-11-07-o-plano-dela-tem-leite-broll", leg, lg, extra={"logo": {"at": round(lg, 3), "y": 880, "fs": 104}}, fim=lg + 1.6,
             voz="ElevenLabs · Will (narrador) e Roberta (a nutri)")

LEG = json.load(open(Path(__file__).parent / "legendas_t.json"))

if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parents[3])
    for f in (sys.argv[1:] or ["r1", "r2"]): globals()[f]()
