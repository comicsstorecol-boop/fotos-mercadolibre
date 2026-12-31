import sys;sys.path[:0]=['/home/claude/kit-fabrica/explicativo']
import numpy as np,soundfile as sf,efectos as E
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;E.SR=SR;TOT=12.;N=int(TOT*SR);r=np.random.default_rng(3);B=[np.zeros((N+SR*4,2)) for _ in range(3)];amb,fx,mu=B
def f(x,lo=None,hi=None): return sosfilt(butter(2,[lo,hi] if lo and hi else (lo or hi),'band' if lo and hi else ('high' if lo else 'low'),fs=SR,output='sos'),x,axis=0)
def add(b,x,t,g=1.,pan=0.):
    x=np.asarray(x,np.float64);i=int(max(0,t)*SR);x=x[:len(b)-i];b[i:i+len(x)]+=np.stack([x*(1-pan),x*(1+pan)],1)*g
T=np.arange(N+SR*4)/SR
# lluvia estéreo: manto + gotas sueltas; en gris (0-1 s) casi silencio, entra con la cortina de luz
ll=np.stack([f(r.normal(0,1,len(T)),900,9000)+.7*f(r.normal(0,1,len(T)),180,700) for _ in(0,1)],1)*.05
for _ in range(900): n=int(.03*SR);u=np.arange(n)/SR;add(amb,np.sin(2*np.pi*r.uniform(1400,4200)*u*(1+u*6))*np.exp(-u*r.uniform(120,260)),r.uniform(1.1,TOT),r.uniform(.01,.05),r.uniform(-.8,.8))
en=np.clip((T-.95)/.6,0,1)*(1-.6*np.clip((T-9.3)/.5,0,1));amb+=ll*en[:,None]
# pasos sobre piedra mojada: contacto del talón de cada pie
PE=.92
for k in range(20):
    t=k*PE/2
    if t<1.0 or t>8.4: continue
    n=int(.22*SR);u=np.arange(n)/SR;x=np.sin(2*np.pi*(95+60*np.exp(-u*60))*u)*np.exp(-u*32)*.8+f(r.normal(0,1,n),1200,5200)*np.exp(-u*42)*.45+f(r.normal(0,1,n),2500,9000)*np.exp(-np.maximum(0,u-.03)*26)*(u>.03)*.22
    add(fx,x,t,.10+.42*(t/8.4)**2,.12*(-1)**k)
W=lambda x,t,g,p=0:add(fx,x,t,g,p)
W(E._reverso(),.45,.3);W(E._laser(),.95,.25,-.4);W(E._aire(),1.05,.45,.2);W(E.golpe(),1.55,.55)
for k in range(3): n=int(.09*SR);u=np.arange(n)/SR;W(f(r.normal(0,1,n),2000,7000)*np.sin(np.pi*u/.09),.72+.07*k,.28)
for k in range(13): n=int(.02*SR);W(f(r.normal(0,1,n),1800,5000)*np.exp(-np.arange(n)/SR*220),.05+k/30,.25)
for t,x,g in((3.25,E._campanita(),.16),(4.75,E._sub_whoosh(),.4),(5.8,E._swipe(),.28),(6.15,E._tela(),.4),(7.45,E._glitch(),.22),(9.25,E._aire(),.6)): W(x,t-.05,g)
# neón que zumba al enfocarlo
u=T[:int(1.5*SR)];W((np.sign(np.sin(2*np.pi*120*u))*.4+np.sin(2*np.pi*240*u))*np.sin(np.pi*u/1.5)*(1-.7*(r.random(len(u)//1800+1).repeat(1800)[:len(u)]>.82)),4.65,.045,.4)
# máscara LED "hablando" en sintetizador
u=T[:int(1.7*SR)];W(np.sin(2*np.pi*(180+90*np.round(np.sin(u*13)*2)/2)*u)*np.abs(np.sin(u*11)*np.sin(u*4.3))*np.minimum(1,(1.7-u)*4),7.45,.05)
# dedo sobre el vidrio
for i in range(8): n=int(.13*SR);u=np.arange(n)/SR;W(np.sin(2*np.pi*np.cumsum(820+r.uniform(-90,160)+240*u/.13+30*np.sin(u*300))/SR)*np.sin(np.pi*u/.13)**2+.4*f(r.normal(0,1,n),900,3000)*np.sin(np.pi*u/.13),9.78+i*.165,.11,-.6+i*.17)
# música propia: drones en La menor que crecen + pulso
for fr,g,a in((55,.5,1.2),(82.4,.28,1.6),(110,.2,3.2),(130.8,.16,4.7),(164.8,.13,6.1),(220,.09,7.4)):
    for d in(-.003,.003): add(mu,f(np.sign(np.sin(2*np.pi*fr*(1+d)*T))*.4+np.sin(2*np.pi*fr*(1+d)*T),None,700)*np.clip((T-a)/1.2,0,1)*np.clip((TOT-T)/.5,0,1)*(.8+.2*np.sin(T*1.7)),0,g*.12,np.sign(d)*.6)
for k in range(int(8/.46)):
    t=1.55+k*.46
    if t<9.2: n=int(.4*SR);u=np.arange(n)/SR;add(mu,np.sin(2*np.pi*np.cumsum(44+70*np.exp(-u*30))/SR)*np.exp(-u*9),t,.16+.22*(t/9.2))
W(E.riser()[-int(1.4*SR):],7.85,.22);W(E.golpe(),9.25,.6);W(E.latido(),9.6,.5);W(E.latido(),10.6,.5)
rv=r.normal(0,1,(int(1.1*SR),2))*np.exp(-np.arange(int(1.1*SR))/SR*5)[:,None];rv=f(rv,300,5000);rv/=np.sqrt((rv**2).sum(0));m=fx+np.stack([fftconvolve(fx[:,c],rv[:,c])[:len(fx)] for c in(0,1)],1)*.22
m=(m*.9+amb*1.0+mu*.75)[:N];m=np.tanh(m*1.2);k=int(.06*SR);m[-k:]*=np.linspace(1,0,k)[:,None];sf.write('mix.wav',m/np.abs(m).max()*.93,SR);print('ok',[round(float(np.sqrt((m[int(a*SR):int((a+1)*SR)]**2).mean())),3) for a in range(12)])
