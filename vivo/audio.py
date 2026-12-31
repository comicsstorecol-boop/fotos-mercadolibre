import sys; sys.argv=['x']
import doom as V, numpy as np, soundfile as sf, librosa, efectos as EF, sonido as SN
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100; EF.SR=SR; N=int(V.TOT*SR); mus=np.zeros(N+SR*4); fx=np.zeros(N+SR*4); vo=np.zeros(N+SR*4); T=V.T0; P=V.P
def add(b,x,t,g=1.):
    i=int(max(0,t)*SR); x=np.asarray(x)[:len(b)-i]; b[i:i+len(x)]+=x*g
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
r=np.random.default_rng(5)
for i in range(12):
    a,s=sf.read(f'v/{i:02d}.wav'); a=librosa.resample(a.astype(np.float32),orig_sr=s,target_sr=SR); a=a/np.abs(a).max()*.8; add(vo,a,V.VT[i])
vo=sosfilt(butter(2,75,'high',fs=SR,output='sos'),vo); vo=np.tanh(vo*1.5)/np.tanh(1.5)
def pulir(x):   # cuerpo + brillo: la voz sale a 16 kHz, aquí se le reconstruye el aire
    h=bp(x,3500,7400); ar=sosfilt(butter(4,7200,'high',fs=SR,output='sos'),np.abs(h)*np.sign(np.roll(h,3))); ar=lp(ar,14000); ar*=np.sqrt((h**2).mean()/((ar**2).mean()+1e-12))*.42
    cu=bp(x,110,260)*.22; pr=bp(x,2200,4800)*.18; y=x+ar+cu+pr
    e=np.sqrt(np.convolve(y**2,np.ones(int(.02*SR))/int(.02*SR),'same'))+1e-6; g=np.minimum(1,(.16/e)**.38); return y*np.convolve(g,np.ones(400)/400,'same')*1.35
vo=pulir(vo); vo*=.8/np.abs(vo).max(); vo=np.tanh(vo*1.35)/np.tanh(1.35)
# eco de sala corto en palabras clave (NO, y final)
rv=r.normal(0,1,int(1.6*SR))*np.exp(-np.arange(int(1.6*SR))/SR*3.4); rv=bp(rv,250,5200); rv/=np.sqrt((rv**2).sum())
send=np.zeros_like(vo)
for a,b,g in [(T[4]+P[4][2][0],T[5],.5),(T[8]+P[8][-1][0],T[9],.4),(T[11]+P[11][-1][0]-.02,T[12],.5),(T[6],T[7],.28)]: send[int(a*SR):int(b*SR)]=vo[int(a*SR):int(b*SR)]*g
vo+=fftconvolve(send,rv)[:len(vo)]*.5
# --- música propia: pulso grave en Re menor, 120 bpm, con cuerdas y percusión
bt=.25; tb=T[5]+P[5][0][0]+.34   # instante de la explosión
def nota(f,d,k=1.):
    t=np.arange(int(d*SR))/SR; x=sum(np.sin(2*np.pi*f*h*t+h)/h for h in(1,2,3,4,5)); return x*np.exp(-t*7*k)*np.minimum(1,t/.004)
seq=[36.71,36.71,73.42,36.71,55.,36.71,73.42,43.65]; tt=T[1]; j=0
def zona(t): return 0 if tb-1.0<t<T[7]-.02 else 1
while tt<V.TOT-.75:
    if zona(tt): 
        g=.34 if tt<T[7] else .46; add(mus,nota(seq[j%8]*(1 if tt<T[9] else 1.189),.3),tt,g)
        if j%4==0: n=int(.35*SR); q=np.arange(n)/SR; add(mus,np.sin(2*np.pi*np.cumsum(46+90*np.exp(-q*28))/SR)*np.exp(-q*8),tt,.55 if tt>T[7] else .32)
        if j%2==1 and tt>T[2]: n=int(.05*SR); add(mus,sosfilt(butter(2,7500,'high',fs=SR,output='sos'),r.normal(0,1,n))*np.exp(-np.arange(n)/SR*90),tt,.07)
    tt+=bt; j+=1
def cuerdas(fs,a,b,g):
    t=np.arange(int((b-a)*SR))/SR; x=0
    for f in fs:
        for dt in(-.004,.003,.007): x=x+np.sign(np.sin(2*np.pi*f*(1+dt)*t))*.5+np.sin(2*np.pi*f*(1+dt)*t)
    x=lp(x,1100)*np.minimum(1,t/.5)*np.minimum(1,(b-a-t)/.35); add(mus,x,a,g)
cuerdas([73.42,110,146.8],0,T[3],.018); cuerdas([73.42,116.5,146.8],T[3],tb-.5,.024); cuerdas([146.8,174.6,220],T[7],T[9],.017); cuerdas([87.3,130.8,174.6,220],T[9],T[11],.022); cuerdas([73.42,110,146.8,293.7],T[11],V.TOT,.02)
# --- efectos
W=EF._whoosh; w=lambda n,t,g=1.: add(fx,n,t,g)
w(EF.golpe(),0.,.9); w(EF._reverso(),.25,.3); w(EF.braam(),.02,.35)
w(EF._sub_whoosh(),T[1]-.3,.5); w(EF._campanita(),T[1]+.5,.3); w(EF.riser()[-int(.9*SR):],T[2]-.9,.4); w(EF.golpe(),T[2],.5)
w(EF._laser(),T[2]+.35,.35); w(EF._aire(),T[2]+.45,.4); 
q=np.arange(int(1.7*SR))/SR; w(np.sin(2*np.pi*60*q)*np.sin(2*np.pi*120*q+2*np.sin(2*np.pi*9*q))*np.minimum(1,q/.3)*np.minimum(1,(1.7-q)/.3),T[2]+.5,.10)
w(EF._swipe(),T[3]-.32,.7); n=int(.45*SR); add(fx,bp(r.normal(0,1,n),1800,6500)*(.4+.6*abs(np.sin(np.arange(n)/SR*38))),T[3]+.55,.13)
for k in range(3): w(np.sin(2*np.pi*880*np.arange(int(.07*SR))/SR),T[3]+.62+k*.13,.12)
w(EF._tela(),T[4],.5); tn=T[4]+P[4][2][0]; w(EF.golpe(),tn-.03,1.15); w(EF.braam(),tn,.6)
w(EF._reverso(),tb-.45,.5); w(EF.explosion(),tb,1.35); w(EF.golpe(),tb,1.1); 
for k in range(26): n=int(.12*SR); f=r.uniform(2200,6400); u=np.arange(n)/SR; add(fx,np.sin(2*np.pi*f*u)*np.exp(-u*45),tb+.05+r.random()**1.5*1.1,.06)
u=np.arange(int(3.0*SR))/SR; add(fx,np.sin(2*np.pi*4150*u)*np.minimum(1,u/.05)*np.exp(-u*1.5),tb+.12,.13)
w(EF.latido(),T[6]+.1,.75); n=int(.35*SR); c=np.zeros(n); 
for k in range(16): p=int(r.random()*n*.8); c[p:p+300]+=r.normal(0,1,300)[:len(c[p:p+300])]*np.exp(-np.arange(len(c[p:p+300]))/60)
add(fx,sosfilt(butter(2,1500,'high',fs=SR,output='sos'),c),T[6]+V.PRE[6]-.05,.4)
w(EF.riser()[-int(1.2*SR):],T[7]-1.2,.35); w(EF.golpe(),T[7],.8)
n=int((T[9]-T[7])*SR); ff=np.repeat(r.random(n//2200+2),2200)[:n]; add(fx,lp(r.normal(0,1,n),900)*(.5+.5*ff)*.5+(r.random(n)>.9996)*r.normal(0,3,n),T[7],.13)
n=int(1.9*SR); u=np.arange(n)/SR; add(fx,bp(r.normal(0,1,n),3500,9500)*np.exp(-u*1.7)*np.minimum(1,u/.03),T[7]+P[7][-1][0]-.1,.32)
w(EF.golpe(),T[8],.7); td=T[8]+P[8][-1][0]; w(EF.braam(),td,.8); w(EF.golpe(),td,.9)
w(EF.trueno(),T[9],.5); wq=T[9]+P[9][3][0]-.18; w(EF._swipe(),wq-.05,.8); w(EF.golpe(),wq+.28,.75)
for k in range(2): w(np.sin(2*np.pi*1320*np.arange(int(.05*SR))/SR),wq+.42+k*.1,.12)
w(EF._sub_whoosh(),T[10]-.25,.5); d=T[11]-T[10]
for y in range(1962,2026):
    k=(y-1961.5)/64; e=(k/4)**(1/3) if k<.5 else 1-((1-k)*2)**(1/3)/2; n=int(.018*SR); add(fx,bp(r.normal(0,1,n),2500,6000)*np.exp(-np.arange(n)/SR*260),T[10]+.1+e*d*.62,.22)
w(EF.golpe(),T[10]+.1+d*.62,.8); w(EF.brillo(),T[10]+.1+d*.6,.22)
w(EF.riser()[-int(1.5*SR):],V.TOT-1.55,.45); w(EF.golpe(),V.TOT-1.0,.7)
env=np.convolve(np.abs(vo),np.ones(int(.12*SR))/int(.12*SR),'same'); du=1-.5*np.clip(env/.06,0,1)
mus/=np.abs(mus).max(); ap=np.ones(len(mus)); i=int(tb*SR); ap[i+int(.55*SR):int((T[7]-.3)*SR)]=.12
def anch(x,ms): 
    k=int(ms*SR/1000); return np.stack([x,np.concatenate([np.zeros(k),x[:-k]])*.92],1)
mix=anch(mus*du*.42*ap,9)+anch(fx*(1-.32*np.clip(env/.06,0,1))*.55,6)+np.stack([vo,vo],1)*.95
mix=mix[:N]; mix=np.tanh(mix*1.05); mix[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]; sf.write('mix.wav',mix/np.abs(mix).max()*.95,SR); print('audio',N/SR,'explosion',round(tb,2))
