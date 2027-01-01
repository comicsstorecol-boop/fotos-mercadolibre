"""blanco.py id: avisa los segundos en que un destello blanco tapa la imagen"""
import cv2,sys,numpy as np
c=cv2.VideoCapture(f'sal/{sys.argv[1]}.mp4');i=0;L=[]
while 1:
    o,f=c.read()
    if not o: break
    if i%3==0 and i<1290: g=cv2.resize(f,(135,240),interpolation=cv2.INTER_AREA);L.append((i/24,float((g.min(2)>225).mean())))
    i+=1
M=sorted(L,key=lambda x:-x[1])[:5];print('blanco max:',[(round(a,1),round(b,2)) for a,b in M],'cuadros>.12:',sum(b>.12 for _,b in L))
