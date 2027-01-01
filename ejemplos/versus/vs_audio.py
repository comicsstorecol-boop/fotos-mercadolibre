import sys;sys.path.insert(0,'/home/claude/kit-fabrica/sonido_pro')
from mezcla import Mezcla
import vs_tiempo as Q
from vs_tiempo import pal
m=Mezcla(Q.TOT,8);T=Q.T0;D=Q.DU;c=m.cama
CL={"trueno_01","trueno_02","metal_03","metal_05","golpe_seco_03","braam_01"}
def p(q,t,db=-6,**k): return m.pon(q,t,db=db+(8 if q in CL else 5),**k)
for i in range(Q.n_): m.voz(f'v/{i:02d}.wav',Q.VT[i],db=2)
# entrada con el logo: todo termina antes de la voz
p('whoosh-medium-medium',.06,db=0);p('transform-fill',.10,db=0,hasta=.55,sale=.2);p('sub_03',.06,db=-3,hasta=.5,sale=.2)
# 0 choque VS: seco y corto, la voz entra a los .36 s ya limpia
p('whoosh-fast-soft',T[0]+.05,db=1);p('metal_03',T[0]+.10,db=2,hasta=.24,sale=.12);p('sub_05',T[0]+.10,db=1,hasta=.24,sale=.12);p('trueno_02',T[0]+.10,db=-4,hasta=.30,sale=.16);c('electrico_01',T[0]+1.0,T[1],db=-24,entra=.4,sale=.2,bus='fx')
# 1 cómic y fans
p('golpe_seco_03',T[1]+pal(1,'pasó'),db=0);p('pop-medium-in',T[1]+pal(1,'cómic'),db=0);te=T[1]+pal(1,'enfureció');p('braam_01',te,db=-2);p('sub_03',te,db=0)
# rondas: campana de golpe metálico + medidor + punto
for s,w,a in((2,'empate','los'),(3,'punto','superman'),(4,'punto','thor')):
    p('metal_05',T[s]+.06,db=0);p('barrido_07',T[s]+pal(s,a)+.1,db=-4);p('transform-fill' if s!=2 else 'golpe_seco_03',T[s]+pal(s,w),db=1)
u=T[3]+pal(3,'superman')-.1;p('whoosh-slow-hard',u+.1,db=2);c('viento_01',u,T[4],db=-18,entra=.05,sale=.3)
u=T[4]+pal(4,'rayos')-.1;p('trueno_01',u,db=1);p('electrico_02',u+.05,db=1)
# 5 magia
u=T[5]+pal(5,'magia')-.05;p('electrico_04',u,db=1);p('sub_03',u,db=0);u=T[5]+pal(5,'martillo')-.35;p('whoosh-medium-soft',u,db=0);c('campo_fuerza_01',u,T[6],db=-16,entra=.1,sale=.2,bus='fx');p('electrico_02',T[5]+pal(5,'mágico'),db=1)
# 6 pelea
c('musica_ambiente_03',T[0]+.9,T[6],db=-21,entra=.8,sale=.1,bus='mus',desde=4);p('golpe_seco_03',T[6]+1.35,db=1);p('subida_03',T[6]+pal(6,'rayo')-.12,db=-3);u=T[6]+pal(6,'rayo')-.1;p('trueno_01',u,db=3);p('sub_05',u+.03,db=2);c('electrico_01',u,T[7],db=-13,entra=.03,sale=.3,bus='fx')
# 7 cae y se levanta
u=T[7]+pal(7,'cae')+.05;p('golpe_seco_03',u,db=3);p('sub_03',u,db=1);u=T[7]+pal(7,'se');p('llamarada_03',u+.05,db=1);p('whoosh-medium-soft',u+.1,db=0)
# 8 martillo
u=T[8]+pal(8,'lanza')+.12;p('whoosh-slow-hard',u+.3,db=3);c('electrico_01',u,T[9]+.5,db=-13,entra=.1,sale=.05,bus='fx');c('viento_01',u,T[9]+pal(9,'frena'),db=-12,entra=.3,sale=.03)
# 9 una sola mano: golpe y silencio
u=T[9]+pal(9,'frena')-.02;p('metal_03',u,db=4);p('sub_05',u,db=3);p('metal_05',u+.02,db=2);p('latido_01',u+1.05,db=3);p('golpe_seco_03',T[9]+pal(9,'una'),db=-3)
# 10 K.O.
u=T[10]+pal(10,'más')+.02;p('subida_02',u-.02,db=-4);m.explosion(u,db=6,hasta=.9);u=T[10]+pal(10,'cae')+.12;p('golpe_seco_03',u+.04,db=-3);p('metal_cae_02',u+.25,db=-2,pan=.5);p('braam_01',u+.1,db=-1)
# 11 ganador
u=T[11]+pal(11,'superman')-.05;p('llamarada_01',u,db=0);p('trueno_02',u,db=-1);p('transform-fill',u+.1,db=0)
c('musica_ambiente_03',T[6],T[9]+pal(9,'frena')-.02,db=-19,entra=.1,sale=.05,bus='mus',desde=22);c('musica_ambiente_03',T[10],Q.TOT,db=-20,entra=.3,sale=.7,bus='mus',desde=40)
# 12 y 13
p('whoosh-medium-soft',T[12]+.08,db=0);p('pop-medium-in',T[12]+pal(12,'dos'),db=0);p('barrido_02',T[13]+.05,db=0);p('pop-medium-in',T[13]+pal(13,'superman'),db=0,pan=-.4);p('pop-medium-in',T[13]+pal(13,'thor'),db=0,pan=.4);p('notification-message-in-soft',T[13]+pal(13,'qué'),db=1)
# letrero de neón que enciende
for q in(12.25,32.25): p('electrico_04',q+.05,db=-9,revisar=False)
# 14 y 15 cierre de la tienda
p('whoosh-medium-soft',T[14]+.05,db=0);p('pop-medium-in',T[14]+.12,db=0);p('transform-fill',T[14]+pal(14,'únete'),db=-1)
for k in range(5): p(('foley-plastic-slide','impact-medium-soft')[k%2],T[15]+.02+.30*k,db=0,pan=(-.4,.4)[k%2],var=1,revisar=k==0)
p('props-shop-bell',T[15]+1.55,db=-4)
p('whoosh-medium-medium',T[16]+.05,db=-1)
import versus as VS
for k,q in enumerate(VS.tecleo()): m.pon('maquina_escribir',T[16]+q,db=-10.5,var=1,pan=-.25+.5*k/18)   # muy por debajo de la voz
m.pon('maquina_campana_01',T[16]+VS.tecleo()[-1]+.16,db=-14,revisar=False)
m.guarda('mix.wav',cues='cues.json',baja_voz=(.42,.5,.5))
