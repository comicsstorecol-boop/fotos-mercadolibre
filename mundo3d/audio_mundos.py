import sys;sys.path.insert(0,'/home/claude/kit-fabrica/sonido_pro')
from mezcla import Mezcla
import soundfile as sf,plan as Q
m=Mezcla(Q.TOT,8);V=Q.VT
for i,t in enumerate(V): m.voz(f'v/{i:02d}.wav',t,db=-1)
# 1 lago y montaña
m.cama('viento_01',0,3.5,db=-17,entra=.05,sale=.15); m.cama('mar_01',0,3.5,db=-20,entra=.05,sale=.15); m.pon('sub_05',.02,db=-3)
for i in range(3): m.pon('mechanical-latch-light',2.35+i*.07,db=-4,pan=-.2+.2*i)
# adelanto del tercero: casi silencio y grave
m.pon('reverse-whoosh-medium-strong',3.44,db=1); m.cama('ambiente_miedo_03',3.45,5.2,db=-13,entra=.1,sale=.1); m.pon('latido_01',4.1,db=1)
m.pon('barrido_02',5.2,db=-1); m.cama('viento_01',5.15,8.0,db=-15,entra=.05,sale=.1); m.cama('lluvia_02',5.15,8.0,db=-22,entra=.3,sale=.1); m.pon('transform-fill',6.35,db=-3); m.pon('mechanical-latch-heavy',6.95,db=-2)
# ciudad: cuarto -> calle -> vuelo
m.pon('whoosh-medium-medium',8.0,db=-3); m.cama('multitud_ciudad_01',8.0,11.75,db=-15,entra=.4,sale=.08); m.pon('barrido_07',9.72,db=2); m.cama('propulsor_01',9.6,11.74,db=-8,entra=.35,sale=.05); m.pon('barrido_01',10.55,db=0); m.pon('transform-fill',10.35,db=-4); m.pon('mechanical-latch-heavy',10.9,db=-2)
# vacío: silencio de golpe, pregunta, y se enciende
m.pon('sub_05',11.74,db=2); m.cama('ambiente_miedo_01',11.9,15.5,db=-16,entra=.4,sale=.2); m.pon('latido_01',12.95,db=0); m.pon('subida_03',13.42,db=-2); m.explosion(13.40,db=-3); m.cama('motor_nave_01',13.45,15.4,db=-14,entra=.1,sale=.1); m.pon('transform-fill',14.4,db=-4); m.pon('mechanical-latch-heavy',14.95,db=0)
# cierre
m.pon('whoosh-medium-soft',15.42,db=-3); m.cama('multitud_ciudad_01',15.4,18.6,db=-24,entra=.2,sale=.4); m.pon('pop-medium-in',15.62,db=-13); m.pon('pop-medium-in',15.70,db=-4); m.pon('notification-message-out-soft',16.35,db=-1); m.pon('notification-message-in-soft',16.78,db=0); m.pon('shimmer-medium-bright',17.6,db=-13)
m.cama('musica_ambiente_02',0,18.6,db=-21,entra=.3,sale=.8,bus='mus',desde=8)
m.guarda('mix.wav',cues='cues.json')
