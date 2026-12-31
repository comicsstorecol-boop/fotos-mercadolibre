import sys;sys.argv=['x'];sys.path[:0]=['/home/claude/thor','/home/claude/doomtest']
import cv2,numpy as np
exec(open('/home/claude/doomtest/up.py').read().split("K='/home")[0])
B='/home/claude/kit-fabrica/biblioteca/figuras/marvel/'
im=cv2.imread(B+'thor_grito.png',-1);a=im[...,3];ys,xs=np.where(a>40);im=im[ys.min():ys.max()+1,xs.min():xs.max()+1];A=im[...,3];rgb=im[...,:3].astype(np.float32)
mk=(cv2.erode(A,np.ones((3,3)))>235).astype(np.float32);b=rgb*mk[...,None];w=mk.copy()   # color limpio hacia afuera del borde: sin halo
for _ in range(10):
    b2=cv2.blur(b,(5,5));w2=cv2.blur(w,(5,5));z=(w<.5)&(w2>.02);b[z]=(b2/(w2[...,None]+1e-6))[z];w[z]=1
r=up(np.clip(b,0,255).astype(np.uint8));lz=cv2.resize(np.clip(b,0,255).astype(np.uint8),(r.shape[1],r.shape[0]),interpolation=cv2.INTER_LANCZOS4);r=cv2.addWeighted(r,.6,lz,.4,0)  # mitad foto real: piel natural
al=cv2.resize(A,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_CUBIC);al=cv2.GaussianBlur(al,(0,0),3.2).astype(np.float32);al=np.clip((al-118)/(200-118),0,1);al=al*al*(3-2*al)
def guarda(n,r,al,H):
    al=al.astype(np.float32)
    s=H/r.shape[0];r=cv2.resize(r,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);al=cv2.resize(al,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_AREA);P=24
    r=cv2.copyMakeBorder(r,P,P,P,P,cv2.BORDER_REPLICATE);al=cv2.copyMakeBorder(al,P,P,P,P,cv2.BORDER_CONSTANT,value=0)
    L=max(al.shape);e=cv2.GaussianBlur(al,(0,0),L/85);nx=-cv2.Sobel(e,cv2.CV_32F,1,0)*L/85*.55;ny=cv2.Sobel(e,cv2.CV_32F,0,1)*L/85*.55
    N=np.dstack([e,np.clip(ny,-1,1)*.5+.5,np.clip(nx,-1,1)*.5+.5]);cv2.imwrite(f'img/{n}.png',np.dstack([r,(al*255).astype(np.uint8)]));cv2.imwrite(f'img/{n}_n.png',cv2.resize((N*255).astype(np.uint8),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA));print(n,al.shape)
guarda('thor',r,al,3400)
h,w=al.shape;x0,x1,y0,y1=int(.33*w),int(.60*w),0,int(.15*h);R=r[y0:y1,x0:x1].copy();M=al[y0:y1,x0:x1].copy();hh,ww=M.shape
# corte del mango perpendicular a su eje, con remate redondo
yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32);p0=np.array([.385*ww,.615*hh]);ax=np.array([.27*ww,-.20*hh]);ax/=np.linalg.norm(ax);d=(xx-p0[0])*ax[0]+(yy-p0[1])*ax[1];q=-(xx-p0[0])*ax[1]+(yy-p0[1])*ax[0]
sel=(np.abs(d-10)<5)&(M>.5)&(np.abs(q)<.12*ww);qc=(q[sel].min()+q[sel].max())/2;rr=(q[sel].max()-q[sel].min())/2*1.12;q=q-qc;print('mango',qc,rr)
M*=np.clip(d/2+.5,0,1);cap=np.clip((rr-np.sqrt((d*2.6)**2+q**2))/2+.5,0,1);R=(R*(1-cap[...,None])+np.array([46,50,58])*(1+.7*np.clip(-q/rr,-1,1))[...,None]*cap[...,None]).clip(0,255).astype(np.uint8);M=np.maximum(M,cap)
c=np.array([ww*.72,hh*.5]);ang=-65;S=int(max(ww,hh)*1.15);T=cv2.getRotationMatrix2D((float(c[0]),float(c[1])),ang,1);T[0,2]+=S/2-c[0];T[1,2]+=S*.62-c[1]
guarda('mart',cv2.warpAffine(R,T,(S,S),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),cv2.warpAffine(M,T,(S,S)),1300)
