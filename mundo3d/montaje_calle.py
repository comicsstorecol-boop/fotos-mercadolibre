import sys,cv2,numpy as np,subprocess,os
sys.path[:0]=['/home/claude/kit-fabrica/vivo','/home/claude/pro'];import pro as P,plan as Q
FPS=24;N=Q.N;MK='/home/claude/kit-fabrica/fuentes/PermanentMarker.ttf'
PS=[(1.75,'Personaje articulado','Camina con los pies clavados'),(3.25,'Charcos y reflejos','Piedra con relieve, agua real'),(4.75,'Cambio de foco','Tú decides qué se mira'),(6.15,'Pelo a pelo','9.000 mechones al viento'),(7.45,'Gestos','Mira, parpadea y habla con luz')]
FIN=9.0
def L(p): return cv2.imread(p)
def cuadro(k):
    t=k/FPS; f=L(f'fr/f_{k:03d}.jpg') if t>=.9 else None; g=L(f'fr/g_{k:03d}.jpg') if t<1.7 and os.path.exists(f'fr/g_{k:03d}.jpg') else None
    if f is None: f=g
    elif g is not None and t<1.62: f=P.cortina(g,f,(t-.95)/.65)
    if t<1.0: f=P.tachado(f,'un muñeco gris',t,y=250,t_tacha=.72,cps=30)
    for i,(a,x,y) in enumerate(PS):
        b=PS[i+1][0] if i<4 else FIN
        if a<=t<b: f=P.paso(f,i+1,5,x,y,t-a,y=150,rot='TÉCNICA')
    d=Q.est(t)[1]
    if 1.7<t<9.0: f=P.contador(f,max(1,round(d)),'m',y=1420,frac=1-(d-1.3)/9.3,alerta=d<3,t=t)
    if t>9.3: f=P.vaho(f,'SÍGUENOS',P.cl((t-9.75)/1.3),k=P.eio((t-9.3)/.45),cy=.72,fuente=MK,tam=230)
    return f
if __name__=='__main__':
    if sys.argv[1]=='foto':
        cv2.imwrite('q/hoja.jpg',np.hstack([cv2.resize(cuadro(int(float(x)*FPS)),(420,747),interpolation=cv2.INTER_AREA) for x in sys.argv[2].split(',')]));sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-i','mix.wav','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
    for k in range(N): p.stdin.write(cuadro(k).tobytes())
    p.stdin.close();p.wait();print('LISTO',N)
