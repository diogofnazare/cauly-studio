#!/usr/bin/env python3
"""Tempo de cada palavra da narração, para o texto na tela entrar junto com a voz (Diego, 04/11/2026).

Principal: Parakeet TDT 0.6b v3 (multilíngue, fala português) via sherpa-onnx, que devolve o tempo de cada pedaço de
palavra. Modelo dos releases do sherpa-onnx no GitHub (asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8.tar.bz2,
~490 MB) em ~/tts-models. As palavras reconhecidas são casadas com as do roteiro (difflib); a que não casar fica entre
as vizinhas. Sem o modelo, cai na estimativa por energia: mede onde há voz, tira as pausas e distribui as palavras pela
proporção das sílabas (atrasa até 0,3 s no fim de frase longa).

  python engine/tools/palavras.py assets/audio/d1      → grava "w": [[palavra, início, fim], ...] em cada frase
"""
import json, re, sys
import numpy as np, soundfile as sf

VOG = re.compile(r"[aeiouáéíóúâêôãõàü]+", re.I)
def silabas(w): return max(1, len(VOG.findall(w))) + .35  # um pouco de peso fixo por palavra (consoantes, ataque)

def voz(seg, sr):
    n = int(sr * .01); fr = len(seg) // n
    db = 20 * np.log10(np.sqrt((seg[:fr * n].reshape(fr, n) ** 2).mean(1)) + 1e-9)
    v = db > max(-48, db.max() - 32)
    # fecha buracos curtos (oclusivas) e tira ruído solto
    for i in range(1, fr - 1):
        if not v[i] and v[i - 1] and v[i + 1]: v[i] = True
    return v

def pausas(v, minimo=6):
    out, i = [], 0
    while i < len(v):
        if not v[i]:
            j = i
            while j < len(v) and not v[j]: j += 1
            if j - i >= minimo and i > 0 and j < len(v): out.append((i, j))
            i = j
        else: i += 1
    return out

def alinhar(a, sr, f):
    t0 = max(0, f["at"] - .05); seg = a[int(t0 * sr):int((f["end"] + .05) * sr)]
    v = voz(seg, sr); idx = np.cumsum(v)  # tempo falado acumulado (em janelas)
    tot = idx[-1]; ws = f["text"].split(); pes = np.array([silabas(w) for w in ws]); cum = np.concatenate([[0], np.cumsum(pes)]) / pes.sum()
    def quando(fr):  # fração do tempo falado -> segundo absoluto
        alvo = fr * tot; k = int(np.searchsorted(idx, max(1, alvo)))
        return t0 + min(k, len(v) - 1) * .01
    ini = [quando(c) for c in cum[:-1]]; fim = [quando(c) for c in cum[1:]]
    ps = [(t0 + i * .01, t0 + j * .01) for i, j in pausas(v)]
    for k in range(1, len(ws)):
        if ws[k - 1][-1] in ",:.?;" and ps:
            p = min(ps, key=lambda p: abs(p[1] - ini[k]))
            if abs(p[1] - ini[k]) < .4: fim[k - 1] = min(fim[k - 1], p[0]); ini[k] = p[1]
    return [[w, round(s, 2), round(max(s + .05, e), 2)] for w, s, e in zip(ws, ini, fim)]

import os, difflib, unicodedata
PK = os.path.expanduser("~/tts-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/")
def norm(w): return "".join(c for c in unicodedata.normalize("NFD", w.lower()) if c.isalnum())

def parakeet(a, sr, J):
    import sherpa_onnx, scipy.signal as ss
    rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=PK + "encoder.int8.onnx", decoder=PK + "decoder.int8.onnx",
          joiner=PK + "joiner.int8.onnx", tokens=PK + "tokens.txt", model_type="nemo_transducer", num_threads=4)
    s = rec.create_stream(); s.accept_waveform(16000, ss.resample_poly(a, 160, sr // 100).astype("float32")); rec.decode_stream(s)
    rw = []  # [texto, início]
    for tok, ts in zip(s.result.tokens, s.result.timestamps):
        if tok.startswith(" ") or not rw: rw.append([tok.strip(), ts])
        else: rw[-1][0] += tok
    rw = [w for w in rw if norm(w[0])]
    sw = [(i, w) for i, f in enumerate(J["vo"]) for w in f["text"].split()]
    t = [None] * len(sw)
    sm = difflib.SequenceMatcher(None, [norm(w) for _, w in sw], [norm(w[0]) for w in rw], autojunk=False)
    for b in sm.get_matching_blocks():
        for k in range(b.size): t[b.a + k] = rw[b.b + k][1]
    for op, i1, i2, j1, j2 in sm.get_opcodes():   # troca de uma palavra por outra parecida ("pra"/"para"): pega o tempo dela
        if op == "replace" and i2 - i1 == j2 - j1:
            for k in range(i2 - i1): t[i1 + k] = rw[j1 + k][1]
    for k, (i, w) in enumerate(sw):  # sem par: interpola dentro da frase
        if t[k] is None:
            f = J["vo"][i]; ant = next((t[j] for j in range(k - 1, -1, -1) if t[j] is not None and sw[j][0] == i), f["at"])
            pro = next((t[j] for j in range(k + 1, len(sw)) if t[j] is not None and sw[j][0] == i), f["end"]); t[k] = (ant + pro) / 2
    for f in J["vo"]: f["w"] = []
    for k, (i, w) in enumerate(sw):
        f = J["vo"][i]; s0 = max(f["at"], min(t[k], f["end"] - .05))
        f["w"].append([w, round(s0, 2), None])
    for f in J["vo"]:
        for k, x in enumerate(f["w"]): x[2] = f["w"][k + 1][1] if k + 1 < len(f["w"]) else f["end"]
    return sum(x is not None for x in t), len(sw)

if __name__ == "__main__":
    for d in sys.argv[1:]:
        a, sr = sf.read(f"{d}/voz.wav");  a = a if a.ndim == 1 else a.mean(1)
        J = json.load(open(f"{d}/voz.frases.json"))
        if os.path.exists(PK + "encoder.int8.onnx"): print(d, "parakeet: casou %d de %d palavras" % parakeet(a, sr, J))
        else:
            for f in J["vo"]: f["w"] = alinhar(a, sr, f)
        json.dump(J, open(f"{d}/voz.frases.json", "w"), ensure_ascii=False, indent=1)
        for f in J["vo"]: print(" ".join(f"{w}@{s}" for w, s, e in f["w"]))
