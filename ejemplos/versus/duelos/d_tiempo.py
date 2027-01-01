"""tiempos de un duelo; se instala con el nombre 'vs_tiempo' para que versus.py (formato aprobado) lo use tal cual"""
import os,sys,soundfile as sf
sys.path[:0]=['/home/claude/kit-fabrica/explicativo','/home/claude/vs']
from lib import tiempos_palabras as TP
import fichas as F,vs_voz
ID=os.environ['DUELO'];X=F.D[ID];RAW=X['T']+list(vs_voz.L[14:]);TX=[t.replace('*','') for t in RAW];FPS=24;n_=17
GAP=[.22,.30,.25,.25,.25,.35,.55,.55,.12,.75,.75,.45,.30,.8,.30,1.45,1.2];INTRO=18/24
ruta=lambda i:(f'/home/claude/duelos/{ID}/v/{i:02d}.wav' if i<14 else f'/home/claude/vs/v/{i:02d}.wav')
T0=[];VT=[];W=[];t=INTRO
for i,x in enumerate(TX):
    if i==14: import math;t=math.ceil((t+.0394)*24)/24-.0394;CORTE=round((t+.0394)*24)   # cuadro donde entra el cierre ya hecho
    a,sr=sf.read(ruta(i));q=.36 if i==0 else .08;T0.append(t);VT.append(t+q);W.append(TP(x,a,sr,q));t+=q+len(a)/sr+GAP[i]
TOT=t;T0.append(t);N=int(TOT*FPS);DU=[T0[i+1]-T0[i] for i in range(n_)]
def pal(i,w,k=0): return [a for a,b,c in W[i] if c.strip('.,:¿?').lower()==w][k]
def _est(i):   # palabras marcadas con *…*
    on=False;r=[]
    for w in RAW[i].split():
        ab=w.count('*');z=on or ab>0;r.append(z);on=(on!=(ab%2==1))
    return r
def marca(i,k=0): z=[j for j,b in enumerate(_est(i)) if b];return W[i][min(z[k],len(W[i])-1)][0]
def orac(i,k):
    """segundo en que empieza la oración k"""
    s=[0]+[j+1 for j,w in enumerate(TX[i].split()) if w[-1] in '.?'];return W[i][min(s[k],len(W[i])-1)][0]
CL=[sorted({w.strip('.,:¿?*').lower() for w,b in zip(RAW[i].split(),_est(i)) if b}) for i in range(14)]+[['familia'],['miles'],['paraíso']]
if __name__=='__main__': print(ID,round(TOT,2),N,CORTE,[round(x,2) for x in DU]);[print(len(W[i]),len(TX[i].split()),CL[i]) for i in range(14)]
