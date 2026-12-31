import sys,cv2,numpy as np,subprocess
sys.path[:0]=['/home/claude/kit-fabrica/vivo','/home/claude/man'];import pro as P,plan as Q
L=lambda k,m:cv2.imread(f'fr/{k:03d}_{m}.jpg')
RO={'gris':'SIN COLOR','malla':'MALLA','huesos':'HUESOS'}
def cuadro(k):
    t=k/24;f=L(k,Q.modo(t))
    for i in range(1,len(Q.M)):
        u=(t-Q.M[i][0])/Q.D
        if 0<=u<1: f=P.onda(L(k,Q.M[i-1][1]),f,max(.02,u),470,950)
    if t<1.0: f=P.estado(f,'EN MARCHA','rec',t)
    elif t<3.1: f=P.estado(f,'TIEMPO DETENIDO','pausa',t-1.0)
    elif t<5.65: m=Q.modo(t);f=P.estado(f,RO[m],'texto',t-[a for a,b in Q.M if b==m][0])
    elif t<6.3: f=P.estado(f,'MONTANDO','texto',t-5.65,col=(255,196,60))
    elif t<7.4: f=P.estado(f,'REBOBINANDO','atras',t-6.3)
    elif 7.4<=t<8.1: f=P.estado(f,'OTRA VEZ','rec',t-7.4)
    elif t<10.35: f=P.estado(f,'GRAVEDAD: 0','texto',t-8.1,col=(255,196,60))
    elif t<11.4: f=P.estado(f,'GRAVEDAD: 9,8','texto',t-10.35,col=(255,86,70))
    else: f=P.barra_comentario(f,'COMICS',t-11.4,y=330)
    if .98<t<1.12: f=np.clip(f*(1+.5*(1-(t-.98)/.14)),0,255).astype(np.uint8)
    return f
if sys.argv[1]=='foto': cv2.imwrite('q/hoja.jpg',np.hstack([cv2.resize(cuadro(int(float(x)*24)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2].split(',')]));sys.exit()
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-i','mix.wav','-c:v','libx264','-preset','slow','-b:v','15M','-maxrate','20M','-bufsize','30M','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
for k in range(Q.N): p.stdin.write(cuadro(k).tobytes())
p.stdin.close();p.wait();print('LISTO',Q.N)
