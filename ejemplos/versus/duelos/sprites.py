"""objetos de los duelos: escudo (foto), flecha, lanza, roca, puño de luz"""
import cv2,numpy as np,math
from PIL import Image,ImageDraw,ImageFilter
K='/home/claude/kit-fabrica/biblioteca/figuras/marvel/cap_avengers.png'
c=cv2.imread(K,-1);h,w=c.shape[:2];c=c[int(h*.27):int(h*.60),int(w*.54):int(w*.87)]
hs=cv2.cvtColor(c[...,:3],cv2.COLOR_BGR2HSV);m=(((hs[...,0]<12)|(hs[...,0]>168))&(hs[...,1]>110)&(hs[...,2]>60)&(c[...,3]>200)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));m[:,:12]=0
n,l,s,_=cv2.connectedComponentsWithStats(m);k=np.argsort(-s[1:,4])[:3]+1;q=np.argwhere(np.isin(l,k))[:,::-1].astype(np.int32);hu=cv2.convexHull(q);e=cv2.fitEllipse(hu);print('elipse',e)
(cx,cy),(a,b),an=e;a*=.985;b*=.985;S=900
t=math.radians(an);R=np.array([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]]);A=R@np.diag([a/S,b/S])@R.T;M=np.hstack([A,(np.array([cx,cy])-A@[S/2,S/2])[:,None]]);o=cv2.warpAffine(c[...,:3],M,(S,S),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);al=np.zeros((S,S),np.uint8);cv2.circle(al,(S//2,S//2),S//2-6,255,-1,cv2.LINE_AA)
o=cv2.addWeighted(o,1.5,cv2.GaussianBlur(o,(0,0),3),-.5,0);yy,xx=np.mgrid[0:S,0:S]/S-.5;lu=1.12-.5*(xx+yy)*.6-1.0*np.clip(np.hypot(xx,yy)-.42,0,1);o=np.clip(o*lu[...,None]*1.15,0,255).astype(np.uint8);cv2.imwrite('img/escudo.png',np.dstack([o,al]))
# flecha (apunta a la derecha)
def flecha(n,asta,punta,pluma,L=1500,g=13,tp=150):
    I=Image.new('RGBA',(L,220));d=ImageDraw.Draw(I);y=110
    for i in range(-g,g+1): k=1-abs(i+4)/g*.75;d.line([60,y+i,L-tp,y+i],fill=tuple(int(c*max(.15,k)) for c in asta)+(255,),width=1)
    for s in(-1,1):
        d.polygon([(70,y+s*8),(20,y+s*70),(210,y+s*70),(290,y+s*8)],fill=tuple(int(c*(1 if s<0 else .6)) for c in pluma)+(255,))
        for j in range(9): d.line([(80+j*22,y+s*12),(40+j*22,y+s*66)],fill=(0,0,0,70),width=3)
        d.polygon([(L-tp-20,y),(L-tp-30,y+s*46),(L-8,y)],fill=tuple(int(c*(1.0 if s<0 else .55)) for c in punta)+(255,))
    d.line([(L-tp-20,y),(L-10,y)],fill=(255,255,255,190),width=3);I.save(f'img/{n}.png')
flecha('flecha',(70,72,80),(225,230,240),(60,200,80));flecha('flecha_m',(60,55,75),(225,230,240),(150,80,230));flecha('lanza',(225,175,70),(70,200,190),(190,140,50),1700,17,330)
# roca con luz
S=900;r=np.random.default_rng(5);yy,xx=np.mgrid[0:S,0:S]/S-.5;ang=np.arctan2(yy,xx);rad=np.hypot(xx,yy);bo=.40+sum(r.uniform(.3,1)*.05/k*np.sin(k*ang+r.uniform(0,6)) for k in range(2,12))
ru=sum(cv2.resize(r.random((q,q)).astype(np.float32),(S,S),interpolation=cv2.INTER_CUBIC)*p for q,p in((6,.5),(14,.3),(34,.16),(90,.08),(220,.04)));P=r.uniform(-.42,.42,(46,2));d=np.stack([np.hypot(xx-p[0],yy-p[1]) for p in P]);d.sort(0);fac=d[1]-d[0];id_=np.argmin(np.stack([np.hypot(xx-p[0],yy-p[1]) for p in P]),0);fl=r.uniform(-.25,.25,46)[id_]
z=np.sqrt(np.clip(1-(rad/bo)**2,0,1))*.42+ru*.16;gx=cv2.Sobel(z.astype(np.float32),5,1,0)*S/8;gy=cv2.Sobel(z.astype(np.float32),5,0,1)*S/8;nz=1/np.sqrt(gx*gx*1+gy*gy*1+1);lu=np.clip((gx*-.5+gy*-.7)*-1*nz*.62+.50+fl*.35,.10,1.35);lu*=np.clip(fac*60,.35,1);o=lu[...,None]*np.array([105,125,150])*(.7+.6*ru[...,None]);a=np.clip((bo-rad)*S/3,0,1);cv2.imwrite('img/roca.png',np.dstack([np.clip(o,0,255),a*255]).astype(np.uint8))
# puño de luz verde (apunta a la derecha)
I=Image.new('L',(900,700));d=ImageDraw.Draw(I);B=Image.new('L',(900,700));e=ImageDraw.Draw(B)
for (x0,y0,x1,y1,rr) in((40,210,330,500,60),(260,130,660,580,90),(560,120,790,240,55),(570,232,815,352,55),(570,344,805,464,55),(560,456,770,574,52),(380,300,690,420,58)): d.rounded_rectangle([x0,y0,x1,y1],rr,fill=255);e.rounded_rectangle([x0,y0,x1,y1],rr,outline=255,width=12)
a=np.asarray(I).astype(float)/255;b=np.asarray(B.filter(ImageFilter.GaussianBlur(2))).astype(float)/255;dt=cv2.distanceTransform((a*255).astype(np.uint8),2,5);v=np.clip(1-dt/95,0,1)**1.5;o=np.array([70,235,60])[None,None]*(.30+.55*v[...,None])+b[...,None]*np.array([190,255,190])*.8;cv2.imwrite('img/puno.png',np.dstack([np.clip(o,0,255),np.clip(a*.86+b*.2,0,1)*255]).astype(np.uint8))
C=[]
for n in('escudo','flecha','lanza','roca','puno'): q=cv2.imread(f'img/{n}.png',-1);q=cv2.resize(q,(400,int(400*q.shape[0]/q.shape[1])));x=np.full((400,400,3),80.);y=(400-q.shape[0])//2;A=q[...,3:]/255.;x[y:y+q.shape[0]]=x[y:y+q.shape[0]]*(1-A)+q[...,:3]*A;C.append(x)
cv2.imwrite('q/spr.jpg',np.hstack(C))
