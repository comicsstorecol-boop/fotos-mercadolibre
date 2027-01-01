L=["Superman contra Thor. ¿Quién gana?",
"Este duelo sí pasó en un cómic oficial. Y el final enfureció a muchos fans.",
"Ronda uno: fuerza. Los dos mueven montañas. Empate.",
"Ronda dos: velocidad. Superman es más rápido. Punto para él.",
"Ronda tres: armas. Thor tiene el martillo y los rayos. Punto para Thor.",
"Y ojo: la magia sí lastima a Superman. Y ese martillo es mágico.",
"Empieza la simulación. Thor le lanza un rayo directo al pecho.",
"Superman cae. Pero se levanta.",
"Thor lanza el martillo con todo.",
"Y Superman lo frena con una sola mano.",
"Un golpe más, y Thor cae.",
"Ganador: Superman. Pero por muy poco.",
"Y así también terminó en el cómic de dos mil tres.",
"¿Estás de acuerdo? Comenta Superman o Thor. ¿Y qué duelo quieres ver después?",
"Síguenos en Comics Store, y únete a la familia.",
"Estas y miles de figuras más.",
"En comics store punto com punto co. El paraíso del coleccionista."]
if __name__=='__main__':
    import sys;sys.path[:0]=['/home/claude/kit-fabrica','/home/claude/kit-fabrica/explicativo']
    import numpy as np,soundfile as sf,generador as G;from motor import PRON_BASE
    e=G.tts_engine()
    for i,t in enumerate(L):
        if len(sys.argv)>1 and str(i) not in sys.argv[1:]: continue
        a=np.asarray(e(t,PRON_BASE),np.float32);r=np.abs(a);ix=np.where(r>r.max()*.03)[0];a=a[max(0,ix[0]-400):ix[-1]+1500];sf.write(f'v/{i:02d}.wav',a,G.SR);print(i,round(len(a)/G.SR,2),flush=True)
