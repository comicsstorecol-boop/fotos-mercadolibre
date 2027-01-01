import sys;sys.argv=['x']
import cv2,numpy as np
exec(open('/home/claude/kit-fabrica/vivo/up.py').read().split("K='/home")[0])
a=cv2.imread('/home/claude/kit-fabrica/biblioteca/figuras/marvel/thor_grito.png',-1);h,w=a.shape[:2];c=a[:int(h*.19),int(w*.33):int(w*.64)].copy();x=int(c.shape[1]*.535);c[:,:x]=0;c[int(c.shape[0]*.93):]=0
al=c[...,3];b=c[...,:3].copy();b[al<40]=(70,70,75);r=up(b);A=cv2.GaussianBlur(cv2.resize(al,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),2.5).astype(np.float32);A=np.clip((A-118)*2.6,0,255).astype(np.uint8);ys,xs=np.where(A>60);o=np.dstack([r,A])[ys.min()-4 if ys.min()>4 else 0:ys.max()+4,xs.min():xs.max()+4];cv2.imwrite('img/martillo.png',o);print(o.shape)
