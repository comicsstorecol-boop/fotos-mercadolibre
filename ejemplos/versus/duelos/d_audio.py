import os,sys;sys.path.insert(0,'/home/claude/kit-fabrica/sonido_pro')
from mezcla import Mezcla
import duelo as DL,d_tiempo as Q
from d_tiempo import pal,marca,orac,X as D,ID
DL.V.D='/home/claude/vs'
m=Mezcla(Q.TOT,8);T=Q.T0;U=Q.DU;c=m.cama
CLA={"trueno_01","trueno_02","metal_03","metal_05","golpe_seco_03","braam_01"}
def p(q,t,db=-6,**k): return m.pon(q,t,db=db+(8 if q in CLA else 5),**k)
for i in range(Q.n_): m.voz(Q.ruta(i),Q.VT[i],db=2)
pan=-.4 if DL.sG<0 else .4
# sonido de cada poder: (arranque, impacto)
def poder(tp,t,fuerte=0,dur=.9,imp=True):
    """t = momento del impacto"""
    g=fuerte
    if tp in('repulsor','fotones','verde','morado','cosmico'): p('laser',t-.04,db=1+g);c('campo_fuerza_01',max(0,t-.05),t+dur,db=-13+g,entra=.03,sale=.25,bus='fx')
    elif tp=='haz': p('laser',t-.04,db=1+g);c('electrico_01',t,t+dur,db=-15+g,entra=.03,sale=.2,bus='fx')
    elif tp=='descarga' or tp=='pulso': p('electrico_02',t,db=2+g);p('electrico_04',t+.12,db=0+g);tp=='pulso' and p('wz_digital-power-down' if 0 else 'digital-power-down',t+.15,db=0+g)
    elif tp in('trazos','fuego'): [p('explosion_03' if 0 else 'golpe_seco_03',t-.05+.11*k,db=-5+g,vel=1.5,hasta=.16,sale=.08,revisar=k==0) for k in range(int(dur/.11))]
    elif tp in('flecha','flechas'): [p('whoosh-fast-soft',t-.22+.05*k,db=1+g,revisar=k==0) for k in range(3 if tp=='flechas' else 1)]
    elif tp in('roca','escudo','lanza','puno'): p('whoosh-slow-hard',t-.12,db=2+g)
    elif tp in('golpe','sombra'): p('whoosh-slow-hard',t-.14,db=2+g)
    elif tp=='garras': p('whoosh-fast-soft',t-.05,db=2+g);p('metal_03',t+.02,db=-3+g,vel=1.5)
    elif tp=='latigo': p('whoosh-fast-soft',t-.12,db=2+g);p('golpe_seco_03',t,db=2+g,vel=1.9,hasta=.2,sale=.1)
    elif tp=='veloz': [p('whoosh-fast-soft',t+.13*k,db=-1+g,pan=(-.5,.5)[k%2],revisar=k==0) for k in range(5)];[p('golpe_seco_03',t+.06+.13*k,db=-5+g,vel=1.3,hasta=.2,sale=.1,revisar=False) for k in range(5)]
    elif tp=='tornado': c('viento_01',max(0,t-dur),t+.4,db=-9+g,entra=.3,sale=.4,bus='fx')
    elif tp=='agua': p('chapuzon',t,db=3+g);c('mar',max(0,t-.1),t+dur+.5,db=-12+g,entra=.05,sale=.5,bus='fx')
    elif tp=='onda': p('sub_05',t,db=3+g);p('guerra_lejana_01',t,db=0+g,hasta=1.3,sale=.5)
    if imp:
        if tp in('golpe','sombra','roca','puno','onda'): p('golpe_seco_03',t+.02,db=3+g);p('sub_05',t+.02,db=1+g)
        elif tp in('escudo','lanza'): p('metal_03',t,db=3+g);p('sub_03',t,db=0+g)
        elif tp in('flecha','fuego'): m.explosion(t,db=2+g,hasta=.8)
        elif tp=='flechas': p('golpe_seco_03',t,db=1+g,vel=1.5);p('metal_05',t+.05,db=-3+g)
        elif tp in DL.CO: p('sub_05',t+.02,db=1+g);p('golpe_seco_03',t+.02,db=-1+g)
# entrada y VS
p('whoosh-medium-medium',.06,db=0);p('transform-fill',.10,db=0,hasta=.55,sale=.2);p('sub_03',.06,db=-3,hasta=.5,sale=.2)
p('whoosh-fast-soft',T[0]+.05,db=1);p('metal_03',T[0]+.10,db=2,hasta=.24,sale=.12);p('sub_05',T[0]+.10,db=1,hasta=.24,sale=.12);p('trueno_02',T[0]+.10,db=-4,hasta=.30,sale=.16)
# gancho
p('golpe_seco_03',T[1]+.12,db=0);te=T[1]+orac(1,1)-.05;p('braam_01',te,db=-2);p('sub_03',te,db=0)
# rondas
for s in(2,3,4):
    w=D['R'][s-2][3];p('metal_05',T[s]+.06,db=0);u=T[s]+orac(s,1)-.08;p('whoosh-slow-hard',u+.08,db=-1);p('barrido_07',u+.15,db=-4);p('transform-fill' if w!='E' else 'golpe_seco_03',T[s]+orac(s,2),db=1)
# y ojo
u=T[5]+pal(5,'ojo');p('golpe_seco_03',u,db=0);p('sub_03',u+.42,db=0);u=T[5]+orac(5,1)-.06;p('whoosh-medium-soft',u,db=0);p('sub_05',u+.03,db=0);D['W'][3]=='obj' and p('metal_05',u+.05,db=1)
c('musica_ambiente_03',T[0]+.9,T[6],db=-21,entra=.8,sale=.1,bus='mus',desde=4)
# simulación
p('golpe_seco_03',T[6]+orac(6,1)-.05,db=1);tb=T[6]+min(marca(6),U[6]-1.15)-.05;p('subida_03',tb-.02,db=-5);poder(D['at'][0],tb,0,T[7]-tb-.1)
u=T[7]+pal(7,'cae')+.05;p('golpe_seco_03',u,db=3);p('sub_03',u,db=1);u=T[7]+orac(7,1);p('llamarada_03',u+.05,db=0);p('whoosh-medium-soft',u+.1,db=0)
a8=D['at'][1];u=T[8]+.42*U[8];tf=T[9]+min(marca(9),U[9]-1.0)-.02
if a8=='tornado': c('viento_01',T[8]+.1,tf+.3,db=-10,entra=.3,sale=.3,bus='fx')
else: poder(a8,u+(.14 if a8 in DL.PRO or a8 in DL.DASH else 0),0,tf-u if a8 in DL.CO or a8=='fuego' else .8,imp=False)
# congelado
p('sub_05',tf,db=3);M_=D['M']
if M_ in('LO APAGÓ',): p('digital-power-down',tf+.45,db=2);p('electrico_04',tf,db=1)
elif M_ in('INTANGIBLE','INMUNE','LO ABSORBIÓ','LO CONGELÓ','LO DESHIZO'): c('campo_fuerza_01',tf,T[10],db=-13,entra=.05,sale=.3,bus='fx');p('whoosh-medium-soft',tf+.1,db=1)
elif a8=='roca': m.explosion(tf,db=3,hasta=.8);p('golpe_seco_03',tf,db=3)
elif a8=='flecha': m.explosion(tf,db=2,hasta=.7);p('metal_03',tf,db=0)
else: p('metal_03',tf,db=4) if a8 not in('sombra','garras') else p('golpe_seco_03',tf,db=4);p('metal_05',tf+.02,db=1)
U[9]-(tf-T[9])>1.15 and p('latido_01',tf+.95,db=2)
# K.O.
FI=DL.FIN;u=T[10]+(orac(10,0)+.42 if FI=='golpe' else .50);p('subida_02',u-.02,db=-5);poder(FI,u,1,.45);m.explosion(u,db=3,hasta=.8);u=T[10]+pal(10,'cae')+.10;p('golpe_seco_03',u+.04,db=-1);p('sub_03',u+.05,db=0);p('braam_01',u+.1,db=-1)
u=T[11]+marca(11)-.05;p('llamarada_01',u,db=0);p('trueno_02',u,db=-1);p('transform-fill',u+.1,db=0)
c('musica_ambiente_03',T[6],tf,db=-19,entra=.1,sale=.05,bus='mus',desde=22);c('musica_ambiente_03',T[10],Q.TOT,db=-20,entra=.3,sale=.7,bus='mus',desde=40)
p('whoosh-medium-soft',T[12]+.08,db=0);p('pop-medium-in',T[12]+max(.5,marca(12)-.6),db=0);p('barrido_02',T[13]+.05,db=0);p('pop-medium-in',T[13]+marca(13,0),db=0,pan=-.4);p('notification-message-in-soft',T[13]+orac(13,2),db=1)
for q in(12.25,32.25): p('electrico_04',q+.05,db=-9,revisar=False)
amb=dict(azotea_gotica=('lluvia',-25),ciudad_destruida=('fuego',-26),coliseo_oceano=('mar',-26),autopista_neon=('viento_01',-28),espacio_verde=('viento_01',-30)).get(D['fondo'])
if amb: c(amb[0],T[1]-.3,T[13],db=amb[1],entra=.8,sale=.8)
# cierre de la tienda
p('whoosh-medium-soft',T[14]+.05,db=0);p('pop-medium-in',T[14]+.12,db=0);p('transform-fill',T[14]+pal(14,'únete'),db=-1)
for k in range(5): p(('foley-plastic-slide','impact-medium-soft')[k%2],T[15]+.02+.30*k,db=0,pan=(-.4,.4)[k%2],var=1,revisar=k==0)
p('props-shop-bell',T[15]+1.55,db=-4);p('whoosh-medium-medium',T[16]+.05,db=-1)
for k,q in enumerate(DL.VS.tecleo()): m.pon('maquina_escribir',T[16]+q,db=-10.5,var=1,pan=-.25+.5*k/18)
m.pon('maquina_campana_01',T[16]+DL.VS.tecleo()[-1]+.16,db=-14,revisar=False)
m.guarda(f'{ID}/mix.wav',cues=f'{ID}/cues.json',baja_voz=(.42,.5,.5))
