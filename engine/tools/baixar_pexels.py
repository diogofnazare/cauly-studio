#!/usr/bin/env python3
"""Baixa fotos do Pexels (licença Pexels: uso livre, inclusive comercial, sem atribuição obrigatória)
já no recorte do post. Use os ids das URLs do Pexels (pexels.com/photo/<slug>-<id>/).

  python engine/tools/baixar_pexels.py 30215680 7821755 ...            # 1080x1350 (4:5)
  python engine/tools/baixar_pexels.py --quadrado 5185088 14909542      # 800x800
  python engine/tools/baixar_pexels.py --briefs briefs/2026-10-23-*.json  # todos os ids citados nos briefs

Precisa do domínio images.pexels.com liberado na rede."""
import argparse, json, re, sys, urllib.request
from pathlib import Path

OUT = Path("assets/fotos/pexels")

def get(pid, w, h, name):
    url = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w={w}&h={h}&fit=crop&dpr=1"
    dst = OUT / name
    if dst.exists():
        return "já existe" + (" (acervo)" if OUT.is_symlink() else "")
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            dst.write_bytes(r.read())
    except Exception as e:
        raise RuntimeError(f"{e} · se a rede bloqueia images.pexels.com (nuvem), baixe pelo Chrome e use "
                           f"engine/tools/acervo.py adicionar ... --fonte pexels --url https://www.pexels.com/photo/{pid}/")
    return f"{dst.stat().st_size // 1024} KB"

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("ids", nargs="*"); p.add_argument("--quadrado", action="store_true"); p.add_argument("--briefs", nargs="*")
    a = p.parse_args(); OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(i, a.quadrado) for i in a.ids]
    for b in a.briefs or []:
        txt = Path(b).read_text(encoding="utf-8")
        jobs += [(m, False) for m in re.findall(r"assets/fotos/pexels/(\d+)\.jpg", txt)]
        jobs += [(m, True) for m in re.findall(r"assets/fotos/pexels/(\d+)-q\.jpg", txt)]
    for pid, sq in dict.fromkeys(jobs):
        name = f"{pid}-q.jpg" if sq else f"{pid}.jpg"
        try:
            print(pid, get(pid, 800 if sq else 1080, 800 if sq else 1350, name))
        except Exception as e:
            print(pid, "ERRO", e, file=sys.stderr)

if __name__ == "__main__":
    main()
