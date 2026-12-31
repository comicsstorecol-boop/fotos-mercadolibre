import sys,cv2,numpy as np,subprocess,math
sys.path[:0]=['/home/claude/kit-fabrica/vivo','/home/claude/kit-fabrica/sonido_pro'];import poder_fig as Q,vivo as V,pro as P
K='/home/claude/kit-fabrica/biblioteca/fondos/';D=1.5;FPS=24;W,H=1080,1920
E=[('thor_grito','doomsday/dd_valhalla.jpg','THOR'),('goku_ssj3_pie','v/anime_namek.png','GOKU'),('spidey_agacha','v/calle.png','SPIDER-MAN'),('voldemort_varita','harrypotter/hp_godric.jpg','VOLDEMORT'),('hulk_ruge','battleworld/bw_wastelands.jpg','HULK'),('homer_corbata','simpsons/01.png','HOMER'),('strange_pie','battleworld/bw_kunlun.jpg','DOCTOR STRANGE'),('giyu','v/anime_castillo.png','GIYU'),('wanda_pie','battleworld/bw_limbo.jpg','WANDA'),('naruto_rasengan_salto','v/anime_calle2.png','NARUTO'),('magneto_pie','battleworld/bw_technopolis.jpg','MAGNETO'),('harry_varita','harrypotter/hp_callejon.jpg','HARRY POTTER')]
C={}
def fondo(p,u):
    if p not in C:
        im=cv2.imread(K+p);h,w=im.shape[:2];s=max(W*1.16/w,H*1.16/h);C[p]=cv2.GaussianBlur(cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC),(0,0),3.2)
    im=C[p];z=1.14-.10*u;w,h=W*z,H*z;cx,cy=im.shape[1]/2+30*(u-.5),im.shape[0]/2;M=np.float32([[1/z,0,W/2-cx/z],[0,1/z,H/2-cy/z]]);return (cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*.62).astype(np.uint8)
def cuadro(k):
    t=k/FPS;i=min(len(E)-1,int(t/D));u=t-i*D;n,b,no=E[i];f=fondo(b,u/D);D_=Q.PU[Q.clave(n)];im=cv2.imread(Q.ruta(n),-1) if ('a',n) not in C else None
    if im is not None: C[('a',n)]=im.shape[1]/im.shape[0]
    asp=C[('a',n)];al=min(1330,960/asp);e=Q.eo(u/.35);kk=Q.cl((u-.10)/.45);z=(1+.05*u)*(.94+.06*e);bb=D_['caja'];x=540-((bb[0]+bb[2])/2-.5)*asp*al*z
    f=Q.poder(f,n,u*1.0+.35,al*z,x,1560,k=kk*1.05+.02)
    f=V.acabado(f,k,grano=4,vin=.45)
    from PIL import ImageDraw as ID;im=P._capa(f);d=ID.Draw(im);d.text((540,1700),no,font=P._F(84),fill=(255,255,255,255),anchor='mm',stroke_width=5,stroke_fill=(0,0,0,255));return P._une(f,im,Q.eo(u/.2),dy=30*(1-e))
N=int(len(E)*D*FPS)
if __name__=='__main__':
    if sys.argv[1]=='foto': o=[cv2.resize(cuadro(int((i+.7)*D*FPS)),(324,576),interpolation=cv2.INTER_AREA) for i in range(len(E))];cv2.imwrite('d.jpg',np.vstack([np.hstack(o[:6]),np.hstack(o[6:])]));sys.exit()
    if sys.argv[1]=='audio':
        from mezcla import Mezcla
        m=Mezcla(N/FPS,8);p=m.pon;S=[[('trueno_02',.12,4),('electrico_02',.3,1)],[('llamarada_03',.12,4),('subida_02',.55,-2)],[('whoosh-fast-soft',.1,3),('tela_04',.35,1)],[('campo_fuerza_01',.25,1),('ambiente_miedo_03',.1,-6)],[('rugido_03',.25,3),('impact-deep-firm',.12,4)],[('pop-large-bubble',.12,4),('pop-medium-bubble',.45,2),('pop-small-bubble',.7,1)],[('laser_06',.15,0),('fuego_01',.2,-4)],[('chapuzon_03',.15,3),('mar_02',.2,-3)],[('llamarada_04',.15,2),('campo_fuerza_04',.4,0)],[('whoosh-medium-medium',.12,3),('electrico_05',.35,0)],[('metal_05',.15,2),('metal_cae_03',.5,0)],[('appear-burst',.2,3),('vidrio_04',.5,-2)]]
        for i,L in enumerate(S):
            if i: p('whoosh-fast-soft',i*D,db=-2,revisar=False)
            for s,t,db in L: p(s,i*D+t,db=db,hasta=1.6)
        m.cama('musica_ambiente_03',0,N/FPS,db=-13,entra=.1,sale=.6,bus='mus',desde=4);m.guarda('mix.wav',cues='cues.json');sys.exit()
    a,b=[int(N*float(x)) for x in sys.argv[2:4]];p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-preset','slow','-b:v','14M','-maxrate','20M','-bufsize','30M','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
    for k in range(a,b): p.stdin.write(cuadro(k).tobytes())
    p.stdin.close();p.wait();print('LISTO')
