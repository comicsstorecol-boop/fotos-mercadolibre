"""Atar una figura NUEVA: python3 vivo/atar_figura.py marvel/nombre_pose [orbe=x,y arma=x,y escudo=x,y]
Detecta ojos, manos, pecho y pies (yolo11x-pose.pt de github ultralytics/assets v8.3.0 en /home/claude/modelos; pip install ultralytics) y los guarda en puntos_fig.json.
El poder sale de poderes_fig.json por el nombre (personaje_pose, luego personaje). Personaje nuevo: agregar su receta ahi. Luego mirar la prueba q_<nombre>.jpg."""
import sys,json,cv2,numpy as np,os
A=os.path.dirname(os.path.abspath(__file__));B=f'{A}/../biblioteca/figuras/'
def puntos(p):
    from ultralytics import YOLO
    im=cv2.imread(p,-1);h,w=im.shape[:2];a=im[...,3:]/255.;b=(im[...,:3]*a+200*(1-a)).astype(np.uint8);P=int(max(h,w)*.08);b=cv2.copyMakeBorder(b,P,P,P,P,cv2.BORDER_CONSTANT,value=(200,)*3);ys,xs=np.where(im[...,3]>60);D=dict(caja=[round(float(v),3) for v in(xs.min()/w,ys.min()/h,xs.max()/w,ys.max()/h)]);r=YOLO('/home/claude/modelos/yolo11x-pose.pt').predict(b,imgsz=640,conf=.12,verbose=False)[0]
    if not len(r.boxes): return D
    ar=(r.boxes.xywh[:,2]*r.boxes.xywh[:,3]*r.boxes.conf).numpy();k=r.keypoints.data[int(ar.argmax())].numpy();v=k[:,2];g=lambda i:np.array([(k[i,0]-P)/w,(k[i,1]-P)/h]);R=lambda q:[round(float(x),3) for x in q]
    if min(v[1],v[2])>.3: D['ojos']=[R(g(1)),R(g(2))]
    elif v[0]>.3: D['ojos']=[R(g(0))]
    M=[R(g(m)+(g(m)-g(c))*.28 if v[c]>.3 else g(m)) for c,m in((7,9),(8,10)) if v[m]>.35]
    if M: D['manos']=M
    if min(v[5],v[6])>.3: s=(g(5)+g(6))/2;q=(g(11)+g(12))/2 if min(v[11],v[12])>.3 else s+[0,.25];D['pecho']=R(s+(q-s)*.28);D['centro']=R((s+q)/2)
    F=[R(g(m)) for m in(15,16) if v[m]>.35]
    if F: D['pies']=F
    return D
if __name__=='__main__':
    n=sys.argv[1];J=f'{A}/puntos_fig.json';d=json.load(open(J));d[n]=puntos(B+n+'.png')
    for x in sys.argv[2:]: k,v=x.split('=');d[n][k]=[float(q) for q in v.split(',')]
    json.dump(d,open(J,'w'),separators=(',',':'));sys.path.insert(0,A);import poder_fig as Q;f=np.full((1920,1080,3),38,np.uint8);cv2.imwrite(f"q_{n.split('/')[-1]}.jpg",Q.poder(f,n,1.35,1300,540,1700));print(n,d[n],'receta:',[r['fx'] for r in Q.receta(n)])
