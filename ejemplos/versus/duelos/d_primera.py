import sys,numpy as np,soundfile as sf,difflib,unicodedata,re,os
import d_voz as DV,fichas as F,d_oye
from d_voz import G,PRON_BASE
n=lambda s:re.sub('[^a-z ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
if __name__=='__main__':
    e=G.tts_engine();s=G.SR;h=int(.005*s)
    for d in sys.argv[1:] or F.ORDEN:
        t=F.D[d]['T'][0].replace('*','');ob=n(t.split(' contra ')[0]);best=(-1,)
        for pre in('Mira. ','Hoy. ','Atento. ',''):
            a=np.asarray(e(pre+t,PRON_BASE),np.float32)
            for mar in((.06,.11) if pre else (.0,)):
                b=a
                if pre:
                    E=np.array([np.sqrt((a[i*h:i*h+h]**2).mean()) for i in range(len(a)//h)]);E=np.convolve(E,np.ones(3)/3,'same');z=E[36:190];q=np.where(z<max(E.max()*.02,z.min()*1.6))[0]
                    if len(q)<3: continue
                    g=[[q[0]]];[g[-1].append(x) if x-g[-1][-1]<=2 else g.append([x]) for x in q[1:]];g=max(g,key=len);fin=(g[-1]+37)*h;ini=max((g[0]+40)*h,fin-int(mar*s));b=a[ini:].copy();m=int(.012*s);b[:m]*=np.linspace(0,1,m)
                r=np.abs(b);b=b[:np.where(r>r.max()*.03)[0][-1]+1500];o=n(d_oye.oye(b,s));o1=o.split(' contra')[0];p=difflib.SequenceMatcher(None,ob,o1).ratio()
                if p>best[0]+.02: best=(p,b,pre,o)
            if best[0]>=.99: break
        sf.write(f'{d}/v/00.wav',best[1],s);print(d,round(best[0],2),best[2],round(len(best[1])/s,2),best[3],flush=True)
