#!/usr/bin/env python3
"""Render de vídeo em paralelo: divide os frames em blocos, abre um Chromium por bloco e junta no fim.
Mesmo resultado do `render.py video` (o vídeo é função pura de t), só que N vezes mais rápido.

  python engine/tools/render_paralelo.py templates/demo-plataforma --data briefs/demo-plataforma.json \
      --out out/demo.mp4 [--jobs 4] [--audio voz.wav] [--music trilha.mp3] [--from 10 --to 20] [--scale 0.5]
"""
import argparse, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import render as R  # noqa: E402


def bloco(args):
    template, data, scale, f0, f1, fps, out = args
    from playwright.sync_api import sync_playwright
    httpd, port = R.serve()
    with sync_playwright() as pw:
        b, page, (w, h), meta, errs = R.open_page(pw, port, template, data, scale)
        W, H = int(w * scale) // 2 * 2, int(h * scale) // 2 * 2
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-i", "-",
                               "-vf", f"scale={W}:{H}:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                               "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], stdin=subprocess.PIPE)
        for i in range(f0, f1):
            R.seek(page, i / fps)
            ff.stdin.write(R.shot(page, fmt="jpeg"))
        ff.stdin.close(); ff.wait(); b.close()
    httpd.shutdown()
    return out, errs


def main():
    p = argparse.ArgumentParser()
    p.add_argument("template"); p.add_argument("--data"); p.add_argument("--out", required=True)
    p.add_argument("--jobs", type=int, default=4); p.add_argument("--scale", type=float, default=1.0)
    p.add_argument("--audio"); p.add_argument("--music")
    p.add_argument("--from", dest="start", type=float); p.add_argument("--to", dest="end", type=float)
    a = p.parse_args()
    from playwright.sync_api import sync_playwright
    httpd, port = R.serve()
    with sync_playwright() as pw:
        b, page, _, meta, _ = R.open_page(pw, port, a.template, a.data)
        b.close()
    httpd.shutdown()
    fps, dur = meta["fps"], meta["d"]
    f0 = int(round((a.start or 0) * fps)); f1 = int(round((a.end if a.end is not None else dur) * fps))
    n = f1 - f0; step = -(-n // a.jobs)
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="render_"))
    jobs = [(a.template, a.data, a.scale, f0 + k * step, min(f1, f0 + (k + 1) * step), fps, str(tmp / f"p{k:02d}.mp4")) for k in range(a.jobs) if f0 + k * step < f1]
    print(f"{n} frames em {len(jobs)} blocos", flush=True)
    with ProcessPoolExecutor(len(jobs)) as ex:
        res = list(ex.map(bloco, jobs))
    for _, errs in res:
        for e in errs:
            print("⚠", e)
    (tmp / "list.txt").write_text("".join(f"file '{o}'\n" for o, _ in res))
    silent = out.with_suffix(".silent.mp4") if (a.audio or a.music) else out
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c", "copy", "-movflags", "+faststart", str(silent)], check=True)
    if a.audio or a.music:
        R.mux(silent, out, a.audio, a.music, n / fps)
        silent.unlink(missing_ok=True)
    print("✓", out, f"{n / fps:.1f}s @ {fps}fps")


if __name__ == "__main__":
    main()
