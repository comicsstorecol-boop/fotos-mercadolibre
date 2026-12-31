import sys;sys.argv=['x'];sys.path[:0]=['/home/claude/thor','/home/claude/doomtest']
import cv2,numpy as np,re
src=open('/home/claude/doomtest/up.py').read().split("K='/home")[0];exec(src)
from vivo import prof
B='/home/claude/kit-fabrica/biblioteca/figuras/marvel/'
def hacer(n,out,H,crop=None,f=1.):
    im=cv2.imread(B+n+'.png',-1);a=im[...,3];ys,xs=np.where(a>40);im=im[ys.min():ys.max()+1,xs.min():xs.max()+1]
    if crop: h,w=im.shape[:2];im=im[int(crop[1]*h):int(crop[3]*h),int(crop[0]*w):int(crop[2]*w)]
    A=im[...,3];rgb=im[...,:3].copy()
    k=np.ones((5,5),np.uint8);m=(A>200).astype(np.uint8);b=rgb.astype(np.float32)*m[...,None];w=m.astype(np.float32)
    for _ in range(4): b2=cv2.blur(b,(7,7));w2=cv2.blur(w,(7,7));z=w<.5;b[z]=(b2/(w2[...,None]+1e-4))[z];w[z]=(w2>.02).astype(np.float32)[z]
    r=up(np.clip(b,0,255).astype(np.uint8));al=cv2.resize(A,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_CUBIC);al=np.clip((cv2.GaussianBlur(al,(0,0),2).astype(np.float32)-100)*2.4,0,255).astype(np.uint8)
    s=H/r.shape[0];r=cv2.resize(r,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);al=cv2.resize(al,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_AREA);P=24
    r=cv2.copyMakeBorder(r,P,P,P,P,cv2.BORDER_REPLICATE);al=cv2.copyMakeBorder(al,P,P,P,P,cv2.BORDER_CONSTANT,value=0);h,w=al.shape
    aa=al.astype(np.float32)/255;L=max(h,w);sq=np.full((L,L,3),90,np.uint8);oy,ox=(L-h)//2,(L-w)//2;sq[oy:oy+h,ox:ox+w]=(r*aa[...,None]+90*(1-aa[...,None])).astype(np.uint8)
    d=cv2.resize(prof(sq),(L,L),interpolation=cv2.INTER_CUBIC)[oy:oy+h,ox:ox+w];sg=L/70;d=cv2.GaussianBlur(d*aa,(0,0),sg)/(cv2.GaussianBlur(aa,(0,0),sg)+.02)
    edt=cv2.distanceTransform((al>128).astype(np.uint8),cv2.DIST_L2,5);rd=np.sqrt(np.clip(edt/(L*.05),0,1)*(2-np.clip(edt/(L*.05),0,1)))   # borde redondeado
    hg=np.clip(d*.6+rd*.4,0,1);lum=cv2.GaussianBlur(cv2.cvtColor(r,cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),1.6)/255
    q=hg*L*.16+lum*7;nx=-cv2.Sobel(q,cv2.CV_32F,1,0,ksize=3)/4;ny=cv2.Sobel(q,cv2.CV_32F,0,1,ksize=3)/4;nn=np.sqrt(nx*nx+ny*ny+1)
    N=np.dstack([1/nn,ny/nn,nx/nn])*.5+.5
    cv2.imwrite(f'img/{out}.png',np.dstack([r,al]));cv2.imwrite(f'img/{out}_n.png',(N*255).astype(np.uint8));cv2.imwrite(f'img/{out}_d.png',(cv2.GaussianBlur(hg,(0,0),3)*255).astype(np.uint8));print(out,w,h,flush=True)
hacer('thor_grito','thor',1800)
hacer('thor_grito','cara',1500,(.36,.20,.66,.52))
hacer('thor_grito','mart',900,(.33,.0,.60,.15))
hacer('thor_hacha','mart2',900,(.18,.50,.62,.90))
