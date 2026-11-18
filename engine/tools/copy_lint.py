#!/usr/bin/env python3
"""Confere o padrão de copy (docs/copy-padrao.md) num brief: texto na tela, anotações, fala e legenda.

  python engine/tools/copy_lint.py briefs/X.json [briefs/Y.json ...]

Lê os blocos do reels-quadro ("beats"); em briefs antigos confere só fala e legenda. Sai com código 1 se houver erro.
"""
import json, re, sys

MAX = {"big": 16, "med": 26}
PROIBIDO = r"\b(plataforma|sistema|app|aplicativo|ferramenta|tela|recurso|IA|exames?|software|dashboard|cauly)\b"
HORA = r"\b\d{1,2}h(\d{2})?\b|\b\d{1,2}:\d{2}\b"
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
TAGS_RUINS = {"#reels", "#viral", "#explore", "#fyp", "#foryou"}

def texto_limpo(t): return re.sub(r"==(.+?)==", r"\1", t)

def lint(path):
    B = json.load(open(path, encoding="utf-8")); erros = []
    err = lambda onde, msg: erros.append(f"{onde}: {msg}")
    def geral(onde, t, marca=True):
        if "!" in t: err(onde, f"exclamação em '{t}'")
        if EMOJI.search(t): err(onde, f"emoji em '{t}'")
        if re.search(HORA, t): err(onde, f"hora de relógio em '{t}'")
        if marca and re.search(PROIBIDO, texto_limpo(t), re.I): err(onde, f"palavra proibida em '{t}' (nada de plataforma: docs/escopo-dores.md)")
    for i, b in enumerate(B.get("beats") or ([{"blocos": B["blocos"]}] if B.get("blocos") else [])):
        if b.get("rotulo"): geral(f"batida {i + 1} rótulo", b["rotulo"])
        for j, bl in enumerate(b.get("blocos", [])):
            onde = f"batida {i + 1} bloco {j + 1}"; ls = bl["linhas"]
            if len(ls) > 3: err(onde, f"{len(ls)} linhas (máximo 3)")
            marcas = sum(l["t"].count("==") // 2 for l in ls)
            if marcas != 1: err(onde, f"{marcas} marca-texto (precisa de exatamente 1)")
            for l in ls:
                t = texto_limpo(l["t"]); s = l.get("s", "big")
                if len(t) > MAX[s]: err(onde, f"linha {s} com {len(t)} caracteres (máximo {MAX[s]}): '{t}'")
                if "..." in t or "…" in t: err(onde, f"reticências em '{t}'")
                if any(re.fullmatch(r"==\s*(o|a|os|as|um|uma|de|da|do)\s*==", m) for m in re.findall(r"==.+?==", l["t"])): err(onde, "marca-texto em artigo")
                geral(onde, l["t"])
            if not texto_limpo(ls[-1]["t"]).rstrip().endswith((".", "?")): err(onde, f"bloco não termina com ponto ou interrogação: '{texto_limpo(ls[-1]['t'])}'")
            if any(l["at"] < ls[k - 1]["at"] for k, l in enumerate(ls) if k): err(onde, "linhas fora de ordem no tempo")
        # anotações à mão e rótulos de objeto: só o que a nutri escreveria no papel
        for s in re.findall(r'"(?:t|titulo|rotulo|frag|palavra|msg)": "([^"]+)"', json.dumps(b.get("obj", {}), ensure_ascii=False)):
            geral(f"batida {i + 1} anotação", s)
    # capa de carrossel: gancho de no máximo 3 linhas e 12 palavras (Diego, 17/11/2026)
    for i, sl in enumerate(B.get("slides", [])):
        if sl.get("t") in ("capa", "manchete") and sl.get("titulo"):
            tt = re.sub(r"<br\s*/?>", "\n", sl["titulo"]); ls = [l for l in tt.split("\n") if l.strip()]
            pal = len(re.sub(r"[*=]", "", tt).split())
            if len(ls) > 3: err(f"slide {i + 1} capa", f"{len(ls)} linhas (máximo 3)")
            if pal > 12: err(f"slide {i + 1} capa", f"{pal} palavras (máximo 12): gancho curto prende mais")
    for k, v in enumerate(B.get("vo", [])): geral(f"fala {k + 1}", v["text"])
    L = B.get("legenda")
    if not L: err("legenda", "brief sem legenda (docs/legendas.md)")
    else:
        txt = L.get("instagram", "")
        geral("legenda", txt + " " + L.get("primeiro_comentario", ""), marca=False)
        if re.search(r"\b(plataforma|sistema|exames?)\b", txt, re.I): err("legenda", "fala de plataforma ou exame")
        # Fecho (docs/roteiro/regras.md seção 6, 17/11/2026): peça de dor fecha com direct OU com comentário.
        direct = "direct" in txt.lower()
        comentario = re.search(r"\b(conta aqui|comenta|nos coment[aá]rios)", txt, re.I)
        if not (direct or comentario): err("legenda", "sem fecho: convite no direct ou pedido de comentário (regras.md seção 6)")
        tags = L.get("hashtags", [])
        if len(tags) > 5: err("legenda", f"{len(tags)} hashtags (máximo 5)")
        if TAGS_RUINS & set(t.lower() for t in tags): err("legenda", "hashtag proibida")
    return erros

if __name__ == "__main__":
    ruim = 0
    for p in sys.argv[1:]:
        e = lint(p); ruim += len(e)
        print(("ok   " if not e else "ERRO ") + p); [print("   - " + x) for x in e]
    sys.exit(1 if ruim else 0)
