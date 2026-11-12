#!/usr/bin/env python3
"""
Área segura do Reels: confere se algum texto do vídeo cai embaixo da interface do Instagram.

  python engine/tools/area_segura.py briefs/X.json [--template templates/reels-dinamico] [--every 0.25]
        [--prancha out/X-area.png]

Abre o template como o render faz, percorre o vídeo e mede a caixa de cada texto visível.
Texto que encosta numa zona coberta pela interface vira erro, com o tempo e a frase.
Com --prancha, salva os quadros com problema com as zonas desenhadas por cima.

As zonas (1080×1920) estão em docs/area-segura.md e no template (variáveis --safe-*):
  topo      y < 220     cabeçalho "Reels", câmera, abas
  base      y > 1420    nome do perfil, legenda, áudio e barra do app
  direita   x > 940 e y > 940   coluna de curtir, comentar, compartilhar, salvar
  lateral   x < 60 ou x > 1020  margem de corte
Elemento com data-borrado="1" (câmera em movimento com desfoque forte) não é conferido.
Texto dentro de um elemento com data-ui="1" (tela da plataforma, celular, teclado) só é conferido
nas zonas de base e de botões, porque é a interface que a nutri lê no vídeo.
"""
import argparse, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "engine"))
import render  # noqa: E402

ZONAS = {"topo": (0, 0, 1080, 220), "base": (0, 1420, 1080, 1920), "botoes": (940, 940, 1080, 1920),
         "esq": (0, 0, 60, 1920), "dir": (1020, 0, 1080, 1920)}

JS = r"""
(Z) => {
  const out = [];
  const vis = el => { let o = 1;
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const s = getComputedStyle(e);
      if (s.display === 'none' || s.visibility === 'hidden') return 0;
      if (e.dataset && e.dataset.borrado === '1') return 0;   // em movimento de câmera com desfoque forte: ilegível
      o *= parseFloat(s.opacity);
      if (o < 0.15) return 0;
    } return o; };
  const clip = el => { let r = {l: 0, t: 0, r: 1080, b: 1920};
    for (let e = el.parentElement; e && e.nodeType === 1; e = e.parentElement) {
      const s = getComputedStyle(e);
      if (s.overflow !== 'visible' || s.clipPath !== 'none') { const b = e.getBoundingClientRect();
        r = {l: Math.max(r.l, b.left), t: Math.max(r.t, b.top), r: Math.min(r.r, b.right), b: Math.min(r.b, b.bottom)}; }
    } return r; };
  const w = document.createTreeWalker(document.querySelector('#frame') || document.body, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) {
    const txt = n.textContent.replace(/\s+/g, ' ').trim();
    if (txt.length < 2) continue;
    const el = n.parentElement; if (!el || el.closest('[data-safe="livre"]')) continue;
    const o = vis(el); if (!o) continue;
    const c = clip(el), rg = document.createRange(); rg.selectNodeContents(n);
    const ui = !!el.closest('[data-ui="1"]');
    for (const q of rg.getClientRects()) {
      const l = Math.max(q.left, c.l), t = Math.max(q.top, c.t), r = Math.min(q.right, c.r), b = Math.min(q.bottom, c.b);
      if (r - l < 4 || b - t < 4) continue;
      // fonte pequena demais para ler no celular também não conta (ex.: textos de fundo da tela)
      if (b - t < 14) continue;
      for (const [k, z] of Object.entries(Z)) {
        if (ui && !(k === 'base' || k === 'botoes')) continue;
        const ix = Math.min(r, z[2]) - Math.max(l, z[0]), iy = Math.min(b, z[3]) - Math.max(t, z[1]);
        if (ix > 6 && iy > 6) out.push({zona: k, txt: txt.slice(0, 60), box: [l, t, r, b].map(Math.round), ui});
      }
    }
  }
  return out;
}
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("brief"); ap.add_argument("--template", default="templates/reels-dinamico")
    ap.add_argument("--every", type=float, default=0.25); ap.add_argument("--prancha")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    httpd, port = render.serve()
    erros, quadros = {}, []
    with sync_playwright() as pw:
        b, page, size, meta, errs = render.open_page(pw, port, a.template, a.brief, 0.5)
        d = meta["d"]; t = 0.0
        while t < d:
            render.seek(page, t)
            for v in page.evaluate(JS, ZONAS):
                key = (v["zona"], v["txt"])
                if key not in erros:
                    erros[key] = {"de": t, "ate": t, "box": v["box"], "ui": v["ui"], "n": 1}
                    if a.prancha and len(quadros) < 24:
                        p = ROOT / "out" / f".area-{Path(a.brief).stem}"; p.mkdir(parents=True, exist_ok=True)
                        f = p / f"{len(quadros):03d}.png"; render.shot(page, str(f)); quadros.append((str(f), f"{t:.2f}s {v['zona']}"))
                else:
                    erros[key]["ate"] = t; erros[key]["n"] += 1
            t = round(t + a.every, 3)
        b.close()
    httpd.shutdown()
    # texto de passagem (entrando ou saindo em movimento, varrida) não conta: só o que fica ali por mais de 0,5 s
    erros = {k: e for k, e in erros.items() if e["n"] * a.every > 0.5}
    if a.prancha and quadros:
        from PIL import Image, ImageDraw
        paths = []
        for f, _ in quadros:
            im = Image.open(f).convert("RGB"); s = im.width / 1080; dr = ImageDraw.Draw(im, "RGBA")
            for z in ZONAS.values(): dr.rectangle([c * s for c in z], fill=(200, 40, 40, 70))
            im.save(f); paths.append(f)
        render.contact(paths, [l for _, l in quadros], a.prancha, cols=4)
    if not erros:
        print(f"✓ área segura ok · {Path(a.brief).name} · {d:.1f} s conferidos a cada {a.every} s"); return 0
    print(f"✗ {len(erros)} texto(s) fora da área segura · {Path(a.brief).name}")
    for (z, txt), e in sorted(erros.items(), key=lambda x: x[1]["de"]):
        print(f"  {e['de']:6.2f}-{e['ate']:6.2f}s  {z:7s} {'(tela) ' if e['ui'] else ''}{txt!r}  caixa {e['box']}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
