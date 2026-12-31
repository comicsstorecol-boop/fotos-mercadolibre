import json,math
FPS=24;TOT=12.0;N=int(TOT*FPS);V=.95
ss=lambda k:(lambda k:k*k*(3-2*k))(max(0,min(1,k)));mx=lambda a,b,k:a+(b-a)*k
def est(t):
    T0=8.0; z=-8.2+V*(t if t<T0 else T0+ .5*(1-math.exp(-(t-T0)*2)) ); K=1-ss((t-7.9)/.9)
    a=ss(t/7.8); b=ss((t-5.6)/2.9)
    cam=[mx(mx(-.75,.45,a),.06,b)+.012*math.sin(t*1.3),mx(mx(.62,1.05,a),1.50,b)+.010*math.sin(t*1.9),mx(2.6,1.55,b)]
    mir=[mx(.1,0,a),mx(mx(1.65,1.42,a),1.46,b),mx(-6.5,z,ss(t/3.5))]
    dist=math.dist(cam,[0,1.45,z+.2]); neon=math.dist(cam,[.55,3.02,-6.6]); f=ss((t-4.7)/.5)*(1-ss((t-5.8)/.6)); foco=1/mx(1/dist,1/neon,f)
    pa=max([math.exp(-((t-x)/.07)**2) for x in(2.2,4.4,7.3,8.95,9.12,11.2)]); boca=0 if t<6.9 or t>9.2 else (.35+.65*abs(math.sin(t*11)*math.sin(t*4.3+1)))
    mir2=[.9*ss((t-7.0)/.25)*(1-ss((t-7.6)/.3))-.9*ss((t-7.6)/.3)*(1-ss((t-8.3)/.3)),-.35*ss((t-9.6)/.4)*(1-ss((t-11)/.3))]
    return dict(z0=z-V*t,vel=V,anda=K,cam=cam,mir=mir,fov=mx(38,31,b),foco=foco,ap=mx(.010,.016,b)+.012*f,barre=t/4.2+.25,parp=pa,boca=boca,mira=mir2,res=mx(.42,.20,b),lad=.10*ss((t-9.8)/.5)),dist
if __name__=='__main__':
    L=[[f'fr/f_{k:03d}.jpg','final',k/FPS,TOT,est(k/FPS)[0]] for k in range(N)]+[[f'fr/g_{k:03d}.jpg','gris',k/FPS,TOT,est(k/FPS)[0]] for k in range(int(1.7*FPS))]
    L=[l for l in L if not(l[1]=='final' and l[2]<.9)]
    json.dump(L[::2],open('A.json','w'));json.dump(L[1::2],open('B.json','w'));json.dump([[f'q/d{i}.jpg','final',t,TOT,est(t)[0]] for i,t in enumerate((1.7,3.6,5.4,6.6,7.3,8.6,10.6))],open('p2.json','w'));print(len(L))
