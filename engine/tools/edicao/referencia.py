#!/usr/bin/env python3
"""yt-dlp para estudar referências (YouTube, Instagram, TikTok, Vimeo...). Baixa NO SERVIDOR, direto para o
cauly-acervo, nunca para o computador do Diego. Referência de terceiros é só estudo: nunca entra numa peça.

  python engine/tools/edicao/referencia.py baixar URL [--slug nome] [--ate 90] [--sem-estudo]
  python engine/tools/edicao/referencia.py estudar ../cauly-acervo/referencia/videos/<slug>/video.mp4

baixar  → ../cauly-acervo/referencia/videos/<data>-<slug>/
          video.mp4 (720p, até --ate s), info.json (link, autor, título, data), LEIA.md (aviso de uso)
estudar → no mesmo diretório: cortes.json (cada troca de plano), quadros/ (um quadro por plano), prancha.jpg,
          fala.palavras.json + fala.srt (Whisper) e ESTUDO.md com ritmo (planos por 10 s, duração média do plano,
          primeiro corte, palavras por segundo) e o roteiro com tempo, para preencher o que copiar e o que trocar
          (skill referencia-para-cauly).

Na nuvem, o YouTube e o Instagram só baixam se o ambiente liberar os domínios (youtube.com, *.googlevideo.com,
instagram.com, *.cdninstagram.com...). Sem isso o yt-dlp falha com erro de rede: ver docs/kit-edicao.md.
Depois de estudar: python engine/tools/acervo.py salvar "referência: <slug>".
"""
import argparse, datetime, json, re, subprocess, sys, unicodedata
from pathlib import Path

STUDIO = Path(__file__).resolve().parents[3]
ACERVO = STUDIO.parent / "cauly-acervo"
sys.path.insert(0, str(Path(__file__).parent))

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:50] or "referencia"

def baixar(url, nome=None, ate=90, estudo=True):
    try: import yt_dlp
    except ImportError: sys.exit("yt-dlp não instalado: rode engine/tools/edicao/instalar.sh")
    with yt_dlp.YoutubeDL({"quiet": True, "skip_download": True}) as y:
        try: meta = y.extract_info(url, download=False)
        except Exception as e:
            sys.exit(f"yt-dlp não alcançou {url}.\n  {str(e)[:300]}\n  Se for erro de rede/proxy, o ambiente da nuvem não libera esse site: ver docs/kit-edicao.md (Rede).")
    d = ACERVO / "referencia" / "videos" / f"{datetime.date.today()}-{slug(nome or meta.get('title') or meta.get('id'))}"
    d.mkdir(parents=True, exist_ok=True)
    opts = {"outtmpl": str(d / "bruto.%(ext)s"), "format": "bv*[height<=720]+ba/b[height<=720]/b", "merge_output_format": "mp4",
            "quiet": True, "noprogress": True}
    if meta.get("duration") and meta["duration"] > ate:
        from yt_dlp.utils import download_range_func
        opts.update(download_ranges=download_range_func(None, [(0, ate)]), force_keyframes_at_cuts=True)
    with yt_dlp.YoutubeDL(opts) as y: y.download([url])
    bruto = next(d.glob("bruto.*"))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(bruto), "-t", str(ate), "-vf", "scale='min(720,iw)':-2", "-c:v", "libx264",
                    "-crf", "28", "-preset", "medium", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(d / "video.mp4")], check=True)
    bruto.unlink()
    info = {k: meta.get(k) for k in ("title", "uploader", "channel", "upload_date", "duration", "view_count", "id", "extractor")}
    info.update(url=url, baixado_em=str(datetime.date.today()), trecho_s=ate, uso="SÓ REFERÊNCIA: estudo de edição; nada entra em peça")
    (d / "info.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / "LEIA.md").write_text(f"# {info['title']}\n\nOrigem: {url}\nAutor: {info.get('uploader') or info.get('channel')}\n\n"
                               "Material de terceiros guardado só para estudo de edição (ritmo, cortes, motion). "
                               "Nenhum quadro, áudio, voz ou música daqui entra numa peça da Cauly.\n", encoding="utf-8")
    print(f"✓ {d / 'video.mp4'}")
    if estudo: estudar(d / "video.mp4")
    return d

def estudar(video, limiar=.32):
    from cortes import info
    video = Path(video).resolve(); d = video.parent; I = info(video); T = I["duracao"]
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", f"select='gt(scene,{limiar})',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    cortes = [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", r)]
    planos = list(zip([0.0] + cortes, cortes + [T]))
    (d / "cortes.json").write_text(json.dumps({"cortes": cortes, "planos": planos}, indent=1))
    q = d / "quadros"; q.mkdir(exist_ok=True)
    for f in q.glob("*.jpg"): f.unlink()
    for i, (a, b) in enumerate(planos[:60]):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(round(a + min(.4, (b - a) / 2), 2)), "-i", str(video), "-frames:v", "1",
                        "-vf", "scale=360:-2", str(q / f"{i:02d}-{a:05.2f}s.jpg")], check=True)
    prancha(sorted(q.glob("*.jpg")), d / "prancha.jpg")
    fala = None
    if I["audio"]:
        try:
            from whisper import transcrever
            fala = transcrever(video, d / "fala")
        except SystemExit as e: print("  (sem transcrição:", e, ")")
    dur = [b - a for a, b in planos]; w = len(fala["palavras"]) if fala else 0
    linhas = [f"# Estudo: {video.parent.name}", "", f"- Duração estudada: {T:.1f} s · {I['w']}x{I['h']} · {I['fps']} fps",
              f"- Planos: {len(planos)} ({len(planos) / T * 10:.1f} a cada 10 s) · plano médio {sum(dur) / len(dur):.2f} s · mais curto {min(dur):.2f} s",
              f"- Primeiro corte: {cortes[0] if cortes else '—'} s" + (f" · fala: {w / T:.1f} palavras/s" if w else ""), "",
              "## Planos", "| # | de | até | s | quadro |", "|---|---|---|---|---|"]
    linhas += [f"| {i} | {a:.2f} | {b:.2f} | {b - a:.2f} | quadros/{i:02d}-{a:05.2f}s.jpg |" for i, (a, b) in enumerate(planos[:60])]
    if fala:
        linhas += ["", "## Fala (Whisper)"] + [f"- {s['de']:.1f}-{s['ate']:.1f} s: {s['texto']}" for s in fala["segmentos"]]
    linhas += ["", "## O que copiar (linguagem) e o que trocar (marca Cauly)", "- Gancho (0-3 s):", "- Ritmo e cortes:",
               "- Motion / callouts:", "- Legenda:", "- Som:", "", "Preencher com a skill referencia-para-cauly. Nada deste vídeo entra numa peça."]
    (d / "ESTUDO.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"✓ estudo em {d}: {len(planos)} planos, prancha.jpg, ESTUDO.md")

def prancha(imgs, out, cols=6):
    from PIL import Image, ImageDraw
    if not imgs: return
    ims = [Image.open(p) for p in imgs]; w = 360; h = max(i.height for i in ims) + 34
    P = Image.new("RGB", (cols * w, ((len(ims) - 1) // cols + 1) * h), "white"); dr = ImageDraw.Draw(P)
    for k, (p, im) in enumerate(zip(imgs, ims)):
        x, y = k % cols * w, k // cols * h; P.paste(im, (x, y + 30)); dr.text((x + 8, y + 8), p.stem.replace("-", "  ", 1), fill="black")
    P.save(out, quality=85)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("baixar"); s.add_argument("url"); s.add_argument("--slug"); s.add_argument("--ate", type=float, default=90); s.add_argument("--sem-estudo", action="store_true")
    s = sp.add_parser("estudar"); s.add_argument("video")
    x = ap.parse_args()
    if x.cmd == "baixar": baixar(x.url, x.slug, x.ate, not x.sem_estudo)
    else: estudar(x.video)
