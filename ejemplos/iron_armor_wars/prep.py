import sys;sys.argv=['x']
import cv2,numpy as np,glob,os
exec(open('/home/claude/kit-fabrica/vivo/up.py').read().split("K='/home")[0])
def fig(n,p,k=.5):
    im=cv2.imread(p,-1);A=im[...,3];ys,xs=np.where(A>40);im=im[ys.min():ys.max()+1,xs.min():xs.max()+1];im=cv2.copyMakeBorder(im,6,6,6,6,cv2.BORDER_CONSTANT,value=(0,0,0,0));A=im[...,3];rgb=im[...,:3].astype(np.float32)
    lum=rgb.min(-1);mk=((cv2.erode(A,np.ones((5,5)))>235)|((cv2.erode(A,np.ones((3,3)))>235)&(lum<150))).astype(np.float32);b=rgb*mk[...,None];w=mk.copy()
    for _ in range(12):
        b2=cv2.blur(b,(5,5));w2=cv2.blur(w,(5,5));z=(w<.5)&(w2>.02);b[z]=(b2/(w2[...,None]+1e-6))[z];w[z]=1
    b=np.clip(b,0,255).astype(np.uint8);r=up(b);lz=cv2.resize(b,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_LANCZOS4);r=cv2.addWeighted(r,k,lz,1-k,0)
    al=cv2.resize(A,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_CUBIC);al=cv2.GaussianBlur(al,(0,0),3.4).astype(np.float32);al=np.clip((al-128)/(212-128),0,1);al=al*al*(3-2*al)
    s=min(1,2600/r.shape[0]);r=cv2.resize(r,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);al=cv2.resize(al,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_AREA);cv2.imwrite(f'img/{n}.png',np.dstack([r,(al*255).astype(np.uint8)]));print(n,r.shape,flush=True)
if __name__=='__main__':
    U='/mnt/user-data/uploads/'
    for n,p in (('taller','a39eb91a-image.png'),('prision','99d2cd63-image.png')): r=up(cv2.imread(U+p));cv2.imwrite(f'img/{n}.png',cv2.resize(r,(1622,2880),interpolation=cv2.INTER_AREA));print(n)
    for p in sorted(glob.glob('src_*.png')): fig(p[4:-4],p,.8 if 'mark3' in p or 'flota' in p else .5)
    for n in ('cap_ultron','cap_corre','cap_avengers','cap_endgame_pie','cap_infinity'): 
        im=cv2.imread(f'/home/claude/kit-fabrica/biblioteca/figuras/marvel/{n}.png',-1);print(n,im.shape)
        cv2.imwrite(f'q/{n}.png',im)
