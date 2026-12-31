import soundfile as sf,sys
sys.path[:0]=['/home/claude/kit-fabrica/explicativo']
from lib import tiempos_palabras as TP
FPS=24
TX=["Iron Man atacó al Capitán América.","Y nadie lo estaba controlando.","Le robaron los planos de su armadura.","Y se los vendieron a un rival.","Tony hizo una lista. Y salió a cazarlos.","Persiguió a Stingray por el mar. Era inocente.","Se metió a una prisión, a apagar las armaduras de los guardias.","El Capitán trató de frenarlo. Tony lo paralizó.","Después, un rival murió en pleno combate.","Los Vengadores de la Costa Oeste lo echaron.","¿Y el final? Iron Man murió.","O eso creyeron todos. La armadura estaba vacía.","¿Tú de qué lado estás? Mándaselo a quien defendería a Tony."]
GAP=[.30,.35,.15,.30,.65,.45,.40,.95,.40,.60,1.05,.70,1.0]
T0=[];VT=[];W=[];t=0
for i,x in enumerate(TX):
    a,sr=sf.read(f'/home/claude/iron/v/{i:02d}.wav');T0.append(t);VT.append(t+.10);W.append(TP(x,a,sr,.10));t+=.10+len(a)/sr+GAP[i]
TOT=t;T0.append(t);N=int(TOT*FPS)
DU=[T0[i+1]-T0[i] for i in range(13)]
def pal(i,w): return next(a for a,b,c in W[i] if c.strip('.,¿?').lower()==w)   # segundo local en que se dice la palabra
if __name__=='__main__':
    print(round(TOT,2),N,[round(x,2) for x in T0]);print('salio',pal(4,'salió'),'inocente',pal(5,'era'),'paralizo',pal(7,'tony'),'murio',pal(10,'murió'),'armadura',pal(11,'la'),'manda',pal(12,'mándaselo'))
