"""Transforma as áreas marcadas com data-campo no guia em campos de PDF que ela preenche e marca no próprio arquivo.
Uso: python3 campos.py entrada.pdf saida.pdf   (lê campos.json gerado pelo render.js)
"""
import json, sys
from pathlib import Path
import pymupdf

AQUI = Path(__file__).parent
ent, sai = sys.argv[1], sys.argv[2]
doc = pymupdf.open(ent)
PX = 0.75  # px CSS (96 dpi) -> pontos PDF (72 dpi)
n = 0
for c in json.loads((AQUI / "campos.json").read_text()):
    pg = doc[c["pagina"]]
    r = pymupdf.Rect(c["x"] * PX, c["y"] * PX, (c["x"] + c["w"]) * PX, (c["y"] + c["h"]) * PX)
    w = pymupdf.Widget()
    w.field_name = c["nome"]
    w.rect = r
    w.border_width = 0
    w.border_color = None
    w.fill_color = None
    if c["tipo"] == "check":
        w.field_type = pymupdf.PDF_WIDGET_TYPE_CHECKBOX
        w.field_value = False
        w.text_color = (0.376, 0.416, 0.341)
    else:
        w.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
        w.text_font = "Helv"
        w.text_fontsize = 0 if c["tipo"] == "area" else 9
        w.text_color = (0.055, 0.055, 0.055)
        if c["tipo"] == "area":
            w.field_flags = pymupdf.PDF_TX_FIELD_IS_MULTILINE
        if c["dica"]:
            w.field_label = c["dica"]
    pg.add_widget(w)
    n += 1
doc.save(sai, garbage=3, deflate=True)
print("campos", n, "->", sai)
