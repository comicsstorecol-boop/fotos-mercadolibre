"""Comics Store · Serie "Camino a Doomsday" Cap. 9 — Secret Wars: de 1984 a 2015.
Uso: FORMATO=horizontal python3 t10_secret_wars.py yt salida.mp4  |  python3 t10_secret_wars.py s1..s4 salida.mp4
Imágenes en IMG_DIR: 01 juguetería años 80 (desenfocada), 02 planeta alienígena, 03 mano cósmica, 04 montaña cayendo, 05 máquina con líquido negro."""
import os, sys
os.environ.setdefault("SEMILLA", "secretwars")
os.environ.setdefault("VOZ_MODO", "clonada"); os.environ.setdefault("VOZ_ACENTO", "es-419"); os.environ.setdefault("VOZ_BLEND", "0.42,0.56,0.6,0.50")  # voz B
os.environ.setdefault("IMG_DIR", "/home/claude/sw/img")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import clima
from t03_asi_nacio_doom import *
from t03_asi_nacio_doom import _tramo, _lista, L
from t01_strange_doom import e_comic
from t05_incursiones import e_revela
from motor import render

PRON = {w.lower(): ("en", w) for w in ["Jonathan", "Hickman", "Esad", "Ribic", "Beyonder", "Beyonders", "Owen", "Reece", "Reed", "Richards",
        "Sue", "Franklin", "Valeria", "Strange", "Thor", "Thors", "Thanos", "Namor", "Shooter", "Mattel", "Battleworld", "Russo", "Doomsday",
        "Secret", "Wars", "Victor", "Von", "Doom", "Marvel", "God", "Emperor", "Black", "Panther", "Robert", "Downey", "Jr.", "Infamous", "Iron", "Miles", "Morales", "Ultimate", "Comic-Con", "Peter", "Parker", "Spider-Man", "Cyclops", "Molecule", "Man", "Mike", "Zeck", "Bob", "Layton", "Kenner", "Galactus", "Venom", "Spider-Woman", "Ultron", "Octopus", "Hulk", "Raimi", "Tobey", "Maguire", "Tom", "Hardy", "Sony", "Cosmic", "Champions", "Shooter", "Justice", "League", "DC", "Eddie", "Brock", "Julia", "Carpenter", "Titania", "Volcana", "She-Hulk", "Denver", "Miles", "Morales", "Spider-Man"]}
PRON.update({"ribić": ("en", "Ribich"), "t'challa": ("en", "T'Challa")})
VER = VERDE
COLORES = (VERDE, ORO)
def e_estrellas_l(titulo, nota=5):
    def f(t, d):
        c = cosmos(t, "doom"); figura(c, "beyonder_brazos", P(W / 2, W * .82), PISO, P(560, 560), t, "der", alpha=P(.35, 1), reflejo=False)
        texto(c, titulo, P(W / 2, W * .4), P(620, 300), P(64, 64), (255, 255, 255), glow_col=VER)
        estrellas(c, t, nota, P(W / 2, W * .4), P(900, 520)); texto(c, f"{nota} / 5", P(W / 2, W * .4), P(1120, 700), P(90, 84), ORO, alpha=eo(pr(t, 1.5, .3)), glow_col=ORO)
        return zoom(c, t, d, 1.0, 1.05)
    return S("estrellas", f)

def e_continuara_l():
    def f(t, d):
        c = cosmos(t, "doom", velocidad=.5); figura(c, "doom_pie4", W / 2, PISO, FH * .9, t, "pop", alpha=.6)
        c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
        texto(c, "CONTINUARÁ…", W / 2, P(860, 470), P(130, 140), (255, 255, 255), alpha=eo(pr(t, .5, .6)), glow_col=VERDE, stroke=8)
        chip(c, "CAP. 10 · DOOMSDAY", W / 2, P(1100, 650), ORO, P(40, 40), eo(pr(t, 1.2, .4)))
        return c
    return S("continuara", f)

def e_cta_l(youtube=False):
    def f(t, d):
        c = cosmos(t, "doom")
        figura(c, "spidey_negro_pie", P(W / 2, W * .24), P(1180, 880), P(760, 700), t, "pop", reflejo=False)
        caja_comentario(c, t, "SECRET WARS", x=P(W / 2, W * .68), y=P(1320, 400), col=VER)
        if youtube: chip(c, "HISTORIA COMPLETA EN YOUTUBE", W / 2, P(1560, 900), ROJO, P(40, 38), eo(pr(t, 1.6, .3)), (40, 6, 10))
        barra_suscribir(c, t, x=P(W / 2, W * .68), y=P(1740, 600), inicio=2.0 if youtube else 1.4)
        return c
    return S("cta", f)

def bloques():
    B = {}
    B["intro"] = [
        L(e_narrador(), INTRO_GAMER[0], *INTRO_GAMER[1]),
        L(e_foto(1, chip_txt="1984", mov=1), "La guerra más famosa de Marvel… nació para vender juguetes.", "guerra", "juguetes"),
        L(e_impacto("SECRET\nWARS", ROJO, "rojo", fig="beyonder_brazos"), "Esta es Secret Wars.", "secret"),
        L(e_grupo(["spidey_salto", "doom_pie3", "ultron_clasico", "ock_clasico"], "CAMINO A DOOMSDAY · CAP. 9", "rojo", ORO), "Bienvenido al capítulo nueve de Camino a Doomsday: Secret Wars, de mil novecientos ochenta y cuatro a dos mil quince.", "nueve", "secret"),
        L(e_dos("spidey_negro_pie", "ultron_aou", "FIGURAS DE COMICS STORE", "mistico", chip_col=ORO), "Y como siempre, todas las figuras que vas a ver son de nuestra tienda, Comics Store.", "figuras", "store"),
        L(e_narrador(), "Quédate hasta el final, porque te cuento por qué la próxima película de los Vengadores se llamará igual que este cómic.", "final", "película"),
    ]
    B["cap1"] = [
        L(e_capitulo(1, "LA GUERRA DE LOS JUGUETES", ORO, "rojo"), "Capítulo uno. La guerra de los juguetes.", "juguetes"),
        L(e_foto(1, chip_txt="LOS AÑOS 80", mov=2), "A principios de los ochenta, las jugueteras peleaban por los superhéroes. La compañía Kenner consiguió a los héroes de DC.", "jugueteras", "kenner"),
        L(e_foto(1, chip_txt="KENNER VS MATTEL", mov=4), "Y Kenner ya era la gigante de las figuras, porque también tenía las de Star Wars. Si Mattel no hacía algo grande, se quedaba atrás.", "kenner", "atrás"),
        L(e_fig("spidey_salto", "MATTEL QUERÍA SUPERHÉROES", "rojo"), "Mattel no quería quedarse por fuera. Así que fue a Marvel y le pidió una historia gigante para lanzar su propia línea de figuras.", "mattel", "figuras"),
        L(e_fig("beyonder_pose", "LA GRAN IDEA", "mistico"), "El editor en jefe de Marvel, Jim Shooter, tuvo la idea: llevar a los héroes y villanos más famosos a otro planeta… a pelear.", "shooter", "pelear"),
        L(e_impacto("¿SECRET\nWARS?", ROJO, "rojo"), "¿Y el nombre? Primero se iba a llamar Cosmic Champions. Pero a Mattel le dijeron que a los niños les encantaban las palabras secreto y guerras. Y así quedó.", "secreto", "guerras"),
        L(e_comic("1984", "#1", fig="spidey_salto", titulo="SECRET WARS"), "Secret Wars salió en mayo de mil novecientos ochenta y cuatro: doce números escritos por Jim Shooter y dibujados por Mike Zeck y Bob Layton.", "doce", "zeck"),
        L(e_foto(1, chip_txt="DESAPARECIERON", mov=3), "Y fue algo nunca visto: en los cómics normales de cada héroe, todos desaparecían en un número… y al mes siguiente regresaban cambiados, sin explicar por qué. Para saberlo, tenías que comprar Secret Wars.", "desaparecían", "comprar"),
        L(e_fig("spidey_negro_agacha", "EL GANCHO", "mistico"), "Por ejemplo, Spider-Man volvió de repente con un traje negro. Y los lectores enloquecieron por saber de dónde había salido.", "negro", "enloquecieron"),
        L(e_narrador(), "Mucha gente cree que una historia hecha para vender juguetes no podía ser buena. Pero esta cambió Marvel para siempre.", "juguetes", "siempre"),
    ]
    B["cap2"] = [
        L(e_capitulo(2, "EL BEYONDER", (255, 230, 150), "mistico"), "Capítulo dos. El Beyonder.", "beyonder"),
        L(e_foto(3, chip_txt="EL BEYONDER", mov=1), "Todo empieza con un ser de otra realidad, casi infinito: el Beyonder.", "beyonder", "infinito"),
        L(e_fig("beyonder_brazos", "UN EXPERIMENTO", "mistico"), "Tenía curiosidad por los héroes y villanos de la Tierra. Así que los secuestró a todos para ver quién ganaba.", "curiosidad", "ganaba"),
        L(e_foto(2, chip_txt="BATTLEWORLD", mov=2), "Los llevó a un planeta que armó con pedazos de otros mundos: el primer Battleworld.", "planeta", "battleworld"),
        L(e_foto(2, chip_txt="UN PEDAZO DE DENVER", mov=4), "Y para que la batalla fuera más interesante, el Beyonder se llevó incluso un barrio entero de la ciudad de Denver, con su gente adentro. De ahí salieron después Titania y Volcana.", "denver", "volcana"),
        L(e_impacto("MATA A TUS\nENEMIGOS", ORO, "mistico", fig="beyonder_pose"), "Y les dio un mensaje: destruyan a sus enemigos, y todo lo que deseen será suyo.", "enemigos", "deseen"),
        L(e_grupo(["cap_saludo", "spidey_salto", "hulk_pie", "wolverine_pie"], "LOS HÉROES", "azul", (90, 170, 255)), "De un lado: los Vengadores, los Cuatro Fantásticos, los X-Men, Spider-Man y Hulk, con el Capitán América como líder.", "vengadores", "líder"),
        L(e_grupo(["doom_pie3", "ultron_clasico", "ock_clasico"], "LOS VILLANOS", "rojo", ROJO), "Del otro: Doctor Doom, Ultron, el Doctor Octopus, el Hombre Molécula y muchos más.", "villanos", "octopus"),
        L(e_fig("magneto_pie", "¿MAGNETO CON LOS HÉROES?", "rojo"), "Y una sorpresa: el Beyonder puso a Magneto en el equipo de los héroes. Nadie confiaba en él.", "magneto", "confiaba"),
        L(e_fig("galactus_pie", "GALACTUS", "mistico"), "Y también llegó Galactus. Pero él no venía a pelear: venía a comerse el planeta.", "galactus", "comerse"),
        L(e_dos("doom_pie3", "magneto_vuelo", "DOS LÍDERES", "rojo", vs=True), "Doom quería mandar. Magneto quería su propio camino. Y el Capitán América intentaba que los héroes no se mataran entre ellos.", "mandar", "capitán"),
    ]
    B["cap3"] = [
        L(e_capitulo(3, "LAS GRANDES BATALLAS", ROJO, "rojo"), "Capítulo tres. Las grandes batallas.", "batallas"),
        L(e_dos("doom_pie3", "ultron_clasico", "EL EQUIPO DE DOOM", "rojo", chip_col=VERDE), "Doom tomó el control de los villanos. Para él, esto no era un juego: era la oportunidad de superar al Beyonder.", "doom", "superar"),
        L(e_fig("ock_clasico", "DOCTOR OCTOPUS", "rojo"), "El Doctor Octopus fue uno de sus soldados, con sus cuatro brazos de metal contra los héroes.", "octopus", "metal"),
        L(e_fig("ultron_aou", "ULTRON", "rojo"), "Y Ultron, el robot que odia a la humanidad, peleó junto a ellos. Era una de las armas más peligrosas de Doom.", "ultron", "peligrosas"),
        L(e_fig("molecula_clasico", "EL HOMBRE MOLÉCULA", "mistico"), "Pero el momento más famoso fue del Hombre Molécula: arrancó una montaña entera y la dejó caer sobre los héroes.", "montaña", "héroes"),
        L(e_foto(4, chip_txt="LA MONTAÑA", mov=1, sacude=True), "Toneladas y toneladas de roca cayendo sobre todos.", "roca"),
        L(e_impacto("HULK\nLA SOSTUVO", (60, 220, 90), "rojo", fig="hulk_roca"), "Y Hulk… la sostuvo. Con sus propios brazos, mientras los demás buscaban cómo escapar.", "hulk", "sostuvo"),
        L(e_dos("hulk_roca", "molecula_pie", "FUERZA CONTRA MATERIA", "doom", vs=True), "Fuerza pura contra el poder de controlar la materia. Y aun así, Hulk no se rindió hasta que todos estuvieron a salvo.", "fuerza", "salvo"),
        L(e_fig("hulk_puno", "LA ESCENA MÁS FAMOSA", "doom"), "Es una de las imágenes más famosas de Hulk en toda su historia.", "famosas"),
        L(e_narrador(), "Y mientras los héroes sobrevivían a duras penas, a uno de ellos le pasó algo que iba a cambiar su vida para siempre.", "sobrevivían", "cambiar"),
    ]
    B["cap4"] = [
        L(e_capitulo(4, "EL TRAJE NEGRO", (200, 200, 220), "mistico"), "Capítulo cuatro. El traje negro.", "negro"),
        L(e_fig("spidey_espalda", "UN TRAJE ROTO", "rojo"), "Después de tantas peleas, el traje de Spider-Man quedó destrozado.", "destrozado"),
        L(e_foto(5, chip_txt="LA MÁQUINA ALIENÍGENA", mov=2), "Thor y Hulk le hablaron de una máquina alienígena que fabricaba ropa nueva. Spider-Man fue a probarla.", "máquina", "probarla"),
        L(e_fig("spidey_negro_agacha", "EL TRAJE NEGRO", "mistico"), "Y de la máquina salió una esfera negra que lo cubrió por completo: un traje negro con una araña blanca. Fue en el número ocho.", "negro", "ocho"),
        L(e_impacto("ERA UN\nALIENÍGENA", (200, 200, 220), "mistico", fig="spidey_negro_salto"), "Lo que Peter no sabía es que ese traje estaba vivo. Era un simbionte alienígena.", "vivo", "simbionte"),
        L(e_fig("spidey_negro_pie", "DOS FIGURAS EN UNA", "mistico"), "Y aquí vuelve el tema de los juguetes: a Mattel le encantó la idea, porque podía vender dos versiones de Spider-Man.", "mattel", "versiones"),
        L(e_fig("spidey_negro_raimi", "NACE VENOM", "doom"), "Años después, ese traje se separó de Peter, se unió a Eddie Brock… y nació Venom, en mil novecientos ochenta y ocho.", "venom", "ochenta"),
        L(e_narrador(), "Piénsalo: uno de los villanos más famosos de Marvel nació porque una juguetera quería vender otra figura.", "villanos", "figura"),
    ]
    B["cap5"] = [
        L(e_capitulo(5, "DOOM, EL DIOS", VERDE, "doom"), "Capítulo cinco. Doom, el dios.", "dios"),
        L(e_fig("galactus_brazos", "GALACTUS ATACA", "mistico"), "Mientras todos peleaban, Galactus empezó a devorar el planeta.", "galactus", "devorar"),
        L(e_fig("doom_magia", "EL ROBO", "doom"), "Y Doom hizo algo increíble: primero le robó el poder a Galactus… y después se lo robó al mismísimo Beyonder.", "robó", "beyonder"),
        L(e_impacto("DOOM VS\nGALACTUS", VERDE, "doom", fig="galactus_brazos"), "Imagínalo: un hombre con armadura absorbiendo la energía del devorador de mundos. Ese momento convirtió a Doom en leyenda.", "devorador", "leyenda"),
        L(e_impacto("DOOM\nOMNIPOTENTE", VERDE, "doom", fig="doom_trono"), "Por primera vez en su historia, Doctor Doom se convirtió en un dios.", "dios"),
        L(e_fig("doom_trono2", "EL DIOS AMABLE", "doom"), "Y lo más raro: con ese poder, Doom se volvió… amable. Curó a los heridos y quiso arreglarlo todo.", "amable", "arreglarlo"),
        L(e_narrador(), "Fíjate en eso: cuando Doom lo tiene todo, no se vuelve un monstruo. Se vuelve inseguro. Porque en el fondo, nunca cree que merece ganar.", "inseguro", "merece"),
        L(e_fig("doom_brazos", "LA DUDA", "doom"), "Pero no confiaba en sí mismo. Tenía miedo de que el Beyonder volviera… y esa duda fue su perdición.", "duda", "perdición"),
        L(e_dos("beyonder_brazos", "doom_pie2", "EL REGRESO DEL BEYONDER", "mistico", vs=True), "El Beyonder recuperó su poder, y Doom volvió a ser solo un hombre.", "recuperó", "hombre"),
        L(e_impacto("¿TE SUENA?", ORO, "doom", fig="doom_trono"), "¿Te suena? Exactamente lo mismo que pasó en el capítulo anterior, treinta años después.", "suena", "treinta"),
    ]
    B["cap6"] = [
        L(e_capitulo(6, "1984 VS 2015", ORO, "mistico"), "Capítulo seis. Mil novecientos ochenta y cuatro contra dos mil quince.", "ochenta", "quince"),
        L(e_comic("1984", "#12", fig="beyonder_mundo", titulo="SECRET WARS"), "La primera Secret Wars fue un éxito enorme. Se convirtió en el cómic más vendido de los últimos veinticinco años.", "éxito", "veinticinco"),
        L(e_fig("beyonder_mundo", "SECRET WARS II", "mistico"), "Tuvo una secuela al año siguiente, Secret Wars dos, donde el Beyonder viene a la Tierra a vivir como humano.", "secuela", "humano"),
        L(e_dos("beyonder_pose", "doom_magia", "UN SOLO BEYONDER", "mistico", chip_col=ORO), "En la de mil novecientos ochenta y cuatro, el Beyonder era uno solo y jugaba con los héroes como juguetes.", "solo", "juguetes"),
        L(e_dos("molecula_clasico", "doom_trono", "2015", "doom", chip_col=VERDE), "En la de dos mil quince, Hickman convirtió a los Beyonders en una raza, y a Doom en el dios de todo el multiverso.", "raza", "multiverso"),
        L(e_foto(2, chip_txt="EL MISMO NOMBRE", mov=3), "Hickman usó a propósito el mismo nombre y el mismo planeta, Battleworld, treinta años después. Fue su homenaje a la historia original.", "homenaje", "original"),
        L(e_impacto("EL MISMO\nFINAL", VERDE, "doom", fig="doom_pie3"), "Pero las dos terminan igual: Doom tiene el poder absoluto… y lo pierde por su orgullo.", "orgullo"),
        L(e_fig("spidey_amazing", "LOS PERSONAJES NUEVOS", "rojo"), "Y las dos trajeron personajes nuevos. En la primera nació una nueva Spider-Woman. En la segunda, Miles Morales llegó al universo principal.", "spider-woman", "miles"),
        L(e_narrador(), "Dato curioso: a pesar de que Mattel pidió personajes femeninos, ninguna de las heroínas de Secret Wars tuvo su figura en la colección original.", "femeninos", "figura"),
    ]
    B["datos"] = [
        L(e_capitulo(7, "LO QUE POCOS SABEN", (255, 120, 200), "mistico"), "Capítulo siete. Lo que pocos saben.", "pocos"),
        L(e_impacto("NACIERON\nAQUÍ", (255, 120, 200), "mistico"), "Secret Wars no solo trajo el traje negro. También nacieron personajes nuevos.", "nacieron"),
        L(e_impacto("NUEVA\nSPIDER-WOMAN", ROJO, "rojo"), "En el número siete apareció por primera vez una nueva Spider-Woman: Julia Carpenter.", "julia", "carpenter"),
        L(e_fig("doom_brazos", "PODERES DE DOOM", "doom"), "Y Doom les dio poderes a dos mujeres que estaban en Battleworld. Así nacieron las villanas Titania y Volcana.", "titania", "volcana"),
        L(e_fig("cosa_pie", "LA COSA SE QUEDÓ", "azul"), "Y un cambio enorme: La Cosa decidió quedarse en Battleworld, porque ahí podía volver a ser humano a voluntad. Así que She-Hulk lo reemplazó en los Cuatro Fantásticos.", "cosa", "she-hulk"),
        L(e_impacto("31\nNÚMEROS", ORO, "azul"), "Y en el Reino Unido, Marvel volvió a publicar la historia, pero la estiró hasta treinta y un números.", "reino", "treinta"),
        L(e_fig("spidey_salto", "TRES OLEADAS", "rojo"), "Mattel sacó tres oleadas de figuras entre mil novecientos ochenta y cuatro y mil novecientos ochenta y cinco. Hoy son piezas de colección muy buscadas.", "oleadas", "colección"),
        L(e_narrador(), "Si alguna vez ves una figura original de Secret Wars en su caja, guárdala. Para los coleccionistas, vale oro.", "caja", "oro"),
    ]
    B["cap7"] = [
        L(e_capitulo(8, "EN EL CINE", ORO, "azul"), "Capítulo ocho. En el cine.", "cine"),
        L(e_fig("spidey_negro_raimi2", "SPIDER-MAN 3 · 2007", "doom"), "El traje negro llegó al cine en Spider-Man tres, de dos mil siete, con Tobey Maguire.", "tres", "maguire"),
        L(e_fig("spidey_raimi", "EL PETER DE RAIMI", "rojo"), "Esa película mostró cómo el simbionte volvía más agresivo a Peter… y después nacía Venom.", "agresivo", "venom"),
        L(e_fig("spidey_negro_raimi", "EL BAILE", "doom"), "Y sí, también nos dejó la famosa escena del Peter emo bailando por la calle, que hoy es un meme en todo internet.", "bailando", "meme"),
        L(e_fig("spidey_negro_pie", "VENOM", "mistico"), "En dos mil dieciocho, Venom tuvo su propia película con Tom Hardy, y se convirtió en una saga de tres películas.", "hardy", "tres"),
        L(e_dos("ock_mcu", "spidey_amazing", "EL MULTIVERSO SPIDER", "rojo", chip_col=ROJO), "Y en Sin camino a casa, de dos mil veintiuno, volvió el Doctor Octopus, y se juntaron los tres Spider-Man del cine.", "octopus", "tres"),
        L(e_fig("ultron_figma", "ULTRON EN EL MCU", "rojo"), "Ultron, por su parte, fue el villano de Avengers: la era de Ultrón, en dos mil quince. El mismo año del Secret Wars de Hickman.", "ultrón", "mismo"),
    ]
    B["cap8"] = [
        L(e_capitulo(9, "RUMBO A DOOMSDAY", VERDE, "doom"), "Capítulo nueve. Rumbo a Doomsday.", "doomsday"),
        L(e_impacto("AVENGERS:\nSECRET WARS", ROJO, "rojo", fig="beyonder_brazos"), "Y aquí está la conexión: la película que viene después de Doomsday se llama Avengers Secret Wars.", "secret", "wars"),
        L(e_fig("beyonder_pose", "DICIEMBRE 2027", "mistico"), "Avengers Secret Wars llegará a los cines en diciembre de dos mil veintisiete, un año después de Doomsday, también dirigida por los hermanos Russo.", "veintisiete", "russo"),
        L(e_fig("doom_pie4", "DOOM EN LAS DOS", "doom"), "Robert Downey Junior será Doctor Doom en las dos películas. Igual que en los cómics, Doom será el centro de todo.", "downey", "centro"),
        L(e_universos(("VENGADORES", "4 FANTÁSTICOS", "X-MEN"), ("cap_sincasco", "reed_legends", "wolverine_pie")), "Héroes de distintos universos, juntos en un mismo lugar. Exactamente como en las Secret Wars de los cómics.", "universos", "secret"),
        L(e_foto(2, chip_txt="¿UN BATTLEWORLD EN EL CINE?", mov=4), "¿Veremos un Battleworld en el cine? Muchos fans lo creen. Pero por ahora, es solo una teoría.", "battleworld", "teoría"),
        L(e_impacto("18 DE\nDICIEMBRE", VERDE, "doom", fig="doom_trono2"), "El primer paso llega el dieciocho de diciembre, con Avengers Doomsday.", "dieciocho", "doomsday"),
    ]
    B["cierre"] = [
        L(e_narrador(), "¿Mi opinión? La primera Secret Wars es divertida y nostálgica. La segunda es una obra maestra. Y las dos cambiaron Marvel.", "opinión", "maestra"),
        L(e_narrador(), "Y si te perdiste algún capítulo de Camino a Doomsday, ya tienes toda la serie en el canal. Solo falta uno.", "serie", "falta"),
        L(e_dos("spidey_salto", "spidey_negro_salto", "¿ROJO O NEGRO?", "mistico", vs=True), "Y te pregunto: ¿te quedas con el traje clásico de Spider-Man o con el traje negro? Te leo en los comentarios.", "clásico", "comentarios"),
        L(e_estrellas_l("¿LA MEJOR SAGA DE MARVEL?", 5), "¿Mi nota? Cinco de cinco.", "cinco"),
        L(e_grupo(["spidey_negro_pie", "ock_mcu", "ultron_aou"], "COMICS-STORE.COM.CO", "rojo", ORO), "Y si quieres estas figuras, como Spider-Man con el traje negro, el Doctor Octopus o Ultron, las encuentras en Comics Store: comics store punto com punto co.", "octopus", "ultron"),
        L(e_continuara_l(), "En el próximo capítulo, el final de la serie: Avengers Doomsday, todo lo que debes saber antes de verla. Continuará…", "doomsday", "continuará"),
        L(e_cta_l(), "Comenta SECRET WARS si quieres el capítulo final, suscríbete y activa la campanita. ¡Nos vemos en el próximo video!", "secret"),
    ]
    return B

FOTO_AMB_L = {1: None, 2: "viento+cosmos", 3: "cosmos+magia", 4: "explosion", 5: "maquina"}
FOTO_CLIMA_L = {1: None, 2: "viento", 3: None, 4: "explosion", 5: None}
CLAVE_AMB_L = [("galactus", "cosmos"), ("beyonder", "magia"), ("montaña", "explosion"), ("ultron", "maquina"), ("hulk", "impacto")]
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
    for k in ("intro", "cap1", "cap2", "cap3", "cap4", "cap5", "cap6", "datos", "cap7", "cap8", "cierre"): esc += B[k]
    esc = preparar(esc)
    re_ = [i for i, e in enumerate(esc) if e[0].__name__ == "narrador" and i > 0]
    return esc, re_

def _short(gancho, tramo):
    gancho[0].amb = "impacto+magia"
    return [gancho] + tramo + [L(e_cta_l(youtube=True), "Comenta SECRET WARS, y mira la historia completa en nuestro canal de YouTube.", "secret", "youtube")]

def guion_short(n):
    esc, _ = guion_yt()
    if n == 1: return _short(L(e_impacto("UNA GUERRA PARA\nVENDER JUGUETES", ORO, "rojo", fig="spidey_salto"), "La saga más famosa de Marvel nació para vender juguetes.", "juguetes"),
                             _tramo(esc, "A principios de los ochenta", "Por ejemplo, Spider-Man volvió") + _tramo(esc, "Mattel sacó tres oleadas", "Si alguna vez ves"))
    if n == 2: return _short(L(e_impacto("ASÍ NACIÓ\nVENOM", (200, 200, 220), "mistico", fig="spidey_negro_salto"), "El traje negro de Spider-Man salió de una máquina alienígena.", "negro"),
                             _tramo(esc, "Después de tantas peleas", "Capítulo cinco. Doom"))
    if n == 3: return _short(L(e_impacto("HULK SOSTUVO\nUNA MONTAÑA", (60, 220, 90), "rojo", fig="hulk_roca"), "El día que Hulk sostuvo una montaña entera.", "montaña"),
                             _tramo(esc, "Doom tomó el control de los villanos", "Y mientras los héroes sobrevivían"))
    if n == 4: return _short(L(e_impacto("1984 VS\n2015", ORO, "mistico", fig="beyonder_brazos"), "Dos Secret Wars, con treinta años de diferencia… y el mismo final.", "final"),
                             _tramo(esc, "Y Doom hizo algo increíble", "¿Te suena?") + _tramo(esc, "En la de mil novecientos ochenta y cuatro, el Beyonder", "Y las dos trajeron") + _tramo(esc, "Y aquí está la conexión", "Héroes de distintos"))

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
