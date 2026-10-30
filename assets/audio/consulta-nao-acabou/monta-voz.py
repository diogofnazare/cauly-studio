import subprocess,numpy as np,soundfile as sf,re
SR=48000
def load(p,ss=None,to=None,tempo=1.0):
    args=["ffmpeg","-loglevel","error","-y"]+(["-ss",str(ss)] if ss is not None else [])+(["-to",str(to)] if to is not None else [])+["-i",p,"-ac","1","-ar",str(SR),"-af",f"highpass=f=70,atempo={tempo}","/tmp/_x.wav"]
    subprocess.run(args,check=True); a,_=sf.read("/tmp/_x.wav",dtype="float32"); return a
def squeeze(a,maxp,thr=-38):
    win=int(.02*SR);n=len(a)//win;rms=np.sqrt(np.mean(a[:n*win].reshape(n,win)**2,1)+1e-12);q=20*np.log10(rms)<thr
    out=[];i=0
    while i<n:
        j=i
        while j<n and q[j]==q[i]: j+=1
        seg=a[i*win:j*win]
        if q[i] and i>0 and j<n and len(seg)>maxp*SR: k=int(maxp*SR); seg=np.concatenate([seg[:k//2],seg[-k//2:]])
        out.append(seg);i=j
    out.append(a[n*win:]);return np.concatenate(out)
T=1.08
c1=load("carla-A.mp3",0,36.45,T)        # até "reescrevendo tudo." (sem o suspiro)
c2=load("carla-A.mp3",37.15,None,T)     # "Imagina se não fosse assim."
c1=squeeze(c1,0.30); c2=squeeze(c2,0.30)
ar=load("carla-fim-A.mp3",None,None,T); ar=squeeze(ar,0.30)  # final na mesma voz (Diego, 29/10)
sil=lambda s:np.zeros(int(s*SR),dtype="float32")
full=np.concatenate([c1,sil(0.35),c2,sil(0.55),ar,sil(0.5)])
sf.write("voz-bruta.wav",full,SR)
print(len(c1)/SR,len(c2)/SR,len(ar)/SR,len(full)/SR)
