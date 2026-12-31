import sys;sys.path[:0]=['/home/claude/kit-fabrica','/home/claude/kit-fabrica/explicativo']
import numpy as np,soundfile as sf,generador as G;from motor import PRON_BASE
L=["Iron Man atacó al Capitán América.","Y nadie lo estaba controlando.","Le robaron los planos de su armadura.","Y se los vendieron a un rival.","Tony hizo una lista. Y salió a cazarlos.","Persiguió a Stingray por el mar. Era inocente.","Se metió a una prisión, a apagar las armaduras de los guardias.","El Capitán trató de frenarlo. Tony lo paralizó.","Después, un rival murió en pleno combate.","Los Vengadores de la Costa Oeste lo echaron.","¿Y el final? Iron Man murió.","O eso creyeron todos. La armadura estaba vacía.","¿Tú de qué lado estás? Mándaselo a quien defendería a Tony."]
if __name__=='__main__':
    e=G.tts_engine()
    for i,t in enumerate(L):
        a=np.asarray(e(t,PRON_BASE),np.float32);r=np.abs(a);ix=np.where(r>r.max()*.03)[0];a=a[max(0,ix[0]-400):ix[-1]+1500];sf.write(f'v/{i:02d}.wav',a,G.SR);print(i,round(len(a)/G.SR,2),flush=True)
