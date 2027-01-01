"""graba las voces de uno o varios duelos: python3 d_voz.py id1 id2…  (la primera frase se graba con 'Mira.' antes para que no se coma la primera letra)"""
import sys,os;sys.path[:0]=['/home/claude/kit-fabrica','/home/claude/kit-fabrica/explicativo']
import numpy as np,soundfile as sf,generador as G,fichas as F;from motor import PRON_BASE
def corta(a,s,ini=True):
    r=np.abs(a);i0=np.where(r>r.max()*.006)[0][0] if ini else 0;i1=np.where(r>r.max()*.03)[0][-1];b=a[max(0,i0-int(.02*s)):i1+1500].copy();m=int(.008*s);b[:m]*=np.linspace(0,1,m);return b
def primera(a,s):
    """quita 'Mira.': corta en el silencio que le sigue"""
    h=int(.005*s);e=np.array([np.sqrt((a[i*h:i*h+h]**2).mean()) for i in range(len(a)//h)]);e=np.convolve(e,np.ones(3)/3,'same');z=e[int(.18/.005):int(.75/.005)];th=e.max()*.02;q=np.where(z<max(th,z.min()*1.6))[0]
    if len(q)<3: return None
    g=[[q[0]]];[g[-1].append(x) if x-g[-1][-1]<=2 else g.append([x]) for x in q[1:]];g=max(g,key=len);k=(g[-1]+1+int(.18/.005))*h;return a[max(0,k-int(.012*s)):]
if __name__=='__main__':
    e=G.tts_engine();s=G.SR
    for d in sys.argv[1:] or F.ORDEN:
        os.makedirs(f'{d}/v',exist_ok=True);T=[t.replace('*','') for t in F.D[d]['T']];tot=0
        for i,t in enumerate(T):
            a=np.asarray(e(('Mira. ' if i==0 else '')+t,PRON_BASE),np.float32)
            if i==0:
                b=primera(a,s)
                if b is None: b=np.asarray(e(t,PRON_BASE),np.float32);print('  sin corte',d)
                a=b
            a=corta(a,s);sf.write(f'{d}/v/{i:02d}.wav',a,s);tot+=len(a)/s
        print(d,round(tot,1),flush=True)
