import sys;sys.path.insert(0,'/home/claude/kit-fabrica/sonido_pro')
from mezcla import Mezcla
import numpy as np
m=Mezcla(13.0,6)
# 0-1 acción a toda velocidad
m.cama('multitud_ciudad_01',0,1.02,db=-20,entra=.02,sale=.03); m.explosion(.10,db=0,hasta=.9,sale=.06); m.pon('metal',.42,db=-8,revisar=False); m.pon('barrido_07',.72,db=-6,hasta=1.2)
# tiempo parado: corte seco, casi silencio, tic lejano
m.pon('reverse-whoosh-short-strong',1.0,db=-5); m.pon('sub_05',1.0,db=-4); m.cama('ambiente_miedo_01',1.05,6.2,db=-24,entra=.3,sale=.3,bus='mus'); m.cama('reloj_01',1.3,3.0,db=-20,entra=.2,sale=.2,ancho=False)
for t,s in((3.1,'transform-shrink'),(3.95,'digital-scan-clear'),(4.75,'digital-power-down')): m.pon('whoosh-medium-soft',t+.18,db=-10); m.pon(s,t+.05,db=-8)
m.pon('servo_02',5.72,db=-8,hasta=.6); m.pon('mechanical-lock-heavy',6.12,db=-6)
# rebobinar: la explosión al revés
from mezcla import lee,CAT,D
x=lee(f"{D}/{CAT['explosion_08']['archivo']}")[:int(1.1*48000)][::-1].copy(); x=x/np.abs(x).max()*.33; m.pista(x,'fx',6.3); m.pon('reverse-whoosh-long-strong',7.35,db=-8); m.pon('subida_03',7.40,db=-10)
# otra vez, y se apaga la gravedad
m.explosion(7.48,db=-1,hasta=.9,sale=.35); m.pon('digital-power-down',8.15,db=-6); m.cama('ambiente_miedo_03',8.2,10.4,db=-15,entra=.5,sale=.1,bus='mus'); m.cama('campo_fuerza_01',8.3,10.35,db=-22,entra=.5,sale=.05)
for t in(8.9,9.5): m.pon('metal_cae',t,db=-20,pan=.4,revisar=False)
# vuelve la gravedad y el carro choca contra las manos
m.pon('digital-power-up',10.33,db=-9); m.pon('metal_01',10.92,db=0); m.pon('golpe_seco_01',10.92,db=-3,revisar=False); m.explosion(10.9,db=-6); m.pon('metal_cae_01',11.1,db=-12); m.cama('servo_03',11.2,13,db=-20,entra=.3,sale=.1)
m.pon('pop-medium-in',11.45,db=-8)
for k in range(6): m.pon('tecla',11.95+k/7,db=-9,var=1.)
m.pon('click-button-medium',12.86,db=-7)
m.guarda('mix.wav',cues='cues.json')
