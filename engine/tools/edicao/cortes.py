#!/usr/bin/env python3
"""FFmpeg para cortes: tira silêncios e vícios da voz bruta, corta trechos, junta, sobrepõe motion e faz a versão leve.

Cada corte grava ao lado um <saida>.cortes.json com os trechos mantidos (no tempo do original) e, se houver
<entrada>.palavras.json (do whisper.py), também <saida>.palavras.json com os tempos já remapeados: a legenda continua
presa à voz sem transcrever de novo.

  python engine/tools/edicao/cortes.py silencios voz.ogg voz-limpa.wav [--min 0.35] [--respiro 0.12]
  python engine/tools/edicao/cortes.py vicios    voz.wav voz-limpa.wav [--palavras voz.palavras.json] [--lista "ãh,éé,hum,tipo assim"]
  python engine/tools/edicao/cortes.py cortar    take.mp4 take-cortado.mp4 --manter "0.4-3.2,4.1-9.8"   (ou --remover "...")
  python engine/tools/edicao/cortes.py juntar    a.mp4 b.mp4 c.mp4 --out todos.mp4
  python engine/tools/edicao/cortes.py sobrepor  base.mp4 callout.mov --em 3.2 --out saida.mp4 [--x 0 --y 0]
  python engine/tools/edicao/cortes.py leve      video.mp4 [--out video-720p.mp4]        (720p para ver no celular)
  python engine/tools/edicao/cortes.py info      arquivo                                   (duração, resolução, fps, áudio)

Os cortes de voz caem dentro do silêncio, com um respiro de cada lado (padrão 0,12 s) e cruzamento de 10 ms para não
estalar. Nunca corta no meio de palavra: com palavras.json, os cortes respeitam o início e o fim de cada palavra.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

VICIOS = ["ãh", "ã", "ah", "éé", "eh", "hum", "hmm", "uhm", "tipo assim", "né"]

def sh(cmd, **k): return subprocess.run(cmd, check=True, **k)

def info(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate,sample_rate",
                        "-of", "json", str(p)], capture_output=True, text=True, check=True)
    j = json.loads(r.stdout); st = j.get("streams", [])
    v = next((s for s in st if s["codec_type"] == "video"), None); a = next((s for s in st if s["codec_type"] == "audio"), None)
    fps = None
    if v and v.get("r_frame_rate", "0/0") != "0/0":
        n, d = v["r_frame_rate"].split("/"); fps = round(int(n) / int(d), 3)
    return {"duracao": float(j["format"]["duration"]), "video": bool(v), "w": v and v.get("width"), "h": v and v.get("height"),
            "fps": fps, "audio": bool(a), "sr": a and int(a.get("sample_rate", 0))}

def detectar_silencios(p, minimo=.35, db=-38):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", f"silencedetect=noise={db}dB:d={minimo}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    ini = list(map(float, re.findall(r"silence_start: (-?[\d.]+)", r))); fim = list(map(float, re.findall(r"silence_end: ([\d.]+)", r)))
    return list(zip(ini, fim + [info(p)["duracao"]] * (len(ini) - len(fim))))

def complemento(remover, T):
    keep, t = [], 0.0
    for a, b in sorted(remover):
        if a > t: keep.append((t, a))
        t = max(t, b)
    if T - t > .02: keep.append((t, T))
    return [(round(max(0, a), 3), round(min(T, b), 3)) for a, b in keep if b - a > .04]

def faixas(txt): return [tuple(map(float, x.split("-"))) for x in txt.split(",") if x.strip()]

def aplicar(entrada, saida, keep, cross=.01):
    """Corta e junta os trechos `keep` do arquivo (vídeo e/ou áudio) num passe só de FFmpeg."""
    I = info(entrada); n = len(keep); fc = []
    for i, (a, b) in enumerate(keep):
        if I["video"]: fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
        if I["audio"]:
            f = min(cross, (b - a) / 4)
            fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d={f},afade=t=out:st={max(0, b - a - f)}:d={f}[a{i}]")
    ins = "".join((f"[v{i}]" if I["video"] else "") + (f"[a{i}]" if I["audio"] else "") for i in range(n))
    fc.append(f"{ins}concat=n={n}:v={int(I['video'])}:a={int(I['audio'])}" + ("[v]" if I["video"] else "") + ("[a]" if I["audio"] else ""))
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-i", str(entrada), "-filter_complex", ";".join(fc)]
    if I["video"]: cmd += ["-map", "[v]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p"]
    if I["audio"]: cmd += ["-map", "[a]"] + (["-c:a", "aac", "-b:a", "192k"] if I["video"] or str(saida).endswith((".m4a", ".mp4")) else [])
    Path(saida).parent.mkdir(parents=True, exist_ok=True); sh(cmd + [str(saida)])
    remapear(entrada, saida, keep)
    novo = sum(b - a for a, b in keep)
    print(f"✓ {saida}: {I['duracao']:.2f} s → {novo:.2f} s ({n} trechos, {I['duracao'] - novo:.2f} s cortados)")

def remapear(entrada, saida, keep):
    Path(f"{Path(saida).with_suffix('')}.cortes.json").write_text(json.dumps({"origem": str(entrada), "manter": keep}, indent=1))
    pj = Path(f"{Path(entrada).with_suffix('')}.palavras.json")
    if not pj.exists(): return
    J = json.loads(pj.read_text(encoding="utf-8")); off, mapa = 0.0, []
    for a, b in keep: mapa.append((a, b, off)); off += b - a
    def m(t):
        for a, b, o in mapa:
            if a - 1e-3 <= t <= b + 1e-3: return round(o + min(max(t, a), b) - a, 2)
        return None
    ps = []
    for w, s, e in J["palavras"]:
        ns, ne = m(s), m(e)
        if ns is None and ne is None: continue  # palavra cortada
        ps.append([w, ns if ns is not None else ne, ne if ne is not None else ns])
    J.update(palavras=ps, arquivo=str(saida), duracao=round(off, 2), texto=" ".join(w for w, _, _ in ps))
    J["segmentos"] = [dict(s, de=m(s["de"]) or 0, ate=m(s["ate"]) or round(off, 2)) for s in J.get("segmentos", [])]
    Path(f"{Path(saida).with_suffix('')}.palavras.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.path.insert(0, str(Path(__file__).parent)); from whisper import srt
    Path(f"{Path(saida).with_suffix('')}.srt").write_text(srt(ps), encoding="utf-8")
    print(f"  legenda remapeada: {Path(saida).with_suffix('')}.palavras.json e .srt")

def cmd_silencios(x):
    T = info(x.entrada)["duracao"]; sil = detectar_silencios(x.entrada, x.min, x.db)
    pj = Path(f"{Path(x.entrada).with_suffix('')}.palavras.json")
    ps = json.loads(pj.read_text())["palavras"] if pj.exists() else []
    rem = []
    for a, b in sil:
        a2, b2 = (a + x.respiro if a > .05 else 0), (b - x.respiro if b < T - .05 else T)
        for _, s, e in ps:  # nunca come palavra
            if s < a2 < e: a2 = e
            if s < b2 < e: b2 = s
        if b2 - a2 > .05: rem.append((a2, b2))
    aplicar(x.entrada, x.saida, complemento(rem, T))

def cmd_vicios(x):
    pj = Path(x.palavras or f"{Path(x.entrada).with_suffix('')}.palavras.json")
    if not pj.exists(): sys.exit(f"Falta {pj}: rode antes engine/tools/edicao/whisper.py {x.entrada}")
    ps = json.loads(pj.read_text())["palavras"]; T = info(x.entrada)["duracao"]
    lista = [v.strip().lower() for v in (x.lista or ",".join(VICIOS)).split(",") if v.strip()]
    nw = [re.sub(r"[^\wáéíóúâêôãõç]", "", w.lower()) for w, _, _ in ps]; rem = []
    for v in lista:
        k = v.split()
        for i in range(len(nw) - len(k) + 1):
            if nw[i:i + len(k)] == k: rem.append((ps[i][1], ps[i + len(k) - 1][2]))
    for i in range(1, len(nw)):  # gagueira: mesma palavra repetida em seguida ("a a", "que que")
        if nw[i] and nw[i] == nw[i - 1] and ps[i][1] - ps[i - 1][2] < .5: rem.append((ps[i - 1][1], ps[i][1]))
    print(f"  {len(rem)} vícios/repetições: " + ", ".join(f"{a:.2f}-{b:.2f}" for a, b in rem))
    aplicar(x.entrada, x.saida, complemento(rem, T) if rem else [(0, T)])

def cmd_cortar(x):
    T = info(x.entrada)["duracao"]
    aplicar(x.entrada, x.saida, faixas(x.manter) if x.manter else complemento(faixas(x.remover), T))

def cmd_juntar(x):
    ins = sum((["-i", p] for p in x.arquivos), []); n = len(x.arquivos); I = info(x.arquivos[0])
    fc = "".join((f"[{i}:v]" if I["video"] else "") + (f"[{i}:a]" if I["audio"] else "") for i in range(n))
    fc += f"concat=n={n}:v={int(I['video'])}:a={int(I['audio'])}" + ("[v]" if I["video"] else "") + ("[a]" if I["audio"] else "")
    cmd = ["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", fc]
    if I["video"]: cmd += ["-map", "[v]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p"]
    if I["audio"]: cmd += ["-map", "[a]"]
    sh(cmd + [x.out]); print("✓", x.out)

def cmd_sobrepor(x):
    """Coloca um clipe com transparência (callout do HyperFrames em .mov ProRes 4444 ou .webm) sobre o vídeo, no segundo --em."""
    d = info(x.overlay)["duracao"]
    fc = (f"[1:v]setpts=PTS-STARTPTS+{x.em}/TB,format=rgba[o];"
          f"[0:v][o]overlay=x={x.x}:y={x.y}:eof_action=pass:enable='between(t,{x.em},{x.em + d})'[v]")
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", x.base, *(["-c:v", "libvpx-vp9"] if x.overlay.endswith(".webm") else []), "-i", x.overlay,
        "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", x.out])
    print(f"✓ {x.out} (callout de {d:.2f} s em {x.em} s)")

def cmd_leve(x):
    out = x.out or str(Path(x.entrada).with_name(Path(x.entrada).stem + "-720p.mp4"))
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", x.entrada, "-vf", "scale=720:-2", "-c:v", "libx264", "-crf", "26", "-preset", "medium",
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out]); print("✓", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("silencios"); s.add_argument("entrada"); s.add_argument("saida"); s.add_argument("--min", type=float, default=.35)
    s.add_argument("--respiro", type=float, default=.12); s.add_argument("--db", type=float, default=-38); s.set_defaults(f=cmd_silencios)
    s = sp.add_parser("vicios"); s.add_argument("entrada"); s.add_argument("saida"); s.add_argument("--palavras"); s.add_argument("--lista"); s.set_defaults(f=cmd_vicios)
    s = sp.add_parser("cortar"); s.add_argument("entrada"); s.add_argument("saida"); s.add_argument("--manter"); s.add_argument("--remover"); s.set_defaults(f=cmd_cortar)
    s = sp.add_parser("juntar"); s.add_argument("arquivos", nargs="+"); s.add_argument("--out", required=True); s.set_defaults(f=cmd_juntar)
    s = sp.add_parser("sobrepor"); s.add_argument("base"); s.add_argument("overlay"); s.add_argument("--em", type=float, default=0)
    s.add_argument("--x", default="0"); s.add_argument("--y", default="0"); s.add_argument("--out", required=True); s.set_defaults(f=cmd_sobrepor)
    s = sp.add_parser("leve"); s.add_argument("entrada"); s.add_argument("--out"); s.set_defaults(f=cmd_leve)
    s = sp.add_parser("info"); s.add_argument("entrada"); s.set_defaults(f=lambda x: print(json.dumps(info(x.entrada), indent=1)))
    x = ap.parse_args(); x.f(x)
