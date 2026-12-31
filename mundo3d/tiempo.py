import soundfile as sf,os
D='/home/claude/thor/';FPS=24
TX=["A Thor no lo venció un villano.","Lo venció un susurro.","Pasó en la Luna.","Nick Fury se le acercó al oído.","Le dijo tres palabras.","Y el martillo cayó.","Intentó levantarlo. No pudo.","¿Qué le dijo?","Gorr tenía razón.","Gorr, el asesino de dioses.","Y Thor le creyó."]
PRE=[.35,.12,.42,.10,.12,.10,.10,.12,.10,.12,.45];POS=[.42,.50,.55,.18,.45,.95,.45,.32,.75,.35,1.10]
dur=[sf.info(f'{D}v/{i:02d}.wav').duration for i in range(11)]
T0=[];t=0
for i in range(11): T0.append(t);t+=PRE[i]+dur[i]+POS[i]
TOT=t;T0.append(t);VT=[T0[i]+PRE[i] for i in range(11)]
# tomas: (escena, líneas que cubre, opciones)
TM=[('m0',0,0),('m1',1,1),('l0',2,2),('l1',3,4),('l2',5,5),('l3',6,6),('l5',7,7),('l4',8,9),('m2',10,10)]
