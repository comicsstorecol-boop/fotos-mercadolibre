import sys;sys.path.insert(0,'/home/claude/kit-fabrica/vivo')
import efectos_fig as E;from efectos_fig import *
E.carpeta('/home/claude/gen');E.PT.update({'harry_varita':dict(v=(.553,.012)),'voldemort_varita':dict(v=(.305,.183)),'voldemort_ataque':{},'harry_fuego':{}})
VE=(90,255,120);RO=(70,70,255)
def duelo(t):
    f=lugar('hp_godric',t,1.1,.34,.5,bl=4,luz=.8,bruma=(70,95,60))
    a=figura(f,'harry_varita',1250,300,1760,tinte=(.9,.95,1.),b1=(60,60,230),b2=(60,60,120),refl=.12);b=figura(f,'voldemort_varita',1330,800,1770,tinte=(.95,1.03,.92),b1=(60,120,60),b2=(80,235,110),refl=.18)
    p=a(E.PT['harry_varita']['v']);q=b(E.PT['voldemort_varita']['v']);m=((p[0]+q[0])/2+30*math.sin(t*5),(p[1]+q[1])/2);rayo(f,p,m,t,1,RO);rayo(f,q,m,t,1,VE);choque(f,*m,t,1.,col=(140,255,190));CHB.pinta(f,t,.6);return acabado(barra(f,'MAGIA',.55,der='de Harry',antes=.8),1)
def verde(t):
    E.TINTE_FUEGO[0]=(.42,1.,.30);f=lugar('hp_godric',t,1.5,.62,.45,bl=9,luz=.4,bruma=(60,90,50));m=np.zeros((H,W,3),np.uint8);im,_,_=fig('voldemort_ataque');h=1500;w=int(im.shape[1]*h/im.shape[0]);s=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);pega(m,np.repeat(s[...,3:],3,2).astype(np.float32),s[...,3]/255.,540,1880);k=m[...,0]/255.
    llamas(f,k.astype(np.float32),t);figura(f,'voldemort_ataque',1500,540,1880,luz=.75,b1=(80,235,110),b2=(80,235,110));E.TINTE_FUEGO[0]=None;return acabado(f,2)
def holog(t):
    f=lugar('hp_callejon',t,1.1,.5,.5,bl=3,luz=.45,bruma=(90,60,70));pinta_holo(f,'harry_fuego',1300,540,1700,t,1.,.62,col=(120,205,255));return acabado(f,3)
def electr(t):
    f=lugar('hp_boveda',t,1.1,.5,.5,bl=4,luz=.6,bruma=(50,80,130));b=figura(f,'harry_fuego',1450,540,1830,tinte=(.9,.95,1.05),b1=(60,150,255),b2=(60,150,255),refl=.12);[arco(f,b((.45,.3)),b((.2+.2*i,.1+.25*i)),t,i,.9,4,110,(2.4,.8,1.9)) for i in range(4)];CH1.pinta(f,t);return acabado(f,4)
cv2.imwrite('hoja.jpg',np.hstack([cv2.resize(g(1.3),(540,960),interpolation=cv2.INTER_AREA) for g in(duelo,verde,holog,electr)]),[1,93])
