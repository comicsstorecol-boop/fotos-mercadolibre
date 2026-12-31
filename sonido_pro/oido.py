#!/usr/bin/env python3
"""oido.py — los "oídos" de la fábrica (31-dic-2026). Reconoce lo que se oye, segundo a segundo, y lo compara con lo que DEBERÍA oírse.
Modelo: sherpa-onnx CED-small + Zipformer (AudioSet, 527 clases), en CPU. setup: ./instalar.sh
  python3 oido.py que ARCHIVO [n]            -> qué parece ser ese sonido
  python3 oido.py linea VIDEO|AUDIO          -> transcripción de sonidos cada segundo
  python3 oido.py revisa VIDEO|AUDIO cues.json [--voz voz.wav] -> informe OK / REVISAR por cada sonido"""
import sys,os,json,subprocess,numpy as np
M=os.environ.get('OIDO_MODELOS','/home/claude/modelos/oido');_T=None
ES={'Speech':'voz','Music':'música','Rain':'lluvia','Rain on surface':'lluvia sobre superficie','Raindrop':'gotas','Thunder':'trueno','Thunderstorm':'tormenta','Walk, footsteps':'pasos','Explosion':'explosión','Boom':'estruendo','Whoosh, swoosh, swish':'latigazo de aire','Fire':'fuego','Crackle':'crepitar','Wind':'viento','Waves, surf':'olas','Ocean':'mar','Water':'agua','Splash, splatter':'salpicadura','Heart sounds, heartbeat':'latido','Glass':'vidrio','Shatter':'vidrio roto','Clang':'golpe metálico','Thump, thud':'golpe sordo','Thunk':'golpe seco','Buzz':'zumbido','Hum':'zumbido grave','Mains hum':'zumbido eléctrico','Static':'estática','White noise':'ruido blanco','Pink noise':'ruido rosa','Noise':'ruido','Sine wave':'pitido puro','Beep, bleep':'pitido','Sound effect':'efecto de sonido','Synthesizer':'sintetizador','Silence':'silencio','Squeak':'chirrido','Rub':'roce','Typing':'tecleo','Computer keyboard':'teclado','Click':'clic','Laser':'láser','Alarm':'alarma','Siren':'sirena','Electric shock':'descarga','Spark':'chispa','Roar':'rugido','Whip':'látigo','Mechanisms':'mecanismo','Writing':'escritura','Drum':'tambor','Bass drum':'bombo','Vehicle':'vehículo','Ambient music':'música ambiental','Scary music':'música de miedo','Rustle':'roce de tela','Stream':'corriente de agua','Tick':'tic','Pulse':'pulso','Chirp tone':'tono','Throbbing':'pulsación','Rumble':'retumbo','Scratch':'rasguño','Gurgling':'burbujeo'}
RARO={'Bird':'pájaro','Bird vocalization, bird call, bird song':'pájaro','Chicken, rooster':'gallo','Fowl':'gallina','Cluck':'gallina','Duck':'pato','Quack':'pato','Snake':'serpiente','Hiss':'siseo','Dog':'perro','Cat':'gato','Meow':'gato','Pig':'cerdo','Oink':'cerdo','Frog':'rana','Insect':'insecto','Cricket':'grillo','Mosquito':'mosquito','Fart':'pedo','Burping, eructation':'eructo','Toilet flush':'inodoro','Vacuum cleaner':'aspiradora','Hair dryer':'secador','Frying (food)':'fritura','Spray':'aerosol','Rustling leaves':'hojas','Gunshot, gunfire':'disparo','Fireworks':'pólvora','Baby cry, infant cry':'bebé','Cough':'tos','Snoring':'ronquido','Horse':'caballo','Clip-clop':'caballo','Mouse':'ratón','Rodents, rats, mice':'ratón','Boat, Water vehicle':'lancha','Speech':'voz','Child speech, kid speaking':'voz de niño'}
def es(n): return ES.get(n,n)
def carga(p,sr=16000):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True); return np.frombuffer(r.stdout,np.float32).copy()
def _modelos():
    global _T
    if _T is None:
        import sherpa_onnx as so; _T=[]
        for d,k in (('ced','ced'),('zip','zipformer')):
            f=f'{M}/{d}/model.int8.onnx'; mc=so.AudioTaggingModelConfig(ced=f,num_threads=2) if k=='ced' else so.AudioTaggingModelConfig(zipformer=so.OfflineZipformerAudioTaggingModelConfig(model=f),num_threads=2)
            _T.append(so.AudioTagging(so.AudioTaggingConfig(model=mc,labels=f'{M}/{d}/class_labels_indices.csv',top_k=527)))
    return _T
def oye(x,sr=16000):
    """promedio de los dos modelos -> {clase: prob}"""
    if len(x)<sr: x=np.pad(x,(0,sr-len(x)))
    pk=np.abs(x).max(); x=x*(.5/pk) if pk>1e-4 else x; R={}
    for t in _modelos():
        s=t.create_stream(); s.accept_waveform(sr,x.astype(np.float32))
        for e in t.compute(s): R[e.name]=R.get(e.name,0)+e.prob/2
    return R
def top(R,n=4): return sorted(R.items(),key=lambda a:-a[1])[:n]
def db(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
def ataque(x,sr,t,v=.35):
    """instante real del ataque más fuerte cerca de t"""
    a=max(0,int((t-v)*sr)); s=x[a:int((t+v)*sr)]; h=int(.005*sr); e=np.array([np.sqrt((s[i:i+h*2]**2).mean()) for i in range(0,max(1,len(s)-h*2),h)]); 
    if len(e)<4: return t
    d=np.diff(np.log(e+1e-4)); w=np.exp(-((np.arange(len(d))*h/sr-min(v,t))/.18)**2); return (a+(np.argmax(d*w*(e[1:]>e.max()*.12))+1)*h)/sr
def linea(p,paso=1.,v=2.):
    x=carga(p); o=[]
    for i in range(int(np.ceil(len(x)/16000/paso))):
        t=i*paso; s=x[int(max(0,t+paso/2-v/2)*16000):int((t+paso/2+v/2)*16000)]; o.append((t,db(x[int(t*16000):int((t+paso)*16000)]),top(oye(s),5)))
    return o
if __name__=='__main__':
    c=sys.argv[1]
    if c=='que':
        for n,q in top(oye(carga(sys.argv[2])),int(sys.argv[3]) if len(sys.argv)>3 else 6): print(f'{q:.2f} {es(n)}')
    elif c=='linea':
        for t,d,r in linea(sys.argv[2]): print(f'{t:5.1f}s {d:6.1f} dB  '+' · '.join(f'{es(n)} {q:.2f}' for n,q in r if q>.03))
    elif c=='revisa':
        # cues: [{"t":s,"nombre":"trueno","espera":["Thunder","Explosion"],"suelto":"ruta wav opcional del sonido solo"}]
        # cues.json lo escribe mezcla.py. Falla si no sobresale (<3 dB), si llega tarde o si PARECE OTRA COSA (gallo, aerosol...)
        x=carga(sys.argv[2]); C=json.load(open(sys.argv[3])); voz='--voz' in sys.argv; mal=0
        for q in C:
            t=q['t']; s=x[int(max(0,t-.2)*16000):int((t+max(1.,min(2.,q.get('dur',1))))*16000)]; R=oye(s); p=max([R.get(e,0) for e in q['espera']] or [0]); so=q.get('sobre_db',9); r=[(RARO[n],v) for n,v in R.items() if n in RARO and v>.14 and n not in q['espera'] and not(voz and 'peech' in n)]
            est='RARO   ' if r else 'NO SE OYE' if so<3 else 'OK     '; mal+=est!='OK     '
            print(f"{est:9} {t:6.2f}s {q['nombre'][:26]:26} sobresale {so:+5.1f} dB | parecido {p:.2f} | "+(', '.join(f'suena a {n} {v:.2f}' for n,v in r) or ', '.join(f'{es(n)} {v:.2f}' for n,v in top(R,2))))
        print(f'pico {20*np.log10(np.abs(x).max()):.1f} dBFS · {len(C)-mal}/{len(C)} bien')
