import numpy as np,soundfile as sf,d_oye,librosa
from d_voz import G,PRON_BASE
e=G.tts_engine();s=G.SR;h=int(.005*s);T=len(sf.read('namor_aquaman/v/00.wav')[0]);k=0
for pre in('Ronda dos: vuelo. ','Vuelo. ','El rey del mar. ','Listos. '):
    a=np.asarray(e(pre+'Namor contra Aquaman. ¿Quién gana?',PRON_BASE),np.float32);full=d_oye.oye(a,s);E=np.array([np.sqrt((a[i*h:i*h+h]**2).mean()) for i in range(len(a)//h)]);E=np.convolve(E,np.ones(3)/3,'same');fin=len(E)-int(2.0/.005);z=E[max(20,fin-70):fin+50];o=max(20,fin-70);q=np.where(z<E.max()*.03)[0]
    print(pre,full,len(a)/s,len(q))
    if not len(q): continue
    g=[[q[0]]];[g[-1].append(x) if x-g[-1][-1]<=2 else g.append([x]) for x in q[1:]];g=max(g,key=len)
    for m in(.03,.07):
        b=a[max((g[0]+o)*h,(g[-1]+o)*h-int(m*s)):].copy();f=int(.01*s);b[:f]*=np.linspace(0,1,f);r=np.abs(b);b=b[:np.where(r>r.max()*.03)[0][-1]+1500]
        if len(b)>T: b=librosa.effects.time_stretch(b,rate=len(b)/T)
        b=np.pad(b,(0,max(0,T-len(b))))[:T];sf.write(f'namor_aquaman/m{k}.wav',b,s);print(k,m,round(len(b)/s,2),d_oye.oye(b,s),flush=True);k+=1
