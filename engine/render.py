#!/usr/bin/env python3
"""
Cauly render — transforma qualquer template em PNG, carrossel, MP4 ou contact sheet.

  python engine/render.py still   templates/post-estatico --data briefs/x.json --out out/x.png
  python engine/render.py slides  templates/carrossel     --data briefs/y.json --outdir out/y
  python engine/render.py sheet   templates/post-animado  --data briefs/z.json --out out/z-sheet.png
  python engine/render.py video   templates/post-animado  --data briefs/z.json --out out/z.mp4 [--draft]
        [--audio voz.wav] [--music trilha.mp3]

Como funciona: sobe um servidor local na raiz do repo, abre o template no Chromium headless com
?render=1, chama window.seek(t) frame a frame e captura. Mesma técnica do howseen-ai/claude-motion-design
e dos sims do whaleyxbt/claude-motion: o vídeo é uma função pura do tempo, então cada frame é exato.
"""
import argparse, functools, http.server, json, math, os, shutil, socketserver, subprocess, sys, threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        """Servidor local com suporte a Range (o Chromium precisa disso para dar seek em vídeo)."""
        def log_message(self, *a, **k):
            pass

        def send_head(self):
            rng = self.headers.get("Range")
            path = self.translate_path(self.path)
            if not rng or not os.path.isfile(path):
                return super().send_head()
            size = os.path.getsize(path)
            start_s, _, end_s = rng.replace("bytes=", "").partition("-")
            start = int(start_s) if start_s else 0
            end = min(int(end_s) if end_s else size - 1, size - 1)
            f = open(path, "rb"); f.seek(start)
            self.send_response(206)
            self.send_header("Content-Type", self.guess_type(path))
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
            self.send_header("Content-Length", str(end - start + 1))
            self.end_headers()
            self._remaining = end - start + 1
            return f

        def copyfile(self, source, outputfile):
            n = getattr(self, "_remaining", None)
            if n is None:
                return super().copyfile(source, outputfile)
            while n > 0:
                chunk = source.read(min(65536, n))
                if not chunk:
                    break
                try:
                    outputfile.write(chunk)
                except (BrokenPipeError, ConnectionResetError):
                    break
                n -= len(chunk)
            self._remaining = None
    handler = functools.partial(Quiet, directory=str(ROOT))
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, httpd.server_address[1]


def rel(p):
    return "/" + str(Path(p).resolve().relative_to(ROOT)).replace(os.sep, "/")


def open_page(pw, port, template, data, scale=1.0, query=""):
    url = f"http://127.0.0.1:{port}{rel(Path(template) / 'index.html')}?render=1"
    if query:
        url += "&" + query
    if data:
        url += "&data=" + rel(data)
    kw = {}
    if not os.path.exists(pw.chromium.executable_path):
        # nuvem: Chromium pré-instalado pode ser de outra versão que a do pacote Python
        for c in ("/opt/pw-browsers/chromium", "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"):
            if os.path.exists(c):
                kw["executable_path"] = c
                break
    browser = pw.chromium.launch(args=["--disable-web-security", "--autoplay-policy=no-user-gesture-required"], **kw)
    # tamanho real vem do template; abrimos grande e ajustamos
    page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=scale)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" and "404" not in m.text else None)
    page.goto(url)
    try:
        page.wait_for_function("window.__ready === true", timeout=30000)
    except Exception:
        print("Template não ficou pronto. Erros:", *errors, sep="\n  ")
        raise
    w, h = page.evaluate("[window.WIDTH, window.HEIGHT]")
    page.set_viewport_size({"width": w, "height": h})
    meta = page.evaluate("({d: window.DURATION, fps: window.FPS, tl: window.TIMELINE, slides: window.SLIDES})")
    return browser, page, (w, h), meta, errors


def shot(page, path=None, fmt="png"):
    el = page.query_selector("#frame")
    return el.screenshot(path=path, type=fmt, **({"quality": 95} if fmt == "jpeg" else {}))


def seek(page, t):
    page.evaluate("t => window.seek(t)", t)


def flatten_beats(tl, prefix=""):
    out = []
    for k, v in (tl or {}).items():
        if isinstance(v, (int, float)):
            out.append((prefix + k, float(v)))
        elif isinstance(v, dict):
            out += flatten_beats(v, prefix + k + ".")
    return sorted(out, key=lambda x: x[1])


def cmd_still(a):
    from playwright.sync_api import sync_playwright
    httpd, port = serve()
    with sync_playwright() as pw:
        b, page, size, meta, errs = open_page(pw, port, a.template, a.data, a.scale, a.query or "")
        if a.t is not None:
            seek(page, a.t)
        else:
            # estático: frame final; animado: frame "pôster" (último hold)
            seek(page, meta["d"] - 0.05 if meta["d"] else 0)
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        shot(page, a.out)
        b.close()
    httpd.shutdown()
    print("✓", a.out, f"{size[0]}x{size[1]}")


def cmd_slides(a):
    from playwright.sync_api import sync_playwright
    httpd, port = serve()
    out = Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b, page, size, meta, errs = open_page(pw, port, a.template, a.data, a.scale)
        n = meta["slides"] or 1
        for i in range(n):
            page.evaluate("i => window.showSlide(i)", i)
            p = out / f"slide-{i+1:02d}.png"
            shot(page, str(p))
            print("✓", p)
        b.close()
    httpd.shutdown()
    if a.sheet:
        contact([str(out / f"slide-{i+1:02d}.png") for i in range(n)], [f"{i+1}" for i in range(n)], str(out / "_sheet.png"), cols=min(n, 5))


def contact(paths, labels, out, cols=4, tile_w=360):
    from PIL import Image, ImageDraw, ImageFont
    ims = [Image.open(p).convert("RGB") for p in paths]
    w0, h0 = ims[0].size
    tw, th = tile_w, round(tile_w * h0 / w0)
    rows = math.ceil(len(ims) / cols)
    pad, lab = 16, 28
    sheet = Image.new("RGB", (cols * (tw + pad) + pad, rows * (th + lab + pad) + pad), (236, 236, 236))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 16)
    except Exception:
        font = ImageFont.load_default()
    for i, (im, l) in enumerate(zip(ims, labels)):
        x = pad + (i % cols) * (tw + pad); y = pad + (i // cols) * (th + lab + pad)
        sheet.paste(im.resize((tw, th), Image.LANCZOS), (x, y + lab))
        d.text((x, y + 4), l, fill=(33, 33, 33), font=font)
    sheet.save(out)
    print("✓ contact sheet", out)


def cmd_sheet(a):
    from playwright.sync_api import sync_playwright
    httpd, port = serve()
    # pasta própria por saída: duas pranchas em paralelo não se misturam
    tmp = Path(ROOT / "out" / f".sheet-{Path(a.out).stem}"); shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    with sync_playwright() as pw:
        b, page, size, meta, errs = open_page(pw, port, a.template, a.data, 0.5)
        if a.every:
            t0, t1 = a.start or 0, a.end or meta["d"]
            beats = [(f"{t:.2f}s", t) for t in [t0 + i * a.every for i in range(int((t1 - t0) / a.every) + 1)]]
        else:
            beats = [(f"{n} · {t:.2f}s", t + 0.02) for n, t in flatten_beats(meta["tl"])]
            beats.append((f"final · {meta['d']:.2f}s", meta["d"] - 0.05))
        paths, labels = [], []
        for i, (n, t) in enumerate(beats):
            seek(page, min(max(t, 0), meta["d"]))
            p = tmp / f"{i:03d}.png"; shot(page, str(p)); paths.append(str(p)); labels.append(n)
        b.close()
    httpd.shutdown()
    contact(paths, labels, a.out, cols=a.cols)
    if errs:
        print("⚠ erros no console:", *errs, sep="\n  ")


def cmd_video(a):
    from playwright.sync_api import sync_playwright
    httpd, port = serve()
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    silent = out.with_suffix(".silent.mp4") if (a.audio or a.music) else out
    with sync_playwright() as pw:
        # --hq: captura em 2x e reduz para 1080x1920 (supersampling: bordas, ícones e texto mais nítidos, crf 15)
        scale = 0.5 if a.draft else (2.0 if a.hq else 1.0)
        b, page, (w, h), meta, errs = open_page(pw, port, a.template, a.data, scale, a.query or "")
        fps = a.fps or meta["fps"]; dur = a.duration or meta["d"]
        n = int(round(dur * fps))
        sc_out = 0.5 if a.draft else 1.0
        W, H = int(w * sc_out) // 2 * 2, int(h * sc_out) // 2 * 2
        ff = subprocess.Popen([
            "ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-i", "-",
            "-vf", f"scale={W}:{H}:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-preset", "medium" if not a.draft else "veryfast",
            "-crf", "24" if a.draft else ("15" if a.hq else "20"), "-movflags", "+faststart",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(silent)], stdin=subprocess.PIPE)
        for i in range(n):
            seek(page, i / fps)
            ff.stdin.write(shot(page, fmt="jpeg" if a.draft else "png"))
            if i % max(1, n // 10) == 0:
                print(f"  frame {i}/{n}", flush=True)
        ff.stdin.close(); ff.wait()
        b.close()
    httpd.shutdown()
    if a.audio or a.music:
        mux(silent, out, a.audio, a.music, dur)
        silent.unlink(missing_ok=True)
    print("✓", out, f"{dur:.1f}s @ {fps}fps")
    if errs:
        print("⚠ erros no console:", *errs, sep="\n  ")


def mux(video, out, voice, music, dur):
    """Voz em primeiro plano, música abaixada sob a voz (sidechain), master em −14 LUFS."""
    inputs = ["-i", str(video)]
    if voice:
        inputs += ["-i", voice]
    if music:
        inputs += ["-stream_loop", "-1", "-i", music]
    if voice and music:
        fc = ("[2:a]volume=0.35,afade=t=out:st={fo}:d=1.5[m];"
              "[m][1:a]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];"
              "[md][1:a]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]").format(fo=max(0, dur - 1.5))
    elif voice:
        fc = "[1:a]loudnorm=I=-14:TP=-1.5[a]"
    else:
        fc = "[1:a]afade=t=out:st={fo}:d=1.5,loudnorm=I=-14:TP=-1.5[a]".format(fo=max(0, dur - 1.5))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur}", str(out)], check=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    for name in ["still", "slides", "sheet", "video"]:
        s = sp.add_parser(name); s.add_argument("template"); s.add_argument("--data"); s.add_argument("--query", help="parâmetros extras da URL, ex.: scene=caderno ou clean=1")
        if name == "still":
            s.add_argument("--out", required=True); s.add_argument("--t", type=float); s.add_argument("--scale", type=float, default=1.0)
        if name == "slides":
            s.add_argument("--outdir", required=True); s.add_argument("--scale", type=float, default=1.0); s.add_argument("--sheet", action="store_true")
        if name == "sheet":
            s.add_argument("--out", required=True); s.add_argument("--every", type=float); s.add_argument("--cols", type=int, default=4)
            s.add_argument("--from", dest="start", type=float); s.add_argument("--to", dest="end", type=float)
        if name == "video":
            s.add_argument("--out", required=True); s.add_argument("--fps", type=int); s.add_argument("--duration", type=float)
            s.add_argument("--draft", action="store_true"); s.add_argument("--hq", action="store_true"); s.add_argument("--audio"); s.add_argument("--music")
    a = p.parse_args()
    {"still": cmd_still, "slides": cmd_slides, "sheet": cmd_sheet, "video": cmd_video}[a.cmd](a)


if __name__ == "__main__":
    main()
