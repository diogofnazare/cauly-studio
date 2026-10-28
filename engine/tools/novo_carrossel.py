#!/usr/bin/env python3
"""Cria um brief novo a partir de um dos modelos de carrossel em uso (1, 2 e 6).
Os modelos 3, 4 e 5 saíram em 25/10/2026 e ficam em briefs/modelos/pausados/, fora deste comando.

Uso: python engine/tools/novo_carrossel.py <1|2|6> <nome>
Gera briefs/<data>-<nome>.json com a estrutura do modelo, pronto para trocar copy e fotos.
"""
import shutil, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODELOS = sorted((ROOT / "briefs" / "modelos").glob("[126]-*.json"))

if len(sys.argv) != 3 or sys.argv[1] not in ("1", "2", "6"):
    print(__doc__)
    for m in MODELOS:
        print("  ", m.stem)
    sys.exit(1)

src = next(m for m in MODELOS if m.stem.startswith(sys.argv[1] + "-"))
dst = ROOT / "briefs" / f"{date.today().isoformat()}-{sys.argv[2]}.json"
if dst.exists():
    sys.exit(f"já existe: {dst.relative_to(ROOT)}")
shutil.copy(src, dst)
out = f"out/{dst.stem}"
print(f"modelo {src.stem} → {dst.relative_to(ROOT)}")
print(f"render: python engine/render.py slides templates/carrossel-editorial --data {dst.relative_to(ROOT)} --outdir {out} --sheet")
