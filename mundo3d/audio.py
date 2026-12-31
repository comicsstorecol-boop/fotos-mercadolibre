import sys;sys.path[:0]=['/home/claude/thor','/home/claude/kit-fabrica/explicativo','/home/claude/kit-fabrica']
from tiempo import *
import numpy as np,librosa,efectos as EF
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;EF.SR=SR;N=int(TOT*SR);Z=lambda:np.zeros(N+SR*5);mus,fx,amb,vo=Z(),Z(),Z(),Z();T=T0;r=np.random.default_rng(3)
def add(b,x,t,g=1.): i=int(max(0,t)*SR);x=np.asarray(x)[:len(b)-i];b[i:i+len(x)]+=x*g
F=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x);bp=lambda x,a,b:F(x,[a,b],'band');lp=lambda x,a:F(x,a,'low');hp=lambda x,a:F(x,a,'high');rs=lambda n:r.normal(0,1,int(n))
for i in range(11):
    a,s=sf.read(f'v/{i:02d}.wav');a=librosa.resample(a.astype(np.float32),orig_sr=s,target_sr=SR);add(vo,a/np.abs(a).max()*.8,VT[i])
def env(b,pts): ts,vs=zip(*pts);return b[:N]*np.interp(np.arange(N)/SR,ts,vs)
rv=rs(2.4*SR)*np.exp(-np.arange(int(2.4*SR))/SR*2.4);rv=bp(rv,200,5000);rv/=np.sqrt((rv**2).sum())
snd=np.zeros_like(vo)
for i,g in((1,.35),(7,.35),(8,.75),(10,.45)): a,b=int(VT[i]*SR),int((VT[i]+dur[i]+.05)*SR);snd[a:b]=vo[a:b]*g
vo=vo+fftconvolve(snd,rv)[:len(vo)]*.5
# ambiente: mar + lluvia + viento solo en el mar; en la Luna, casi silencio
t=np.arange(N)/SR;ol=.55+.45*np.sin(2*np.pi*t/3.7)*np.sin(2*np.pi*t/5.3+1);mar=lp(rs(N),700)*ol*1.6+bp(rs(N),700,3800)*ol**2*.5;llu=hp(rs(N),4200)*.32;vi=bp(rs(N),260,620)*(.6+.4*np.sin(2*np.pi*t/2.9))*.9
m=env(mar+llu+vi,[(0,1),(T[1]-.15,1),(T[1]+.25,.22),(T[2],.25),(T[2]+.35,0),(T[10],0),(T[10]+.45,.55),(TOT-.3,.75),(TOT,1)]);amb[:N]+=m*.20
lun=env(lp(rs(N),90)*2.2+.35*np.sin(2*np.pi*55*t)*(.6+.4*np.sin(2*np.pi*t*.23)),[(0,0),(T[2],0),(T[2]+.5,1),(T[10],1),(T[10]+.4,0),(TOT,0)]);amb[:N]+=lun*.11
w=lambda x,a,g=1.:add(fx,x,a,g)
def trueno(d=2.6,g=1.):
    n=int(d*SR);u=np.arange(n)/SR;return (hp(rs(n),1500)*np.exp(-u*26)*1.1+bp(rs(n),90,900)*np.exp(-u*3.2)*(1+.8*np.sin(u*23)*np.exp(-u*2))+lp(rs(n),110)*np.exp(-u*1.6)*3.2)*.42*g
v=PRE[0]+dur[0]*.72;w(trueno(1.6),0,.8);w(EF.golpe(),0,.6);w(trueno(),v,1.35);w(EF.golpe(),v,1.);w(trueno(1.4),v+.5,.5)
w(EF._reverso(),T[1]-.35,.4)
# susurro ininteligible junto al oído
def susurro(d): n=int(d*SR);u=np.arange(n)/SR;s=np.interp(u,np.arange(0,d+.09,.09),r.random(int(d/.09)+2)**1.6);return (bp(rs(n),1700,3400)*s+bp(rs(n),4500,8000)*s[::-1]*.6)*np.minimum(1,u/.15)*np.minimum(1,(d-u)/.15)
w(susurro(1.3),T[1]+.35,.16);w(susurro(2.0),T[3]+.1,.24);w(susurro(1.7),T[4]+.05,.24)
def zap(d=.5): n=int(d*SR);u=np.arange(n)/SR;return (hp(rs(n),2500)*(r.random(n)>.55)*.5+np.sign(np.sin(2*np.pi*110*u))*.25)*np.sin(np.pi*u/d)
for a in(T[2],T[10]): w(zap(),a,.42);w(EF._sub_whoosh(),a,.6);w(EF.golpe(),a+.38,.45)
for j in range(3): w(EF.golpe(),T[4]+.25+j*.33,.38+.1*j);u=np.arange(int(.09*SR))/SR;w(np.sin(2*np.pi*(660+110*j)*u)*np.exp(-u*30),T[4]+.25+j*.33,.16)
w(EF._swipe(),T[5]-.02,.6)
ti=T[5]+PRE[5]+dur[5]*.80;w(EF.riser()[-int(.8*SR):],ti-.8,.35);w(EF.golpe(),ti,1.35);w(EF.explosion(),ti,.55);n=int(2.2*SR);u=np.arange(n)/SR;w(np.sin(2*np.pi*(34+30*np.exp(-u*9))*u)*np.exp(-u*1.9),ti,.95)
u=np.arange(int(2.6*SR))/SR;w(sum(np.sin(2*np.pi*f*u)*np.exp(-u*k) for f,k in((523,2.2),(1391,3.1),(2217,4.2),(3170,6))),ti,.10);w(bp(rs(2*SR),900,4200)*np.exp(-np.arange(2*SR)/SR*2.6),ti+.05,.18)
for a in(PRE[6]+.1,PRE[6]+.62,PRE[6]+1.25): n=int(.42*SR);u=np.arange(n)/SR;w(bp(rs(n),180,900)*np.abs(np.sin(u*62))*(1-u/.42),T[6]+a,.45);w(np.sin(2*np.pi*88*u)*np.exp(-u*7),T[6]+a,.35)
w(EF.braam(),T[6]+PRE[6]+dur[6]*.68,.45)
w(EF.latido(),T[7]+.1,.6)
n=int(1.25*SR);u=np.arange(n)/SR;w((lp(rs(n),160)*3+bp(rs(n),200,1100)*.6)*np.minimum(1,u/.1)*np.minimum(1,(1.25-u)/.2),T[8],.42);w(EF.golpe(),T[8]+1.1,1.1);w(EF.braam(),T[8]+PRE[8],.85)
w(EF.latido(),T[9]+.2,.6);w(EF.riser()[-int(1.4*SR):],TOT-1.45,.45);w(trueno(1.2),TOT-.16,.7)
# música: cuerdas graves + pulso, crece hacia Gorr
def cu(fs,a,b,g,br=900):
    u=np.arange(int((b-a)*SR))/SR;x=0
    for f in fs:
        for q in(-.004,.003,.007): x=x+np.sign(np.sin(2*np.pi*f*(1+q)*u))*.5+np.sin(2*np.pi*f*(1+q)*u)
    add(mus,lp(x,br)*np.minimum(1,u/.6)*np.minimum(1,(b-a-u)/.5),a,g)
cu([65.4,98,130.8,155.6],0,T[1]+.2,.030);cu([130.8,155.6],T[1],T[3],.012,600);cu([51.9,103.8,155.6],T[2],T[5],.018);cu([65.4,130.8,196],T[5]+1.2,T[7],.018);cu([49,98,146.8],T[7],T[8],.02);cu([65.4,98,130.8,155.6,196],T[8],T[10]+.3,.034,1300);cu([51.9,103.8,130.8,155.6],T[10],TOT,.022)
def pulso(a,b,st,g):
    q=a
    while q<b: u=np.arange(int(.3*SR))/SR;add(mus,sum(np.sin(2*np.pi*32.7*h*u)/h for h in(1,2,3))*np.exp(-u*9),q,g);q+=st
pulso(0,T[1]-.1,.25,.34);pulso(T[3],T[5]+.6,.5,.26);pulso(T[8]+.1,T[10],.25,.36)
mus/=np.abs(mus).max();e=np.convolve(np.abs(vo),np.ones(int(.12*SR))/int(.12*SR),'same')[:len(vo)];k=np.clip(e/.06,0,1)
an=lambda x,ms:np.stack([x,np.concatenate([np.zeros(int(ms*SR/1000)),x[:-int(ms*SR/1000)]])*.93],1)
mix=an(mus*(1-.45*k)*.40,9)+an(fx*(1-.32*k)*.55,6)+an(amb*(1-.3*k),14)+np.stack([vo,vo],1)*.98
mix=np.tanh(mix[:N]*1.05);sf.write('mix.wav',mix/np.abs(mix).max()*.95,SR);print('audio',round(N/SR,2),'impacto',round(ti,2))
