#!/usr/bin/env python3
"""Transcreve takes de narração trecho a trecho (Whisper base local via sherpa-onnx), para escolher o melhor de cada frase.
   pip install sherpa-onnx; modelo: github.com/k2-fsa/sherpa-onnx/releases (asr-models/sherpa-onnx-whisper-base) em ~/tts-models.
   python engine/tools/transcrever_takes.py take-A.mp3 take-B.mp3  → imprime início-fim e texto de cada trecho"""
import sys, subprocess, re, json, numpy as np, soundfile as sf, sherpa_onnx
d=__import__("os").path.expanduser("~/tts-models/sherpa-onnx-whisper-base/")
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"base-encoder.int8.onnx",decoder=d+"base-decoder.int8.onnx",tokens=d+"base-tokens.txt",language="pt",task="transcribe",num_threads=4)
def load(p):
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",p,"-ac","1","-ar","16000","/tmp/_take16k.wav"],check=True)
    a,_=sf.read("/tmp/_take16k.wav",dtype="float32"); return a
def sil(p):
    r=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","silencedetect=noise=-38dB:d=0.28","-f","null","-"],capture_output=True,text=True).stderr
    return list(zip(map(float,re.findall(r"silence_start: ([\d.]+)",r)),map(float,re.findall(r"silence_end: ([\d.]+)",r))))
out={}
for p in sys.argv[1:]:
    a=load(p); T=len(a)/16000; s=sil(p); chunks=[]; st=0.0
    for (s0,e0) in s:
        if s0-st>0.15: chunks.append((st,s0))
        st=e0
    if T-st>0.15: chunks.append((st,T))
    res=[]
    for (c0,c1) in chunks:
        seg=a[int(max(0,c0-0.05)*16000):int(min(T,c1+0.05)*16000)]
        stream=rec.create_stream(); stream.accept_waveform(16000,seg); rec.decode_stream(stream)
        txt=stream.result.text.strip(); res.append({"start":round(c0,2),"end":round(c1,2),"text":txt})
        print(f"{p[-14:]}  {c0:6.2f}-{c1:6.2f}  {txt}")
    out[p]=res; print()

