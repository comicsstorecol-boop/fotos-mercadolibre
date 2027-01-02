"""duelo.py — motor de la serie ¿QUIÉN GANA? (formato aprobado: Superman contra Thor).
DUELO=hulk_superman python3 duelo.py hoja | cuadros seg… | salida.mp4 a b"""
import os,sys,math,subprocess,shutil,time
sys.path[:0]=['/home/claude/duelos','/home/claude/vs','/home/claude/kit-fabrica/vivo']
import d_tiempo as TI;sys.modules['vs_tiempo']=TI
import cv2,numpy as np,versus as VS
from versus import *
import poder_fig as PF
from d_tiempo import ID,X as D,T0,DU,N,FPS,marca,orac,pal
OB='/home/claude/duelos/img/'
A,B=D['A'],D['B'];A['bgr'],B['bgr']=[tuple(c[::-1]) for c in(A['col'],B['col'])];VS.A,VS.B,VS.CL=A,B,TI.CL
G,Pe=(A,B) if D['gana']=='A' else (B,A);sG=-1 if G is A else 1;sP=-sG
BAT_=D.get('fondo')
# fondo: zoom, altura, desenfoque extra, ambiente
FO=dict(azotea_gotica=(1.05,.52,'lluvia'),ciudad_destruida=(1.05,.52,'brasas'),coliseo_oceano=(1.15,.47,'burbujas'),autopista_neon=(1.05,.52,'estelas'),espacio_verde=(1.55,.36,'polvo'),dd_arena=(1.05,.52,'brasas'),dd_canon=(1.05,.52,'brasas'))[D['fondo']]
if not os.path.exists(f"/home/claude/vs/img/{D['fondo']}.png"):
    q=next(p for p in(f"/home/claude/kit-fabrica/biblioteca/fondos/doomsday/{D['fondo']}.jpg",));im=cv2.imread(q);s=max(1620/im.shape[1],2300/im.shape[0]);cv2.imwrite(f"/home/claude/vs/img/{D['fondo']}.png",cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC))
def ambiente(f,t,k=1.):
    q=FO[2];r=np.random.default_rng(11);o=np.zeros((H//2,W//2,3),np.float32);n=dict(lluvia=150,brasas=60,burbujas=46,estelas=34,polvo=70)[q]
    for i in range(n):
        a,b,c,d=r.random(4)
        if q=='lluvia': y=((b+t*(1.5+.6*c))%1.1)*960-40;x=a*600-30-y*.06;cv2.line(o,(int(x),int(y)),(int(x-3),int(y+26+26*c)),(95,80,70),1,cv2.LINE_AA)
        elif q=='brasas': y=960-((b+t*(.10+.14*c))%1.05)*980;x=a*540+18*math.sin(t*2*d+i);z=1+2.4*c;fl=.5+.5*math.sin(t*9+i*3);cv2.circle(o,(int(x*8),int(y*8)),int(z*8),(20*fl,110*fl+30,250*fl),-1,cv2.LINE_AA,3)
        elif q=='burbujas': y=960-((b+t*(.07+.12*c))%1.05)*980;x=a*540+14*math.sin(t*2.4+i);z=2+7*c*c;cv2.circle(o,(int(x*8),int(y*8)),int(z*8),(190,175,120),1,cv2.LINE_AA,3);cv2.circle(o,(int((x-z*.3)*8),int((y-z*.3)*8)),int(z*2),(230,230,210),-1,cv2.LINE_AA,3)
        elif q=='estelas':
            u=(b+t*(.9+.7*c))%1.;v=u**2.6;dr=-1 if i%2 else 1;x0,y0=270+dr*6,462;x1,y1=270+dr*(330+120*a),480+560*a;p=(int(lerp(x0,x1,v)),int(lerp(y0,y1,v)));w=min(1,v+.10*(v+.05)*3);cv2.line(o,p,(int(lerp(x0,x1,w)),int(lerp(y0,y1,w))),((70,50,255) if dr<0 else (255,160,50)),max(1,int(3*v+1)),cv2.LINE_AA)
        else: x=((a+t*.02*(1+c))%1.)*540;y=b*960+8*math.sin(t+i);z=.8+1.6*c;cv2.circle(o,(int(x*8),int(y*8)),int(z*8),(150,235,170) if i%3 else (140,220,250),-1,cv2.LINE_AA,3)
    if q not in('lluvia','burbujas'): o=o+cv2.GaussianBlur(o,(0,0),5)*1.3
    f[:]=np.clip(f+cv2.resize(o,(W,H))*k*.8,0,255).astype(np.uint8);return f
def ar(t,z=1.,cx=.5,cy=.52,px=0,bl=3,luz=.85,am=1.): f=VS.arena(t,max(1.02,z*FO[0]),cx,FO[1]+(cy-.52),px,bl,luz,D['fondo']);return ambiente(f.copy(),t,am) if am else f
# --------------------------- figuras
MD={'cap_corre','cap_ultron','cap_avengers','thanos_mano','cyborg_canon','namor_lanza','arrow_flecha','iron_mark3_danado','hulk_ruge','hawkeye_corre'}   # miran/atacan a la derecha
MI={'linterna_anillo','linterna_guardia','panther_lanza','quicksilver_corre','aquaman_tridente','widow_salta','hawkeye_arco','doomsday_patada','peacemaker_arma','cap_endgame_pie','wonder_escudo'}
ESC=dict(thanos_clasico=.94,thanos_clasico_guante=.95,hulk_pie=1.10,hulk_ruge=1.10,hulk_fuerte=1.06,thanos_pie=1.08,thanos_mano=1.08,thanos_espada=1.08,doomsday_patada=1.0,aquaman_tridente=.80,namor_lanza=.80,quicksilver_corre=.84,widow_salta=.90,cyborg_canon=.90,hawkeye_corre=.94,panther_pie=.97)
OJ=dict(doomsday_kryptonita=(.525,.105),doomsday_patada=(.64,.13),iron_vuela=(.5,.06),namor_lanza=(.46,.114));CORT={'doomsday_kryptonita','panther_garras'}
def pu(n): return PF.PU[PF.clave(n)]
def ojo(n): return OJ[n] if n in OJ else tuple(np.mean(pu(n)['ojos'],0))
def asp(n): im,_,_,P_=PF._fig(PF.clave(n));return (im.shape[1]-2*P_)/(im.shape[0]-2*P_)
def volt(n,lado): return (n in MD and lado>0) or (n in MI and lado<0)
SIN={'superman_ojos':('haz',),'superman_frente':('suelo','ojos')}
class Pos: pass
def coloca(n,lado,x,y,h):
    c=Pos();c.n=n;c.fl=volt(n,lado);ey=ojo(n)[1];c.al=h*.925/(1-ey)*ESC.get(n,1);c.w=c.al*asp(n);p=pu(n)['pecho'][0];p=1-p if c.fl else p;c.x=x-(p-.5)*c.w;c.y=y
    c.pt=lambda q:(c.x+((1-q[0] if c.fl else q[0])-.5)*c.w,c.y-(1-q[1])*c.al);c.pecho=c.pt(pu(n)['pecho']);c.ojos=c.pt(ojo(n))
    m=[c.pt(q) for q in(pu(n).get('manos') or [pu(n)['pecho']])];c.mano=(max if lado<0 else min)(m,key=lambda q:q[0]);return c
LUZ=dict(batman_2023=1.45,batman_89=1.5,catwoman_pie=1.25,catwoman_latigo=1.25,panther_pie=1.35,panther_lanza=1.3,panther_garras=1.15,zod_grito=1.3,zod_pie=1.15,aquaman_tridente=1.35,aquaman_pie=1.25,thanos_espada=1.25,widow_pie=1.15,linterna_anillo=1.1)
def fi(f,c,t,k=.5,luz=1.,sin=(),al=1.,**kw):
    luz*=LUZ.get(c.n,1.);k*=.62 if c.n.startswith(('namor','aquaman_pie')) else 1.;sin=tuple(sin)+('emoji',)+(('garras',) if c.n.startswith('peacemaker') else ())+(('brillo',) if c.n.startswith('batman') else ())
    if c.n.startswith('capmarvel'): k*=.55;luz*=.86;sin=sin+('ojos',)
    g=poder(f,c.n,t,c.al,c.x,c.y,k=k,flip=c.fl,luz=luz,sin=tuple(SIN.get(c.n,()))+tuple(sin),**kw);return g if al>=1 else cv2.addWeighted(f,1-al,g,al,0)
def gira(f,n,lado,h,cx,cy,rot,t,X_,luz=.85):
    c=coloca(n,lado,cx,cy,h);im,*_=PF._fig(PF.clave(n));p=f'{V.D}/img/dl_{n}.png'
    if not os.path.exists(p): shutil.copy(PF.ruta(n),p)
    return E.figura(f,'dl_'+n,c.al,cx,cy+c.al/2,rot=rot,luz=luz,b1=tuple(q*.45 for q in X_['bgr']),b2=tuple(q*.45 for q in X_['bgr']),flip=c.fl,somb=0)
def tam(s,mx,ta):
    w=P._F(ta).getlength(s);return ta if w<=mx else int(ta*mx/w)
def tx(f,s,x,y,ta,col=(255,255,255),glow=None,t=9.,k0=1.5,mx=980): return txt(f,s,x,y,tam(s,mx,ta),col,glow,t,k0)
def rgb(X_): return X_['col']
def osc(c,k=.55): return tuple(int(q*k) for q in c)
# --------------------------- ataques
CO=dict(repulsor=(255,235,170),haz=(50,50,255),fotones=(60,200,255),verde=(90,255,90),cosmico=(255,70,190),descarga=(255,190,90),morado=(255,80,170),trazos=(90,200,255),agua=(255,220,120))
def haz(f,p,q,t,col,gr=26,k=1.,bor=True):
    """rayo de energía: núcleo blanco, halo de color y hebras"""
    if k<=0: return
    p,q=np.array(p,float),np.array(q,float);d=q-p;L=max(1,np.hypot(*d));n=np.array([-d[1],d[0]])/L;o=np.zeros((H//2,W//2),np.float32);a=np.zeros_like(o);gr=gr*(1+.14*math.sin(t*47)+.08*math.sin(t*91))
    cv2.line(o,tuple(int(v/2) for v in p),tuple(int(v/2) for v in q),1,max(2,int(gr/2)),cv2.LINE_AA)
    for j in range(3):
        u=np.linspace(0,1,60);w=gr*(.9+.5*j)*np.sin(u*L/(60+22*j)-t*(26+9*j)+j*2)*np.sin(np.pi*np.clip(u*1.0,0,1))**.3;C_=(p+d*u[:,None]+n*w[:,None])/2;cv2.polylines(a,[C_.astype(np.int32)],False,.75,2,cv2.LINE_AA)
    h1=cv2.GaussianBlur(o,(0,0),gr*.22+1);h2=cv2.GaussianBlur(cv2.resize(o,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),gr*.22+2);h2=cv2.resize(h2,(W//2,H//2));ba=min(1,30/gr)**.7;l=(h1*1.05*ba+h2*.95*ba+cv2.GaussianBlur(a,(0,0),1.2)*1.3)[...,None]*np.array(col,np.float32)+cv2.GaussianBlur(cv2.erode(o,np.ones((3,3)),iterations=max(1,int(gr/6.5))),(0,0),1.5)[...,None]*255
    f[:]=np.clip(f*(1-.35*np.clip(h2,0,1)[...,None].repeat(2,0).repeat(2,1)*k)+cv2.resize(l,(W,H))*k,0,255).astype(np.uint8)
    if bor: la=capa();R_=min(gr*4.5,170);luzp(la,*p,R_,col,.6*k);luzp(la,*q,R_*1.1,col,.65*k);suma(f,la)
def obj(f,n,x,y,ancho,rot,brillo=None,bl=0,al=1.,sombra_=True):
    im=C.setdefault('ob_'+n,cv2.imread(OB+n+'.png',-1));e=ancho/im.shape[1]
    if e<.5: im2=C.setdefault('ob2_'+n,cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA));im,e=im2,e*2
    h,w=im.shape[:2];L=int(math.hypot(w,h)*e)+8;M=cv2.getRotationMatrix2D((w/2,h/2),rot,e);M[0,2]+=L/2-w/2;M[1,2]+=L/2-h/2;a=im[...,3:].astype(np.float32)/255;c=cv2.warpAffine(im[...,:3]*a,M,(L,L));a=cv2.warpAffine(a[...,0],M,(L,L))
    if bl>1: c,a=cv2.GaussianBlur(c,(0,0),bl),cv2.GaussianBlur(a,(0,0),bl)
    if brillo: l=capa();luzp(l,x,y,ancho*.6,brillo,.5);suma(f,l)
    pega(f,np.clip(c,0,255)*al,a*al,x,y+L/2)
_expl=explosion
def explosion(f,x,y,u,r=330):
    """bola de fuego local: nunca tapa toda la pantalla"""
    if not 0<u<.95: return
    g=f.copy();_expl(g,x,y,u);yy,xx=np.mgrid[0:H//8,0:W//8].astype(np.float32);d=np.hypot(xx*8-x,yy*8-y)/(r*(.55+.6*eo(u*2)));m=cv2.resize((1/(1+np.exp((d-1)*7))*(1-eio((u-.35)/.55))).astype(np.float32),(W,H))[...,None];f[:]=np.clip(f*(1-m)+g*m,0,255).astype(np.uint8)
def estela(f,p,q,gr,col,k=1.):
    o=np.zeros((H//4,W//4),np.float32);n=14
    for i in range(n): u=i/n;cv2.line(o,tuple(int(v/4) for v in(lerp(p[0],q[0],u),lerp(p[1],q[1],u))),tuple(int(v/4) for v in(lerp(p[0],q[0],u+1/n),lerp(p[1],q[1],u+1/n))),float(u**1.5),max(1,int(gr/4*u)),cv2.LINE_AA)
    f[:]=np.clip(f+cv2.resize(cv2.GaussianBlur(o,(0,0),gr/14+.8),(W,H))[...,None]*np.array(col)*k,0,255).astype(np.uint8)
def proy(f,tp,p,q,u,t,z=1.):
    """proyectil que viaja de p a q (u 0..1)"""
    x,y=lerp(p[0],q[0],u),lerp(p[1],q[1],u);an=-math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]));v=max(0,u-.28);o=(lerp(p[0],q[0],v),lerp(p[1],q[1],v))
    if tp=='roca': estela(f,o,(x,y),150*z,(70,80,95),.6);obj(f,'roca',x,y-120*math.sin(math.pi*u),300*z,t*260);return
    if tp=='escudo': estela(f,o,(x,y),120*z,(255,170,110),.9);obj(f,'escudo',x,y,300*z,-t*900,(200,120,60));return
    if tp=='lanza': estela(f,o,(x,y),46*z,(90,210,255),1.);obj(f,'lanza',x,y,640*z,an);return
    if tp=='puno': estela(f,o,(x,y),170*z,(80,255,80),.8);obj(f,'puno',x,y,360*z,an,(80,230,70),al=.95);return
    n=dict(flecha=1,flechas=5).get(tp,1);c='flecha_m' if (Pe if p[0]==C.get('xP',-1) else G)['n']=='HAWKEYE' else 'flecha'
    for i in range(n):
        dy=(i-(n-1)/2)*95*z;dx=-abs(i-(n-1)/2)*60*z*np.sign(q[0]-p[0]);estela(f,(o[0]+dx,o[1]+dy*.6),(x+dx,y+dy),22*z,(150,220,255) if n>1 else (60,150,255),.9);obj(f,c,x+dx,y+dy,430*z,an)
    if tp=='flecha': l=capa();pa=math.radians(an);tx_=x+math.cos(pa)*200*z;ty=y-math.sin(pa)*200*z;luzp(l,tx_,ty,120*z,(40,140,255),1.3);suma(f,l);r=np.random.default_rng(int(t*24));[cv2.line(f,(int(tx_),int(ty)),(int(tx_+r.normal(0,60)*z),int(ty+r.normal(0,60)*z)),(150,220,255),2,cv2.LINE_AA) for _ in range(9)]
def trazos(f,p,q,t,n=9,k=1.):
    for i in range(n):
        u=(t*3.4+i/n)%1.;v=min(1,u+.11);j=(i*37%11-5)*9;a=(lerp(p[0],q[0],u),lerp(p[1],q[1]+j,u));b=(lerp(p[0],q[0],v),lerp(p[1],q[1]+j,v));estela(f,a,b,20,(70,190,255),1.5*k);cv2.line(f,tuple(map(int,a)),tuple(map(int,b)),(215,245,255),4,cv2.LINE_AA)
    if int(t*24)%3: l=capa();luzp(l,p[0],p[1],150,(90,200,255),1.1*k);suma(f,l)
def tornado(f,x,y,t,alto=1300,ancho=560,k=1.):
    o=np.zeros((H//2,W//2),np.float32)
    for i in range(46):
        u=i/45;yy=y-alto*u;r=ancho*(.16+.5*u**1.3)*(1+.07*math.sin(t*9+i));cx=x+46*math.sin(t*5+u*5)*u;a0=(t*(1150-400*u)+i*67)%360;cv2.ellipse(o,(int(cx/2),int(yy/2)),(max(2,int(r/2)),max(1,int(r*.11))),0,a0,a0+130+60*math.sin(i*2.1),.35+.65*((i*7)%5)/4,1+(i%3),cv2.LINE_AA)
    m=cv2.GaussianBlur(o,(0,0),22);f[:]=np.clip(f*(1-.5*np.clip(cv2.resize(m,(W,H))*1.6,0,1)[...,None]*k)+cv2.resize(cv2.GaussianBlur(o,(0,0),1.1)+m*.9,(W,H))[...,None]*np.array([255,225,190])*k,0,255).astype(np.uint8)
def latigo(f,p,q,u,t):
    """trallazo: la punta llega a q cuando u=1"""
    p,q=np.array(p,float),np.array(q,float);s=np.linspace(0,1,70);am=230*(1-u);C_=p+(q-p)*(s*min(1,.25+.75*u))[:,None];C_[:,1]+=am*np.sin(s*7-u*7)*s-90*np.sin(s*math.pi)*(1-u*.6)
    for w,c in((16,(12,10,14)),(6,(110,60,90)),(2,(230,170,220))):
        for i in range(69): cv2.line(f,tuple(C_[i].astype(int)),tuple(C_[i+1].astype(int)),c,max(1,int(w*(1-.75*s[i]))),cv2.LINE_AA)
def zarpa(f,x,y,t,col,k=1.,z=1.):
    o=np.zeros((H//2,W//2),np.float32);u=eo(t/.12)
    for i in(-1,0,1): a=np.array([x-190*z+i*85*z,y-210*z]);b=a+np.array([300,430])*z*u;m=(a+b)/2+np.array([40,-20]);cv2.fillPoly(o,[np.array([a,m+[9*z,-7*z],b,m-[9*z,-7*z]])[:,:].astype(np.int32)//2],1.,cv2.LINE_AA)
    f[:]=np.clip(f+cv2.resize(cv2.GaussianBlur(o,(0,0),9)[...,None]*np.array(col)*1.6+o[...,None]*235,(W,H))*k*max(0,1-t/.55),0,255).astype(np.uint8)
def murcielagos(f,t,n=14,x=540,y=900,k=1.):
    r=np.random.default_rng(8)
    for i in range(n):
        a=r.uniform(0,6.28);v=r.uniform(.5,1.2);px=x+math.cos(a+t*.7*v)*(200+330*((t*v*.6+r.random())%1.3));py=y+math.sin(a+t*.9)*(170+430*((t*v*.5+r.random())%1.2));s=r.uniform(26,64);w=math.sin(t*19*v+i)*.55;Q=np.array([(-1,-.15-w),(-.55,-.05-w*.3),(-.16,-.10),(-.10,-.34),(0,-.20),(.10,-.34),(.16,-.10),(.55,-.05-w*.3),(1,-.15-w),(.62,.20-w*.2),(.34,.10),(0,.42),(-.34,.10),(-.62,.20-w*.2)]);cv2.fillPoly(f,[(Q*s+[px,py]).astype(np.int32)],(16,12,12),cv2.LINE_AA)
def humo_n(f,t,x,y,r_,k=.9):
    yy,xx=np.mgrid[0:H//8,0:W//8].astype(np.float32);n=V.ruido(W//8+200,H//8+200,40,5)[int(t*14)%190:,int(t*9)%190:][:H//8,:W//8];a=np.clip(np.exp(-((xx-x/8)**2+(yy-y/8)**2*.45)/(r_/8)**2)*1.5-n*.75,0,1)*k;a=cv2.resize(cv2.GaussianBlur(a,(0,0),2),(W,H))[...,None];f[:]=(f*(1-a)+np.array([20,14,14])*a).astype(np.uint8)
DASH={'golpe','sombra','garras','veloz'};PRO={'roca','escudo','lanza','flecha','flechas','puno'}
if D['at'][0]=='verde': D['at']=('puno','verde')
FIN=D.get('fin',dict(namor_aquaman='agua',ironman_batman='repulsor',linterna_vision='fotones',catwoman_widow='descarga',arrow_hawkeye='flecha',ironman_cyborg='repulsor',panther_peacemaker='morado',zod_doom='verde').get(ID,'golpe'))
def lanza_haz(f,tp,c,q,t,k=1.,g=1.):
    if tp=='haz':
        for dx in(-9,9): haz(f,(c.ojos[0]+dx*c.al/1000,c.ojos[1]),(q[0]+dx*1.4,q[1]),t+dx,CO['haz'],15*g,k,dx>0)
    elif tp=='trazos': trazos(f,c.mano,q,t,k=k)
    elif tp=='fuego': trazos(f,c.mano,q,t,14,k=k)
    elif tp=='agua':
        haz(f,c.mano,q,t,CO['agua'],95*g,k*.75);r=np.random.default_rng(3)
        for i in range(60): u=(r.random()+t*1.6)%1.;x=lerp(c.mano[0],q[0],u);y=lerp(c.mano[1],q[1],u)+r.normal(0,80);cv2.circle(f,(int(x),int(y)),int(r.uniform(4,17)),(250,240,205),2,cv2.LINE_AA)
    elif tp=='descarga': p=c.mano;[arco(f,p,(q[0],q[1]+r_),t,i,1.*k,(8,5,4)[i],(70,130,170)[i]) for i,r_ in enumerate((0,-60,70))];l=capa();luzp(l,*q,230,CO['descarga'],.7*k);suma(f,l)
    else:
        o=c.pecho if tp=='repulsor' and c.n=='iron_flota' else c.mano if c.n!='vision_flota' else (c.ojos[0],c.ojos[1]-.022*c.al);haz(f,o,q,t,CO[tp],(30 if tp!='cosmico' else 44)*g,k)
        if tp=='cosmico':
            for i,cc in enumerate(((60,60,255),(255,90,60),(60,255,90),(40,170,255),(255,60,200),(60,230,255))): a=t*5+i*1.047;l=capa();luzp(l,o[0]+math.cos(a)*120*g,o[1]+math.sin(a)*120*g,38*g,cc,1.5*k);suma(f,l)
# --------------------------- escenas
def caras(t,z=1.,k=1.):
    R=[]
    for X_,lado,cx in((A,-1,262),(B,1,818)):
        n=X_['cara'];ox,ey=ojo(n);al=np.clip(404/max(.12,pu(n)['pecho'][1]-ey),1500,2650)
        if n in CORT: al=max(al,1420/(1-ey))
        al*=X_.get('zc',1.);co=np.array(X_['bgr'],float);co=.62+.75*co/max(co);g=tinte(ar(t,1.2,.36 if lado<0 else .64,.47,bl=7,luz=.62,am=.5),.55,1.,tuple(co));fl=volt(n,lado);al*=z;o=1-ox if fl else ox;R.append(poder(g,n,t,al,cx+X_.get('dxc',0)-(o-.5)*al*asp(n),530+X_.get('dyc',0)+(1-ey)*al,k=k*(.45 if n.startswith('capmarvel') else .9),flip=fl,luz=(.84 if n.startswith('capmarvel') else LUZ.get(n,1.)**.6),sin=('haz','suelo','emoji','cinta','garras')+(('brillo',) if n.startswith('batman') else ())+(('ojos',) if n.startswith(('zod','superman','capmarvel')) else ()),somb=0))
    return R
def nombres(f,x=1.,za=1.,zb=1.):
    for X_,c0,c1,z in((A,-300,278,za),(B,1380,802,zb)): pinta(f,X_['n'],'anton',tam(X_['n'],500,138),lerp(c0,c1,x),230,(255,255,255),X_['col'],esc=z)
def s0(t,d):
    a,b=caras(t,1+.05*eio(t/d),min(1,.3+t*2));x=eo(t/.15);a=np.roll(a,-int((1-x)*600),1);b=np.roll(b,int((1-x)*600),1);f=mitad(a,b,t);k=t-.10
    if k>0: f=tembl(f,t,26*math.exp(-k*7));onda(f,540,960,k);choque(f,540,1010,t,.75*math.exp(-k*3.4));txt(f,'VS',540,1010,300,t=k,glow=(255,120,40),k0=2.3)
    nombres(f,x);return sub(f,0,t,1440)
def dos(f,t,pa,pb,h=1000,y=1690,ka=.5,kb=.5,la=1.,lb=1.,xa=262,xb=818,**k):
    L=[(A,-1,pa,xa,ka,la),(B,1,pb,xb,kb,lb)]
    if la>lb: L=L[::-1]
    for X_,s,n,x,kk,lu in L: f=fi(f,coloca(n,s,x,y,h),t,k=kk,luz=lu,**k)
    return f
def s1(t,d):
    l1,l2,l3,si=D['H'];te=orac(1,1)-.05;ab=eio((t-te)/.35);tm=pal(1,'cómic')-.05 if si and 'cómic' in TI.TX[1] else pal(1,'cruce')-.05 if si else .55*te
    f=E.lugar('dd_dos_tierras',t,lerp(1.25,1.05,eo(t/d)),.5,.5,px=50*t,bl=1.5,luz=.62) if si else ar(t+30,lerp(1.18,1.03,eo(t/d)),px=40*t,bl=3,luz=.66)
    f=dos(f,t,A['frente'],B['frente'],h=950,y=1530,xa=lerp(330,255,ab),xb=lerp(750,825,ab),ka=.5,kb=.5);f=P.sombra_txt(f,40,190,1040,470,.72)
    if t<te: tx(f,l1,540,265,160,(255,255,255),(255,120,40),t=t-.10);t>tm and tx(f,l2,540,418,100,(255,205,90),(150,80,0),t=t-tm)
    else:
        u=t-te;r=np.zeros((H//4,W//4),np.float32);cv2.ellipse(r,(135,210),(150,210),0,0,360,.16*eo(u/.3),-1);f=np.clip(f*(1-.28*eo(u/.4))+cv2.resize(cv2.GaussianBlur(r,(0,0),40),(W,H))[...,None]*np.array([20,20,235]),0,255).astype(np.uint8);f=tembl(f,t,14*math.exp(-u*5));tx(f,l3,540,345,165,(255,255,255),(255,30,20),t=u)
    return sub(f,1,t,1560)
PTS=[];_a=_b=0
for _t,_x,_y,_w in D['R']: PTS.append((_a,_b));_a+=_w=='A';_b+=_w=='B'
def sr(i):
    tit,va,vb,w=D['R'][i-2]
    def s(t,d):
        tb=orac(i,1)-.08;tr=orac(i,2)-.03;u=t-tb;v=t-tr;pa,pb=PTS[i-2];f=ar(t+4*i,lerp(1.02,1.12,t/d),cx=(.5,.44,.56)[i-2],px=(20,-50,45)[i-2]*t,bl=4,luz=.76);wA,wB=w in'AE',w in'BE';pre=u<0
        po=[('frente','frente'),('ataque','ataque'),('poder','poder')][i-2];na=A['frente'] if pre else A[po[0]] if wA else A['frente'];nb=B['frente'] if pre else B[po[1]] if wB else B['frente'];e=eo(u/.3) if u>0 else 0;hA=1000+(60*e if w=='A' else -60*e if w=='B' else 0);hB=1000+(60*e if w=='B' else -60*e if w=='A' else 0)
        L=[(A,-1,na,262,hA,wA),(B,1,nb,818,hB,wB)]
        if w=='A': L=L[::-1]
        for X_,s_,n,x,h,g in L: f=fi(f,coloca(n,s_,x-s_*(30*e if g and w!='E' else 0),1690,h),t,k=min(1,.3+t) if g else .3,luz=1. if g else lerp(1,.66,e),sin=('suelo',) if w!='E' else ())
        if u>0: f=tembl(f,t,11*math.exp(-u*6));onda(f,540 if w=='E' else 280 if w=='A' else 800,1050,u,(A if w=='A' else B)['bgr'])
        f=hud(f,1,1,pa+(v>0 and w=='A'),pb+(v>0 and w=='B'),en=eo(t/.3) if i==2 else 1.);res='EMPATE' if w=='E' else '+1 '+(A if w=='A' else B)['n'];f=ronda(f,i-1,tit,t,'',99,(0,0,0))
        if v>0: f=P.sombra_txt(f,60,1210,1020,1390,.5);tx(f,res,540,1300,120,(255,255,255) if w=='E' else (A if w=='A' else B)['col'],(20,20,20),t=v)
        return sub(medidor(f,u,va,vb) if u>0 else f,i,t,1480)
    return s
s2,s3,s4=sr(2),sr(3),sr(4)
def solo(f,X_,t,u,k=.8):
    n=X_['cara'];ox,ey=ojo(n);al=np.clip(330/max(.12,pu(n)['pecho'][1]-ey),1400,2200);al=max(al,1330/(1-ey)) if n in CORT else al;al*=1+.07*u;fl=volt(n,-1 if X_ is A else 1);o=1-ox if fl else ox;return poder(f,n,t,al,540-(o-.5)*al*asp(n),760+(1-ey)*al,k=k*(.45 if n.startswith('capmarvel') else 1),flip=fl,luz=(.84 if n.startswith('capmarvel') else LUZ.get(n,1.)**.6),sin=('haz','suelo','emoji','cinta','garras')+(('ojos',) if n.startswith('capmarvel') else ())+(('brillo',) if n.startswith('batman') else ()),somb=0)
def s5(t,d):
    l1,w1,l2,w2=D['W'];t2=orac(5,1)-.06;t1=pal(5,'ojo')+.42;seg=t>=t2;X_=(A if (w2 if seg else w1)=='A' else B);co=np.array(X_['bgr'],float);co=.6+.8*co/max(co);u=(t-t2)/(d-t2) if seg else t/t2
    f=tinte(ar(t+12,1.35,.42 if seg else .58,.47,bl=9,luz=.5),.5,1.,tuple(co))
    if seg and w2=='obj': obj(f,'escudo',540,930,lerp(700,830,eo(u)),-14+9*math.sin(t*1.3),(230,140,70))
    else: f=solo(f,X_,t,u,.9)
    f=P.sombra_txt(f,30,180,1050,470,.6);k=t-t2 if seg else t-t1
    if seg: f=tembl(f,t,15*math.exp(-k*6));tx(f,l2,540,335,165,(255,255,255),X_['col'],t=k)
    elif t<t1: txt(f,'¡OJO!',540,320,190,(255,205,90),(150,80,0),t=t-pal(5,'ojo'))
    else: f=tembl(f,t,8*math.exp(-k*6));tx(f,l1,540,335,150,(255,255,255),X_['col'],t=k)
    return sub(f,5,t,1540)
xG,xP=540+sG*268,540-sG*268
bar=lambda g,p:(g,p) if G is A else (p,g)
def hd(f,g,p,gg=None,gp=None,ko=0):
    va,vb=bar(g,p);ga,gb=bar(gg,gp);n=[1,1];n[0 if G is A else 1]+=ko;return hud(f,va,vb,n[0],n[1],ga=ga,gb=gb)
def pega_(f,tp,cP,q,t,u,durando):
    """u = segundos desde el impacto"""
    if tp in PRO:
        if u<0: u>-.34 and proy(f,tp,cP.mano,q,cl(1+u/.34),t)
        elif u<.5 and tp in('flecha',): explosion(f,q[0],q[1],u/.5)
    elif tp=='onda':
        if u>-.1:
            for dl in(0,.12,.24): onda(f,cP.x,1640,u+.1-dl,(150,230,190));polvo(f,lerp(cP.x,q[0],cl((u+.1)/.25)),1650,u+.1,.9)
    elif tp=='pulso':
        for dl in(0,.1,.2,.3): onda(f,*cP.pecho,(u+.15-dl)*.9,(255,210,90))
        if u>0: r=np.random.default_rng(int(t*14));[arco(f,(q[0]+r.uniform(-150,150),q[1]+r.uniform(-250,0)),(q[0]+r.uniform(-170,170),q[1]+r.uniform(0,420)),t,i,.9*durando,4,70) for i in range(5)]
    elif tp=='latigo':
        if -.25<u<.45: latigo(f,cP.mano,q,cl(1+u/.22) if u<0 else max(0,1-u/.45),t)
    elif tp=='garras': 0<=u<.55 and zarpa(f,*q,u,Pe['bgr'])
    elif tp=='veloz':
        if u>0:
            for j in range(3): w=(u*7+j*.33)%1;r=np.random.default_rng(int(u*7+j*.33)+j*50);choque(f,q[0]+r.uniform(-130,130),q[1]+r.uniform(-260,300),t,.17*(1-w)*durando,sem=j)
    elif tp in CO or tp=='fuego': u>-.06 and lanza_haz(f,tp,cP,q,t,durando*(.6 if math.hypot(q[0]-cP.mano[0],q[1]-cP.mano[1])<420 and tp=='cosmico' else 1),.55 if math.hypot(q[0]-cP.mano[0],q[1]-cP.mano[1])<420 and tp=='cosmico' else 1.)
def s6(t,d):
    tp=D['at'][0];tb=min(marca(6),d-1.15)-.05;u=t-tb;kk=(1-eio((t-d+.30)/.25)) if u>0 else 0;va=1. if u<.06 else lerp(1,.45,eo((u-.06)/.25));f=ar(t+16,lerp(1.0,1.10,eio(t/d)),bl=3,luz=.72)
    gp=eo(u/.14) if u>0 else 0;cG=coloca(G['frente'],sG,xG+sG*26*gp,1700,1000);x=xP;n=Pe['ataque'];al=1.
    if tp in DASH: a=cl((t-tb+.42)/.42)**2.4;x=lerp(xP,xG-sG*330,a) if u<0 else lerp(xG-sG*330,xP,eio((u-.45)/.5));n=Pe['dash'] if a>.05 and u<.5 else Pe['ataque']
    cP=coloca(n,sP,x,1700,1010);C['xP']=cP.mano[0];q=cG.pecho
    f=fi(f,cG,t,k=.45,luz=1+.3*kk)
    if tp=='veloz' and u>-.1:
        for j in range(5): r=np.random.default_rng(int(t*12)*7+j);c2=coloca(Pe['dash'],r.choice([-1,1]),q[0]+r.uniform(-230,230),1700+r.uniform(-60,30),980);f=fi(f,c2,t,k=.35,al=.40*max(.0,kk) if u>0 else .1,somb=0,sin=('rayos','part','luz'))
    if tp=='sombra' and abs(u)<.5: humo_n(f,t,x,1100,420,.8)
    f=fi(f,cP,t,k=min(1.2,.5+.5*t));pega_(f,tp,cP,q,t,u,kk)
    if u>0: choque(f,*q,t,(.3 if tp in('veloz','cosmico') else .8)*math.exp(-u*(1.6 if tp in CO else 4)));onda(f,*q,u);f=tembl(f,t,22*math.exp(-u*3.4)+(4*kk if tp in CO or tp=='veloz' else 0))
    f=hd(f,va,1,1 if 0<u<.75 else None);t1=orac(6,1)-.05
    if t<min(tb,t1+.9): tx(f,'SIMULACIÓN' if t<t1 else '¡PELEA!',540,500,175,(255,255,255),(236,52,40),t=t if t<t1 else t-t1)
    return sub(f,6,t,1500)
def s7(t,d):
    tc=pal(7,'cae')+.05;tl=orac(7,1);f=ar(t+21,1.1,.5+.07*sG,.55,bl=4,luz=.7)
    if t<tl:
        e=cl(t/tc)**2;r=lerp(18,82,e);f=f.copy();gira(f,G['frente'],sG,1000,540+sG*lerp(110,0,e),lerp(1050,1470,e),-sG*r,t,G);polvo(f,540,1620,t-tc);f=tembl(f,t,24*math.exp(-(t-tc)*6)) if t>tc else f
    else: u=t-tl;e=eo(u/.4);f=fi(f,coloca(G['poder'],sG,540,lerp(1750,1690,e),lerp(950,1230,eo(u/1.1))),t,k=eo(u/.45)*1.2);onda(f,540,1100,u,G['bgr']);polvo(f,540,1640,u+.15,.6);f=tembl(f,t,12*math.exp(-u*5))
    f=hd(f,.45,1);return sub(f,7,t,1500 if t<tl else 1520)
def s8(t,d):
    tp=D['at'][1];tl=.42*d;f=ar(t+25,1.08,.5-.08*sG,.5,bl=4,luz=.64);u=(t-tl)/(d-tl);h=1130
    if tp in DASH and u>0: h=lerp(1130,2100,u**2.2)
    c=coloca(Pe['poder'],sP,540,1720+(h-1130)*.75,h);f=cv2.GaussianBlur(f,(0,0),.1+5*u) if u>0 else f
    if tp=='sombra': humo_n(f,t,540,1000,620,.85*eo(t/.5))
    if tp=='tornado': tornado(f,540,1720,t,1500,lerp(300,1000,eo(t/d)),eo(t/.4))
    f=fi(f,c,t,k=1.15,luz=.95);C['xP']=c.mano[0]
    if tp=='sombra': murcielagos(f,t,18,540,900)
    if tp=='garras' and u>.25: zarpa(f,560,940,(u-.25)*(d-tl)*.8,Pe['bgr'],1.,1.9)
    if u>0:
        if tp in PRO:
            e=u**2.0;p=c.mano;q=(540+sG*130,1010);x,y=lerp(p[0],q[0],e),lerp(p[1],q[1],e)
            if tp=='roca': obj(f,'roca',x,y,lerp(260,1350,e),t*160,bl=2*e)
            elif tp=='escudo': obj(f,'escudo',x,y,lerp(220,1250,e),-t*700,(200,120,60))
            else: q=(540+sG*900,p[1]+140);proy(f,tp,p,q,cl(u*.9),t,1.5)
        elif tp in CO or tp=='fuego': lanza_haz(f,tp,c,(540+sG*620,1290),t,eo(u/.12),1.+.7*u)
        elif tp=='tornado': pass
        f=tembl(f,t,7+14*u)
    else: l=capa();luzp(l,*c.mano,260*eo(t/tl),CO.get(tp,Pe['bgr']),.30);suma(f,l)
    f=hd(f,.45,1) if u<.55 or tp not in('roca','escudo') else f;return sub(f,8,t,1500)
def s9(t,d):
    tp=D['at'][1];M_=D['M'];tf=min(marca(9),d-1.0)-.02;u=t-tf;ghost=M_=='INTANGIBLE';n={'CAPITÁN AMÉRICA':'cap_ultron','WONDER WOMAN':'wonder_escudo'}.get(G['n'],G['ataque'] if M_!='LO BLOQUEÓ' else G['cara']);x0=540+sG*190;z=lerp(1.,1.12,eio((u-.1)/max(.3,d-tf))) if u>0 else 1.
    f=ar((t if u<0 else tf+u*.12)+28,1.08*z,.5+.07*sG,.5,bl=4 if u<0 else 5,luz=.72 if u<0 else .56);f=tinte(f,lerp(1,.35,cl(u/.3)),1.05) if u>0 else f
    lad=-sG if False else sG;fl=None
    c=coloca(n,lad,x0,1710+40*(z-1)/.12,980*z)
    if n in('wonder_escudo','cap_ultron'): c=coloca(n,lad,x0,c.y,980*z)
    q=(c.mano[0]-sG*18,c.mano[1]) if not ghost else c.pecho
    if M_ in('LO APAGÓ','INMUNE','LO ABSORBIÓ'): q=(c.pecho[0]-sG*60,c.pecho[1])
    org=(540-sG*700,q[1]-150);o=Pos();o.mano=o.pecho=o.ojos=org;o.al=1100;o.n='';C['xP']=org[0]
    if u>0: f=fi(f,c,t,k=.95,al=.42+.12*math.sin(t*16) if ghost else 1.,sin=('suelo',) )
    else: f=fi(f,c,t,k=.6)
    if tp in PRO:
        if u<0: proy(f,tp,org,q,cl(t/tf)**1.3,t,1.15)
        elif M_ in('LA ROMPIÓ','LA PARTIÓ'):
            if tp=='roca':
                r=np.random.default_rng(4);w=u*.35+.10*eo(u/.1)
                for i in range(26): a=r.uniform(0,6.28);v=r.uniform(250,1100);obj(f,'roca',q[0]+math.cos(a)*v*w*1.6,q[1]+math.sin(a)*v*w*1.5+200*w*w,r.uniform(30,150),a*57+u*90*r.uniform(-1,1))
                polvo(f,q[0],q[1]+120,min(.8,u*.5+.15),.8)
            else: explosion(f,q[0]-sG*150,q[1]-40,u*.9+.12);[obj(f,'flecha',q[0]-sG*(150+190*w_*u),q[1]+(-90-240*u if w_<1 else 120+300*u)+500*u*u*.3,300,(35 if w_<1 else -50)+u*120*(1 if w_<1 else -1)) for w_ in(.5,1.)]
        else:
            if tp=='escudo': obj(f,'escudo',q[0]-sG*60-sG*70*u,q[1]-60-110*u,300*z,-t*120,(200,120,60))
            elif tp=='flecha': explosion(f,q[0]-sG*90,q[1],u*.9+.12)
            else: obj(f,'lanza',q[0]-sG*330*z,q[1],720*z,(0 if sG>0 else 180)+1.5*math.sin(t*50)*math.exp(-u*3))
            l=capa();luzp(l,*q,200,(200,230,255),.5);suma(f,l)
    elif tp in CO or tp=='fuego':
        fu=1. if u<0 else 1. if ghost else max(.0,1-cl((u-.5)/.35)) if M_ in('LO APAGÓ','LO ABSORBIÓ') else 1-.25*cl(u)
        if tp=='haz' and M_=='LO CONGELÓ': # Zod llega volando y queda quieto
            cz=coloca('zod_grito',sP,lerp(540-sG*800,540-sG*330,cl(t/tf)**1.5),1650,1000);fr=eo(u/.4) if u>0 else 0;f=fi(f,cz,t if u<0 else tf,k=.8,luz=1-.1*fr,tinte=(lerp(1,.75,fr),lerp(1,1.35,fr),lerp(1,.75,fr)),somb=0)
            if u>0:
                l=capa();luzp(l,cz.pecho[0],cz.pecho[1]+120,430*fr,CO['verde'],.55);suma(f,l)
                for j in range(3): cv2.ellipse(f,(int(cz.pecho[0]),int(cz.pecho[1]+60+150*j)),(int(235-20*j),60),0,(t*150+j*120)%360,(t*150+j*120)%360+270,(150,255,150),5,cv2.LINE_AA)
                haz(f,c.mano,(cz.pecho[0]+40,cz.pecho[1]),t,CO['verde'],14,.9*fr)
        else:
            q2=(540+sG*700,q[1]+40) if ghost else (lerp(org[0],q[0],cl(t/(tf*.8))),lerp(org[1],q[1],cl(t/(tf*.8)))) if u<0 else q;(ghost and u<0) and None
            lanza_haz(f,tp,o,q2 if not(ghost and u<0) else (lerp(org[0],q[0],cl(t/tf)),q[1]),t,fu,1.25)
            if u>0 and M_=='LO ABSORBIÓ': l=capa();luzp(l,*c.pecho,430,CO['morado'],.75*eo(u/.6));suma(f,l)
            if u>0 and M_=='INMUNE': [onda(f,*q,(u*1.3-.25*j)%.9,(255,90,200)) for j in range(3)]
    elif tp=='tornado': k_=1. if u<0 else max(0,1-u/.75);tornado(f,540-sG*lerp(420,150,cl(t/tf)),1720,t*(1 if u<0 else -1),1450,lerp(600,760,cl(t/tf))*(1+(u if u>0 else 0)),k_)
    elif tp in DASH:
        x=lerp(540-sG*900,540-sG*215,cl(t/tf)**1.5)
        if tp=='sombra': humo_n(f,t,x-sP*40,1050,430,.8*(1 if u<0 else max(.25,1-u)))
        if tp=='sombra' and u>0: murcielagos(f,tf+u*.15,10,540-sG*250,800)
        c2=coloca(Pe['dash'],sP,x-sG*40*eo(u) if u>0 else x,1700,980*z);f=fi(f,c2,t if u<0 else tf+u*.1,k=.8,luz=.95,somb=0);f=fi(f,c,t,k=.9) if u>0 else f
        q=(540-sG*10,c.pecho[1]+30)
        if tp=='garras' and u<.5 and u>-.1: zarpa(f,*q,u+.1,Pe['bgr'])
    if u>0: choque(f,*q,t,(.9 if not ghost else .3)*math.exp(-u*2.2));onda(f,*q,u);onda(f,*q,u-.14);f=tembl(f,t,26*math.exp(-u*5));f=P.sombra_txt(f,60,350,1020,520,.45);tx(f,M_,540,440,160,(255,255,255),G['col'],t=u-.18)
    else: f=tembl(f,t,8*cl(t/tf))
    f=hd(f,.45 if u<.1 or ghost else .28,1,.45 if .1<u<.6 and not ghost else None);return sub(f,9,t,1540)
vf=.45 if D['M']=='INTANGIBLE' else .28
def s10(t,d):
    tg=orac(10,0)+.42 if FIN=='golpe' else .50;tc=pal(10,'cae')+.10;u=t-tg;f=ar(t+33,1.05,px=60*sG*t,bl=4,luz=.72);w=cl((t-tg)/(tc-tg));pr=FIN in PRO
    if u<0: cP=coloca(Pe['frente'],sP,xP+sP*10,1700,1000);f=fi(f,cP,t,k=.4);q=cP.pecho
    else: q=(xP,1010)
    if FIN=='golpe':
        a=cl(t/tg)**2.6;cG=coloca(G['dash'],sG,lerp(540+sG*390,540+sG*70,a) if u<0 else lerp(540+sG*70,540+sG*240,eo(u/.5)),1690,1040)
    else: cG=coloca(G['ataque'],sG,xG,1690,1040);C['xP']=-9
    if u>=0: cx=lerp(xP,540-sG*35,w);cy=1180-230*math.sin(math.pi*min(1,w*.9+.1))+lerp(0,290,w**2);f=f.copy();gira(f,Pe['frente'],sP,1000,cx,cy,-sP*lerp(8,84,w),t,Pe)
    f=fi(f,cG,t,k=1.1 if u<.6 else .7)
    if FIN!='golpe':
        if pr: u<0 and u>-.3 and proy(f,FIN,cG.mano,q,cl(1+u/.3),t)
        elif -.07<u<.42: lanza_haz(f,FIN,cG,(q[0],q[1]),t,cl((u+.07)/.05)*(1-eio((u-.25)/.17)),.85)
    if u>=0:
        if FIN in('golpe','flecha'): 0<u<.5 and explosion(f,q[0]+sG*60,q[1],u/.5) if pr else None
        choque(f,540-sG*150,1010,t,(1.1 if FIN=='golpe' else .5)*math.exp(-u*5));onda(f,540-sG*150,1010,u,(200,225,255));polvo(f,540-sG*60,1630,t-tc);f=tembl(f,t,34*math.exp(-u*5)+(26*math.exp(-(t-tc)*6) if t>tc else 0))
    f=hd(f,vf,1. if u<0 else lerp(1,0,eo(u/.3)),None,1 if 0<u<.5 else None)
    if t>tc+.05: txt(f,'K.O.',540-sG*205,620,330,(255,255,255),(236,52,40),t=t-tc-.05,k0=2.2)
    return sub(f,10,t,1500 if u<0 else 1560)
def s11(t,d):
    co=np.array(G['bgr'],float);co=.75+.5*co/max(co);f=tinte(ar(t+37,1.22,.5,.44,bl=7,luz=.62),.8,1.,tuple(co));q=marca(11)-.05;f=solo(f,G,t,t/d,1.) if G.get('vic') else fi(f,coloca(G['poder'],sG,540,1860,lerp(1230,1310,eio(t/d))),t,k=1.15,sin=('suelo',));f=P.sombra_txt(f,60,330,1020,500,.5);txt(f,'GANADORA' if 'Ganadora' in TI.TX[11] else 'GANADOR',540,415,125,(255,205,90),(150,80,0),t=t)
    if t>q: f=P.sombra_txt(f,40,1190,1040,1430,.5);tx(f,G['n'],540,1310,215,(255,255,255),G['col'],t=t-q,k0=1.8);f=tembl(f,t,16*math.exp(-(t-q)*6))
    f=hd(f,vf,0,ko=1);return sub(f,11,t,1540)
def s12(t,d):
    l1,l2=D['F'];si='DC VS' in l1;f=E.lugar('dd_dos_tierras',t+8,lerp(1.05,1.2,t/d),.5,.5,px=-40*t,bl=3,luz=.5) if si else ar(t+41,lerp(1.2,1.05,t/d),px=-40*t,bl=5,luz=.55);f=fi(f,coloca(Pe['frente'],sP,xP+sG*20,1590,940),t,k=.35,luz=.62);f=fi(f,coloca(G['frente'],sG,xG-sG*40,1620,1000),t,k=.8);f=P.sombra_txt(f,40,210,1040,520,.66)
    tx(f,l1,540,290,140,(255,255,255),(255,120,40),t=t);u=t-max(.5,marca(12)-.6);u>0 and tx(f,l2,540,450,150,(255,205,90),(150,80,0),t=u);return sub(f,12,t,1640,tam=60)
def s13(t,d):
    a,b=caras(t+3,1.02+.03*t/d,.8);f=mitad(a,b,t);ta=marca(13,0);tb=TI.W[13][TI.TX[13].split().index('o')+1][0];tq=orac(13,2)-.1;nombres(f,1.,1+.16*math.sin(math.pi*cl((t-ta)/.45)),1+.16*math.sin(math.pi*cl((t-tb)/.45)))
    if t<tq: tx(f,'¿DE ACUERDO?',540,1230,150,(255,205,90),(150,80,0),t=t-.1)
    else: u=t-tq;im=P._capa(f);dd=ID_.Draw(im);dd.rounded_rectangle([130,1080,950,1330],36,fill=(10,12,18,228),outline=(255,196,92,255),width=4);dd.text((540,1145),'COMENTA EL PRÓXIMO DUELO',font=P._F(46),fill=(255,205,90,255),anchor='mm');dd.text((540,1245),'¿______  VS  ______?',font=P._F(64),fill=(255,255,255,255),anchor='mm');f=P._une(f,im,eo(u/.2),esc=1+.1*(1-eo(u/.25)))
    return sub(f,13,t,1470)
from PIL import ImageDraw as ID_
E_=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13]
def cuadro(i):
    t=i/FPS;s=max(k for k in range(14) if T0[k]<=t+1e-6);f=E_[s](t-T0[s],DU[s]);f=marca_agua(f.copy(),t);return acabado(f,i,grano=4.,vin=.45)
INI,FIN_C=18,TI.CORTE
if __name__=='__main__':
    o=sys.argv[1]
    if o=='hoja':   # 3 momentos por escena
        es=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(14);R=[]
        for s in es:
            K_=(.5,) if s==0 else (.30,.85) if s in(1,2,3,4,5,12,13) else (.25,.62,.9);R+=[cv2.resize(cuadro(min(FIN_C-1,max(INI,int((T0[s]+DU[s]*k)*FPS)))),(324,576),interpolation=cv2.INTER_AREA) for k in K_]
        while len(R)%7: R.append(R[0]*0)
        cv2.imwrite(f"q/{ID}{sys.argv[3] if len(sys.argv)>3 else ''}.jpg",np.vstack([np.hstack(R[i:i+7]) for i in range(0,len(R),7)]),[1,88])
    elif o=='tramos':   # rehace solo los cuadros con letrero en un cuerpo ya renderizado
        import sys as _s;k=int(_s.argv[2]);a,b=((294,438),(774,918))[k];cp=[cuadro(i) for i in range(0)];p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','slow','-qp','8','-pix_fmt','yuv420p',f'{ID}/t{k}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i).tobytes())
        p.stdin.close();p.wait()
    elif o=='escena':   # cuadros de las escenas a..b -> ID/e.mp4 (para rehace.sh)
        a,b=[int(math.ceil(T0[int(x)+q]*FPS-1e-6)) for x,q in zip(sys.argv[2:4],(0,1))];print(a,b);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','medium','-qp','8','-pix_fmt','yuv420p',f'{ID}/e.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i).tobytes())
        p.stdin.close();p.wait()
    elif o=='cuadros': cv2.imwrite(f'q/{ID}_k.jpg',np.hstack([cv2.resize(cuadro(int(float(x)*FPS)),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]))
    else:
        a,b=[int(INI+(FIN_C-INI)*float(x)) for x in sys.argv[2:4]];p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','slow','-b:v','18M','-maxrate','24M','-bufsize','36M','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i).tobytes())
        p.stdin.close();p.wait();print('LISTO',flush=True)
