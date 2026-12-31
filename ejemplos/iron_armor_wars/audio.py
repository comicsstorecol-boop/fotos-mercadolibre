import sys;sys.path.insert(0,'/home/claude/kit-fabrica/sonido_pro')
from mezcla import Mezcla
import tiempo as Q
from tiempo import pal
m=Mezcla(Q.TOT,8);T=Q.T0;D=Q.DU;p=m.pon;c=m.cama
for i in range(13): m.voz(f'v/{i:02d}.wav',Q.VT[i],db=2)
# 0 choque en la prisión
ta=pal(0,'atacó');c('ambiente_miedo_03',0,T[2],db=-20,entra=.03,sale=.2);p('subida_03',ta-.02,db=-3);p('laser_03',ta,db=1);p('metal_03',ta+.10,db=3,pan=-.3);p('sub_05',ta+.10,db=2);c('electrico_01',ta+.1,D[0],db=-13,entra=.05,sale=.3,bus='fx')
# 1 tachado
for k in range(7): p('tecla_01',T[1]+.10+k*.075,db=-7,var=1,revisar=k==0)
p('barrido_02',T[1]+pal(1,'controlando')-.05,db=0)
# 2 robo
tr=T[2]+pal(2,'robaron');c('campo_fuerza_01',T[2],tr+.5,db=-18,entra=.1,sale=.4,bus='fx');p('falla_02',tr+.10,db=1)
for k in range(7): p('paso_0%d'%(1+k%6),T[2]+.12+k*.32,db=-3-abs(k-3),pan=-.8+.27*k,var=1,revisar=k==3)
# 3 copias
for k,t in enumerate((.02,.35,.65)): p('pop-medium-in',T[3]+t,db=0+k,pan=(0,-.4,.4)[k])
p('sub_03',T[3]+.8,db=-2)
# 4 lista y vuelo
for k in range(4): p('tecla_02',T[4]+.15+.17*k,db=2,pan=.4,revisar=k==0)
ts=T[4]+pal(4,'salió')-.15;p('barrido_07',ts+.08,db=4);p('llamarada_03',ts+.12,db=2);c('propulsor_01',ts,T[5]-.02,db=-11,entra=.08,sale=.08,bus='fx');c('viento_01',ts,T[5],db=-12,entra=.1,sale=.1)
# 5 mar
c('mar_01',T[5],T[6],db=-15,entra=.08,sale=.15);c('lluvia_02',T[5],T[6],db=-22,entra=.1,sale=.15);p('trueno_01',T[5]+.16,db=1);p('chapuzon_02',T[5]+.75,db=0);c('propulsor_01',T[5],T[6],db=-19,entra=.1,sale=.2,bus='fx');te=T[5]+pal(5,'era');p('trueno_02',te,db=-2);p('sub_03',T[5]+pal(5,'era')+.45,db=0)
# 6 prisión: se apagan uno por uno
c('ambiente_miedo_05',T[6],T[8],db=-19,entra=.1,sale=.3);c('alarma_01',T[6],T[6]+pal(6,'apagar')+.5,db=-19,entra=.1,sale=.4);c('propulsor_01',T[6],T[7],db=-17,entra=.2,sale=.2,bus='fx');tp=T[6]+pal(6,'apagar')-.1
for i in range(6): p('electrico_0%d'%(1+i),tp+.26*i,db=1,pan=(-.4,.4)[i%2],hasta=.4,revisar=i in(0,4));p('servo_0%d'%(1+i),tp+.26*i+.25,db=-3,pan=(-.4,.4)[i%2],revisar=False)
p('metal_cae_02',tp+1.75,db=0,pan=.5)
# 7 parálisis y silencio
tp=T[7]+pal(7,'tony')+.38;p('subida_02',tp-.02,db=-2,hasta=None);p('electrico_02',tp,db=3);p('sub_05',tp+.02,db=2);p('latido_01',tp+1.05,db=4);p('latido_01',tp+1.75,db=3,revisar=False)
# 8 rival en llamas
c('fuego_01',T[8],T[9],db=-13,entra=.05,sale=.3,bus='fx');p('llamarada_01',T[8]+.12,db=4);p('braam_01',T[8]+pal(8,'murió')+.1,db=-1);p('llamarada_05',T[8]+1.5,db=-1)
# 9 expulsión
c('ambiente_miedo_01',T[9],T[10],db=-18,entra=.2,sale=.2);p('golpe_seco_03',T[9]+pal(9,'echaron'),db=2);p('puerta_nave_02',T[9]+pal(9,'echaron')+.35,db=1);p('sub_03',T[9]+pal(9,'lo')+.6,db=0)
# 10 misil
tm=T[10]+pal(10,'murió')-.02;c('viento_01',T[10],tm,db=-16,entra=.2,sale=.05);c('propulsor_01',T[10],tm,db=-17,entra=.2,sale=.05,bus='fx');c('propulsor_04',tm-.75,tm,db=-5,entra=.5,sale=.03,bus='fx');m.explosion(tm+.02,db=5);p('metal_cae_05',tm+1.0,db=-4);
# 11 vacía
c('fuego_01',T[11],T[11]+2.6,db=-20,entra=.3,sale=.3);y=T[11]+pal(11,'la');c('campo_fuerza_02',y-.05,T[11]+pal(11,'vacía')+.1,db=-9,entra=.1,sale=.1,bus='fx');tv=T[11]+pal(11,'vacía');p('sub_05',tv,db=3);p('metal_05',tv,db=0);p('transform-fill',tv+.66,db=2)
# 12 cierre
t=T[12];p('whoosh-medium-soft',t+.12,db=2);q=t+pal(12,'mándaselo')-.1;p('whoosh-medium-medium',q+.05,db=0);p('notification-message-out-soft',q+.62,db=1);p('notification-message-in-soft',q+1.05,db=1);p('pop-medium-in',q+.95,db=0)
c('musica_ambiente_03',0,T[7]+pal(7,'tony')+.36,db=-21,entra=.2,sale=.08,bus='mus',desde=4);c('musica_ambiente_03',T[8],tm-.05,db=-21,entra=.4,sale=.1,bus='mus',desde=22);c('musica_ambiente_03',tv,Q.TOT,db=-21,entra=.3,sale=.7,bus='mus',desde=40)
m.guarda('mix.wav',cues='cues.json',baja_voz=(.60,.55,.5))
