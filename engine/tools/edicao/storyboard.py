#!/usr/bin/env python3
"""Storyboard antes do render: quadros-chave de cada cena com fala, texto na tela, motion, som e callouts, para o
Diego validar ANTES de gastar o render completo (Diego, 11/11/2026).

  python engine/tools/edicao/storyboard.py briefs/reels-broll/X.json [--template templates/reels-broll] [--out out/storyboard/X]

Saída em out/storyboard/<nome>/:
  storyboard.png   prancha única (um cartão por cena: quadro no meio da cena, tempo, fala, tela, motion, som)
  index.html       a mesma prancha em página, com dois quadros por cena (entrada e meio), para publicar e validar
  storyboard.json  o que foi lido do brief (base para comentar cena a cena)
  quadros/         os JPGs

Funciona com qualquer brief de vídeo que tenha `cenas` com `de` (reels-broll, reels-historia, reels-motion...).
Os quadros saem do próprio template (render.py, mesmo seek(t) do vídeo final), então o que o Diego aprova é o que vai
sair. Os callouts do brief (`callouts`: [{tipo, at, ...}], ver hf.py) entram por cima do quadro em que aparecem.
Leva poucos segundos por cena; o render completo só depois do ok.
"""
import argparse, html, json, re, subprocess, sys, tempfile
from pathlib import Path

STUDIO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(STUDIO / "engine")); sys.path.insert(0, str(Path(__file__).parent))

OBJ = {"encaixe": "vídeo encaixado em moldura", "polaroide": "polaroide que cai", "polaroides": "polaroides caindo uma a uma",
       "plano": "plano alimentar impresso (marca-texto no item)", "ficha": "ficha da consulta escrita à mão",
       "duvida": "cartão de dúvida com opções alternando", "busca": "cartões espalhados + lupa que salta",
       "gemeas": "duas folhas que se aproximam e se afastam", "perde": "anotações que escorregam e somem",
       "nota": "folha de caderno que se escreve na hora", "direct": "direct do Instagram: 'Quero testar' digitado e enviado",
       "pilulas": "pílulas que entram com pop"}
ENTRA = {"flash": "flash claro", "mergulho": "mergulho no escuro", "fusao": "fusão", None: "corte seco"}
EXTRA = {"falas": "balões com o que a paciente contou", "luz": "luz de janela atravessando (tempo passando)",
         "giro": "card girando no canto", "escuro": "trecho em vídeo escuro", "bg": "vídeo de fundo em tela cheia"}

def cenas_do(B):
    C = sorted(B["cenas"], key=lambda c: c["de"]); T = float(B["duration"])
    for i, c in enumerate(C): c["_ate"] = float(c.get("ate") or (C[i + 1]["de"] if i + 1 < len(C) else T))
    return C

def palavras_cena(c):
    vis, fala = [], []
    for b in (c.get("texto") or {}).get("blocos", []):
        for l in b.get("linhas", []):
            for p in l.get("p", []):
                w = p[0]; fala.append(w.lstrip("-"))
                if not w.startswith("-"): vis.append(w)
            vis.append("/")
        vis.append("//")
    tela = re.sub(r"\s*/\s*(//\s*)?", lambda m: " · " if m.group(1) else " / ", " ".join(vis)).strip(" /·")
    return " ".join(fala), tela

def fala_vo(B, de, ate, palavras_json=None):
    if palavras_json and Path(palavras_json).exists():
        ps = json.loads(Path(palavras_json).read_text())
        ps = ps.get("palavras") or (ps["w"] if isinstance(ps.get("w"), list) else [w for f in ps.get("vo", []) for w in f.get("w", [])])
        return " ".join(w[0] for w in ps if de - .05 <= w[1] < ate - .05)
    return ""

def motion(c):
    m = [ENTRA.get(c.get("entra"), c.get("entra")), f"fundo {c.get('fundo', 'claro')}"]
    o = c.get("obj")
    if o: m.append(OBJ.get(o.get("tipo"), o.get("tipo")) + (f" ({o['tag']})" if o.get("tag") else ""))
    m += [EXTRA.get(k, k) for k in c if k in EXTRA]
    return " · ".join(x for x in m if x)

def midia(c):
    out = []
    def achar(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k == "src" and isinstance(v, str): out.append(v)
                else: achar(v)
        elif isinstance(x, list): [achar(y) for y in x]
    achar(c)
    return ", ".join(n if (STUDIO / f).exists() else f"{n} (FALTA NO ACERVO)" for f, n in dict.fromkeys((f, f.split("/")[-1]) for f in out))

def sons(B, de, ate):
    from collections import Counter
    c = Counter(s["type"] for s in B.get("sfx", []) if de <= s["at"] < ate)
    return ", ".join(f"{t} ×{n}" if n > 1 else t for t, n in c.items())

def callout_png(c, pasta):
    """Quadro do callout com fundo transparente, no instante t do próprio callout."""
    from hf import callout
    t = c.get("_t", 1.0); args = {k: v for k, v in c.items() if not k.startswith("_") and k not in ("tipo", "at")}
    with tempfile.TemporaryDirectory() as d:
        mov = callout(c["tipo"], Path(d) / "c.mov", quality="draft", **args)
        png = pasta / f"callout-{c['tipo']}-{c['at']:.2f}-{t:.2f}.png"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(mov), "-frames:v", "1", "-pix_fmt", "rgba", str(png)], check=True)
    return png

def capturar(template, brief, tempos, pasta, calls):
    from playwright.sync_api import sync_playwright
    from render import serve, open_page, seek
    from PIL import Image
    httpd, port = serve(); arqs = []
    with sync_playwright() as pw:
        b, page, size, meta, errs = open_page(pw, port, template, brief)
        for t in tempos:
            seek(page, t)
            try: page.wait_for_function("[...document.querySelectorAll('video')].every(v => v.readyState >= 2 || !v.currentSrc)", timeout=4000)
            except Exception: pass
            f = pasta / f"q-{t:06.2f}.jpg"
            page.query_selector("#frame").screenshot(path=str(f), type="jpeg", quality=88); arqs.append(f)
        b.close()
    httpd.shutdown()
    for f, t in zip(arqs, tempos):  # callouts ativos nesse instante
        for c in calls:
            if c["at"] <= t < c["at"] + float(c.get("dur", 2.6)):
                im = Image.open(f).convert("RGBA"); ov = Image.open(callout_png(dict(c, _t=t - c["at"]), pasta)).convert("RGBA")
                im.alpha_composite(ov.resize(im.size)); im.convert("RGB").save(f, quality=88)
    return arqs

def prancha(linhas, out, titulo):
    from PIL import Image, ImageDraw, ImageFont
    F = STUDIO / "brand" / "fonts"
    def fnt(n, s):
        try: return ImageFont.truetype(str(F / n), s)
        except Exception: return ImageFont.load_default()
    # woff2 não abre no Pillow: usa DejaVu do sistema se precisar
    try: reg = ImageFont.truetype("DejaVuSans.ttf", 19); neg = ImageFont.truetype("DejaVuSans-Bold.ttf", 22); big = ImageFont.truetype("DejaVuSans-Bold.ttf", 34)
    except Exception: reg = neg = big = ImageFont.load_default()
    cols, cw, iw, ih = 3, 600, 270, 480; ch = ih + 40
    rows = (len(linhas) - 1) // cols + 1
    P = Image.new("RGB", (cols * cw + 40, rows * ch + 110), (244, 245, 241)); d = ImageDraw.Draw(P)
    d.text((24, 26), titulo, font=big, fill=(0, 0, 0)); d.text((24, 70), "Storyboard para validar antes do render · quadro do meio de cada cena", font=reg, fill=(105, 112, 100))
    def quebra(txt, larg, f):
        out, l = [], ""
        for w in txt.split():
            if d.textlength(l + " " + w, font=f) > larg and l: out.append(l); l = w
            else: l = (l + " " + w).strip()
        return out + ([l] if l else [])
    for k, L in enumerate(linhas):
        x, y = 20 + k % cols * cw, 110 + k // cols * ch
        d.rounded_rectangle((x, y, x + cw - 20, y + ch - 20), 16, fill=(255, 255, 255), outline=(216, 213, 204))
        im = Image.open(L["quadros"][-1]).resize((iw, ih)); P.paste(im, (x + 10, y + 10))
        tx, ty, larg = x + iw + 24, y + 16, cw - iw - 60
        d.text((tx, ty), f"Cena {k + 1} · {L['de']:.1f}-{L['ate']:.1f} s", font=neg, fill=(96, 106, 87)); ty += 34
        for rot, val in (("FALA", L["fala"]), ("TELA", L["tela"]), ("MOTION", L["motion"]), ("CALLOUT", L["callouts"]), ("SOM", L["som"]), ("MÍDIA", L["midia"])):
            if not val: continue
            d.text((tx, ty), rot, font=reg, fill=(105, 112, 100)); ty += 22
            for ln in quebra(val, larg, reg)[:5]: d.text((tx, ty), ln, font=reg, fill=(32, 35, 30)); ty += 22
            ty += 6
            if ty > y + ch - 40: break
    P.save(out, quality=90)

def pagina(linhas, out, titulo, B):
    e = html.escape
    tk = dict(re.findall(r"--([\w-]+):\s*(#[0-9A-Fa-f]{6})", (STUDIO / "brand" / "tokens.css").read_text()))  # cores só de brand/
    claro = f"--bg:{tk['surface']};--card:{tk['paper']};--fg:{tk['ink']};--sub:{tk['muted']};--line:{tk['border']};--acc:{tk['moss']}"
    escuro = f"--bg:{tk['night']};--card:{tk['ink-2']};--fg:{tk['paper']};--sub:{tk['border']};--line:{tk['ink-2']};--acc:{tk['green-soft']};color-scheme:dark"
    cards = []
    for k, L in enumerate(linhas):
        imgs = "".join(f'<figure><img src="quadros/{Path(q).name}" alt="quadro {t:.1f} s"><figcaption>{t:.1f} s</figcaption></figure>' for q, t in zip(L["quadros"], L["tempos"]))
        info = "".join(f"<dt>{r}</dt><dd>{e(v)}</dd>" for r, v in (("Fala", L["fala"]), ("Texto na tela", L["tela"]), ("Motion", L["motion"]),
                                                                    ("Callouts", L["callouts"]), ("Som", L["som"]), ("Mídia", L["midia"])) if v)
        cards.append(f'<article><header><span class="n">Cena {k + 1}</span><span class="t">{L["de"]:.1f} a {L["ate"]:.1f} s · {L["ate"] - L["de"]:.1f} s</span></header>'
                     f'<div class="qs">{imgs}</div><dl>{info}</dl></article>')
    leg = (B.get("legenda") or {}).get("instagram", "")
    # página para publicar como Artifact (o publicador põe doctype/head/body): tokens da marca, tema claro e escuro
    Path(out).write_text(f"""<title>Storyboard {e(titulo)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
/* layout: uma coluna de cenas; cada cena = quadros à esquerda, roteiro técnico à direita (empilha no celular) */
:root{{{claro}}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{{escuro}}}}}
:root[data-theme="dark"]{{{escuro}}}
@font-face{{font-family:"Plus Jakarta Sans";src:url("fonts/plus-jakarta-sans-latin-500-normal.woff2") format("woff2")}}
@font-face{{font-family:"DM Serif Display";src:url("fonts/dm-serif-display-latin-400-normal.woff2") format("woff2")}}
body{{background:var(--bg);color:var(--fg);font:16px/1.5 "Plus Jakarta Sans",system-ui,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding-block:32px 64px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
h1{{font:400 44px/1.05 "DM Serif Display",Georgia,serif;margin:0 0 6px;text-wrap:balance}} h2{{font:400 28px "DM Serif Display",Georgia,serif}}
.sub{{color:var(--sub);margin:0 0 28px;max-width:65ch}}
.cenas{{display:grid;gap:18px}}
article{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px;display:grid;grid-template-columns:auto minmax(0,1fr);gap:20px}}
header{{grid-column:1/-1;display:flex;gap:14px;align-items:baseline;flex-wrap:wrap}} .n{{font:400 26px "DM Serif Display",Georgia,serif}}
.t{{color:var(--acc);font-weight:600;font-variant-numeric:tabular-nums}}
.qs{{display:flex;gap:10px}} figure{{margin:0}} img{{width:180px;max-width:100%;border-radius:8px;border:1px solid var(--line);display:block}}
figcaption{{font-size:12px;color:var(--sub);text-align:center;font-variant-numeric:tabular-nums}}
dl{{margin:0;min-width:0}} dt{{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--sub);margin-top:8px}} dd{{margin:2px 0 0}}
pre{{white-space:pre-wrap;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;font:inherit}}
@media (max-width:720px){{article{{grid-template-columns:1fr}} .qs img{{width:100%}} .qs figure{{flex:1}}}}
</style>
<main><h1>{e(titulo)}</h1>
<p class="sub">Storyboard para validar antes do render: {B['duration']:.1f} s, {len(linhas)} cenas. Os quadros saem do mesmo template do vídeo final. Responda no thread com o número da cena e o ajuste.</p>
<div class="cenas">{''.join(cards)}</div>{f'<h2>Legenda do post</h2><pre>{e(leg)}</pre>' if leg else ''}</main>
""", encoding="utf-8")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("brief"); ap.add_argument("--template"); ap.add_argument("--out"); ap.add_argument("--palavras", help="voz.palavras.json / voz.frases.json para a fala exata")
    ap.add_argument("--titulo"); x = ap.parse_args()
    B = json.loads(Path(x.brief).read_text(encoding="utf-8")); nome = Path(x.brief).stem
    tpl = x.template or B.get("template") or ("templates/reels-broll" if "reels-broll" in x.brief else None)
    if not tpl: sys.exit("Diga o template com --template")
    out = Path(x.out or STUDIO / "out" / "storyboard" / nome); q = out / "quadros"; q.mkdir(parents=True, exist_ok=True)
    for f in q.glob("*"): f.unlink()
    C = cenas_do(B); tempos = []
    for c in C:
        de, ate = c["de"], c["_ate"]; c["_t"] = [round(min(de + .45, ate - .05), 2), round(de + (ate - de) * .62, 2)]; tempos += c["_t"]
    calls = B.get("callouts", [])
    arqs = dict(zip(tempos, capturar(tpl, x.brief, tempos, q, calls)))
    linhas = []
    for c in C:
        fala, tela = palavras_cena(c)
        fala = fala_vo(B, c["de"], c["_ate"], x.palavras) or fala
        cs = "; ".join(f"{k['tipo']} '{k.get('texto', '')}' em {k['at']:.1f} s" for k in calls if c["de"] <= k["at"] < c["_ate"])
        linhas.append({"de": c["de"], "ate": c["_ate"], "tempos": c["_t"], "quadros": [str(arqs[t]) for t in c["_t"]], "fala": fala, "tela": tela,
                       "motion": motion(c), "callouts": cs, "som": sons(B, c["de"], c["_ate"]), "midia": midia(c)})
    titulo = x.titulo or nome
    (out / "storyboard.json").write_text(json.dumps({"brief": x.brief, "template": tpl, "cenas": linhas}, ensure_ascii=False, indent=1), encoding="utf-8")
    prancha(linhas, out / "storyboard.png", titulo)
    (out / "fonts").mkdir(exist_ok=True)
    for f in ("plus-jakarta-sans-latin-500-normal.woff2", "dm-serif-display-latin-400-normal.woff2"):
        (out / "fonts" / f).write_bytes((STUDIO / "brand" / "fonts" / f).read_bytes())
    pagina(linhas, out / "index.html", titulo, B)
    print(f"✓ storyboard em {out}: {len(linhas)} cenas · storyboard.png · index.html")

if __name__ == "__main__":
    main()
