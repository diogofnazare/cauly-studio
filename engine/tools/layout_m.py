#!/usr/bin/env python3
"""Confere a posição dos elementos do reels-motion (mesmas regras do layout_q.py, que é do reels-quadro): nada embaixo da interface do Reels e nada encavalado.

  python engine/tools/layout_q.py briefs/X.json [--every 0.25]

Mede, quadro a quadro, a caixa de cada figura (com balão e legenda) e de cada linha de texto. Vira erro quando,
por mais de 0,5 s seguidos:
  - uma figura entra numa zona coberta pelo Instagram (topo, base, coluna de botões, margem lateral; docs/area-segura.md);
  - uma figura encosta numa linha de texto;
  - duas figuras se encavalam (mais de 8% da menor), a não ser que uma delas tenha "sobre": true no brief
    (sobreposição de propósito, como o ícone que entra no caderno).
  "livre": true dispensa só a checagem de zona (objeto grande de cena, como o caderno do gancho).
Diego, 02/11/2026: "os motions e os desenhos devem ficar mais bem posicionados para não se sobrepor e ficar em
lugares que são inelegíveis no Reels".
"""
import argparse, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "engine"))
import render  # noqa: E402

ZONAS = {"topo": (0, 0, 1080, 220), "base": (0, 1420, 1080, 1920), "botoes": (940, 940, 1080, 1920),
         "esq": (0, 0, 40, 1920), "dir": (1040, 0, 1080, 1920)}

JS = r"""
() => {
  const vis = el => { let o = 1;
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') return 0;
      o *= parseFloat(s.opacity); if (o < 0.5) return 0; } return o; };
  const figs = [...document.querySelectorAll('.el')].filter(e => !e.querySelector('svg.tr')).filter(vis).map(d => {
    const r = d.firstElementChild.getBoundingClientRect();
    return {id: d.dataset.id, sobre: d.dataset.sobre === '1', livre: d.dataset.livre === '1', box: [r.left, r.top, r.right, r.bottom]}; })
    .filter(f => f.box[2] > 0 && f.box[0] < 1080 && f.box[3] > 0 && f.box[1] < 1920);
  const txt = [];
  // só a palavra que já apareceu: a caixa da máscara (.w) quando a palavra está dentro dela
  document.querySelectorAll('.ln .w').forEach(w => { if (!vis(w)) return; const a = w.getBoundingClientRect(), i = w.firstElementChild.getBoundingClientRect();
    const h = Math.min(a.bottom, i.bottom) - Math.max(a.top, i.top); if (h > .5 * a.height)
      txt.push({t: w.closest('.ln').textContent.trim().slice(0, 30), box: [a.left, a.top, a.right, a.bottom]}); });
  return {figs, txt};
}
"""

def inter(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    return w * h if w > 0 and h > 0 else 0
def area(a): return max(1, (a[2] - a[0]) * (a[3] - a[1]))

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("brief"); ap.add_argument("--template", default="templates/reels-motion"); ap.add_argument("--every", type=float, default=0.25)
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    httpd, port = render.serve(); erros = {}
    with sync_playwright() as pw:
        b, page, size, meta, errs = render.open_page(pw, port, a.template, a.brief, 0.5)
        d = meta["d"]; t = 0.0
        import json; meta_b = json.load(open(a.brief, encoding="utf-8")).get("beats", [])
        while t < d:
            render.seek(page, t)
            v = page.evaluate(JS); achados = set()
            for f in v["figs"]:
                for z, zb in ZONAS.items():
                    if f.get("livre"): break  # objeto de cena que pode passar sob a interface (sem texto importante na borda)
                    if inter(f["box"], zb) > 400: achados.add(("zona " + z, f["id"], ""))
                for l in v["txt"]:
                    if inter(f["box"], l["box"]) > 200: achados.add(("texto", f["id"], l["t"]))
            fs = v["figs"]
            for i in range(len(fs)):
                for j in range(i + 1, len(fs)):
                    if fs[i]["sobre"] or fs[j]["sobre"]: continue
                    if inter(fs[i]["box"], fs[j]["box"]) > .08 * min(area(fs[i]["box"]), area(fs[j]["box"])):
                        achados.add(("encavala", fs[i]["id"], fs[j]["id"]))
            for k in achados:
                e = erros.setdefault(k, {"de": t, "ate": t, "n": 0, "run": 0, "max": 0, "last": -1})
                e["run"] = e["run"] + 1 if abs(e["last"] - (t - a.every)) < 1e-6 else 1; e["last"] = t
                e["max"] = max(e["max"], e["run"]); e["ate"] = t; e["n"] += 1
            t = round(t + a.every, 3)
        b.close()
    httpd.shutdown()
    erros = {k: e for k, e in erros.items() if e["max"] * a.every > 0.5}
    if not erros:
        print(f"✓ figuras bem posicionadas · {Path(a.brief).name}"); return 0
    print(f"✗ {len(erros)} problema(s) de posição · {Path(a.brief).name}")
    for (tipo, x, y), e in sorted(erros.items(), key=lambda kv: kv[1]["de"]):
        print(f"  {e['de']:6.2f}-{e['ate']:6.2f}s  {tipo:12s} {x}  {y}")
    return 1

if __name__ == "__main__":
    sys.exit(main())
