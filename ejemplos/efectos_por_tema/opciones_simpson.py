import sys,cv2,numpy as np
sys.path.insert(0,'/home/claude/kit-fabrica/vivo');import poder_fig as Q,vivo as V,pro as P
from PIL import ImageDraw as ID
K='/home/claude/kit-fabrica/biblioteca/fondos/simpsons/'
def fo(n,W=1080,H=1920,cx=.5,b=5,l=.6):
    im=cv2.imread(K+n+'.png');h,w=im.shape[:2];s=H*1.02/h;im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);x=int((im.shape[1]-W)*cx);return (cv2.GaussianBlur(im[:H,x:x+W],(0,0),b)*l).astype(np.uint8)
E=lambda fx,col,**k:dict(fx=fx,col=col,**k)
CH=[('homer_mordisco','26',.75,[90,165,255],[255,90,170],('🍩','🍺')),('bart_patineta','22',.5,[170,110,255],[60,200,255],('🛹','⚡')),('burns','23',.45,[110,255,110],[255,210,60],('💵','☢️')),('krusty_s7','01',.5,[200,110,255],[70,240,190],('🎈','🎪'))]
def opcion(o,i,t=1.4):
    n,b,cx,c1,c2,em=CH[i];f=fo(b,cx=cx,b=6 if o!='B' else 12,l=.66 if o!='B' else .30)
    R=dict(A=[E('luz',c1),E('props',c1,que=em),E('part',c1,forma='polvo',n=40)],B=[E('neon',c1,col2=c2),E('part',c1,forma='chispa',n=30)],C=[E('humo',c1),E('luz',c1),E('part',c2,forma='estrella',n=36)])[o]
    Q.RE['_t']=R;k=Q.clave(n).split('/')[-1];old=Q.RE.get(k);Q.RE[k]=R;im=cv2.imread(Q.ruta(n),-1);asp=im.shape[1]/im.shape[0];al=min(1350,900/asp);f=Q.poder(f,n,t,al,540,1660);
    if old is None: del Q.RE[k]
    else: Q.RE[k]=old
    return V.acabado(f,i,grano=3.5,vin=.5)
if __name__=='__main__':
    F=[]
    for o,tx in(('A','A  Su escenario + luz de cine + objetos 3D'),('B','B  Aro de neón'),('C','C  Humo de color + destellos')):
        r=np.hstack([cv2.resize(opcion(o,i)[:1800],(432,720),interpolation=cv2.INTER_AREA) for i in range(4)]);b=np.full((64,r.shape[1],3),18,np.uint8);im=P._capa(b);ID.Draw(im).text((24,32),tx,font=P._F(36),fill=(255,255,255,255),anchor='lm');F+=[P._une(b,im),r]
    cv2.imwrite('Opciones_fondo_Simpson.jpg',np.vstack(F),[1,92])
