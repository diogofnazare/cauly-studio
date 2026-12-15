#!/usr/bin/env python3
"""Acervo de mídia da Cauly (repositório diogofnazare/cauly-acervo, clonado ao lado deste: ../cauly-acervo).

Regra: procurar no acervo antes de baixar qualquer coisa nova. Tudo o que for baixado entra aqui (otimizado, com
fonte, licença e etiquetas) e depois é apagado do computador do Diogo.

  python engine/tools/acervo.py buscar noite teclado            # procura por etiqueta/descrição
  python engine/tools/acervo.py buscar --tipo musica tensao
  python engine/tools/acervo.py adicionar ARQUIVO --tipo video --fonte pexels --url URL --autor NOME \
      --tags noite,teclado,dor --desc "mãos digitando à noite" [--licenca pexels] [--nome noite-teclado] [--max 12]
  python engine/tools/acervo.py salvar "mensagem"               # commit + push do acervo

Tipos e pastas: video/ (webm VP9 1080 de largura, até --max s), foto/ (jpg 1600 px), musica/ (mp3), sfx/,
referencia/ (Pinterest e afins: SÓ inspiração, nunca entra numa peça). No brief, use o caminho `assets/acervo/<arquivo>`
(assets/acervo é um atalho local para ../cauly-acervo).
"""
import argparse, json, os, shutil, subprocess, sys, datetime, re, unicodedata
from pathlib import Path

STUDIO = Path(__file__).resolve().parents[2]
ACERVO = Path(os.environ.get("CAULY_ACERVO", STUDIO.parent / "cauly-acervo"))
CAT = ACERVO / "catalogo.json"
LIC = {
    "pexels": "Licença Pexels: uso livre, inclusive comercial, sem atribuição obrigatória.",
    "pixabay": "Licença de Conteúdo Pixabay: uso comercial livre, sem atribuição; não revender o arquivo sozinho.",
    "unsplash": "Licença Unsplash: uso livre, inclusive comercial.",
    "proprio": "Material próprio da Cauly.",
    "referencia": "SÓ REFERÊNCIA. Sem licença de uso: não pode aparecer em peça publicada.",
}
PASTA = {"video": "video", "foto": "foto", "musica": "musica", "sfx": "sfx", "referencia": "referencia"}

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def load():
    return json.loads(CAT.read_text()) if CAT.exists() else []

def save(c):
    CAT.write_text(json.dumps(sorted(c, key=lambda x: x["arquivo"]), ensure_ascii=False, indent=1) + "\n")

def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    try: return round(float(r.stdout.strip()), 1)
    except ValueError: return None

def link():
    l = STUDIO / "assets" / "acervo"
    if not l.exists(): l.symlink_to(ACERVO)

def buscar(a):
    c = load(); termos = [slug(t) for t in a.termos]
    res = []
    for it in c:
        if a.tipo and it["tipo"] != a.tipo: continue
        texto = slug(" ".join([it["arquivo"], it.get("desc", ""), " ".join(it.get("tags", [])), it.get("autor", "")]))
        n = sum(t in texto for t in termos)
        if n or not termos: res.append((n, it))
    for n, it in sorted(res, key=lambda x: -x[0])[: a.n]:
        aviso = "  [SÓ REFERÊNCIA]" if it["tipo"] == "referencia" else ""
        print(f"{it['arquivo']:55s} {it.get('dur') or '':>6} {', '.join(it.get('tags', []))}{aviso}\n    {it.get('desc','')} · {it['fonte']} {it.get('url','')}")
    if not res: print("Nada no acervo. Pesquisar e baixar (Pexels/Pixabay), depois `adicionar`.")

def adicionar(a):
    src = Path(a.arquivo); tipo = a.tipo; fonte = a.fonte
    nome = slug(a.nome or src.stem)
    sub = ACERVO / PASTA[tipo] / (fonte if tipo != "referencia" else "")
    sub.mkdir(parents=True, exist_ok=True)
    if tipo == "video":
        dst = sub / f"{nome}.webm"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(a.inicio), "-t", str(a.max), "-i", str(src), "-an",
                        "-vf", "scale='min(1080,iw)':-2,fps=30", "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "36",
                        "-deadline", "realtime", "-cpu-used", "8", "-row-mt", "1", str(dst)], check=True)
    elif tipo in ("foto", "referencia") and src.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
        dst = sub / f"{nome}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", "scale='min(1600,iw)':-2", "-q:v", "3", str(dst)], check=True)
    else:
        dst = sub / f"{nome}{src.suffix.lower()}"; shutil.copy2(src, dst)
    rel = str(dst.relative_to(ACERVO))
    c = [x for x in load() if x["arquivo"] != rel]
    c.append({"arquivo": rel, "tipo": tipo, "fonte": fonte, "url": a.url or "", "autor": a.autor or "",
              "licenca": LIC.get(a.licenca or ("referencia" if tipo == "referencia" else fonte), a.licenca or ""),
              "tags": [t.strip() for t in (a.tags or "").split(",") if t.strip()], "desc": a.desc or "",
              "dur": dur(dst) if tipo in ("video", "musica", "sfx") else None,
              "mb": round(dst.stat().st_size / 1e6, 2), "adicionado": datetime.date.today().isoformat(), "usado_em": []})
    save(c); link()
    print(f"✓ {rel} ({c[-1]['mb']} MB). Caminho no brief: assets/acervo/{rel}")

def salvar(a):
    g = lambda *x: subprocess.run(["git", "-C", str(ACERVO), *x], check=True)
    g("add", "-A"); r = subprocess.run(["git", "-C", str(ACERVO), "diff", "--cached", "--quiet"])
    if r.returncode == 0: print("Nada novo no acervo."); return
    g("commit", "-qm", a.msg); g("push", "-q", "origin", "main"); print("✓ acervo salvo no GitHub")

ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
b = sp.add_parser("buscar"); b.add_argument("termos", nargs="*"); b.add_argument("--tipo", choices=list(PASTA)); b.add_argument("-n", type=int, default=15); b.set_defaults(f=buscar)
d = sp.add_parser("adicionar"); d.add_argument("arquivo"); d.add_argument("--tipo", required=True, choices=list(PASTA))
d.add_argument("--fonte", required=True); d.add_argument("--url"); d.add_argument("--autor"); d.add_argument("--licenca")
d.add_argument("--tags"); d.add_argument("--desc"); d.add_argument("--nome"); d.add_argument("--max", type=float, default=12); d.add_argument("--inicio", type=float, default=0)
d.set_defaults(f=adicionar)
s = sp.add_parser("salvar"); s.add_argument("msg"); s.set_defaults(f=salvar)
a = ap.parse_args()
if not ACERVO.exists(): sys.exit(f"Acervo não encontrado em {ACERVO}. Clone: git clone https://github.com/diogofnazare/cauly-acervo {ACERVO}")
link()
a.f(a)
