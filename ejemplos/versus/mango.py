"""completa el mango del martillo (en la foto lo tapaba la mano): repite la correa por períodos y le pone remate de metal"""
import cv2,numpy as np,math
im=cv2.imread('img/martillo.png',-1).astype(np.float32)
if im.shape[1]>720: raise SystemExit('ya está')
P=420;B=180;o=cv2.copyMakeBorder(im,0,B,P,20,cv2.BORDER_CONSTANT,value=(0,0,0,0))
al=o[...,3];dx,dy=150,62
pa=np.zeros_like(o);pa[:,P+4:P+172]=o[:,P+4:P+172];yy=np.arange(o.shape[0])[:,None];xx=np.arange(o.shape[1])[None]
so=(yy>395-(xx-P-190)*.42-10)&(yy<520-(xx-P-190)*.42+6);pa[~np.broadcast_to(so,pa.shape[:2])]=0
for k in(1,2):
    M=np.float32([[1,0,-dx*k],[0,1,dy*k]]);q=cv2.warpAffine(pa,M,(o.shape[1],o.shape[0]));m=(q[...,3:]/255)*np.clip((P+18-150*(k-1)-xx)/8.,0,1)[...,None];o=o*(1-m)+q*m
# remate: cilindro metálico con punta redondeada, en el eje del mango
c=np.array([P-296.,530+62*2.]);an=math.atan2(-.415,1);ux=np.array([math.cos(an),math.sin(an)]);uy=np.array([-ux[1],ux[0]]);S=4
gx,gy=np.meshgrid(np.arange(o.shape[1]),np.arange(o.shape[0]));u=(gx-c[0])*ux[0]+(gy-c[1])*ux[1];v=(gx-c[0])*uy[0]+(gy-c[1])*uy[1]
def cil(u0,u1,r,cur):
    w=np.clip(v/r,-1,1);e=cur*np.sqrt(1-w*w);a=np.clip(np.minimum(np.minimum(u-(u0-e),(u1-e)-u),r-np.abs(v))+.5,0,1);br=70+120*np.exp(-((w+.42)/.20)**2)+45*np.exp(-((w-.55)/.22)**2)-38*np.clip(w,0,1);return a,br
for u0,u1,r,cu in((-22,34,56,26),(20,38,61,26)):
    a,br=cil(u0,u1,r,cu);br=br*(1 if r<60 else 1.12);g=np.dstack([br*1.0,br*.99,br*.97]);o[...,:3]=o[...,:3]*(1-a[...,None])+np.clip(g,0,255)*a[...,None];o[...,3]=np.maximum(o[...,3],a*255)
a=cv2.erode(o[...,3],np.ones((3,3)));o[...,3]=cv2.GaussianBlur(a,(0,0),1.1);ys,xs=np.where(o[...,3]>20);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1];cv2.imwrite('img/martillo.png',np.clip(o,0,255).astype(np.uint8));print(o.shape)
a=o[...,3:]/255;cv2.imwrite('q/m3.jpg',o[...,:3]*a+np.array([70,45,35])*(1-a))
