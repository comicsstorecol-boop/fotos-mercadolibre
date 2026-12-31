import sys,os,subprocess,glob
sys.path[:0]=['/home/claude/kit-fabrica/explicativo','/home/claude/kit-fabrica']
from vivo import *
from vivo import _nb
import soundfile as sf
FPS=30; VERDE=(70,255,130); ROJO=(255,46,40); NAR=(255,150,50)
TX=["A Doom lo arruinó un error de cálculo.","Quería hablar con su mamá muerta.","Construyó una máquina.","Reed Richards vio la falla.","¿Doom escuchó? No.","Explota.","¿La cicatriz? Pequeña.","Pero se puso la máscara, todavía caliente.","Y esa sí lo desfiguró.","¿A quién culpó? A Reed.","Lleva más de sesenta años odiándolo.","Por un error que era suyo."]
PRE=[.30,.12,.10,.10,.10,.12,1.05,.12,.12,.15,.10,.12]; POS=[.22,.30,.42,.30,.55,.75,.42,.22,.75,.45,.45,1.45]
def dur(i):
    p=f'{D}/v/{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else .32+.062*len(TX[i])
from lib import tiempos_palabras
T0=[];VT=[];t=0
for i in range(12): T0.append(t); VT.append(t+PRE[i]); t+=PRE[i]+dur(i)+POS[i]
TOT=t; T0.append(t)
P=[]
for i in range(12):
    p=f'{D}/v/{i:02d}.wav'
    if os.path.exists(p): a,sr=sf.read(p); P.append([(x,y,w) for x,y,w in tiempos_palabras(TX[i],a,sr,PRE[i])])
    else:
        ws=TX[i].split(); d=dur(i)/len(ws); P.append([(PRE[i]+k*d,PRE[i]+k*d+d,w) for k,w in enumerate(ws)])
C={}
def tm(n,**k):
    if n not in C: C[n]=Toma(n,**k)
    return C[n]
def fg(k,*a,**kw):
    if k not in C: C[k]=Figura(*a,**kw)
    return C[k]
CHV=Chispas(80,2,(90,255,130)); CHN=Chispas(130,3,(40,130,255),grande=1.2)
def doomfull(f,t,alto,x,y,giro,lz,tn=(.92,1.,.9),amb=.42,borde=(60,190,90),n='doom_mcu',lado=1,cl_=(190,255,205),v=1.):
    F_=fg(n,n); sombra(f,x,y-alto*.012,alto*.26,alto*.028); c,a=F_.sprite(t,alto,giro,lz,cl_,amb,tn,borde,lado,v); pega(f,c,a,x,y)
def titulo_mascara(rel,txt,esc,size=455):
    m,_,_,_,_,w,Pp=palabra(txt,'anton',size); M=np.float32([[esc,0,W/2-m.shape[1]/2*esc],[0,esc,H*.47-m.shape[0]/2*esc]]); return cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR)[...,None]
# ---- escenas: (t local, duración) -> cuadro
def base0(t,d):
    f=tm('f11').cuadro(t,.5,.5-.02*eo(t/d),1.04+.16*eio(t/d),px=70*math.sin(t*.8-.6),pz=.12+.12*t/d); f=oscuro(f,.82)
    doomfull(f,t,1500+260*eio(t/d),540+14*math.sin(t),1800+120*eio(t/d),1.6*math.sin(t*1.1-.7),(math.sin(t*1.3-1.6),-.45,.55)); niebla(f,t,(120,190,130),.5,.6); CHV.pinta(f,t); return f
def e0(t,d):
    f=base0(t,d); k=t/.62
    if k<1:
        e=eo(k); m=titulo_mascara(f,'DOOM',lerp(16,1.,e)); f=(f*m+f*(1-m)*np.array([.02,.03,.02])).astype(np.uint8)
    elif t<1.0:
        q=eio((t-.62)/.38); m=titulo_mascara(f,'DOOM',1.); f=(f*(m+(1-m)*(.03+.97*q))).astype(np.uint8)
    if t>.75: frase(f,t,P[0][2:],1560,84,('error',),ROJO)
    return f
def e1(t,d):
    k=eio(t/d); f=tm('f03').cuadro(t,.421,lerp(.5,.585,k),lerp(1.02,2.5,k**1.7),px=60*(1-k),pz=.2*k)
    z=lerp(1.02,2.5,k**1.7); R=int(156*z); cx,cy=W//2,int(H*.5+(.585-lerp(.5,.585,k))*H*z)
    g=eo((t-.5)/.7)
    if g>0:
        R2=int(R*(1+14*max(0,(t-(d-.32))/.32)**2)); p=tm('f04').cuadro(t,.47,.42,.9+.2*math.sin(t),pz=.2); rot=cv2.getRotationMatrix2D((W/2,H/2),t*38,max(.3,min(1.5,R2/520))); rot[0,2]+=cx-W/2; rot[1,2]+=cy-H/2
        p=cv2.warpAffine(p,rot,(W,H),borderMode=cv2.BORDER_REFLECT_101); m=np.zeros((H//2,W//2),np.float32); cv2.circle(m,(cx//2,cy//2),R2//2,1,-1,cv2.LINE_AA); m=cv2.resize(cv2.GaussianBlur(m,(0,0),3),(W,H))[...,None]*g*lerp(.74,1,cl((t-d+.4)/.3))
        hal=np.zeros((H//4,W//4),np.float32); cv2.circle(hal,(cx//4,cy//4),R2//4+5,1,-1); hal=cv2.resize(cv2.GaussianBlur(hal,(0,0),16),(W,H))[...,None]*g*(.5+.15*math.sin(t*11)); f=np.clip(f*(1-m)+p*m+hal*np.array([30,45,150]),0,255).astype(np.uint8)
    niebla(f,t,(90,120,170),.35,.4); frase(f,t,P[1],1500,84,('mamá','muerta'),(255,190,90)); return f
def lab(t,cx,z=1.05,pz=.12,px=0): 
    f=tm('f06').cuadro(t,cx,.5,z,px=px,pz=pz); pu=.10*math.sin(t*9)+.06*math.sin(t*23); g=f[...,1].astype(np.float32); m=np.clip((g-f[...,2]*1.0-25)/90,0,1)[...,None]; return np.clip(f*(1+pu*m*2.4),0,255).astype(np.uint8)
def holo(f):
    g=cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(0,0),1.4); e=cv2.Canny(g,28,80).astype(np.float32); e=cv2.dilate(e,np.ones((2,2))); gl=cv2.GaussianBlur(e,(0,0),6)*1.6; r=np.zeros_like(f,np.float32)+np.array([24,18,6]); r+=np.clip(e*.9+gl,0,255)[...,None]*np.array([.75,1.,.35]); r[::4]*=.6; return np.clip(r,0,255).astype(np.uint8)
def e2(t,d):
    f=lab(t,.765,lerp(1.02,1.22,eio(t/d)),.2,px=50*math.cos(t*1.5)); k=(t-.35)/.75
    if k<1: f=linea_luz(holo(f),f,k) if k>0 else holo(f)
    niebla(f,t,(90,170,100),.3,.6); frase(f,t,P[2],1540,88,('máquina',),VERDE)
    k=(t-(d-.3))/.3
    return barrido(f,e3(0,1.8),k,-1) if k>0 else f
def e3(t,d):
    f=tm('f06').cuadro(t,.2,.47,lerp(1.1,1.2,eio(t/d)),px=-60*t,pz=.15); f=cv2.GaussianBlur(f,(0,0),1.2)
    k=eo((t-.55)/.45)
    if k>0:
        o=np.zeros((H,W),np.uint8); pts=[]; 
        for a in np.linspace(-.5,-.5+k*2.18*math.pi,70): pts.append((int(560+225*math.cos(a)*(1+.05*a/6)),int(500+130*math.sin(a)*(1+.09*a/6))))
        cv2.polylines(o,[np.array(pts,np.int32)],False,255,13,cv2.LINE_AA); g=cv2.GaussianBlur(o.astype(np.float32),(0,0),14); a=(o/255.)[...,None]; f=np.clip(f*(1-a)+np.array([40,46,255])*a+g[...,None]*np.array([.1,.12,.9]),0,255).astype(np.uint8)
    F_=fg('reed','reed_brazo',recorte=(0,0,1,.62),capa=False); c,a=F_.sprite(t,1330+50*t,1.5*math.sin(t*1.5-1),(math.sin(t*2)*.8,-.5,.6),(190,240,215),.42,(1,.98,.92),(70,170,95),1,0.); pega(f,c,a,lerp(800,640,eo(t/.6)),2060)
    niebla(f,t,(90,150,100),.28,.6); 
    if t>.6: pinta(f,'ERROR','anton',int(150),560,505,(255,70,60),(120,0,0),al=eo((t-.6)/.15)*(1 if int(t*14)%5 else .5),esc=lerp(1.6,1,eo((t-.6)/.22)))
    frase(f,t,P[3],1590,84,('falla',),ROJO); return f
def e4(t,d):
    tn=P[4][2][0]-.03; T=min(t,tn); f=lab(T,.6,1.25,.15); f=oscuro(cv2.GaussianBlur(f,(0,0),7),.7)
    doomfull(f,T,1980+120*T,545,2160,1.4*math.sin(T*1.6-.8),(.7-1.1*T,-.5,.55),(.95,1,.95),.42,(60,210,100),'doom_brazos'); niebla(f,T,(90,160,100),.4,.55)
    if t<tn: frase(f,t,P[4][:2],1560,88,('escuchó',),VERDE)
    else:
        u=t-tn; f=tinte(f,0,1.35,(.8,.8,.8)); pinta(f,'NO','anton',900,540,940,ROJO,(150,0,0),esc=lerp(1.7,1.,eo(u/.16))*(1+.05*u),blur=14*(1-eo(u/.16))); f=tembl(f,t,20*math.exp(-u*9))
    return f
_fr=None
def e5(t,d):
    global _fr
    tx=P[5][0][0]; tb=tx+.34
    if t<tb:
        f=np.full((H,W,3),236,np.uint8); f=tinte(f,1,1,(.96,1.,.97)); 
        if t>tx-.03:
            m=palabra('explota','inter',250)[0]; pinta(f,'explota','inter',250,540,930,(12,14,12),esc=lerp(.8,1.08,eo((t-tx)/.3)))
        return f
    u=t-tb; e=eo(u/1.6); f=tm('f07').cuadro(t*1.6,.69,.45,lerp(1.75,1.08,eo(u/.9)),pz=.35*math.exp(-u*2),px=40*u,flujo=1.35); f=np.clip(f*1.12,0,255).astype(np.uint8)
    if _fr is None:
        m=palabra('explota','inter',250)[0]; h,w=m.shape; r=np.random.default_rng(4); pts=r.random((130,2))*[w,h]; yy,xx=np.mgrid[0:h,0:w]; lab_=np.argmin((xx[...,None]-pts[:,0])**2+(yy[...,None]-pts[:,1])**2,-1); _fr=[]
        for i in range(130):
            q=np.where((lab_==i)&(m>.4))
            if len(q[0])<60: continue
            y0,y1,x0,x1=q[0].min(),q[0].max()+1,q[1].min(),q[1].max()+1; mm=np.zeros((y1-y0,x1-x0),np.float32); mm[q[0]-y0,q[1]-x0]=1; c=((x0+x1)/2-w/2,(y0+y1)/2-h/2); _fr.append((mm,c,r.uniform(.6,1.6),r.uniform(-420,420),r.uniform(.8,2.7)))
    for mm,c,v,rot,z in _fr:
        k=1-math.exp(-u*3.2); x=540+c[0]*1.08+c[0]*v*1.9*k; y=930+c[1]*1.08+c[1]*v*6*k-120*v*k+520*u*u; s=1+z*k; al=cl(1.5-u*1.1)
        if al<=0 or not -200<x<W+200 or y>H+200: continue
        L=int(max(mm.shape)*s*1.5)+4; M=cv2.getRotationMatrix2D((mm.shape[1]/2,mm.shape[0]/2),rot*u,s); M[0,2]+=L/2-mm.shape[1]/2; M[1,2]+=L/2-mm.shape[0]/2; a=cv2.warpAffine(mm,M,(L,L)); bl=int(1+7*math.exp(-u*3)); a=cv2.blur(a,(bl,bl)); pega(f,a[...,None]*np.array([225,245,255.])*al,a*al,x,y+L/2)
    CHN.pinta(f,t*2,1.6*cl(1.4-u)); niebla(f,t*2,(70,80,85),.5+.3*cl(u),.2); fl=math.exp(-u*7); f=np.clip(f+fl*np.array([200,240,255]),0,255).astype(np.uint8); f=tembl(f,t,38*math.exp(-u*3)); return f
def grieta(u):
    r=np.random.default_rng(8); o=np.zeros((H,W),np.uint8); p=np.array([700.,420.]); a=1.95; L=[p.copy()]
    for i in range(46): a+=r.normal(0,.28); a+= (1.95-a)*.3; p=p+np.array([math.cos(a),math.sin(a)])*r.uniform(12,27); L.append(p.copy())
    n=max(2,int(len(L)*u)); cv2.polylines(o,[np.array(L[:n],np.int32)],False,255,3,cv2.LINE_AA)
    for j in (9,17,26,34):
        if n>j:
            q=L[j].copy(); b=1.95+r.choice([-1,1])*r.uniform(.6,1.1); Q=[q.copy()]
            for _ in range(6): b+=r.normal(0,.3); q=q+np.array([math.cos(b),math.sin(b)])*r.uniform(8,16); Q.append(q.copy())
            cv2.polylines(o,[np.array(Q,np.int32)],False,190,2,cv2.LINE_AA)
    return o
def e6(t,d):
    f=tm('f07').cuadro(t*.45+3,.66,.47,lerp(1.25,1.4,t/d),pz=.1); f=tinte(cv2.GaussianBlur(f,(0,0),9),.35,1.,(.42,.42,.42)); niebla(f,t+4,(95,95,90),.75,.05,.6); f=oscuro(f,lerp(.35,1,eo((t-.2)/.9)))
    k=cl((t-PRE[6]+.05)/.35)
    if k>0:
        o=grieta(k).astype(np.float32); g=cv2.GaussianBlur(o,(0,0),10); ho=np.roll(o,4,1); desp=np.roll(f,9,1); xx=np.arange(W)[None]; f=np.clip(f*(1-ho[...,None]/255*.8)+o[...,None]*np.array([.9,1,1])+g[...,None]*.55,0,255).astype(np.uint8)
    frase(f,t,P[6][:2],1480,88,('cicatriz',),(255,255,255)); q=P[6][2][0]
    if t>q-.03: pinta(f,'pequeña.','inst',74,540,1610,(210,215,210),al=eo((t-q)/.3),blur=10*(1-eo((t-q)/.3)))
    return f
def cal(k):
    def ex(c,a,w,h,t):
        l=c@np.array([.11,.59,.3],np.float32); s=c.max(-1)-c.min(-1); met=np.clip(1-(s-18)/40,0,1); n=cv2.resize(_nb[1][:300,:300],(w,h)); q=np.clip(k*1.25*met*(.55+.9*n)*(1+.07*math.sin(t*13)),0,1)
        hot=np.stack([np.clip(l*1.5-150,0,255)*.9,np.clip(l*1.35-28,0,255),np.clip(l*1.25+130,0,255)],-1)*a[...,None]; return c*(1-q[...,None])+hot*q[...,None]
    return ex
REC=(.10,.0,.90,.36)
def busto(f,t,alto,x,y,giro,luz,k,**kw):
    F_=fg('busto','doom_mcu',recorte=REC,capa=False); c,a=F_.sprite(t,alto,giro,luz,kw.get('cl_',(170,215,255)),kw.get('amb',.4),kw.get('tn',(.9,1,1)),kw.get('borde',(40,120,240)),kw.get('lado',-1),0.,extra=cal(k) if k>0 else None); pega(f,c,a,x,y)
def vapor(f,t,k,cx=540,cy=700): 
    niebla(f,t,(215,225,235),.55*k,.0,3.2)
def e7(t,d):
    f=tm('f09').cuadro(t,lerp(.3,.2,eio(t/d)),.5,lerp(1.1,1.22,t/d),px=70-60*t,pz=.15,flujo=1.2); f=cv2.GaussianBlur(f,(0,0),2.2); f=oscuro(f,.85)
    y=lerp(2650,1990,back(t/.75,1.1)); busto(f,t,lerp(1230,1400,eio(t/d)),545,y,1.4*math.sin(t*1.3-1.2),(-.75,-.1+.12*math.sin(t*9),.5),lerp(1.,.72,t/d)); CHN.pinta(f,t,1.3); 
    m=.5+.5*eo((t-1)/.8); n=np.zeros_like(f); vapor(f,t,.5*m); frase(f,t,P[7],1500,80,('caliente',),NAR); return f
def e8(t,d):
    q=P[8][-1][0]; f=np.zeros((H,W,3),np.uint8)+np.array([14,16,20],np.uint8); f=cv2.addWeighted(f,1,oscuro(cv2.GaussianBlur(tm('f09').cuadro(t,.2,.45,1.6),(0,0),16),.35),1,0)
    s=t*1.15-1.0; busto(f,t,lerp(3300,3650,eio(t/d)),535,lerp(3560,3840,eio(t/d)),1.1*math.sin(t*1.2-.8),(s*1.6,-.25,.42),lerp(.72,.12,eo(t/(d*.8))),amb=.2,cl_=(210,230,255),borde=(60,120,255)); vapor(f,t,.55*cl(1.2-t/d)); CHN.pinta(f,t,.7)
    frase(f,t,P[8],1590,84,('desfiguró',),ROJO); return tembl(f,t,26*math.exp(-(t-q)*6) if t>q else 0)
def lado_a(t,d):
    f=tm('f10').cuadro(t,.74,.5,1.12+.05*t,px=60*t,pz=.18); f=oscuro(f,.9)
    if (t*3.1)%2.6<.14: f=np.clip(f*1.7+[30,22,18],0,255).astype(np.uint8)
    doomfull(f,t,1640,560,1880,1.7*math.sin(t*1.6-.7),(.6-t*.7,-.5,.55),(1,.98,.88),.38,(220,170,90),lado=-1,cl_=(255,235,210),v=1.8); niebla(f,t,(130,110,90),.55,.55,2); return f
def lado_b(t,d):
    f=tm('f06').cuadro(t,.42,.5,1.2+.06*t,px=-60*t,pz=.15); f=tinte(cv2.GaussianBlur(f,(0,0),3),.25,1.15,(.42,.4,1.25)); F_=fg('reedf','reed_brazo',capa=False); c,a=F_.sprite(t,1560+60*t,1.6*math.sin(t*1.5),(.6,-.5,.55),(200,200,255),.4,(.85,.85,1.05),(60,60,255),1,0.); sombra(f,545,1840,380,40); pega(f,c,a,545,1860); niebla(f,t,(50,50,120),.4,.6)
    k=eo((t-.05)/.35); g=int(lerp(360,205,k)); x,y=385,415
    for sx in(-1,1):
        for sy in(-1,1): cv2.line(f,(x+sx*g,y+sy*g),(x+sx*(g-60),y+sy*g),(60,60,255),9,cv2.LINE_AA); cv2.line(f,(x+sx*g,y+sy*g),(x+sx*g,y+sy*(g-60)),(60,60,255),9,cv2.LINE_AA)
    return f
def e9(t,d):
    q=P[9][3][0]-.18
    if t<q: f=lado_a(t,d)
    elif t<q+.3: f=barrido(lado_a(t,d),lado_b(0,d),(t-q)/.3)
    else: f=lado_b(t-q-.3,d)
    if t<q: frase(f,t,P[9][:3],1560,88,('culpó',),VERDE)
    else: frase(f,t,P[9][3:],1600,150,('reed',),ROJO)
    return f
MOS=[]
def e10(t,d):
    f=np.zeros((H,W,3),np.uint8); 
    if not MOS:
        for (g,tt,dd) in [(e0,1.6,3),(e1,1.2,2.5),(e2,1.5,2),(e3,1.2,2),(e4,.5,2),(e5,.9,2),(e7,1.5,3),(e8,1.2,2.4),(lado_a,.8,2),(lado_b,.7,2)]: MOS.append(cv2.resize(g(tt,dd),(252,448),interpolation=cv2.INTER_AREA))
    cw,ch=276,472; G=np.zeros((ch*8,cw*8,3),np.uint8)
    for r in range(8):
        for c in range(8): m=MOS[(r*3+c*7)%10]; G[r*ch+12:r*ch+460,c*cw+12:c*cw+264]=m
    z=lerp(1.45,.72,eio(t/d)); M=cv2.getRotationMatrix2D((cw*4,ch*4),-11+3*t,z); M[0,2]+=W/2-cw*4+40*t; M[1,2]+=H/2-ch*4-90*t; f=cv2.warpAffine(G,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_WRAP); f=tinte(f,.35,1.05,(.36,.46,.36))
    k=eio((t-.1)/(d*.62)); an=lerp(1962,2026,k); s=int(an); fr=an-s if k<1 else 0; b=f; S=str(s); N=str(min(2026,s+1)); x=540-1.5*205
    for j in range(4):
        xx=x+j*205
        if S[j]==N[j] or k>=1: pinta(b,S[j],'anton',400,xx,800,(255,255,255),VERDE)
        else:
            u=fr if j==3 else cl((fr-.7)/.3); 
            if 1-u>.05: pinta(b,S[j],'anton',400,xx,800-250*u,(255,255,255),al=1-u,blur=9*math.sin(math.pi*u))
            if u>.05: pinta(b,N[j],'anton',400,xx,800+250*(1-u),(255,255,255),al=u,blur=9*math.sin(math.pi*u))
    frase(b,t,P[10],1430,84,('odiándolo',),VERDE); return b
def e11(t,d):
    f=base0((d-t)*.6,2.6); tz=d-.55; q=P[11][-1][0]
    if t<tz-.3: frase(f,t,P[11],1500,92,('suyo',),ROJO)
    k=(t-(tz-.45))/.45
    if k>0:
        m=titulo_mascara(f,'DOOM',lerp(1.0,1.0,eo(k)) if t<tz else lerp(1.,16.,((t-tz)/.55)**3)); s=eio(k); f=(f*(m+(1-m)*(1-.97*s))).astype(np.uint8)
    return f
E_=[e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11]
def cuadro(i):
    t=i/FPS; s=max(k for k in range(12) if T0[k]<=t+1e-6); u=t-T0[s]; d=T0[s+1]-T0[s]; f=E_[s](u,d); ca=0
    if s in(1,4,7,8,10,11) and u<.13: ca=16*(1-u/.13)
    if s in(3,7,8,10) and u<.1: f=np.clip(f*(1+1.2*(1-u/.1)),0,255).astype(np.uint8)
    return acabado(f,i,ca=ca)
if __name__=='__main__':
    n=int(TOT*FPS)
    if sys.argv[1]=='fotos':
        os.makedirs('q',exist_ok=True)
        for s in ([int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(12)):
            import time; tt=time.time(); fr=[cuadro(int((T0[s]+(T0[s+1]-T0[s])*k)*FPS)) for k in(.1,.45,.72,.96)]; cv2.imwrite(f'q/{s:02d}.jpg',cv2.resize(np.hstack(fr),None,fx=.33,fy=.33,interpolation=cv2.INTER_AREA)); print(s,round(time.time()-tt,1),flush=True)
    else:
        a,b=[int(n*float(x)) if float(x)<=1 and '.' in x else int(x) for x in sys.argv[2:4]]; p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
        for i in range(a,b):
            p.stdin.write(cuadro(i).tobytes())
            if i%60==0: print(i,b,flush=True)
        p.stdin.close(); p.wait(); print('LISTO',flush=True)
