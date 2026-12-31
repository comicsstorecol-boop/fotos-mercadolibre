import json
from hojas import pts
E=lambda fx,col=None,**k:dict(fx=fx,**({'col':col} if col is not None else {}),**k)
AZ=[90,190,255];BL=[235,242,255];RO=[255,50,60];VE=[70,255,110];MO=[170,90,255];DO=[255,200,70];NA=[255,140,40];RS=[255,90,200];CE=[120,225,255];AG=[40,150,235]
em=lambda *a,**k:E('emoji',que=list(a),**k);co=lambda c,c2,*a:[E('comic',c,col2=c2)]+([em(*a)] if a else [])
R={
# ---------------- MARVEL
'antman':[E('tamano',RO),E('part',[255,120,120],forma='punto',n=30)],
'antorcha':[E('llama',[],n=1.2),E('part',NA,forma='brasa',n=50)],'antorcha_fuego':[E('manos',NA,r=1.2),E('part',NA,forma='brasa',n=50)],'antorcha_manos':[E('manos',NA,r=1.2),E('part',NA,forma='brasa',n=50)],
'apocalipsis':[E('ojos',AZ),E('ondas',[80,140,255],de='pecho'),E('suelo',AZ)],
'blackbolt':[E('ondas',BL,de='boca'),E('rayos',[150,190,255]),E('ojos',BL)],
'britania':[E('brillo',DO),E('part',DO,forma='estrella',n=26)],
'cap':[E('brillo',[150,200,255]),E('part',[150,190,255],forma='polvo',n=26)],'cap_corre':[E('velocidad',[110,160,255]),E('brillo',[150,200,255])],
'steve':[E('rayos',[140,200,255]),E('part',AZ,n=26)],'peggy':[E('part',[255,225,170],forma='polvo',n=26)],
'capmarvel':[E('llama',DO,n=.7),E('manos',DO,r=1.1),E('ojos',DO),E('part',DO,n=40)],
'ciclope':[E('haz',RO),E('ojos',RO)],'ciclope_pie':[E('ojos',RO),E('part',RO,n=30),E('ondas',RO)],'ciclope_arriba':[E('haz',RO,cae=-.35),E('ojos',RO)],
'cosa':[E('suelo',NA),E('part',[200,150,110],forma='polvo',n=30)],
'craneo':[E('humo',[190,30,30]),E('ojos',RO)],'craneo_cubo':[E('humo',[60,120,255]),E('orbe',CE,r=.8),E('ojos',RO)],'craneo_pie':[E('humo',[190,30,30]),E('orbe',CE,r=.6)],
'cuatro':[E('part',CE,forma='estrella',n=30),E('brillo',CE)],
'deadpool':[E('comic',RO,col2=[255,230,90])],'deadpool_katanas':[E('comic',RO,col2=[255,230,90]),E('garras',BL)],'deadpool_salta':[E('velocidad',RO),E('garras',BL)],
'doom':[E('humo',[50,210,100]),E('manos',VE),E('ojos',VE)],'doom_magia':[E('humo',[50,210,100]),E('manos',VE,r=1.25),E('ojos',VE),E('rayos',VE)],'doom_blanco':[E('humo',[225,232,245]),E('ojos',BL),E('part',BL,n=30)],'doom_emperador':[E('llama',[215,230,255],n=1.),E('ojos',BL),E('part',DO,forma='estrella',n=30)],
'gambit':[E('cartas',RS),E('ojos',RS),E('part',RS,n=26)],'gambit_baston':[E('cartas',RS),E('ojos',RS),E('rayos',RS)],
'guardianes':[E('part',NA,forma='estrella',n=40),E('brillo',DO)],
'gwen':[E('red',[255,170,235]),E('sentido',RS)],'spidey':[E('red',[230,235,250]),E('sentido',[255,90,90])],'spidey_salta':[E('red',[230,235,250]),E('velocidad',[255,80,80])],
'miles':[E('manos',AZ,r=1.2),E('rayos',AZ),E('red',[150,190,255])],
'hulk':[E('suelo',VE),E('humo',[60,190,60]),E('part',VE,n=30)],'shehulk':[E('suelo',[90,255,130]),E('part',VE,n=30),E('ojos',VE)],'redhulk':[E('llama',[255,60,20],n=.8),E('suelo',NA),E('ojos',DO)],
'hyperion':[E('haz',[255,70,40]),E('ojos',[255,70,40]),E('part',DO,n=30)],
'iron':[E('reactor',CE),E('manos',CE,arcos=0),E('ojos',CE),E('brillo',CE)],'iron_vuela':[E('propulsor'),E('reactor',CE),E('manos',CE,arcos=0),E('ojos',CE)],'iron_flota':[E('propulsor'),E('reactor',CE),E('manos',CE,arcos=0),E('ojos',CE)],'iron_mark3_danado':[E('reactor',CE),E('rayos',CE),E('part',NA,n=36),E('humo',[70,72,80])],'iron_tony':[E('manos',DO,una=1,r=1.4),E('rayos',DO),E('reactor',CE)],
'tony':[E('part',CE,n=26),E('reactor',CE)],'tony_combate':[E('aros',CE,r=.07),E('part',CE,n=26)],'tony_capucha':[E('part',NA,n=36),E('humo',[60,64,74])],'tony_prueba':[E('propulsor'),E('reactor',CE),E('manos',CE,arcos=1)],
'khonshu':[E('ondas',BL,de='cabeza'),E('part',[225,205,165],forma='polvo',n=50),E('ojos',BL)],'knowhere':[E('ojos',CE),E('part',CE,forma='estrella',n=40)],
'magneto':[E('metal',[220,70,200]),E('manos',[220,70,200],arcos=1),E('ondas',[180,60,190],de='pecho')],
'mistica':[E('ondas',[70,160,255],de='pecho'),E('part',[70,160,255],forma='punto',n=50),E('ojos',DO)],'molecula':[E('manos',RS,r=1.3),E('metal',RS),E('burbuja',RS)],
'namor':[E('cinta',AG),E('part',CE,forma='burbuja',n=36)],'talokan':[E('cinta',[30,170,200]),E('part',CE,forma='burbuja',n=36)],
'nightcrawler':[E('humo',[95,60,190]),E('ojos',DO),E('part',MO,n=26)],
'panther':[E('manos',MO,r=.8),E('brillo',MO),E('part',MO,n=30)],'panther_garras':[E('garras',[200,150,255]),E('brillo',MO),E('ojos',MO)],
'reed':[E('ondas',CE,de='pecho'),E('brillo',CE)],'sam':[E('brillo',[200,215,255]),E('velocidad',RO)],
'shangchi':[E('cinta',DO,luz=1,v=2.4,vueltas=2.),E('manos',DO)],'sinister':[E('humo',[150,20,40]),E('ojos',RO),E('ondas',RO)],
'strange':[E('aros',NA,r=.12),E('part',NA,n=50)],'strange_escudo':[E('aros',NA,r=.17),E('part',NA,n=50)],
'sue':[E('burbuja',CE),E('manos',CE,arcos=0)],
'thanos':[E('manos',MO,una=1,r=1.3),E('part',DO,forma='estrella',n=40),E('suelo',MO)],'thanos_espada':[E('part',[150,140,150],forma='polvo',n=70),E('manos',DO,una=1,r=1.2),E('ojos',MO)],
'thor':[E('rayos',[120,185,255]),E('ojos',AZ),E('part',AZ,n=30)],'thor_rayos':[E('rayos',[120,185,255]),E('ojos',BL),E('ondas',AZ,de='pecho')],
'ultron':[E('ojos',RO),E('reactor',RO),E('rayos',RO),E('metal',RO)],
'venom':[E('sombra',[90,100,170])],'wanda':[E('humo',[200,20,45]),E('manos',[255,40,70],r=1.2),E('ojos',RO)],
'wolverine':[E('garras',[235,240,255]),E('part',DO,n=30)],'xavier':[E('ondas',[190,150,255],de='cabeza'),E('ojos',[200,170,255]),E('part',MO,forma='punto',n=26)],
'zombi':[E('humo',[80,150,60]),E('ojos',[190,255,90])],'zombi_wanda':[E('humo',[150,15,40]),E('manos',RO),E('ojos',[190,255,90])],'zombi_iron':[E('humo',[80,150,60]),E('manos',CE),E('ojos',[190,255,90])],'zombis':[E('humo',[80,150,60],n=1)],
# ---------------- HARRY POTTER
'harry':[E('orbe',[255,110,70],r=.6),E('part',DO,forma='estrella',n=40)],'harry_fuego':[E('orbe',NA,r=.7),E('part',NA,forma='brasa',n=50)],
'hermione':[E('orbe',[150,200,255],r=.6),E('part',DO,forma='estrella',n=46)],'ron':[E('orbe',NA,r=.6),E('part',NA,forma='estrella',n=36)],'trio':[E('part',DO,forma='estrella',n=60)],
'dumbledore':[E('orbe',BL,r=.7),E('ondas',[200,180,255],de='pecho'),E('part',BL,forma='estrella',n=46)],'dumbledore_fenix':[E('part',NA,forma='brasa',n=60),E('ondas',DO,de='pecho')],
'mcgonagall':[E('orbe',VE,r=.6),E('part',[120,240,160],forma='estrella',n=40)],'snape':[E('humo',[45,48,62]),E('manos',MO,r=.7)],
'voldemort':[E('humo',[25,60,35]),E('manos',VE,r=1.),E('ojos',RO)],'voldemort_varita':[E('humo',[25,60,35]),E('orbe',VE,r=.8),E('ojos',RO)],
'draco':[E('orbe',[110,240,170],r=.6),E('humo',[50,90,70])],'quirrell':[E('humo',[95,50,140]),E('manos',MO)],
'hagrid':[E('part',DO,forma='brasa',n=40),em('🍂','🕯️')],'ollivander':[em('🪄','✨'),E('part',DO,forma='estrella',n=40)],
'fluffy':[E('ojos',RO),E('humo',[70,58,50])],'hedwig':[em('✉️','🪶'),E('part',BL,forma='nieve',n=50,baja=1)],'hogwarts':[E('part',DO,forma='estrella',n=60)],'varita':[E('orbe',DO,r=.5),E('part',DO,forma='estrella',n=46)],'varitas':[E('part',DO,forma='estrella',n=46)],
# ---------------- DRAGON BALL
'goku':[E('llama',[210,230,255],n=.8),E('suelo',BL)],'goku_base':[E('llama',[210,230,255],n=.8),E('suelo',BL)],'goku_basepie2':[E('part',BL,n=40),E('manos',BL,una=1),E('velocidad',BL)],
'goku_blue':[E('llama',[40,170,255]),E('rayos',CE),E('part',CE,n=36)],'goku_god':[E('llama',[255,45,50]),E('part',[255,110,80],forma='brasa',n=40)],'goku_kamehameha':[E('orbe',CE,r=1.25),E('llama',[190,220,255],n=.6),E('suelo',CE)],
'goku_nino':[em('☁️','⭐'),E('part',DO,forma='estrella',n=26)],'goku_ssj':[E('llama',[255,205,50]),E('part',DO,n=40)],'goku_ssj3':[E('llama',[255,205,50],n=1.3),E('rayos',[150,205,255]),E('suelo',DO)],'goku_ssj3_ataque':[E('llama',[255,205,50],n=1.3),E('orbe',CE,r=1.3),E('rayos',[150,205,255])],
'goku_ssj4':[E('llama',[255,60,45]),E('rayos',DO),E('suelo',RO)],'goku_ssj4_ataque':[E('llama',[255,60,45]),E('orbe',RO,r=1.4),E('suelo',RO)],'goku_ultra':[E('llama',[200,215,255],n=1.2),E('part',[190,170,255],forma='punto',n=60),E('ojos',BL)],
'vegeta':[E('llama',[110,150,255]),E('suelo',AZ)],'vegeta_blue':[E('llama',[30,110,255]),E('rayos',CE),E('part',CE,n=30)],'vegeta_esfera':[E('orbe',NA,r=.8),E('part',DO,forma='estrella',n=36)],'vegeta_scouter':[E('ojos',VE),E('llama',[150,100,255],n=.7)],'vegeta_ssj':[E('llama',[255,205,50]),E('rayos',DO),E('suelo',DO)],'vegeta_ssjpatada':[E('llama',[255,205,50]),E('velocidad',DO)],'vegeta_ssjpie':[E('llama',[255,205,50]),E('manos',DO,una=1,r=1.2)],
# ---------------- NARUTO
'hashirama':[E('part',[90,190,80],forma='hoja',n=46),E('cinta',[95,140,60]),E('manos',VE,arcos=0)],'kakashi':[E('orbe',CE,r=.9),E('rayos',AZ),E('ojos',RO)],'kakashi_pie':[E('part',[90,190,80],forma='hoja',n=40),E('ojos',RO)],
'madara':[E('llama',[60,90,255]),E('ojos',RO),E('humo',[40,40,80])],'naruto':[E('orbe',CE,r=1.),E('llama',NA,n=.7),E('part',[90,190,80],forma='hoja',n=20)],'naruto_rasengan_corre':[E('orbe',CE,r=1.),E('velocidad',NA),E('cinta',CE,luz=1)],
'sasuke':[E('rayos',[150,120,255]),E('ojos',RO),E('part',MO,n=30)],'sasuke_chidori':[E('orbe',CE,r=.9),E('rayos',AZ),E('ojos',RO)],'sasuke_espada':[E('humo',[60,30,110]),E('rayos',MO),E('ojos',RO)],
# ---------------- ONE PIECE
'luffy':[E('comic',RO,col2=DO),E('suelo',RO)],'luffy_golpe':[E('comic',RO,col2=DO),E('velocidad',RO)],'luffy_salto':[E('comic',RO,col2=DO),E('velocidad',RO)],'luffy_wano':[E('rayos',[200,30,60]),E('humo',[60,14,30]),E('ojos',RO)],'luffy_gear5':[E('humo',[240,242,250]),E('comic',[255,220,90],col2=[190,120,255]),E('part',BL,forma='nube',n=40)],'luffy_merry':[E('part',CE,forma='burbuja',n=50),em('⚓','🌊')],'luffy_pop':[E('comic',RO,col2=DO),em('🏴‍☠️','🍖')],
# ---------------- DEMON SLAYER
'akaza':[E('ondas',[90,170,255],de='pecho'),E('manos',[90,150,255],r=1.),E('part',CE,forma='nieve',n=40)],'daki':[E('cinta',RS),E('part',RS,forma='petalo',n=36,baja=1)],'giyu':[E('cinta',AG,vueltas=2.),E('part',CE,forma='burbuja',n=20)],'gyutaro':[E('humo',[80,20,30]),E('garras',[220,30,60]),E('ojos',VE)],
'inosuke':[E('garras',BL),E('part',[150,165,190],forma='hoja',n=26),E('velocidad',[150,170,200])],'kokushibo':[E('garras',[190,120,255]),E('part',MO,forma='estrella',n=40),E('humo',[45,25,80])],'muzan':[E('sombra',[170,20,40]),E('ojos',RO)],'nezuko':[E('llama',[255,70,170]),E('ojos',RS),E('part',RS,forma='petalo',n=30,baja=1)],
'shinobu':[em('🦋','🌸',sube=1),E('part',[200,140,255],forma='petalo',n=40)],'tanjiro':[E('cinta',AG,vueltas=2.),E('part',CE,forma='burbuja',n=20)],'tanjiro_fuego':[E('cinta',NA,luz=1,vueltas=2.),E('part',NA,forma='brasa',n=60)],'tanjiro_ataque':[E('cinta',NA,luz=1,vueltas=2.),E('part',NA,forma='brasa',n=50)],
'zenitsu':[E('rayos',DO),E('velocidad',DO),E('part',DO,n=36)],'zohakuten':[E('rayos',VE),E('cinta',[90,150,60]),E('ojos',DO)],
# ---------------- JUJUTSU KAISEN
'gojo':[E('ojos',CE),E('orbe',MO,r=1.2),E('burbuja',[120,150,255])],'gojo_sentado':[E('ojos',CE),E('burbuja',[120,150,255]),E('part',CE,forma='punto',n=36)],'itadori':[E('manos',[60,150,255],r=1.1),E('rayos',[230,30,60]),E('suelo',AZ)],
# ---------------- SIMPSON (cómic plano y alegre, sin fuego realista)
'*simpsons':co([95,180,240],[255,217,15]),
'abuelo':co([200,190,230],[255,217,15],'💤','🩴'),'apu':co([120,210,120],[255,217,15],'🛒','🌭'),'ayudante':co([190,225,255],[255,217,15],'🦴','🐾'),'mascotas':co([190,225,255],[255,217,15],'🦴','🐾'),
'barney':co([255,190,70],[170,110,60],'🍺','🫧'),'bart':co([255,110,40],[255,217,15],'🛹','⚡'),'bartman':co([120,70,190],[255,217,15],'🦇','⚡'),'bob':co([190,40,60],[60,30,40],'🎭','🎪'),
'burns':co([120,200,110],[40,60,45],'💵','☢️'),'burns_osito':co([200,160,120],[255,217,15],'🧸','💵'),'caja':co([95,180,240],[255,217,15],'🍩'),'carl':co([255,190,70],[110,200,255],'🍺','☢️'),'lenny':co([255,190,70],[110,200,255],'🍺','☢️'),
'cbg':co([110,190,255],[255,217,15],'📚','⭐'),'diorama_homer_infierno':co([220,50,30],[90,20,20],'🍩','😈'),'diorama':co([140,110,200],[255,217,15],'🤖'),'disco':[E('comic',RS,col2=CE),em('🪩','🎵','✨')],'edna':co([120,210,150],[255,217,15],'🍎','📏'),
'fallout':co([90,160,255],[255,110,60],'☢️','⚡'),'flanders':co([150,215,150],[255,240,190],'🙏','😇'),'flanders_diablo':[E('comic',[220,40,30],col2=[90,15,15]),em('😈','🔥')],'hans':co([190,200,170],[255,217,15],'👓','🏈'),'hombre':co([255,205,40],[40,40,40],'🐝','🍯'),
'homer':co([95,180,240],[255,217,15],'🍩','🍺'),'homer_astronauta':[E('part',BL,forma='estrella',n=60),em('🚀','🪐','⭐')],'homer_beisbol':co([225,50,50],BL,'⚾','🏟️'),'homer_bolos':co([110,190,230],[255,217,15],'🎳','🏆'),'homer_capa':co([90,160,255],RO,'⚡','🥧'),'homer_pintura':co([110,200,90],[255,130,190],'🎨','🖌️'),'homer_rey':co([110,190,240],[255,130,150],'🍔','🌺'),
'kang':[E('comic',[110,220,80],col2=[60,40,110]),em('🛸','👽','⭐')],'kodos':[E('comic',[110,220,80],col2=[60,40,110]),em('🛸','👽','⭐')],'krusty':co([190,110,210],[90,210,160],'🤡','🎪','🎈'),'lego':co([95,180,240],[255,217,15],'🧱'),
'lisa':co([255,90,90],[255,217,15],'📚','⭐'),'lisa_saxo':[E('comic',[90,110,220],col2=[255,217,15]),em('🎷','🎵','🎶')],'maggie':co([180,150,240],[255,217,15],'🍼','🥊'),'marge':co([250,150,185],[190,230,120],'💙','🧁'),'mcbain':co([200,60,50],[60,60,70],'💥','🕶️'),
'milhouse':co([240,140,200],[110,200,255],'👓','🥤'),'moe':co([110,150,130],[255,190,70],'🍺','☎️'),'nelson':co([110,190,230],[255,150,60],'👊','😂'),'otto':co([255,130,170],[255,217,15],'🎸','🚌'),'patty':co([190,150,220],[150,200,230],'🦎','📺'),'selma':co([150,200,240],[190,150,220],'🦎','💍'),'pieman':co([70,110,210],RO,'🥧','⚡'),'playset':co([95,180,240],[255,217,15],'🍔'),
'policia':co([70,110,220],RO,'🚨','🍩'),'policias':co([70,110,220],RO,'🚨','🍩'),'wiggum':co([70,110,220],RO,'🚨','🍩'),'ralph':co([140,190,240],[255,217,15],'🖍️','🐱'),'skinner':co([120,190,230],[190,190,200],'📋','🍎'),'smithers':co([150,120,200],[120,200,110],'📋','☢️'),'tomy':co([90,130,220],[230,60,60],'💣','🧨'),'tony':[],'troy':co([255,140,40],[110,200,255],'🎬','⭐'),
}
R['tony_gordo']=co([60,70,80],[200,170,90],'💵','🎩');R['familia']=co([95,180,240],[255,217,15],'🍩','❤️');R['grupo']=R['familia'];R['*marvel']=[E('part',AZ,n=36)];R['*harrypotter']=[E('part',DO,forma='estrella',n=40)];R['*anime']=[E('llama',[210,230,255])];del R['tony'];R['tony']=[E('part',CE,n=26),E('reactor',CE)]
json.dump(R,open('/home/claude/kit-fabrica/vivo/poderes_fig.json','w'),ensure_ascii=False,indent=0)
# puntos: detector + correcciones a mano (varitas, armas, escudos, orbes)
P={}
for n,e in json.load(open('pose.json')).items(): P[n]=dict({k:([[round(a,3) for a in q] for q in v] if isinstance(v[0],list) else [round(a,3) for a in v]) for k,v in pts(e).items()},caja=e['caja'])
M={'harry_varita':dict(orbe=[.553,.012]),'harry_pie':dict(orbe=[.435,.21]),'draco_pie':dict(orbe=[.19,.11]),'draco_varita':dict(orbe=[.18,.11]),'dumbledore_pie':dict(orbe=[.26,.22]),'dumbledore_fenix':dict(),'hermione_cerca':dict(orbe=[.78,.28]),'hermione_pie':dict(orbe=[.85,.13]),'mcgonagall_pie':dict(orbe=[.34,.03]),'mcgonagall_sombrero':dict(orbe=[.16,.10]),'ron_pie':dict(orbe=[.63,.395]),'snape_pie':dict(manos=[[.02,.45]]),'voldemort_varita':dict(orbe=[.30,.185]),'harry_fuego':dict(orbe=[.23,.42]),'varita_harry':dict(orbe=[.02,.98]),
'thor_grito':dict(arma=[.57,.09]),'thor_rayos':dict(arma=[.18,.13]),'thor_armas':dict(arma=[.10,.14]),'thor_hacha':dict(arma=[.17,.10]),'steve_mjolnir':dict(arma=[.28,.27]),'steve_mjolnir2':dict(arma=[.32,.23]),
'cap_avengers':dict(escudo=[.71,.42]),'cap_corre':dict(escudo=[.11,.26]),'cap_endgame_pie':dict(escudo=[.93,.40]),'cap_ultron':dict(escudo=[.89,.41]),'sam_escudo':dict(escudo=[.65,.44]),'sam_pie':dict(escudo=[.19,.45]),'zombi_cap':dict(escudo=[.26,.51]),'strange_escudo':dict(aro=[.20,.36]),
'iron_vuela':dict(pecho=[.585,.21],pies=[[.39,.975],[.56,.82]]),'iron_flota':dict(pecho=[.507,.23],pies=[[.44,.94],[.555,.90]]),'iron_mark3_danado':dict(pecho=[.71,.25]),'tony_prueba':dict(pecho=[.57,.27],pies=[[.44,.95],[.56,.98]]),
'naruto_rasengan_pie':dict(orbe=[.17,.37]),'naruto_rasengan_salto':dict(orbe=[.29,.08]),'naruto_rasengan_corre':dict(orbe=[.43,.08]),'gambit_carta':dict(orbe=[.33,.14]),'craneo_cubo':dict(orbe=[.14,.42]),'craneo_pie':dict(orbe=[.29,.41]),'thanos_espada':dict(manos=[[.90,.43]]),'thanos_mano':dict(manos=[[.85,.33]]),'vegeta_esfera':dict(orbe=[.78,.60]),'kakashi_chidori':dict(orbe=[.60,.42]),'sasuke_chidori':dict(orbe=[.80,.40]),'goku_ssj4_ataque':dict(orbe=[.25,.37]),'gojo_pie':dict(orbe=[.98,.52]),'knowhere_cabeza':dict(ojos=[[.38,.20],[.72,.24]])}
for n in P:
    b=n.split('/')[-1]
    if b in M: P[n].update(M[b])
GR=('grupo','familia','playset','lego','diorama','caja','lenny_carl','patty_selma','homer_marge','mascotas','cuatro','guardianes','zombis','trio','policias','pieman','tomy')
for n in P:
    if n.split('/')[-1].startswith(GR): P[n]=dict(caja=P[n]['caja'])
faltan=[k for k in M if not any(n.split('/')[-1]==k for n in P)];print('sin foto:',faltan)
json.dump(P,open('/home/claude/kit-fabrica/vivo/puntos_fig.json','w'),separators=(',',':'));print(len(R),'recetas',len(P),'figuras')

F=[n.split('/')[-1] for n in P]
flojos=['reed_pie','reed_pelea','sue_campo','grupo_amigos','playset_casa'];json.dump(dict(recorte_flojo=flojos),open('/home/claude/kit-fabrica/vivo/figuras_por_mejorar.json','w'))
