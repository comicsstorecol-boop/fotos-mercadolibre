"""Comics Store · Serie "Camino a Doomsday" Cap. 8 — God Emperor Doom: el villano que se convirtió en Dios.
Uso: FORMATO=horizontal python3 t09_god_emperor.py yt salida.mp4  |  python3 t09_god_emperor.py s1..s4 salida.mp4
Imágenes en IMG_DIR: 01 trono verde con árbol cósmico, 02 muro gigante, 03 planeta mosaico, 04 ciudad de Doom con banderas verdes, 05 balsa espacial."""
import os, sys
os.environ.setdefault("SEMILLA", "godemperor")
os.environ.setdefault("VOZ_MODO", "clonada"); os.environ.setdefault("VOZ_ACENTO", "es-419"); os.environ.setdefault("VOZ_BLEND", "0.42,0.56,0.6,0.50")  # voz B
os.environ.setdefault("IMG_DIR", "/home/claude/godemp/img")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import clima
from t03_asi_nacio_doom import *
from t03_asi_nacio_doom import _tramo, _lista, L
from t01_strange_doom import e_comic
from t05_incursiones import e_revela
from motor import render

PRON = {w.lower(): ("en", w) for w in ["Jonathan", "Hickman", "Esad", "Ribic", "Beyonder", "Beyonders", "Owen", "Reece", "Reed", "Richards",
        "Sue", "Franklin", "Valeria", "Strange", "Thor", "Thors", "Thanos", "Namor", "Shooter", "Mattel", "Battleworld", "Russo", "Doomsday",
        "Secret", "Wars", "Victor", "Von", "Doom", "Marvel", "God", "Emperor", "Black", "Panther", "Robert", "Downey", "Jr.", "Infamous", "Iron", "Miles", "Morales", "Ultimate", "Comic-Con", "Peter", "Parker", "Spider-Man", "Cyclops", "Molecule", "Man"]}
PRON.update({"ribić": ("en", "Ribich"), "t'challa": ("en", "T'Challa")})
VER = VERDE
COLORES = (VERDE, ORO)
def e_estrellas_l(titulo, nota=5):
    def f(t, d):
        c = cosmos(t, "doom"); figura(c, "doom_trono2", P(W / 2, W * .82), PISO, P(560, 560), t, "der", alpha=P(.35, 1), reflejo=False)
        texto(c, titulo, P(W / 2, W * .4), P(620, 300), P(64, 64), (255, 255, 255), glow_col=VER)
        estrellas(c, t, nota, P(W / 2, W * .4), P(900, 520)); texto(c, f"{nota} / 5", P(W / 2, W * .4), P(1120, 700), P(90, 84), ORO, alpha=eo(pr(t, 1.5, .3)), glow_col=ORO)
        return zoom(c, t, d, 1.0, 1.05)
    return S("estrellas", f)

def e_continuara_l():
    def f(t, d):
        c = cosmos(t, "doom", velocidad=.5); figura(c, "beyonder_brazos", W / 2, PISO, FH * .9, t, "pop", alpha=.6)
        c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
        texto(c, "CONTINUARÁ…", W / 2, P(860, 470), P(130, 140), (255, 255, 255), alpha=eo(pr(t, .5, .6)), glow_col=VERDE, stroke=8)
        chip(c, "CAP. 9 · SECRET WARS", W / 2, P(1100, 650), ORO, P(40, 40), eo(pr(t, 1.2, .4)))
        return c
    return S("continuara", f)

def e_cta_l(youtube=False):
    def f(t, d):
        c = cosmos(t, "doom")
        figura(c, "doom_trono", P(W / 2, W * .24), P(1180, 880), P(760, 700), t, "pop", reflejo=False)
        caja_comentario(c, t, "DOOM", x=P(W / 2, W * .68), y=P(1320, 400), col=VER)
        if youtube: chip(c, "HISTORIA COMPLETA EN YOUTUBE", W / 2, P(1560, 900), ROJO, P(40, 38), eo(pr(t, 1.6, .3)), (40, 6, 10))
        barra_suscribir(c, t, x=P(W / 2, W * .68), y=P(1740, 600), inicio=2.0 if youtube else 1.4)
        return c
    return S("cta", f)

def bloques():
    B = {}
    B["intro"] = [
        L(e_narrador(), INTRO_GAMER[0], *INTRO_GAMER[1]),
        L(e_foto(3, chip_txt="BATTLEWORLD", mov=1), "Todo el multiverso murió. Solo un hombre lo salvó… y después se proclamó Dios.", "murió", "dios"),
        L(e_impacto("GOD EMPEROR\nDOOM", VERDE, "doom", fig="doom_trono"), "Él es God Emperor Doom.", "doom"),
        L(e_grupo(["doom_magia", "strange_magia", "molecula_clasico", "reed_pie"], "CAMINO A DOOMSDAY · CAP. 8", "doom", VERDE), "Bienvenido al capítulo ocho de Camino a Doomsday: el villano que se convirtió en Dios.", "ocho", "dios"),
        L(e_dos("beyonder_pose", "panther_mascara", "FIGURAS DE COMICS STORE", "mistico", chip_col=ORO), "Y como siempre, todas las figuras que vas a ver son de nuestra tienda, Comics Store.", "figuras", "store"),
        L(e_narrador(), "Quédate hasta el final, porque esta es la historia en la que se basa Avengers Doomsday. Y su final te va a sorprender.", "final", "doomsday"),
    ]
    B["cap1"] = [
        L(e_capitulo(1, "EL FIN DE TODO", ROJO, "rojo"), "Capítulo uno. El fin de todo.", "fin"),
        L(e_foto(5, chip_txt="LA ÚLTIMA INCURSIÓN", mov=2), "¿Recuerdas las incursiones del capítulo cuatro? Mundos enteros chocando entre sí. Al final, ya no quedaba ningún universo a salvo.", "incursiones", "salvo"),
        L(e_fig("doom_libro", "TIME RUNS OUT", "doom"), "Durante meses, los cómics de los Vengadores contaron esa cuenta regresiva en una saga llamada El Tiempo se Acaba. Y el reloj llegó a cero.", "meses", "cero"),
        L(e_comic("2015", "#1", fig="doom_magia", titulo="SECRET WARS"), "Así empieza Secret Wars, de dos mil quince, escrita por Jonathan Hickman y dibujada por Esad Ribić. Nueve números que cambiaron Marvel para siempre.", "hickman", "nueve"),
        L(e_impacto("TODO\nMURIÓ", ROJO, "rojo", fig="reed_pie"), "En el primer número ocurre la última incursión. La Tierra de siempre y la Tierra Ultimate chocan… y el multiverso entero se apaga.", "última", "apaga"),
        L(e_fig("reed_legends", "LA TIERRA ULTIMATE", "azul"), "La Tierra Ultimate era una versión más moderna del universo Marvel, creada en el año dos mil. Ahí vivía Miles Morales, el otro Spider-Man.", "ultimate", "miles"),
        L(e_foto(5, chip_txt="LAS BALSAS", mov=4), "Antes del final, los héroes construyeron balsas salvavidas para escapar. Pero casi nadie logró subir.", "balsas", "subir"),
        L(e_fig("reed_pie", "EL FRACASO DE REED", "azul"), "Reed Richards, el hombre más inteligente del mundo, no pudo salvar ni siquiera a su propia familia.", "reed", "familia"),
        L(e_narrador(), "Pero mientras todos se rendían, había alguien que llevaba años preparándose para este momento. Alguien que nunca se rinde.", "preparándose", "rinde"),
    ]
    B["cap2"] = [
        L(e_capitulo(2, "LA ALIANZA IMPOSIBLE", ORO, "doom"), "Capítulo dos. La alianza imposible.", "alianza"),
        L(e_grupo(["doom_magia", "strange_portal", "molecula_clasico"], "EL TRÍO", "doom", VERDE), "Doctor Doom, Doctor Strange y el Hombre Molécula se unieron para enfrentar a los responsables de todo.", "unieron", "responsables"),
        L(e_fig("beyonder_brazos", "LOS BEYONDERS", "mistico"), "Los Beyonders: seres de más allá del multiverso, tan poderosos que creaban y destruían realidades como un experimento.", "beyonders", "experimento"),
        L(e_impacto("ELLOS CAUSARON\nLAS INCURSIONES", (255, 230, 150), "mistico", fig="beyonder_pose"), "Y la gran revelación: las incursiones no eran un accidente. Los Beyonders estaban destruyendo el multiverso a propósito.", "propósito", "beyonders"),
        L(e_fig("beyonder_pose", "EL TODOPODEROSO", "mistico"), "En las Secret Wars de mil novecientos ochenta y cuatro, el Beyonder era uno solo. Hickman los convirtió en una raza entera.", "ochenta", "raza"),
        L(e_fig("molecula_clasico", "EL HOMBRE MOLÉCULA", "mistico"), "Y aquí entra el Hombre Molécula, Owen Reece, que puede controlar la materia a nivel atómico.", "molécula", "atómico"),
        L(e_impacto("BOMBAS\nVIVIENTES", (255, 90, 200), "mistico", fig="molecula_pie"), "Los Beyonders habían puesto un Hombre Molécula en cada universo… como una bomba para destruirlo cuando quisieran.", "bomba", "destruirlo"),
        L(e_fig("doom_magia", "EL PLAN", "doom"), "Doom tuvo una idea brutal: juntar a muchos Hombres Molécula y convertirlos en un arma contra los propios Beyonders.", "arma", "beyonders"),
        L(e_narrador(), "Fíjate en algo: mientras los héroes peleaban entre ellos, Doom llevaba años estudiando a los Beyonders. Él era el único que tenía un plan.", "estudiando", "plan"),
        L(e_dos("doom_vuelo", "beyonder_brazos", "DOOM VS BEYONDERS", "doom", vs=True), "Y funcionó. Doom destruyó a los Beyonders… y absorbió todo su poder.", "destruyó", "poder"),
        L(e_dos("doom_vuelo", "beyonder_pose", "NO ERA LA PRIMERA VEZ", "doom", chip_col=ORO), "Y no era la primera vez: en las Secret Wars de mil novecientos ochenta y cuatro, Doom ya le había robado el poder al Beyonder. Pero esa historia te la cuento en el próximo capítulo.", "primera", "beyonder"),
        L(e_impacto("DOOM ES\nDIOS", VERDE, "doom", fig="doom_trono"), "Por primera vez en su vida, Víctor von Doom era omnipotente.", "omnipotente"),
    ]
    B["cap3"] = [
        L(e_capitulo(3, "BATTLEWORLD", VERDE, "doom"), "Capítulo tres. Battleworld.", "battleworld"),
        L(e_foto(3, chip_txt="UN MUNDO DE PEDAZOS", mov=1), "Con ese poder, Doom rescató los pedazos de los mundos que se estaban destruyendo, y los unió en un solo planeta: Battleworld.", "pedazos", "battleworld"),
        L(e_foto(3, chip_txt="LOS DOMINIOS", mov=3), "Cada región era un mundo distinto: un dominio. Uno con zombis, otro con la era de Apocalipsis, otro con una ciudad del futuro… todos juntos.", "dominio", "juntos"),
        L(e_impacto("UN DIOS\nCON CASTILLO", VERDE, "doom", fig="doom_trono2"), "Y Doom no gobernaba como un rey. Gobernaba como un dios: decidía quién vivía, quién moría y hasta cuándo salía el sol.", "dios", "sol"),
        L(e_fig("doom_brazos", "LOS BARONES", "doom"), "Cada dominio tenía un barón que le respondía a Doom. Y quien desobedecía, recibía un castigo.", "barón", "castigo"),
        L(e_foto(4, chip_txt="EL CASTILLO DE DOOM", mov=4), "En el centro de todo estaba el castillo de Doom, con banderas verdes, desde donde gobernaba cada rincón de Battleworld.", "castillo", "gobernaba"),
        L(e_foto(2, chip_txt="EL MURO", mov=1), "Al sur estaba el Muro, una muralla gigante que protegía el imperio de los horrores que había afuera. Ahí mandaban a los castigados.", "muro", "castigados"),
        L(e_grupo(["thor_mjolnir", "thor_clasico", "thor_hacha"], "LOS THORS", "azul", (120, 190, 255)), "¿Y la policía? Un ejército de Thors, de distintas realidades, con el martillo en la mano y obedeciendo a Doom.", "thors", "martillo"),
        L(e_fig("strange_magia", "SHERIFF STRANGE", "mistico"), "Y su mano derecha era Doctor Strange, convertido en el sheriff de Battleworld.", "strange", "sheriff"),
        L(e_impacto("NADIE LO\nRECORDABA", ORO, "doom"), "Lo más loco: casi nadie recordaba el mundo de antes. Para todos, Doom siempre había sido Dios.", "recordaba", "dios"),
        L(e_impacto("DECENAS DE\nSERIES", ORO, "doom"), "Cada dominio tuvo su propio cómic. Secret Wars llegó con decenas de series paralelas, una para cada rincón de Battleworld.", "decenas", "series"),
        L(e_narrador(), "Piénsalo: el villano había salvado lo que quedaba de la realidad. Pero lo había hecho a su manera. Y esa manera tenía un precio.", "salvado", "precio"),
    ]
    B["cap4"] = [
        L(e_capitulo(4, "LA VIDA ROBADA", (90, 170, 255), "azul"), "Capítulo cuatro. La vida robada.", "robada"),
        L(e_foto(1, chip_txt="EL TRONO DE DOOM", mov=4), "En su castillo, sobre un trono al pie de un árbol gigante, Doom por fin tenía todo lo que siempre había querido.", "trono", "querido"),
        L(e_dos("doom_trono2", "sue_pie", "SU FAMILIA", "azul", chip_col=(90, 170, 255)), "Incluso la familia de Reed. Sue Storm era su esposa. Y Franklin y Valeria eran sus hijos.", "sue", "hijos"),
        L(e_fig("franklin_pie", "FRANKLIN", "azul"), "Ellos no sabían nada. Creían que Doom siempre había sido su padre.", "padre"),
        L(e_fig("doom_trono2", "UN BUEN PADRE", "doom"), "Y lo más inquietante: Doom era un buen padre y un buen esposo. A su manera, de verdad los quería.", "padre", "quería"),
        L(e_fig("doom_brazos", "VALERIA", "doom"), "Y hay un detalle: en los cómics, Doom ayudó a Sue a dar a luz a Valeria. Por eso la niña lleva el nombre del gran amor de juventud de Doom.", "valeria", "amor"),
        L(e_impacto("LA VIDA\nDE REED", (90, 170, 255), "azul", fig="reed_legends"), "Doom no solo quería ser Dios. Quería la vida de su enemigo, la vida que siempre envidió.", "vida", "envidió"),
        L(e_foto(4, chip_txt="LA CIUDAD DE DOOM", mov=2), "Battleworld era un mundo en paz… pero una paz construida con mentiras.", "paz", "mentiras"),
        L(e_narrador(), "Y todo funcionaba. Hasta que alguien abrió una balsa que llevaba ocho años esperando.", "balsa", "ocho"),
    ]
    B["cap5"] = [
        L(e_capitulo(5, "LOS SOBREVIVIENTES", ORO, "doom"), "Capítulo cinco. Los sobrevivientes.", "sobrevivientes"),
        L(e_foto(5, chip_txt="LA BALSA", mov=1), "En las balsas salvavidas, algunos sobrevivientes habían quedado dormidos durante ocho años.", "dormidos", "años"),
        L(e_fig("strange_magia", "EL SECRETO DE STRANGE", "mistico"), "Y Strange guardaba un secreto: había encontrado la balsa de los héroes ocho años antes, y la mantuvo escondida de Doom.", "secreto", "escondida"),
        L(e_grupo(["reed_pie", "panther_mascara", "strange_portal"], "LOS HÉROES", "azul", ORO), "En una venían Reed Richards, Black Panther, Spider-Man, Cíclope y otros héroes.", "reed", "héroes"),
        L(e_dos("thanos_frente", "namor_tridente", "LA CÁBALA", "rojo", chip_col=ROJO), "Y en otra venían villanos: la Cábala, con Thanos y Namor. Todos despertaron en un mundo que no conocían.", "thanos", "namor"),
        L(e_fig("strange_portal", "LA TRAICIÓN DE STRANGE", "mistico"), "Strange los encontró y los protegió. Porque en el fondo, sabía que Doom no era un dios de verdad.", "protegió", "verdad"),
        L(e_narrador(), "Y aquí la historia se pone muy oscura, porque Doom no perdona una traición. Ni siquiera de su mejor amigo.", "oscura", "traición"),
        L(e_impacto("DOOM MATA A\nSTRANGE", VERDE, "doom", fig="doom_magia"), "Cuando Doom lo descubrió, mató a Strange, su único amigo. Ese fue el comienzo de su caída.", "strange", "caída"),
        L(e_dos("ciclope_pie", "doom_vuelo", "CÍCLOPE VS DOOM", "rojo", vs=True), "Cíclope, con el poder del Fénix, lo enfrentó cara a cara. Pero contra un dios, ni el Fénix fue suficiente.", "fénix", "suficiente"),
        L(e_narrador(), "Doom parecía imposible de vencer. Pero tenía un punto débil… y no era un arma. Era una persona.", "débil", "persona"),
    ]
    B["cap6"] = [
        L(e_capitulo(6, "EL PUNTO DÉBIL", (255, 90, 200), "mistico"), "Capítulo seis. El punto débil.", "débil"),
        L(e_fig("molecula_pie", "LA FUENTE DEL PODER", "mistico"), "El poder de Doom no era suyo del todo. Pasaba a través del Hombre Molécula.", "molécula", "poder"),
        L(e_impacto("DOS\nSPIDER-MAN", ROJO, "rojo", fig="molecula_pie"), "¿Y quién lo encontró? Los dos Spider-Man, Peter Parker y Miles Morales, que dieron con el escondite del Hombre Molécula. Desde ahí, todo empezó a cambiar para Doom.", "spider-man", "escondite"),
        L(e_fig("panther_escudo", "BLACK PANTHER", "azul"), "Black Panther lo descubrió. Y junto a Namor, armó un plan para llegar hasta él.", "panther", "plan"),
        L(e_dos("panther_escudo", "namor_vortice", "ENEMIGOS UNIDOS", "azul", chip_col=(90, 170, 255)), "Lo curioso es que Black Panther y Namor eran enemigos jurados. Habían peleado durante años. Pero contra Doom, se unieron.", "enemigos", "unieron"),
        L(e_fig("panther_casco", "EL GUANTELETE", "azul"), "T'Challa usó el Guantelete del Infinito, y mientras tanto, un ejército de zombis llegó desde el Muro para atacar el castillo de Doom.", "guantelete", "zombis"),
        L(e_foto(4, chip_txt="LA BATALLA FINAL", mov=3, sacude=True), "Battleworld entero entró en guerra. Todos contra el dios que los había salvado.", "guerra", "salvado"),
        L(e_fig("molecula_clasico", "EL DESEMPATE", "mistico"), "Y el Hombre Molécula hizo algo que nadie esperaba: le cortó el poder a Doom… para que peleara contra Reed de igual a igual.", "cortó", "igual"),
    ]
    B["cap7"] = [
        L(e_capitulo(7, "REED VS DOOM", ORO, "doom"), "Capítulo siete. Reed contra Doom.", "reed"),
        L(e_dos("reed_legends", "doom_pie3", "FRENTE A FRENTE", "doom", vs=True), "Sin poderes cósmicos, sin trucos. Solo dos genios que se odiaban desde la universidad.", "genios", "universidad"),
        L(e_fig("reed_pie2", "LA VIEJA HERIDA", "azul"), "Recuerda que todo empezó en la universidad: Doom culpó a Reed del accidente que le quemó la cara. Llevaban toda una vida de rivalidad.", "universidad", "rivalidad"),
        L(e_impacto("LA PREGUNTA", ORO, "doom", fig="reed_pie"), "Y en medio de la pelea, Reed le hizo una pregunta: si él hubiera tenido ese poder, ¿lo habría hecho mejor?", "pregunta", "mejor"),
        L(e_fig("doom_trono", "LA CONFESIÓN", "doom"), "Y Doom, el hombre más orgulloso de Marvel, respondió que sí. Admitió que Reed lo habría hecho mejor.", "admitió", "mejor"),
        L(e_impacto("EL PODER\nPARA REED", (90, 170, 255), "azul", fig="reed_estira"), "Con esa confesión, el Hombre Molécula le dio el poder de los Beyonders a Reed.", "poder", "reed"),
        L(e_grupo(["reed_pie", "sue_pie", "franklin_pie"], "LA FAMILIA", "azul", (90, 170, 255)), "Sue y los niños recordaron quién era su verdadera familia. Y Reed, junto a Franklin, empezó a reconstruir el multiverso.", "familia", "reconstruir"),
        L(e_fig("doom_metal", "EL ÚLTIMO REGALO", "doom"), "¿Y Doom? Reed le hizo un último regalo: le curó el rostro. Por primera vez en años, Víctor von Doom volvió a ver su cara sin cicatrices.", "rostro", "cicatrices"),
        L(e_narrador(), "Es uno de los finales más bonitos de Marvel: el villano que lo tuvo todo, y que al final solo recuperó su rostro.", "bonitos", "rostro"),
    ]
    B["despues"] = [
        L(e_capitulo(8, "LO QUE CAMBIÓ", (255, 170, 60), "rojo"), "Capítulo ocho. Lo que cambió después.", "cambió"),
        L(e_comic("2016", "#9", fig="reed_estira", titulo="SECRET WARS"), "Secret Wars se retrasó varios meses. El último número salió en enero de dos mil dieciséis.", "retrasó", "enero"),
        L(e_grupo(["reed_pie", "sue_pie", "franklin_pie"], "4 FANTÁSTICOS DESAPARECIDOS", "azul", (90, 170, 255)), "Y como Reed y su familia se quedaron reconstruyendo el multiverso, los Cuatro Fantásticos desaparecieron de los cómics durante casi tres años.", "desaparecieron", "años"),
        L(e_fig("doom_pie2", "INFAMOUS IRON MAN", "doom"), "¿Y Doom? Con la cara curada, intentó ser bueno. Hasta se puso una armadura de Iron Man, en la serie El Infame Iron Man.", "bueno", "iron"),
        L(e_narrador(), "Doom quiso empezar de nuevo. Pero en Marvel, un villano así nunca deja de ser villano por mucho tiempo.", "nuevo", "villano"),
    ]
    B["cap8"] = [
        L(e_capitulo(9, "RUMBO A DOOMSDAY", VERDE, "doom"), "Capítulo nueve. Rumbo a Doomsday.", "doomsday"),
        L(e_fig("doom_pie4", "ROBERT DOWNEY JR.", "doom"), "Ahora piensa en esto: Marvel eligió a Robert Downey Junior como Doctor Doom para Avengers Doomsday y Avengers Secret Wars.", "downey", "secret"),
        L(e_fig("iron_tony", "DE IRON MAN A DOOM", "doom"), "Lo anunciaron en la Comic-Con de dos mil veinticuatro: el actor que fue Iron Man durante once años, ahora sería el villano más grande de Marvel.", "comic-con", "villano"),
        L(e_universos(("VENGADORES", "4 FANTÁSTICOS", "X-MEN"), ("cap_sincasco", "reed_legends", "wolverine_pie")), "Varios universos juntos, como en los cómics. Exactamente la receta de Secret Wars.", "universos", "secret"),
        L(e_foto(3, chip_txt="¿BATTLEWORLD EN EL CINE?", mov=2), "Muchos fans creen que la saga terminará con Doom creando su propio Battleworld. Pero eso, por ahora, es solo una teoría.", "battleworld", "teoría"),
        L(e_dos("doom_trono", "loki_cetro", "DOS TRONOS", "doom", vs=True), "Y recuerda lo que vimos en el capítulo anterior: Loki sostiene el multiverso desde su trono. ¿Qué pasará cuando Doom lo quiera para él?", "loki", "trono"),
        L(e_impacto("18 DE\nDICIEMBRE", VERDE, "doom", fig="doom_trono2"), "Lo empezaremos a descubrir el dieciocho de diciembre, cuando Avengers Doomsday llegue a los cines.", "dieciocho", "cines"),
    ]
    B["cierre"] = [
        L(e_narrador(), "¿Mi opinión? Secret Wars es la mejor historia de Doctor Doom. Nunca un villano había ganado tanto… para perderlo todo por su orgullo.", "opinión", "orgullo"),
        L(e_dos("doom_magia", "reed_pie", "¿QUIÉN TENÍA RAZÓN?", "doom", vs=True), "Y te pregunto: si tuvieras el poder de Doom, ¿salvarías el multiverso a su manera? Te leo en los comentarios.", "poder", "comentarios"),
        L(e_estrellas_l("¿LA MEJOR SAGA DE DOOM?", 5), "¿Mi nota? Cinco de cinco.", "cinco"),
        L(e_grupo(["beyonder_mundo", "molecula_clasico", "panther_escudo"], "COMICS-STORE.COM.CO", "mistico", ORO), "Y si quieres estas figuras, como el Beyonder, el Hombre Molécula o Black Panther, las encuentras en Comics Store: comics store punto com punto co.", "beyonder", "panther"),
        L(e_continuara_l(), "En el próximo capítulo: Secret Wars, de mil novecientos ochenta y cuatro a dos mil quince. Continuará…", "secret", "continuará"),
        L(e_cta_l(), "Comenta DOOM si quieres el capítulo nueve, suscríbete y activa la campanita. ¡Nos vemos en el próximo video!", "doom"),
    ]
    return B

FOTO_AMB_L = {1: "magia+cosmos", 2: "viento", 3: "cosmos", 4: "tormenta", 5: "cosmos"}
FOTO_CLIMA_L = {1: None, 2: "viento", 3: None, 4: "tormenta", 5: None}
CLAVE_AMB_L = [("thanos", "impacto"), ("beyonder", "magia"), ("bomba", "explosion"), ("strange", "magia"), ("thor", "tormenta")]
CLAVE_CLIMA_L = []

def preparar(esc):
    for fn, txt, _ in esc:
        low = txt.lower(); a = None
        if getattr(fn, "foto", None): a = FOTO_AMB_L.get(fn.foto); fn.clima = FOTO_CLIMA_L.get(fn.foto)
        else:
            if fn.__name__ != "narrador": fn.clima = next((v for k, v in CLAVE_CLIMA_L if k in low), None)
            a = next((v for k, v in CLAVE_AMB_L if k in low), None)
            if not a: a = {"impacto": "magia", "capitulo": "cosmos", "continuara": "cosmos+magia", "estrellas": "magia"}.get(fn.__name__)
        if a: fn.amb = a
    return clima.envolver(esc)

def guion_yt():
    B = bloques(); esc = []
    for k in ("intro", "cap1", "cap2", "cap3", "cap4", "cap5", "cap6", "cap7", "despues", "cap8", "cierre"): esc += B[k]
    esc = preparar(esc)
    re_ = [i for i, e in enumerate(esc) if e[0].__name__ == "narrador" and i > 0]
    return esc, re_

def _short(gancho, tramo):
    gancho[0].amb = "impacto+magia"
    return [gancho] + tramo + [L(e_cta_l(youtube=True), "Comenta DOOM, y mira la historia completa en nuestro canal de YouTube.", "doom", "youtube")]

def guion_short(n):
    esc, _ = guion_yt()
    if n == 1: return _short(L(e_impacto("EL VILLANO QUE\nSE VOLVIÓ DIOS", VERDE, "doom", fig="doom_trono"), "Doctor Doom mató a los dioses del multiverso… y tomó su lugar.", "dioses"),
                             _tramo(esc, "Doctor Doom, Doctor Strange y el Hombre Molécula", "Capítulo tres. Battleworld.") + _tramo(esc, "Con ese poder, Doom rescató", "Cada dominio tenía"))
    if n == 2: return _short(L(e_impacto("LA VIDA\nROBADA", (90, 170, 255), "azul", fig="doom_trono2"), "Doom se convirtió en Dios… y se robó la familia de su enemigo.", "familia"),
                             _tramo(esc, "En su castillo, sobre un trono", "Y todo funcionaba.") + _tramo(esc, "Cuando Doom lo descubrió, mató", "Cíclope, con el poder"))
    if n == 3: return _short(L(e_impacto("LA CONFESIÓN\nDE DOOM", ORO, "doom", fig="doom_magia"), "La única vez que Doctor Doom admitió que Reed era mejor.", "admitió"),
                             _tramo(esc, "Y el Hombre Molécula hizo algo", "Capítulo siete. Reed") + _tramo(esc, "Sin poderes cósmicos, sin trucos", "Capítulo ocho. Lo que"))
    if n == 4: return _short(L(e_impacto("BATTLEWORLD", VERDE, "doom", fig="thor_mjolnir"), "Un planeta hecho con los pedazos de mundos muertos… y vigilado por un ejército de Thors.", "thors"),
                             _tramo(esc, "Con ese poder, Doom rescató", "Piénsalo: el villano") + _tramo(esc, "Muchos fans creen que la saga", "Y recuerda lo que vimos"))

if __name__ == "__main__":
    v = sys.argv[1]; out = sys.argv[2]
    if v == "yt": esc, re_ = guion_yt()
    elif v == "intro": esc, re_ = guion_yt()[0][:8], None
    else: esc, re_ = guion_short(int(v[1])), None
    if os.environ.get("CONTAR"):
        print(v, len(esc), "escenas", sum(len(e[1].split()) for e in esc), "palabras"); sys.exit()
    if os.environ.get("HOJA"):
        tiles = []
        for fn, txt, cl in esc:
            fr = fn(1.8, 4.0).convert("RGB"); tiles.append(fr.resize((fr.width // 5, fr.height // 5)))
        tw, th = tiles[0].size; cols = 8 if tw < th else 6; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (tw * cols, th * rows))
        for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * tw, (i // cols) * th))
        sh.save(out); print("hoja", len(tiles)); sys.exit()
    render(esc, out, regancho_idx=re_, musica="epica", pron=PRON, estilo="neon", colores=COLORES,
           formato="horizontal" if lib.HORIZONTAL else "vertical", y_sub=250)
