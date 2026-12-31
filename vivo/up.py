import torch,numpy as np,time,cv2,sys
from spandrel import ModelLoader
m=ModelLoader().load_from_file('/home/claude/modelos/realesr-general-x4v3.pth').model.eval();torch.set_num_threads(2)
def up(im,tile=320,pad=12):
    H,W=im.shape[:2];o=np.zeros((H*4,W*4,3),np.float32)
    for y in range(0,H,tile):
        for x in range(0,W,tile):
            a,b=max(0,y-pad),max(0,x-pad);c,d=min(H,y+tile+pad),min(W,x+tile+pad)
            with torch.no_grad(): r=m(torch.from_numpy(im[a:c,b:d].astype(np.float32)/255).permute(2,0,1)[None])[0].permute(1,2,0).clamp(0,1).numpy()
            yy,xx=(y-a)*4,(x-b)*4;h,w=min(tile,H-y)*4,min(tile,W-x)*4
            o[y*4:y*4+h,x*4:x*4+w]=r[yy:yy+h,xx:xx+w]
    return (o*255).round().astype(np.uint8)
K='/home/claude/kit-fabrica/biblioteca/';import os;os.makedirs('img',exist_ok=True)
t=time.time()
for n in ['03','04','06','07','09','10','11']:
    im=cv2.imread(K+f'fondos/doom/{n}.png');r=up(im);r=cv2.resize(r,None,fx=2160/r.shape[0],fy=2160/r.shape[0],interpolation=cv2.INTER_AREA);cv2.imwrite(f'img/f{n}.png',r);print(n,r.shape,round(time.time()-t),flush=True)
for n,b in {'doom_mcu':(321,27,1074,1378),'doom_emperador':(2,9,1089,1376),'reed_brazo':(457,2,1020,1169),'doom_brazos':(324,89,1122,1311)}.items():
    im=cv2.imread(K+f'figuras/marvel/{n}.png',-1);im=im[b[1]:b[3],b[0]:b[2]];A=im[...,3];rgb=im[...,:3].copy();rgb=cv2.inpaint(rgb,((A<200)*255).astype(np.uint8),3,cv2.INPAINT_TELEA) if 0 else rgb
    r=up(rgb);a=cv2.resize(A,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(a,(0,0),2.2);a=np.clip((a.astype(np.float32)-110)*2.2,0,255).astype(np.uint8)
    cv2.imwrite(f'img/{n}.png',np.dstack([r,a]));print(n,r.shape,round(time.time()-t),flush=True)
