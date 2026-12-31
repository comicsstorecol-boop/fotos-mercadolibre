import json,math,sys
FPS=24;VT=[.15,1.95,5.30,8.10,11.95,13.55,15.65];DV=[1.6,3.0,2.49,3.44,1.02,1.52,2.18];TOT=18.6;N=int(TOT*FPS)
ss=lambda k:(lambda k:k*k*(3-2*k))(max(0,min(1,k)));mx=lambda a,b,k:a+(b-a)*k;L3=lambda a,b,k:[mx(x,y,k) for x,y in zip(a,b)]
C=[(0,'A'),(3.42,'X'),(5.18,'B'),(8.0,'I'),(9.72,'V'),(11.72,'D'),(15.4,'F')]
def esc(t): return [(a,n) for a,n in C if a<=t+1e-9][-1]
def ruta(s): return [math.sin(s*.021)*7.5+math.sin(s*.047)*2,15+math.sin(s*.030+1)*6.5,-s]
def base(n,u,t):
    if n=='A': k=ss(u/3.4*.5+.0)*2 if 0 else u/3.42; return 'paisaje',dict(cam=[mx(16,2,ss(k)),mx(2.2,9,ss(k)),mx(118,84,k)],mir=[mx(-10,6,ss(k)),mx(16,27,ss(k)),-90],fov=mx(60,54,k),rol=.03*math.sin(t),mb=.5)
    if n=='X': k=u/1.76; return 'espacio',dict(cam=[mx(-5,-2,k),3.2,mx(30,25,k)],mir=[0,0,0],fov=52,rol=-.2,disco=.0,exp=.55,mb=0)
    if n=='B': k=u/2.82; return 'paisaje',dict(cam=[mx(-46,-20,k),mx(30,13,ss(k)),mx(66,40,k)],mir=[mx(20,8,k),mx(40,34,k),-140],fov=mx(58,50,k),rol=mx(.08,0,ss(k)),mb=.6)
    if n=='I': k=ss(u/1.72); return 'ciudad',dict(vol=0,s=60,est=10,cam=[mx(6.6,-6,k**1.5),mx(13.5,15,k),mx(-34.6,-29,k)],mir=[mx(11.5,12,k),mx(13.0,17,k),mx(-37.4,-44,k)],fov=mx(52,62,k),mb=.7)
    if n=='V':
        v=62+26*ss(u/.9); s=150+62*u+13*max(0,u-.45)**2; at=mx(5.2,6.6,ss(u/1.6)); p=ruta(s);a=ruta(s-at);m=ruta(s+10);q=.05+.10*ss((u-.7)/.4)
        return 'ciudad',dict(s=s,est=mx(14,46,ss(u/1.1)),gi=.3*math.sin(u*2.4),cam=[a[0]*.9+.7+q*math.sin(t*61),a[1]+1.5+q*math.sin(t*73),a[2]],mir=[(p[0]+m[0])/2,(p[1]+m[1])/2+.4,(p[2]+m[2])/2],fov=mx(56,88,ss((u-.2)/1.3)),rol=.10*math.sin(u*2.1),mb=1.0)
    if n=='D': k=u/3.68; d=ss((t-13.35)/.7); return 'espacio',dict(cam=[mx(5,1.5,ss(k)),mx(5.6,2.0,ss(k)),mx(32,13.5,ss(k))],mir=[0,mx(0,.2,k),0],fov=mx(54,60,k),rol=mx(.35,-.08,ss(k)),disco=mx(.30,1.,d),exp=mx(.75,1.08,d),mb=0)
    k=u/3.2; return 'ciudad',dict(vol=0,s=420,est=10,cam=[mx(-1.5,1.5,k),mx(24,29,k),-396-6*k],mir=[0,33,-520],fov=54,ly=30,lz=-466,le=.215,mb=.4)
def est(t):
    a,n=esc(t);e,o=base(n,t-a,t)
    if o.get('mb'): _,p=base(n,t-a-1/FPS,t-1/FPS);o['ant']={k:p[k] for k in('cam','mir','fov')};o['ant']['rol']=p.get('rol',0)
    return e,o
if __name__=='__main__':
    L=[[f'fr/{k:03d}.jpg',est(k/FPS)[0],k/FPS,1,est(k/FPS)[1]] for k in range(N)]
    json.dump(L[::2],open('A.json','w'));json.dump(L[1::2],open('B.json','w'))
    json.dump([[f'q/z{i}.jpg',est(t)[0],t,1,est(t)[1]] for i,t in enumerate((.3,3.0,4.4,5.4,7.6,8.1,9.2,10.2,11.5,12.4,14.6,17))],open('p2.json','w'));print(N)
