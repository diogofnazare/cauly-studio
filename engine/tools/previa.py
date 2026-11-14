#!/usr/bin/env python3
"""Monta uma PRÉVIA AO VIVO de um vídeo (página com play, barra de tempo, áudio e mapa de sons), sem renderizar.

  python engine/tools/previa.py --nome em-pedacos --template templates/reels-painel \
      --versao "Preto:briefs/pilotos/X.json:out/X-sons.wav" --versao "Branco:briefs/pilotos/X-claro.json"

Gera out/previa/<nome>/ com index.html + as dependências do template (brand, engine, briefs, áudio).
Publique a pasta como Artifact (index.html + files). O áudio de cada versão é opcional (wav/mp3 dos efeitos ou da mix).
Por que existe: o Diego quer ver mudanças na hora, escolhendo o segundo, sem esperar 10 min de render (13/11/2026).
"""
import argparse, json, shutil, subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DEPS = ["engine/runtime.js", "engine/base.css", "brand/tokens.css", "brand/logo/cauly-logo-mark.png", "brand/logo/cauly-logo-mark-light.png",
        "brand/icones/icones.json", "brand/icones/apps.json", "brand/icones/apps-cor.json",
        "templates/_shared/whatsapp.js", "templates/_shared/whatsapp.css", "templates/_shared/plano.js", "templates/_shared/plano.css"]
FONTES = ["dm-serif-display-latin-400-normal.woff2", "plus-jakarta-sans-latin-400-normal.woff2", "plus-jakarta-sans-latin-500-normal.woff2",
          "plus-jakarta-sans-latin-600-normal.woff2", "plus-jakarta-sans-latin-700-normal.woff2",
          "inter-latin-Regular.woff2", "inter-latin-Medium.woff2", "inter-latin-SemiBold.woff2", "inter-latin-Bold.woff2"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nome", required=True); ap.add_argument("--template", required=True); ap.add_argument("--titulo", default="")
    ap.add_argument("--versao", action="append", required=True, help="Rótulo:brief.json[:audio]")
    a = ap.parse_args()
    out = RAIZ / "out/previa" / a.nome
    if out.exists(): shutil.rmtree(out)
    for d in DEPS + [f"brand/fonts/{f}" for f in FONTES] + [f"{a.template}/index.html"]:
        dst = out / d; dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy(RAIZ / d, dst)
    vs = []
    for v in a.versao:
        rot, brief, *aud = v.split(":")
        dst = out / brief; dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy(RAIZ / brief, dst)
        b = json.loads((RAIZ / brief).read_text())
        def midias(x):                                    # toda mídia citada no brief (rede, fotos do WhatsApp, perfis)
            if isinstance(x, dict): [m for v in x.values() for m in midias(v)]; return [m for v in x.values() for m in midias(v)]
            if isinstance(x, list): return [m for v in x for m in midias(v)]
            if isinstance(x, str) and x.startswith("../../assets/"): x = x[6:]
            return [x] if isinstance(x, str) and x.startswith("assets/") and x.rsplit(".", 1)[-1].lower() in ("jpg", "jpeg", "png", "webp", "webm", "mp4") else []
        for src in midias(b.get("rede", [])):
            if not (out / src).exists():
                d = out / src; d.parent.mkdir(parents=True, exist_ok=True); shutil.copy((RAIZ / src).resolve(), d)
        item = {"rot": rot, "src": f"{a.template}/index.html?render=1&data=../../{brief}", "dur": b["dur"],
                "sons": [{"t": s["t"], "f": s["f"], "g": s["g"], "por": s.get("por", "")} for s in b.get("sons", []) if not s["f"].startswith("ambiente")],
                "telas": [{"t": w["t"], "txt": w["w"]} for w in b.get("legenda", []) if w.get("tela") or w.get("novo")]}
        if aud:
            mp3 = f"audio/{Path(brief).stem}.mp3"; (out / "audio").mkdir(exist_ok=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(RAIZ / aud[0]), "-b:a", "128k", str(out / mp3)], check=True)
            item["audio"] = mp3
        # frase inteira de cada tela, para o mapa
        frases, cur = [], None
        for w in b.get("legenda", []):
            if w.get("tela") or w.get("novo") or cur is None: cur = {"t": w["t"], "txt": w["w"]}; frases.append(cur)
            else: cur["txt"] += " " + w["w"]
        item["telas"] = frases
        vs.append(item)
    pg = (Path(__file__).parent / "previa.html").read_text()
    pg = pg.replace("__TITULO__", a.titulo or a.nome).replace("/*__VERSOES__*/[]", json.dumps(vs, ensure_ascii=False))
    (out / "index.html").write_text(pg)
    print("✓", out, "·", ", ".join(v["rot"] for v in vs))


main()
