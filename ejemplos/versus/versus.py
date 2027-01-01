"""versus.py — SERIE "¿QUIÉN GANA?" Marvel contra DC (idea de Fernando, 31-dic-2026). Piloto: Superman contra Thor.
Figuras = fotos de Fernando, planas. Marcador y barras tipo juego de pelea. Los puntajes son de la simulación."""
import sys,os,subprocess,math,cv2,numpy as np
sys.path[:0]=['/home/claude/vs','/home/claude/kit-fabrica/vivo']
import efectos_fig as E,vivo as V;E.carpeta('/home/claude/vs')
for q in('anton','play','inst'): V.F[q]=f'/home/claude/vs/f/{q}.ttf'
from efectos_fig import *;from poder_fig import poder;import vs_tiempo as TI;from vs_tiempo import FPS,DU,T0,TOT,N,pal
from PIL import ImageDraw as ID
import shutil;cv2.setNumThreads(1)
# ------- duelo (cambiar esto para otro versus)
A=dict(n='SUPERMAN',col=(70,140,255),bgr=(255,130,50));B=dict(n='THOR',col=(255,190,50),bgr=(40,170,255))
CL=[['gana'],['enfureció'],['empate'],['rápido'],['rayos'],['magia','mágico'],['rayo'],['levanta'],['martillo'],['sola','mano'],['cae'],['superman'],['también'],['superman','thor'],['familia'],['miles'],['paraíso']]
AR={}
def arena(t,z=1.05,cx=.5,cy=.52,px=0,bl=3,luz=.85,cual='dd_arena'):
    if cual not in AR:
        p=f'/home/claude/vs/img/{cual}.png'
        if not os.path.exists(p): cv2.imwrite(p,cv2.imread(p[:-3]+'jpg'))
        AR[cual]=Toma(cual)if 0 else None
        V.D='/home/claude/vs';AR[cual]=V.Toma(cual)
    f=AR[cual].cuadro(t,cx,cy,z,px=px,pz=.12)
    if bl: f=cv2.GaussianBlur(f,(0,0),bl)
    return oscuro(f,luz)
def sub(f,s,t,y=1440,**k): return P.subtitulo(f,t,TI.W[s],CL[s],y=y,**k)
def txt(f,s,x,y,tam,col=(255,255,255),glow=None,t=9.,k0=1.5): e=eo(t/.16);pinta(f,s,'anton',tam,x,y,col,glow,al=e,esc=lerp(k0,1.,e));return f
def hud(f,va,vb,pa=0,pb=0,ga=None,gb=None,en=1.,puntos=True):
    """barras de vida enfrentadas; ga/gb = vida anterior (trozo que se pierde)"""
    im=P._capa(f);d=ID.Draw(im);y=210;h=46
    for lado,X,v,g in((0,A,va,ga),(1,B,vb,gb)):
        x0,x1=(60,486) if not lado else (594,1020);L=x1-x0-10;d.rounded_rectangle([x0,y,x1,y+h],12,fill=(9,11,16,230),outline=(205,212,225,255),width=3)
        for vv,c in((g,(255,240,225,255)),(v,X['col'] if v>.3 else (236,52,40))):
            if vv and vv*L>10:
                w=vv*L;d.rounded_rectangle([x1-5-w,y+5,x1-5,y+h-5] if not lado else [x0+5,y+5,x0+5+w,y+h-5],8,fill=tuple(c)[:3]+(255,))
        d.text((x0+4,y-36) if not lado else (x1-4,y-36),X['n'],font=P._F(min(50,int(50*375/P._F(50).getlength(X['n'])))),fill=(255,255,255,255),anchor='lm' if not lado else 'rm',stroke_width=2,stroke_fill=(0,0,0,255))
        if puntos:
            for i in range(2):
                cx=(x0+24+i*52) if not lado else (x1-24-i*52);on=i<(pb if lado else pa);d.ellipse([cx-17,y+66,cx+17,y+100],fill=X['col']+(255,) if on else (12,14,20,200),outline=(225,230,240,255),width=3)
    d.ellipse([494,y-26,586,y+66],fill=(10,11,15,255),outline=(255,255,255,255),width=4);d.text((540,y+20),'VS',font=P._F(46),fill=(255,255,255,255),anchor='mm')
    f=P.sombra_txt(f,30,120,1050,330,.42);return P._une(f,im,en,dy=-(1-en)*220)
def ronda(f,n,tit,t,res,tr,col):
    """rótulo de la ronda y resultado"""
    im=P._capa(f);d=ID.Draw(im);d.rounded_rectangle([400,352,680,408],28,fill=(236,52,40,255));d.text((540,380),f'RONDA {n}',font=P._F(40),fill=(255,255,255,255),anchor='mm');f=P._une(f,im,eo(t/.2));txt(f,tit,540,500,150,t=t-.05,glow=(30,40,60))
    if t>tr: txt(f,res,540,1300,120,col,(20,20,20),t=t-tr)
    return f
def medidor(f,t,va,vb,y=1165):
    """dos medidores que suben a la vez; sin cifras: es una comparación, no un dato oficial"""
    im=P._capa(f);d=ID.Draw(im);e=eo(t/.7)
    for X,v,x0,x1,s in((A,va,70,510,-1),(B,vb,570,1010,1)):
        d.rounded_rectangle([x0,y,x1,y+30],15,fill=(9,11,16,225),outline=(190,198,212,255),width=2);w=(x1-x0-8)*v*e
        if w>22: d.rounded_rectangle([x1-4-w,y+4,x1-4,y+26] if s<0 else [x0+4,y+4,x0+4+w,y+26],11,fill=X['col']+(255,))
    return P._une(f,im,eo(t/.2))
def girada(f,n,alto,cx,cy,rot,t,k=0.,col=(255,150,60),tinte_=(1,1,1),luz=.9,blur=0):
    """figura entera girada (caída, vuelo): nunca se deforma, solo rota. cx,cy = centro"""
    p=f'{V.D}/img/{n}.png'
    if not os.path.exists(p):
        from poder_fig import ruta;shutil.copy(ruta(n),p)
    im=E.fig(n)[0];return E.figura(f,n,alto,cx,cy+alto/2,rot=rot,tinte=tinte_,luz=luz,b1=tuple(c*.55 for c in col),b2=tuple(c*.55 for c in col),blur=blur,somb=0)
def polvo(f,x,y,u,k=1.):
    """golpe contra el piso: anillo de polvo y piedras"""
    if not 0<u<1.3: return
    l=np.zeros((H//4,W//4),np.float32);r=np.random.default_rng(3)
    for i in range(26): a=r.uniform(math.pi,2*math.pi);v=r.uniform(120,560);X=x+math.cos(a)*v*eo(u/.9);Y=y+math.sin(a)*v*.34*eo(u/.9);cv2.circle(l,(int(X/4),int(Y/4)),int(14+34*eo(u)*r.random()),.55,-1)
    m=cv2.resize(cv2.GaussianBlur(l,(0,0),9),(W,H))[...,None]*max(0,1-u/1.3)*k;f[:]=np.clip(f*(1-m)+np.array([88,112,142])*m,0,255).astype(np.uint8)
    for i in range(34): a=r.uniform(math.pi*1.08,math.pi*1.92);v=r.uniform(300,1100);X=x+math.cos(a)*v*u;Y=y+math.sin(a)*v*u+1300*u*u;s=r.uniform(4,15);Q=[(X+math.cos(j*1.57+u*9+i)*s,Y+math.sin(j*1.57+u*9+i)*s) for j in range(4)];(Y<y+60) and cv2.fillPoly(f,[np.array(Q,np.int32)],(38,50,66),cv2.LINE_AA)
def onda(f,x,y,u,col=(255,225,180)):
    if not 0<u<.6: return
    o=np.zeros((H//4,W//4),np.float32);cv2.circle(o,(int(x/4),int(y/4)),int(330*eo(u/.6)),1,max(1,int(12*(1-u/.6))),cv2.LINE_AA);f[:]=np.clip(f+cv2.resize(cv2.GaussianBlur(o,(0,0),2),(W,H))[...,None]*np.array(col)*(1-u/.6)*.9,0,255).astype(np.uint8)
def martillo(f,x,y,tam,rot,t,k=1.,rayos=True,cola=None):
    im=C.setdefault('mz',cv2.imread(f'{V.D}/img/martillo.png',-1));e=tam/im.shape[0];q=cv2.resize(im,None,fx=e,fy=e,interpolation=cv2.INTER_AREA if e<1 else cv2.INTER_CUBIC);h,w=q.shape[:2];L=int(math.hypot(w,h))+6;M=cv2.getRotationMatrix2D((w/2,h/2),rot,1);M[0,2]+=L/2-w/2;M[1,2]+=L/2-h/2;a=q[...,3:].astype(np.float32)/255;c=cv2.warpAffine(q[...,:3]*a*1.25,M,(L,L));a=cv2.warpAffine(a[...,0],M,(L,L))
    l=capa();luzp(l,x,y,tam*.95,(255,190,110),.42*k);suma(f,l);ox=259*e;gr=math.radians(rot)   # x,y = centro de la cabeza, no del mango
    if cola: 
        for i in range(3): arco(f,cola,(x,y),t,40+i,.8*k,5,150)
    pega(f,np.clip(c,0,255),a,x-ox*math.cos(gr),y+ox*math.sin(gr)+L/2)
    if rayos:
        r=np.random.default_rng(int(t*15))
        for i in range(4): an=r.uniform(0,6.28);b=an+r.uniform(.6,1.5);arco(f,(x+math.cos(an)*tam*.5,y+math.sin(an)*tam*.5),(x+math.cos(b)*tam*.62,y+math.sin(b)*tam*.62),t,i,.85*k,3,tam*.16)
def mitad(a,b,t,ang=75):
    g=(1-.72*np.exp(-((np.arange(H)-225)/120.)**2))[:,None,None];a=(a*g).astype(np.uint8);b=(b*g).astype(np.uint8)
    m=np.zeros((H,W),np.uint8);dx=int(10*math.sin(t*1.4));p,q=540+ang+dx,540-ang+dx;cv2.fillPoly(m,[np.array([[p,0],[W,0],[W,H],[q,H]],np.int32)],255,cv2.LINE_AA);k=(m/255.)[...,None];f=(a*(1-k)+b*k).astype(np.uint8);o=np.zeros((H,W),np.float32);cv2.line(o,(p,0),(q,H),1,7,cv2.LINE_AA);return np.clip(f+cv2.resize((o[...,None]*255+cv2.GaussianBlur(o,(0,0),22)[...,None]*np.array([200,210,255])*2.).astype(np.float32),(W,H)),0,255).astype(np.uint8)
def caras(t,z=1.,k=1.):
    a=tinte(arena(t,1.25,.36,.45,bl=7,luz=.7),.5,1.,(1.45,.95,.75));a=poder(a,'superman_ojos',t,2350*z,215,2560*z+130,k=k,sin=('haz',),somb=0)
    b=tinte(arena(t,1.25,.30,.45,bl=7,luz=.6),.75,1.,(.95,1.,1.2));b=poder(b,'thor_clasico',t,2350*z,835,2560*z+130,k=k*.8,somb=0);return a,b
# ------------------------------------------------ escenas
def s0(t,d):
    a,b=caras(t,1+.05*eio(t/d),min(1,.3+t*2));x=eo(t/.15)
    a=np.roll(a,-int((1-x)*600),1);b=np.roll(b,int((1-x)*600),1);f=mitad(a,b,t);k=t-.10
    if k>0: f=tembl(f,t,26*math.exp(-k*7));onda(f,540,960,k);choque(f,540,1010,t,.75*math.exp(-k*3.4))
    txt(f,'VS',540,1010,300,t=k,glow=(255,120,40),k0=2.3) if k>0 else 0
    pinta(f,A['n'],'anton',130,lerp(-250,290,x),230,(255,255,255),A['col']);pinta(f,B['n'],'anton',150,lerp(1330,830,x),230,(255,255,255),B['col']);return sub(f,0,t,1440)
def s1(t,d):
    te=pal(1,'enfureció')-.05;f=E.lugar('dd_dos_tierras',t,lerp(1.25,1.05,eo(t/d)),.5,.5,px=50*t,bl=1.5,luz=.62);ab=eio((t-te)/.35)
    f=poder(f,'superman_frente',t,1020,lerp(330,255,ab),1510,k=.55,sin=('suelo','ojos'));f=poder(f,'thor_mjolnir',t,1020,lerp(760,830,ab),1510,k=.7,flip=True)
    f=P.sombra_txt(f,40,200,1040,470,.7)
    if t<te:
        q=pal(1,'pasó')
        if t>q: txt(f,'SÍ PASÓ',540,270,170,(255,255,255),(255,120,40),t=t-q);P_=t-pal(1,'cómic');P_>0 and txt(f,'CÓMIC OFICIAL · 2003',540,420,76,(255,205,90),t=P_)
    else:
        u=t-te;r=np.zeros((H//4,W//4),np.float32);cv2.ellipse(r,(135,210),(150,210),0,0,360,.16*eo(u/.3),-1);f=np.clip(f*(1-.28*eo(u/.4))+cv2.resize(cv2.GaussianBlur(r,(0,0),40),(W,H))[...,None]*np.array([20,20,235]),0,255).astype(np.uint8);f=tembl(f,t,14*math.exp(-u*5));txt(f,'FANS FURIOSOS',540,350,165,(255,255,255),(255,30,20),t=u)
    return sub(f,1,t,1560)
def s2(t,d):
    tr=pal(2,'empate')-.03;f=arena(t+2,lerp(1.05,1.14,t/d),px=20*t);k=min(1,.25+t);f=poder(f,'superman_frente',t,1000,275,1690,k=k,sin=('ojos',));f=poder(f,'thor_hacha',t,1000,810,1690,k=k*.8);f=hud(f,1,1,en=eo(t/.3));f=ronda(f,1,'FUERZA',t,'EMPATE',tr,(255,255,255));return sub(medidor(f,t-pal(2,'los'),.96,.96) if t>pal(2,'los') else f,2,t,1480)
def s3(t,d):
    tr=pal(3,'punto');ts=pal(3,'superman')-.1;f=arena(t+5,1.12,cx=.45,px=-60*t,bl=4);f=poder(f,'thor_mjolnir',t,900,815,1660,k=.35,flip=True,luz=.72)
    u=t-ts;x=lerp(-420,330,eo(u/.45)) if u>0 else -420
    if u>0:
        f=poder(f,'superman_capa',t,1120,x+14*math.sin(t*3),1700+8*math.sin(t*5),k=1.);f=tembl(f,t,12*math.exp(-u*6))
    f=hud(f,1,1,1 if t>tr else 0,0);f=ronda(f,2,'VELOCIDAD',t,'+1 SUPERMAN',tr,A['col']);return sub(medidor(f,t-ts,.97,.72) if u>0 else f,3,t,1480)
def s4(t,d):
    tr=pal(4,'punto');ty=pal(4,'rayos')-.1;f=arena(t+9,1.1,cx=.55,px=50*t,bl=4,luz=.7);f=poder(f,'superman_frente',t,880,225,1660,k=.25,luz=.75,sin=('suelo','ojos'))
    f=poder(f,'thor_grito',t,1130,700,1700,k=1. if t>ty else .45);u=t-ty
    if u>0:
        for i in range(3): arco(f,(560+110*i,-20),(745,690),t,60+i,.9*math.exp(-u*.5),7,190)
        f=tembl(f,t,14*math.exp(-u*5))
    f=hud(f,1,1,1,1 if t>tr else 0);f=ronda(f,3,'ARMAS',t,'+1 THOR',tr,B['col']);return sub(medidor(f,t-pal(4,'thor'),.45,.97) if t>pal(4,'thor') else f,4,t,1480)
def s5(t,d):
    tm=pal(5,'martillo')-.35
    if t<tm:
        f=tinte(arena(t+12,1.5,.4,.45,bl=9,luz=.5),.4,1.,(1.3,.9,1.1));q=pal(5,'magia')-.05;f=poder(f,'superman_frente',t,lerp(1900,2080,t/tm),455,lerp(2350,2490,t/tm),k=.35,sin=('suelo','ojos'),somb=0,tinte=(1.05,.95,1.) if t>q else (1,1,1))
        if t>q:
            u=t-q
            for i in range(4): r=np.random.default_rng(int(t*12)+i*9);arco(f,(540+r.uniform(-90,90),900),(540+r.uniform(-360,360),900+r.uniform(-420,560)),t,i,.7*math.exp(-u*.7),4,130,col=(2.3,.6,1.9))
            f=tembl(f,t,10*math.exp(-u*5));txt(f,'DEBILIDAD: MAGIA',540,330,138,(235,140,255),(110,0,150),t=u)
        else: txt(f,'¡OJO!',540,310,190,(255,205,90),(150,80,0),t=t-pal(5,'ojo'))
    else:
        u=t-tm;f=tinte(arena(t+12,1.35,.6,.4,bl=10,luz=.38),.5,1.,(1.3,.95,.9));m=t-pal(5,'mágico');martillo(f,665,930+12*math.sin(t*2),lerp(450,580,eo(u/d)),-18+6*math.sin(t*1.6),t,min(1.3,.35+.4*u+(.6 if m>0 else 0)))
        if m>-.05: txt(f,'ES MÁGICO',540,400,185,(190,225,255),(30,90,255),t=m+.05)
    return sub(f,5,t,1540)
def s6(t,d):
    tb=pal(6,'rayo')-.10;f=arena(t+16,lerp(1.02,1.12,eio(t/d)),bl=3,luz=.72);k=t-tb;va=1. if k<.1 else lerp(1,.45,eo((k-.1)/.25));kk=eo(k/.10)*(1-eio((t-d+.35)/.3)) if k>0 else 0
    f=poder(f,'superman_frente',t,1000,235-16*kk,1700,k=.5,sin=('suelo','ojos'),luz=1+.35*kk);f=poder(f,'thor_grito',t,1060,770,1710,k=min(1.2,.5+.5*t),flip=True)
    if kk:
        p,q=(715,735),(255,985);[arco(f,p,q,t,i,1.*kk,(9,5,5)[i],(90,170,220)[i]) for i in range(3)];[arco(f,(690+40*i,-10),p,t,20+i,.8*kk,5,150) for i in range(2)];choque(f,*q,t,.75*kk);onda(f,*q,k);f=tembl(f,t,20*math.exp(-k*3)+4*kk)
    f=hud(f,va,1,1,1,ga=1 if 0<k<.75 else None)
    if t<tb: txt(f,'SIMULACIÓN' if t<1.35 else '¡PELEA!',540,500,175,(255,255,255),(236,52,40),t=t if t<1.35 else t-1.35)
    return sub(f,6,t,1500)
def s7(t,d):
    tc=pal(7,'cae')+.05;tl=pal(7,'se');
    f=arena(t+21,1.15,.42,.56,bl=4,luz=.7)
    if t<tl:
        e=cl(t/tc)**2;r=lerp(18,82,e);girada(f,'superman_ojos' if 0 else 'superman_frente',1060,lerp(430,540,e),lerp(1050,1480,e),r,t,col=(150,110,70),luz=.82);polvo(f,540,1620,t-tc);f=tembl(f,t,24*math.exp(-(t-tc)*6)) if t>tc else f
        if t>tc: r=np.random.default_rng(int(t*12));arco(f,(300+r.uniform(0,400),1400),(400+r.uniform(0,400),1520),t,3,.5,3,90)
    else:
        u=t-tl;e=eo(u/.4);f=poder(f,'superman_ojos',t,lerp(1000,1330,eo(u/1.1)),540,lerp(1750,1690,e),k=eo(u/.45)*1.2,sin=('haz',));onda(f,540,1100,u,(255,190,120));polvo(f,540,1640,u+.15,.6);f=tembl(f,t,12*math.exp(-u*5))
    f=hud(f,.45,1,1,1);return sub(f,7,t,1500 if t<tl else 1520)
def s8(t,d):
    tl=pal(8,'lanza')+.12;f=arena(t+25,1.1,.58,.5,bl=4,luz=.66);f=poder(f,'thor_grito',t,1180,540,1720,k=1.1,luz=.92);u=(t-tl)/(d-tl)
    if u>0:
        e=u**2.2;x,y=lerp(590,500,e),lerp(690,960,e);f=cv2.GaussianBlur(f,(0,0),.1+5*u);martillo(f,x,y,lerp(190,1250,e),-700*u,t,1.,cola=(590,690) if u<.8 else None);f=tembl(f,t,7+16*u)
    f=hud(f,.45,1,1,1) if u<.55 else f;return sub(f,8,t,1500)
def s9(t,d):
    tf=pal(9,'frena')-.02;hx,hy=.24*1.,.487
    al=1180;x0=640;yb=1720;gx=x0-al*.566/2+.24*al*.566;gy=yb-al+.487*al
    if t<tf:
        f=arena(t+28,1.12,.42,.5,bl=4,luz=.72);f=poder(f,'superman_frente',t,al,x0,yb,k=.6,sin=('suelo','ojos'));u=t/tf;martillo(f,lerp(-260,gx-60,u**1.3),lerp(620,gy,u),270,-560*(1-u),t,1.,cola=(-60,500));f=tembl(f,t,8*u);f=hud(f,.45,1,1,1)
    else: # el tiempo se detiene en el golpe
        u=t-tf;z=lerp(1.,1.28,eio((u-.1)/(d-tf)));f=arena(tf+28+u*.12,1.12*z,.42,.5,bl=5,luz=.55);f=tinte(f,lerp(1,.35,cl(u/.3)),1.05);A2=al*z;X=x0+(x0-300)*(z-1)*.9+30*(z-1);Y=yb+(yb-gy)*(z-1)+230*(z-1)/.28
        f=poder(f,'superman_frente',t,A2,X,Y,k=.9,sin=('suelo','ojos'));GX=X-A2*.566/2+.24*A2*.566;GY=Y-A2+.487*A2;martillo(f,GX-60*z,GY,270*z,2*math.sin(t*50)*math.exp(-u*3),t,.9);choque(f,GX-20,GY,t,.9*math.exp(-u*2.2));onda(f,GX,GY,u);onda(f,GX,GY,u-.14);f=tembl(f,t,26*math.exp(-u*5));f=hud(f,.45 if u<.1 else .28,1,1,1,ga=.45 if u<.6 else None)
        q=t-pal(9,'una')
        if q>0: txt(f,'UNA SOLA MANO',540,425,150,(255,255,255),A['col'],t=q)
    return sub(f,9,t,1540)
def s10(t,d):
    tg=pal(10,'más')+.02;tc=pal(10,'cae')+.12;f=arena(t+33,1.08,px=-60*t,bl=4,luz=.72);u=t-tg
    if u<0: xs=lerp(150,470,cl(t/tg)**2.6);f=poder(f,'thor_mjolnir',t,1030,800,1700,k=.5,flip=True);f=poder(f,'superman_capa',t,1060,xs,1690,k=1.25)
    else:
        e=eo(u/.5);w=cl((t-tg)/(tc-tg));cx=lerp(800,575,w);cy=1180-230*math.sin(math.pi*min(1,w*.9+.1))+lerp(0,300,w**2);girada(f,'thor_mjolnir',1030,cx,cy,-lerp(8,84,w),t,col=(200,150,80),luz=.85);f=poder(f,'superman_capa',t,1060,lerp(470,300,e),1690,k=.9,sin=('velocidad',));choque(f,690,1010,t,1.1*math.exp(-u*5));onda(f,690,1010,u,(200,225,255));polvo(f,720,1630,t-tc);f=tembl(f,t,34*math.exp(-u*5)+(26*math.exp(-(t-tc)*6) if t>tc else 0))
    f=hud(f,.28,1. if u<0 else lerp(1,0,eo(u/.3)),1,1,gb=1 if 0<u<.5 else None)
    if t>tc+.05: txt(f,'K.O.',745,620,330,(255,255,255),(236,52,40),t=t-tc-.05,k0=2.2)
    return sub(f,10,t,1500 if u<0 else 1560)
def s11(t,d):
    f=tinte(arena(t+37,1.25,.5,.42,bl=7,luz=.62),.8,1.,(1.3,1.,.85));q=pal(11,'superman')-.05;f=poder(f,'superman_ojos',t,lerp(1290,1370,eio(t/d)),540,1890,k=1.15,sin=('haz',));txt(f,'GANADOR',540,415,125,(255,205,90),(150,80,0),t=t)
    if t>q: txt(f,'SUPERMAN',540,1310,215,(255,255,255),A['col'],t=t-q,k0=1.8);f=tembl(f,t,16*math.exp(-(t-q)*6))
    f=hud(f,.28,0,2,1);return sub(f,11,t,1540)
def s12(t,d):
    f=E.lugar('dd_dos_tierras',t+8,lerp(1.05,1.2,t/d),.5,.5,px=-40*t,bl=3,luz=.5);f=P.sombra_txt(f,40,210,1040,520,.6);f=poder(f,'thor_clasico',t,960,790,1590,k=.4,luz=.62,sin=('rayos',));f=poder(f,'superman_comic',t,1030,350,1620,k=.8,sin=('props',))
    txt(f,'JLA / AVENGERS',540,290,140,(255,255,255),(255,120,40),t=t);u=t-pal(12,'dos');u>0 and txt(f,'2003',540,455,170,(255,205,90),(150,80,0),t=u);return sub(f,12,t,1680 if 0 else 1640,tam=60)
def s13(t,d):
    a,b=caras(t+3,1.02+.03*t/d,.8);f=mitad(a,b,t);ta=pal(13,'superman');tb=pal(13,'thor');tq=pal(13,'qué')-.1;za=1+.16*math.sin(math.pi*cl((t-ta)/.45));zb=1+.16*math.sin(math.pi*cl((t-tb)/.45));pinta(f,A['n'],'anton',130,290,230,(255,255,255),A['col'],esc=za);pinta(f,B['n'],'anton',150,830,230,(255,255,255),B['col'],esc=zb)
    if t<tq: f=P.barra_comentario(f,'',t,y=1180) if 0 else f;txt(f,'¿DE ACUERDO?',540,1230,150,(255,205,90),(150,80,0),t=t-.1)
    else:
        u=t-tq;im=P._capa(f);dd=ID.Draw(im);dd.rounded_rectangle([130,1080,950,1330],36,fill=(10,12,18,228),outline=(255,196,92,255),width=4);dd.text((540,1145),'COMENTA EL PRÓXIMO DUELO',font=P._F(46),fill=(255,205,90,255),anchor='mm');ca='____  vs  ____'if int(u*2)%2 else '____   vs   ____';dd.text((540,1245),'¿______  VS  ______?',font=P._F(64),fill=(255,255,255,255),anchor='mm');f=P._une(f,im,eo(u/.2),esc=1+.1*(1-eo(u/.25)))
    return sub(f,13,t,1470)
# ---- CIERRE FIJO DE LA SERIE (orden de Fernando, 31-dic-2026): únete a la familia + vitrina con sus figuras + página
ES=1.5   # el mueble se arma a 1,5x para poder acercar la cámara sin perder nitidez
VIT=[(409,186,['d_sup_classic','d_bat_jokers','d_sup_rebirth','d_bat_rebirth']),(613,152,['f_marvel','f_fnaf','f_gamora']),(829,168,['f_sonic','f_pinky']),(1014,140,['s_familia','s_ciudad','s_adultos']),(1258,200,['m_spidey','m_lizard','m_cyborg','m_tombstone','m_smythe'])]   # repisa (y), alto máximo, productos
def _mueble():
    k=1.1*ES;v=cv2.imread(f'{V.D}/img/vitrina_tienda.png');v=cv2.resize(v,(int(1024*k),int(1536*k)),interpolation=cv2.INTER_AREA);w,h=int(W*ES),int(H*ES);x=(v.shape[1]-w)//2;v=v[:,x:x+w];y0=h-v.shape[0];c=np.zeros((h,w,3),np.uint8);c[y0:]=v;t=cv2.GaussianBlur(v[:y0][::-1],(0,0),30);g=np.linspace(.35,.9,y0)[:,None,None];c[:y0]=(t*g).astype(np.uint8);f=40;a=np.linspace(0,1,f)[:,None,None];c[y0:y0+f]=(c[y0:y0+f]*a+t[-1:]*.9*(1-a)).astype(np.uint8)
    P_=[];al=ES*1.1
    for n,(y,am,L) in enumerate(VIT):
        I=[]
        for q in L: m=cv2.imread(f'{V.D}/prod/cut/{q}.png',-1);I.append((m,m.shape[1]/m.shape[0]))
        # alto común por repisa, sin pasarse del ancho útil (165 a 860); las cajas de 2 filas van más altas
        H_=[am if r<1.45 else min(am,255/r) for _,r in I];an=[a_*r for a_,(_,r) in zip(H_,I)];esp=[22,16,46,14,8][n];tot=sum(an)+esp*(len(an)-1);e=min(1,700/tot);xx=512-tot*e/2
        for (m,r),a_,w_ in zip(I,H_,an):
            hh,ww=int(a_*e*al),int(w_*e*al);it=cv2.INTER_AREA if hh<m.shape[0] else cv2.INTER_CUBIC;q=cv2.resize(m,(ww,hh),interpolation=it).astype(np.float32);b=q[...,3]/255;co=q[...,:3]
            l=np.linspace(1.16,.84,hh)[:,None,None];X=np.linspace(-1,1,ww)[None,:,None];co=co*l*np.array([1.03,.93,.96]);co=co+np.clip(np.abs(X)-.90,0,.1)*10*np.array([150,30,110])*.35+np.clip((np.arange(hh)[:,None,None]-hh*.94)/(hh*.06),0,1)*np.array([40,120,20])*.45   # luz morada de los lados y verde del vidrio
            P_.append((np.clip(co,0,255)*b[...,None],b,(xx+w_*e/2)*k-x,y*k+y0,n));xx+=(w_+esp)*e
    return c,P_
def vitrina(t,z=1.,n=9.,bl=0,cy=980,fy=None):
    """mueble de la tienda con los productos en caja; n = repisas ya servidas (con decimales)"""
    if 'vit' not in C: C['vit'],C['vitf']=_mueble()
    F_=C['vit'].copy();ult={}
    for c,a,x,y,r in C['vitf']:
        ult[r]=ult.get(r,-1)+1;u=(n-r)*1.9-ult[r]*.22
        if u<=0: continue
        e=eo(u/.9);h,w=a.shape;dy=-(1-e)*70*ES
        # sombra de contacto y reflejo en el vidrio
        sx0,sx1=int(x-w*.56),int(x+w*.56);sy0,sy1=int(y-16*ES),int(y+14*ES);R=F_[sy0:sy1,max(0,sx0):sx1].astype(np.float32);yy,xx=np.mgrid[sy0:sy1,max(0,sx0):sx1].astype(np.float32);s_=np.exp(-(((yy-y)/(7*ES))**2))*np.clip((w*.54-np.abs(xx-x))/(w*.06),0,1)*.72*e;F_[sy0:sy1,max(0,sx0):sx1]=(R*(1-s_[...,None])).astype(np.uint8)
        rh=int(26*ES);rf=cv2.GaussianBlur(c[::-1][:rh],(0,0),2.5)*np.linspace(.30,0,rh)[:,None,None]*e;gx=int(x-w/2);Y=int(y)
        F_[Y:Y+rh,gx:gx+w]=np.clip(F_[Y:Y+rh,gx:gx+w]+rf,0,255).astype(np.uint8)
        # sombra en la pared de atrás
        pega_g(F_,np.zeros_like(c),cv2.GaussianBlur(a,(0,0),9*ES)*.42*e,x+9*ES,y+dy+2);pega_g(F_,c*e,a*e,x,y+dy)
    gz=ES/z;M=np.float32([[1/gz,0,540-540*ES/gz],[0,1/gz,cy-cy*ES/gz if fy is None else 960-fy*z]]);f=cv2.warpAffine(F_,M,(W,H),flags=cv2.INTER_AREA if gz>1.2 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return cv2.GaussianBlur(f,(0,0),bl) if bl else f
def pega_g(f,c,a,x,y):
    h,w=a.shape;x0,y0=int(x-w/2),int(y-h);X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(f.shape[1],x0+w),min(f.shape[0],y0+h)
    if X1<=X0 or Y1<=Y0: return
    q=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0));f[Y0:Y1,X0:X1]=np.clip(f[Y0:Y1,X0:X1]*(1-a[q][...,None])+c[q],0,255).astype(np.uint8)
def logo(f,x,y,alto,esc=1.,al=1.,halo=.5):
    if 'logo' not in C: C['logo']=cv2.imread(f'{V.D}/img/logo.png',-1)
    h=int(alto*esc);q=cv2.resize(C['logo'],(int(h*C['logo'].shape[1]/C['logo'].shape[0]),h),interpolation=cv2.INTER_AREA).astype(np.float32);a=q[...,3]/255*al;l=capa();luzp(l,x,y,alto*.62,(60,255,90),halo*al);suma(f,l);pega(f,q[...,:3]*a[...,None],a,x,y+h/2)
def s14(t,d):
    f=oscuro(vitrina(t,1.25+.05*t,bl=14),.5);e=back(cl((t-.02)/.35));logo(f,540,800,760,esc=max(.05,e)*(1+.012*math.sin(t*4)))
    txt(f,'SÍGUENOS',540,300,190,(255,255,255),(60,230,70),t=t-.05);u=t-pal(14,'únete');u>0 and txt(f,'ÚNETE A LA FAMILIA',540,1310,128,(255,255,255),(255,40,160),t=u);return sub(f,14,t,1480)
def s15(t,d):
    a=eio((t-1.55)/.75);z=lerp(1.42,1.03+.05*(t/d),a);fy=lerp(lerp(735,1215,eio((t-.10)/1.45)),960+60*(z-1)/.1*.2,a);f=vitrina(t,z,n=(t+.12)/.28,fy=fy);u=(t-2.2)/.9   # recorre las repisas de cerca y abre a toda la vitrina
    if 0<u<1: # destello que cruza el vidrio
        xx=np.arange(W)[None]+np.arange(H)[:,None]*.45;b=np.exp(-((xx-lerp(-200,2200,u))/70)**2)*.30;b[:330]=0;f=np.clip(f+b[...,None]*np.array([255,225,235]),0,255).astype(np.uint8)
    f=P.sombra_txt(f,0,40,1080,250,.55*cl((t-1.5)/.3)+.001);u=t-1.62;u>0 and txt(f,'MILES DE FIGURAS',540,160,136,(255,255,255),(60,230,70),t=u);return sub(f,15,t,1810,tam=54,ancho=1000)
URL='Comics-Store.com.co'
def tecleo():
    """segundo (local) en que cae cada letra de la dirección"""
    a=.16;b=pal(16,'co')+.32;   # unas 9 letras por segundo: más rápido suena a golpeteo
    r=np.random.default_rng(4);g=r.uniform(.75,1.25,len(URL));g=np.cumsum(g)-g[0];return [a+(b-a)*x/g[-1] for x in g]
def s16(t,d):
    e=eo(t/.35);f=oscuro(vitrina(t+3,1.08+.04*t/d,bl=.01+5*e,cy=1060),lerp(1,.50,e));logo(f,540,640,660,esc=.9+.1*back(cl(t/.3)),al=cl(t/.15))
    K_=tecleo();n=sum(t>=q for q in K_);im=P._capa(f);dd=ID.Draw(im);dd.rounded_rectangle([50,1085,1030,1265],44,fill=(10,14,12,240),outline=(70,255,90,255),width=6);F=P._F(92);F=P._F(int(92*880/dd.textlength(URL,font=F)));x0=540-dd.textlength(URL,font=F)/2;dd.text((x0,1172),URL[:n],font=F,fill=(255,255,255,255),anchor='lm');x1=x0+dd.textlength(URL[:n],font=F)
    if n<len(URL) or int((t-K_[-1])*2.6)%2==0: dd.rectangle([x1+5,1128,x1+13,1216],fill=(255,70,190,255))   # cursor
    g=max(0,1-(t-K_[n-1])/.09) if n else 0;f=P._une(f,im,e,dy=3*g,esc=1+.10*(1-e))   # cada tecla empuja un poquito la placa
    q=t-K_[-1]
    if 0<q<.6: onda(f,540,1175,q,(120,255,140))
    q=t-pal(16,'el');q>0 and txt(f,'EL PARAÍSO DEL COLECCIONISTA',540,1400,82,(255,110,200),(150,0,90),t=q);return f
V.F['neon']='/home/claude/vs/f/pacifico.ttf'
AGUA=[(12.25,18.25,1735,600),(32.25,38.25,80,470)]   # segundo inicial, final, altura y ancho (orden de Fernando: abajo y luego arriba de todo)
def logo_neon(f,cx,cy,ancho,p=1.,halo=1.,p2=None):
    """logo de neón COMICS-STORE de Fernando (1-ene-2027). p = encendido del nombre verde, p2 = del lema fucsia (0 apagado, 1 encendido)"""
    K=('ln',ancho);p2=p if p2 is None else p2
    if K not in C:
        im=cv2.imread('/home/claude/duelos/img/logo_neon.png',-1).astype(np.float32);h=int(ancho*im.shape[0]/im.shape[1]);al=im[...,3:]/255;ro=cv2.GaussianBlur(np.clip((im[...,2]-im[...,1])/60,0,1)*al[...,0],(0,0),9);ve=cv2.GaussianBlur(np.clip((im[...,1]-im[...,2])/60,0,1)*al[...,0],(0,0),9);w_=(ro/(ro+ve+.02))[...,None]
        rs=lambda z:cv2.copyMakeBorder(cv2.resize(z,(ancho,h),interpolation=cv2.INTER_AREA),70,70,70,70,cv2.BORDER_CONSTANT,value=(0,0,0));q=im[...,:3]*al;v,r=rs(q*(1-w_)),rs(q*w_);gl=lambda z:cv2.GaussianBlur(z,(0,0),6)*.28+cv2.GaussianBlur(z,(0,0),26)*.62;C[K]=(v,r,gl(v),gl(r),rs(al[...,0]))
    v,r,gv,gr,al=C[K];h,w=al.shape;x0,y0=int(cx-w/2),int(cy-h/2);X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h);s=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0));R=f[Y0:Y1,X0:X1].astype(np.float32);A_=al[s][...,None];R=R*(1-A_*.97)+v[s]*(.13+.92*p)+r[s]*(.13+.92*p2)+(gv[s]*p+gr[s]*p2)*halo*(1-A_*.75);f[Y0:Y1,X0:X1]=np.clip(R,0,255).astype(np.uint8)
def marca_agua(f,T):
    """letrero de neón real: prende a tirones (primero el nombre, luego el lema), titila por partes y se apaga. T = segundo del video"""
    for a,b,y,an in AGUA:
        if not a<=T<b: continue
        u=T-a;r=b-T;ti=int(T*24);z=.95+.05*math.sin(T*25)
        p=[0,1,.15,.15,1,.3,1,1][min(7,int(u/.07))] if u<.56 else z;p2=0 if u<.42 else [1,.1,.1,.9,.2,1,1][min(6,int((u-.42)/.07))] if u<.91 else .95+.05*math.sin(T*31+1)
        if u>1.:
            v=(u-1.)%2.1;p*=.12 if .95<v<1.02 else .55 if 1.09<v<1.14 else .2 if 1.20<v<1.25 else 1.   # titila el nombre
            v=(u-1.)%1.7;p2*=.15 if .40<v<.47 else .6 if .54<v<.60 else 1.                              # titila el lema
        if r<.40: p=[0,.9,.15,1,.3,1][min(5,int(r/.07))];p2=[0,0,.8,.1,1,1][min(5,int(r/.07))]
        logo_neon(f,540,y,an,p,p2=p2)
    return f
def palabra_n(a,b): return V.palabra(a,'neon',b,(255,255,255),None)
def entrada(t,d):
    """logo de la tienda desde el primer cuadro (sin pantalla negra)"""
    f=oscuro(vitrina(t,1.3-.10*t,bl=12),.55);e=eo(t/.22);logo(f,540,900,900,esc=lerp(1.22,1.,e)+.10*max(0,(t-.5)/.25)**2,halo=.75);onda(f,540,900,t-.06,(120,255,140));f=tembl(f,t,12*math.exp(-t*9));return f
E_=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15,s16]
def cuadro(i):
    t=i/FPS
    if t<T0[0]-1e-6: return acabado(entrada(t,T0[0]),i,grano=4.,vin=.4)
    s=max(k for k in range(len(E_)) if T0[k]<=t+1e-6);f=E_[s](t-T0[s],DU[s]);f=marca_agua(f.copy(),t);return acabado(f,i,grano=4.,vin=.45)
if __name__=='__main__':
    if sys.argv[1]=='cuadros': cv2.imwrite('q/k.jpg',np.hstack([cv2.resize(cuadro(int(float(x)*FPS)),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]));raise SystemExit
    if sys.argv[1]=='fotos':
        import time
        for s in ([int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(E_))):
            tt=time.time();fr=[cuadro(min(N-1,int((T0[s]+DU[s]*k)*FPS))) for k in(.10,.36,.62,.9)];cv2.imwrite(f'q/s{s:02d}.jpg',np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in fr]));print(s,round((time.time()-tt)/4,1),'s/cuadro',flush=True)
    else:
        a,b=[int(x) if x.isdigit() and int(x)>1 else int(N*float(x)) for x in sys.argv[2:4]];p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','slow','-b:v','18M','-maxrate','24M','-bufsize','36M','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
        for i in range(a,b):
            p.stdin.write(cuadro(i).tobytes())
            if i%48==0: print(i,b,flush=True)
        p.stdin.close();p.wait();print('LISTO',flush=True)
