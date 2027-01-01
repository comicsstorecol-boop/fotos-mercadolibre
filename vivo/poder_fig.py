"""poder_fig.py — CADA FIGURA CON SU PODER ATADO (pedido de Fernando, 31-dic-2026).
    from poder_fig import poder
    f = poder(f, 'thor_grito', t, alto=1300, x=540, y=1750)          # corto: energía completa
    f = poder(f, 'thor_grito', t, 1300, 540, 1750, nivel='largo')    # largo: medido
Sirve en vertical y horizontal (usa el tamaño del cuadro). La figura va como FOTO PLANA: la cara nunca se toca.
Recetas: poderes_fig.json (personaje -> efectos). Puntos de manos, ojos, pecho, pies y arma: puntos_fig.json."""
import cv2,numpy as np,math,json,os
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__));BI=os.path.join(AQ,'..','biblioteca','figuras')
RE=json.load(open(f'{AQ}/poderes_fig.json'));PU=json.load(open(f'{AQ}/puntos_fig.json'));S=math.sin;C=math.cos;TAU=math.tau
cl=lambda k:0. if k<0 else 1. if k>1 else k
eo=lambda k:1-(1-cl(k))**3
def _ru(w,h,e,s): r=np.random.default_rng(s).random((max(2,h//e+1),max(2,w//e+1))).astype(np.float32);return cv2.resize(r,(w,h),interpolation=cv2.INTER_CUBIC)
N1,N2,N3=_ru(1400,1400,70,21),_ru(1400,1400,30,22),_ru(1400,1400,13,23)
def ruta(n):
    if os.path.isabs(n): return n
    n=n[:-4] if n.endswith('.png') else n
    if n in PU: return f'{BI}/{n}.png'
    return next((f'{BI}/{k}.png' for k in PU if k.split('/')[-1]==n),None)
def clave(n): n=n[:-4] if n.endswith('.png') else n;return n if n in PU else next((k for k in PU if k.split('/')[-1]==n),n)
def receta(n):
    b=clave(n).split('/')[-1];g=clave(n).split('/')[0];q=b.split('_')
    for j in range(len(q),0,-1):
        r=RE.get('_'.join(q[:j]))
        if r is None: r=RE.get('_'.join(q[:j]).rstrip('0123456789'))
        if r is not None: return r
    return RE.get('*'+g,[])
@lru_cache(24)
def _fig(n):
    im=cv2.imread(ruta(n),-1);im=im if im.shape[2]==4 else np.dstack([im,np.full(im.shape[:2],255,np.uint8)]);P=max(8,im.shape[0]//60);im=cv2.copyMakeBorder(im,P,P,P,P,cv2.BORDER_CONSTANT,value=(0,0,0,0));a=im[...,3].astype(np.float32)/255;e=cv2.GaussianBlur(a,(0,0),max(.9,im.shape[0]/420));q=im.shape[0]/2600;return np.dstack([(im[...,:3]*a[...,None]).astype(np.uint8),im[...,3]]),cv2.Sobel(e,cv2.CV_32F,1,0)*2.6/max(.25,q)*.45,cv2.Sobel(e,cv2.CV_32F,0,1)*2.6/max(.25,q)*.45,P
class X: pass
def _luz(l,x,y,r,col,k=1.):   # l a 1/4
    R=int(r*.8)+3;x/=4;y/=4;h,w=l.shape[:2];a,b,c,d=max(0,int(x-R)),min(w,int(x+R)),max(0,int(y-R)),min(h,int(y+R))
    if b<=a or d<=c: return
    yy,xx=np.mgrid[c:d,a:b];q=((xx-x)**2+(yy-y)**2)/(max(r,2)/4)**2;l[c:d,a:b]+=((np.exp(-q*1.3)+.35*np.exp(-q*.35))*k)[...,None]*np.array(col,np.float32)
def _suma(f,l,k=1.): f[:]=np.clip(f+cv2.resize(l.astype(np.float32),(f.shape[1],f.shape[0]),interpolation=cv2.INTER_LINEAR)*k,0,255).astype(np.uint8)
def _c4(f): return np.zeros((f.shape[0]//4,f.shape[1]//4,3),np.float32)
def _c2(f): return np.zeros((f.shape[0]//2,f.shape[1]//2,3),np.float32)
def _brilla(f,l,s=6,g=1.5,k=1.): _suma(f,l+cv2.GaussianBlur(l,(0,0),s)*g,k)
def _mez(f,a,col): a=cv2.resize(a.astype(np.float32),(f.shape[1],f.shape[0]))[...,None];f[:]=np.clip(f*(1-a)+np.array(col,np.float32)*a,0,255).astype(np.uint8)
def _arco(l,p,q,r,gr,amp,col,br=1.):  # l a 1/2
    L=[np.array(p,float),np.array(q,float)];a=amp
    for _ in range(6): M=[];[M.extend([L[i],(L[i]+L[i+1])/2+r.normal(0,a/2,2)]) for i in range(len(L)-1)];L=M+[L[-1]];a*=.55
    o=np.array(L)/2;cv2.polylines(l,[o.astype(np.int32)],False,[float(c)*br for c in col],max(2,gr),cv2.LINE_AA);cv2.polylines(l,[o.astype(np.int32)],False,(255*br,)*3,1,cv2.LINE_AA)
def _fuego(m,t,n=18,paso=7,nz=1.): # m a 1/4 -> intensidad
    h,w=m.shape;ac=m*.75;o=int(t*170)%500;p=int(t*330)%600;A=N1[900-o-h//2:,:][:h,:w] if 900-o-h//2+h<=1400 else N1[:h,:w];B=N2[800-p:,100:][:h,:w] if 800-p+h<=1400 else N2[:h,100:100+w]
    N=(A*.55+B*.6)*nz
    for i in range(1,n): s=i*paso;sh=np.zeros_like(m);sh[:-s]=m[s:];d=5*S(t*9+i*.6)*i/8;sh=np.roll(sh,int(d),1);ac=np.maximum(ac,cv2.GaussianBlur(sh,(0,0),.6+i*.75)*(1-i/(n+1))*.98)
    return np.clip(cv2.GaussianBlur(ac,(0,0),1.6)*1.9-N*1.3,0,1)
RAMP=np.array([[0,0,0],[4,8,60],[10,40,170],[20,110,245],[70,190,255],[190,240,255],[245,252,255]],np.float32)
def _rampa(I,col):
    i=np.clip(I,0,.999)*6;k=i.astype(int);u=(i-k)[...,None];c=RAMP[k]*(1-u)+RAMP[k+1]*u
    if col is None: return c
    v=np.clip(I*1.5,0,1)[...,None];w=np.clip((I-.62)/.38,0,1)[...,None]**1.5*.55;return (np.array(col,np.float32)*(1-w)+255*w)*v
# ------------------------------------------------ efectos: at = detrás, de = delante
def llama_at(f,c,e):
    I=_fuego(c.m4,c.t,int(12+8*e.get('n',1)),max(4,int(c.alto/190)),1.05)*c.k;q=_rampa(I,None if e['col']==[] else c.col(e));q=cv2.GaussianBlur(q.astype(np.float32),(0,0),.8);a=np.clip(q.max(-1)/255,0,1)*.65;f[:]=np.clip(f*(1-cv2.resize(a,(f.shape[1],f.shape[0]))[...,None]),0,255).astype(np.uint8);_suma(f,q+cv2.GaussianBlur(q,(0,0),14)*.35)
def llama_de(f,c,e): part_de(f,c,dict(e,forma='brasa',n=26))
def humo_at(f,c,e,k=.8):
    m=cv2.GaussianBlur(cv2.dilate(c.m4,np.ones((9,9))),(0,0),7);h,w=m.shape;ac=m.copy();p=max(4,int(c.alto/170))
    for i in range(1,16): s=i*p;sh=np.zeros_like(m);sh[:-s]=m[s:];ac=np.maximum(ac,cv2.GaussianBlur(np.roll(sh,int(9*S(c.t*1.3+i*.45)*i/9),1),(0,0),1+i*.9)*(1-i/17))
    o=int(c.t*62)%560;n=N1[o:o+h,:w]*.5+N2[o//2+40:o//2+40+h,60:60+w]*.35+N3[o:o+h,200:200+w]*.15;a=np.clip(ac*1.7-n*1.25+.05,0,1)*k*c.k;col=np.array(c.col(e),np.float32);b=(n*1.25)[...,None];a_=cv2.resize(a,(f.shape[1],f.shape[0]))[...,None];b_=cv2.resize(b,(f.shape[1],f.shape[0]))[...,None];f[:]=np.clip(f*(1-a_)+col*(.35+.8*b_)*a_,0,255).astype(np.uint8);_suma(f,cv2.GaussianBlur(a,(0,0),16)[...,None]*col*.24)
def humo_de(f,c,e,k=.55):
    h,w=c.m4.shape;yy=np.arange(h)[:,None];xx=np.arange(w)[None];yb=c.y/4;b=np.exp(-((yy-yb)/(c.alto/4*.10))**2)*np.exp(-((xx-c.x/4)/(c.ancho/4*.75))**2);o=int(c.t*46)%560;n=N1[:h,o:o+w]*.6+N2[60:60+h,o:o+w]*.4;a=np.clip(b*1.9-n*1.2,0,1)*k*c.k;_mez(f,a,np.array(c.col(e))*.85)
def sombra_at(f,c,e):
    humo_at(f,c,dict(e,col=[14,12,20]),.95);l=np.zeros(f.shape[:2],np.uint8);r=np.random.default_rng(3);u=c.alto
    for i in range(9):
        a=r.uniform(-2.9,-.25);p=np.array(c.P('centro'),float);Q=[]
        for j in range(26): b=a+.55*S(c.t*(1.6+.4*r.random()*0)+i*1.7+j*.23)*j/16;p=p+np.array([C(b),S(b)])*u*.026;Q.append(p.copy())
        for j in range(25): cv2.line(l,tuple(int(v) for v in Q[j]),tuple(int(v) for v in Q[j+1]),255,max(2,int(u*.020*(1-j/26))),cv2.LINE_AA)
    a=(l/255.)[...,None]*.96*min(1,c.k+.2);g=cv2.GaussianBlur(l,(0,0),u*.004)/255.;col=np.array(c.col(e),np.float32);f[:]=np.clip(f+(g[...,None]*col*1.5)*c.k,0,255).astype(np.uint8);f[:]=(f*(1-a)+np.array([16,12,14])*a).astype(np.uint8)
def rayos_at(f,c,e): _rayos(f,c,e,1,3)
def rayos_de(f,c,e): _rayos(f,c,e,2,2)
def _rayos(f,c,e,sem,n):
    q=int(c.t*14);r=np.random.default_rng(q*13+sem);l=_c2(f);col=c.col(e);u=c.alto;fu=.35+.65*(S(c.t*7.3)*S(c.t*3.1+1)>-.1)
    for i in range(int(round(n*min(1,.4+c.k*.6)))):
        a=r.uniform(0,TAU);p=np.array(c.P('centro'))+[C(a)*c.ancho*.42,S(a)*u*.42];b=a+r.uniform(.45,1.1)*(1 if r.random()<.5 else -1);z=np.array(c.P('centro'))+[C(b)*c.ancho*.62,S(b)*u*.52];_arco(l,p,z,r,3,u*.10,col)
    if sem==1 and c.tiene('arma') and fu>.5: p=c.P('arma');_arco(l,p,(p[0]+r.uniform(-.3,.3)*u,-20),r,5,u*.22,col)
    if sem==2:
        for p in (c.L('arma') or c.L('manos')): [_arco(l,p,np.array(p)+r.normal(0,u*.075,2),r,2,u*.05,col) for _ in range(3)]
    _brilla(f,l,7,2.2,c.k*fu)
    if sem==1: g=_c4(f);_luz(g,*c.P('centro'),u*.62,col,.30*c.k*fu);_suma(f,g)
def manos_de(f,c,e):
    g=_c4(f);l=_c2(f);col=c.col(e);u=c.alto*e.get('r',1.);L=c.L('manos');r=np.random.default_rng(int(c.t*15))
    if L and (e.get('una') or (len(L)>1 and math.dist(L[0],L[1])<c.alto*.17)): L=[min(L,key=lambda q:q[1])]
    for j,p in enumerate(L):
        pu=1+.12*S(c.t*11+j)+.06*S(c.t*29);_luz(g,*p,u*.020,(255,252,245),.90*c.k*pu);_luz(g,*p,u*.060,col,.60*c.k*pu)
        for i in range(12): a=c.t*(2.2+i%3)+i*TAU/12+j;ra=u*(.035+.035*((c.t*.9+i*.37)%1));cv2.circle(l,(int((p[0]+C(a)*ra)/2),int((p[1]+S(a)*ra*.8)/2)),max(1,int(u*.0016)),[float(v) for v in col],-1,cv2.LINE_AA)
        if e.get('arcos',1): [_arco(l,p,np.array(p)+r.normal(0,u*.05,2),r,1,u*.03,col,.8) for _ in range(2)]
    _suma(f,g);_brilla(f,l,4,1.4,c.k)
def orbe_de(f,c,e):
    L=c.L('orbe') or c.L('manos')
    if not L: return
    p=np.mean(L,0) if not c.tiene('orbe') else L[0];g=_c4(f);l=_c2(f);col=c.col(e);u=c.alto*e.get('r',1.);pu=1+.08*S(c.t*13);R=u*.062*pu;_luz(g,*p,R*.50,(255,253,248),.95*c.k);_luz(g,*p,R*1.45,col,.62*c.k);_luz(g,*p,R*3.4,col,.13*c.k)
    for i in range(9): a=c.t*5+i*.7;cv2.ellipse(l,(int(p[0]/2),int(p[1]/2)),(int(R*(.6+.5*((i*.37+c.t)%1))),int(R*(.35+.25*(i%3)))),math.degrees(a)%360,0,130,[float(v)*.9 for v in col],2,cv2.LINE_AA)
    for i in range(22): w=((c.t*1.4+i*.217)%1);a=i*2.4;ra=R*(4.2*(1-w)+.4);cv2.line(l,(int((p[0]+C(a)*ra)/2),int((p[1]+S(a)*ra)/2)),(int((p[0]+C(a)*ra*1.12)/2),int((p[1]+S(a)*ra*1.12)/2)),[float(v)*w for v in col],2,cv2.LINE_AA)
    _suma(f,g);_brilla(f,l,4,1.5,c.k)
def ojos_de(f,c,e):
    g=_c4(f);col=c.col(e);u=c.alto;L=c.L('ojos');pu=.85+.15*S(c.t*5)
    for p in L: _luz(g,*p,u*.0048,(255,252,248),.55*c.k*pu);_luz(g,*p,u*.012,col,.50*c.k*pu)
    _suma(f,g)
def haz_de(f,c,e):
    L=c.L('ojos')
    if not L: return
    p=np.mean(L,0);d=e.get('dir') or c.dir_mirada();d=-d if c.flip and e.get('dir') else d;W=f.shape[1];q=(W+60 if d>0 else -60,p[1]+c.alto*e.get('cae',.10));l=np.zeros((f.shape[0]//2,W//2),np.uint8);pu=1+.15*S(c.t*40);cv2.line(l,(int(p[0]/2),int(p[1]/2)),(int(q[0]/2),int(q[1]/2)),255,max(3,int(c.alto*.011*pu)),cv2.LINE_AA);l=l.astype(np.float32)/255;col=np.array(c.col(e),np.float32);_suma(f,(l[...,None]*(col*.35+165)+cv2.GaussianBlur(l,(0,0),c.alto*.008)[...,None]*col*2.+cv2.GaussianBlur(l,(0,0),c.alto*.028)[...,None]*col*1.4)*c.k)
def brillo_de(f,c,e):
    u=((c.t*.42)%1)*1.9-.45;h,w=c.m4.shape;xx=np.arange(w)[None]*4-(c.x-c.ancho/2);yy=np.arange(h)[:,None]*4-(c.y-c.alto);s=xx/c.ancho+yy/c.alto*.35-u;b=np.exp(-(s/.045)**2)*.55+np.exp(-((s-.09)/.018)**2)*.35;_suma(f,(b*c.m4)[...,None]*np.array(c.col(e),np.float32)*.8*c.k)
    L=c.L('escudo') or c.L('arma') or c.L('pecho')
    for p in L[:1]:
        z=max(0,S(c.t*2.6))**6*c.k
        if z>.03: l=_c2(f);R=c.alto*.10*z;[cv2.line(l,(int((p[0]-C(a)*R*m)/2),int((p[1]-S(a)*R*m)/2)),(int((p[0]+C(a)*R*m)/2),int((p[1]+S(a)*R*m)/2)),(255,255,255),2,cv2.LINE_AA) for a,m in((0,1),(math.pi/2,1),(math.pi/4,.45),(-math.pi/4,.45))];_brilla(f,l,5,2.2,z);g=_c4(f);_luz(g,*p,c.alto*.05,c.col(e),.8*z);_suma(f,g)
def burbuja_de(f,c,e):
    h,w=c.m4.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);px,py=c.x,c.y-c.alto*.5;Rx=max(c.ancho*.62,c.alto*.40)/4;Ry=c.alto*.60/4;pu=1+.012*S(c.t*3);d=np.sqrt(((xx-px/4)/Rx)**2+((yy-py/4)/Ry)**2)/pu;n=N1[:h,int(c.t*40)%600:][:h,:w];b=np.clip(d,0,1)**7*(d<1)*(.55+.6*n);b+=np.exp(-((d-1)/.012)**2)*.7;b+=np.exp(-(((xx-px/4+Rx*.42)/(Rx*.22))**2+((yy-py/4+Ry*.62)/(Ry*.10))**2))*.30;_suma(f,b[...,None].astype(np.float32)*np.array(c.col(e),np.float32)*.85*c.k)
def aros_de(f,c,e):
    L=c.L('aro') or c.L('manos');l=_c2(f);col=c.col(e);u=c.alto
    for j,p in enumerate(L):
        R=u*e.get('r',.095);
        for q in (1.,.72): cv2.circle(l,(int(p[0]/2),int(p[1]/2)),int(R*q/2),[float(v)*.8 for v in col],2,cv2.LINE_AA)
        for s_,n in((1,4),(-1,3)):
            P=[(p[0]+C(c.t*1.6*s_+i*TAU/n)*R*.98,p[1]+S(c.t*1.6*s_+i*TAU/n)*R*.98) for i in range(n)];cv2.polylines(l,[(np.array(P)/2).astype(np.int32)],True,[float(v)*.55 for v in col],1,cv2.LINE_AA)
        for i in range(46): a=c.t*4+i*TAU/46;w=((c.t*2.3+i*.61)%1);r0=R*(1+.55*w);b=a+.35*w;cv2.line(l,(int((p[0]+C(b)*r0)/2),int((p[1]+S(b)*r0)/2)),(int((p[0]+C(b-.10)*r0*.985)/2),int((p[1]+S(b-.10)*r0*.985)/2)),[float(v)*(1-w) for v in col],1+(i%3==0),cv2.LINE_AA)
    _brilla(f,l,4,1.6,c.k)
def ondas_at(f,c,e):
    p=c.P(e.get('de','cabeza'));l=_c2(f);col=c.col(e)
    for i in range(6): u=(c.t*.55+i/6)%1;cv2.circle(l,(int(p[0]/2),int(p[1]/2)),int((c.alto*(.05+.75*u))/2),[float(v)*(1-u)**1.4*.85 for v in col],max(1,int(5*(1-u))),cv2.LINE_AA)
    _brilla(f,l,5,1.5,c.k)
def _cinta(f,c,e,cara):
    u=c.alto;n=90;col=np.array(c.col(e),np.float32);V=e.get('v',1.6);l=np.zeros((f.shape[0]//2,f.shape[1]//2,3),np.float32);A=np.zeros(l.shape[:2],np.float32);px,_=c.P('centro');z0=None
    for j in range(2):
        for i in range(n):
            q=i/n;a=q*TAU*e.get('vueltas',1.6)+c.t*V*2+j*math.pi;z=S(a)
            if (z>0)!=(cara>0): z0=None;continue
            R=c.ancho*.56*(.75+.35*S(q*math.pi));p=(px+C(a)*R,c.y-u*(.06+.90*q)+z*u*.045);g=u*.030*e.get('g',1.)*S(q*math.pi)**.6*(1+.25*S(q*22-c.t*9));s=np.array(p)/2
            if z0 is not None and z0[1]==i-1:
                b=(.55+.45*abs(z));cv2.line(A,tuple(int(v) for v in z0[0]),tuple(int(v) for v in s),b,max(2,int(g)),cv2.LINE_AA);w=np.array([0,-g*.30]);cv2.line(l,tuple(int(v) for v in z0[0]+w),tuple(int(v) for v in s+w),(255*b,)*3,max(1,int(g*.16)),cv2.LINE_AA)
            z0=(s,i)
    h,w=A.shape;nn=cv2.resize(N3[:h//2,int(c.t*90)%700:][:h//2,:w//2],(w,h));A=cv2.GaussianBlur(A,(0,0),1.6);a=np.clip(A*1.25-nn*.55,0,1)*c.k;l=l*np.clip(1.3-nn,0,1)[...,None]
    if e.get('luz'): _suma(f,a[...,None]*col+l*.55+cv2.GaussianBlur(a,(0,0),9)[...,None]*col*1.2)
    else: _mez(f,a*.82,col);_suma(f,l*.6*c.k+cv2.GaussianBlur(a,(0,0),9)[...,None]*col*.45)
def cinta_at(f,c,e): _cinta(f,c,e,-1)
def cinta_de(f,c,e): _cinta(f,c,e,1)
def velocidad_at(f,c,e):
    d=e.get('dir',-1)*(-1 if c.flip else 1);J=lambda z:cv2.copyMakeBorder(z,0,0,90,90,cv2.BORDER_CONSTANT,value=0);im=J(c.c);a=J(c.a);col=np.array(c.col(e),np.float32);v_=np.clip(np.linspace(0,8,a.shape[0]),0,1)[:,None].astype(np.float32);v_=v_*np.clip(np.linspace(8,0,a.shape[0]),0,1)[:,None].astype(np.float32);im=im*v_[...,None];a=a*v_
    for i in range(4,0,-1): k=.30*(1-i/5)*c.k;g=cv2.blur(im,(41,1))*.45+cv2.blur(a,(41,1))[...,None]*col*.55;_pega(f,g*k,cv2.blur(a,(41,1))*k,c.x+d*c.ancho*.13*i,c.y)
    l=_c2(f);r=np.random.default_rng(2)
    for i in range(34): y=c.y-c.alto*r.random();w=(c.t*(1.6+r.random())+r.random())%1;x=c.x+d*c.ancho*(.1+1.5*w);cv2.line(l,(int(x/2),int(y/2)),(int((x+d*c.alto*.13)/2),int(y/2)),[float(v)*(1-w)*.8 for v in col],1+(i%4==0),cv2.LINE_AA)
    _brilla(f,l,4,1.3,c.k)
@lru_cache(64)
def _emo(ch,s): L=Image.new('RGBA',(136,128),(0,0,0,0));ImageDraw.Draw(L).text((0,0),ch,font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109),embedded_color=True);return L.resize((s,s),Image.LANCZOS)
def _emoji(f,c,e,cara):
    L=e['que'];r=np.random.default_rng(5);n=int(14*min(1,.45+c.k*.55));W=f.shape[1]
    for i in range(n):
        q=r.random(5)
        if (i%4==0)!=(cara>0): continue
        s=int(c.alto*(.050+.040*q[0])*(1.25 if cara>0 else 1));u=(c.t*(.14+.10*q[1])+q[2])%1;sube=e.get('sube',0);lado=-1 if i%2 else 1;x=c.x+lado*(c.ancho*.45+c.alto*.16*q[3])+S(c.t*1.5+i)*c.alto*.03;y=c.y-c.alto*((u if sube else 1-u)*1.12-.04);im=np.asarray(_emo(L[i%len(L)],s).rotate(18*S(c.t*1.8+i*2),resample=Image.BICUBIC)).astype(np.float32)
        if e.get('sil'): im=np.dstack([np.zeros_like(im[...,:3])+np.array(e['sil'],np.float32),im[...,3]])
        a=im[...,3]/255*cl(S(math.pi*u)*3)*min(1,.35+c.k);_pega(f,im[...,2::-1]*a[...,None],a,x,y)
def emoji_at(f,c,e): _emoji(f,c,e,-1)
def emoji_de(f,c,e): _emoji(f,c,e,1)
def _part(f,c,e,cara):
    fo=e.get('forma','chispa');n=int(e.get('n',44)*min(1.2,.35+c.k*.65));r=np.random.default_rng(8+cara);l=_c2(f);so=np.zeros((*l.shape[:2],),np.float32);col=c.col(e);u=c.alto;baja=e.get('baja',0)
    for i in range(n):
        q=r.random(6);w=(c.t*(.22+.30*q[0])+q[1])%1;x=c.x+(q[2]-.5)*c.ancho*1.7+S(c.t*(1+q[3])*1.6+i)*u*.035;y=c.y-u*((1-w) if baja else w)*1.12+u*.04;al=S(math.pi*w)*(.45+.55*q[4]);p=(int(x/2),int(y/2));z=max(1,int(u*(.0016+.0034*q[5])));cc=[float(v)*al for v in col]
        if fo in('chispa','brasa'): d=u*(.006+.012*q[3]);cv2.line(l,p,(p[0]+int(S(i)*3),int((y+d)/2)),cc,max(1,z//2+1),cv2.LINE_AA)
        elif fo=='estrella': R=z*3*(.6+.4*S(c.t*8+i));[cv2.line(l,(int(p[0]-C(a)*R),int(p[1]-S(a)*R)),(int(p[0]+C(a)*R),int(p[1]+S(a)*R)),cc,1,cv2.LINE_AA) for a in(0,math.pi/2)];cv2.circle(l,p,max(1,z//2),(255*al,)*3,-1,cv2.LINE_AA)
        elif fo=='burbuja': cv2.circle(l,p,z*3,cc,1,cv2.LINE_AA);cv2.circle(l,(p[0]-z,p[1]-z),max(1,z//2),(230*al,)*3,-1,cv2.LINE_AA)
        elif fo in('petalo','hoja'): R=z*(3.2 if fo=='petalo' else 3.8);cv2.ellipse(so,p,(int(R),max(1,int(R*abs(S(c.t*2.4+i))*.55+1))),math.degrees(c.t*1.6+i*2)%360,0,360,min(1,al*1.4),-1,cv2.LINE_AA)
        else: cv2.circle(l,p,z,cc,-1,cv2.LINE_AA)
    if so.any(): _mez(f,cv2.GaussianBlur(so,(0,0),.7)*min(1,c.k+.25),col)
    if l.any(): _brilla(f,l,4,1.5,c.k)
def part_at(f,c,e): _part(f,c,e,-1)
def part_de(f,c,e): _part(f,c,dict(e,n=int(e.get('n',44)*.4)),1)
def garras_de(f,c,e):
    u=(c.t%1.7)/.42
    if u>2.4: return
    p=c.P('centro');l=_c2(f);col=c.col(e);k=eo(u);al=cl(2.4-u);R=c.alto*.40;d=1 if int(c.t/1.7)%2 else -1
    for i in(-1,0,1):
        o=i*c.alto*.062;a=np.array([p[0]-d*R*.62+o,p[1]-R*.72]);b=np.array([p[0]+d*R*.55+o,p[1]+R*.55]);P=[a+(b-a)*s+np.array([d*S(s*math.pi)*R*.13,0]) for s in np.linspace(0,k,18)]
        for j in range(17): cv2.line(l,tuple(int(v/2) for v in P[j]),tuple(int(v/2) for v in P[j+1]),[float(v)*al for v in col],max(1,int(c.alto*.0075*S(math.pi*(j+1)/18))),cv2.LINE_AA)
    _suma(f,np.minimum(l*1.4,255)*c.k);_suma(f,cv2.GaussianBlur(l,(0,0),6)*1.6*c.k)
def red_at(f,c,e):
    H,W=f.shape[:2];l=_c2(f);p=c.P('centro');q=(p[0],p[1]-c.alto*.12);n=15;k=eo(c.t/.7);R=max(W,H)*.75*k;an=[i*TAU/n+.13*S(i*3.) for i in range(n)];cc=[float(v)*.42 for v in c.col(e)]
    for a in an: cv2.line(l,(int(q[0]/2),int(q[1]/2)),(int((q[0]+C(a)*R)/2),int((q[1]+S(a)*R)/2)),cc,1,cv2.LINE_AA)
    for j in range(1,9):
        r=R*(j/9)**1.25
        for i in range(n):
            a,b=an[i],an[(i+1)%n]+(TAU if i==n-1 else 0);m=(a+b)/2;A=(q[0]+C(a)*r,q[1]+S(a)*r);B=(q[0]+C(b)*r,q[1]+S(b)*r);M_=(q[0]+C(m)*r*.90,q[1]+S(m)*r*.90);P=[((1-s)**2*A[0]+2*s*(1-s)*M_[0]+s*s*B[0],(1-s)**2*A[1]+2*s*(1-s)*M_[1]+s*s*B[1]) for s in np.linspace(0,1,7)];cv2.polylines(l,[(np.array(P)/2).astype(np.int32)],False,cc,1,cv2.LINE_AA)
    _brilla(f,l,2,.8,c.k)
def red_de(f,c,e):
    l=_c2(f);H,W=f.shape[:2];L=c.L('manos')
    if not L: return
    p=min(L,key=lambda q:q[1]);d=1 if p[0]>c.x else -1;q=(W+40 if d>0 else -40,p[1]-c.alto*.42);k=eo((c.t%2.2)/.25)
    for i in range(3): P=[(p[0]+(q[0]-p[0])*s*k+S(s*15+i*2.1)*c.alto*.006,p[1]+(q[1]-p[1])*s*k+C(s*15+i*2.1)*c.alto*.006) for s in np.linspace(0,1,40)];cv2.polylines(l,[(np.array(P)/2).astype(np.int32)],False,(235,235,235),1+(i==0),cv2.LINE_AA)
    _brilla(f,l,3,.7,min(1,c.k+.2))
def sentido_de(f,c,e):
    p=c.P('cabeza');l=_c2(f);R=c.alto*.115;col=c.col(e)
    for i in range(7):
        a=-math.pi/2+(i-3)*.42;P=[(p[0]+C(a)*(R+s*c.alto*.075)+C(a+1.57)*S(s*9-c.t*14)*c.alto*.008,p[1]+S(a)*(R+s*c.alto*.075)+S(a+1.57)*S(s*9-c.t*14)*c.alto*.008) for s in np.linspace(0,1,14)];cv2.polylines(l,[(np.array(P)/2).astype(np.int32)],False,[float(v) for v in col],2,cv2.LINE_AA)
    _brilla(f,l,4,1.4,c.k*(.6+.4*S(c.t*9)))
def cartas_de(f,c,e):
    L=c.L('orbe') or c.L('manos')
    if not L: return
    p=L[0];l=_c2(f);col=c.col(e);d=-1 if p[0]<c.x else 1;q=c.alto*.030
    for i in range(6):
        w=(c.t*.75+i/6)%1;x=p[0]+d*w*c.alto*.75;y=p[1]-S(w*math.pi*.8+i*.5)*c.alto*.20+(i%3-1)*c.alto*.05;a=c.t*7+i*1.3;co=abs(C(c.t*5+i))*.75+.25;R=np.array([[C(a),-S(a)],[S(a),C(a)]]);Q=(np.array([[-q*co,-q*1.45],[q*co,-q*1.45],[q*co,q*1.45],[-q*co,q*1.45]])@R.T+[x,y])/2;cv2.fillPoly(l,[Q.astype(np.int32)],[float(v)*(1-w)*.75 for v in col],cv2.LINE_AA);cv2.polylines(l,[Q.astype(np.int32)],True,(255*(1-w),)*3,1,cv2.LINE_AA);cv2.line(l,(int(x/2),int(y/2)),(int((x-d*c.alto*.10)/2),int(y/2)),[float(v)*(1-w)*.6 for v in col],3,cv2.LINE_AA)
    _brilla(f,l,6,1.7,c.k)
def _metal(f,c,e,cara):
    r=np.random.default_rng(11);p=c.P('centro');u=c.alto;m=np.zeros(f.shape[:2],np.uint8);g=np.zeros((*f.shape[:2],3),np.uint8);rock=e.get('roca')
    for i in range(26):
        q=r.random(6);a=c.t*(.5+.5*q[0])+i*TAU/26;z=S(a)
        if rock and cara>0 and abs(C(a))<.62: continue
        if (z>0)!=(cara>0): continue
        R=c.ancho*(.62+.35*q[1]);x=p[0]+C(a)*R;y=p[1]+((.05+q[2]*.50) if rock else (q[2]-.5)*.95)*u+z*u*.06+S(c.t*2+i)*u*.012;s=u*(.010+.022*q[3]**2)*(1+.3*z);k=3+int(q[4]*4);th=c.t*2*(q[5]-.5)+i;Q=[(x+C(th+j*TAU/k)*s*(1 if rock else (1.7 if j%2 else .7)),y+S(th+j*TAU/k)*s*(.8)) for j in range(k)];b=90+110*q[2]+40*z;co=(b*.55,b*.62,b*.72) if rock else (b*1.02,b,b*.95);cv2.fillPoly(g,[np.array(Q,np.int32)],co,cv2.LINE_AA);cv2.fillPoly(m,[np.array(Q,np.int32)],255,cv2.LINE_AA);cv2.line(g,tuple(int(v) for v in Q[0]),tuple(int(v) for v in Q[1]),(255,255,255),1,cv2.LINE_AA)
    a=(m/255.)[...,None]*min(1,c.k+.25);f[:]=(f*(1-a)+g*a).astype(np.uint8);_suma(f,cv2.GaussianBlur(cv2.resize(m,(f.shape[1]//4,f.shape[0]//4),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),4)[...,None]*np.array(c.col(e),np.float32)*.9*c.k)
def metal_at(f,c,e): _metal(f,c,e,-1)
def metal_de(f,c,e): _metal(f,c,e,1)
def reactor_de(f,c,e):
    g=_c4(f);col=c.col(e);pu=1+.10*S(c.t*9)+.05*S(c.t*23);u=c.alto
    for p in c.L('pecho'): _luz(g,*p,u*.013,(255,250,240),.85*c.k*pu);_luz(g,*p,u*.05,col,.36*c.k*pu)
    _suma(f,g)
def propulsor_at(f,c,e):
    g=_c4(f);u=c.alto
    for p in c.L('pies'):
        fl=u*.22*(1+.12*S(c.t*61+p[0])+.08*S(c.t*97))
        for i in range(15): q=i/15;cc=np.array([255,235,215])*(1-q)**1.2+np.array([30,110,255])*q;_luz(g,p[0]+S(c.t*50+i)*2*q,p[1]+u*.03+fl*q,max(5,u*.018*(1-q*.6)*(1+.8*S(math.pi*min(1,q*1.6)))),cc,.42*c.k*(1-q)**.6)
    _suma(f,g)
def tamano_at(f,c,e):
    for i,s in enumerate((1.34,1.17,.82)): k=(.10+.12*max(0,S(c.t*3-i*1.1)))*c.k;w=int(c.a.shape[1]*s),int(c.a.shape[0]*s);a=cv2.resize(c.a,w);_pega(f,a[...,None]*np.array(c.col(e),np.float32)*k,a*k,c.x+(0 if s<1 else 0),c.y)
def tamano_de(f,c,e):
    s=.15+.02*S(c.t*4);a=cv2.resize(c.a,(max(2,int(c.a.shape[1]*s)),max(2,int(c.a.shape[0]*s))),interpolation=cv2.INTER_AREA);q=cv2.resize(c.c,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA);L=c.L('manos');p=min(L,key=lambda q:q[1]) if L else c.P('cabeza');_pega(f,q,a,c.x+c.ancho*.58,c.y);g=_c4(f);_luz(g,c.x+c.ancho*.58,c.y-c.alto*s*.5,c.alto*.09,c.col(e),.35*c.k);_suma(f,g)
def comic_at(f,c,e):
    H,W=f.shape[:2];h,w=H//2,W//2;p=c.P('centro');yy,xx=np.mgrid[0:h,0:w].astype(np.float32);dx,dy=xx-p[0]/2,yy-p[1]/2;a=np.arctan2(dy,dx);d=np.hypot(dx,dy);R=max(c.alto*.36,min(c.ancho*.40,W*.30))*(1+.05*S(c.t*3));b=(np.sin(a*14+c.t*.9)>0)*np.clip((R*1.35-d)/(R*.5),0,1);pic=R*.62*(1+.22*np.abs(((a*16/TAU+c.t*.10)%1)*2-1));est=np.clip((pic-d*.9)/2+.5,0,1);col=np.array(c.col(e),np.float32);c2=np.array(e.get('col2',[255,255,255])[::-1],np.float32);_mez(f,b*.40*c.k,c2);_mez(f,np.clip((pic*1.035+4-d*.9)/2+.5,0,1)*.95*min(1,c.k+.1),(20,18,26));dot=((np.sin(xx*.33)*np.sin(yy*.33))>.35)*np.clip((d*.9/pic-.45)*1.7,0,1);A=cv2.resize(est,(W,H))[...,None]*min(1,c.k+.1);Q=cv2.resize((col*(.86-dot[...,None]*.14)).astype(np.float32),(W,H));f[:]=(f*(1-A)+Q*A).astype(np.uint8)
# --- acabado de cine para Los Simpson (pedido de Fernando 31-dic-2026: el estallido plano quedaba por debajo)
def luz_at(f,c,e):
    """contraluz con rayos volumetricos y charco de luz en el piso"""
    h,w=c.m4.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);px,py=c.x/4,(c.y-c.alto*.62)/4;u=c.alto/4;dx,dy=xx-px,yy-py;d=np.hypot(dx,dy*.9);a=np.arctan2(dy,dx);r=np.zeros_like(a)
    for n,v,k in((9,.22,.5),(17,-.15,.32),(31,.09,.18)): r+=k*(.5+.5*np.sin(a*n+c.t*v*6+S(n)*9))**2
    o=int(c.t*26)%600;ne=N1[o:o+h,:w]*.6+N2[40:40+h,o:o+w]*.4;b=np.exp(-(d/(u*.42))**2)*.62+np.exp(-(d/(u*.95))**1.6)*r*(.35+.9*ne)*.85;su=np.exp(-((xx-px)/(c.ancho/4*.95))**2-((yy-c.y/4)/(u*.045))**2)*.75;col=np.array(c.col(e),np.float32);b=cv2.GaussianBlur(b.astype(np.float32),(0,0),1.5);_suma(f,((b*(.9+.1*S(c.t*4))+su)[...,None]*(col*.85)+np.exp(-(d/(u*.24))**2)[...,None]*34)*c.k*.72)
def neon_at(f,c,e):
    """aro de neon detras, con reflejo en el piso"""
    l=_c2(f);co=c.col(e);c2=tuple(e.get('col2',[255,90,200])[::-1]);R=c.alto*.44;x,y=c.x,c.y-c.alto*.58;pa=1-.18*(S(c.t*31)*S(c.t*7)>.55);k=eo(c.k*1.2)
    for r_,cc,g,a0 in((R,co,9,c.t*40),(R*.86,c2,5,-c.t*55)):
        for j in range(3): cv2.ellipse(l,(int(x/2),int(y/2)),(int(r_/2),int(r_/2)),a0%360,j*120,j*120+104*k,[float(v)*pa for v in cc],g,cv2.LINE_AA);cv2.ellipse(l,(int(x/2),int(y/2)),(int(r_/2),int(r_/2)),a0%360,j*120,j*120+104*k,(255*pa,)*3,max(1,g//3),cv2.LINE_AA)
    g=cv2.GaussianBlur(l,(0,0),7)*1.5+cv2.GaussianBlur(l,(0,0),34)*2.2;q=l+g;ys=int(c.y/2);n=min(ys,q.shape[0]-ys);re=np.zeros_like(q);re[ys:ys+n]=cv2.GaussianBlur(q[ys-n:ys][::-1],(0,0),sigmaX=5,sigmaY=12)*np.linspace(.34,0,n)[:,None,None];_suma(f,np.minimum(q,255)*c.k+re*c.k)
@lru_cache(128)
def _juguete(ch,s):
    """emoji con volumen: canto, brillo y sombra, para que parezca objeto y no calcomania"""
    im=np.asarray(_emo(ch,s)).astype(np.float32);P=s//4;a=cv2.copyMakeBorder(im[...,3]/255,P,P,P,P,cv2.BORDER_CONSTANT,value=0);c=cv2.copyMakeBorder(im[...,2::-1],P,P,P,P,cv2.BORDER_REPLICATE)*a[...,None];n=max(3,s//14);ea=np.zeros_like(a);ec=np.zeros_like(c)
    for i in range(n,0,-1): M=np.float32([[1,0,i*.75],[0,1,i*.9]]);b=cv2.warpAffine(a,M,a.shape[::-1]);z=cv2.warpAffine(c,M,a.shape[::-1])*(.34+.16*(1-i/n));ec=ec*(1-b[...,None])+z;ea=np.maximum(ea,b)
    h=cv2.GaussianBlur(a,(0,0),s*.045);gx=-cv2.Sobel(h,cv2.CV_32F,1,0)-cv2.Sobel(h,cv2.CV_32F,0,1);br=np.clip(-gx*3.2,0,1);so=np.clip(gx*2.6,0,1);c=c*(1-.45*so[...,None])+255*.55*br[...,None]*a[...,None];return np.clip(ec*(1-a[...,None])+c,0,255),np.maximum(ea,a)
def _props(f,c,e,cara):
    L=e['que'];r=np.random.default_rng(12);n=9 if cara<0 else 3;lz=np.array(c.col(e),np.float32)
    for i in range(n):
        q=r.random(6);s=int(c.alto*((.075+.050*q[0]) if cara<0 else (.13+.05*q[0])));w=c.t*(.55+.3*q[1])+i*2.1;lado=-1 if i%2 else 1;x=c.x+lado*(c.ancho*.5+c.alto*(.05+.16*q[2]))+S(w)*c.alto*.018;x=min(f.shape[1]-s*(.62+.25*q[3]),max(s*(.62+.25*q[3]),x)) if cara<0 else (s*.20 if lado<0 else f.shape[1]-s*.20)+S(w)*s*.1;y=c.y-c.alto*(.12+.86*((i//2+.5*q[3]+.2)/(n/2+.3)))+C(w*1.1)*c.alto*.022
        im,a=_juguete(L[i%len(L)],s);z=abs(C(w*.8+i))*.35+.65;M=cv2.getRotationMatrix2D((im.shape[1]/2,im.shape[0]/2),14*S(w*.9+i),1);M[0]*=z;M[0,2]+=im.shape[1]*(1-z)/2;im=cv2.warpAffine(im,M,im.shape[1::-1]);a=cv2.warpAffine(a,M,a.shape[::-1]);b=s*.10 if cara>0 else s*.045*(q[4]>.62)
        if b>1: im=cv2.GaussianBlur(im,(0,0),b);a=cv2.GaussianBlur(a,(0,0),b)
        k=min(1,c.k+.15)*(.92 if cara<0 else .86);im=im*(.80+.20*lz/255);_pega(f,im*k,a*k,x,y+im.shape[0]/2)
def props_at(f,c,e): _props(f,c,e,-1)
def props_de(f,c,e): _props(f,c,e,1)
def suelo_at(f,c,e):
    l=_c2(f);col=c.col(e);y=c.y-c.alto*.015
    for i in range(4): u=(c.t*.8+i/4)%1;cv2.ellipse(l,(int(c.x/2),int(y/2)),(int(c.ancho*(.25+.85*u)/2),int(c.alto*(.02+.06*u)/2)),0,0,360,[float(v)*(1-u) for v in col],max(1,int(4*(1-u)))+1,cv2.LINE_AA)
    _brilla(f,l,6,1.6,c.k);_metal(f,c,dict(e,roca=1),-1)
def suelo_de(f,c,e): _metal(f,c,dict(e,roca=1),1)
def _pega(f,c,a,x,y):
    h,w=a.shape[:2];x0,y0=int(round(x-w/2)),int(round(y-h));X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(f.shape[1],x0+w),min(f.shape[0],y0+h)
    if X1<=X0 or Y1<=Y0: return
    s=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0));r=f[Y0:Y1,X0:X1];f[Y0:Y1,X0:X1]=np.clip(r*(1-a[s][...,None])+c[s],0,255).astype(np.uint8)
NIV={'corto':1.,'largo':.5,'calma':.28}
def poder(f,n,t,alto,x,y,k=1.,nivel='corto',flip=False,luz=1.,tinte=(1,1,1),somb=.55,solo=None,sin=(),contraluz=True):
    """x = centro, y = pies (px). k sube o baja la fuerza; solo/sin = elegir efectos por nombre."""
    f=f.copy();im,gx,gy,P=_fig(clave(n));gx,gy=gx,gy
    if flip: im,gx,gy=im[:,::-1],-gx[:,::-1],gy[:,::-1]
    h0,w0=im.shape[:2];e=alto/(h0-2*P);w,h=max(2,int(w0*e)),max(2,int(h0*e));it=cv2.INTER_AREA if e<1 else cv2.INTER_CUBIC;q=cv2.resize(im,(w,h),interpolation=it).astype(np.float32);a=np.clip(q[...,3]/255,0,1);col=np.clip(q[...,:3],0,255)
    c=X();c.t=float(t);c.alto=float(alto);c.x=float(x);c.y=float(y);c.k=k*NIV.get(nivel,1.);c.flip=flip;D=PU.get(clave(n),{});b=D.get('caja',[0,0,1,1]);c.ancho=max((b[2]-b[0])*(w0-2*P)*e,alto*.28);iw,ih=(w0-2*P)*e,(h0-2*P)*e;yb=y+P*e
    def pt(p): u=1-p[0] if flip else p[0];return (x-iw/2+u*iw,y-ih+p[1]*ih)
    def L(z):
        if z=='cabeza': return [pt(np.mean(D['ojos'],0))] if 'ojos' in D else [pt(((b[0]+b[2])/2,b[1]+.09))]
        if z=='boca': p=L('cabeza')[0];return [(p[0],p[1]+alto*.035)]
        v=D.get(z)
        if v is None: return [pt(((b[0]+b[2])/2,(b[1]+b[3])/2))] if z=='centro' else [pt(((b[0]+b[2])/2,b[1]+.3*(b[3]-b[1])))] if z=='pecho' and e else []
        return [pt(p) for p in v] if isinstance(v[0],list) else [pt(v)]
    c.L=L;c.P=lambda z:(L(z) or L('centro'))[0];c.tiene=lambda z:z in D;c.c,c.a=col,a;c.col=lambda r:tuple(r['col'][::-1]) if r.get('col') else (60,150,255)
    def mira():
        p=L('ojos');return 1 if not p or np.mean(p,0)[0]<=f.shape[1]/2 else -1
    c.dir_mirada=mira;c.x+= ((b[0]+b[2])/2-.5)*iw*(-1 if flip else 1);m=np.zeros(f.shape[:2]+(3,),np.uint8);_pega(m,np.repeat(a[...,None]*255,3,2),a,x,yb);c.m4=cv2.resize(m[...,0],(f.shape[1]//4,f.shape[0]//4),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    R=[r for r in receta(n) if (solo is None or r['fx'] in solo) and r['fx'] not in sin]
    if somb: s=np.zeros((f.shape[0]//4,f.shape[1]//4),np.float32);cv2.ellipse(s,(int(c.x/4),int((y-alto*.01)/4)),(int(c.ancho*.42/4),max(2,int(alto*.018/4))),0,0,360,1,-1);_mez(f,cv2.GaussianBlur(s,(0,0),alto/240+1)*somb,(0,0,0))
    G=globals()
    for r in R:
        g=G.get(r['fx']+'_at')
        if g: g(f,c,r)
    co=np.array(next((c.col(r) for r in R if r.get('col')),(150,150,150)),np.float32)
    if any(r['fx']=='comic' for r in R): co=np.array((70,70,70),np.float32)
    v=np.linspace(1.05,.84,h,dtype=np.float32)[:,None,None];z=col*np.array(tinte,np.float32)*luz*v
    if clave(n).startswith('simpsons'): z=z*.80;z=np.where(z>150*a[...,None],150*a[...,None]+(z-150*a[...,None])*.62,z)   # plastico amarillo y blanco: que no se queme
    if contraluz: gr=np.clip(np.abs(cv2.resize(gx,(w,h)))+np.maximum(0,cv2.resize(gy,(w,h)))*.4,0,1);z=z+(gr*a)[...,None]*co*.60*min(1,c.k+.25)
    _pega(f,np.clip(z,0,255*np.maximum(a,.02)[...,None]+40*a[...,None]),a,x,yb)
    for r in R:
        g=G.get(r['fx']+'_de')
        if g: g(f,c,r)
    return f
