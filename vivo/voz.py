import os,sys,json
os.environ.update(VOZ_MODO="clonada",VOZ_ACENTO="es-419",VOZ_BLEND="0.42,0.56,0.6,0.33")
K="/home/claude/kit-fabrica";sys.path[:0]=[K,K+"/explicativo"]
import numpy as np,soundfile as sf,generador as G
from motor import PRON_BASE
L=["A Doom lo arruinó un error de cálculo.","Quería hablar con su mamá muerta.","Construyó una máquina.","Reed Richards vio la falla.","¿Doom escuchó? No.","Explota.","¿La cicatriz? Pequeña.","Pero se puso la máscara, todavía caliente.","Y esa sí lo desfiguró.","¿A quién culpó? A Reed.","Lleva más de sesenta años odiándolo.","Por un error que era suyo."]
e=G.tts_engine();os.makedirs("v",exist_ok=True)
for i,t in enumerate(L):
    a=np.asarray(e(t,PRON_BASE),np.float32);r=np.abs(a);ix=np.where(r>r.max()*.03)[0];a=a[max(0,ix[0]-400):ix[-1]+1200]
    sf.write(f"v/{i:02d}.wav",a,G.SR);print(i,round(len(a)/G.SR,2),t,flush=True)
