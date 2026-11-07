#!/usr/bin/env python3
"""Sons de edição (biblioteca Pixabay do acervo por padrão, ou gerados por código com --sons codigo) a partir de um brief do reels-dinamico.

  python engine/tools/sfx.py briefs/X.json --voice assets/audio/X-voz.wav --out assets/audio/X-mix.wav

Eventos lidos do brief: transição whip/zoom → whoosh; flash → whoosh curto; shake → impacto grave;
pops da cena "caos" → pop; tmerge da cena "ordem" → subida + impacto; luz da cena "clareia" → subida + explosão;
"sfx" (plim, notif, tick, click, buzz, pop, thump, whoosh, riser) e cada horário novo de "clock" → tique. SFX ficam ~18 dB abaixo da voz.
"""
import argparse, json, subprocess
import numpy as np, soundfile as sf

SR = 48000
rng = np.random.default_rng(7)

def env(n, a=0.01, r=0.2):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * np.exp(-t / r); return e

def whoosh(d=0.45, lo=300, hi=4000):
    n = int(d * SR); x = rng.standard_normal(n)
    # varredura de banda: filtro de 1 polo com corte subindo e descendo
    out = np.zeros(n); y = 0.0
    for i in range(n):
        p = i / n; f = lo + (hi - lo) * np.sin(np.pi * p); a = 1 - np.exp(-2 * np.pi * f / SR)
        y += a * (x[i] - y); out[i] = y
    return out * np.sin(np.pi * np.arange(n) / n) ** 2 * 0.9

def thump(d=0.7):
    n = int(d * SR); t = np.arange(n) / SR
    f = 70 * np.exp(-t * 6) + 38
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6.5)
    click = rng.standard_normal(n) * np.exp(-t * 90) * 0.25
    return (s + click) * 1.0

def pop(d=0.12):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (900 - 2500 * t) * t) * np.exp(-t * 40) * 0.6

def riser(d=0.9):
    n = int(d * SR); x = rng.standard_normal(n); t = np.arange(n) / SR
    out = np.zeros(n); y = 0.0
    for i in range(n):
        f = 200 + 5000 * (i / n) ** 2; a = 1 - np.exp(-2 * np.pi * f / SR); y += a * (x[i] - y); out[i] = y
    return out * (t / d) ** 2 * 0.7

def tick(d=0.07):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2600 * t) * 0.5 + rng.standard_normal(n) * 0.5) * np.exp(-t * 140)

def click(d=0.09):  # interruptor de luz
    n = int(d * SR); t = np.arange(n) / SR
    return (rng.standard_normal(n) * np.exp(-t * 220) + np.sin(2 * np.pi * 1400 * t) * np.exp(-t * 90) * 0.6) * 0.9

def buzz(d=0.62):  # celular vibrando: dois pulsos graves
    n = int(d * SR); t = np.arange(n) / SR
    gate = ((t < 0.22) | ((t > 0.32) & (t < 0.54))).astype(float)
    s = np.sign(np.sin(2 * np.pi * 150 * t)) * 0.35 + np.sin(2 * np.pi * 300 * t) * 0.3
    return s * gate * (0.6 + 0.4 * np.sin(2 * np.pi * 22 * t))

def plim(d=0.6):  # sininho seco do contador: duas parciais de sino decaindo
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1760 * t) * np.exp(-t * 9) + np.sin(2 * np.pi * 2640 * t) * np.exp(-t * 14) * 0.5
            + np.sin(2 * np.pi * 4400 * t) * np.exp(-t * 30) * 0.25) * np.minimum(1, t / 0.002) * 0.7

def notif(d=0.32):  # aviso de mensagem: duas notas curtas subindo (som próprio, não o do app)
    n = int(d * SR); t = np.arange(n) / SR; a = (t < 0.11).astype(float); b = 1 - a
    f = np.where(t < 0.11, 1320, 1760)
    return np.sin(2 * np.pi * f * t) * (a * np.exp(-t * 30) + b * np.exp(-(t - 0.11) * 18)) * np.minimum(1, t / 0.003) * 0.55

def clack(d=0.12):  # dominó batendo: estalo seco de madeira (ruído curto + duas ressonâncias)
    n = int(d * SR); t = np.arange(n) / SR; x = rng.standard_normal(n) * np.exp(-t * 160)
    r = np.sin(2 * np.pi * 1150 * t) * np.exp(-t * 55) + np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 80) * 0.6
    return (x * 0.6 + r) * np.minimum(1, t / 0.0008) * 0.8

def beep(d=0.5):  # termômetro digital: três bipes curtos e agudos
    n = int(d * SR); t = np.arange(n) / SR; g = ((t % 0.16) < 0.08).astype(float)
    return np.sin(2 * np.pi * 3100 * t) * g * np.minimum(1, (t % 0.16) / 0.002) * 0.35

from functools import lru_cache
from pathlib import Path
SFX_DIR = Path(__file__).resolve().parents[2] / "assets/acervo/audio/sfx"

@lru_cache(None)
def arq(f):
    """Som gravado do acervo (audio/sfx, só fontes livres como Kenney CC0): mono, 48 kHz."""
    import librosa
    y, sr = sf.read(SFX_DIR / f, dtype="float32", always_2d=True); y = y.mean(axis=1)
    if sr != SR: y = librosa.resample(y, orig_sr=sr, target_sr=SR)
    y = y / (np.abs(y).max() + 1e-9) * 0.8
    return y

def caneta(d=0.5):
    """Caneta no papel: ruído agudo filtrado em traços curtos (gerado, sem banco de sons)."""
    n = int(d * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
    y = np.convolve(x, np.ones(6) / 6, mode="same"); y = x - y  # tira o grave
    tr = 0.55 + 0.45 * np.sin(2 * np.pi * 7.5 * t + 2 * np.sin(2 * np.pi * 1.3 * t)) ** 2
    borda = np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.06)
    return y * tr * borda * 0.35

def texto(d=0.11):  # entrada de legenda: "tóc" curto e limpo (ataque de ruído + nota que cai um pouco)
    n = int(d * SR); t = np.arange(n) / SR
    tom = np.sin(2 * np.pi * (1500 * t - 2200 * t * t)) * np.exp(-t * 48) * 0.55
    ata = rng.standard_normal(n) * np.exp(-t * 400) * 0.35
    corpo = np.sin(2 * np.pi * 420 * t) * np.exp(-t * 60) * 0.35
    return tom + ata + corpo

def marca(d=0.26):  # traço que se desenha embaixo da palavra: sopro agudo e curto
    return whoosh(d, 2500, 9000) * 0.55

SONS = {"texto": texto, "marca": marca, "caneta": caneta, "plim": plim, "notif": notif, "tick": tick, "click": click, "buzz": buzz, "pop": pop, "thump": thump, "whoosh": whoosh, "riser": riser, "clack": clack, "beep": beep}

# Biblioteca gravada (Pixabay Content License, acervo sfx/pixabay, origem no catalogo.json; estudo em
# docs/padrao-edicao-broll.md). Cada tipo do brief usa um arquivo: o pico do arquivo cai onde caía o pico do som
# gerado ("alvo", s depois de "at"), o volume é casado pelo RMS com o som gerado (os "g" do brief continuam valendo)
# e "max" corta a cauda com fade. Use --sons codigo para voltar aos sons gerados.
PX = Path(__file__).resolve().parents[2] / "assets/acervo/sfx/pixabay"
LIB = {  # tipo: (arquivo, alvo, max)
    "texto":  ("pop-minimal-467466.mp3", 0.0, 0.25),           # palavra-chave em musgo entrando
    "pergunta": ("pop-multi-188165.mp3", 0.0, 0.25),           # palavra-chave que termina em "?"
    "linha":  ("swish-curto-94707.mp3", 0.05, 0.3),            # linha grande entrando (só a primeira do bloco)
    "conclui": ("pop-happy-185287.mp3", 0.0, 0.3),             # fim do traço na palavra que conclui
    "marca":  ("swish-agudo-561933.mp3", 0.10, 0.35),          # traço que se desenha
    "pop":    ("pop-bubble-351337.mp3", 0.0, 0.3),             # pílulas
    "whoosh": ("whoosh-simples-382724.mp3", None, 0.6),        # flash, fusão, saída do celular (alvo = meio do som)
    "thump":  ("whoosh-impacto-cinematico-454392.mp3", 0.03, 1.6),  # mergulho no escuro / musgo
    "clack":  ("objeto-papel-na-mesa-46599.mp3", 0.0, 0.6),    # polaroide caindo na mesa
    "caneta": ("objeto-caneta-escrevendo-102967.mp3", None, None),  # trecho do tamanho do traço
    "tick":   ("click-ui-43196.mp3", 0.0, 0.12),               # tecla do celular
    "notif":  ("celular-mensagem-enviada-292621.mp3", 0.05, 0.9),  # mensagem enviada
    "riser":  ("riser-curto-130954.mp3", None, None),          # termina no corte (alvo = fim)
}

def _rms(y):
    a = np.abs(y); m = a > a.max() * 0.05
    return float(np.sqrt(np.mean(y[m] ** 2))) if m.any() else 1e-9

@lru_cache(None)
def _carrega(f):
    import librosa
    y, _ = librosa.load(str(PX / f), sr=SR, mono=True)
    i = np.where(np.abs(y) > np.abs(y).max() * 0.01)[0]; y = y[i[0]:]
    e = np.convolve(y ** 2, np.ones(256) / 256, mode="same")
    return y, int(e.argmax())

REF = {"pergunta": "texto", "linha": "marca", "conclui": "texto"}  # som gerado que serve de régua de volume
for _k, _v in REF.items(): SONS.setdefault(_k, SONS[_v])  # --sons codigo

def gravado(tipo, d=None, st=0):
    """Som da biblioteca para o tipo: (sinal, deslocamento em s em relação a "at")."""
    f, alvo, mx = LIB[tipo]; y, pk = _carrega(f)
    rt = REF.get(tipo, tipo); ref = SONS[rt](d) if d is not None else SONS[rt]()
    if st:  # meio tom acima por item (itens em sequência)
        import librosa; y = librosa.resample(y, orig_sr=SR, target_sr=int(SR / 2 ** (st / 12))); pk = int(pk * 2 ** (-st / 12))
    if tipo == "caneta":  # pega o trecho de escrita mais denso do tamanho pedido
        n = int((d or 0.5) * SR); y = y[int(0.4 * SR): int(0.4 * SR) + n].copy(); pk = 0; alvo = 0
    if tipo == "riser":
        n = int((d or 0.9) * SR); y = y[max(0, pk - n): pk].copy(); pk = len(y); alvo = d or 0.9
    if mx: y = y[: pk + int(mx * SR)].copy()
    k = min(len(y), int(0.08 * SR)); y[-k:] *= np.linspace(1, 0, k)
    if alvo is None: alvo = len(ref) / SR / 2
    y = y / _rms(y) * _rms(ref)
    pr = np.abs(ref).max() * 1.2  # som granulado (caneta) não pode passar muito do pico do gerado
    if np.abs(y).max() > pr: y = y * pr / np.abs(y).max()
    return y, alvo - pk / SR

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("brief"); ap.add_argument("--voice", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--gain", type=float, default=0.16)
    ap.add_argument("--sons", choices=["pixabay", "codigo"], default="pixabay", help="biblioteca gravada (padrão) ou sons gerados")
    a = ap.parse_args()
    B = json.load(open(a.brief, encoding="utf-8")); dur = B["duration"]
    track = np.zeros(int((dur + 1) * SR))
    def put(sig, t, g=1.0):
        i = int(t * SR); j = min(len(track), i + len(sig)); track[i:j] += sig[: j - i] * g
    for s in B["segments"]:
        tin = s.get("in")
        if tin in ("whip", "zoom"): put(whoosh(0.42 if tin == "whip" else 0.6), max(0, s["at"] - 0.22), 0.9 if tin == "whip" else 0.6)
        if tin == "flash": put(whoosh(0.3, 800, 6000), max(0, s["at"] - 0.15), 0.6)
        for k in s.get("shake", []): put(thump(), k, 1.0)
        for k in s.get("pops", []): put(pop(), k, 0.8)
        if s.get("kind") == "ordem": put(riser(), s["tmerge"] - 0.9, 0.7)
        if s.get("kind") in ("crowd", "arena") and s.get("tleaf"): put(riser(0.6), s["tleaf"] - 0.6, 0.5)
        if s.get("kind") == "clareia":  # explosão de luz: subida até o instante, estrondo grave e estouro de ruído
            put(riser(1.2), s["tlight"] - 1.2, 0.8); put(thump(1.4), s["tlight"], 1.3); put(whoosh(0.9, 200, 7000), s["tlight"] - 0.05, 1.0)
    # eventos explícitos do brief ("sfx": [{at, type, g?, d?}]) e um tique a cada horário novo do relógio do canto
    for k in B.get("sfx", []):
        if k["type"] == "arq": put(arq(k["f"]), k["at"], k.get("g", 1.0)); continue
        if a.sons == "pixabay" and k["type"] in LIB:
            y, dt = gravado(k["type"], k.get("d"), k.get("st", 0)); put(y, max(0, k["at"] + dt), k.get("g", 1.0)); continue
        put(SONS[k["type"]](k["d"]) if "d" in k else SONS[k["type"]](), k["at"], k.get("g", 1.0))
    for c in B.get("clock", [])[1:]: put(tick(), c["at"], 0.8); put(tick(), c["at"] + 0.5, 0.5)
    track = track / max(1e-9, np.abs(track).max()) * a.gain
    v, sr = sf.read(a.voice, dtype="float64")
    if v.ndim > 1: v = v.mean(axis=1)
    n = max(len(v), len(track)); mix = np.zeros(n); mix[: len(v)] += v; mix[: len(track)] += track
    sf.write(a.out + ".tmp.wav", mix, SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", a.out + ".tmp.wav", "-af", "alimiter=limit=0.89", a.out], check=True)
    import os; os.remove(a.out + ".tmp.wav"); print("✓", a.out)

if __name__ == "__main__":
    main()
