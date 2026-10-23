#!/usr/bin/env python3
"""Gera a página de curadoria (catalogo.html) a partir de raw/<perfil>.txt e thumbs/.
Cada linha do txt: n|código|tipo(C/R/F)|início da legenda."""
import base64, io, json
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
PROFILES = [
    ("taynavinci", "Tay na Vinci", "@taynavinci"),
    ("vinci.society", "Vinci Society", "@vinci.society"),
    ("tay.ldantas", "Tay Dantas", "@tay.ldantas"),
    ("figosaude", "Figo Saúde", "@figosaude"),
]
posts = []
for key, name, handle in PROFILES:
    for line in (HERE / "raw" / f"{key}.txt").read_text(encoding="utf-8").splitlines():
        n, code, kind, cap = line.split("|", 3)
        im = Image.open(HERE / "thumbs" / f"{key}-{int(n):02d}.jpg").convert("RGB")
        im = im.crop((0, 0, im.width, im.height))
        b = io.BytesIO(); im.save(b, "JPEG", quality=78)
        posts.append({"id": f"{key}__{code}", "p": key, "n": int(n), "code": code, "k": kind,
                      "cap": cap.strip(), "img": "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()})
profiles = [{"key": k, "name": n, "handle": h, "count": sum(1 for p in posts if p["p"] == k)} for k, n, h in PROFILES]

tpl = (HERE / "catalogo.tpl.html").read_text(encoding="utf-8")
out = tpl.replace("/*__DATA__*/", "const PROFILES = " + json.dumps(profiles, ensure_ascii=False) + ";\nconst POSTS = " + json.dumps(posts, ensure_ascii=False) + ";")
(HERE / "catalogo.html").write_text(out, encoding="utf-8")
print("ok", len(posts), "posts", round(len(out) / 1e6, 2), "MB")
