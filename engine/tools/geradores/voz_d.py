"""Voz PROVISÓRIA dos Reels d1-d2 (Kokoro local, pf_dora): frase a frase, com os respiros do roteiro.
Gera assets/audio/<r>/voz.wav e voz.frases.json (vo com tempos reais). Trocar pela voz final (ElevenLabs ou gravação)
mantendo o mesmo texto: basta regravar voz.wav e voz.frases.json e rodar briefs_d.py de novo."""
import json, sys, re
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, str(Path(__file__).parent)); from roteiros_d import R
from kokoro_onnx import Kokoro
k = Kokoro(str(Path.home() / "tts-models/kokoro-v1.0.int8.onnx"), str(Path.home() / "tts-models/voices-v1.0.bin"))
PRON = [("WhatsApp", "uótsap"), ("direct", "dirékt")]
def trim(a, thr=.01, pad=.03, sr=24000):
    i = np.where(np.abs(a) > thr)[0]; return a[max(0, i[0] - int(pad * sr)): i[-1] + int(pad * sr)] if len(i) else a
voice = sys.argv[2] if len(sys.argv) > 2 else "pf_dora"; speed = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
for r in sys.argv[1].split(","):
    out, vo, t = [np.zeros(int(.12 * 24000), np.float32)], [], .12
    for txt, gap in R[r][1]:
        say = txt
        for a, b in PRON: say = re.sub(rf"\b{a}\b", b, say)
        a, sr = k.create(say, voice=voice, speed=speed, lang="pt-br"); a = trim(np.asarray(a, np.float32))
        vo.append({"at": round(t, 3), "end": round(t + len(a) / sr, 3), "text": txt}); out += [a, np.zeros(int(gap * sr), np.float32)]; t += len(a) / sr + gap
    y = np.concatenate(out); y = y / max(1e-6, np.abs(y).max()) * .89
    d = Path(f"assets/audio/{r}"); d.mkdir(parents=True, exist_ok=True)
    sf.write(d / "voz.wav", y, 24000); json.dump({"voz": f"Kokoro {voice} (provisória)", "vo": vo}, open(d / "voz.frases.json", "w"), ensure_ascii=False, indent=1)
    print(r, round(t, 2), "s")
