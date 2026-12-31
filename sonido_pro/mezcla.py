"""mezcla.py — pone sonidos REALES en el cuadro exacto y masteriza (31-dic-2026).
from mezcla import Mezcla, busca
m=Mezcla(dur=12.0)
m.pon('trueno',1.55,db=-4)                      # tema (elige una toma, sin repetir la anterior) o id exacto
m.pon('whoosh-slow-hard',5.0,alinear='pico')    # ataque | pico | fin | inicio | auto (según el sonido)
m.cama('lluvia',.9,12,db=-16,entra=.6,sale=.8)  # ambiente en bucle, estéreo
m.voz(wav,db=0); m.musica(wav,db=-14)           # la voz baja a los demás sola
m.guarda('mix.wav',cues='cues.json')            # cues.json sirve para oido.py revisa"""
import json,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
D=os.path.dirname(os.path.abspath(__file__)); SR=48000
CAT={c['id']:c for c in json.load(open(f'{D}/catalogo.json'))}
def busca(txt,n=12):
    w=txt.lower().split(); r=[c for c in CAT.values() if all(q in (c['id']+' '+c['tema']+' '+c.get('uso','')+' '+' '.join(c['se_oye'])).lower() for q in w)]; return [(c['id'],c['tema'],c['dur'],c['se_oye']) for c in r[:n]]
def lee(p):
    x,s=sf.read(p,dtype='float32',always_2d=True)
    if s!=SR: g=np.gcd(int(s),SR); x=resample_poly(x,SR//g,s//g,axis=0).astype(np.float32)
    return x if x.shape[1]==2 else np.repeat(x[:,:1],2,1)
def filtro(x,lo=None,hi=None): return sosfilt(butter(2,[lo,hi] if lo and hi else (lo or hi),'band' if lo and hi else ('high' if lo else 'low'),fs=SR,output='sos'),x,axis=0).astype(np.float32)
def nivel(x,h=.1):
    n=int(h*SR); e=(x**2).mean(1); c=np.convolve(e,np.ones(min(n,len(e)))/min(n,len(e)),'valid'); return np.sqrt(c.max()+1e-12)
def ataque(x):
    h=int(.004*SR); e=np.abs(x).max(1); e=e[:len(e)//h*h].reshape(-1,h).max(1); return int(np.argmax(e>e.max()*.25))*h/SR
def pico(x):
    n=int(.03*SR); e=np.convolve((x**2).mean(1),np.ones(n)/n,'same'); return int(np.argmax(e))/SR
class Mezcla:
    def __init__(s,dur,semilla=1): s.N=int(dur*SR); s.dur=dur; s.b={k:np.zeros((s.N+SR*6,2),np.float32) for k in('fx','amb','mus','voz')}; s.r=np.random.default_rng(semilla); s.ult={}; s.cues=[]; s.seg=[]
    def _id(s,q):
        if q in CAT: return CAT[q]
        L=[c for c in CAT.values() if c['tema']==q]
        if not L: raise KeyError(f'no existe el sonido o tema "{q}"; usar busca()')
        L=[c for c in L if c['id']!=s.ult.get(q)] or L; c=L[int(s.r.integers(len(L)))]; s.ult[q]=c['id']; return c
    def pon(s,q,t,db=-6,pan=0.,vel=1.,alinear='auto',desde=0.,hasta=None,entra=.002,sale=.03,lo=None,hi=None,bus='fx',var=0.,revisar=True):
        c=s._id(q); x=lee(f"{D}/{c['archivo']}")[int(desde*SR):int(hasta*SR) if hasta else None]
        if var: db+=s.r.uniform(-var,var)*1.5; vel*=2**(s.r.uniform(-var,var)*.4/12)
        if vel!=1: n=int(len(x)/vel); i=np.linspace(0,len(x)-1,n); x=np.stack([np.interp(i,np.arange(len(x)),x[:,k]) for k in(0,1)],1).astype(np.float32)
        if lo or hi: x=filtro(x,lo,hi)
        x=x/nivel(x)*10**((db-14)/20); a=min(len(x),int(entra*SR)); z=min(len(x),int(sale*SR)); x[:a]*=np.linspace(0,1,a)[:,None]; x[len(x)-z:]*=np.linspace(1,0,z)[:,None]
        if alinear=='auto': alinear=c['alinear']
        o={'ataque':ataque,'pico':pico,'fin':lambda x:len(x)/SR,'inicio':lambda x:0.}[alinear](x); i=int(round((t-o)*SR))
        if i<0: x=x[-i:]; i=0
        x=x[:len(s.b[bus])-i]; g=np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.414; s.b[bus][i:i+len(x)]+=x*g
        if revisar: s.seg.append((len(s.cues),i,x*g,bus)); s.cues.append(dict(t=round(t,3),nombre=c['id'],espera=c['clases'],dur=round(min(len(x)/SR,2.5),2)))
        return c['id']
    def cama(s,q,a,b,db=-18,entra=.5,sale=.5,lo=None,hi=None,desde=0.,ancho=True,bus='amb'):
        c=s._id(q); x=lee(f"{D}/{c['archivo']}")[int(desde*SR):]
        if lo or hi: x=filtro(x,lo,hi)
        n=int((b-a)*SR); f=min(int(.35*SR),len(x)//4); k=np.sqrt(np.linspace(0,1,f))[:,None]; y=x.copy()
        while len(y)<n+SR: y[-f:]=y[-f:]*k[::-1]+x[:f]*k; y=np.concatenate([y,x[f:]])
        if ancho: d=int(.37*len(x)); y=np.stack([y[:n,0],np.roll(y[:,1],d)[:n]],1)
        y=y[:n]; y=y/(np.sqrt((y**2).mean())+1e-9)*10**((db-14)/20); e=np.ones(n); i,z=int(entra*SR),int(sale*SR); e[:i]*=np.linspace(0,1,i); e[n-z:]*=np.linspace(1,0,z); i0=int(a*SR); s.b[bus][i0:i0+n]+=(y*e[:,None])[:len(s.b[bus])-i0]; return c['id']
    def explosion(s,t,db=0.,hasta=None,sale=.25,pan=0.):
        """receta comprobada con oido.py: cuerpo + retumbo + golpe grave (sueltas no suenan a explosión)"""
        s.pon('explosion_08',t,db=db,hasta=hasta,sale=sale,pan=pan); s.pon('trueno_01',t,db=db-2,hasta=(hasta+.3) if hasta else None,sale=sale,pan=pan,revisar=False); s.pon('cinematic-drum-big',t,db=db-3,vel=.7,hasta=hasta,sale=sale,revisar=False); s.pon('guerra_lejana_01',t,db=db-6,hasta=hasta or 1.5,sale=sale,revisar=False)
    def pista(s,x,bus,t=0.,db=0.): x=lee(x) if isinstance(x,str) else np.asarray(x,np.float32); x=x if x.ndim==2 else np.repeat(x[:,None],2,1); i=int(t*SR); x=x[:len(s.b[bus])-i]; s.b[bus][i:i+len(x)]+=x*10**(db/20)
    def voz(s,x,t=0.,db=0.): s.pista(x,'voz',t,db)
    def musica(s,x,t=0.,db=-12.): s.pista(x,'mus',t,db)
    def guarda(s,p,cues=None,lufs=-14.,baja_voz=(.5,.42,.35),fin=.05):
        v=s.b['voz']; w=int(.14*SR); e=np.convolve(np.abs(v).max(1),np.ones(w)/w,'same'); k=np.clip(e/.05,0,1)[:,None]; k=filtro(k,None,6); fx,am,mu=[s.b[q]*(1-r*k) for q,r in zip(('fx','amb','mus'),baja_voz)]
        nf=np.convolve(np.abs(fx).max(1),np.ones(w)/w,'same'); mu=mu*(1-.45*np.clip(nf/.15,0,1))[:,None]
        m=(fx+am+mu+v)[:s.N]; m=filtro(m,28); z=int(fin*SR); m[-z:]*=np.linspace(1,0,z)[:,None]
        # audibilidad: cuánto sobresale cada sonido sobre el resto en su mejor banda (dB); <3 = no se nota
        for j,i,x,bus in s.seg:
            c0=int(pico(x)*SR); a0=max(0,c0-int(.12*SR)); x=x[a0:c0+int(.22*SR)]; i=i+a0; t=(s.b['fx']+s.b['amb']+s.b['mus']+s.b['voz'])[i:i+len(x)]; x=x[:len(t)]
            if len(x)<200: continue
            X=np.abs(np.fft.rfft(x.mean(1)))**2; Y=np.abs(np.fft.rfft((t-x).mean(1)))**2; fr=np.fft.rfftfreq(len(x),1/SR); s.cues[j]['sobre_db']=round(max(10*np.log10((X[(fr>=u)&(fr<w_)].sum()+1e-9)/(Y[(fr>=u)&(fr<w_)].sum()+1e-9)) for u,w_ in((60,250),(250,900),(900,3000),(3000,9000))),1)
        # máster: ganancia lineal + limitador suave (no aplasta la dinámica)
        for _ in range(3):
            sf.write(p+'.t.wav',m,SR,subtype='FLOAT'); r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p+'.t.wav','-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; I=float(r[r.rindex(' I:')+3:].split()[0]); m=m*10**((lufs-I)/20); up=np.abs(m).max(1); T=.80; n=int(.004*SR); g=np.minimum(1,T/np.maximum(up,1e-6))
            from scipy.ndimage import minimum_filter1d,uniform_filter1d
            g=uniform_filter1d(minimum_filter1d(g,2*n+1),2*n+1); m=(m*g[:,None]).astype(np.float32)
        os.remove(p+'.t.wav'); sf.write(p,m,SR,subtype='PCM_24')
        if cues: json.dump(sorted(s.cues,key=lambda c:c['t']),open(cues,'w'),ensure_ascii=False,indent=0)
