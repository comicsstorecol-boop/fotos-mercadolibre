import cv2,numpy as np,json,glob,fichas as F
K='/home/claude/kit-fabrica/';P=json.load(open(K+'vivo/puntos_fig.json'));R={k.split('/')[-1]:k for k in P}
L=[]
for k in F.ORDEN:
    for X in 'AB':
        d=F.D[k][X]
        for q in('cara','frente','ataque','poder','dash'):
            if d[q] not in L: L.append(d[q])
C=[]
for n in L:
    im=cv2.imread(f'{K}biblioteca/figuras/{R[n]}.png',-1);h,w=im.shape[:2];s=min(330/h,300/w);r=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype(float);a=r[...,3:]/255;c=np.full((380,310,3),70.);y=340-r.shape[0];x=155-r.shape[1]//2;c[y:y+r.shape[0],x:x+r.shape[1]]=c[y:y+r.shape[0],x:x+r.shape[1]]*(1-a)+r[...,:3]*a;c=c.astype(np.uint8).copy()
    for q in P[n if n in P else R[n]].get('ojos') or []:
        if isinstance(q,list): cv2.circle(c,(int(x+q[0]*r.shape[1]),int(y+q[1]*r.shape[0])),3,(0,0,255),-1)
    cv2.putText(c,f'{n} {h}',(4,368),0,.5,(255,255,255),1,16);C.append(c)
print(len(L),[ (n,list(P[R[n]].keys())) for n in L[:3]])
while len(C)%8: C.append(C[0]*0)
m=[np.hstack(C[i:i+8]) for i in range(0,len(C),8)]
for j in range(0,len(m),4): cv2.imwrite(f'q/f{j}.jpg',np.vstack(m[j:j+4]))
