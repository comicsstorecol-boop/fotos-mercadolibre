import sys,os,subprocess
sys.path[:0]=['/home/claude/thor','/home/claude/kit-fabrica/explicativo','/home/claude/kit-fabrica']
from vivo import *
from tiempo import *
from lib import tiempos_palabras
AZ=(120,190,255);ROJO=(255,46,40);ORO=(255,205,110)
P=[]
for i in range(11): a,sr=sf.read(f'{D}/v/{i:02d}.wav');P.append([(T0[i]+x,T0[i]+y,w) for x,y,w in tiempos_palabras(TX[i],a,sr,PRE[i])])
def toma(e,u):
    k=max(0,int(round(u*FPS)))
    while k>0 and not os.path.exists(f'{D}/fr/{e}_{k:03d}.jpg'): k-=1
    f=cv2.imread(f'{D}/fr/{e}_{k:03d}.jpg');f=f if f.shape[:2]==(H,W) else cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(f,(0,0),1.3);return cv2.addWeighted(f,1.2,b,-.2,0)
def rayo_paso(a,b,k,seed):
    """transición: un rayo vertical barre la pantalla y cambia de mundo"""
    r=np.random.default_rng(seed);yy=np.arange(H);j=np.interp(yy,np.linspace(0,H,46),r.normal(0,1,46))*15+np.interp(yy,np.linspace(0,H,9),r.normal(0,1,9))*24;x=-120+(W+240)*eio(k)+j
    xx=np.arange(W,dtype=np.float32)[None];d=xx-x[:,None].astype(np.float32);m=(d<0)[...,None];f=np.where(m,b,a).astype(np.float32);ad=np.abs(d)[...,None]
    f+=np.exp(-(ad/95)**2)*np.array([255,170,90.])*.55+np.exp(-(ad/17)**2)*np.array([255,225,170.])*.9+np.exp(-(ad/4.5)**2)*255;return np.clip(f,0,255).astype(np.uint8)
def ondas(f,t,al):
    l=np.zeros((H//2,W//2),np.float32)
    for i in range(4):
        u=(t*.9+i/4)%1;cv2.ellipse(l,(-30,505),(int(24+72*u),int(24+72*u)),0,-46,46,float(math.sin(math.pi*u)),2,cv2.LINE_AA)
    l=cv2.resize(l+cv2.GaussianBlur(l,(0,0),5)*1.4,(W,H))[...,None];return np.clip(f+l*np.array([255,200,140])*.62*al,0,255).astype(np.uint8)
def latigo(a,b,k):
    """paneo rápido hacia abajo, siguiendo la caída, con desenfoque de movimiento"""
    e=eio(k);y=int(H*e);f=np.empty_like(a);f[:H-y]=a[y:];f[H-y:]=b[:y];v=int(300*math.sin(math.pi*cl(k)))|1;return cv2.blur(f,(1,v)) if v>3 else f
PASO=.42;GIRO=.30;FUND=.40
def cuadro(i):
    t=i/FPS;n=max(k for k in range(len(TM)) if T0[TM[k][1]]<=t+1e-6);e,a,b=TM[n];u=t-T0[a];d=T0[b+1]-T0[a];f=toma(e,u)
    if n: pe,pa,pb=TM[n-1];ant=T0[pb+1]-T0[pa]+u
    if e in('l0','m2') and u<PASO: f=rayo_paso(toma(pe,ant),f,u/PASO,n)
    if e=='l2' and u<GIRO: f=latigo(toma(pe,ant),f,u/GIRO)
    if e=='l4' and u<FUND: k=eio(u/FUND);f=cv2.addWeighted(toma(pe,ant),1-k,f,k,0)
    L=max(k for k in range(11) if T0[k]<=t+1e-6)
    if L==0: f=fr_(f,t,P[0],1560,('villano',),AZ)
    if L==1: f=fr_(f,t,P[1],1560,('susurro',),AZ)
    if L==2:
        k=eo((u-.45)/.4);km=int(384400*eo((u-.45)/1.0));al=k*cl((T0[3]-t)/.25);f=f.copy()
        if k>0: cv2.rectangle(f,(90,232),(96,232+int(118*k)),(255,190,120),-1);pinta(f,'LA LUNA','anton',54,122,262,(255,255,255),al=al,ancla='i');pinta(f,f'a {km:,} km de la Tierra'.replace(',','.'),'inter',34,122,322,AZ,al=al,ancla='i')
        f=fr_(f,t,P[2],1560,('luna',),AZ)
    if L==3: f=fr_(f,t,P[3],1600,('oído',),AZ)
    if L==4:
        v=t-T0[4];f=fr_(f,t,P[4],1600,('tres',),ORO)
        for j in range(3):
            q=eo((v-.25-j*.33)/.22);x0=150+j*270
            if v>.1: cv2.rectangle(f,(x0,212),(x0+240,226),(90,90,90),-1)
            if q>0: cv2.rectangle(f,(x0,212),(x0+int(240*q),226),(110,205,255),-1);pinta(f,f'{j+1}/3','inter',36,x0+120,172,(255,255,255),al=q,esc=lerp(1.5,1,q))
    if L==5 and u>GIRO*.5: f=fr_(f,t,P[5],1600,('cayó',),ROJO)
    if L==6:
        w_=t-T0[6];q=eo((w_-.15)/.25);f=pin(f,'DIGNO','anton',205,540,318,(255,255,255),al=q,esc=lerp(1.25,1,q),blur=14*(1-q));z=eio((t-P[6][2][0])/.24)
        if z>0:
            x1=int(150+780*z);l=np.zeros((H,W),np.uint8);cv2.line(l,(150,330),(x1,312),255,24,cv2.LINE_AA);g=cv2.GaussianBlur(l.astype(np.float32),(0,0),14);A=(l/255.)[...,None];f=np.clip(f*(1-A)+np.array([36,40,255])*A+g[...,None]*np.array([.1,.1,.7]),0,255).astype(np.uint8)
        f=fr_(f,t,P[6],1640,('no','pudo'),ROJO)
    if L==7: f=fr_(f,t,P[7],1600,('dijo',),ORO)
    if L==9: f=fr_(f,t,P[9],1770,('asesino','dioses'),ROJO)
    if L==10: f=fr_(f,t,P[10],1600,('creyó',),AZ)
    return grano(f,i)
def fr_(f,t,p,y,cl,co): f=f.copy();frase(f,t,p,y,84,cl,co);return f
def pin(f,*a,**k): f=f.copy();pinta(f,*a,**k);return f
_vg=None
def grano(f,i):
    global _vg
    if _vg is None: y,x=np.mgrid[-1:1:H*1j,-1:1:W*1j];_vg=(1-np.clip(x*x*.6+y*y*.7-.45,0,2)*.42).astype(np.float32)[...,None]
    from vivo import _gr
    return np.clip(f*_vg+cv2.resize(_gr[i%6],(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*4.5,0,255).astype(np.uint8)
if __name__=='__main__':
    N=int(TOT*FPS)
    if sys.argv[1]=='foto':
        ts=[float(x) for x in sys.argv[2].split(',')];r=[cv2.resize(cuadro(int(t*FPS)),(360,640),interpolation=cv2.INTER_AREA) for t in ts]
        while len(r)%6: r.append(r[0]*0)
        cv2.imwrite('q/hoja.jpg',np.vstack([np.hstack(r[i:i+6]) for i in range(0,len(r),6)]))
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','mix.wav','-c:v','libx264','-preset','medium','-b:v','13M','-maxrate','18M','-bufsize','26M','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
        for i in range(N): p.stdin.write(cuadro(i).tobytes())
        p.stdin.close();p.wait();print('LISTO',N)
