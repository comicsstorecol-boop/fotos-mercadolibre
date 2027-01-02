"""quita la base de thanos_comic y thanos_guante -> thanos_clasico y thanos_clasico_guante"""
import cv2,numpy as np,json
K='/home/claude/kit-fabrica/';F_=K+'biblioteca/figuras/marvel/';J=K+'vivo/puntos_fig.json';P=json.load(open(J))
PO=dict(thanos_comic=('thanos_clasico',1200,[[(440,1200),(440,1230),(410,1290),(385,1340),(383,1410),(395,1450),(418,1465),(432,1510),(440,1535),(425,1560),(440,1590),(420,1640),(405,1720),(398,1740),(400,1780),(440,1803),(500,1810),(570,1808),(637,1790),(640,1740),(636,1680),(636,1620),(625,1600),(647,1570),(640,1530),(648,1480),(688,1440),(692,1370),(688,1310),(670,1280),(690,1200)],[(775,1200),(750,1290),(748,1360),(775,1410),(778,1480),(800,1540),(818,1600),(818,1655),(830,1668),(965,1670),(1030,1655),(1040,1610),(1032,1570),(1000,1530),(998,1480),(975,1440),(1030,1400),(1037,1310),(1020,1270),(990,1200)]],
  dict(ojos=[[.535,.0635],[.468,.0635]],manos=[[.87,.40]],pecho=[.509,.226],centro=[.507,.286],pies=[[.63,.835],[.36,.90]])),
 thanos_guante=('thanos_clasico_guante',1200,[[(395,1200),(390,1330),(388,1400),(400,1470),(415,1490),(412,1530),(398,1550),(400,1565),(375,1572),(275,1645),(268,1690),(248,1705),(248,1735),(440,1738),(455,1728),(525,1710),(612,1692),(613,1620),(615,1490),(640,1470),(648,1380),(645,1325),(625,1300),(630,1200)],[(718,1200),(780,1300),(800,1350),(787,1370),(790,1440),(810,1510),(845,1530),(850,1590),(840,1620),(845,1660),(880,1675),(880,1730),(918,1760),(920,1780),(1010,1800),(1110,1802),(1155,1775),(1152,1740),(1135,1690),(1130,1670),(1080,1620),(1085,1580),(1060,1555),(1035,1530),(1045,1480),(1046,1380),(1020,1350),(955,1250),(955,1200)]],
  dict(ojos=[[.546,.13],[.504,.131]],manos=[[.92,.11]],pecho=[.502,.30],centro=[.5,.353],pies=[[.78,.895],[.33,.865]])))
C=[]
for n,(o,y0,pol,pt) in PO.items():
    im=cv2.imread(F_+n+'.png',-1);h,w=im.shape[:2];m=np.zeros((h,w),np.uint8);[cv2.fillPoly(m,[np.array(p,np.int32)],1) for p in pol]
    k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1));g=np.full((h,w),cv2.GC_BGD,np.uint8);g[cv2.dilate(m,k(7))>0]=cv2.GC_PR_BGD;g[m>0]=cv2.GC_PR_FGD;g[cv2.erode(m,k(8))>0]=cv2.GC_FGD;y=y0;s=im[y:,:,:3].copy();gg=g[y:].copy();cv2.grabCut(s,gg,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);r=((gg==1)|(gg==3)).astype(np.uint8);r=cv2.morphologyEx(cv2.morphologyEx(r,cv2.MORPH_OPEN,k(5)),cv2.MORPH_CLOSE,k(7))
    r=cv2.GaussianBlur(cv2.erode(r,k(1)).astype(np.float32),(0,0),1.3);a=im[...,3].astype(np.float32);a[y:]*=r
    if n=='thanos_comic': a[1060:1200,:385]=0;a[1100:1200,1060:]=0
    nl,l,st,_=cv2.connectedComponentsWithStats((a>40).astype(np.uint8));a[l!=1+np.argmax(st[1:,4])]=0;im[...,3]=a.astype(np.uint8);ys,xs=np.where(a>20);x0,x1,y_0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;im=im[y_0:y1,x0:x1];cv2.imwrite(F_+o+'.png',im,[cv2.IMWRITE_PNG_COMPRESSION,9])
    mp=lambda q:[round((q[0]*w-x0)/(x1-x0),3),round((q[1]*h-y_0)/(y1-y_0),3)];P['marvel/'+o]=dict(caja=[0,0,1,1],**{k_:([mp(q) for q in v] if isinstance(v[0],list) else mp(v)) for k_,v in pt.items()});print(o,im.shape,P['marvel/'+o])
    A=im[...,3:]/255.;c=(im[...,:3]*A+110*(1-A)).astype('uint8').copy()
    for q in P['marvel/'+o]['ojos']+P['marvel/'+o]['manos']+[P['marvel/'+o]['pecho']]: cv2.circle(c,(int(q[0]*c.shape[1]),int(q[1]*c.shape[0])),9,(0,0,255),-1)
    C.append(cv2.resize(c,(int(c.shape[1]*1300/c.shape[0]),1300)))
json.dump(P,open(J,'w'),separators=(',',':'));cv2.imwrite('q/b.jpg',np.hstack(C))
