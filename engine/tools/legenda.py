#!/usr/bin/env python3
"""Checa e exporta a legenda de uma peça (campo "legenda" do brief). Regras em docs/legendas.md.

Uso:
  python engine/tools/legenda.py checar   briefs/X.json [briefs/Y.json ...]
  python engine/tools/legenda.py exportar briefs/X.json [--out out/X-legenda.md]
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

FAIXAS = {"explicativa": (150, 450), "media": (350, 900), "enxuta": (600, 1800)}
GENERICAS = {"#reels", "#viral", "#explore", "#fyp", "#foryou", "#foryoupage", "#instagood", "#love",
             "#instagram", "#reelsinstagram", "#explorepage"}
PROIBIDAS = ["revolucionári", "inovador", "inovadora", "potencialize", "transforme", "ecossistema",
             "best-in-class", "cliente"]
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️‍]")
DADO = re.compile(r"\d+(?:[.,]\d+)?\s*(?:%|por cento|milh|mil\b|bilh|em cada|\s?g\b|vezes)|\b\d+ em \d+\b", re.I)
FONTE = re.compile(r"^(Fonte|Base):", re.M)


def texto_limpo(s):
    return s.replace("→", "").replace("·", "")


def checar_texto(nome, s, erros, avisos):
    if EMOJI.search(texto_limpo(s)):
        erros.append(f"{nome}: tem emoji")
    if "!" in s:
        erros.append(f"{nome}: tem exclamação")
    baixo = s.lower()
    for p in PROIBIDAS:
        if p in baixo:
            erros.append(f"{nome}: palavra proibida '{p}'")
    if "#" in s:
        erros.append(f"{nome}: hashtag dentro do texto (use o campo de hashtags)")


def checar_tags(nome, tags, maximo, erros, avisos):
    if len(tags) > maximo:
        erros.append(f"{nome}: {len(tags)} hashtags (máximo {maximo})")
    for t in tags:
        if not re.fullmatch(r"#[a-z0-9]+", t):
            erros.append(f"{nome}: '{t}' fora do padrão (minúsculas, sem acento, sem espaço)")
        if t.lower() in GENERICAS:
            erros.append(f"{nome}: '{t}' é genérica, não ajuda")
    if len(set(tags)) != len(tags):
        erros.append(f"{nome}: hashtag repetida")


def checar(path):
    brief = json.loads(Path(path).read_text(encoding="utf-8"))
    leg = brief.get("legenda")
    if not leg:
        return [f"sem campo 'legenda' (ver docs/legendas.md)"], []
    erros, avisos = [], []
    dens = leg.get("densidade")
    ig = leg.get("instagram", "")
    if dens not in FAIXAS:
        erros.append(f"densidade '{dens}' inválida: use {', '.join(FAIXAS)}")
    if not ig:
        erros.append("instagram: vazio")
    checar_texto("instagram", ig, erros, avisos)
    if len(ig) > 2200:
        erros.append(f"instagram: {len(ig)} caracteres (máximo 2.200)")
    if dens in FAIXAS:
        lo, hi = FAIXAS[dens]
        if not lo <= len(ig) <= hi:
            avisos.append(f"instagram: {len(ig)} caracteres, fora da faixa {lo}–{hi} de '{dens}'")
    primeira = ig.split("\n", 1)[0]
    if len(primeira) > 125:
        avisos.append(f"instagram: primeira linha com {len(primeira)} caracteres, o 'mais' corta em ~125")
    if DADO.search(ig) and not FONTE.search(ig):
        avisos.append("instagram: tem número de dado e nenhuma linha 'Fonte:' ou 'Base:'")
    checar_tags("hashtags", leg.get("hashtags", []), 5, erros, avisos)
    if not leg.get("hashtags"):
        avisos.append("hashtags: nenhuma")
    if not leg.get("alt"):
        avisos.append("alt: sem texto alternativo")
    else:
        checar_texto("alt", leg["alt"], erros, avisos)
    if "tiktok" in leg:
        checar_texto("tiktok", leg["tiktok"], erros, avisos)
        checar_tags("tiktok_hashtags", leg.get("tiktok_hashtags", []), 5, erros, avisos)
    if "threads" in leg:
        checar_texto("threads", leg["threads"], erros, avisos)
        if len(leg["threads"]) > 500:
            erros.append(f"threads: {len(leg['threads'])} caracteres (máximo 500)")
        if not leg.get("threads_tag"):
            avisos.append("threads: sem tag de tópico")
    return erros, avisos


def exportar(path, out=None):
    p = Path(path)
    leg = json.loads(p.read_text(encoding="utf-8"))["legenda"]
    out = Path(out) if out else ROOT / "out" / f"{p.stem}-legenda.md"
    blocos = [f"# Legenda · {p.stem}\n", "## Instagram\n", leg["instagram"].strip() + "\n\n" + " ".join(leg.get("hashtags", [])) + "\n"]
    if leg.get("alt"):
        blocos += ["## Texto alternativo\n", leg["alt"] + "\n"]
    if leg.get("tiktok"):
        blocos += ["## TikTok\n", leg["tiktok"].strip() + "\n\n" + " ".join(leg.get("tiktok_hashtags", [])) + "\n"]
    if leg.get("threads"):
        blocos += ["## Threads\n", leg["threads"].strip() + "\n", f"Tópico: {leg.get('threads_tag', '')}\n"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(blocos), encoding="utf-8")
    print(f"legenda → {out}")


def main(argv):
    if len(argv) < 2 or argv[0] not in ("checar", "exportar"):
        sys.exit(__doc__)
    if argv[0] == "exportar":
        out = argv[argv.index("--out") + 1] if "--out" in argv else None
        return exportar(argv[1], out)
    falhou = False
    for path in argv[1:]:
        erros, avisos = checar(path)
        print(f"{path}: {'ok' if not erros else 'corrigir'}")
        for e in erros:
            print(f"  ERRO  {e}")
        for a in avisos:
            print(f"  aviso {a}")
        falhou |= bool(erros)
    sys.exit(1 if falhou else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
