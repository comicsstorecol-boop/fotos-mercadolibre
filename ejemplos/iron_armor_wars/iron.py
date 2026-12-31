import sys,os,subprocess,math,cv2,numpy as np
sys.path[:0]=['/home/claude/iron','/home/claude/kit-fabrica/vivo']
from vivo import *;from vivo import _nb;import pro as P;import tiempo as TI;from tiempo import FPS,DU,T0,TOT,N,pal
cv2.setNumThreads(1)
ORO=(255,196,92);AZ=(255,215,120);CAL=(60,150,255)   # BGR para luces
C={}
def tm(n):
    if n not in C: C[n]=Toma(n,fuego=False)
    return C[n]
PT={'iron_mark3':dict(r=(.71,.25),e=(.58,.085)),'iron_vuela':dict(r=(.585,.21),e=(.47,.062),p=[(.09,.45),(.93,.46)],b=[(.39,.985),(.56,.83)]),'iron_flota':dict(r=(.507,.23),e=(.5,.095),p=[(.095,.345),(.87,.335)],b=[(.44,.95),(.555,.91)]),'tony_prueba':dict(r=(.57,.27)),'cap_a':dict(s=(.79,.41),r=(.36,.21)),'cap_i':{},'tony_combate':{},'tony_capucha':{}}
def fig(n,flip=False):
    k=('f',n,flip)
    if k not in C:
        im=cv2.imread(f'{D}/img/{n}.png',-1);im=cv2.copyMakeBorder(im,30,30,30,30,cv2.BORDER_CONSTANT,value=(0,0,0,0))
        if flip: im=im[:,::-1].copy()
        a=im[...,3].astype(np.float32)/255;e=cv2.GaussianBlur(a,(0,0),7);gx=cv2.Sobel(e,cv2.CV_32F,1,0)*2.6;gy=cv2.Sobel(e,cv2.CV_32F,0,1)*2.6
        C[k]=(np.dstack([(im[...,:3]*a[...,None]).astype(np.uint8),im[...,3]]),gx,gy)
    return C[k]
# FIGURA PLANA: la cara nunca se deforma; solo escala, giro del conjunto, tinte y contraluz
def figura(f,n,alto,x,y,rot=0.,tinte=(1,1,1),luz=1.,b1=(0,0,0),b2=(0,0,0),blur=0,flip=False,al=1.,sat=1.,refl=0.,somb=.6,ex=None):
    im,gx,gy=fig(n,flip);h0,w0=im.shape[:2];e=alto/h0;w,h=int(w0*e),int(alto);r=lambda a:cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if e<1 else cv2.INTER_LINEAR)
    q=r(im).astype(np.float32);a=q[...,3]/255;c=q[...,:3]
    if sat!=1: l=c@np.array([.11,.59,.3],np.float32);c=l[...,None]+(c-l[...,None])*sat
    X,Y=r(gx),r(gy);v=np.linspace(1.06,.80,h,dtype=np.float32)[:,None,None];c=c*np.array(tinte,np.float32)*luz*v
    c=c+np.clip(X+.35*Y,0,1)[...,None]*a[...,None]*np.array(b1,np.float32)+np.clip(-X+.35*Y,0,1)[...,None]*a[...,None]*np.array(b2,np.float32)
    if ex: c,a=ex(c,a,w,h)
    M=None
    if rot:
        L=int(math.hypot(w,h))+4;M=cv2.getRotationMatrix2D((w/2,h/2),rot,1);M[0,2]+=L/2-w/2;M[1,2]+=L/2-h/2;c=cv2.warpAffine(c,M,(L,L));a=cv2.warpAffine(a,M,(L,L));yb=y+(L-h)/2
    else: yb=y
    if blur>.6: c=cv2.GaussianBlur(c,(0,0),blur);a=cv2.GaussianBlur(a,(0,0),blur)
    if refl>0:
        cr=cv2.GaussianBlur(c[::-1],(0,0),sigmaX=5,sigmaY=13);ar=cv2.GaussianBlur(a[::-1],(0,0),sigmaX=5,sigmaY=13);g=np.clip(1-np.arange(cr.shape[0])/(alto*.55),0,1).astype(np.float32)[:,None]*refl;pega(f,cr*g[...,None],ar*g,x,y+cr.shape[0]-alto*.035)
        sombra(f,x,y-alto*.012,alto*.20,alto*.020,somb)
    pega(f,np.clip(c,0,255)*al,a*al,x,yb)
    def pt(k):
        px,py=k;px=1-px if flip else px;px=30+px*(w0-60);py=30+py*(h0-60);px*=e;py*=e
        if M is not None: px,py=M@np.array([px,py,1.]);L=c.shape[0];return x-L/2+px,yb-L+py
        return x-w/2+px,y-h+py
    return pt
def luzp(l,x,y,r,col,k=1.): # punto de luz en capa pequeña l (1/4)
    R=int(r*3/4)+2;x,y=x/4,y/4;X0,X1,Y0,Y1=max(0,int(x-R)),min(l.shape[1],int(x+R)),max(0,int(y-R)),min(l.shape[0],int(y+R))
    if X1<=X0 or Y1<=Y0: return
    yy,xx=np.mgrid[Y0:Y1,X0:X1];d=((xx-x)**2+(yy-y)**2)/(r/4)**2;l[Y0:Y1,X0:X1]+=((np.exp(-d*1.3)+.35*np.exp(-d*.35))*k)[...,None]*np.array(col,np.float32)
def capa(): return np.zeros((H//4,W//4,3),np.float32)
def suma(f,l,k=1.): f[:]=np.clip(f+cv2.resize(l,(W,H),interpolation=cv2.INTER_CUBIC)*k,0,255).astype(np.uint8)
def chorro(l,x,y,an,largo,t,k=1.): # propulsor: núcleo blanco-azul y cola naranja
    fl=1+.12*math.sin(t*61+x)+.08*math.sin(t*97);dx,dy=math.sin(an),math.cos(an);n=16
    for i in range(n):
        u=i/n;q=largo*fl*u;r=(26+20*math.sin(math.pi*min(1,u*1.6)))*(1-u*.65)*largo/420;c=np.array([255,235,215])*(1-u)**1.2+np.array([30,110,255])*u;luzp(l,x+dx*q+math.sin(t*50+i)*3*u,y+dy*q,max(6,r),c,.42*k*(1-u)**.6)
def reactor(f,n,pt,t,alto,k=1.,ojos=0.,ch=0.,an=0.,manos=0.,col=(255,235,190)):
    l=capa();p=PT[n];pu=1+.10*math.sin(t*9)+.05*math.sin(t*23)
    if 'r' in p and k: luzp(l,*pt(p['r']),alto*.016,(255,250,235),1.0*k*pu);luzp(l,*pt(p['r']),alto*.055,col,.38*k*pu)
    if ojos: [luzp(l,*pt((p['e'][0]+q,p['e'][1])),alto*.0065,(255,240,200),.42*ojos*pu) for q in (-.024,.024)]
    for q in p.get('p',[]) if manos else []: luzp(l,*pt(q),alto*.020,(255,250,235),1.0*manos*pu);luzp(l,*pt(q),alto*.055,(255,220,150),.45*manos*pu)
    for q in p.get('b',[]) if ch else []: chorro(l,*pt(q),an,alto*.26*ch,t)
    suma(f,l)
def el(p,k,mx_):
    k=min(k,mx_-1);im=cv2.imread(f'{D}/fr/{p}{k:03d}.jpg') if isinstance(k,int) else None;return parte(im)
def parte(im): h,w=im.shape[:2];return im[:,:w//2].astype(np.float32),cv2.GaussianBlur(im[:,w//2:,1],(3,3),0).astype(np.float32)/255
NF={p:len([x for x in os.listdir(f'{D}/fr') if x[0]==p and x[1:4].isdigit()]) for p in 'ltgrnhvcm'}
def extra(f,ca,alto,x,y,luz=1.4,tn=(1,1,1),flip=False,refl=0.,blur=0,al=1.,mul=1.):
    c,a=ca;e=alto/c.shape[0];it=cv2.INTER_AREA if e<1 else cv2.INTER_LINEAR;c=cv2.resize(c,None,fx=e,fy=e,interpolation=it);a=cv2.resize(a,None,fx=e,fy=e,interpolation=it)
    if flip: c,a=c[:,::-1],a[:,::-1]
    c=np.clip(c*np.array(tn,np.float32)*luz,0,255)
    if blur>.5: c=cv2.GaussianBlur(c,(0,0),blur);a=cv2.GaussianBlur(a,(0,0),blur)
    if refl: g=np.clip(1-np.arange(c.shape[0])/(alto*.5),0,1).astype(np.float32)[:,None]*refl;pega(f,cv2.blur(c[::-1],(9,21))*g[...,None],cv2.blur(np.ascontiguousarray(a[::-1]),(9,21))*g,x,y+c.shape[0]-alto*.09)
    pega(f,c*al,a*al,x,y)
def fondo3(p,k): return cv2.resize(cv2.imread(f'{D}/fr/{p}{max(0,min(k,NF[p]-1)):03d}.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4)
CH1=Chispas(70,5,(50,140,255));CH2=Chispas(140,6,(40,120,255),grande=1.3);CHB=Chispas(60,7,(255,200,110))
def soldadura(f,t,x,y,k=1.): # chispas del brazo robot
    l=np.zeros((H//2,W//2,3),np.float32);r=np.random.default_rng(3)
    for i in range(60):
        T=.35+.4*r.random();u=((t+r.random()*T)/T)%1;an=-math.pi*(.05+.9*r.random());v=260+330*r.random();X=x+math.cos(an)*v*u*.8;Y=y+math.sin(an)*v*u*.8+380*u*u;X2,Y2=X-math.cos(an)*16,Y-(math.sin(an)*v+760*u)*.035;cv2.line(l,(int(X/2),int(Y/2)),(int(X2/2),int(Y2/2)),(60*(1-u),170*(1-u),255*(1-u)),1,cv2.LINE_AA)
    l=l*1.3+cv2.GaussianBlur(l,(0,0),5)*1.6;f[:]=np.clip(f+cv2.resize(l,(W,H))*k,0,255).astype(np.uint8);q=capa();luzp(q,x,y,60+10*math.sin(t*50),(150,210,255),.8*k*(.7+.3*math.sin(t*63)));suma(f,q)
def taller(t,z=1.05,cx=.5,cy=.5,px=0,pz=.1,bl=0,luz=.85,chis=True):
    f=tm('taller').cuadro(t,cx,cy,z,px=px,pz=pz)
    if chis:
        X=W/2+(.56-cx)*H*z*(1622/2880);Y=H/2+(.345-cy)*H*z;soldadura(f,t,X,Y)
    if bl: f=cv2.GaussianBlur(f,(0,0),bl)
    return oscuro(f,luz)
def prision(t,z=1.05,cx=.5,cy=.5,px=0,pz=.12,bl=0,luz=.9,al=1.):
    f=tm('prision').cuadro(t,cx,cy,z,px=px,pz=pz);pu=1+.22*math.sin(t*5.2)*al;f=np.clip(f*np.array([1,1,pu]),0,255).astype(np.uint8);niebla(f,t,(60,50,95),.35,.45,1.5)
    if bl: f=cv2.GaussianBlur(f,(0,0),bl)
    return oscuro(f,luz)
def holo(n,alto):
    k=('h',n,alto)
    if k not in C:
        im,_,_=fig(n);e=alto/im.shape[0];s=cv2.resize(im,None,fx=e,fy=e,interpolation=cv2.INTER_AREA);g=cv2.GaussianBlur(cv2.cvtColor(s[...,:3],cv2.COLOR_BGR2GRAY),(0,0),1.1);E=cv2.Canny(g,40,110).astype(np.float32);o=cv2.Canny(cv2.GaussianBlur(s[...,3],(0,0),1.5),60,160).astype(np.float32);E=np.maximum(E*.75,cv2.dilate(o,np.ones((2,2))));C[k]=(E/255+cv2.GaussianBlur(E,(0,0),5)/255*1.3+s[...,3].astype(np.float32)/255*.07,s[...,3].astype(np.float32)/255)
    return C[k]
def pinta_holo(f,n,alto,x,y,t,al=1.,dis=0.,col=(255,215,90),giro=0.):
    m,_=holo(n,alto);h,w=m.shape;m=m*(.82+.18*np.sin(np.arange(h)*.55-t*14))[:,None]*(.9+.1*math.sin(t*37))
    if giro: s=max(.12,abs(math.cos(giro)));m=cv2.resize(m,(max(2,int(w*s)),h));w=m.shape[1]
    if dis>0: # se deshace en cuadritos que vuelan hacia la derecha
        n_=cv2.resize(_nb[2][:h//12+1,:w//12+1],(w,h),interpolation=cv2.INTER_NEAREST);gr=np.linspace(0,1,w)[None,:]*.5+n_*.6;vivo_=gr<(1.2-dis*1.3);o=m*vivo_
    else: o=m
    M_=np.dstack([o*c for c in col]).astype(np.float32);X0,Y0=int(x-w/2),int(y-h);a,b,c_,d=max(0,X0),max(0,Y0),min(W,X0+w),min(H,Y0+h)
    if c_>a and d>b: f[b:d,a:c_]=np.clip(f[b:d,a:c_]*(1-.35*al*np.clip(o[b-Y0:d-Y0,a-X0:c_-X0,None],0,1))+M_[b-Y0:d-Y0,a-X0:c_-X0]*al,0,255).astype(np.uint8)
    if 0<dis<1.1:
        l=np.zeros((H//2,W//2,3),np.float32);r=np.random.default_rng(9);yy,xx=np.where(m>.7)
        for i in range(420):
            j=r.integers(len(yy));t0=.9*xx[j]/w*-.5+.55+r.random()*.35;u=dis-(1.0-(xx[j]/w)*.4-r.random()*.45)
            if 0<u<.6: X=X0+xx[j]+u*u*2600+u*200;Y=Y0+yy[j]-u*260*r.random()+math.sin(u*9+i)*30;cv2.rectangle(l,(int(X/2),int(Y/2)),(int(X/2)+3,int(Y/2)+3),[v*(1-u/.6) for v in col],-1)
        l=l+cv2.GaussianBlur(l,(0,0),4);f[:]=np.clip(f+cv2.resize(l,(W,H),interpolation=cv2.INTER_NEAREST)*al,0,255).astype(np.uint8)
RAMP=np.array([[0,0,0],[4,8,60],[10,40,170],[20,110,245],[70,190,255],[190,240,255],[245,252,255]],np.float32)
def rampa(I): i=np.clip(I,0,.999)*6;k=i.astype(int);u=(i-k)[...,None];return RAMP[k]*(1-u)+RAMP[k+1]*u
def llamas(f,a,t,k=1.): # fuego que sube desde una silueta (a: máscara a pantalla completa)
    m=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);h,w=m.shape;ac=m*.75;n1=cv2.resize(_nb[1],(900,900));n2=_nb[2]
    A=n1[int(900-(t*170)%420-h):][:h,:w];B=n2[int(700-(t*330)%200-h):][:h,100:100+w];N=A*.55+B*.6
    for i in range(1,18): s=i*7;sh=np.roll(m,-s,0);sh[-s:]=0;sh=cv2.GaussianBlur(np.roll(sh,int(5*math.sin(t*9+i*.6)*i/8),1),(0,0),.6+i*.75);ac=np.maximum(ac,sh*(1-i/19)*.98)
    I=np.clip(cv2.GaussianBlur(ac,(0,0),1.6)*1.9-N*1.35,0,1)*k*np.clip(np.minimum(np.arange(w),np.arange(w)[::-1])/14.,.55,1)[None];I=cv2.GaussianBlur(I,(0,0),1.1);c=cv2.resize(rampa(I).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);g=cv2.resize(cv2.GaussianBlur(rampa(I*.9).astype(np.float32),(0,0),14),(W,H));f[:]=np.clip(f*(1-np.clip(c.max(-1,keepdims=True)/255,0,1)*.7)+c+g*.55,0,255).astype(np.uint8)
def explosion(f,x,y,u): # bola de fuego que crece y deja humo
    h,w=H//4,W//4;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot(xx-x/4,yy-y/4);R=(40+330*eo(u/1.1));o=int(u*70);o=int(u*60);NB=cv2.resize(_nb[2],(350,350),interpolation=cv2.INTER_AREA);n=_nb[1][o:o+h,:w]*.42+_nb[2][60+o:60+o+h,90:90+w]*.38+np.vstack([NB,NB[::-1]])[o:o+h,:w]*.30
    q=d/R*1.15+(n-.5)*1.25;I=np.clip(1.25-q-u*.62,0,1)*np.clip(1.7-u*.8,0,1);hu=np.clip(1.5-q*.9,0,1)*np.clip(u*1.8,0,1)
    c=cv2.resize(rampa(I).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);S=cv2.resize(hu,(W,H))[...,None]*.93;N=cv2.resize((np.array([24,26,32])*(.6+1.1*n[...,None])).astype(np.float32),(W,H));f[:]=np.clip(f*(1-S)+N*S,0,255).astype(np.uint8);k=np.clip(c.max(-1,keepdims=True)/255*1.3,0,1);f[:]=np.clip(f*(1-k)+c,0,255).astype(np.uint8)
    if u<.7: a=np.zeros((h,w),np.float32);cv2.circle(a,(int(x/4),int(y/4)),int(20+900*u),1,max(1,int(9*(1-u))));f[:]=np.clip(f+cv2.resize(cv2.GaussianBlur(a,(0,0),2.5),(W,H))[...,None]*np.array([150,210,255])*(1-u/.7)*.8,0,255).astype(np.uint8)
def arco(f,p,q,t,sem,k=1.,gr=5,amp=60): # rayo eléctrico entre dos puntos
    r=np.random.default_rng(int(t*18)*31+sem);L=[np.array(p,float),np.array(q,float)];a=amp
    for _ in range(6): M=[];[M.extend([L[i],(L[i]+L[i+1])/2+r.normal(0,a/2,2)]) for i in range(len(L)-1)];L=M+[L[-1]];a*=.55
    o=np.zeros((H//2,W//2),np.uint8);cv2.polylines(o,[(np.array(L)/2).astype(np.int32)],False,255,max(1,gr//2),cv2.LINE_AA);o=o.astype(np.float32);l=o[...,None]*np.array([1.,.98,.92])+cv2.GaussianBlur(o,(0,0),6)[...,None]*np.array([2.4,1.5,.5]);f[:]=np.clip(f+cv2.resize(l.astype(np.float32),(W,H))*k,0,255).astype(np.uint8)
def rayo(f,p,q,t,k): # repulsor
    o=np.zeros((H//4,W//4),np.float32);cv2.line(o,(int(p[0]/4),int(p[1]/4)),(int(q[0]/4),int(q[1]/4)),1,max(1,int(7*k+1.5*math.sin(t*80))),cv2.LINE_AA);l=o[...,None]*np.array([255,250,235])*1.1+cv2.GaussianBlur(o,(0,0),7)[...,None]*np.array([255,190,90])*2.2;f[:]=np.clip(f+cv2.resize(l.astype(np.float32),(W,H))*min(1,k),0,255).astype(np.uint8);arco(f,p,q,t,5,.6*min(1,k),3,40)
def choque(f,x,y,t,k,sem=2):
    l=capa();luzp(l,x,y,42+12*math.sin(t*70),(255,245,220),1.*k);luzp(l,x,y,240,(255,180,90),.26*k);suma(f,l);s=np.zeros((H//2,W//2,3),np.float32);r=np.random.default_rng(sem)
    for i in range(70): T=.16+.3*r.random();u=((t+r.random())/T)%1;an=r.random()*6.283;v=250+650*r.random();X=x+math.cos(an)*v*u;Y=y+math.sin(an)*v*u+300*u*u;cv2.line(s,(int(X/2),int(Y/2)),(int((X-math.cos(an)*34)/2),int((Y-math.sin(an)*34)/2)),(140*(1-u),220*(1-u),255*(1-u)),1+int(r.random()*2),cv2.LINE_AA)
    s=s+cv2.GaussianBlur(s,(0,0),4)*1.5;f[:]=np.clip(f+cv2.resize(s,(W,H))*k,0,255).astype(np.uint8)
# ---- CONFIANZA: barra que baja durante la historia (recurso gráfico, sin cifras)
NIV=[(5,1.,.72),(6,.72,.52),(7,.52,.30),(8,.30,.14),(9,.14,.0)];CAE={5:pal(5,'era')+.25,6:1.9,7:pal(7,'tony')+.45,8:pal(8,'murió'),9:pal(9,'lo')+.15}
def confianza(f,s,t):
    d={a:(b,c) for a,b,c in NIV}
    if s not in d: return f
    a,b=d[s];k=eio((t-CAE[s])/.55);v=a+(b-a)*k;en=eo((t-.05)/.35) if s==5 else 1.;y=250-(1-en)*260;im=P._capa(f);from PIL import ImageDraw as ID;dr=ID.Draw(im);x0,x1=120,960;ro=v<.35;dr.text((x0,y-34),'CONFIANZA',font=P._F(44),fill=(255,255,255,255),anchor='lm');dr.text((x1,y-34),'en Iron Man',font=P._F(34),fill=(200,205,214,255),anchor='rm');dr.rounded_rectangle([x0,y,x1,y+44],22,fill=(10,11,15,225),outline=(120,126,140,255),width=3);w=(x1-x0-12)*v
    if w>16: dr.rounded_rectangle([x0+6,y+6,x0+6+w,y+38],16,fill=(236,52,40,255) if ro else (246,176,60,255))
    wa=(x1-x0-12)*a
    if 0<k<1 and wa>w+4: dr.rounded_rectangle([x0+6+w,y+6,x0+6+wa,y+38],10,fill=(255,235,220,int(200*(1-k))))
    f=P.sombra_txt(f,60,y-90,1020,y+70,.5);sh=10*math.exp(-6*(t-CAE[s]))*math.sin(t*70) if t>CAE[s] else 0;f=P._une(f,im,en,dx=sh)
    if s==9 and k>=1 and int((t-CAE[s])*5)%2==0: f=P._une(f,(lambda q:(ID.Draw(q).rounded_rectangle([x0-6,y-6,x1+6,y+50],26,outline=(255,50,40,255),width=6),q)[1])(P._capa(f)))
    return f
CLAVE={0:['capitán','américa'],1:['nadie'],2:['robaron','planos'],3:['rival'],4:['lista','cazarlos'],5:['stingray','inocente'],6:['prisión','apagar'],7:['paralizó'],8:['murió'],9:['echaron'],10:['murió'],11:['vacía'],12:['lado','tony']}
def sub(f,s,t,y=1400,**k): return P.subtitulo(f,t,TI.W[s],CLAVE[s],y=y,**k)

# ================= ESCENAS (t local, d duración)
def duelo(t,k_iron=0.,foco=0.,z=1.,xi=860,xc=245,cong=False,sat_cap=1.,xt=0.,yb=1700):
    """Iron a la derecha, Capitán a la izquierda. foco 0=Iron nítido, 1=los dos"""
    f=prision(t,1.06*z,.5,.5,px=40*math.sin(t*.7),bl=5,luz=.85)
    pc=figura(f,'cap_a',1190*z,xc+xt,yb,tinte=(1.,.94,.98),luz=.92,b1=(60,60,255),b2=(110,70,70),refl=.32,blur=7*(1-foco),sat=sat_cap)
    pi=figura(f,'iron_vuela',1270*z,xi+xt,yb+40,tinte=(.94,.95,1.04),luz=.95,b1=(80,60,190),b2=(255,190,110),refl=.30)
    reactor(f,'iron_vuela',pi,t,1270*z,.9,ojos=.8);return f,pc,pi
def s0(t,d):
    ta=pal(0,'atacó');z=lerp(1.0,1.10,eio(t/d));f,pc,pi=duelo(t,foco=eio((t-.10)/.4),z=z,xt=lerp(30,0,eo(t/.6)),yb=lerp(1640,1700,eio(t/d)))
    p=pi(PT['iron_vuela']['p'][0]);q=pc(PT['cap_a']['s']);c=eio((t-ta+.30)/.30)
    if 0<c and t<d: l=capa();luzp(l,*p,26+20*c,(255,235,200),1.1*c);suma(f,l)
    k=eo((t-ta)/.10)*(1-eio((t-d+.35)/.3))
    if k>0: e=eo((t-ta)/.12);q2=(p[0]+(q[0]-p[0])*e,p[1]+(q[1]-p[1])*e);rayo(f,p,q2,t,k);choque(f,*q,t,k);f=tembl(f,t,16*math.exp(-(t-ta)*3)+3*k)
    return sub(f,0,t,1430)
def s1(t,d):
    z=lerp(1.,1.10,eio(t/d));f=prision(t+3,1.5,.42,.4,px=-40*t,bl=11,luz=.55);p=figura(f,'iron_vuela',2700*z,500,2700*z+235,tinte=(.95,.95,1.02),luz=.92,b1=(70,60,255),b2=(255,180,90));reactor(f,'iron_vuela',p,t,2700*z,.8,ojos=1.1);niebla(f,t,(50,45,90),.35,.6)
    f=P.tachado(f,'Lo controlaban',t-.05,y=1060,t_tacha=pal(1,'controlando')-.15,cps=26,x=175,tam=92);return sub(f,1,t,1430)
def s2(t,d):
    f=taller(t,1.12,lerp(.52,.60,eio(t/d)),.5,px=50*t,luz=.62,bl=1.2);tr=pal(2,'robaron')
    dis=cl((t-tr-.05)/1.15)*1.15;x=560
    l=capa();luzp(l,x,1330,240,(255,190,70),.45*(1-cl(dis)));suma(f,l);pinta_holo(f,'iron_flota',900,x,1330,t,1.,dis,giro=.35*math.sin(t*1.4-.4))
    k=int(t*FPS);xl=lerp(-420,1500,(t+.1)/(d*.95));c,a=el('l',k,NF['l']);extra(f,(c,a),1420,xl,1890,luz=1.7,tn=(1.15,1.,.85),refl=.22,blur=0);l=capa();luzp(l,xl+110,1230,150,(255,200,80),.55);suma(f,l);niebla(f,t,(90,70,50),.25,.6);return sub(f,2,t,1460)
def s3(t,d):
    f=taller(t+5,1.6,.72,.30,px=-60*t,bl=9,luz=.38,chis=False);n=1 if t<.35 else 3 if t<.65 else 7
    pos=[(540,620),(250,600),(830,600),(110,1010),(970,1010),(395,1030),(685,1030)]
    for i in range(n): u=t-[0,.35,.35,.65,.65,.65,.65][i];x,y=pos[i];pinta_holo(f,'iron_flota',400,x,y,t+i,al=.95*min(1,.25+u*6),giro=t*1.1+i*.8)
    c,a=el('t',int(t*FPS),NF['t']);extra(f,(c,a),1500,540,1960,luz=1.9,tn=(1.1,1.,.95));l=capa();luzp(l,505,1145,120,(255,210,90),.7);suma(f,l);niebla(f,t,(80,60,45),.35,.6);return sub(f,3,t,1450)
LI=['BEETLE','STILT-MAN','STINGRAY','LOS GUARDIAS']
def s4(t,d):
    ts=pal(4,'salió')-.15
    if t<ts:
        f=taller(t+8,1.15,.40,.46,px=-40*t,pz=.14,bl=2.5,luz=.7);p=figura(f,'tony_combate',1420+50*t,345,1860,tinte=(.95,.97,1.),luz=.95,b1=(255,170,80),b2=(50,130,255),refl=.2)
        f=P._une(f,_lista(f,t));niebla(f,t,(90,70,50),.2,.7);return sub(f,4,t,1450)
    u=t-ts;f=fondo3('v',int(u*FPS));e=eo(u/.5);al=lerp(420,1500,eio(u/1.35))
    y=lerp(1050,1640,eio(u/1.35))+18*math.sin(t*5);p=figura(f,'iron_vuela',al,540+90*math.sin(u*2.6),y,rot=-10*math.sin(u*2.6),tinte=(1.02,.95,1.),b1=(255,150,120),b2=(120,190,255));reactor(f,'iron_vuela',p,t,al,1.,ojos=.8,ch=1.35,manos=.9)
    f=sub(f,4,t,1450)
    if u<.22: f=barrido(s4(ts-1e-3,d),f,u/.22,-1)
    return f
def _lista(f,t):
    from PIL import ImageDraw as ID;im=P._capa(f);d=ID.Draw(im);x=600;d.text((x,215),'LA LISTA',font=P._F(58),fill=(255,196,92,int(255*eo(t/.25))),anchor='lm');d.line([x,258,x+360*eo(t/.4),258],fill=(255,196,92,255),width=4)
    for i,n in enumerate(LI):
        u=(t-.15-.17*i)/.22
        if u<=0: continue
        yy=322+i*90;d.rounded_rectangle([x,yy-34,x+400,yy+40],12,fill=(8,12,20,int(190*eo(u))),outline=(96,140,190,int(200*eo(u))),width=2);d.rectangle([x+22,yy-13,x+50,yy+15],outline=(255,196,92,int(255*eo(u))),width=4);d.text((x+72,yy+2),n,font=P._F(42),fill=(255,255,255,int(255*eo(u))),anchor='lm')
    return im
def s5(t,d):
    f=fondo3('m',int(t*FPS));k=int(t*FPS);xh=lerp(640,430,eio(t/d))+30*math.sin(t*2);yh=1190+24*math.sin(t*3.1);c,a=el('h',k,NF['h'])
    al=lerp(560,700,eio(t/d));y=lerp(930,1010,eio(t/d))+16*math.sin(t*4);p=figura(f,'iron_vuela',al,lerp(500,640,eio(t/d)),y,rot=9*math.sin(t*1.7+.5),tinte=(1.02,.98,.92),luz=.92,b1=(170,190,200),b2=(230,210,170));reactor(f,'iron_vuela',p,t,al,.9,ojos=.7,ch=1.15,manos=.8)
    extra(f,(c,a),700,xh,yh+330,luz=1.5,tn=(1.2,1.1,.8));l=np.zeros((H//2,W//2,3),np.float32);r=np.random.default_rng(4)
    for i in range(90): u=(t*2.2+r.random())%1;X=xh-90+r.normal(0,60)-u*60;Y=yh+300-r.random()*120*math.sin(math.pi*u)+u*150;cv2.circle(l,(int(X/2),int(Y/2)),1+int(3*r.random()*u),(200*(1-u),205*(1-u),190*(1-u)),-1,cv2.LINE_AA)
    f=np.clip(f+cv2.resize(cv2.GaussianBlur(l,(0,0),1.6),(W,H))*1.1,0,255).astype(np.uint8)
    q=pal(5,'era')
    if t<q: f=P.etiqueta(f,(xh-190,yh-215,xh+190,yh+150),'STINGRAY',t-pal(5,'stingray')+.05,col=(255,70,50))
    else: f=P.etiqueta(f,(xh-190,yh-215,xh+190,yh+150),'INOCENTE',t-q+.6,col=(90,230,130))
    return sub(f,5,t,1490)
def s6(t,d):
    ta=pal(6,'apagar')-.1;z=lerp(1.02,1.16,eio(t/d));f=prision(t+9,z,.5,.5,px=0,pz=.15,luz=lerp(.95,.55,eio((t-ta)/1.6)))
    on=C.setdefault('gon',parte(cv2.imread(f'{D}/fr/gon.jpg')));cc=[(250,1240,560),(830,1240,560),(130,1480,840),(950,1480,840),(-10+20,1900,1330),(1070-10,1900,1330)]
    # Iron flota al fondo del pasillo y avanza
    ai=lerp(520,1000,eio(t/d));yi=lerp(1210,1390,eio(t/d))+14*math.sin(t*3);p=figura(f,'iron_flota',ai,540,yi,tinte=(1.,.97,.97),b1=(60,60,230),b2=(60,60,230));reactor(f,'iron_flota',p,t,ai,1.,ojos=.5,ch=.55,manos=1.)
    for i,(x,y,a) in enumerate(cc):
        x=540+(x-540)*z/1.02;ap=ta+.26*i;u=t-ap;ca=on if u<0 else el('g',int(u*FPS),NF['g']);sx=1 if x<540 else -1;extra(f,ca,a*z,x,y*1.0,luz=1.75,tn=(.9,.9,1.25),flip=x>540,refl=.18,blur=3 if i>3 else 0)
        esc=a*z/1440;vis=[(x+0,y-a*z*(1-.135)),(x+0,y-a*z*(1-.285))];l=capa();k=1. if u<0 else max(0,1-u*2.2)*(1 if math.sin(t*75)>-.2 else .2)
        if k>0: [luzp(l,vx,vy,34*esc*1.3,(255,220,110),.75*k) for vx,vy in vis];suma(f,l)
        if 0<=u<.5: arco(f,(x-60*esc,y-a*z*.75),(x+70*esc,y-a*z*.55),t,i,1-u*2,3,70*esc)
    return sub(f,6,t,1450)
def s7(t,d):
    tp=pal(7,'tony')+.38;k=eo((t-tp)/.12);T=min(t,tp+.02)
    if t<tp:
        f,pc,pi=duelo(T+4,foco=1.,z=1.04+.03*T,xc=lerp(190,265,eio(t/tp)),yb=1700);l=capa();p=pi(PT['iron_vuela']['p'][0]);luzp(l,*p,60*cl((t-tp+.5)/.4)+1,(255,240,200),1.);suma(f,l)
    else: # el mundo se detiene y pierde color; acercamiento lento a la mirada del Capitán
        u=t-tp;e=eio(u/(d-tp));z=lerp(1.10,2.75,e);f=prision(T+4,1.15*lerp(1,1.5,e),.42,.45,bl=6+8*e,luz=.6,al=0);f=tinte(f,.25,1.05,(1.1,.95,.85));yb=lerp(1720,3730,e);xc=lerp(300,640,e)
        pc=figura(f,'cap_a',1190*z,xc,yb,tinte=(1.12,.98,.88),luz=.86,b1=(255,190,110),b2=(150,100,70),sat=lerp(1.,.28,cl(u/.5)));ch=pc(PT['cap_a']['r']);am=math.exp(-u*1.5)
        for i in range(4):
            r=np.random.default_rng(i*7+int(t*12));pq=pc((r.uniform(.2,.6),r.uniform(.05,.6)));arco(f,ch,pq,t,i,.95*am+.12,4,110)
        l=capa();luzp(l,*ch,150,(255,200,110),.8*am);suma(f,l)
        if u<.12: f=tembl(f,t,14)
        if u>.75: f=P.sombra_txt(f,80,1400,1000,1560,.7);pinta(f,'Esa mirada no lo dejó en paz','inst',80,540,1480,(235,235,235),al=eo((u-.75)/.35))
    return sub(f,7,t,1430) if t<tp+.72 else f
def cielo_alto(t):
    k='esp'
    if k not in C:
        r=np.random.default_rng(12);b=np.zeros((H,W,3),np.float32);yy=np.linspace(0,1,H)[:,None,None];b+=np.array([26,14,12])*(1-yy)+np.array([50,26,20])*yy
        for _ in range(420): x,y=r.integers(W),r.integers(H);v=r.random()**3;cv2.circle(b,(int(x),int(y)),1+int(v*2),(255*v+40,)*3,-1,cv2.LINE_AA)
        # curva de la Tierra abajo
        Y,X=np.mgrid[0:H,0:W].astype(np.float32);dd=np.hypot(X-540,Y-4300)-2650;at=np.exp(-np.clip(dd,0,None)/60);n=cv2.resize(_nb[1][:480,:270],(W,H),interpolation=cv2.INTER_CUBIC);n2=cv2.resize(_nb[2][:240,:135],(W,H),interpolation=cv2.INTER_CUBIC);ti=(np.array([110,62,26])*(.5+.9*n[...,None])+np.clip(n*1.4+n2*.6-1.05,0,1)[...,None]*190)*np.clip(.35+(-dd)/900,0,1)[...,None];m=np.clip(-dd/3,0,1)[...,None];b=b*(1-m)+ti*m+at[...,None]*(1-m)*np.array([255,170,80])*.95+np.exp(-np.abs(dd)/9)[...,None]*np.array([255,220,170])*.6;C[k]=np.clip(b,0,255).astype(np.uint8)
    M=cv2.getRotationMatrix2D((540,960),-3+2.2*t,1.12+.03*t);return cv2.warpAffine(C[k],M,(W,H),borderMode=cv2.BORDER_REFLECT)
def s8(t,d):
    f=cielo_alto(t);tm_=pal(8,'murió');c,a=el('r',int(t*FPS*(1 if t<tm_ else 1)),NF['r']);z=lerp(1250,1650,eio(t/d));e=z/c.shape[0];c2=cv2.resize(c,None,fx=e,fy=e);a2=cv2.resize(a,None,fx=e,fy=e);x=lerp(600,520,t/d);y=lerp(1660,1900,eio(t/d))
    ai=lerp(520,420,eio(t/d));p=figura(f,'iron_vuela',ai,lerp(800,850,t/d),lerp(900,820,t/d),rot=-12,tinte=(.95,.95,1.),b1=(60,140,255),b2=(60,150,255));reactor(f,'iron_vuela',p,t,ai,.9,ojos=.6,ch=.7)
    mk=np.zeros((H,W),np.float32);cc=np.zeros((H,W,3),np.uint8);q=np.zeros((H,W,3),np.uint8);pega(q,np.repeat((a2*255)[...,None],3,2),a2,x,y);mk=q[...,0].astype(np.float32)/255
    k=eo((t-.15)/.8);llamas(f,mk,t,.5+.5*k);pega(f,np.clip(c2*np.array([.5,.8,1.3])*1.2,0,255),a2*.96,x,y);llamas(f,mk*.62,t+.7,.55*k);CH2.pinta(f,t*1.5,1.2)
    f=tinte(f,lerp(1,.55,eio((t-tm_)/.6)),1.,(1,1,1));f=oscuro(f,1-.45*eio((t-tm_-.25)/.8));return sub(f,8,t,1450)
def s9(t,d):
    f=taller(t+14,1.35,.62,.36,px=-20*t,bl=10,luz=.42,chis=False);l=capa();luzp(l,540,760,520,(70,120,235),.55);suma(f,l);te=pal(9,'echaron')-.15;e=eio((t-te)/.9)
    c,a=el('n',int(t*FPS),NF['n']);extra(f,(c,a),1900*lerp(1.02,.95,e),540,1700,luz=1.6,tn=(.8,.9,1.2),blur=lerp(0,5,e));niebla(f,t,(60,60,95),.45,.45)
    p=figura(f,'tony_capucha',lerp(1330,1620,e),lerp(540,600,e),lerp(1830,2000,e),tinte=(.94,.96,1.03),luz=lerp(.9,.8,e),b1=(60,120,255),b2=(60,120,255));f=oscuro(f,1-.25*e);return sub(f,9,t,1450)
def s10(t,d):
    tm_=pal(10,'murió')-.02
    X,Y=540,820
    if t<tm_+.30: f=fondo3('c',int(t*FPS))
    else: f=np.zeros((H,W,3),np.uint8)+np.array([12,10,12],np.uint8)
    if t<tm_+.12:
        y=1290+12*math.sin(t*3);al=lerp(900,980,t/d);p=figura(f,'iron_flota',al,540,y,rot=2*math.sin(t*2),tinte=(1.,.95,.98),b1=(255,150,130),b2=(255,150,130));reactor(f,'iron_flota',p,t,al,1.,ojos=.5,ch=.9,manos=.9)
        u=(t-(tm_-.75))/.75
        if u>0: # misil
            q=lerp(0,1,u**1.7);mx_,my=lerp(1250,X+40,q),lerp(130,Y,q);l=capa();L=lambda s:(mx_+(1250-X)*s*1.0,my-(Y-130)*s*1.0);[luzp(l,*L(s),26*(1-s*1.6)+10,(120,190,255) if s<.12 else (90,100,130),.75*(1-s*2)) for s in np.linspace(0,.45*min(1,u*2),26)];luzp(l,mx_,my,46,(210,240,255),1.2);suma(f,l)
    u=t-tm_
    if u>0: explosion(f,X,Y,u*1.05);f=tembl(f,t,34*math.exp(-u*2.6))
    if u>.8: f=oscuro(f,1-.62*eio((u-.8)/.7))
    return sub(f,10,t,1450) if u<.75 else f
def s11(t,d):
    ta=pal(11,'la');tv=pal(11,'vacía');tc=tv+.62
    if t<tc:
        f=taller(t+18,1.25,.35,.42,bl=12,luz=.16,chis=False);niebla(f,t,(60,62,72),.75,.05,1.2);al=1640+60*t;x,y=560,1850;en=eio(t/.5);v=cl((t-ta+.05)/(tv-ta+.1));hs,ha=holo('iron_mark3',1500)
        def ex(c,a,w,h):
            yl=int(h*v);g=np.clip((np.arange(h)-yl)/6,0,1)[:,None].astype(np.float32);E=cv2.resize(hs,(w,h));hueco_=np.array([22,16,10],np.float32)*a[...,None]+np.clip(E,0,1.6)[...,None]*np.array([255,205,90]);sc=np.exp(-((np.arange(h)-yl)/5.)**2)[:,None,None]*(1 if 0<v<1 else 0);return c*g[...,None]+hueco_*(1-g[...,None])+sc*a[...,None]*np.array([255,240,200]),a
        p=figura(f,'iron_mark3',al,x,y,tinte=(.92,.93,1.),luz=.82*en,b1=(50,120,255),b2=(255,170,90),refl=.15,ex=ex);
        if v<.25: reactor(f,'iron_mark3',p,t,al,.7*(1 if math.sin(t*31)>-.3 else .3)*en,ojos=0)
        CH1.pinta(f,t,.9*en)
        if t>tv-.02: pinta(f,'VACÍA','anton',300,540,760,(255,255,255),(60,150,255),al=eo((t-tv)/.12),esc=lerp(1.35,1.,eo((t-tv)/.2)))
        return sub(f,11,t,1450) if t<tv-.02 else f
    u=t-tc;f=taller(t+18,1.1,.47,.47,px=-40*u,bl=3,luz=.72);figura(f,'tony_combate',1600+40*u,470,1900,tinte=(1.02,.98,.96),b1=(255,190,90),b2=(50,130,255),refl=.2);l=capa();luzp(l,850,760,230,(255,190,70),.5);suma(f,l);pinta_holo(f,'iron_mark3',620,850,1010,t,1.,giro=.5*math.sin(t*2.4))
    from PIL import ImageDraw as ID;im=P._capa(f);dd=ID.Draw(im);dd.rounded_rectangle([190,1400,890,1500],20,fill=(8,12,20,225),outline=(255,196,92,255),width=3);dd.text((540,1450),'A control remoto',font=P._F(64),fill=(255,255,255,255),anchor='mm');f=P._une(f,im,eo(u/.15),esc=1+.1*(1-eo(u/.25)));return f
def lados(t,z=1.):
    a=taller(t+22,1.2,.42,.45,bl=5,luz=.7);p=figura(a,'tony_prueba',1600*z,330,2060,tinte=(.94,.98,1.04),b1=(60,150,255),b2=(255,190,90));reactor(a,'tony_prueba',p,t,1640*z,1.)
    b=prision(t+22,1.2,.5,.5,bl=5,luz=.8);b=tinte(b,.55,1.,(1.5,1.,.55));figura(b,'cap_i',1530*z,790,2040,tinte=(1.05,.98,.94),b1=(255,180,110),b2=(255,170,100))
    m=np.zeros((H,W),np.uint8);dx=int(12*math.sin(t*1.3));A,B=620+dx,470+dx;cv2.fillPoly(m,[np.array([[A,0],[W,0],[W,H],[B,H]],np.int32)],255,cv2.LINE_AA);k=(m/255.)[...,None];f=(a*(1-k)+b*k).astype(np.uint8);o=np.zeros((H,W),np.float32);cv2.line(o,(A,0),(B,H),1,7,cv2.LINE_AA);f=np.clip(f+cv2.resize((o[...,None]*255+cv2.GaussianBlur(o,(0,0),22)[...,None]*np.array([200,210,255])*2.).astype(np.float32),(W,H)),0,255).astype(np.uint8);return f
def s12(t,d):
    tq=pal(12,'mándaselo')-.10;f=lados(t,1+.02*t);e=eo((t-.1)/.3)
    if t<tq:
        pinta(f,'TONY','anton',190,lerp(-200,265,e),235,(255,255,255),(255,150,40));pinta(f,'CAP','anton',190,lerp(1280,850,e),235,(255,255,255),(60,130,255));return sub(f,12,t,1480)
    u=t-tq;pa=f.copy();pinta(pa,'TONY','anton',190,265,235,(255,255,255),(255,150,40));pinta(pa,'CAP','anton',190,850,235,(255,255,255),(60,130,255));g=oscuro(cv2.GaussianBlur(f,(0,0),18),.45);g=P.celulares(g,pa,u,t_pasa=.62,y=590,alto=760)
    if u>.9: g=P.llamado(g,'Comenta','TONY o CAP',u-.9,y=300)
    return sub(g,12,t,1450)
E_=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12]
def cuadro(i):
    t=i/FPS;s=max(k for k in range(13) if T0[k]<=t+1e-6);u=t-T0[s];d=DU[s];f=E_[s](u,d);f=confianza(f,s,u)
    return acabado(f,i,grano=4.5,vin=.5)
if __name__=='__main__':
    if sys.argv[1]=='fotos':
        import time
        for s in ([int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(13)):
            tt=time.time();fr=[cuadro(min(N-1,int((T0[s]+DU[s]*k)*FPS))) for k in(.12,.4,.68,.93)];cv2.imwrite(f'q/s{s:02d}.jpg',np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in fr]));print(s,round((time.time()-tt)/4,1),'s/cuadro',flush=True)
    else:
        a,b=[int(N*float(x)) for x in sys.argv[2:4]];p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','slow','-b:v','18M','-maxrate','24M','-bufsize','36M','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
        for i in range(a,b):
            p.stdin.write(cuadro(i).tobytes())
            if i%48==0: print(i,b,flush=True)
        p.stdin.close();p.wait();print('LISTO',flush=True)
