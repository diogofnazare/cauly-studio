#!/usr/bin/env python3
"""Whisper no servidor: transcreve voz (WhatsApp, take, vídeo) em pt-BR e devolve o tempo de cada palavra e um .srt.

Texto: Whisper large-v3-turbo (sherpa-onnx, int8, roda em CPU). O áudio é cortado nos silêncios em pedaços de até 25 s
(o Whisper só enxerga 30 s por vez). Tempo de cada palavra: Parakeet TDT v3 (o mesmo do palavras.py), casado com o
texto do Whisper; sem o Parakeet, a palavra é distribuída pela energia da voz dentro do trecho (palavras.alinhar).
Os modelos ficam em ~/tts-models (engine/tools/edicao/instalar.sh baixa dos releases do sherpa-onnx no GitHub).

  python engine/tools/edicao/whisper.py voz.ogg                      → voz.palavras.json, voz.srt, voz.txt ao lado
  python engine/tools/edicao/whisper.py take.mp4 --out out/x/take    → out/x/take.palavras.json ...
  python engine/tools/edicao/whisper.py voz.wav --roteiro roteiro.txt → usa o texto do roteiro (só alinha o tempo)
  python engine/tools/edicao/whisper.py voz.wav --modelo small        → modelo menor (mais rápido, erra mais)

palavras.json: {"arquivo", "duracao", "texto", "segmentos": [{de, ate, texto}], "palavras": [[palavra, ini, fim], ...]}
"""
import argparse, difflib, json, os, re, subprocess, sys, tempfile, unicodedata
from pathlib import Path
import numpy as np, soundfile as sf

MOD = Path(os.path.expanduser(os.environ.get("CAULY_MODELOS", "~/tts-models")))
PK = MOD / "sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8"
SR = 16000

# o Whisper não conhece a marca: troca depois de transcrever (minúsculas, palavra inteira)
GLOSSARIO = {"caule": "Cauly", "cauli": "Cauly", "cáuli": "Cauly", "kauly": "Cauly", "cali": "Cauly", "webdiet": "WebDiet"}

def glossario(txt):
    return re.sub(r"\b(\w+)\b", lambda m: GLOSSARIO.get(m.group(1).lower(), m.group(1)), txt)

def norm(w): return "".join(c for c in unicodedata.normalize("NFD", w.lower()) if c.isalnum())

def carregar(p):
    with tempfile.TemporaryDirectory() as d:
        w = f"{d}/a.wav"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(p), "-vn", "-ac", "1", "-ar", str(SR), w], check=True)
        a, _ = sf.read(w, dtype="float32")
    return a

def silencios(a, minimo=.25, db=-38):
    n = int(SR * .01); fr = len(a) // n
    e = 20 * np.log10(np.sqrt((a[:fr * n].reshape(fr, n) ** 2).mean(1)) + 1e-9)
    lim = max(db, e.max() - 40); quieto = e < lim; out, i = [], 0
    while i < fr:
        if quieto[i]:
            j = i
            while j < fr and quieto[j]: j += 1
            if (j - i) * .01 >= minimo: out.append((i * .01, j * .01))
            i = j
        else: i += 1
    return out

def pedacos(a, maximo=25.0):
    """Corta o áudio no meio dos silêncios, em pedaços de até `maximo` segundos."""
    T = len(a) / SR; sil = silencios(a); cortes = [0.0]; meios = [(s + e) / 2 for s, e in sil]
    while T - cortes[-1] > maximo:
        cand = [m for m in meios if cortes[-1] + 3 < m <= cortes[-1] + maximo]
        cortes.append(max(cand) if cand else cortes[-1] + maximo)
    cortes.append(T)
    return list(zip(cortes[:-1], cortes[1:]))

def whisper(a, modelo):
    import sherpa_onnx
    d = MOD / f"sherpa-onnx-whisper-{modelo}"
    if not d.exists(): sys.exit(f"Modelo {d} não encontrado. Rode engine/tools/edicao/instalar.sh")
    rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=str(d / f"{modelo}-encoder.int8.onnx"),
          decoder=str(d / f"{modelo}-decoder.int8.onnx"), tokens=str(d / f"{modelo}-tokens.txt"), language="pt",
          task="transcribe", num_threads=os.cpu_count() or 4, enable_segment_timestamps=True)
    segs = []
    for c0, c1 in pedacos(a):
        s = rec.create_stream(); s.accept_waveform(SR, a[int(c0 * SR):int(c1 * SR)]); rec.decode_stream(s); r = s.result
        ts, du, tx = r.segment_timestamps or [0.0], r.segment_durations or [c1 - c0], r.segment_texts or [r.text]
        for t, d_, x in zip(ts, du, tx):
            x = x.strip()
            if x and not re.fullmatch(r"[\W_]*", x): segs.append({"de": round(c0 + t, 2), "ate": round(min(c1, c0 + t + d_), 2), "texto": glossario(x)})
        print(f"  {c0:6.2f}-{c1:6.2f}  {glossario(r.text.strip())}", file=sys.stderr)
    return segs

def parakeet(a):
    import sherpa_onnx
    rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=str(PK / "encoder.int8.onnx"), decoder=str(PK / "decoder.int8.onnx"),
          joiner=str(PK / "joiner.int8.onnx"), tokens=str(PK / "tokens.txt"), model_type="nemo_transducer", num_threads=os.cpu_count() or 4)
    rw = []
    for c0, c1 in pedacos(a, 60):
        s = rec.create_stream(); s.accept_waveform(SR, a[int(c0 * SR):int(c1 * SR)]); rec.decode_stream(s)
        for tok, t in zip(s.result.tokens, s.result.timestamps):
            if tok.startswith(" ") or not rw or rw[-1][2] != c0: rw.append([tok.strip(), c0 + t, c0])
            else: rw[-1][0] += tok
    return [(w, t) for w, t, _ in rw if norm(w)]

def palavras(a, segs, usar_pk=True):
    sw = [(i, w) for i, s in enumerate(segs) for w in s["texto"].split()]
    t = [None] * len(sw)
    if usar_pk and (PK / "encoder.int8.onnx").exists():
        rw = parakeet(a)
        sm = difflib.SequenceMatcher(None, [norm(w) for _, w in sw], [norm(w) for w, _ in rw], autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
                for k in range(i2 - i1): t[i1 + k] = rw[j1 + k][1]
        print(f"  parakeet: casou {sum(x is not None for x in t)} de {len(sw)} palavras", file=sys.stderr)
    else:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from palavras import alinhar
        k = 0
        for s in segs:
            for w, ini, _ in alinhar(a, SR, {"at": s["de"], "end": s["ate"], "text": s["texto"]}): t[k] = ini; k += 1
    out = []
    for k, (i, w) in enumerate(sw):
        s = segs[i]
        if t[k] is None or not (s["de"] - .6 <= t[k] <= s["ate"] + .6):  # sem par confiável: interpola dentro do trecho
            ant = next((t[j] for j in range(k - 1, -1, -1) if t[j] is not None and sw[j][0] == i), s["de"])
            pro = next((t[j] for j in range(k + 1, len(sw)) if t[j] is not None and sw[j][0] == i), s["ate"])
            n = next((j for j in range(k + 1, len(sw)) if t[j] is not None or sw[j][0] != i), len(sw)) - k + 1
            t[k] = ant + (pro - ant) / max(n, 2)
        out.append([w, round(max(s["de"], min(t[k], s["ate"] - .05)), 2), None])
    for k, x in enumerate(out):
        fim_seg = segs[sw[k][0]]["ate"]
        prox = out[k + 1][1] if k + 1 < len(out) and sw[k + 1][0] == sw[k][0] else fim_seg
        x[2] = round(max(x[1] + .05, min(prox, x[1] + 1.2)), 2)
    return out

def tc(t):
    ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"

def srt(ps, max_c=32, max_l=2):
    """Legenda .srt: quebra em pontuação ou a cada ~32 caracteres por linha, até 2 linhas por bloco."""
    blocos, cur = [], []
    for w in ps:
        cur.append(w); txt = " ".join(x[0] for x in cur)
        if w[0][-1] in ".?!:" or len(txt) > max_c * max_l - 8: blocos.append(cur); cur = []
    if cur: blocos.append(cur)
    out = []
    for n, b in enumerate(blocos, 1):
        linhas, l = [], ""
        for x in b:
            if l and len(l) + 1 + len(x[0]) > max_c: linhas.append(l); l = x[0]
            else: l = (l + " " + x[0]).strip()
        linhas.append(l)
        out.append(f"{n}\n{tc(b[0][1])} --> {tc(b[-1][2])}\n" + "\n".join(linhas) + "\n")
    return "\n".join(out)

def transcrever(arquivo, out=None, modelo="turbo", roteiro=None, usar_pk=True):
    a = carregar(arquivo); T = round(len(a) / SR, 2)
    print(f"Whisper {modelo} em {arquivo} ({T} s)", file=sys.stderr)
    segs = whisper(a, modelo)
    if roteiro:  # texto do roteiro manda; Whisper só dá os trechos e o tempo
        txt = Path(roteiro).read_text(encoding="utf-8").split(); tot = sum(len(s["texto"].split()) for s in segs) or 1; k = 0
        for s in segs:
            n = round(len(s["texto"].split()) / tot * len(txt)); s["texto"] = " ".join(txt[k:k + n]); k += n
        if k < len(txt) and segs: segs[-1]["texto"] += " " + " ".join(txt[k:])
        segs = [s for s in segs if s["texto"].strip()]
    ps = palavras(a, segs, usar_pk)
    base = Path(out) if out else Path(arquivo).with_suffix("")
    base.parent.mkdir(parents=True, exist_ok=True)
    J = {"arquivo": str(arquivo), "duracao": T, "modelo": f"whisper-{modelo}", "texto": " ".join(s["texto"] for s in segs),
         "segmentos": segs, "palavras": ps}
    Path(f"{base}.palavras.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")
    Path(f"{base}.srt").write_text(srt(ps), encoding="utf-8")
    Path(f"{base}.txt").write_text(J["texto"] + "\n", encoding="utf-8")
    print(f"✓ {base}.palavras.json · {base}.srt · {base}.txt ({len(ps)} palavras)", file=sys.stderr)
    return J

def para_broll(J, pasta):
    """Grava a voz e o voz.palavras.json no formato que os geradores de Reels (briefs_b.py) leem."""
    pasta = Path(pasta); pasta.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", J["arquivo"], "-ac", "1", "-ar", "44100", str(pasta / "voz.wav")], check=True)
    w = [[re.sub(r"^[\"'(]+", "", x[0]), x[1]] for x in J["palavras"]]
    (pasta / "voz.palavras.json").write_text(json.dumps({"fonte": J["modelo"] + " + parakeet (whisper.py)", "dur": J["duracao"], "w": w},
                                                        ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"✓ {pasta}/voz.wav e voz.palavras.json prontos para o gerador de Reels", file=sys.stderr)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo"); ap.add_argument("--out"); ap.add_argument("--modelo", default="turbo")
    ap.add_argument("--roteiro"); ap.add_argument("--sem-parakeet", action="store_true")
    ap.add_argument("--para-broll", metavar="assets/audio/<r>", help="também grava voz.wav + voz.palavras.json para briefs_b.py")
    x = ap.parse_args()
    J = transcrever(x.arquivo, x.out, x.modelo, x.roteiro, not x.sem_parakeet)
    if x.para_broll: para_broll(J, x.para_broll)
