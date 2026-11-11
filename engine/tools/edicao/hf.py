#!/usr/bin/env python3
"""HyperFrames no estúdio: callouts e motion em HTML + GSAP, renderizados com fundo transparente para sobrepor.

  python engine/tools/edicao/hf.py callout anel --texto "o que ela contou" --x 240 --y 820 --w 600 --h 180 --out out/c.mov
  python engine/tools/edicao/hf.py callout contador --valor 3 --sufixo " linhas" --texto "no papel" --out out/c.mov
  python engine/tools/edicao/hf.py callout seta --texto "aqui" --x 120 --y 600 --ax 640 --ay 1100 --out out/c.webm
  python engine/tools/edicao/hf.py quadro anel --texto "..." --t 1.2 --fundo claro --out out/c.png   (prévia de um quadro)
  python engine/tools/edicao/hf.py lote callouts.json                                                   (vários de uma vez)
  python engine/tools/edicao/hf.py aplicar briefs/X.json out/X-sem-callout.mp4 --out out/X.mp4         (callouts do brief)
  python engine/tools/edicao/hf.py cli -- <args do hyperframes>   (lint, preview, catalog, snapshot, beats, audio...)

Tipos: anel, seta, pilula, contador, traco, titulo, palavras. Coordenadas no quadro 1080×1920 (Reels); respeitar a
área útil (y 230 a 1415, docs/area-segura.md). Saída .mov = ProRes 4444 com alfa (melhor para sobrepor); .webm = VP9
com alfa (menor); .mp4 sai sem alfa (use --fundo claro/escuro para prévia). Depois:
  python engine/tools/edicao/cortes.py sobrepor base.mp4 out/c.mov --em 3.2 --out final.mp4

O template fica em templates/hyperframes-callouts (um index.html com variáveis). Marca e GSAP são copiados para
templates/<x>/_vendor/ antes de cada render (pasta ignorada pelo git): cores e fontes saem só de brand/.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

STUDIO = Path(__file__).resolve().parents[3]
HF = STUDIO / "engine" / "hyperframes"
BIN = HF / "node_modules" / ".bin" / "hyperframes"
TPL = STUDIO / "templates" / "hyperframes-callouts"
CAMPOS = ["texto", "sub", "x", "y", "w", "h", "ax", "ay", "valor", "sufixo", "tema", "dur", "fundo"]

def env():
    e = dict(os.environ, HYPERFRAMES_SKIP_SKILLS="1", HYPERFRAMES_TELEMETRY="0", DO_NOT_TRACK="1")
    for c in ("/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell",):
        if os.path.exists(c) and "HYPERFRAMES_BROWSER_PATH" not in e: e["HYPERFRAMES_BROWSER_PATH"] = c
    return e

def vendor(tpl=TPL):
    if not BIN.exists(): sys.exit("HyperFrames não instalado: rode engine/tools/edicao/instalar.sh")
    v = Path(tpl) / "_vendor"; (v / "brand").mkdir(parents=True, exist_ok=True)
    shutil.copy(HF / "node_modules" / "gsap" / "dist" / "gsap.min.js", v / "gsap.min.js")
    shutil.copy(STUDIO / "brand" / "tokens.css", v / "brand" / "tokens.css")
    shutil.copytree(STUDIO / "brand" / "fonts", v / "brand" / "fonts", dirs_exist_ok=True)

def hf(*args, cwd=None):
    return subprocess.run([str(BIN), *map(str, args)], cwd=cwd, env=env(), check=True)

def variaveis(tipo, a):
    v = {"tipo": tipo}
    for k in CAMPOS:
        x = a.get(k)
        if x is not None: v[k] = x
    return v

def callout(tipo, out, quality="looks", **a):
    vendor(); out = Path(out).resolve(); out.parent.mkdir(parents=True, exist_ok=True)
    fmt = {".mov": "mov", ".webm": "webm", ".mp4": "mp4", ".gif": "gif"}[out.suffix]
    dur = float(a.get("dur") or 2.6)
    hf("render", TPL, "--format", fmt, "--quality", quality, "--variables", json.dumps(variaveis(tipo, a), ensure_ascii=False),
       "-o", out, "--quiet", "--workers", "2", cwd=TPL)
    print(f"✓ {out} ({tipo}, {dur} s)")
    return out

def quadro(tipo, out, t=1.2, **a):
    vendor(); out = Path(out).resolve()
    with tempfile.TemporaryDirectory() as d:
        mp4 = Path(d) / "c.mp4"
        a.setdefault("fundo", "claro")
        callout(tipo, mp4, quality="draft", **a)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(mp4), "-frames:v", "1", str(out)], check=True)
    print("✓", out)

def aplicar(brief, video, out):
    """Renderiza os `callouts` do brief ([{tipo, at, texto, x, y, ...}]) e sobrepõe todos ao vídeo num passe de FFmpeg."""
    B = json.loads(Path(brief).read_text(encoding="utf-8")); calls = B.get("callouts", [])
    if not calls: shutil.copy(video, out); print("(brief sem callouts)"); return
    pasta = STUDIO / "out" / "callouts" / Path(brief).stem; pasta.mkdir(parents=True, exist_ok=True); movs = []
    for i, c in enumerate(calls):
        c = dict(c); tipo, at = c.pop("tipo"), float(c.pop("at"))
        m = pasta / f"{i:02d}-{tipo}.mov"
        cfg = pasta / f"{i:02d}-{tipo}.json"; novo = json.dumps(dict(c, tipo=tipo), sort_keys=True, ensure_ascii=False)
        if not (m.exists() and cfg.exists() and cfg.read_text() == novo):
            callout(tipo, m, **c); cfg.write_text(novo)
        movs.append((m, at, float(c.get("dur") or 2.6)))
    ins = ["-i", str(video)] + sum((["-i", str(m)] for m, _, _ in movs), [])
    fc, ant = [], "0:v"
    for k, (m, at, d) in enumerate(movs, 1):
        fc.append(f"[{k}:v]setpts=PTS-STARTPTS+{at}/TB,format=rgba[o{k}]")
        fc.append(f"[{ant}][o{k}]overlay=eof_action=pass:enable='between(t,{at},{at + d})'[v{k}]"); ant = f"v{k}"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", f"[{ant}]", "-map", "0:a?",
                    "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(out)], check=True)
    print(f"✓ {out}: {len(movs)} callouts sobrepostos")

def args_callout(sp, nome):
    s = sp.add_parser(nome); s.add_argument("tipo"); s.add_argument("--out", required=True)
    for k in CAMPOS: s.add_argument("--" + k, type=float if k in ("x", "y", "w", "h", "ax", "ay", "valor", "dur") else str)
    return s

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(dest="cmd", required=True)
    args_callout(sp, "callout").add_argument("--quality", default="looks")
    args_callout(sp, "quadro").add_argument("--t", type=float, default=1.2)
    s = sp.add_parser("lote"); s.add_argument("json")
    s = sp.add_parser("aplicar"); s.add_argument("brief"); s.add_argument("video"); s.add_argument("--out", required=True)
    s = sp.add_parser("cli"); s.add_argument("resto", nargs=argparse.REMAINDER)
    x = ap.parse_args()
    if x.cmd == "cli":
        vendor(); hf(*[r for r in x.resto if r != "--"], cwd=TPL)
    elif x.cmd == "aplicar": aplicar(x.brief, x.video, x.out)
    elif x.cmd == "lote":
        for c in json.load(open(x.json)): c = dict(c); callout(c.pop("tipo"), c.pop("out"), **c)
    else:
        a = {k: getattr(x, k) for k in CAMPOS}
        callout(x.tipo, x.out, x.quality, **a) if x.cmd == "callout" else quadro(x.tipo, x.out, x.t, **a)
