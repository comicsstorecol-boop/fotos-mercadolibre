import sys,cv2,numpy as np,subprocess,soundfile as sf,os
sys.path[:0]=['/home/claude/kit-fabrica/vivo','/home/claude/kit-fabrica/explicativo','/home/claude/mun'];import pro as P,plan as Q
from lib import tiempos_palabras as TP
TX=['Esto no lo grabó nadie.','Son tres mundos. Y el último no debería existir.','El primero: montañas talladas por la lluvia.','El segundo: una ciudad donde cada ventana es una casa.','¿Y el tercero?','Se traga hasta la luz.','Mándaselo a quien se iría contigo.']
CL=['nadie','tres','existir','lluvia','ventana','casa','tercero','luz','contigo']
W=[]
for i,x in enumerate(TX): a,sr=sf.read(f'v/{i:02d}.wav'); W.append(TP(x,a if a.ndim==1 else a.mean(1),sr,Q.VT[i]))
fin=[w[-1][1] for w in W]
L=lambda k:cv2.resize(cv2.imread(f'fr/{k:03d}.jpg'),(1080,1920),interpolation=cv2.INTER_LANCZOS4)
PANT=None
def cuadro(k):
    global PANT
    t=k/24;f=L(k)
    for i,w in enumerate(W):
        z=W[i+1][0][0]-.08 if i<6 else 99
        if w[0][0]-.05<=t<z: f=P.subtitulo(f,t,w,CL,y=300)
    if 2.3<=t<5.18: f=P.ranuras(f,[None]*3,t-2.3)
    if 6.35<=t<8.0: f=P.ranuras(f,['Montañas',None,None],t-6.2,(0,(t-6.5)/.5))
    if 10.3<=t<11.72: f=P.ranuras(f,['Montañas','Ciudad',None],t-10.0,(1,(t-10.45)/.5))
    if 11.95<=t<13.3: f=P.ranuras(f,['Montañas','Ciudad',None],t-11.6)
    if 14.3<=t<15.4: f=P.ranuras(f,['Montañas','Ciudad','Agujero negro'],t-14.0,(2,(t-14.45)/.5))
    if t>=15.6:
        if PANT is None: PANT=L(int(14.0*24))
        f=P.celulares(f,PANT,t-15.6,t_pasa=.75,y=1010,alto=700)
    return f
if __name__=='__main__':
    if sys.argv[1]=='foto':
        o=[]
        for x in sys.argv[2].split(','):
            if not os.path.exists(f'fr/{int(float(x)*24):03d}.jpg'): print('falta',x);continue
            o.append(cv2.resize(cuadro(int(float(x)*24)),(360,640),interpolation=cv2.INTER_AREA))
        cv2.imwrite('q/hoja.jpg',np.hstack(o));sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-i','mix.wav','-c:v','libx264','-preset','slow','-b:v','15M','-maxrate','20M','-bufsize','30M','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
    for k in range(Q.N): p.stdin.write(cuadro(k).tobytes())
    p.stdin.close();p.wait();print('LISTO',Q.N)
