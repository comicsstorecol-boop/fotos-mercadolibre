import soundfile as sf,sys
sys.path[:0]=['/home/claude/kit-fabrica/explicativo']
from lib import tiempos_palabras as TP
from vs_voz import L as TX
FPS=24;n_=len(TX)
GAP=[0.2216780045351474,.30,.25,.25,.25,.35,.55,.55,.10,.55,.75,.45,.30,1.0,.30,1.45,1.2]
INTRO=18/24   # entrada con el logo
T0=[];VT=[];W=[];t=INTRO
for i,x in enumerate(TX):
    a,sr=sf.read(f'/home/claude/vs/v/{i:02d}.wav');q=.36 if i==0 else .08;T0.append(t);VT.append(t+q);W.append(TP(x,a,sr,q));t+=q+len(a)/sr+GAP[i]   # la primera frase espera a que pase el golpe del VS
TOT=t;T0.append(t);N=int(TOT*FPS);DU=[T0[i+1]-T0[i] for i in range(n_)]
def pal(i,w,k=0): return [a for a,b,c in W[i] if c.strip('.,:¿?').lower()==w][k]
if __name__=='__main__':
    print(round(TOT,2),N,[round(x,2) for x in DU])
    for w in W: print([(round(a,2),c) for a,b,c in w])
