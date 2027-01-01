import sys,json,os;sys.path.insert(0,'/home/claude/kit-fabrica/vivo')
K='/home/claude/kit-fabrica/vivo/';E=lambda fx,col=None,**k:dict(fx=fx,**({'col':col} if col else {}),**k)
DO=[255,200,70];VE=[70,255,110];RO=[255,50,60];AZ=[90,170,255];BL=[235,242,255];NA=[255,140,40];em=lambda *a,**k:E('emoji',que=list(a),**k);co=lambda c,c2,*a:[E('comic',c,col2=c2),em(*a)]
R=json.load(open(K+'poderes_fig.json'));R.update({
'*dc':[E('part',AZ,n=36)],
'batman':[E('humo',[46,56,84]),em('🦇',sube=1),E('brillo',[150,175,220])],'batman_superman':[E('humo',[105,85,62]),E('part',NA,forma='brasa',n=60)],
'superman':[E('llama',[90,150,255],n=.7),E('part',DO,forma='estrella',n=30)],'superman_ojos':[E('haz',RO,cae=.25),E('ojos',RO),E('part',RO,n=30)],'superman_frente':[E('ojos',RO),E('suelo',AZ),E('part',AZ,n=36)],'superman_capa':[E('velocidad',[110,150,255]),E('llama',[90,150,255],n=.6)],'superman_comic':[E('comic',[255,212,40],col2=[60,120,240]),em('💪','⭐')],
'supergirl':[E('llama',[255,210,110],n=.7),E('part',DO,forma='estrella',n=36)],'supergirl_vuela':[E('llama',[90,160,255],n=.8),E('ondas',AZ,de='pecho'),E('part',DO,forma='estrella',n=30)],
'flash':[E('velocidad',DO),E('rayos',DO),E('part',DO,n=50)],'linterna':[E('orbe',VE,r=.9),E('burbuja',VE),E('part',VE,forma='estrella',n=40)],'linterna_guardia':[E('orbe',VE,r=.7),E('aros',VE,r=.10),E('part',VE,forma='estrella',n=40)],
'wonder':[E('suelo',DO),E('brillo',DO),E('part',DO,forma='estrella',n=40)],'wonder_lazo':[E('cinta',DO,luz=1,vueltas=1.1),E('part',DO,forma='estrella',n=40)],'wonder_escudo':[E('ondas',DO,de='escudo'),E('brillo',DO),E('part',DO,forma='estrella',n=30)],
'spidey_arena':[E('part',[215,180,120],forma='polvo',n=80),E('metal',[215,180,120],roca=1),E('sentido',[255,90,90])],'spidey_iron':[E('red',BL),E('brillo',DO),E('sentido',DO)],'spidey_integrado':[E('red',BL),E('brillo',DO),E('sentido',DO)],
'strange_latigo':[E('aros',NA,r=.08),E('part',NA,forma='brasa',n=60)],'venom_hoz':[E('sombra',[90,100,170]),E('garras',[180,190,255])],'thanos_comic':[E('manos',MO:=[170,90,255],una=1,r=1.3),E('part',NA,forma='brasa',n=50),E('suelo',NA)],
'duffman':co(RO,[255,217,15],'🎉','⭐'),'kearney':co([130,150,190],[255,217,15],'👊','🤘'),'rainier':co([190,150,225],[255,217,15],'🏋️','💪'),'willie':co([235,120,70],[90,190,160],'🌱','🧹'),'willie_gaita':co([90,140,220],[235,120,70],'🎵','🌿'),'maggie_pie':co([180,150,240],[255,217,15],'🍼','⭐'),'mcbain_balas':co([200,60,50],[60,60,70],'💥','🕶️'),'alcalde':co([245,200,90],[90,140,220],'🗳️','🎩'),'superintendente':co([120,190,160],[190,190,200],'📋','🏫')})
json.dump(R,open(K+'poderes_fig.json','w'),ensure_ascii=False,indent=0)
import atar_figura as A
M=dict(thor_clasico=dict(arma=[.91,.52]),thor_mjolnir=dict(arma=[.93,.55]),thor_stormbreaker=dict(arma=[.11,.60]),linterna_anillo=dict(orbe=[.13,.29]),linterna_guardia=dict(orbe=[.17,.28],aro=[.17,.28]),wonder_escudo=dict(escudo=[.13,.39]),thanos_guante=dict(manos=[[.92,.11]]),thanos_comic=dict(manos=[[.87,.40]]))
from ultralytics import YOLO;import ultralytics;_m=YOLO('/home/claude/modelos/yolo11x-pose.pt');ultralytics.YOLO=lambda p:_m
P=json.load(open(K+'puntos_fig.json'));B='/home/claude/kit-fabrica/biblioteca/figuras/';N=[]
for s in('dc','marvel','simpsons'):
    for x in sorted(os.listdir(B+s)):
        n=f'{s}/{x[:-4]}'
        if x.endswith('.png') and n not in P: P[n]=A.puntos(B+n+'.png');P[n].update(M.get(x[:-4],{}));N.append(x[:-4])
P['dc/batman_superman']=dict(caja=P['dc/batman_superman']['caja'])
json.dump(P,open(K+'puntos_fig.json','w'),separators=(',',':'));print(len(N),len(P));open('/home/claude/f5/nuevas.txt','w').write(','.join(N))
