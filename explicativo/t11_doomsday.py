"""Comics Store · Serie "Camino a Doomsday" Cap. 10 — Doomsday: todo lo que debes saber antes de verla.
Uso: FORMATO=horizontal python3 t11_doomsday.py yt salida.mp4  |  python3 t11_doomsday.py s1..s4 salida.mp4
Imágenes en IMG_DIR: 01 sala de cine verde, 02 Nueva York destruida, 03 castillo de Latveria, 04 calendario 18, 05 tres universos chocando."""
import os, sys
os.environ.setdefault("SEMILLA", "doomsday")
os.environ.setdefault("VOZ_MODO", "clonada"); os.environ.setdefault("VOZ_ACENTO", "es-419"); os.environ.setdefault("VOZ_BLEND", "0.42,0.56,0.6,0.50")  # voz B
os.environ.setdefault("IMG_DIR", "/home/claude/dday/img")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import clima
from t03_asi_nacio_doom import *
from t03_asi_nacio_doom import _tramo, _lista, L
from t01_strange_doom import e_comic
from t05_incursiones import e_revela
from motor import render

PRON = {w.lower(): ("en", w) for w in ["Jonathan", "Hickman", "Esad", "Ribic", "Beyonder", "Beyonders", "Owen", "Reece", "Reed", "Richards",
        "Sue", "Franklin", "Valeria", "Strange", "Thor", "Thors", "Thanos", "Namor", "Shooter", "Mattel", "Battleworld", "Russo", "Doomsday",
        "Secret", "Wars", "Victor", "Von", "Doom", "Marvel", "God", "Emperor", "Black", "Panther", "Robert", "Downey", "Jr.", "Infamous", "Iron", "Miles", "Morales", "Ultimate", "Comic-Con", "Peter", "Parker", "Spider-Man", "Cyclops", "Molecule", "Man", "Mike", "Zeck", "Bob", "Layton", "Kenner", "Galactus", "Venom", "Spider-Woman", "Ultron", "Octopus", "Hulk", "Raimi", "Tobey", "Maguire", "Tom", "Hardy", "Sony", "Cosmic", "Champions", "Shooter", "Justice", "League", "DC", "Eddie", "Brock", "Julia", "Carpenter", "Titania", "Volcana", "She-Hulk", "Denver", "Miles", "Morales", "Spider-Man", "Chris", "Evans", "Hemsworth", "Anthony", "Mackie", "Sebastian", "Stan", "Pedro", "Pascal", "Vanessa", "Kirby", "Florence", "Pugh", "Paul", "Rudd", "Simu", "Liu", "Letitia", "Wright", "Steve", "Rogers", "Peggy", "Carter", "Sam", "Wilson", "Bucky", "Yelena", "Shuri", "Shang-Chi", "Kate", "Bishop", "Thunderbolts", "Endgame", "McFeely", "Stephen", "Intuit", "Dome", "Mjolnir", "Kang", "Dynasty", "Loki", "Hiddleston", "McKellen", "Xavier", "Patrick", "Stewart", "Wakanda", "Rabum", "Alal", "Talokan", "Comic-Con", "Illuminati", "Oppenheimer", "Oscar", "Deadpool", "Wolverine", "Gambito", "Ian", "James", "Marsden", "Rebecca", "Romijn", "Alan", "Cumming", "Kelsey", "Grammer", "Channing", "Tatum", "Franklin", "Joseph", "Quinn", "Ebon", "Moss-Bachrach", "Dune", "Johnny", "Ben", "Storm"]}
PRON.update({"ribić": ("en", "Ribich"), "t'challa": ("en", "T'Challa")})
VER = VERDE
COLORES = (VERDE, ORO)
def e_estrellas_l(titulo, nota=5):
    def f(t, d):
        c = cosmos(t, "doom"); figura(c, "doom_pie4", P(W / 2, W * .82), PISO, P(560, 560), t, "der", alpha=P(.35, 1), reflejo=False)
        texto(c, titulo, P(W / 2, W * .4), P(620, 300), P(64, 64), (255, 255, 255), glow_col=VER)
        estrellas(c, t, nota, P(W / 2, W * .4), P(900, 520)); texto(c, f"{nota} / 5", P(W / 2, W * .4), P(1120, 700), P(90, 84), ORO, alpha=eo(pr(t, 1.5, .3)), glow_col=ORO)
        return zoom(c, t, d, 1.0, 1.05)
    return S("estrellas", f)

def e_continuara_l():
    def f(t, d):
        c = cosmos(t, "doom", velocidad=.5); figura(c, "doom_trono", W / 2, PISO, FH * .9, t, "pop", alpha=.6)
        c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
        texto(c, "CONTINUARÁ…", W / 2, P(860, 470), P(130, 140), (255, 255, 255), alpha=eo(pr(t, .5, .6)), glow_col=VERDE, stroke=8)
        chip(c, "PARTE 2 · DESPUÉS DEL ESTRENO", W / 2, P(1100, 650), ORO, P(40, 40), eo(pr(t, 1.2, .4)))
        return c
    return S("continuara", f)

def e_cta_l(youtube=False):
    def f(t, d):
        c = cosmos(t, "doom")
        figura(c, "cap_sincasco", P(W / 2, W * .24), P(1180, 880), P(760, 700), t, "pop", reflejo=False)
        caja_comentario(c, t, "DOOMSDAY", x=P(W / 2, W * .68), y=P(1320, 400), col=VER)
        if youtube: chip(c, "HISTORIA COMPLETA EN YOUTUBE", W / 2, P(1560, 900), ROJO, P(40, 38), eo(pr(t, 1.6, .3)), (40, 6, 10))
        barra_suscribir(c, t, x=P(W / 2, W * .68), y=P(1740, 600), inicio=2.0 if youtube else 1.4)
        return c
    return S("cta", f)

def bloques():
    B = {}
    B["intro"] = [
        L(e_narrador(), INTRO_GAMER[0], *INTRO_GAMER[1]),
        L(e_foto(1, chip_txt="18 DE DICIEMBRE", mov=1), "El dieciocho de diciembre llega la película más grande de Marvel desde Endgame. Y esto es todo lo que tienes que saber antes de entrar al cine.", "dieciocho", "cine"),
        L(e_impacto("AVENGERS:\nDOOMSDAY", VERDE, "doom", fig="doom_pie4"), "Avengers Doomsday.", "doomsday"),
        L(e_grupo(["cap_sincasco", "doom_pie3", "reed_legends", "ciclope_pie"], "CAMINO A DOOMSDAY · CAP. 10", "doom", VERDE), "Bienvenido al capítulo diez, el final de Camino a Doomsday.", "diez", "final"),
        L(e_dos("sam_abierto", "shuri_pie", "FIGURAS DE COMICS STORE", "azul", chip_col=ORO), "Y como siempre, todas las figuras que vas a ver son de nuestra tienda, Comics Store.", "figuras", "store"),
        L(e_narrador(), "Quédate hasta el final, porque te hago un repaso de toda la serie en dos minutos, para que llegues al cine sabiéndolo todo.", "repaso", "todo"),
    ]
    B["cap1"] = [
        L(e_capitulo(1, "EL CAMINO", ORO, "doom"), "Capítulo uno. El camino.", "camino"),
        L(e_fig("iron_tony", "ENDGAME · 2019", "rojo"), "Todo empezó a cambiar en Endgame, en dos mil diecinueve. Tony Stark se sacrificó, y se cerró la gran saga del Infinito.", "endgame", "sacrificó"),
        L(e_impacto("7 AÑOS\nSIN AVENGERS", ROJO, "rojo", fig="cap_saludo"), "Desde Endgame han pasado siete años sin una película de los Vengadores. La espera más larga de toda la saga.", "siete", "espera"),
        L(e_foto(5, chip_txt="EL MULTIVERSO", mov=2), "Después llegó la saga del multiverso: Loki, Doctor Strange, Spider-Man sin camino a casa… y muchas realidades abriéndose.", "multiverso", "realidades"),
        L(e_fig("kang_ht", "EL PLAN ORIGINAL", "mistico"), "El villano que iba a cerrar todo era Kang. La película incluso se llamaba La Dinastía de Kang.", "kang", "dinastía"),
        L(e_impacto("CAMBIO\nDE PLANES", VERDE, "doom", fig="doom_magia"), "Pero en julio de dos mil veinticuatro, Marvel cambió todo: la película se llamaría Doomsday, y el villano sería Doctor Doom.", "julio", "doom"),
        L(e_fig("doom_pie4", "COMIC-CON 2024", "doom"), "Y la sorpresa fue enorme: en la Comic-Con, Robert Downey Junior se quitó la máscara de Doom frente a todo el público.", "comic-con", "máscara"),
        L(e_narrador(), "Ese momento lo cambió todo. El hombre que empezó el universo de Marvel… ahora venía a destruirlo.", "empezó", "destruirlo"),
    ]
    B["cap2"] = [
        L(e_capitulo(2, "DOWNEY ES DOOM", VERDE, "doom"), "Capítulo dos. Downey es Doom.", "doom"),
        L(e_dos("iron_mk42", "doom_pie3", "DE IRON MAN A DOOM", "doom", chip_col=VERDE), "Robert Downey Junior fue Iron Man en diez películas. Ahora vuelve, pero como el villano más grande de Marvel.", "diez", "villano"),
        L(e_impacto("GANADOR\nDEL OSCAR", ORO, "doom", fig="doom_pie3"), "Y llega en su mejor momento: en dos mil veinticuatro ganó el Oscar como mejor actor de reparto por Oppenheimer.", "oscar", "oppenheimer"),
        L(e_fig("doom_metal", "NO ES TONY STARK", "doom"), "Y ojo: no es Tony Stark con otra armadura. Es Víctor von Doom, un personaje completamente distinto.", "tony", "distinto"),
        L(e_foto(3, chip_txt="LATVERIA", mov=1), "El rey de Latveria, genio y hechicero, que ya conoces por el capítulo dos de esta serie.", "latveria", "hechicero"),
        L(e_grupo(["doom_libro", "doom_magia", "doom_trono"], "LOS RUSSO", "doom", VERDE), "La dirigen los hermanos Russo, los mismos de Infinity War y Endgame, con guion de Stephen McFeely.", "russo", "mcfeely"),
        L(e_impacto("MÁS DE 25\nACTORES", ORO, "doom"), "Y el elenco es gigante: en la presentación de marzo de dos mil veinticinco, Marvel anunció veintisiete actores de una sola vez.", "veintisiete", "actores"),
    ]
    B["cap3"] = [
        L(e_capitulo(3, "TRES UNIVERSOS", (90, 170, 255), "azul"), "Capítulo tres. Tres universos.", "universos"),
        L(e_foto(5, chip_txt="TRES UNIVERSOS CHOCAN", mov=1, sacude=True), "La gran idea de Doomsday: tres universos distintos chocan en una sola historia.", "tres", "chocan"),
        L(e_grupo(["cap_sincasco", "thor_mjolnir", "sam_escudo"], "LOS VENGADORES", "azul", (90, 170, 255)), "El primero, los Vengadores del universo que conocemos.", "vengadores"),
        L(e_grupo(["reed_legends", "sue_mcu", "antorcha_mcu", "cosa_mcu"], "LOS 4 FANTÁSTICOS", "azul", (90, 170, 255)), "El segundo, los Cuatro Fantásticos de su propio universo retro, con Pedro Pascal y Vanessa Kirby.", "fantásticos", "pascal"),
        L(e_fig("reed_legends", "PRIMEROS PASOS · 2025", "azul"), "Los conocimos en Los Cuatro Fantásticos: Primeros Pasos, de julio de dos mil veinticinco, en un mundo retro futurista inspirado en los años sesenta.", "primeros", "sesenta"),
        L(e_grupo(["sue_mcu", "antorcha_mcu", "cosa_mcu"], "LA FAMILIA", "azul", (90, 170, 255)), "Vanessa Kirby es Sue Storm, Joseph Quinn es Johnny, la Antorcha Humana, y Ebon Moss-Bachrach es Ben, la Cosa.", "kirby", "cosa"),
        L(e_fig("franklin_pie", "LA ESCENA POST CRÉDITOS", "azul"), "Y en su escena post créditos apareció Doom junto al pequeño Franklin, el hijo de Reed y Sue. Si viste el capítulo cinco, ya sabes por qué eso da miedo.", "franklin", "miedo"),
        L(e_grupo(["xavier_silla", "magneto_mckellen", "ciclope_pie", "gambit_pie"], "LOS X-MEN", "mistico", ORO), "Y el tercero, los X-Men del cine de Fox, que vuelven después de años.", "x-men", "vuelven"),
        L(_lista(["PATRICK STEWART", "IAN McKELLEN", "JAMES MARSDEN", "REBECCA ROMIJN", "ALAN CUMMING", "KELSEY GRAMMER", "CHANNING TATUM"], "xavier_silla", ORO, "mistico"), "Patrick Stewart, Ian McKellen, James Marsden, Rebecca Romijn, Alan Cumming, Kelsey Grammer y Channing Tatum como Gambito.", "stewart", "tatum"),
        L(e_narrador(), "Si viste los capítulos cuatro y ocho, ya sabes lo que pasa cuando los universos chocan: incursiones. Y eso es lo que Doom quiere controlar.", "incursiones", "controlar"),
        L(e_foto(3, chip_txt="EL PLAN DE DOOM", mov=2), "Y por eso Doom no viene a destruir un mundo. Viene a decidir cuál de todos los mundos merece seguir existiendo.", "decidir", "existiendo"),
    ]
    B["cap4"] = [
        L(e_capitulo(4, "EL ELENCO", ORO, "azul"), "Capítulo cuatro. El elenco por equipos.", "elenco"),
        L(e_fig("thor_mjolnir", "THOR", "azul"), "Chris Hemsworth vuelve como Thor, el último de los Vengadores originales en pie.", "hemsworth", "thor"),
        L(e_fig("thor_cerca", "15 AÑOS COMO THOR", "azul"), "Hemsworth lleva quince años con el martillo, desde Thor, de dos mil once. Y en esta película podría tener su gran despedida.", "quince", "despedida"),
        L(e_fig("sam_alas", "SAM WILSON", "azul"), "Anthony Mackie es Sam Wilson, el nuevo Capitán América, con sus alas y el escudo.", "mackie", "escudo"),
        L(e_dos("bucky_pie", "yelena_pie", "LOS THUNDERBOLTS", "rojo", chip_col=ROJO), "Sebastian Stan vuelve como Bucky, y Florence Pugh como Yelena, con el equipo de los Thunderbolts.", "bucky", "thunderbolts"),
        L(e_fig("yelena_pie", "YELENA", "rojo"), "Yelena es la hermana de Black Widow, y hoy es la líder de los Thunderbolts.", "hermana", "líder"),
        L(e_fig("bucky_pistola", "LOS NUEVOS VENGADORES", "rojo"), "Al final de Thunderbolts, en dos mil veinticinco, el mundo los empezó a llamar los Nuevos Vengadores. Y así llegan a Doomsday.", "thunderbolts", "nuevos"),
        L(e_fig("antman_agacha", "ANT-MAN", "rojo"), "Paul Rudd vuelve como Ant-Man, el que nos llevó al reino cuántico.", "rudd", "cuántico"),
        L(e_fig("antman_fuerte", "LA IDEA DEL VIAJE EN EL TIEMPO", "rojo"), "Y no olvides que fue Scott Lang quien tuvo la idea de viajar en el tiempo en Endgame. Sin él, los Vengadores nunca habrían ganado.", "scott", "ganado"),
        L(e_fig("shangchi_anillos", "SHANG-CHI", "rojo"), "Simu Liu regresa como Shang-Chi, con los diez anillos.", "liu", "anillos"),
        L(e_fig("gambit_pie", "GAMBITO", "mistico"), "Y Channing Tatum vuelve como Gambito, después de su aparición en Deadpool y Wolverine.", "tatum", "deadpool"),
        L(e_dos("shuri_pie", "namor_tridente", "WAKANDA Y TALOKAN", "azul", chip_col=(200, 140, 255)), "Letitia Wright es Shuri, la nueva Black Panther. Y también vuelve Namor, el rey de Talokan.", "shuri", "namor"),
        L(e_fig("shuri_agacha", "LA NUEVA PANTERA", "mistico"), "Shuri tomó el manto de Black Panther en Wakanda por siempre, de dos mil veintidós, después de la muerte de su hermano.", "manto", "hermano"),
        L(e_fig("loki_avengers_pie", "LOKI", "doom"), "Y Tom Hiddleston vuelve como Loki, el dios que sostiene el multiverso, como vimos en el capítulo siete.", "loki", "siete"),
        L(e_grupo(["sam_escudo", "bucky_pelea", "shuri_agacha", "shangchi_baston"], "LOS NUEVOS VENGADORES", "azul", ORO), "Es una mezcla de los héroes clásicos con la nueva generación que Marvel lleva años construyendo.", "clásicos", "generación"),
    ]
    B["cap5"] = [
        L(e_capitulo(5, "STEVE ROGERS REGRESA", (90, 170, 255), "azul"), "Capítulo cinco. Steve Rogers regresa.", "steve"),
        L(e_fig("cap_sincasco", "CHRIS EVANS", "azul"), "La sorpresa más grande: Chris Evans vuelve como Steve Rogers. Marvel lo reveló en el primer adelanto, en diciembre de dos mil veinticinco.", "evans", "adelanto"),
        L(e_dos("cap_sincasco", "thor_cerca", "LOS DOS ADELANTOS", "azul", chip_col=ORO), "Ese primer adelanto salió el veintitrés de diciembre, y una semana después, el treinta, llegó otro dedicado a Thor.", "veintitrés", "thor"),
        L(e_fig("antorcha_mcu", "EL DATO LOCO", "rojo"), "Dato loco: Chris Evans también fue Johnny Storm, la Antorcha Humana, en las películas de los dos mil, y volvió a ese papel en Deadpool y Wolverine. Ahora regresa como Steve.", "evans", "antorcha"),
        L(e_dos("cap_saludo", "sam_escudo", "EL ESCUDO", "azul", chip_col=(90, 170, 255)), "Recuerda que en Endgame, un Steve ya anciano le entregó el escudo a Sam. Ahora los dos Capitanes América estarán en la misma película.", "anciano", "capitanes"),
        L(e_fig("cap_saludo", "UNA VIDA TRANQUILA", "azul"), "En el último tráiler se ve que Steve vivía tranquilo con Peggy Carter y su hijo adolescente, lejos de todo.", "peggy", "hijo"),
        L(e_dos("reed_legends", "cap_sincasco", "REED LO BUSCA", "azul", chip_col=(90, 170, 255)), "Hasta que Reed Richards lo encuentra, y lo convence de volver a pelear.", "reed", "pelear"),
        L(e_impacto("STEVE CON\nMJOLNIR", ORO, "azul", fig="thor_mjolnir"), "Y el tráiler de julio terminó con una imagen épica: Steve Rogers levantando el martillo de Thor, junto a Thor.", "martillo", "thor"),
        L(e_narrador(), "Steve y Thor, juntos otra vez. Si eso no te emocionó, no sé qué lo hará.", "juntos", "emocionó"),
    ]
    B["cap6"] = [
        L(e_capitulo(6, "LOS TRÁILERS", ROJO, "rojo"), "Capítulo seis. Lo que muestran los tráilers.", "tráilers"),
        L(e_foto(1, chip_txt="EL PRIMER TRÁILER", mov=2), "El primer tráiler completo salió el veinte de julio de dos mil veintiséis, unos días antes de la Comic-Con.", "veinte", "julio"),
        L(e_fig("doom_pie4", "LA VOZ DE DOOM", "doom"), "Ahí escuchamos por primera vez la voz de Downey como Doom. Fría, calmada… y aterradora.", "voz", "aterradora"),
        L(e_dos("magneto_mckellen", "xavier_silla", "LA ESCUELA ABANDONADA", "mistico", chip_col=ORO), "En otro avance, Magneto habla de la muerte en la escuela de Xavier, que aparece abandonada.", "magneto", "abandonada"),
        L(e_fig("ciclope_pie", "CÍCLOPE REÚNE A LOS X-MEN", "rojo"), "Y en el tráiler final, Cíclope reúne de nuevo a los X-Men para la batalla.", "cíclope", "batalla"),
        L(e_fig("ciclope_pie", "3 MINUTOS Y MEDIO", "rojo"), "Ese tráiler final dura casi tres minutos y medio. El más largo de toda la campaña.", "tres", "largo"),
        L(e_impacto("KATE\nBISHOP", (160, 90, 255), "mistico"), "Y también aparece Kate Bishop, representando a la nueva generación de jóvenes Vengadores.", "kate", "generación"),
        L(e_grupo(["cap_sincasco", "thor_mjolnir", "doom_pie4"], "LOS PÓSTERS", "doom", ORO), "En noviembre, Marvel publicó once pósters de personajes en parejas, y uno solo para Doom.", "once", "doom"),
        L(e_impacto("CASI 3\nHORAS", ORO, "rojo"), "Marvel no ha confirmado la duración oficial, pero se habla de una película de casi tres horas.", "duración", "tres"),
    ]
    B["cap7"] = [
        L(e_capitulo(7, "LAS TEORÍAS", (255, 90, 200), "mistico"), "Capítulo siete. Las teorías.", "teorías"),
        L(e_narrador(), "Ojo: todo lo que viene ahora son teorías de los fans. Nada de esto está confirmado.", "teorías", "confirmado"),
        L(e_foto(5, chip_txt="TEORÍA 1 · INCURSIONES", mov=3), "Teoría uno: las incursiones. Los universos chocan, y Doom se presenta como el único capaz de salvar algo.", "incursiones", "salvar"),
        L(e_dos("strange_magia", "reed_pie", "¿UNOS NUEVOS ILLUMINATI?", "mistico", chip_col=ORO), "Incluso podríamos ver a los héroes más inteligentes de cada universo reunidos, como los Illuminati del capítulo tres, buscando una salida.", "illuminati", "salida"),
        L(e_revela("doom_magia", "TEORÍA 2", "RABUM ALAL", VERDE), "Teoría dos: Doom como Rabum Alal, el misterioso ser detrás de la destrucción de mundos, como en los cómics de Hickman.", "rabum", "hickman"),
        L(e_foto(2, chip_txt="TEORÍA 3 · BATTLEWORLD", mov=4), "Teoría tres: la película termina con Doom ganando… y en Secret Wars veremos su Battleworld.", "battleworld", "secret"),
        L(e_dos("loki_cetro", "doom_trono", "TEORÍA 4 · EL TRONO", "doom", vs=True), "Y teoría cuatro: Doom va por el trono de Loki al final del tiempo, porque quien lo controle, controla el multiverso.", "trono", "multiverso"),
        L(e_dos("franklin_pie", "doom_magia", "TEORÍA 5 · FRANKLIN", "azul", vs=True), "Y una teoría extra: Doom quiere a Franklin, el niño que puede crear universos, para rehacer la realidad a su gusto.", "franklin", "realidad"),
    ]
    B["cap8"] = [
        L(e_capitulo(8, "DOOMSDAY Y SECRET WARS", VERDE, "doom"), "Capítulo ocho. Doomsday y Secret Wars.", "secret"),
        L(e_foto(4, chip_txt="LAS FECHAS", mov=1), "Doomsday se estrena en Estados Unidos el dieciocho de diciembre, después de una premiere el catorce en el Intuit Dome de Los Ángeles.", "dieciocho", "premiere"),
        L(e_impacto("SECRET WARS\n17 DIC 2027", ROJO, "rojo", fig="beyonder_brazos"), "Y la segunda parte, Avengers Secret Wars, llega el diecisiete de diciembre de dos mil veintisiete.", "secret", "veintisiete"),
        L(e_foto(1, chip_txt="DUELO EN TAQUILLA", mov=3), "Y ojo con este dato: Doomsday se estrena el mismo día que Dune, Parte Tres. Va a ser un duelo enorme en la taquilla.", "dune", "taquilla"),
        L(e_narrador(), "O sea: Doomsday no es el final. Es la primera mitad de la historia más grande que ha hecho Marvel.", "mitad", "grande"),
        L(e_fig("doom_trono2", "PARTE 2 EN ESTE CANAL", "doom"), "Y aquí en Comics Store, después del estreno, hacemos la segunda parte: así termina Doom en Doomsday, con todo lo que pasó en la película.", "segunda", "película"),
    ]
    B["cap9"] = [
        L(e_capitulo(9, "REPASO DE LA SERIE", ORO, "doom"), "Capítulo nueve. El repaso de toda la serie.", "repaso"),
        L(e_fig("iron_tony", "CAP. 1 Y 2", "rojo"), "En los capítulos uno y dos vimos todo lo que pasó antes de Doomsday, y la vida completa de Doctor Doom.", "uno", "doom"),
        L(e_fig("doom_libro", "EL ORIGEN DE DOOM", "doom"), "Desde un niño romaní en Latveria, hasta el genio que perdió su rostro y se convirtió en rey.", "latveria", "rey"),
        L(e_grupo(["strange_magia", "reed_pie", "xavier_silla"], "CAP. 3 Y 4", "mistico", ORO), "En el tres y el cuatro, los Illuminati y las incursiones: mundos chocando y héroes tomando decisiones imposibles.", "illuminati", "incursiones"),
        L(e_grupo(["reed_legends", "sue_mcu", "wolverine_pie"], "CAP. 5 Y 6", "azul", ORO), "En el cinco y el seis, la historia de los Cuatro Fantásticos y de los X-Men.", "fantásticos", "x-men"),
        L(e_grupo(["loki_cetro", "doom_trono", "beyonder_pose"], "CAP. 7, 8 Y 9", "doom", VERDE), "Y en el siete, ocho y nueve: Loki, God Emperor Doom y Secret Wars.", "loki", "secret"),
        L(e_impacto("ESTÁS\nLISTO", VERDE, "doom", fig="doom_pie4"), "Si viste toda la serie, ya sabes más de Doomsday que el noventa por ciento de la gente que va a ir al cine.", "serie", "cine"),
        L(e_narrador(), "Gracias por acompañarme en estos diez capítulos. Esta serie la hicimos para que llegues al cine con todo el contexto.", "gracias", "contexto"),
    ]
    B["cierre"] = [
        L(e_narrador(), "¿Mi opinión? Doomsday puede ser el evento de cine más grande desde Endgame. Y Downey como Doom puede ser el mejor villano de Marvel desde Thanos.", "evento", "thanos"),
        L(e_foto(1, chip_txt="UN CONSEJO", mov=4), "Un consejo: cuando vayas al cine, no te levantes al final. En Marvel, las escenas post créditos siempre cuentan.", "consejo", "post"),
        L(e_dos("cap_sincasco", "doom_pie3", "¿QUIÉN GANA?", "doom", vs=True), "Y te pregunto: ¿quién gana en Doomsday, los héroes o Doom? Déjalo en los comentarios y lo revisamos después del estreno.", "gana", "comentarios"),
        L(e_estrellas_l("¿LA MÁS ESPERADA?", 5), "¿Mi nivel de emoción? Cinco de cinco.", "cinco"),
        L(e_grupo(["sam_abierto", "bucky_pistola", "antman_pie", "shangchi_pie"], "COMICS-STORE.COM.CO", "azul", ORO), "Y si quieres estas figuras, como Sam Wilson, Bucky, Ant-Man o Shang-Chi, las encuentras en Comics Store: comics store punto com punto co.", "sam", "shang-chi"),
        L(e_continuara_l(), "Y después del estreno viene la parte dos: así termina Doom en Doomsday. Continuará…", "parte", "continuará"),
        L(e_cta_l(), "Comenta DOOMSDAY si vas a ir al cine, suscríbete y activa la campanita. ¡Nos vemos después del estreno!", "doomsday"),
    ]
    return B

FOTO_AMB_L = {1: None, 2: "fuego+viento", 3: "tormenta", 4: None, 5: "explosion+cosmos"}
FOTO_CLIMA_L = {1: None, 2: "fuego", 3: "tormenta", 4: None, 5: "explosion"}
CLAVE_AMB_L = [("thor", "tormenta"), ("doom", "magia"), ("incursi", "explosion+cosmos"), ("loki", "magia")]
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
    for k in ("intro", "cap1", "cap2", "cap3", "cap4", "cap5", "cap6", "cap7", "cap8", "cap9", "cierre"): esc += B[k]
    esc = preparar(esc)
    re_ = [i for i, e in enumerate(esc) if e[0].__name__ == "narrador" and i > 0]
    return esc, re_

def _short(gancho, tramo):
    gancho[0].amb = "impacto+magia"
    return [gancho] + tramo + [L(e_cta_l(youtube=True), "Comenta DOOMSDAY, y mira la historia completa en nuestro canal de YouTube.", "doomsday", "youtube")]

def guion_short(n):
    esc, _ = guion_yt()
    if n == 1: return _short(L(e_impacto("STEVE ROGERS\nREGRESA", (90, 170, 255), "azul", fig="cap_sincasco"), "Chris Evans vuelve como Steve Rogers en Avengers Doomsday.", "evans"),
                             _tramo(esc, "La sorpresa más grande: Chris Evans", "Capítulo seis. Lo que") + _tramo(esc, "El primer tráiler completo salió", "En otro avance"))
    if n == 2: return _short(L(e_impacto("EL ELENCO DE\nDOOMSDAY", ORO, "azul", fig="sam_abierto"), "Estos son los héroes de Avengers Doomsday.", "héroes"),
                             _tramo(esc, "Chris Hemsworth vuelve como Thor", "Capítulo cinco. Steve"))
    if n == 3: return _short(L(e_impacto("4 TEORÍAS DE\nDOOMSDAY", (255, 90, 200), "mistico", fig="doom_magia"), "Cuatro teorías de lo que puede pasar en Avengers Doomsday.", "teorías"),
                             _tramo(esc, "Ojo: todo lo que viene ahora", "Capítulo ocho. Doomsday") + _tramo(esc, "Y en su escena post créditos apareció Doom", "Y el tercero, los X-Men"))
    if n == 4: return _short(L(e_impacto("DE IRON MAN\nA DOOM", VERDE, "doom", fig="doom_pie4"), "El actor que empezó Marvel… ahora viene a destruirlo.", "destruirlo"),
                             _tramo(esc, "Pero en julio de dos mil veinticuatro", "Capítulo dos. Downey") + _tramo(esc, "Robert Downey Junior fue Iron Man", "Y el elenco es gigante") + _tramo(esc, "Doomsday se estrena en Estados Unidos", "Capítulo nueve. El repaso"))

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
