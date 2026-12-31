import json,math
FPS=24;TOT=13.0;N=int(TOT*FPS);ss=lambda k:(lambda k:k*k*(3-2*k))(max(0,min(1,k)));mx=lambda a,b,k:a+(b-a)*k;L3=lambda a,b,k:[mx(x,y,k) for x,y in zip(a,b)]
# claves de cámara (t,pos,mira,fov)
K=[(0,[2.1,.75,6.6],[-.1,1.9,-4],46),(1.0,[1.7,.95,6.0],[-.1,1.75,-2],46),(3.1,[4.3,1.0,5.0],[-.5,1.55,-.7],50),(4.3,[4.9,1.7,4.0],[-.5,1.45,-.7],48),(5.9,[4.4,1.35,5.2],[-.5,1.6,-.6],48),(6.9,[2.6,1.1,6.9],[-.1,1.9,-2.5],48),(8.0,[1.5,1.0,6.6],[-.2,2.0,-2.5],50),(10.3,[-1.6,.8,6.9],[.1,2.6,-2.2],54),(11.1,[1.9,.85,6.2],[-.1,1.75,-1.8],48),(13,[2.8,1.0,5.9],[-.2,1.75,-1.4],46)]
def est(t):
    i=max(k for k in range(len(K)-1) if K[k][0]<=t+1e-9);a,b=K[i],K[i+1];k=ss((t-a[0])/(b[0]-a[0]));cam,mir,fov=L3(a[1],b[1],k),L3(a[2],b[2],k),mx(a[3],b[3],k)
    fl=0
    if t<1.0: tau=-.10+1.05*(t/1.0)
    elif t<6.3: tau=.95
    elif t<7.4: tau=mx(.95,.02,ss((t-6.3)/1.1))
    elif t<8.1: tau=mx(.02,.42,ss((t-7.4)/.7))
    elif t<10.35: tau=.42+.02*(t-8.1);fl=ss((t-8.1)/.9)
    elif t<10.95: k=(t-10.35)/.6;tau=mx(.465,.95,k);fl=1-ss(k/.55)
    else: tau=.95+.10*(t-10.95)
    q=.05*math.exp(-max(0,t-10.9)*6)*(t>10.9)+.05*math.exp(-max(0,t-.98)*7)*(t>.98);cam=[cam[0]+q*math.sin(t*71),cam[1]+q*math.sin(t*83),cam[2]]
    return dict(tau=tau,flota=fl,cam=cam,mir=mir,fov=fov,rol=.03*math.sin(t*.7)+.05*fl)
M=[(0,'normal'),(3.1,'gris'),(3.95,'malla'),(4.75,'huesos'),(5.65,'normal')];D=.45
def modo(t): return [m for a,m in M if a<=t+1e-9][-1]
if __name__=='__main__':
    L=[]
    for k in range(N):
        t=k/FPS;L.append([f'fr/{k:03d}_{modo(t)}.jpg','x',t,1,dict(est(t),modo=modo(t))])
        for i in range(1,len(M)):
            if 0<=t-M[i][0]<D: L.append([f'fr/{k:03d}_{M[i-1][1]}.jpg','x',t,1,dict(est(t),modo=M[i-1][1])])
    json.dump(L[::2],open('A.json','w'));json.dump(L[1::2],open('B.json','w'));json.dump([[f'q/h{i}.jpg','x',t,1,dict(est(t),modo=modo(t))] for i,t in enumerate((.35,.8,2.4,3.6,5.2,7.0,9.4,12))],open('p2.json','w'));print(len(L))
