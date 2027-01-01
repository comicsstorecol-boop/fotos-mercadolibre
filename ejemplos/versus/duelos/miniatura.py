"""miniatura.py v2 — portada PREMIUM 1080x1920 (pedido de Fernando, 31-dic-2026): fondo nítido destruido, humo, escombros, grieta de energía,
VS y textos de metal 3D (todo en Anton), letrero de marca pequeño. DUELO=id python3 miniatura.py [salida.jpg]
Todo lo importante va entre y=240 y y=1600: no lo corta la cuadrícula 3:4 ni lo tapan los botones del Reel."""
import sys,os
from duelo import *
import duelo;ID=duelo.ID
from PIL import Image,ImageDraw as ID2,ImageFont
AN='/home/claude/vs/f/anton.ttf'
FR=dict(superman_thor=('CHOQUE DE','DIOSES'),hulk_superman=('PELEA DE','TITANES'),ironman_batman=('GUERRA DE','GENIOS'),batman_capitan=('DUELO DE','LEYENDAS'),flash_quicksilver=('¿QUIÉN ES','MÁS RÁPIDO?'),namor_aquaman=('GUERRA EN','EL OCÉANO'),thanos_doomsday=('EL FIN DEL','UNIVERSO'),wonder_capitana=('DUELO DE','GUERRERAS'),zod_doom=('¿QUIÉN SE','ARRODILLA?'),linterna_vision=('PODER SIN','LÍMITES'),catwoman_widow=('DUELO','LETAL'),arrow_hawkeye=('NINGUNO','FALLA'),ironman_cyborg=('GUERRA DE','MÁQUINAS'),panther_peacemaker=('SOLO UNO','ES REY'),arrow_capitan=('FLECHA VS','ESCUDO'))
# luz principal y color de chispas de cada uno
LZ={'HULK':((70,255,50),(190,255,60)),'SUPERMAN':((60,120,255),(255,50,40)),'THOR':((90,180,255),(255,215,120)),'IRON MAN':((255,60,35),(255,190,70)),'BATMAN':((95,135,215),(255,200,60)),'CAPITÁN AMÉRICA':((60,125,255),(255,70,60)),'FLASH':((255,60,30),(255,215,60)),'QUICKSILVER':((70,190,255),(210,240,255)),'NAMOR':((255,165,50),(70,255,190)),'AQUAMAN':((40,210,235),(255,190,70)),'THANOS':((165,80,255),(255,190,70)),'DOOMSDAY':((80,255,70),(200,255,120)),'WONDER WOMAN':((255,70,55),(255,200,70)),'CAPITANA MARVEL':((255,185,40),(255,90,50)),'GENERAL ZOD':((255,50,40),(255,140,60)),'DOCTOR DOOM':((70,255,90),(190,255,120)),'LINTERNA VERDE':((60,255,90),(190,255,190)),'VISIÓN':((255,195,45),(255,80,80)),'CATWOMAN':((165,80,255),(230,170,255)),'BLACK WIDOW':((255,50,45),(90,190,255)),'GREEN ARROW':((70,240,80),(255,215,110)),'HAWKEYE':((165,80,255),(255,160,220)),'CYBORG':((60,195,255),(255,70,60)),'BLACK PANTHER':((150,85,255),(215,190,255)),'PEACEMAKER':((255,65,45),(90,150,255))}
if ID=='batman_capitan': LZ['BATMAN']=((255,180,50),(255,225,140))
ESCA=dict(thor_grito=1.08,thanos_comic=1.0,hulk_ruge=1.20,thanos_pie=1.10,doomsday_kryptonita=1.0,cap_avengers=1.06,iron_alas=.96,peacemaker_grito=.95,hawkeye_corre=.96,arrow_capucha=.95)   # cabezas del mismo tamaño
# foto especial solo para la portada (las de baja calidad se deforman al ampliarlas): nombre -> (foto, punto de los ojos, pecho_y, borde a recortar en px)
FOTO={'THOR':('thor_grito',(.572,.281),.450,4,True),'THANOS':('thanos_comic',(.502,.064),.235,2)}
R_=np.random.default_rng(12)
b_=lambda c:np.array(c[::-1],np.float32)
def fbm(w,h,e0,s,n=5):
    r=np.random.default_rng(s);o=np.zeros((h,w),np.float32);a=1.;t=0
    for i in range(n): e=max(2,int(e0/2**i));q=r.random((h//e+3,w//e+3)).astype(np.float32);o+=cv2.resize(q,(w+2*e,h+2*e),interpolation=cv2.INTER_CUBIC)[:h,:w]*a;t+=a;a*=.52
    return o/t
def lado(): # grieta: x de la frontera para cada y
    r=np.random.default_rng(sum(map(ord,ID)));ys=np.arange(-20,H+40,46);b=612-(ys/H)*150;x=b+r.normal(0,23,len(ys))+np.where(np.arange(len(ys))%2,15,-15);return np.interp(np.arange(H),ys,x),ys,x
def fondo(t=0):
    im=cv2.imread(f"/home/claude/vs/img/{D['fondo']}.png");h,w=im.shape[:2];e=max(H*1.06/h,W*1.10/w);im=cv2.resize(im,None,fx=e,fy=e,interpolation=cv2.INTER_LANCZOS4);h,w=im.shape[:2];im=im[int((h-H)*.35):,(w-W)//2:][:H,:W]
    return np.clip(im.astype(np.float32)*1.35-.35*cv2.GaussianBlur(im,(0,0),2.2),0,255)
def grado(f,c,k=.62):
    """baña el fondo con la luz del personaje sin perder detalle"""
    l=(f@np.array([.114,.587,.299],np.float32))/255;l=np.clip((l-.03)*1.15,0,1);c=b_(c)/255;du=(l[...,None]**(1.25-.55*c))*255*(.35+.75*c);return f*(1-k)*.85+du*k
def figura2(n,cx,ya,lz,lado_,foto=None):
    if foto: n=foto[0]
    im=PF._fig(PF.clave(n))[0];P0=PF._fig(PF.clave(n))[3];ox,ey=foto[1] if foto else ojo(n);h0,w0=im.shape[:2]
    if foto:   # limpia el borde del recorte
        im=im.copy();k=foto[3];z=cv2.erode(im[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,2*k+1)));im[...,3]=cv2.GaussianBlur(z,(0,0),1.2)
    al=np.clip(404/max(.12,(foto[2] if foto else pu(n)['pecho'][1])-ey),1500,2650)*ESCA.get(n,1.)
    if n in CORT: al=max(al,(H-ya)/(1-ey))
    al=float(al);e=al/(h0-2*P0);q=cv2.resize(im,(int(w0*e),int(h0*e)),interpolation=cv2.INTER_LANCZOS4 if e>1 else cv2.INTER_AREA);a=q[...,3].astype(np.float32)/255;c=q[...,:3].astype(np.float32);c=np.clip(c/np.maximum(a,.05)[...,None],0,255)
    fl=foto[4] if foto and len(foto)>4 else volt(n,lado_);qh=.38 if foto else 1.   # qh: menos halo en el borde
    if fl: c,a=c[:,::-1].copy(),a[:,::-1].copy();ox=1-ox
    # nitidez y volumen sin tocar la expresión: en la cara el ajuste es mucho más suave que en el cuerpo
    h,w=a.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);fx,fy=P0*e+ox*(w-2*P0*e),P0*e+ey*(h-2*P0*e);cara=np.exp(-(((xx-fx)/(al*.085))**2+((yy-fy)/(al*.10))**2)**2)
    L=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_BGR2LAB);l0=L[...,0].astype(np.float32);l1=cv2.createCLAHE(1.5,(8,8)).apply(L[...,0]).astype(np.float32);g=(1-.85*cara)
    l=l0+(l1-l0)*.40*g+(l0-cv2.GaussianBlur(l0,(0,0),1.2))*(.35+.25*g)+(l0-cv2.GaussianBlur(l0,(0,0),22))*(.06+.30*g);l*=LUZ.get(n,1.)**.15;L[...,0]=np.clip(l,0,255);c=cv2.cvtColor(L,cv2.COLOR_LAB2BGR).astype(np.float32)
    # luz ambiental: la da la forma del cuerpo, no los pixeles
    hh=(cv2.GaussianBlur(a,(0,0),al*.016)*al*.045).astype(np.float32);gx,gy=cv2.Sobel(hh,5,1,0)/8,cv2.Sobel(hh,5,0,1)/8;nz=1/np.sqrt(gx*gx+gy*gy+1);nx,ny=-gx*nz,-gy*nz;s=-lado_
    key=np.clip(.62+.52*np.clip(-ny*.8+nz*.35,0,1)+.14*s*(xx-fx)/(al*.2),.45,1.22);c=c*key[...,None];rim=np.clip(nx*s-.12,0,1)**1.2;rim2=np.clip(-nx*s-.12,0,1)**1.2
    c=c+qh*(rim[...,None]*b_(lz[1])*.62+rim2[...,None]*b_(lz[0])*.85)*(.30+.70*(l/255))[...,None]
    bo=np.clip(a-cv2.GaussianBlur(a,(0,0),5),0,1)*2*a;c+=bo[...,None]*b_(lz[0])*.9*qh**2
    X=int(cx-(P0*e+ox*(c.shape[1]-2*P0*e)));Y=int(ya-(P0*e+ey*(c.shape[0]-2*P0*e)));C_=np.zeros((H,W,3),np.float32);A_=np.zeros((H,W),np.float32);h,w=a.shape;x0,x1,y0,y1=max(0,X),min(W,X+w),max(0,Y),min(H,Y+h);C_[y0:y1,x0:x1]=np.clip(c,0,255)[y0-Y:y1-Y,x0-X:x1-X];A_[y0:y1,x0:x1]=a[y0-Y:y1-Y,x0-X:x1-X];return C_,A_
def metal(f,s,cx,cy,ta,cL,cR,mx=None,prof=34,vp=(540,1000),rot=0.,tinte_=.0,fuego=None,rim=.9,sep=0):
    """texto de metal con volumen real: cara con grano, bisel iluminado y costados en perspectiva hacia vp. Todo a 2x"""
    F_=ImageFont.truetype(AN,ta);w=F_.getlength(s)+sep*(len(s)-1)
    if mx and w>mx: ta=int(ta*mx/w);sep=sep*mx/w
    S=2;F_=ImageFont.truetype(AN,ta*S);w=int(F_.getlength(s)+sep*S*(len(s)-1));asc,des=F_.getmetrics();pad=int((prof+46)*S);Wm,Hm=w+2*pad,int(ta*1.55*S)+2*pad;I=Image.new('L',(Wm,Hm));d=ID2.Draw(I);bb=F_.getbbox('H',anchor='ls');x=pad
    yb=Hm//2-(bb[1]+bb[3])//2
    for ch in ([s] if not sep else s): d.text((x,yb),ch,font=F_,fill=255,anchor='ls');x+=F_.getlength(ch)+sep*S
    m=np.asarray(I).astype(np.float32)/255
    if rot: M=cv2.getRotationMatrix2D((Wm/2,Hm/2),rot,1);m=cv2.warpAffine(m,M,(Wm,Hm),flags=cv2.INTER_CUBIC);m=np.clip(m,0,1)
    xx=np.linspace(0,1,Wm)[None,:,None];cl_=b_(cL)*(1-xx)+b_(cR)*xx;g=fbm(Wm,Hm,60,ta,5);gr=fbm(Wm,Hm,4,ta+1,2)
    dt=cv2.distanceTransform((m>.5).astype(np.uint8),2,5);B=max(5.,ta*S*.040);z=np.sqrt(np.clip(1-(1-np.clip(dt/B,0,1))**2,0,1))*B;z=cv2.GaussianBlur(z,(0,0),1.4);gx,gy=cv2.Sobel(z,5,1,0)/8,cv2.Sobel(z,5,0,1)/8
    rx,ry=cv2.Sobel(gr+g*.7,5,1,0)*ta*.0017,cv2.Sobel(gr+g*.7,5,0,1)*ta*.0017;nx,ny=-(gx*1.5+rx),-(gy*1.5+ry);nz=1/np.sqrt(nx*nx+ny*ny+1);nx*=nz;ny*=nz
    ys=(np.arange(Hm)-Hm/2)[:,None]/(ta*S);v=np.clip(ys+.5,0,1)
    cara_=(1.10-.52*v)+.34*np.exp(-((v-.33)/.06)**2)-.34*np.exp(-((v-.52)/.055)**2)+.16*np.exp(-((v-.64)/.05)**2);di=np.clip(-nx*.42-ny*.80+nz*.42,-.3,1.3);esp=np.clip(-nx*.38-ny*.70+nz*.60,0,1)**22
    acero=(np.clip(cara_*(.80+.36*g)+.05,0,1.25)*(.35+.95*di))[...,None]*np.array([255,249,243],np.float32);co=acero*(1-tinte_)+acero*(cl_/255*1.35)*tinte_+esp[...,None]*255*.55
    if fuego is not None: k=np.clip((v-.42)/.58,0,1)[...,None]**1.4*(.45+.75*g[...,None]);co=co*(1-.45*k)+(b_(fuego) if not callable(fuego) else 0)*k*.85
    co=co+(np.clip(-nx-.25,0,1)[...,None]*b_(cL)+np.clip(nx-.25,0,1)[...,None]*b_(cR))*rim;fi=np.clip(1-np.abs(dt-1.6)/1.8,0,1)[...,None]*np.clip(.35-ny*1.1,0,1)[...,None]*m[...,None];co=co+fi*230
    # costados: capas que se encogen hacia el punto de fuga
    vx,vy=((vp[0]-cx)*S+Wm/2,(vp[1]-cy)*S+Hm/2);N=max(10,int(prof*S/2));dist=max(200.,math.hypot(vx-Wm/2,vy-Hm/2));kmax=prof*S/dist;mb=cv2.GaussianBlur(m,(0,0),3);sx,sy=-cv2.Sobel(mb,5,1,0),-cv2.Sobel(mb,5,0,1);n_=np.sqrt(sx*sx+sy*sy)+1e-4;sx/=n_;sy/=n_
    lit=np.clip(-sy*.75-sx*.15,0,1)*.9+.10;cs=(lit[...,None]*np.array([150,146,142],np.float32)*(.5+.8*g[...,None])+np.clip(-sx,0,1)[...,None]*b_(cL)*.55+np.clip(sx,0,1)[...,None]*b_(cR)*.55)*m[...,None]
    O=np.zeros((Hm,Wm,3),np.float32);A_=np.zeros((Hm,Wm),np.float32)
    for i in range(N,0,-1):
        k=1-kmax*i/N;M=np.float32([[k,0,vx*(1-k)],[0,k,vy*(1-k)]]);a=cv2.warpAffine(m,M,(Wm,Hm),flags=cv2.INTER_LINEAR);q=cv2.warpAffine(cs,M,(Wm,Hm),flags=cv2.INTER_LINEAR)*(1-.72*i/N);O=O*(1-a[...,None])+q;A_=np.maximum(A_,a)
    O=O*(1-m[...,None])+np.clip(co,0,255)*m[...,None];A_=np.maximum(A_,m)
    O=cv2.resize(O,(Wm//S,Hm//S),interpolation=cv2.INTER_AREA);A_=cv2.resize(A_,(Wm//S,Hm//S),interpolation=cv2.INTER_AREA);h,w=A_.shape;X,Y=int(cx-w/2),int(cy-h/2);x0,x1,y0,y1=max(0,X),min(W,X+w),max(0,Y),min(H,Y+h);q=(slice(y0-Y,y1-Y),slice(x0-X,x1-X))
    sh=np.zeros((H,W),np.float32);sh[y0:y1,x0:x1]=A_[q];sh=np.roll(cv2.GaussianBlur(sh,(0,0),17),12,0)*.85+cv2.GaussianBlur(sh,(0,0),5)*.45;f*=(1-np.clip(sh,0,.88))[...,None];f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-A_[q][...,None])+O[q]
def rayo2(o,p,q,r,am,gr,ram=2):
    L=[np.array(p,float),np.array(q,float)];a=am
    for _ in range(7): M=[];[M.extend([L[i],(L[i]+L[i+1])/2+r.normal(0,a/2.2,2)]) for i in range(len(L)-1)];L=M+[L[-1]];a*=.56
    P_=np.array(L);cv2.polylines(o,[(P_*8).astype(np.int32)],False,1.,gr,cv2.LINE_AA,3)
    for _ in range(ram): i=int(r.integers(20,len(P_)-20));an=r.uniform(0,6.28);d=am*r.uniform(.5,1.4);rayo2(o,P_[i],P_[i]+[math.cos(an)*d,math.sin(an)*d],r,am*.45,max(1,gr-2),0)
def luz(f,o,c,s=(3,12,40),k=(1.1,.8,.7),nu=1.): f+=sum(cv2.GaussianBlur(o,(0,0),a)[...,None]*b_(c)*b for a,b in zip(s,k))+np.clip(o,0,1)[...,None]*np.array([255,255,255])*nu
def letrero(f,cy=1560,an=430):
    """marca: pastilla de neón fina, mitad verde y mitad fucsia, con COMICS-STORE en tubo"""
    V_,G_=(70,255,90),(255,60,170);S=3;w,h=an,62;F_=ImageFont.truetype('/home/claude/vs/f/inst.ttf',34*S) if 0 else ImageFont.truetype(AN,40*S)
    Wm,Hm=(an+220)*S,(h+60)*S;t1,t2='COMICS-','STORE';es=7*S;wid=lambda s:sum(F_.getlength(c)+es for c in s);T=wid(t1)+wid(t2)-es;x=(Wm-T)/2;base=Hm/2+F_.getbbox('H',anchor='ls')[1]*-.5
    L=[Image.new('L',(Wm,Hm)) for _ in range(4)];d=[ID2.Draw(i) for i in L]
    for j,s in enumerate((t1,t2)):
        for c in s: d[j].text((x,base),c,font=F_,fill=255,anchor='ls');x+=F_.getlength(c)+es
    X0,Y0,X1,Y1=110*S,30*S,(110+an)*S,(30+h)*S
    for j in(0,1): d[2+j].rounded_rectangle([X0,Y0,X1,Y1],h*S//2,outline=255,width=int(2.6*S))
    n=lambda i:np.asarray(i.resize((Wm//S,Hm//S),Image.LANCZOS)).astype(np.float32)/255
    a1,a2,m1,m2=map(n,L);mid=Wm//S//2;m1[:,mid-6:]=0;m2[:,:mid+6]=0
    for s_,(m_,u0,u1) in enumerate(((m1,18,100),(m2,110+an+10,110+an+92))):
        yy=Hm//S//2
        for xx in range(u0,u1): k=(xx-u0)/(u1-u0);k=k if s_==0 else 1-k;m_[yy-1:yy+2,xx]=np.maximum(m_[yy-1:yy+2,xx],np.array([.3,1,.3])*k**1.6)
    def tubo(a): e=cv2.erode(a,np.ones((3,3)),iterations=1);return np.clip(a-e*.78,0,1)
    X=540-mid;Y=cy-Hm//S//2;R=f[Y:Y+Hm//S,X:X+Wm//S];fo=np.zeros(R.shape[:2],np.uint8);cv2.rectangle(fo,(125,32),(95+an,28+h),255,-1);R*=(1-.72*cv2.GaussianBlur(fo.astype(np.float32)/255,(0,0),9))[...,None]
    for a,m_,c in((a1,m1,V_),(a2,m2,G_)): u=np.clip(np.pad(tubo(a),0)+m_,0,1);R*=(1-.9*np.clip(a+m_,0,1))[...,None];R+=u[...,None]*(b_(c)*.72+255*.28)+cv2.GaussianBlur(u,(0,0),4)[...,None]*b_(c)*.55+cv2.GaussianBlur(u,(0,0),14)[...,None]*b_(c)*.38
def chispas(f,n,c,r,x=None,y=None,ab=500,lar=34):
    o=np.zeros((H,W),np.float32)
    for i in range(n):
        if x is None: px,py=r.uniform(0,W),r.uniform(150,H);an=-1.57+r.normal(0,.5);d=0
        else: an=r.uniform(0,6.28);d=abs(r.normal(0,ab));px,py=x+math.cos(an)*d,y+math.sin(an)*d*.9
        if abs(py-650)<200 and (abs(px-272)<150 or abs(px-812)<150): continue
        l=r.uniform(3,lar)*(1 if x is None else .5+d/ab);q=(px+math.cos(an)*l,py+math.sin(an)*l);cv2.line(o,(int(px*8),int(py*8)),(int(q[0]*8),int(q[1]*8)),float(r.uniform(.5,1)),int(r.choice([1,1,2])),cv2.LINE_AA,3)
    luz(f,o,c,(2,8),(1.3,.9),.55)
def mini(mitades=False):
    r=np.random.default_rng(sum(map(ord,ID))+1);gx_,ys,xs=lado();la,lb=LZ[A['n']],LZ[B['n']];base=fondo();xx=np.arange(W)[None].astype(np.float32);M=1/(1+np.exp(-(xx-gx_[:,None])/1.1));ms=cv2.GaussianBlur(M,(0,0),2)
    ya=640;L=[]
    hu=fbm(W,H,420,3,6);hu2=fbm(W,H,300,9,6)
    for X_,s,cx,lz in((A,-1,272,la),(B,1,812,lb)):
        g=grado(base.copy(),lz[0],.60);yy=np.arange(H)[:,None].astype(np.float32)
        # resplandor detrás de la figura + humo con esa luz
        gl=np.exp(-(((xx-cx)/430)**2+((yy-760)/560)**2));g=g*(.62+.25*gl[...,None])+gl[...,None]*b_(lz[0])*.30+(np.exp(-(((xx-cx-s*250)/300)**2+((yy-900)/330)**2))[...,None]*b_(lz[1])*.34);k=np.clip((hu if s<0 else hu2)*2.5-1.02,0,1)*np.clip((yy-200)/700+.35,0,1);g=g*(1-.55*k[...,None])+k[...,None]*(b_(lz[0])*.42+b_(lz[1])*.10+18)*.95
        for i in range(13): # escombros en el aire, detrás
            x,y=cx+s*r.uniform(-60,330),r.uniform(260,1150);ta=r.uniform(12,62);u=np.clip(g,0,255).astype(np.uint8);obj(u,'laja%d'%r.integers(4),x,y,ta,r.uniform(0,360),bl=r.choice([0,0,2.2]));g=u.astype(np.float32)
        c,a=figura2(X_['cara'],cx,ya,lz,s,FOTO.get(X_['n']));som=cv2.GaussianBlur(a,(0,0),26);g=g*(1-.50*np.clip(som-a*.2,0,1))[...,None];g=g*(1-a[...,None])+c*a[...,None];L.append(g)
    f=L[0]*(1-M[...,None])+L[1]*M[...,None];yy=np.arange(H)[:,None].astype(np.float32)
    # grieta: borde oscuro quebrado, núcleo de energía y ramas
    d=np.abs(xx-gx_[:,None]);f*=(1-.55*np.exp(-(d/34)**2))[...,None];o=np.zeros((H,W),np.float32);P_=np.stack([xs,ys],1);W_=np.interp(ys,[0,500,1000,1500,1920],[7,10,15,10,6])
    pol=np.concatenate([P_-np.stack([W_*r.uniform(.3,1,len(ys)),0*W_],1),(P_+np.stack([W_*r.uniform(.3,1,len(ys)),0*W_],1))[::-1]]);cv2.fillPoly(o,[(pol*8).astype(np.int32)],1.,cv2.LINE_AA,3)
    oa=np.zeros((H,W),np.float32);ob=oa.copy()
    for i in range(2,len(ys)-2):
        for s,q in((-1,oa),(1,ob)):
            if r.random()<.62: ln=r.uniform(40,150);rayo2(q,P_[i],P_[i]+[s*ln,r.normal(0,60)],r,ln*.45,2,1)
    luz(f,cv2.GaussianBlur(o,(0,0),1.)*.9,(255,246,232),(4,10),(.5,.25),.85);oi=o*(1-ms);od=o*ms;luz(f,oi+oa*.85,la[0],(4,16,55),(1.,.95,1.1),.25);luz(f,od+ob*.85,lb[0],(4,16,55),(1.,.95,1.1),.25)
    # humo y oscuridad abajo para que el texto respire
    k=np.clip((yy-1010)/360,0,1)*np.clip(hu2*2.1-.45,0,1);cz=(b_(la[0])*(1-ms[...,None])+b_(lb[0])*ms[...,None]);f=f*(1-.70*k[...,None])+k[...,None]*(cz*.20+8);f*=(1-.66*np.clip((yy-1120)/420,0,1))[...,None];f*=(1-.55*np.clip((470-yy)/330,0,1))[...,None]
    chispas(f,38,la[1],r);chispas(f,38,lb[1],r)
    u=np.clip(f,0,255).astype(np.uint8)
    for x,y,ta,bl in((34,1090,92,2.5),(1052,1150,104,3),(1010,455,46,0),(60,480,42,0),(120,1700,150,4),(965,1735,170,5),(300,1800,80,2),(770,1830,70,2)): obj(u,'laja%d'%r.integers(4),x,y,ta,r.uniform(0,360),bl=bl)
    f=u.astype(np.float32)
    # VS
    vx,vy=float(gx_[985]),985;o=np.zeros((H,W),np.float32);ob=o.copy()
    for i in range(9):
        a0=r.uniform(0,6.28);a1=a0+r.uniform(.8,1.8)*(1 if r.random()<.5 else -1);R0=r.uniform(150,205);p=[vx+math.cos(a0)*R0,vy+math.sin(a0)*R0*.86];q=[vx+math.cos(a1)*R0*1.05,vy+math.sin(a1)*R0*.9];rayo2(o if (p[0]+q[0])/2<vx else ob,p,q,r,78,2 if i%3 else 3,2)
    f*=(1-.45*np.exp(-(((xx-vx)/190)**2+((yy-vy)/170)**2)))[...,None];luz(f,o,la[0],(3,11,36),(1.1,.8,.8),.75);luz(f,ob,lb[0],(3,11,36),(1.1,.8,.8),.75);chispas(f,60,(255,215,150),r,vx,vy,170,22)
    metal(f,'V',vx-58,vy-14,232,la[0],lb[0],prof=40,vp=(540,760),rot=7,tinte_=.42,rim=1.2);metal(f,'S',vx+54,vy+16,218,la[0],lb[0],prof=40,vp=(540,760),rot=-7,tinte_=0,rim=1.2) if 0 else None
    metal(f,'S',vx+60,vy+18,232,lb[0],lb[0],prof=40,vp=(540,760),rot=-7,tinte_=.42,rim=1.2)
    # nombres y título: misma letra, mismo metal
    l=max(len(A['n']),len(B['n']));tn=lambda s:min(118,int(118*425/ImageFont.truetype(AN,118).getlength(s)));t0=min(tn(A['n']),tn(B['n']));t0=max(t0,76)
    for X_,x,lz in((A,272,la),(B,812,lb)): metal(f,X_['n'],x,338,t0 if tn(X_['n'])>=t0 else tn(X_['n']),lz[0],lz[0],prof=20,vp=(540,900),rim=.75,tinte_=.08)
    l1,l2=FR[ID];ac=any(c in l2 for c in 'ÁÉÍÓÚ');metal(f,l1,540,1196 if ac else 1196,108,la[0],lb[0],mx=640,prof=14,vp=(540,900),rim=.7,sep=3);metal(f,l2,540,1424 if ac else 1404,232 if ac else 262,la[0],lb[0],mx=930,prof=26,vp=(540,900),fuego=(255,120,30),rim=.85)
    u=np.clip(f,0,255).astype(np.uint8);VS.logo_neon(u,540,1608,440,1.,.8);f=u.astype(np.float32);chispas(f,16,la[1],r,300,1330,260,16);chispas(f,16,lb[1],r,780,1330,260,16)
    f=np.clip(f,0,None);f=255*(1-np.exp(-f/255*1.30))/(1-math.exp(-1.30*1.12));vi=1-.38*np.clip(np.hypot((xx-540)/760,(yy-960)/1250)-.55,0,1);f=np.clip(f*vi[...,None],0,255);f=f+(f-cv2.GaussianBlur(f,(0,0),1.1))*.35;return np.clip(f+np.random.default_rng(1).normal(0,1.2,(H,W,1)),0,255).astype(np.uint8)
def lajas():
    if os.path.exists(OB+'laja3.png'): return
    for q in range(4):
        r=np.random.default_rng(40+q);S=420;a=np.sort(r.uniform(0,6.28,9));P_=np.stack([S/2+np.cos(a)*S*r.uniform(.24,.46,9),S/2+np.sin(a)*S*r.uniform(.16,.36,9)],1);H_=cv2.convexHull(P_.astype(np.float32))[:,0];c=np.zeros((S,S,3),np.float32);o=H_.mean(0)+r.normal(0,38,2);n=len(H_)
        for i in range(n): an=math.atan2(*(((H_[i]+H_[(i+1)%n])/2-o)[::-1]));v=.30+.62*max(0,-math.sin(an+.5));cv2.fillPoly(c,[np.array([o,H_[i],H_[(i+1)%n]],np.int32)],[float(x*v) for x in(120,132,150)],cv2.LINE_AA)
        t=fbm(S,S,60,q+3,5);c=c*(.45+1.1*t[...,None]);m=np.zeros((S,S),np.uint8);cv2.fillPoly(m,[H_.astype(np.int32)],255,cv2.LINE_AA);cv2.imwrite(OB+f'laja{q}.png',np.dstack([np.clip(c,0,255).astype(np.uint8),m]))
if __name__=='__main__':
    lajas();o=sys.argv[1] if len(sys.argv)>1 else f'mini/{ID}.jpg';os.makedirs(os.path.dirname(o) or '.',exist_ok=True);cv2.imwrite(o,mini(),[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
