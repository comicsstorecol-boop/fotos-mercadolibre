import numpy as np,soundfile as sf,d_voz as DV,d_oye
from d_voz import G,PRON_BASE
e=G.tts_engine();s=G.SR
for k,(t,pr) in enumerate([("Namor contra Aquaman. ¿Quién gana?",None),("Namor contra Aquaman. ¿Quién gana?",('ipa','namˈoɾ')),("Namor contra Aquaman. ¿Quién gana?",('es','namór')),("Namor contra Aquaman. ¿Quién gana?",('es','nnamor')),("Ven, Namor contra Aquaman. ¿Quién gana?",('es','namór'))]):
    P=dict(PRON_BASE)
    if pr: P['namor']=pr
    a=np.asarray(e(t,P),np.float32);sf.write(f'namor_aquaman/n{k}.wav',a,s);print(k,round(len(a)/s,2),d_oye.oye(a,s),flush=True)
