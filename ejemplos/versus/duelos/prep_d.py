import sys;sys.argv=['x'];sys.path.insert(0,'/home/claude/iron')
import cv2,numpy as np,json,os
import prep
K='/home/claude/kit-fabrica/';J=K+'vivo/puntos_fig.json';P=json.load(open(J));os.makedirs('img',exist_ok=True)
L='marvel/capmarvel_pie marvel/namor_lanza marvel/namor_pie marvel/thanos_espada marvel/thanos_mano marvel/thanos_pie marvel/cap_endgame_pie marvel/cap_ultron marvel/doom_magia marvel/doom_blanco marvel/panther_lanza marvel/panther_garras marvel/hulk_pie marvel/hulk_fuerte marvel/cap_corre marvel/iron_alas'.split()
for n in L:
    f=f'{K}biblioteca/figuras/{n}.png';im=cv2.imread(f,-1);h,w=im.shape[:2]
    if h>1150: continue
    ys,xs=np.where(im[...,3]>40);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;cw,ch=x1-x0+12,y1-y0+12;prep.fig('tmp',f,.45);r=cv2.imread('img/tmp.png',-1);s=min(1,1700/r.shape[0]);r=cv2.resize(r,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);cv2.imwrite(f,r,[cv2.IMWRITE_PNG_COMPRESSION,9])
    mp=lambda p:[round((p[0]*w-x0+6)/cw,3),round((p[1]*h-y0+6)/ch,3)]
    d=P[n];P[n]={k:([*mp(v[:2]),*mp(v[2:])] if k=='caja' else [mp(q) for q in v] if isinstance(v[0],list) else mp(v)) for k,v in d.items()};print(n,(h,w),'->',r.shape[:2],flush=True)
json.dump(P,open(J,'w'),separators=(',',':'))
for n in('azotea_gotica','ciudad_destruida','coliseo_oceano','autopista_neon','espacio_verde'):
    r=prep.up(cv2.imread(f'{K}biblioteca/fondos/versus/{n}.jpg'));cv2.imwrite(f'/home/claude/vs/img/{n}.png',cv2.resize(r,(1620,int(1620*r.shape[0]/r.shape[1])),interpolation=cv2.INTER_AREA));print(n,flush=True)
# escudo suelto (de la foto de la figura)
c=cv2.imread(K+'biblioteca/figuras/marvel/cap_avengers.png',-1);h,w=c.shape[:2];x0,y0,x1,y1=int(w*.54),int(h*.27),int(w*.87),int(h*.60);cv2.imwrite('q/esc.png',c[y0:y1,x0:x1])
