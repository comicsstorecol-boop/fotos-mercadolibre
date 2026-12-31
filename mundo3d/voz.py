import os,sys
K="/home/claude/kit-fabrica";sys.path[:0]=[K,K+"/explicativo"]
import numpy as np,soundfile as sf,generador as G
from motor import PRON_BASE
P=dict(PRON_BASE);P.update({"gorr":("es","gor"),"nick":("en","Nick"),"fury":("en","Fury")})
L=["A Thor no lo venció un villano.","Lo venció un susurro.","Pasó en la Luna.","Nick Fury se le acercó al oído.","Le dijo tres palabras.","Y el martillo cayó.","Intentó levantarlo. No pudo.","¿Qué le dijo?","Gorr tenía razón.","Gorr, el asesino de dioses.","Y Thor le creyó."]
e=G.tts_engine()
for i,t in enumerate(L):
    a=np.asarray(e(t,P),np.float32);r=np.abs(a);ix=np.where(r>r.max()*.03)[0];a=a[max(0,ix[0]-400):ix[-1]+1200];sf.write(f"v/{i:02d}.wav",a,G.SR);print(i,round(len(a)/G.SR,2),t,flush=True)
