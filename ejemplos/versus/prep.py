import sys;sys.argv=['x']
import cv2,numpy as np
exec(open('/home/claude/kit-fabrica/vivo/up.py').read().split("K='/home")[0])
B='/home/claude/kit-fabrica/biblioteca/fondos/doomsday/'
for n in ('dd_arena','dd_arena2','dd_dos_tierras'):
    im=cv2.imread(B+n+'.jpg');h,w=im.shape[:2];im=im[:,int(w*.14):int(w*.86)];r=up(im);s=2300/r.shape[0];cv2.imwrite(f'img/{n}.jpg',cv2.resize(r,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),[1,95]);print(n,r.shape,flush=True)
