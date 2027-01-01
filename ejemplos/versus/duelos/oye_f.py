import sys,numpy as np,soundfile as sf,d_oye,d_tiempo as Q
a,s=sf.read(f'{Q.ID}/mix.wav',dtype='float32');a=a.mean(1);m=[]
for i in range(17):print(i,d_oye.oye(a[int(Q.T0[i]*s):int(Q.T0[i+1]*s)],s))
