#!/usr/bin/env python3
"""
Gera os tempos palavra a palavra (`words`) para o template de vídeo narrado.

Três jeitos, do melhor para o mais simples:

1) Whisper (melhor — tempos reais da voz). Requer: pip install faster-whisper
   python engine/tools/captions.py whisper assets/audio/voz.wav --out briefs/meu-video.words.json

2) SRT (se o CapCut/Premiere/ElevenLabs já te deu legenda): distribui as palavras dentro de cada fala.
   python engine/tools/captions.py srt assets/audio/voz.srt --out briefs/meu-video.words.json

3) Texto + duração (só para storyboard, sem voz ainda):
   python engine/tools/captions.py text "Seu roteiro aqui..." --duration 14 --out briefs/meu-video.words.json

Depois, cole o conteúdo de "words" no brief do vídeo (ou use --merge briefs/meu-video.json).
Palavras-chave (ficam verdes na legenda): --keywords "duas,horas,paciente."
"""
import argparse, json, re, sys
from pathlib import Path


def ts(s):
    h, m, rest = s.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(rest)


def from_srt(path):
    txt = Path(path).read_text(encoding="utf-8")
    out = []
    for block in re.split(r"\n\s*\n", txt.strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        tl = next((l for l in lines if "-->" in l), None)
        if not tl:
            continue
        a, b = [ts(x.strip()) for x in tl.split("-->")]
        body = " ".join(lines[lines.index(tl) + 1:])
        toks = body.split()
        if not toks:
            continue
        # distribui proporcional ao tamanho da palavra (mais natural que uniforme)
        weights = [len(t) + 2 for t in toks]; tot = sum(weights); cur = a
        for t, w in zip(toks, weights):
            d = (b - a) * w / tot
            out.append({"w": t, "start": round(cur, 3), "end": round(cur + d, 3)}); cur += d
    return out


def from_whisper(path, model="small", lang="pt"):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("Instale primeiro: pip install faster-whisper")
    m = WhisperModel(model, compute_type="int8")
    segs, _ = m.transcribe(path, language=lang, word_timestamps=True, vad_filter=True)
    return [{"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)} for s in segs for w in s.words if w.word.strip()]


def from_text(text, duration):
    toks = text.split(); per = duration / len(toks)
    return [{"w": t, "start": round(i * per, 3), "end": round((i + 1) * per, 3)} for i, t in enumerate(toks)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=["whisper", "srt", "text"]); p.add_argument("src")
    p.add_argument("--duration", type=float); p.add_argument("--model", default="small")
    p.add_argument("--keywords", default=""); p.add_argument("--out"); p.add_argument("--merge")
    a = p.parse_args()
    words = {"whisper": lambda: from_whisper(a.src, a.model), "srt": lambda: from_srt(a.src),
             "text": lambda: from_text(a.src, a.duration or 15)}[a.mode]()
    keys = {k.strip().lower() for k in a.keywords.split(",") if k.strip()}
    for w in words:
        if w["w"].lower() in keys:
            w["k"] = True
    if a.merge:
        brief = json.loads(Path(a.merge).read_text(encoding="utf-8")); brief["words"] = words
        if words:
            brief.setdefault("duration", round(words[-1]["end"] + 1.2, 2))
        Path(a.merge).write_text(json.dumps(brief, ensure_ascii=False, indent=2), encoding="utf-8"); print("✓ words inseridas em", a.merge)
    out = json.dumps({"words": words}, ensure_ascii=False, indent=2)
    if a.out:
        Path(a.out).write_text(out, encoding="utf-8"); print("✓", a.out, len(words), "palavras")
    elif not a.merge:
        print(out)


if __name__ == "__main__":
    main()
