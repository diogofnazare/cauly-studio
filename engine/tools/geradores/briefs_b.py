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

def r3():
    """"Dez anos" (Diego, 07/11 15:33): 30-40 s só sobre a desordem. Paciente de dez anos chega e a nutri começa do zero;
    a informação está em lugares diferentes e se perde no tempo. Roberta é a nutri (gancho e desejo), Will narra."""
    b = B("r3")
    tp = lambda *bl: {"pos": "topo", "blocos": list(bl)}
    ct = lambda *bl: {"pos": "centro", "blocos": list(bl)}
    W = lambda i: b.w[i][1]
    # 1. gancho (Roberta): a ficha da Célia já no quadro 1, o campo "filha" vazio ganha um "?" quando ela diz "filha"
    b1 = b.bloco("titulo:Eu esqueci o nome | titulo:da **filha** dela.", at=0)
    for x in b1["linhas"][0]["p"]: x[1] = -1   # primeira linha já escrita no quadro 1
    tf = W(5)
    b.cena(de=0, fundo="escuro", obj={"tipo": "ficha", "rotulo": "consulta de hoje", "at": -1, "campos": [
               {"rot": "Paciente", "val": "Célia", "at": -1}, {"rot": "Desde", "val": "2016", "at": -1},
               {"rot": "Filha"}, {"rot": "Exames"}, {"rot": "Rotina"}],
               "canto": {"txt": "filha?", "at": tf + .1, "d": .35}, "anel": tf + .5},
           giro={"src": FP + "mae-filha-abracadas-piquenique-36393879.jpg", "at": tf, "x": 790, "y": 590, "w": 170, "rot": 8, "pos": "50% 30%"},
           texto={**tp(b1, b.bloco("setup:e ela é minha paciente | titulo:há **__dez anos.__**")), "top": 240, "altura": 360})
    b.sfx += [{"at": 0.02, "type": "thump", "g": .5}, {"at": tf + .1, "type": "caneta", "g": .3, "d": .35}]
    # 2. corte seco (flash) para a Célia na consulta
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "encaixe", "src": VP + "consulta-mulher-grisalha-blazer-mesa-8343831.webm", "tag": "a Célia", "from": .5, "pos": "40% 35%"},
           texto=tp(b.bloco("setup:a Célia senta, sorri | setup:e pergunta | titulo:se o **exame** melhorou.")))
    # 3. "aí começa a busca": mãos revirando papéis (b-roll só aqui, clima)
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="video", src=VP + "maos-folheando-papeis-pasta-7710454.webm", from_=0,
           texto=ct(b.bloco("titulo:aí começa | titulo:a **busca.**")))
    b.cenas[-1]["from"] = b.cenas[-1].pop("from_") + 1.0
    # 4. os três lugares: cartões tortos entram quando a voz os nomeia; a lupa passa de um para o outro
    d = b.t() - .1; te, ta, tc = W(30), W(35), W(46)
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "busca", "itens": [
               {"ic": "email", "tit": "No e-mail", "sub": "o exame de sangue", "at": te - .05, "x": 150, "y": 690, "rot": -2.5},
               {"ic": "audio", "tit": "Num áudio", "sub": "WhatsApp · a filha", "onda": True, "at": ta - .05, "x": 290, "y": 930, "rot": 2},
               {"ic": "caderno", "tit": "No caderno", "sub": "anotações antigas", "at": tc - .1, "x": 170, "y": 1190, "rot": -1.5}],
               "lupa": [{"at": W(33), "i": 0}, {"at": W(38), "i": 1}, {"at": W(47) + .1, "i": 2}]},
           texto={**tp(b.bloco("setup:o exame está | titulo:no **e-mail.**"), b.bloco("setup:a filha apareceu | titulo:num **áudio** -do -WhatsApp"),
                       b.bloco("setup:e o resto ficou | titulo:num **caderno** antigo.")), "top": 240, "altura": 380})
    b.sfx += [{"at": x + .3, "type": "tick", "g": .25} for x in (W(33), W(38), W(47) + .1)]
    # 5. a história se perdendo: anotações de anos diferentes empilham e uma a uma escorregam e somem
    d = b.t() - .08; tq = W(57)
    ap = [d + .15, W(50), W(52), W(53) + .1]
    b.cena(de=d, entra="mergulho", fundo="escuro", obj={"tipo": "perde", "itens": [
               {"ano": "2016 · primeira consulta", "txt": "filha: Marina", "at": ap[0], "y": 700, "rot": -3, "cai": tq - .55, "dx": -140, "gira": -16},
               {"ano": "2019", "txt": "ferritina baixa", "at": ap[1], "y": 860, "x": 230, "rot": 2.5, "cai": tq - .25},
               {"ano": "2022", "txt": "não gosta de peixe", "at": ap[2], "y": 1020, "x": 170, "rot": -1.5, "cai": tq + .05, "dx": -100},
               {"ano": "2024", "txt": "caminha cedo", "at": ap[3], "y": 1180, "x": 240, "rot": 3, "cai": tq + .3}]},
           texto={**tp(b.bloco("setup:-porque entre uma paciente | setup:e outra, | titulo:tudo vai se **perdendo.**")), "top": 240, "altura": 380})
    b.sfx += [{"at": tq - .55, "type": "whoosh", "g": .22, "d": .9}]
    # 6. dez anos de história, ficha zerada
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "ficha", "rotulo": "consulta de hoje", "campos": [
               {"rot": "Paciente", "val": "Célia", "at": d + .3, "d": .3}, {"rot": "Família"}, {"rot": "Exames"}, {"rot": "Rotina"}, {"rot": "Não gosta"}]},
           texto={**tp(b.bloco("setup:ela chega com | titulo:**dez anos** de história."), b.bloco("setup:e você começa | destaque:do **__zero.__**")), "top": 240, "altura": 360})
    b.sfx += [{"at": d + .3, "type": "caneta", "g": .25, "d": .3}]
    # 7. o desejo (Roberta): a mesma ficha, agora com o contexto inteiro, escrito campo a campo
    d = b.t() - .12; tw = [W(73), W(75), W(77), W(79), W(81)]
    b.cena(de=d, entra="fusao", fundo="claro", obj={"tipo": "ficha", "rotulo": "consulta de hoje", "campos": [
               {"rot": "Paciente", "val": "Célia · desde 2016", "at": d + .15, "d": .45}, {"rot": "Família", "val": "filha Marina", "at": tw[1], "d": .4},
               {"rot": "Exames", "val": "ferritina baixa", "at": tw[2], "d": .45}, {"rot": "Rotina", "val": "caminha cedo", "at": tw[3], "d": .4},
               {"rot": "Não gosta", "val": "peixe", "at": tw[4], "d": .3}]},
           texto={**tp(b.bloco("setup:seria tão bom ter | titulo:o **contexto clínico** | titulo:de cada paciente"),
                       b.bloco("setup:ali, na hora | titulo:da **__consulta.__**")), "top": 240, "altura": 380})
    b.sfx += [{"at": x, "type": "caneta", "g": .22, "d": .4} for x in [d + .15] + tw[1:]]
    # 8. pergunta e intenção
    d = b.t() - .08
    b.sfx.append({"at": round(d - 1.2, 3), "type": "riser", "g": .25, "d": 1.2})
    b.cena(de=d, entra="mergulho", fundo="escuro",
           texto=ct(b.bloco("titulo:Você também | titulo:sente **isso?**"), b.bloco("setup:a gente quer | titulo:**resolver.**")))
    # 9. convite
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", texto=ct(b.bloco("setup:e está chamando | titulo:**poucas** | titulo:nutricionistas | titulo:pra **testar.**")))
    # 10. direct
    d = b.t() - .08; td = d + .45; te = td + 1.05; b.pula(5); sai = te + .7; lg = sai + .25
    b.cena(de=d, entra="flash", fundo="musgo", obj={"tipo": "direct", "texto": "Quero testar", "digita": [td, td + .75], "envia": te, "at": d, "sai": sai, "top": 230, "w": 560})
    b.sfx += [{"at": td + i * .07, "type": "tick", "g": .18} for i in range(11)] + [{"at": te, "type": "notif", "g": .45}, {"at": sai, "type": "whoosh", "g": .3, "d": .4}]
    leg = {"densidade": "explicativa",
           "instagram": ("Dez anos de paciente, e o nome da filha dela não veio na hora.\n\n"
                         "O exame está no e-mail, a conversa sobre a família num áudio do WhatsApp, o resto num caderno antigo. "
                         "Entre uma paciente e outra, a história vai ficando pelo caminho, e cada consulta começa do zero.\n\n"
                         "Você também sente isso? A gente quer resolver. Estamos chamando poucas nutricionistas "
                         "para testar: chama a gente no direct.\n\nOnde fica a história das suas pacientes hoje? Comenta."),
           "hashtags": ["#nutricionista", "#nutricaoclinica", "#consultorionutricional", "#vidadenutricionista", "#atendimentonutricional"],
           "alt": ("Vídeo com fundo de papel e cenas no escuro: a ficha da paciente com o campo da filha vazio, a paciente na consulta, "
                   "mãos revirando papéis, cartões de e-mail, áudio e caderno com uma lupa passando, anotações de anos diferentes "
                   "caindo e a ficha preenchida por inteiro; termina no direct do Instagram.")}
    b.salvar("2026-11-07-dez-anos-broll", leg, lg, extra={"logo": {"at": round(lg, 3), "y": 880, "fs": 104}}, fim=lg + 1.6,
             voz="ElevenLabs · Roberta (a nutri) e Will (narrador)")

def PLANO_BRUNA(rotulo="semana 1", at=-1):
    return {"tipo": "plano", "at": at, "rotulo": rotulo, "nome": "Bruna", "sub": "Plano individual · revisão em 30 dias", "refeicoes": [
        {"titulo": "Café da manhã", "nota": "todos os dias", "itens": [
            {"ic": "copo", "txt": "Iogurte natural", "qtd": "1 pote <em>·</em> 170 g"},
            {"ic": "xicara", "txt": "Aveia em flocos", "qtd": "2 colheres <em>·</em> 30 g"},
            {"ic": "fruta", "txt": "Morango", "qtd": "10 unidades <em>·</em> 120 g"},
            {"ic": "xicara", "txt": "Café coado", "qtd": "1 xícara <em>·</em> 100 ml"}],
         "obs": "<b>Pode trocar:</b> morango por mamão (150 g)"}]}

def r4():
    """"A frase da porta" (Diego, 07/11 16:25; roteiro revisado em 3 rodadas pelo revisor-de-roteiro): a Bruna conta na porta
    que está tentando engravidar; a frase se perde entre uma paciente e outra; o plano sai sem ela. Roberta é a nutri, Will narra."""
    b = B("r4")
    tp = lambda *bl: {"pos": "topo", "blocos": list(bl)}
    ct = lambda *bl: {"pos": "centro", "blocos": list(bl)}
    W = lambda i: b.w[i][1]
    # 1. gancho (Roberta): o plano da Bruna, bonito e completo, já no quadro 1 (a ironia do "como se não soubesse")
    b1 = b.bloco("titulo:A Bruna me contou | titulo:que está tentando | destaque:**engravidar.**", at=0)
    for x in b1["linhas"][0]["p"]: x[1] = -1
    b.cena(de=0, fundo="escuro", obj=PLANO_BRUNA(),
           texto={**tp(b1, b.bloco("setup:e montei o plano dela | titulo:como se **__não soubesse.__**")), "top": 240, "altura": 360})
    b.sfx += [{"at": 0.02, "type": "thump", "g": .5}]
    # 2. a porta: ela sai de bolsa no ombro (b-roll encaixado)
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "encaixe", "src": VP + "porta-mulher-bolsa-ombro-saindo-12909804.webm", "tag": "a Bruna", "from": 1.0, "pos": "50% 22%"},
           texto=tp(b.bloco("setup:ela contou na porta, | titulo:de **bolsa** no ombro.")))
    # 3. a próxima, e a outra: duas pacientes caem por cima
    d = b.t() - .1; tt = [W(28) - .05, W(31) - .05]
    b.cena(de=d, fundo="escuro", obj={"tipo": "polaroides", "itens": [
               {"src": FP + "retrato-mulher-cachos-camisa-xadrez-32506651.jpg", "at": tt[0], "x": 70, "y": 790, "rot": -6},
               {"src": FP + "retrato-mulher-morena-vestido-florido-33406785.jpg", "at": tt[1], "x": 560, "y": 760, "rot": 5}]},
           texto=tp(b.bloco("setup:aí entrou | titulo:a **próxima,** | titulo:e a **outra.**")))
    b.sfx += [{"at": x + .32, "type": "clack", "g": .22} for x in tt]
    # 4. na hora do plano: a ficha da consulta preenchida, menos o que ela disse na porta
    d = b.t() - .08
    b.cena(de=d, entra="mergulho", fundo="escuro", obj={"tipo": "ficha", "rotulo": "consulta de hoje", "campos": [
               {"rot": "Paciente", "val": "Bruna", "at": d + .2, "d": .3}, {"rot": "Rotina", "val": "trabalha em casa", "at": d + .5, "d": .45},
               {"rot": "Não gosta", "val": "peixe", "at": d + .95, "d": .3}, {"rot": "Observações", "falta": W(41)}]},
           texto={**tp(b.bloco("setup:quando fui montar o plano, | titulo:a **frase da porta** | titulo:tinha **__sumido.__**")), "top": 240, "altura": 380})
    b.sfx += [{"at": x, "type": "caneta", "g": .22, "d": .3} for x in (d + .2, d + .5, d + .95)] + [{"at": W(41), "type": "tick", "g": .3}]
    # 5. o retorno: a Bruna conta de novo (balão com a frase)
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "polaroide", "src": FP + "retrato-mulher-cachos-cerca-madeira-17483568.jpg", "legenda": "Bruna · retorno", "rot": -3},
           fala={"txt": "“Ah, e eu tô tentando engravidar.”", "at": W(49) - .05, "x": 120, "y": 1170, "w": 700},
           texto=tp(b.bloco("setup:só voltou | titulo:no **retorno,**"), b.bloco("setup:quando ela contou | titulo:de **novo.**")))
    b.sfx += [{"at": W(49) - .05, "type": "pop", "g": .4, "st": 2}]
    # 6. o custo: o mesmo plano, em uso, que não sabe
    d = b.t() - .1
    b.cena(de=d, entra="fusao", fundo="claro", obj=PLANO_BRUNA("em uso desde a consulta", at=d),
           texto={**tp(b.bloco("setup:-até -lá, a Bruna seguiu | titulo:um plano feito pra quem | titulo:**não tenta** engravidar.")), "top": 240, "altura": 380})
    # 7. o desejo (Roberta): a ficha inteira, com a frase da porta escrita e grifada
    d = b.t() - .15
    b.sfx.append({"at": round(d - 1.2, 3), "type": "riser", "g": .25, "d": 1.2})
    tf = W(81)
    b.cena(de=d, entra="mergulho", fundo="escuro", obj={"tipo": "ficha", "rotulo": "consulta de hoje", "at": d, "campos": [
               {"rot": "Paciente", "val": "Bruna", "at": -1}, {"rot": "Rotina", "val": "trabalha em casa", "at": -1},
               {"rot": "Não gosta", "val": "peixe", "at": -1},
               {"rot": "Observações", "val": "tentando engravidar", "fs": 50, "at": tf - .1, "d": .6, "grifa": tf + .6}]},
           texto={**tp(b.bloco("setup:seria tão bom ter o | titulo:**contexto clínico** | titulo:de cada paciente | setup:na hora do plano."),
                       b.bloco("titulo:até a **__frase da porta.__**")), "top": 240, "altura": 380})
    b.sfx += [{"at": tf - .1, "type": "caneta", "g": .3, "d": .6}, {"at": tf + .6, "type": "marca", "g": .3}]
    # 8. pergunta e intenção
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro",
           texto=ct(b.bloco("titulo:Você também | titulo:tem esse | destaque:**problema?**"), b.bloco("setup:a gente quer | titulo:resolver **isso.**")))
    # 9. convite
    d = b.t() - .08
    b.cena(de=d, fundo="escuro", texto=ct(b.bloco("setup:e está chamando | titulo:**poucas** | titulo:nutricionistas | titulo:pra **testar.**")))
    # 10. direct
    d = b.t() - .08; td = d + .45; te = td + 1.05; b.pula(5); sai = te + .7; lg = sai + .25
    b.cena(de=d, entra="flash", fundo="musgo", obj={"tipo": "direct", "texto": "Quero testar", "digita": [td, td + .75], "envia": te, "at": d, "sai": sai, "top": 230, "w": 560})
    b.sfx += [{"at": td + i * .07, "type": "tick", "g": .18} for i in range(11)] + [{"at": te, "type": "notif", "g": .45}, {"at": sai, "type": "whoosh", "g": .3, "d": .4}]
    leg = {"densidade": "explicativa",
           "instagram": ("A Bruna contou na porta, de bolsa no ombro, que está tentando engravidar. Aí entrou a próxima paciente, e a outra.\n\n"
                         "Na hora do plano, a frase da porta tinha sumido. Você também tem esse problema? A gente quer resolver isso. "
                         "Estamos chamando poucas nutricionistas para testar: chama a gente no direct.\n\n"
                         "Qual foi a última frase da porta que você quase perdeu? Comenta."),
           "hashtags": ["#nutricionista", "#nutricaoclinica", "#consultorionutricional", "#vidadenutricionista", "#prescricaonutricional"],
           "alt": ("Vídeo com fundo de papel e cenas no escuro: o plano alimentar da Bruna, ela saindo pela porta de bolsa no ombro, "
                   "fotos de outras pacientes caindo, a ficha da consulta com o campo de observações vazio, a Bruna no retorno dizendo que "
                   "está tentando engravidar e a ficha completa com a frase grifada; termina no direct do Instagram.")}
    b.salvar("2026-11-07-a-frase-da-porta-broll", leg, lg, extra={"logo": {"at": round(lg, 3), "y": 880, "fs": 104}}, fim=lg + 1.6,
             voz="ElevenLabs · Roberta (a nutri) e Will (narrador)")

def PLANO_ALMOCO(nome, sub, itens, obs, rotulo="semana 1", at=-1, troca=None, obsGrifa=None, obsTag=None):
    o = {"tipo": "plano", "at": at, "rotulo": rotulo, "nome": nome, "sub": sub, "refeicoes": [
        {"titulo": "Almoço", "nota": "todos os dias", "itens": itens, "obs": obs}]}
    if troca: o["troca"] = troca
    if obsGrifa is not None: o["refeicoes"][0]["obsGrifa"] = obsGrifa
    if obsTag: o["refeicoes"][0]["obsTag"] = obsTag
    return o

def r5():
    """"O plano da Carla" (07/11 18:24, dor B; roteiro revisado em 2 rodadas): para ganhar tempo a nutri parte do plano de uma
    paciente parecida e passa a tarde tirando a outra de dentro dele. Roberta é a nutri, Will narra."""
    b = B("r5", juntar=())
    tp = lambda *bl: {"pos": "topo", "blocos": list(bl)}
    ct = lambda *bl: {"pos": "centro", "blocos": list(bl)}
    W = lambda i: b.w[i][1]
    base = [{"ic": "xicara", "txt": "Arroz integral", "qtd": "4 colheres <em>·</em> 100 g"},
            {"ic": "graos", "txt": "Feijão carioca", "qtd": "1 concha <em>·</em> 80 g"}]
    sal = {"ic": "folha", "txt": "Salada de folhas", "qtd": "à vontade"}
    obs_c = "<b>Leite e derivados:</b> sempre sem lactose"
    # 1. gancho (Roberta): o plano da Carla, o nome riscado e "Lívia" escrito por cima
    b1 = b.bloco("titulo:Copiei o plano da Carla | titulo:pra montar o da **Lívia.**", at=0)
    for x in b1["linhas"][0]["p"]: x[1] = -1
    tr = {"nome": "Lívia", "risca": W(8) - .1, "escreve": W(9) - .05, "d": .45}
    frango = {"ic": "frango", "txt": "Frango grelhado", "qtd": "1 filé <em>·</em> 120 g"}
    b.cena(de=0, fundo="escuro", obj=PLANO_ALMOCO("Carla", "Plano individual · revisão em 30 dias", base + [frango, sal], obs_c, troca=tr),
           texto={**tp(b1, b.bloco("setup:e passei a tarde | titulo:tirando a **Carla** | titulo:de dentro **__dele.__**")), "top": 240, "altura": 360})
    b.sfx += [{"at": 0.02, "type": "thump", "g": .5}, {"at": tr["risca"], "type": "caneta", "g": .3, "d": .3}, {"at": tr["escreve"], "type": "caneta", "g": .3, "d": .45}]
    # 2. na ficha, iguais: duas fichas que se juntam e, no "não eram", se separam mostrando a diferença
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", obj={"tipo": "gemeas", "junta": W(24), "separa": W(28) - .05, "fichas": [
               {"nome": "Carla", "campos": [["idade", "32"], ["objetivo", "emagrecer"], ["rotina", "em casa"]], "dif": ["come", "de tudo"]},
               {"nome": "Lívia", "campos": [["idade", "32"], ["objetivo", "emagrecer"], ["rotina", "em casa"]], "dif": ["come", "sem carne"]}]},
           texto=tp(b.bloco("setup:na ficha, as duas | titulo:pareciam **iguais.**"), b.bloco("setup:só que | titulo:não **__eram.__**")))
    b.sfx += [{"at": W(24), "type": "whoosh", "g": .2, "d": .5}, {"at": W(28) - .05, "type": "pop", "g": .4, "st": 0}]
    # 3. tirando a Carla: o frango ganha a etiqueta "Carla" e é riscado; depois o "sem lactose" é grifado, também da Carla
    d = b.t() - .08; tf = W(36); tl = W(50)
    fr = {**frango, "tag": {"txt": "Carla", "at": tf - .1}, "risca": W(40) + .1}
    b.cena(de=d, entra="mergulho", fundo="escuro", obj=PLANO_ALMOCO("Carla", "Plano individual · revisão em 30 dias", base + [fr, sal], obs_c,
               troca={**tr, "risca": -1, "escreve": -1}, obsGrifa=tl, obsTag={"txt": "Carla", "at": W(54) - .1}),
           texto={**tp(b.bloco("setup:o frango do almoço | titulo:era da **Carla.**"), b.bloco("setup:a Lívia é | titulo:**vegetariana.**"),
                       b.bloco("setup:e quando achei que tinha acabado, | titulo:ainda sobrou um | destaque:**sem lactose.**"),
                       b.bloco("titulo:também da **__Carla.__**")), "top": 240, "altura": 380})
    b.sfx += [{"at": tf - .1, "type": "pop", "g": .4, "st": 0}, {"at": W(40) + .1, "type": "caneta", "g": .3, "d": .3},
              {"at": W(54) - .1, "type": "pop", "g": .4, "st": 2}]
    # 4. a mensagem: o plano ainda aberto e a Lívia perguntando
    d = b.t() - .08; tm = W(62) - .05
    b.cena(de=d, fundo="escuro", obj=PLANO_ALMOCO("Carla", "Plano individual · revisão em 30 dias", base + [{**fr, "tag": {"txt": "Carla", "at": -1}, "risca": -1}, sal], obs_c,
               troca={**tr, "risca": -1, "escreve": -1}, obsGrifa=-1, obsTag={"txt": "Carla", "at": -1}),
           fala={"de": "Lívia · WhatsApp", "txt": "Oi, o plano já saiu?", "at": tm, "x": 300, "y": 1130, "w": 640},
           texto={**tp(b.bloco("setup:e enquanto isso, | titulo:a **Lívia** mandou mensagem:"), b.bloco("destaque:o plano já **saiu?**")), "top": 240, "altura": 360})
    b.sfx += [{"at": tm, "type": "notif", "g": .45}]
    # 5. o desejo (Roberta): uma página nova, que já nasce da Lívia
    d = b.t() - .15
    b.sfx.append({"at": round(d - 1.2, 3), "type": "riser", "g": .25, "d": 1.2})
    b.cena(de=d, entra="fusao", fundo="claro", obj=PLANO_ALMOCO("Lívia", "Plano individual · vegetariana", base + [
               {"ic": "graos", "txt": "Grão-de-bico", "qtd": "4 colheres <em>·</em> 120 g"}, sal], "<b>Pode trocar:</b> grão-de-bico por lentilha (120 g)", at=d + .1),
           texto={**tp(b.bloco("setup:seria tão bom se o plano | titulo:já **nascesse** da Lívia."), b.bloco("titulo:e não da **__Carla.__**")), "top": 240, "altura": 360})
    # 6. pergunta e intenção
    d = b.t() - .08
    b.cena(de=d, entra="mergulho", fundo="escuro",
           texto=ct(b.bloco("titulo:Você também | titulo:tem esse | destaque:**problema?**"), b.bloco("setup:a gente quer | titulo:resolver **isso.**")))
    # 7. convite
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", texto=ct(b.bloco("setup:e está chamando | titulo:**poucas** | titulo:nutricionistas | titulo:pra **testar.**")))
    # 8. direct
    d = b.t() - .08; td = d + .45; te = td + 1.05; b.pula(5); sai = te + .7; lg = sai + .25
    b.cena(de=d, entra="flash", fundo="musgo", obj={"tipo": "direct", "texto": "Quero testar", "digita": [td, td + .75], "envia": te, "at": d, "sai": sai, "top": 230, "w": 560})
    b.sfx += [{"at": td + i * .07, "type": "tick", "g": .18} for i in range(11)] + [{"at": te, "type": "notif", "g": .45}, {"at": sai, "type": "whoosh", "g": .3, "d": .4}]
    leg = {"densidade": "explicativa",
           "instagram": ("Copiei o plano da Carla para montar o da Lívia. Na ficha, as duas pareciam iguais. Só que não eram: o frango "
                         "do almoço era da Carla, e ainda sobrou um sem lactose que também era dela.\n\n"
                         "Você também tem esse problema? A gente quer resolver isso. Estamos chamando poucas nutricionistas para testar: "
                         "chama a gente no direct.\n\nDe quem foi o último plano que você copiou? Comenta."),
           "hashtags": ["#nutricionista", "#prescricaonutricional", "#planoalimentar", "#consultorionutricional", "#vidadenutricionista"],
           "alt": ("Vídeo com fundo de papel e cenas no escuro: um plano alimentar com o nome Carla riscado e Lívia escrito por cima, "
                   "duas fichas iguais que se separam, o frango e o sem lactose marcados como da Carla, a mensagem da Lívia perguntando "
                   "se o plano saiu e uma página nova com o nome dela; termina no direct do Instagram.")}
    b.salvar("2026-11-07-o-plano-da-carla-broll", leg, lg, extra={"logo": {"at": round(lg, 3), "y": 880, "fs": 104}}, fim=lg + 1.6,
             voz="ElevenLabs · Roberta (a nutri) e Will (narrador)")

def r6():
    """"Outra paciente dentro do plano" (07/11 19:00): refação sem nomes e com retenção do "O plano da Carla" (Diego: sem nomes,
    voz feminina nova, segurar mais). Roteiro em /mnt/project-files/reels/2026-11-07-plano-da-carla/roteiro/retencao-final.md."""
    b = B("r6", juntar=())
    tp = lambda *bl: {"pos": "topo", "blocos": list(bl)}
    ct = lambda *bl: {"pos": "centro", "blocos": list(bl)}
    W = lambda i: b.w[i][1]
    def F(txt, de=0):   # índice da palavra falada (tolerante à pontuação do ASR)
        lim = lambda w: w.lower().strip(".,:;?!\"")
        return next(i for i in range(de, len(b.w)) if lim(b.w[i][0]) == txt)
    arroz = {"ic": "xicara", "txt": "Arroz integral", "qtd": "4 colheres <em>·</em> 100 g"}
    feijao = {"ic": "graos", "txt": "Feijão carioca", "qtd": "1 concha <em>·</em> 80 g"}
    frango = {"ic": "frango", "txt": "Frango grelhado", "qtd": "1 filé <em>·</em> 120 g"}
    sal = {"ic": "folha", "txt": "Salada de folhas", "qtd": "à vontade"}
    obs_c = "<b>Leite e derivados:</b> sempre sem lactose"
    NOME, SUB = "Paciente nova", "Plano individual · revisão em 30 dias"
    # 1. gancho: o plano da paciente nova já na tela; em "outra paciente" os dois itens herdados acendem com a etiqueta "da outra"
    i_out = F("outra"); t_out = W(i_out)
    b1 = b.bloco("titulo:O plano da paciente nova | titulo:tinha **outra** **paciente** | titulo:**__dentro.__**", at=0)
    for x in b1["linhas"][0]["p"]: x[1] = -1
    b.cena(de=0, fundo="escuro", obj={**PLANO_ALMOCO(NOME, SUB, [arroz, feijao, {**frango, "tag": {"txt": "da outra", "at": t_out}, "grifa": t_out}, sal], obs_c,
               obsGrifa=t_out + .15, obsTag={"txt": "da outra", "at": t_out + .15}), "rot": -1},
           texto={**tp(b1, b.bloco("setup:pra ganhar tempo, a nutricionista | titulo:começou pelo plano | titulo:de uma **parecida.**")), "top": 240, "altura": 360})
    b.sfx += [{"at": 0.02, "type": "thump", "g": .5}, {"at": t_out, "type": "pop", "g": .45, "st": 0}, {"at": t_out + .15, "type": "pop", "g": .45, "st": 2}]
    # 2. conferi item por item: a faixa desce, check à mão; para no frango (etiqueta, e ele sai voando); depois o "sem lactose" grifado e fora
    d = b.t() - .08; c0 = W(b.k); i_fr = F("frango", b.k); i_veg = F("vegetariana", b.k); i_sem = F("sem", i_veg); i_tb = F("também", i_sem)
    t_fr = W(i_fr); sai_fr = W(i_veg) + .45; sai_ob = W(i_tb + 2) + .35
    b.cena(de=d, entra="mergulho", fundo="escuro", obj={**PLANO_ALMOCO(NOME, SUB, [{**arroz, "checa": c0 + .1}, {**feijao, "checa": c0 + .5},
               {**frango, "checa": t_fr - .1, "para": True, "tag": {"txt": "da outra", "at": W(i_fr + 3)}, "sai": sai_fr}, {**sal, "checa": sai_fr + .7}], obs_c,
               obsGrifa=W(i_sem), obsTag={"txt": "da outra", "at": W(i_tb + 1)}), "confere": {"de": c0, "ate": sai_fr + 1.1}},
           texto={**tp(b.bloco("setup:e conferiu | titulo:item por **item.**"), b.bloco("setup:o frango | titulo:era da **outra:**"), b.bloco("setup:a nova é | titulo:**vegetariana.**"),
                       b.bloco("setup:e quando parecia pronto, | titulo:ainda tinha um leite | destaque:**sem lactose.**"), b.bloco("titulo:também da **__outra.__**")), "top": 240, "altura": 380})
    obs_sai = {**b.cenas[-1]["obj"]}; obs_sai["refeicoes"][0]["obsSai"] = sai_ob
    b.cenas[-1]["obj"] = obs_sai
    b.sfx += [{"at": c0 + .1 + .1, "type": "caneta", "g": .22, "d": .2}, {"at": c0 + .6, "type": "caneta", "g": .22, "d": .2},
              {"at": W(i_fr + 3), "type": "pop", "g": .45, "st": 0}, {"at": sai_fr, "type": "whoosh", "g": .35, "d": .45},
              {"at": sai_fr + .8, "type": "caneta", "g": .22, "d": .2}, {"at": W(i_tb + 1), "type": "pop", "g": .45, "st": 2}, {"at": sai_ob, "type": "whoosh", "g": .35, "d": .45}]
    # 3. enquanto isso: o plano ainda sem fechar, e a paciente nova digitando
    d = b.t() - .08; i_pl = F("plano", b.k); tm = W(i_pl - 1) - .05
    b.cena(de=d, fundo="escuro", obj=PLANO_ALMOCO(NOME, SUB, [arroz, feijao, sal], "<b>Leite e derivados:</b> ..."),
           fala={"de": "Paciente nova · WhatsApp", "txt": "Oi, o plano já saiu?", "digita": d + .25, "at": tm, "x": 300, "y": 1130, "w": 640},
           texto={**tp(b.bloco("setup:enquanto isso, | titulo:a paciente nova **escreveu:**"), b.bloco("destaque:o plano já **saiu?**")), "top": 240, "altura": 360})
    b.sfx += [{"at": tm, "type": "notif", "g": .45}]
    # 4. virada: tela limpa, a frase do tempo perdido
    d = b.t() - .1
    b.cena(de=d, entra="flash", fundo="claro", texto=ct(b.bloco("setup:era pra | titulo:ganhar **tempo.**"), b.bloco("setup:a nutricionista passou a tarde | titulo:tirando a **outra** | titulo:de **__dentro.__**")))
    # 5. desejo: um plano que nasce da própria paciente, linha a linha
    d = b.t() - .15
    b.sfx.append({"at": round(d - 1.2, 3), "type": "riser", "g": .25, "d": 1.2})
    b.cena(de=d, entra="fusao", fundo="claro", obj={**PLANO_ALMOCO(NOME, "Plano individual · vegetariana", [arroz, feijao,
               {"ic": "graos", "txt": "Grão-de-bico", "qtd": "4 colheres <em>·</em> 120 g"}, sal], "<b>Pode trocar:</b> grão-de-bico por lentilha (120 g)", at=d + .05), "nasce": d + .45},
           texto={**tp(b.bloco("setup:seria tão bom se | titulo:cada plano **nascesse** | titulo:da própria paciente."), b.bloco("titulo:não da **__outra.__**")), "top": 240, "altura": 360})
    b.sfx += [{"at": d + .45 + i * .28, "type": "caneta", "g": .18, "d": .25} for i in range(5)]
    # 6. pergunta e intenção
    d = b.t() - .08
    b.cena(de=d, entra="mergulho", fundo="escuro",
           texto=ct(b.bloco("titulo:Você também | titulo:tem esse | destaque:**problema?**"), b.bloco("setup:a gente quer | titulo:resolver **isso.**")))
    # 7. convite
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", texto=ct(b.bloco("setup:e está chamando | titulo:**poucas** | titulo:nutricionistas | titulo:pra **testar.**")))
    # 8. direct
    d = b.t() - .08; td = d + .45; te = td + 1.05; b.pula(5); sai = te + .7; lg = sai + .25
    b.cena(de=d, entra="flash", fundo="musgo", obj={"tipo": "direct", "texto": "Quero testar", "digita": [td, td + .75], "envia": te, "at": d, "sai": sai, "top": 230, "w": 560})
    b.sfx += [{"at": td + i * .07, "type": "tick", "g": .18} for i in range(11)] + [{"at": te, "type": "notif", "g": .45}, {"at": sai, "type": "whoosh", "g": .3, "d": .4}]
    leg = {"densidade": "explicativa",
           "instagram": ("Pra ganhar tempo, a nutricionista começou pelo plano de uma paciente parecida. Conferiu item por item: o frango era "
                         "da outra, e ainda tinha um leite sem lactose que também era dela. Era pra ganhar tempo, e a tarde foi embora.\n\n"
                         "Você também tem esse problema? A gente quer resolver isso. Estamos chamando poucas nutricionistas para testar: "
                         "chama a gente no direct."),
           "hashtags": ["#nutricionista", "#prescricaonutricional", "#planoalimentar", "#consultorionutricional", "#vidadenutricionista"],
           "alt": ("Vídeo com fundo escuro e papel: o plano alimentar de uma paciente nova com dois itens marcados como da outra paciente, "
                   "a conferência item por item, o frango e o sem lactose saindo da página, a mensagem da paciente perguntando se o plano saiu "
                   "e um plano novo se escrevendo linha a linha; termina no direct do Instagram.")}
    b.salvar("2026-11-07-outra-paciente-no-plano-broll", leg, lg, extra={"logo": {"at": round(lg, 3), "y": 880, "fs": 104}}, fim=lg + 1.6,
             voz="ElevenLabs · Will (narrador)")

def r7():
    """"Três linhas" (08/11, dor A causando a dor B, objetivo compartilhar; roteiro revisado em 3 rodadas): a paciente contou
    a vida inteira, no papel ficou o essencial em três linhas; a quarta (almoça no carro) veio na porta, com o papel guardado,
    e o plano inteiro foi refeito. Will narra. Roteiro em /mnt/project-files/reels/2026-11-08-tres-linhas/roteiro.md."""
    b = B("r7", juntar=())
    tp = lambda *bl: {"pos": "topo", "blocos": list(bl)}
    ct = lambda *bl: {"pos": "centro", "blocos": list(bl)}
    W = lambda i: b.w[i][1]
    lim = lambda w: w.lower().strip(".,:;?!\"")
    def F(txt, de=0): return next(i for i in range(de, len(b.w)) if lim(b.w[i][0]) == txt)
    VT = "assets/acervo/entrada/2026-11-08-tres-linhas/video/"
    LIN = ["intestino preso", "sem peixe", "filho pequeno"]
    # 1. gancho: folha em branco no escuro e o que a paciente contou pipocando por cima; em "três linhas" tudo cai e a folha se escreve
    i_tres = F("três"); t_cai = W(i_tres) - .05
    i_int = F("intestino"); i_sem = F("sem", i_int); i_fil = F("filho", i_sem); i_com = F("com", i_fil)
    ditos = [("trabalho o dia todo na rua", 96, 690, -3), ("durmo mal", 700, 760, 4), ("tomo café sem açúcar", 300, 850, 2),
             ("o intestino trava", 96, 960, -4), ("odeio peixe", 640, 1010, 5), ("como muito rápido", 250, 1100, -2),
             ("à noite me dá fome", 500, 1190, 3), ("faço caminhada", 110, 1250, -5), ("meu filho tem dois anos", 380, 1320, 2)]
    falas = [{"txt": t, "x": x, "y": y, "rot": r, "at": (-1 if k < 2 else .1 + (k - 2) * .19), "cai": t_cai + k * .035, "dx": (-1) ** k * 70, "gira": (-1) ** k * 10}
             for k, (t, x, y, r) in enumerate(ditos)]
    b1 = b.bloco("setup:a paciente contou | titulo:a vida **inteira.**", at=0)
    for x in b1["linhas"][0]["p"]: x[1] = -1
    b2 = b.bloco("setup:no papel, ficou o essencial: | titulo:**__três__** **__linhas.__**"); b2["ate"] = round(W(i_int) - .1, 3)
    b.pula(i_com - b.k)   # as três linhas são lidas sem legenda: a folha se escreve
    b.cena(de=0, fundo="escuro", falas=falas,
           obj={"tipo": "nota", "iguais": True, "at": t_cai + .25, "linhas": [{"txt": LIN[0], "at": W(i_int) - .05, "d": .55}, {"txt": LIN[1], "at": W(i_sem) - .05, "d": .45},
                {"txt": LIN[2], "at": W(i_fil) - .05, "d": .55}]},
           texto={**tp(b1, b2), "top": 240, "altura": 380})
    b.sfx += [{"at": 0.02, "type": "thump", "g": .5}] + [{"at": f["at"], "type": "pop", "g": .32, "st": k % 5} for k, f in enumerate(falas) if f["at"] > 0] + \
             [{"at": t_cai, "type": "whoosh", "g": .4, "d": .6}, {"at": t_cai + .3, "type": "thump", "g": .4}] + [{"at": W(i) - .05, "type": "caneta", "g": .3, "d": .45} for i in (i_int, i_sem, i_fil)]
    # 2. a tarde no plano: o plano se escreve linha a linha com a folha de três linhas ao lado; sombra de janela atravessa a cena
    d = b.t() - .08; i_qua = F("quarta", b.k)
    almoco = [{"ic": "xicara", "txt": "Arroz integral", "qtd": "4 colheres <em>·</em> 100 g"}, {"ic": "graos", "txt": "Feijão carioca", "qtd": "1 concha <em>·</em> 80 g"},
              {"ic": "frango", "txt": "Frango grelhado", "qtd": "1 filé <em>·</em> 120 g"}]
    PL = lambda at=-1, **k: {**PLANO_ALMOCO("Paciente", "Plano individual · intestino preso, sem peixe", almoco, "<b>Almoço:</b> prato montado, em casa, com calma", at=at), "top": 740, **k}
    b.cena(de=d, entra="flash", fundo="claro", luz={"de": d, "ate": W(i_qua) - .1, "escurece": .14}, obj=PL(at=d + .05, nasce=d + .4),
           texto={**tp(b.bloco("setup:com essas três, a nutricionista | titulo:levou a **tarde** | titulo:montando o plano.")), "top": 240, "altura": 380})
    b.sfx += [{"at": d + .4 + i * .28, "type": "caneta", "g": .16, "d": .25} for i in range(5)]
    # 3. a quarta linha veio na porta: mão na maçaneta, a porta fecha
    d = b.t() - .1; i_ent = F("entre", b.k)
    b.cena(de=d, entra="mergulho", fundo="escuro", obj={"tipo": "encaixe", "src": VT + "porta-saida-a.mp4", "tag": "na porta", "from": 0, "pos": "30% 50%"},
           texto={**tp(b.bloco("setup:só que a quarta linha | titulo:veio na **porta,**"), b.bloco("setup:com o papel | titulo:**guardado:**")), "top": 240, "altura": 380})
    # 4. entre a escola do filho e o trabalho, ela almoça no carro
    d = b.t() - .08; i_car = F("carro", b.k)
    b.cena(de=d, entra="fusao", fundo="claro", obj={"tipo": "encaixe", "src": VT + "carro-almoco-a.mp4", "tag": "no carro", "from": .3, "pos": "50% 42%"},
           texto={**tp(b.bloco("setup:entre a escola do filho e o trabalho, | titulo:a paciente almoça | titulo:no **__carro.__**")), "top": 240, "altura": 380})
    # 5. sem mesa, sem micro-ondas: a quarta linha se escreve em musgo na folha, onde estava a linha tracejada
    d = b.t() - .08; i_pla = F("plano", b.k)
    b.cena(de=d, entra="flash", fundo="escuro", obj={"tipo": "nota", "iguais": True, "at": d - .2, "vazia": {"at": d, "sai": d + .55},
               "linhas": [{"txt": l, "at": -1} for l in LIN] + [{"txt": "almoça no carro", "at": d + .5, "d": .6, "k": 1}]},
           texto={**tp(b.bloco("setup:sem mesa, | titulo:sem **micro-ondas.**")), "top": 240, "altura": 380})
    b.sfx += [{"at": d + .5, "type": "caneta", "g": .32, "d": .6}]
    # 6. o plano inteiro, refeito: cada item do almoço é riscado e a observação também
    d = b.t() - .08; i_ref = F("refeito", b.k); tr = W(i_ref)
    pr = PL(); pr["refeicoes"][0]["itens"] = [{**it, "risca": d + .25 + k * .14} for k, it in enumerate(almoco)]
    b.cena(de=d, entra="flash", fundo="claro", obj=pr,
           texto={**tp(b.bloco("setup:o plano | titulo:**__inteiro__**, refeito.")), "top": 240, "altura": 380})
    b.sfx += [{"at": d + .25 + k * .14, "type": "caneta", "g": .22, "d": .2} for k in range(3)]
    # 7. pergunta e intenção
    d = b.t() - .08
    b.cena(de=d, entra="mergulho", fundo="escuro",
           texto=ct(b.bloco("titulo:Você também | titulo:tem esse | destaque:**problema?**"), b.bloco("setup:a gente quer | titulo:resolver **isso.**")))
    # 8. convite
    d = b.t() - .08
    b.cena(de=d, entra="flash", fundo="claro", texto=ct(b.bloco("setup:e está chamando | titulo:**poucas** | titulo:nutricionistas | titulo:pra **testar.**")))
    # 9. direct
    d = b.t() - .08; td = d + .45; te = td + 1.05; b.pula(5); sai = te + .7; lg = sai + .25
    b.cena(de=d, entra="flash", fundo="musgo", obj={"tipo": "direct", "texto": "Quero testar", "digita": [td, td + .75], "envia": te, "at": d, "sai": sai, "top": 230, "w": 560})
    b.sfx += [{"at": td + i * .07, "type": "tick", "g": .18} for i in range(11)] + [{"at": te, "type": "notif", "g": .45}, {"at": sai, "type": "whoosh", "g": .3, "d": .4}]
    leg = {"densidade": "explicativa",
           "instagram": ("A quarta linha veio na porta.\n\nA paciente contou a vida inteira, e no papel ficou o essencial: intestino preso, "
                         "sem peixe, filho pequeno. Já saindo, ela contou que almoça no carro. O plano inteiro, refeito.\n\n"
                         "Você também tem esse problema? A gente quer resolver isso. Estamos chamando poucas nutricionistas para testar: "
                         "chama a gente no direct."),
           "hashtags": ["#nutricionista", "#prescricaonutricional", "#planoalimentar", "#consultorionutricional", "#vidadenutricionista"],
           "alt": ("Vídeo com fundo escuro e papel: balões com o que uma paciente contou na consulta caem e sobra uma folha de caderno com três "
                   "linhas escritas à mão; um plano alimentar se escreve enquanto a sombra de uma janela atravessa a mesa; uma mão fecha a porta; "
                   "uma mulher come dentro do carro; a quarta linha, almoça no carro, é escrita em verde e o almoço do plano é riscado; "
                   "termina no direct do Instagram.")}
    b.salvar("2026-11-08-tres-linhas-broll", leg, lg, extra={"logo": {"at": round(lg, 3), "y": 880, "fs": 104}}, fim=lg + 1.6,
             voz="ElevenLabs · Will (narrador)")

LEG = json.load(open(Path(__file__).parent / "legendas_t.json"))

if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parents[3])
    for f in (sys.argv[1:] or ["r1", "r2"]): globals()[f]()
