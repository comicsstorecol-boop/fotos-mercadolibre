import sys;sys.path.insert(0,'/home/claude/kit-fabrica/sonido_pro')
from mezcla import Mezcla
import numpy as np
m=Mezcla(12.0,4)
# camas: la calle solo existe cuando entra el color (cortina 0,95-1,6 s)
m.cama('electrico_01',0,1.25,db=-30,entra=.05,sale=.4)
m.cama('lluvia_01',.95,9.7,db=-19,entra=.6,sale=.5); m.cama('lluvia_02',.95,9.7,db=-23,entra=.6,sale=.5); m.cama('lluvia_01',9.2,12,db=-29,entra=.5,sale=.4,hi=900)
m.cama('multitud_ciudad_01',.95,12,db=-34,entra=.8,sale=.5)
m.cama('ambiente_miedo_01',1.4,12,db=-22,entra=1.5,sale=.6,bus='mus')
# muñeco gris: tecleo y tachado con marcador
m.pon('tecleo_02',.02,db=-10,hasta=.5,alinear='inicio')
for k in range(3): m.pon('writing-marker-tick',.74+.07*k,db=-4,var=1.)
# cortina de luz
m.pon('barrido_02',1.25,db=-4); m.pon('trueno_01',1.55,db=-1,sale=1.5); m.pon('sub_05',1.55,db=-7,revisar=False)
# pasos mojados: contacto real de cada talón, crecen al acercarse
for k in range(3,18):
    t=k*.46
    if t<8.3: g=t/8.3; m.pon('paso_mojado',t,db=-12+5*g**1.5,pan=.12*(-1)**k,var=1.,lo=60,hi=6500); m.pon('paso',t,db=-21+5*g**1.5,pan=.12*(-1)**k,var=1.,hi=1800,revisar=False)
# títulos: un toque discreto y distinto; foco: aire + zumbido del neón; pelo: tela con viento; gestos: interferencia
m.pon('chapuzon_01',3.40,db=-7,pan=-.3)
m.pon('whoosh-slow-medium',4.95,db=-7); m.cama('electrico_02',4.6,6.3,db=-15,entra=.3,sale=.5,ancho=False); m.pon('whoosh-medium-medium',6.0,db=-8)
m.pon('aire',6.6,db=-6,pan=.2); m.pon('falla_01',7.5,db=-6); m.pon('digital-scan-subtle',7.9,db=-12)
# llegada: subida que termina en el golpe, vaho y latidos
m.pon('subida_01',8.95,db=-9); m.pon('sub_05',9.05,db=-3); m.pon('barrido_06',9.55,db=-13,hi=2500)
m.pon('latido_01',10.0,db=-2); m.pon('latido_01',11.1,db=-1)
for i in range(8): m.pon('writing-marker-draw' if i%2 else 'writing-marker-write',9.82+i*.165,db=-13,pan=-.6+i*.17,vel=.9+.05*(i%3),desde=.04*(i%3),hasta=.04*(i%3)+.17,alinear='inicio',revisar=i==0)
m.guarda('mix2.wav',cues='cues2.json')
