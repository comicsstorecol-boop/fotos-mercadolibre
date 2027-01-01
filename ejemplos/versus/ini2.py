import sys;sys.path[:0]=['/home/claude/kit-fabrica','/home/claude/kit-fabrica/explicativo']
import numpy as np,soundfile as sf,generador as G;from motor import PRON_BASE
e=G.tts_engine();s=G.SR
for n,pre in enumerate(('Y ','Hoy, ','Mira. ')):
    a=np.asarray(e(pre+'Superman contra Thor. ¿Quién gana?',PRON_BASE),np.float32);h=int(.005*s);N=min(len(a)//h,160)
    # la S: mucha energía aguda y poca grave
    f=np.fft.rfftfreq(h*4,1/s);R=[]
    for i in range(N): w=a[i*h:i*h+h*4];X=np.abs(np.fft.rfft(w*np.hanning(len(w))))**2;R.append((X[f>3500].sum()/(X.sum()+1e-9),np.sqrt((w**2).mean())))
    z=[i for i,(q,l) in enumerate(R) if q>.5 and l>.004];g=[];[g[-1].append(i) if g and i-g[-1][-1]<=2 else g.append([i]) for i in z];g=[x for x in g if len(x)>=6];print(repr(pre),round(len(a)/s,2),[(round(x[0]*.005,3),round(x[-1]*.005,3)) for x in g])
    if g: k=int(g[0][0]*h);b=a[max(0,k-int(.004*s)):].copy();m=int(.012*s);b[:m]*=np.linspace(0,1,m);r=np.abs(b);b=b[:np.where(r>r.max()*.03)[0][-1]+1500];sf.write(f'v/s{n}.wav',b,s);print('   largo',round(len(b)/s,2))
