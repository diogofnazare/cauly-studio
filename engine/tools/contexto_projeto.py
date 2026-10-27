#!/usr/bin/env python3
"""Gera projeto/CONTEXTO-CAULY.md (arquivo único para anexar ao projeto no Claude) a partir dos docs do repositório.

  python engine/tools/contexto_projeto.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PARTS = [("Marca e voz", "brand/brand.md"), ("Dores da nutricionista", "brand/DORES.md"), ("Regras de movimento", "brand/MOTION.md"),
         ("Carrosséis: modelos 1, 2 e 6", "docs/carrossel-modelos.md"), ("Reels: os 5 modelos", "docs/reels-modelos.md"),
         ("Cenas de motion", "docs/motion-cenas.md"), ("Banco de ganchos", "docs/ganchos.md"), ("Legendas e hashtags", "docs/legendas.md"),
         ("Roteirista (método)", ".claude/skills/roteiro/SKILL.md"), ("Regras do repositório", "CLAUDE.md")]

out = ["# Contexto Cauly · Cauly Content Studio", "",
       "Arquivo de contexto do projeto. Gerado a partir do repositório diogofnazare/cauly-studio (fonte da verdade).",
       "Para atualizar: `python engine/tools/contexto_projeto.py`.", ""]
for title, path in PARTS:
    txt = (ROOT / path).read_text()
    if txt.startswith("---"):
        txt = txt.split("---", 2)[2]
    out += [f"\n---\n\n# {title}\n\n_Fonte: `{path}`_\n", txt.strip(), ""]
(ROOT / "projeto" / "CONTEXTO-CAULY.md").write_text("\n".join(out))
print("✓ projeto/CONTEXTO-CAULY.md")
