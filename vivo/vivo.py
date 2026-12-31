"""vivo.py - convierte imágenes y figuras quietas en tomas con profundidad y movimiento (Fábrica, 30-dic-2026).
Toma: fondo con cámara 2.5D (profundidad MiDaS) + fuego/humo que fluye. Figura: giro leve, capa al viento, luz con normales."""
import cv2,numpy as np,math,os
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import onnxruntime as ort
W,H=1080,1920; D=os.path.dirname(os.path.abspath(__file__))
_s=None
def prof(bgr):
    global _s
    if _s is None: _s=ort.InferenceSession('/home/claude/modelos/midas_small.onnx')
    x=cv2.resize(bgr[...,::-1],(256,256),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    x=((x-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
    d=_s.run(None,{_s.get_inputs()[0].name:x})[0].squeeze(); lo,hi=np.percentile(d,[2,98]); return np.clip((d-lo)/(hi-lo+1e-6),0,1).astype(np.float32)
def ruido(w,h,esc,seed):
    r=np.random.default_rng(seed).random((max(2,h//esc),max(2,w//esc))).astype(np.float32); return cv2.resize(r,(w,h),interpolation=cv2.INTER_CUBIC)
def lerp(a,b,k): return a+(b-a)*k
def cl(k): return 0. if k<0 else 1. if k>1 else k
def eo(k): return 1-(1-cl(k))**4
def eio(k): k=cl(k); return 4*k**3 if k<.5 else 1-(-2*k+2)**3/2
def back(k,s=1.7): k=cl(k); return 1+(s+1)*(k-1)**3+s*(k-1)**2

class Toma:
    def __init__(s,n,fuego=True):
        s.im=cv2.imread(f'{D}/img/{n}.png'); s.h,s.w=s.im.shape[:2]
        d=prof(s.im); d=cv2.resize(d,(480,270),interpolation=cv2.INTER_CUBIC); d=cv2.dilate(d,np.ones((5,5))); s.d=cv2.GaussianBlur(d,(0,0),4)
        p=cv2.resize(s.im,(480,270),interpolation=cv2.INTER_AREA); hsv=cv2.cvtColor(p,cv2.COLOR_BGR2HSV).astype(np.float32)
        br=np.clip((hsv[...,2]-150)/80,0,1)*np.clip((hsv[...,1]-90)/80,0,1); s.m=cv2.GaussianBlur(cv2.dilate(br,np.ones((5,5))),(0,0),4)*(1. if fuego else 0.)
        n1=ruido(480,270,22,3)-.5; s.fx=n1*26; s.fy=-(18+30*ruido(480,270,16,4)); s.m=np.clip(s.m,0,1).astype(np.float32)
    def cuadro(s,t,cx,cy,z=1.,px=0.,py=0.,pz=0.,flujo=1.,out=(W,H)):
        """cx,cy centro (0..1) del encuadre; z acercamiento; px/py desplazamiento de cámara (px); pz empuje en profundidad."""
        t,cx,cy,z,px,py,pz=map(float,(t,cx,cy,z,px,py,pz)); w,h=out; q=4; gw,gh=w//q,h//q; esc=s.h/h/z*1.0 if h>=w else s.w/w/z
        gx,gy=np.meshgrid((np.arange(gw,dtype=np.float32)+.5)*q-w/2,(np.arange(gh,dtype=np.float32)+.5)*q-h/2)
        X=cx*s.w+gx*esc; Y=cy*s.h+gy*esc
        dd=cv2.remap(s.d,X*(480/s.w)-.5,Y*(270/s.h)-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)-.45
        k=1-pz*dd; X=cx*s.w+gx*esc*k+px*dd; Y=cy*s.h+gy*esc*k+py*dd
        up=lambda a:cv2.resize(a,(w,h),interpolation=cv2.INTER_LINEAR)
        base=cv2.remap(s.im,up(X),up(Y),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        if flujo>0:
            sx,sy=X*(480/s.w)-.5,Y*(270/s.h)-.5
            m=cv2.remap(s.m,sx,sy,cv2.INTER_LINEAR)*flujo
            if m.max()>.05:
                fx=cv2.remap(s.fx,sx,sy,cv2.INTER_LINEAR); fy=cv2.remap(s.fy,sx,sy,cv2.INTER_LINEAR); T=.9
                a=(t/T)%1; b=(a+.5)%1; wa=1-abs(2*a-1)
                A=cv2.remap(s.im,up(X-fx*m*(a-.5)*2.6),up(Y-fy*m*(a-.5)*2.6),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
                B=cv2.remap(s.im,up(X-fx*m*(b-.5)*2.6),up(Y-fy*m*(b-.5)*2.6),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
                f=cv2.addWeighted(A,wa,B,1-wa,0); M=up(np.clip(m*1.6,0,1))[...,None]
                fl=1+.16*math.sin(t*17)*math.sin(t*7.3+1)+.06*math.sin(t*31); base=(base*(1-M)+np.clip(f*(1+(fl-1)*1.),0,255)*M).astype(np.uint8)
        return base

class Figura:
    def __init__(s,n,recorte=None,capa=True):
        im=cv2.imread(f'{D}/img/{n}.png',-1)
        if recorte: x0,y0,x1,y1=[int(v) for v in np.array(recorte)*[im.shape[1],im.shape[0]]*2] if 0 else [int(recorte[0]*im.shape[1]),int(recorte[1]*im.shape[0]),int(recorte[2]*im.shape[1]),int(recorte[3]*im.shape[0])]; im=im[y0:y1,x0:x1]
        lim=2000
        if im.shape[0]>lim: im=cv2.resize(im,None,fx=lim/im.shape[0],fy=lim/im.shape[0],interpolation=cv2.INTER_AREA)
        P=60; im=cv2.copyMakeBorder(im,P,0 if recorte else P,P,P,cv2.BORDER_CONSTANT,value=(0,0,0,0)); s.recorte=bool(recorte)
        s.a=im[...,3].astype(np.float32)/255; s.rgb=im[...,:3]; s.h,s.w=s.a.shape; s.im=np.dstack([(im[...,:3]*s.a[...,None]).astype(np.uint8),im[...,3]])
        g=(im[...,:3]*s.a[...,None]+70*(1-s.a[...,None])).astype(np.uint8); L=max(s.h,s.w); sq=np.full((L,L,3),70,np.uint8); oy,ox=(L-s.h)//2,(L-s.w)//2; sq[oy:oy+s.h,ox:ox+s.w]=g
        d=cv2.resize(prof(sq),(L,L),interpolation=cv2.INTER_CUBIC)[oy:oy+s.h,ox:ox+s.w]; s.d=cv2.GaussianBlur(d,(0,0),10); sg=max(s.h,s.w)/40; s.dp=cv2.GaussianBlur(d*s.a,(0,0),sg)/(cv2.GaussianBlur(s.a,(0,0),sg)+.02)
        lum=cv2.GaussianBlur(cv2.cvtColor(im[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),2.2)
        hgt=s.d*260+lum*.32; nx=-cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)/4; ny=-cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)/4; q=np.sqrt(nx*nx+ny*ny+9); s.nx,s.ny,s.nz=nx/q,ny/q,3/q
        e=cv2.GaussianBlur(s.a,(0,0),9); s.ex=cv2.Sobel(e,cv2.CV_32F,1,0)*7; s.ey=cv2.Sobel(e,cv2.CV_32F,0,1)*7
        yy,xx=np.mgrid[0:s.h,0:s.w].astype(np.float32); s.xx,s.yy=xx,yy
        s.cap=(np.clip(abs(xx/s.w-.5)*2.6-.45,0,1)*np.clip(yy/s.h*1.8-.35,0,1)) if capa else np.zeros_like(xx)
        s.lum=lum/255
    def sprite(s,t,alto,giro=0.,luz=(-.6,-.5,.6),cl_=(255,255,255),amb=.55,tinte=(1,1,1),borde=(0,0,0),lado=1,viento=1.,extra=None):
        t,alto,giro=map(float,(t,alto,giro)); luz=[float(q) for q in luz]; e=alto/s.h; w=int(s.w*e); h=int(alto)
        r=lambda a:cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if e<1 else cv2.INTER_LINEAR)
        d=r(s.dp)-.5; cap=r(s.cap); yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
        ox=giro*d*46*(h/1500)+viento*cap*(14*np.sin(yy/95-t*5.2)+7*np.sin(yy/43-t*8.1+1))*(h/1500); oy=viento*cap*6*np.sin(xx/70+t*4.4)
        ox,oy=(xx+ox).astype(np.float32),(yy+oy).astype(np.float32); mp=lambda a:cv2.remap(a,ox,oy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
        im=mp(r(s.im)).astype(np.float32); a=im[...,3]/255
        L=np.array(luz,np.float32); L/=np.linalg.norm(L); nl=np.clip(r(s.nx)*L[0]+r(s.ny)*L[1]+r(s.nz)*L[2],0,1); nl=mp(nl.astype(np.float32))
        spec=nl**14*np.clip(mp(r(s.lum).astype(np.float32))*1.5,0,1)
        c=im[...,:3]*np.array(tinte,np.float32)*(amb+nl*1.15*(1-amb*.4))[...,None]*1.0+np.array(cl_,np.float32)*(spec*.75)[...,None]
        rim=np.clip(-(r(s.ex)*-lado+r(s.ey)*.55)*1.,0,1); rim=np.clip(r(s.ex)*lado+r(s.ey)*.5,0,1); c+=np.array(borde,np.float32)*(mp(rim.astype(np.float32)))[...,None]
        if extra is not None: c=extra(c,a,w,h,t)
        return np.clip(c,0,255)*1.0,a
def pega(f,c,a,x,y,blur=0):
    """x centro, y base (premultiplicado)"""
    h,w=a.shape; x0=int(x-w/2); y0=int(y-h); X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(f.shape[1],x0+w),min(f.shape[0],y0+h)
    if X1<=X0 or Y1<=Y0: return
    aa=a[Y0-y0:Y1-y0,X0-x0:X1-x0,None]; r=f[Y0:Y1,X0:X1]; f[Y0:Y1,X0:X1]=np.clip(r*(1-aa)+np.minimum(c[Y0-y0:Y1-y0,X0-x0:X1-x0],255*np.maximum(aa,.0)+0),0,255).astype(np.uint8)
def sombra(f,x,y,w,h,k=.6):
    m=np.zeros((H//4,W//4),np.float32); cv2.ellipse(m,(int(x/4),int(y/4)),(int(w/4),int(h/4)),0,0,360,1,-1); m=cv2.resize(cv2.GaussianBlur(m,(0,0),h/8+3),(W,H))[...,None]; f[:]=(f*(1-m*k)).astype(np.uint8)
_nb=[ruido(700,700,s,20+i) for i,s in enumerate((160,70,34))]
def niebla(f,t,col=(200,200,200),k=.4,y0=.55,vel=1.):
    w,h=270,480; n=0
    for i,(b,am) in enumerate(zip(_nb,(.5,.32,.18))):
        ox=(t*vel*(22+16*i)*(1 if i%2 else -1))%430; oy=(t*vel*9*i)%200; n=n+am*b[int(oy):int(oy)+h,int(ox):int(ox)+w] if int(oy)+h<=700 else n+am*b[:h,int(ox):int(ox)+w]
    g=np.clip((np.linspace(0,1,h)-y0)/(1-y0+1e-6),0,1)[:,None]; m=cv2.resize((np.clip(n*1.9-.55,0,1)*g*k).astype(np.float32),(W,H))[...,None]; f[:]=(f*(1-m)+np.array(col)*m).astype(np.uint8)
class Chispas:
    def __init__(s,n=90,seed=1,col=(60,160,255),v=380,grande=1.):
        r=np.random.default_rng(seed); s.p=r.random((n,6)); s.col=col; s.v=v; s.g=grande
    def pinta(s,f,t,k=1.):
        l=np.zeros((H//2,W//2,3),np.float32)
        for a,b,c,d,e,g in s.p:
            T=1.2+2*c; u=((t+T*b)/T)%1; x=(a*1.2-.1)*W+math.sin(t*2*d+e*9)*60*u; y=H*(1.05-u*(.5+.7*d))-0*s.v; z=(.6+2.6*e**3)*s.g; al=math.sin(math.pi*u)*k
            cv2.line(l,(int(x/2),int(y/2)),(int((x+math.sin(e*20)*8)/2),int((y+14+16*d)/2)),[v*al for v in s.col],max(1,int(z)),cv2.LINE_AA)
        l=cv2.GaussianBlur(l,(0,0),1.0)+cv2.GaussianBlur(l,(0,0),7)*1.3; f[:]=np.clip(f+cv2.resize(l,(W,H)),0,255).astype(np.uint8)
def bloom(f,k=.5,th=170):
    s=cv2.resize(f,(W//6,H//6),interpolation=cv2.INTER_AREA).astype(np.float32); s=np.clip(s-th,0,255)*2.2; s=cv2.GaussianBlur(s,(0,0),4)+cv2.GaussianBlur(s,(0,0),16); return np.clip(f+cv2.resize(s,(W,H))*k,0,255).astype(np.uint8)
_v=None; _gr=[np.random.default_rng(i).normal(0,1,(H//2,W//2)).astype(np.float32) for i in range(6)]
def acabado(f,i,grano=5.5,vin=.55,ca=0):
    global _v
    if _v is None:
        y,x=np.mgrid[-1:1:H*1j,-1:1:W*1j]; _v=np.clip(1-(np.clip((x*x*.7+y*y*.8)-.35,0,2))*.75,0,1).astype(np.float32)[...,None]
    if ca: ca=int(ca); f=f.copy(); f[:,ca:,2]=f[:,:-ca,2]; f[:,:-ca,0]=f[:,ca:,0]
    f=bloom(f); g=cv2.resize(_gr[i%6],(W,H),interpolation=cv2.INTER_NEAREST)[...,None]*grano
    return np.clip(f*(1-vin+vin*_v)+g,0,255).astype(np.uint8)
def tinte(f,sat=1.,con=1.,mul=(1,1,1)):
    g=f.astype(np.float32); l=g@np.array([.11,.59,.3],np.float32); g=l[...,None]+(g-l[...,None])*sat; return np.clip((g*np.array(mul,np.float32)-110)*con+110,0,255).astype(np.uint8)
def oscuro(f,k): return (f*k).astype(np.uint8)
def tembl(f,t,amp):
    if amp<.5: return f
    M=np.float32([[1.03,0,-W*.015+math.sin(t*71)*amp],[0,1.03,-H*.015+math.cos(t*83)*amp]]); return cv2.warpAffine(f,M,(W,H),borderMode=cv2.BORDER_REFLECT)
def barrido(a,b,k,dir=1):
    """paneo rápido con desenfoque de movimiento entre dos cuadros"""
    e=eio(k); x=int(W*e); f=np.empty_like(a)
    if dir>0: f[:,:W-x]=a[:,x:]; f[:,W-x:]=b[:,:x]
    else: f[:,x:]=a[:,:W-x]; f[:,:x]=b[:,W-x:]
    v=int(230*math.sin(math.pi*cl(k)))|1; return cv2.blur(f,(v,1)) if v>3 else f
def linea_luz(a,b,k,col=(210,255,220)):
    """antes/después: una línea de luz recorre la pantalla y transforma a en b"""
    x=int(W*eio(k)); f=a.copy(); f[:,:x]=b[:,:x]; xx=np.arange(W,dtype=np.float32); g=np.exp(-((xx-x)/60)**2)*.55+np.exp(-((xx-x)/5)**2); return np.clip(f+g[None,:,None]*np.array(col),0,255).astype(np.uint8)
# ---------- texto
F={'anton':f'{D}/f/anton.ttf','play':f'{D}/f/play.ttf','inst':f'{D}/f/inst.ttf','inter':'/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'}
@lru_cache(200)
def palabra(txt,fu,size,col=(255,255,255),glow=None):
    f=ImageFont.truetype(F[fu],size); b=f.getbbox(txt); P=int(size*.35); w,h=b[2]-b[0]+2*P,int(size*1.35)+2*P; l=Image.new('L',(w,h),0); ImageDraw.Draw(l).text((P-b[0],P),txt,font=f,fill=255)
    m=np.asarray(l,np.float32)/255; sh=cv2.GaussianBlur(np.roll(m,int(size*.03),0),(0,0),size*.09); g=cv2.GaussianBlur(m,(0,0),size*.16) if glow else None
    return m,sh,g,np.array(col[::-1],np.float32),(np.array(glow[::-1],np.float32) if glow else None),b[2]-b[0],P
def pinta(f,txt,fu,size,cx,cy,col=(255,255,255),glow=None,al=1.,blur=0.,esc=1.,ancla='c'):
    m,sh,g,c,gc,w,P=palabra(txt,fu,size,col,glow)
    if ancla=='i': cx=cx+w/2
    if esc!=1 or blur>.4:
        fn=lambda a:cv2.resize(a,None,fx=esc,fy=esc,interpolation=cv2.INTER_LINEAR) if esc!=1 else a
        m,sh=fn(m),fn(sh); g=fn(g) if g is not None else None
        if blur>.4: m=cv2.GaussianBlur(m,(0,0),blur)
    h,W_=m.shape; x0,y0=int(cx-W_/2),int(cy-h/2); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+W_),min(H,y0+h)
    if X1<=X0 or Y1<=Y0: return w
    s=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0)); r=f[Y0:Y1,X0:X1].astype(np.float32); r*=1-np.clip(sh[s]*1.15*al,0,.92)[...,None]
    if g is not None: r+=gc*(g[s]*.8*al)[...,None]
    a=(m[s]*al)[...,None]; f[Y0:Y1,X0:X1]=np.clip(r*(1-a)+c*a,0,255).astype(np.uint8); return w
def frase(f,t,pal,y,size=78,clave=(),ckey=(60,255,130),x=None,fclave='play'):
    """palabras que entran de borrosas a nítidas cuando se dicen; la clave va más grande, en cursiva y con color"""
    its=[]; yy_=np.arange(H); gg=1-.5*np.exp(-((yy_-y-30)/190.)**2)*cl((t-pal[0][0]+.2)/.3); f[:]=(f*gg[:,None,None]).astype(np.uint8)
    for (t0,t1,w) in pal:
        k=w.strip('.,¿?¡!').lower() in clave; fu,sz,co,gl=(fclave,int(size*1.4),tuple(min(255,int(q*.75+80)) for q in ckey),tuple(int(q*.4) for q in ckey)) if k else ('inter',size,(255,255,255),None); its.append((t0,w,fu,sz,co,gl,palabra(w,fu,sz,co,gl)[5],k))
    lin=[[]]; an=0
    for it in its:
        if an+it[6]>880 and lin[-1]: lin.append([]); an=0
        lin[-1].append(it); an+=it[6]+size*.3
    yy=y-(len(lin)-1)*size*.68
    for L in lin:
        tot=sum(i[6] for i in L)+size*.3*(len(L)-1); xx=(W-tot)/2 if x is None else x
        for (t0,w,fu,sz,co,gl,an,k) in L:
            q=(t-t0+.04)/.22
            if q>0: e=eo(q); pinta(f,w,fu,sz,xx+an/2,yy+22*(1-e),co,gl,al=min(1,q*1.6),blur=16*(1-e),esc=1+(.25 if k else .08)*(1-e))
            xx+=an+size*.3
        yy+=size*1.36
