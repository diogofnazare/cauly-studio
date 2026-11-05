#!/usr/bin/env python3
"""Coloca a trilha por baixo da voz: monta a música em trechos alinhados à batida, abaixa sob a fala
(ducking por sidechain) e mistura com a voz + SFX.

  python engine/tools/trilha.py --music assets/audio/trilhas/X.mp3 --key assets/audio/X-voz.wav \
      --bed assets/audio/X-mix.wav --dur 58.88 --seg 6.65@0 --seg 90.4@53.3 --out assets/audio/X-final.wav

--seg ORIGEM@DESTINO: o trecho da música que começa em ORIGEM (s) entra no vídeo em DESTINO (s) e vai até o
próximo --seg (troca com crossfade de uma batida). Os pontos são encaixados na batida mais próxima.
--key: a voz pura (sem SFX), que comanda o ducking. --bed: voz + SFX já mixados.
Nível: trilha ~17 dB abaixo da voz enquanto ela fala, sobe ~6 dB nas pausas (sem bombear). Saída normalizada a -14 LUFS.
"""
import argparse, subprocess, tempfile, os
import numpy as np, soundfile as sf, librosa

SR = 48000

def load(p):
    y, _ = librosa.load(p, sr=SR, mono=False)
    return y if y.ndim == 2 else np.vstack([y, y])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--music', required=True); ap.add_argument('--key', required=True)
    ap.add_argument('--bed', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--dur', type=float, required=True)
    ap.add_argument('--seg', action='append', required=True)
    ap.add_argument('--music-db', type=float, default=-20, help='nível da trilha em relação à voz, falando')
    ap.add_argument('--ratio', type=float, default=2.5, help='quanto a trilha abaixa sob a voz')
    ap.add_argument('--release', type=int, default=800, help='ms para a trilha voltar depois da fala')
    ap.add_argument('--fade-out', type=float, default=2.0)
    a = ap.parse_args()

    m = load(a.music)
    mono = librosa.to_mono(m)
    _, beats = librosa.beat.beat_track(y=librosa.resample(mono, orig_sr=SR, target_sr=22050), sr=22050)
    bt = librosa.frames_to_time(beats, sr=22050)
    period = float(np.median(np.diff(bt)))
    # encaixa na batida mais próxima só se houver uma perto (o detector às vezes perde as batidas do fim da faixa)
    snap = lambda s: (lambda b: b if abs(b - s) <= period else s)(float(bt[np.argmin(abs(bt - s))]))

    segs = []
    for s in a.seg:
        src, dst = map(float, s.split('@')); segs.append((snap(src), dst))
    # destino também em fase: desloca o destino para manter a batida contínua com o trecho anterior
    out = np.zeros((2, int(a.dur * SR)))
    xf = int(period * SR)
    for i, (src, dst) in enumerate(segs):
        end = segs[i + 1][1] if i + 1 < len(segs) else a.dur
        if i > 0:
            prev_src, prev_dst = segs[i - 1]
            ph = ((dst - prev_dst) + prev_src - bt[0]) % period
            dst = dst - ph if ph < period / 2 else dst + (period - ph)
            segs[i] = (src, dst)
        d0, d1 = int(dst * SR), int(min(a.dur, end + (period if i + 1 < len(segs) else 0)) * SR)
        if src < 0:  # trecho começa antes da música: silêncio no início
            pass
        s0 = int(src * SR); n = min(d1 - d0, m.shape[1] - s0)
        chunk = m[:, s0:s0 + n].copy()
        if i > 0:
            chunk[:, :xf] *= np.linspace(0, 1, xf)
        if i + 1 < len(segs):
            nxt = int(segs[i + 1][1] * SR) - d0 if i + 1 < len(segs) else n
            nxt = min(nxt, n)
            tail = min(xf, n - nxt)
            if tail > 0:
                chunk[:, nxt:nxt + tail] *= np.linspace(1, 0, tail)
            chunk[:, nxt + max(tail, 0):] = 0
        out[:, d0:d0 + n] += chunk
    fo = int(a.fade_out * SR); out[:, -fo:] *= np.linspace(1, 0, fo) ** 1.5
    out[:, :int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))

    stem = os.path.splitext(a.out)[0] + '.stem'  # stems antes do loudnorm final, para conferir níveis
    with tempfile.TemporaryDirectory() as td:
        mp = os.path.join(td, 'm.wav'); sf.write(mp, out.T, SR)
        # 1) nivela a trilha (-14 LUFS) e baixa para o nível de cama; 2) ducking pela voz; 3) mistura com voz+SFX
        fc = (f"[0:a]loudnorm=I=-14:TP=-2:LRA=11,volume={a.music_db + 8}dB,"
              f"highpass=f=40,equalizer=f=2500:t=q:w=1.2:g=-3[mus];"
              f"[1:a]aresample={SR},pan=stereo|c0=c0|c1=c0,apad[k1];"  # apad: a voz acaba antes do vídeo; sem isso a trilha era cortada junto
              f"[mus][k1]sidechaincompress=threshold=0.03:ratio={a.ratio}:attack=60:release={a.release}:makeup=1[duck];"
              f"[2:a]aresample={SR},aformat=channel_layouts=stereo,apad[bed];"
              f"[duck]asplit[d1][d2];[bed]asplit[b1][b2];"
              f"[b1][d1]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,alimiter=limit=0.89[o]")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', mp, '-i', a.key, '-i', a.bed,
                        '-filter_complex', fc, '-map', '[o]', '-ar', str(SR), '-t', str(a.dur), a.out,
                        '-map', '[d2]', '-t', str(a.dur), stem + '-trilha.wav',
                        '-map', '[b2]', '-t', str(a.dur), stem + '-voz.wav'], check=True)
    print('trechos (origem@destino, encaixados na batida):', [(round(s, 2), round(d, 2)) for s, d in segs],
          'batida', round(period, 3))

if __name__ == '__main__':
    main()
