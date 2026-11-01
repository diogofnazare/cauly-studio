import json, subprocess, numpy as np, soundfile as sf, sys
from roteiros_p import R
CUTS = {"p01":[0,2.90,8.41,14.25,19.40,27.64], "p02":[0,1.57,6.27,10.14,17.98,25.73], "p03":[0,2.80,6.41,13.99,20.73,31.01],
 "p04":[0,3.94,12.53,17.18,27.81], "p05":[0,2.86,12.54,19.27,28.67], "p06":[0,2.32,5.98,12.40,18.15,25.70],
 "p07":[0,3.46,9.60,17.51,22.00,31.09], "p08":[0,4.17,9.07,14.11,20.60,30.60], "p09":[0,3.06,9.13,16.84,25.45], "p10":[0,3.60,9.90,16.45,23.15]}
TX = {k: list(v[2]) for k, v in R.items()}
TX["p04"] = [TX["p04"][0], TX["p04"][1] + " " + TX["p04"][2]] + TX["p04"][3:]
P = {}
for k, c in CUTS.items():
    n = len(c); P[k] = (c, {n-3: .6, n-2: .5}, TX[k])
if __name__ == "__main__":
  for r in sys.argv[1:]:
    cuts, gaps, txt = P[r]; assert len(cuts) == len(txt), r
    f = f"assets/audio/{r}/takeA.mp3"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f,"-ac","1","-ar","16000","/tmp/_a.wav"],check=True)
    a,sr = sf.read("/tmp/_a.wav",dtype="float32"); h=160; n=len(a)//h
    e = np.array([np.sqrt(np.mean(a[i*h:(i+1)*h]**2)) for i in range(n)]); sil = e < e.max()*0.03
    speech = [k for k in range(n) if not sil[k]]; END = n/100
    def corte(b):
        # silêncio mais perto do corte planejado; o fim da frase e o começo da seguinte ficam dentro dele (sem repetir sílaba)
        lo, hi = max(0, int((b - .45) * 100)), min(n, int((b + .25) * 100)); runs = []; k = lo
        while k < hi:
            if sil[k]:
                m = k
                while m < n and sil[m]: m += 1
                j0 = k
                while j0 > 0 and sil[j0 - 1]: j0 -= 1
                if m - j0 >= 6: runs.append((j0 / 100, m / 100))
                k = m
            else: k += 1
        if runs:
            r0, r1 = min(runs, key=lambda r: 0 if r[0] <= b <= r[1] else min(abs(b - r[0]), abs(b - r[1])))
            return max(r0, min(r1 - .05, r0 + .22)), r1 - .03  # tudo que é baixo (cauda suave da palavra) fica na frase anterior
        w = range(max(0, int((b - .3) * 100)), min(n, int((b + .1) * 100))); q = min(w, key=lambda x: e[x]) / 100
        print("  sem silêncio perto de", b, "-> corte no vale", q); return q, q
    fr = []
    for i in range(len(cuts)):
        s0 = corte(cuts[i])[1] if i else max(0, speech[0]/100 - .03)
        en = corte(cuts[i+1])[0] if i+1 < len(cuts) else END
        fr.append({"take":"A","start":round(s0,3),"end":round(en,3),"gap":gaps.get(i,0.3) if i+1<len(cuts) else 0})
    json.dump({"takes":{"A":f},"frases":fr}, open(f"assets/audio/{r}/selecao.json","w"))
    print(r, [(x["start"],x["end"]) for x in fr])
