"""efectos_fig.py — efectos del short de Iron Man hechos GENERALES: sirven con cualquier figura y tema (31-dic-2026).
Uso: import efectos_fig as E; E.carpeta('/home/claude/mi_tema')  -> usa img/*.png (figuras y fondos) y fr/ (cuadros 3D).
Colores en BGR. Cada tema cambia color, puntos de luz (PT) y fondo; la técnica es la misma. Ver TEMAS en COMANDOS_PRO.md."""
import sys,os,math,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import vivo as V;from vivo import *;from vivo import _nb;import pro as P
def carpeta(d):
    V.D=d;C.clear();NF.clear();r=f'{d}/fr'
    for x in (os.listdir(r) if os.path.isdir(r) else []):
        if x[1:4].isdigit(): NF[x[0]]=NF.get(x[0],0)+1
ORO=(255,196,92);AZ=(255,215,120);CAL=(60,150,255)   # BGR para luces
C={}
def tm(n):
    if n not in C: C[n]=Toma(n,fuego=False)
    return C[n]
PT={}   # puntos de luz por figura, en fracción de la imagen: PT['nombre']=dict(r=(pecho),e=(ojos),p=[(manos)],b=[(pies)])
def fig(n,flip=False):
    k=('f',n,flip)
    if k not in C:
        im=cv2.imread(f'{V.D}/img/{n}.png',-1);im=cv2.copyMakeBorder(im,30,30,30,30,cv2.BORDER_CONSTANT,value=(0,0,0,0))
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
    k=min(k,mx_-1);im=cv2.imread(f'{V.D}/fr/{p}{k:03d}.jpg') if isinstance(k,int) else None;return parte(im)
def parte(im): h,w=im.shape[:2];return im[:,:w//2].astype(np.float32),cv2.GaussianBlur(im[:,w//2:,1],(3,3),0).astype(np.float32)/255
NF={}   # cuadros 3D por prefijo; lo llena carpeta()
def extra(f,ca,alto,x,y,luz=1.4,tn=(1,1,1),flip=False,refl=0.,blur=0,al=1.,mul=1.):
    c,a=ca;e=alto/c.shape[0];it=cv2.INTER_AREA if e<1 else cv2.INTER_LINEAR;c=cv2.resize(c,None,fx=e,fy=e,interpolation=it);a=cv2.resize(a,None,fx=e,fy=e,interpolation=it)
    if flip: c,a=c[:,::-1],a[:,::-1]
    c=np.clip(c*np.array(tn,np.float32)*luz,0,255)
    if blur>.5: c=cv2.GaussianBlur(c,(0,0),blur);a=cv2.GaussianBlur(a,(0,0),blur)
    if refl: g=np.clip(1-np.arange(c.shape[0])/(alto*.5),0,1).astype(np.float32)[:,None]*refl;pega(f,cv2.blur(c[::-1],(9,21))*g[...,None],cv2.blur(np.ascontiguousarray(a[::-1]),(9,21))*g,x,y+c.shape[0]-alto*.09)
    pega(f,c*al,a*al,x,y)
def fondo3(p,k): return cv2.resize(cv2.imread(f'{V.D}/fr/{p}{max(0,min(k,NF[p]-1)):03d}.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4)
CH1=Chispas(70,5,(50,140,255));CH2=Chispas(140,6,(40,120,255),grande=1.3);CHB=Chispas(60,7,(255,200,110))
def soldadura(f,t,x,y,k=1.): # chispas del brazo robot
    l=np.zeros((H//2,W//2,3),np.float32);r=np.random.default_rng(3)
    for i in range(60):
        T=.35+.4*r.random();u=((t+r.random()*T)/T)%1;an=-math.pi*(.05+.9*r.random());v=260+330*r.random();X=x+math.cos(an)*v*u*.8;Y=y+math.sin(an)*v*u*.8+380*u*u;X2,Y2=X-math.cos(an)*16,Y-(math.sin(an)*v+760*u)*.035;cv2.line(l,(int(X/2),int(Y/2)),(int(X2/2),int(Y2/2)),(60*(1-u),170*(1-u),255*(1-u)),1,cv2.LINE_AA)
    l=l*1.3+cv2.GaussianBlur(l,(0,0),5)*1.6;f[:]=np.clip(f+cv2.resize(l,(W,H))*k,0,255).astype(np.uint8);q=capa();luzp(q,x,y,60+10*math.sin(t*50),(150,210,255),.8*k*(.7+.3*math.sin(t*63)));suma(f,q)
def lugar(n,t,z=1.05,cx=.5,cy=.5,px=0,pz=.12,bl=0,luz=.9,bruma=None,pulso=0.):
    """cualquier fondo de biblioteca/ copiado a img/n.png: cámara con profundidad, bruma de color y luz que late"""
    f=tm(n).cuadro(t,cx,cy,z,px=px,pz=pz)
    if pulso: f=np.clip(f*(1+pulso*math.sin(t*5.2)),0,255).astype(np.uint8)
    if bruma: niebla(f,t,bruma,.35,.45,1.5)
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
TINTE_FUEGO=[None]   # None=naranja; (b,g,r) 0-1 para fuego verde, azul, morado
def rampa(I):
    i=np.clip(I,0,.999)*6;k=i.astype(int);u=(i-k)[...,None];c=RAMP[k]*(1-u)+RAMP[k+1]*u
    if TINTE_FUEGO[0] is None: return c
    l=c.max(-1,keepdims=True);w=np.clip((l-225)/30,0,1)**2*.30;b=.25+.60*np.clip(I,0,1)[...,None];return l*b*(np.array(TINTE_FUEGO[0],np.float32)*(1-w)+w)
def llamas(f,a,t,k=1.): # fuego que sube desde una silueta (a: máscara a pantalla completa)
    m=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);h,w=m.shape;ac=m*.75;n1=cv2.resize(_nb[1],(900,900));n2=_nb[2]
    A=n1[int(900-(t*170)%420-h):][:h,:w];B=n2[int(700-(t*330)%200-h):][:h,100:100+w];N=(A*.55+B*.6)*(1 if TINTE_FUEGO[0] is None else 1.25)
    for i in range(1,18): s=i*7;sh=np.roll(m,-s,0);sh[-s:]=0;sh=cv2.GaussianBlur(np.roll(sh,int(5*math.sin(t*9+i*.6)*i/8),1),(0,0),.6+i*.75);ac=np.maximum(ac,sh*(1-i/19)*.98)
    I=np.clip(cv2.GaussianBlur(ac,(0,0),1.6)*1.9-N*1.35,0,1)*k*np.clip(np.minimum(np.arange(w),np.arange(w)[::-1])/14.,.55,1)[None];I=cv2.GaussianBlur(I,(0,0),1.1);c=cv2.resize(rampa(I).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);g=cv2.resize(cv2.GaussianBlur(rampa(I*.9).astype(np.float32),(0,0),14),(W,H));f[:]=np.clip(f*(1-np.clip(c.max(-1,keepdims=True)/255,0,1)*.7)+c+g*(.55 if TINTE_FUEGO[0] is None else .3),0,255).astype(np.uint8)
def explosion(f,x,y,u): # bola de fuego que crece y deja humo
    h,w=H//4,W//4;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot(xx-x/4,yy-y/4);R=(40+330*eo(u/1.1));o=int(u*70);o=int(u*60);NB=cv2.resize(_nb[2],(350,350),interpolation=cv2.INTER_AREA);n=_nb[1][o:o+h,:w]*.42+_nb[2][60+o:60+o+h,90:90+w]*.38+np.vstack([NB,NB[::-1]])[o:o+h,:w]*.30
    q=d/R*1.15+(n-.5)*1.25;I=np.clip(1.25-q-u*.62,0,1)*np.clip(1.7-u*.8,0,1);hu=np.clip(1.5-q*.9,0,1)*np.clip(u*1.8,0,1)
    c=cv2.resize(rampa(I).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);S=cv2.resize(hu,(W,H))[...,None]*.93;N=cv2.resize((np.array([24,26,32])*(.6+1.1*n[...,None])).astype(np.float32),(W,H));f[:]=np.clip(f*(1-S)+N*S,0,255).astype(np.uint8);k=np.clip(c.max(-1,keepdims=True)/255*1.3,0,1);f[:]=np.clip(f*(1-k)+c,0,255).astype(np.uint8)
    if u<.7: a=np.zeros((h,w),np.float32);cv2.circle(a,(int(x/4),int(y/4)),int(20+900*u),1,max(1,int(9*(1-u))));f[:]=np.clip(f+cv2.resize(cv2.GaussianBlur(a,(0,0),2.5),(W,H))[...,None]*np.array([150,210,255])*(1-u/.7)*.8,0,255).astype(np.uint8)
def arco(f,p,q,t,sem,k=1.,gr=5,amp=60,col=(2.4,1.5,.5)): # rayo eléctrico entre dos puntos
    r=np.random.default_rng(int(t*18)*31+sem);L=[np.array(p,float),np.array(q,float)];a=amp
    for _ in range(6): M=[];[M.extend([L[i],(L[i]+L[i+1])/2+r.normal(0,a/2,2)]) for i in range(len(L)-1)];L=M+[L[-1]];a*=.55
    o=np.zeros((H//2,W//2),np.uint8);cv2.polylines(o,[(np.array(L)/2).astype(np.int32)],False,255,max(1,gr//2),cv2.LINE_AA);o=o.astype(np.float32);l=o[...,None]*np.array([1.,.98,.92])+cv2.GaussianBlur(o,(0,0),6)[...,None]*np.array(col);f[:]=np.clip(f+cv2.resize(l.astype(np.float32),(W,H))*k,0,255).astype(np.uint8)
def rayo(f,p,q,t,k,col=(255,190,90)): # repulsor
    o=np.zeros((H//4,W//4),np.float32);cv2.line(o,(int(p[0]/4),int(p[1]/4)),(int(q[0]/4),int(q[1]/4)),1,max(1,int(7*k+1.5*math.sin(t*80))),cv2.LINE_AA);l=o[...,None]*np.array([255,250,235])*1.1+cv2.GaussianBlur(o,(0,0),7)[...,None]*np.array(col)*2.2;f[:]=np.clip(f+cv2.resize(l.astype(np.float32),(W,H))*min(1,k),0,255).astype(np.uint8);arco(f,p,q,t,5,.6*min(1,k),3,40,tuple(c/110 for c in col))
def choque(f,x,y,t,k,sem=2,col=(255,180,90)):
    l=capa();luzp(l,x,y,42+12*math.sin(t*70),(255,245,220),1.*k);luzp(l,x,y,240,col,.26*k);suma(f,l);s=np.zeros((H//2,W//2,3),np.float32);r=np.random.default_rng(sem)
    for i in range(70): T=.16+.3*r.random();u=((t+r.random())/T)%1;an=r.random()*6.283;v=250+650*r.random();X=x+math.cos(an)*v*u;Y=y+math.sin(an)*v*u+300*u*u;cv2.line(s,(int(X/2),int(Y/2)),(int((X-math.cos(an)*34)/2),int((Y-math.sin(an)*34)/2)),(140*(1-u),220*(1-u),255*(1-u)),1+int(r.random()*2),cv2.LINE_AA)
    s=s+cv2.GaussianBlur(s,(0,0),4)*1.5;f[:]=np.clip(f+cv2.resize(s,(W,H))*k,0,255).astype(np.uint8)

def barra(f,texto,v,t=9.,der='',antes=None,y=250,oro=(246,176,60),rojo=(236,52,40)):
    """barra que cuenta la historia (CONFIANZA, PODER, VIDAS, MAGIA...). v 0-1; antes= valor previo para ver el trozo que se pierde"""
    from PIL import ImageDraw as ID;en=eo(t/.35);im=P._capa(f);d=ID.Draw(im);A=f.shape[1];x0,x1=120,A-120;d.text((x0,y-34),texto,font=P._F(44),fill=(255,255,255,255),anchor='lm');d.text((x1,y-34),der,font=P._F(34),fill=(200,205,214,255),anchor='rm');d.rounded_rectangle([x0,y,x1,y+44],22,fill=(10,11,15,225),outline=(120,126,140,255),width=3);w=(x1-x0-12)*v
    if antes and antes>v: d.rounded_rectangle([x0+6+w,y+6,x0+6+(x1-x0-12)*antes,y+38],10,fill=(255,235,220,170))
    if w>16: d.rounded_rectangle([x0+6,y+6,x0+6+w,y+38],16,fill=(*(rojo if v<.35 else oro),255))
    return P._une(P.sombra_txt(f,60,y-90,A-60,y+70,.5),im,en,dy=-(1-en)*200)
