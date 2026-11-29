"""Reseña: El exorcista (1973, William Friedkin). Resumen propio; escenas originales de Fernando (exorcista_x01..x14), sin imágenes de la película."""
from _base import *
from compositor import fondo_img_existe
def F(n, alt): return n if fondo_img_existe(n) else alt   # escena clave si ya está en la biblioteca
FRIO = (170, 200, 255)
PRON = {w.lower(): ("en", w) for w in ["Regan", "Chris", "MacNeil", "Merrin", "Damien", "Georgetown", "William", "Friedkin", "Peter", "Blatty", "Linda",
        "Blair", "Ellen", "Burstyn", "Jason", "Miller", "McCambridge", "Tubular", "Bells", "Mike", "Oldfield", "Howdy", "Burke", "Dennings", "Kinderman", "Roland", "Doe", "Warner", "Hollywood"]}
H = [
 ({"fondo": F("exorcista_x01", "desierto"), "cam": (1, 1.1, 0, 0)}, "Todo empieza lejos de Estados Unidos, en el norte de Irak. Un sacerdote y arqueólogo ya mayor, el padre Merrin, trabaja en una excavación.", {"irak", "merrin"}),
 ({"fondo": F("exorcista_x02", "desierto"), "cam": (1, 1.2, 0, 0)}, "Entre la tierra encuentra un pequeño amuleto con la cara de un demonio antiguo. Y algo en su mirada cambia: presiente que una vieja batalla está por repetirse.", {"amuleto", "demonio"}),
 ({"fondo": F("exorcista_x03", "desierto"), "pulso": .7, "bpm": 70, "cam": (1, 1.12, 0, 0)}, "Frente a una estatua de ese mismo demonio, Pazuzu, el padre Merrin entiende que su enemigo de siempre ha despertado.", {"pazuzu"}),
 ({"fondo": F("exorcista_x04", "casa"), "fx": ["niebla"], "cam": (1, 1.1, 0, 0)}, "Mientras tanto, en Georgetown, un barrio elegante de Washington, vive Chris MacNeil, una actriz famosa que está grabando una película.", {"georgetown", "chris"}),
 ({"fondo": F("exorcista_x05", "sala"), "cam": (1, 1.06, 0, 0)}, "Con ella vive su hija Regan, de doce años. Una niña dulce, alegre y muy unida a su mamá.", {"regan"}),
 ({"fondo": F("exorcista_x06", "atico"), "vineta": .9, "pulso": .5, "bpm": 70, "cam": (1, 1.12, 0, 0)}, "Pero empiezan a pasar cosas raras. Ruidos en el ático, de noche, que nadie sabe explicar.", {"ático"}),
 ({"fondo": F("exorcista_x07", "sotano"), "vineta": .85, "cam": (1, 1.15, 0, 0)}, "Regan encuentra un tablero de ouija y le cuenta a su mamá que habla con un amigo imaginario. Lo llama Capitán Howdy.", {"ouija", "howdy"}),
 ({"fondo": "habitacion", "el": [("nina", 540, 1300, .6, {"anim": "temblar"})], "pulso": .9, "bpm": 110, "vineta": .9, "cam": (1, 1.12, 0, 0)}, "Poco a poco, Regan cambia. No duerme, se vuelve agresiva, dice groserías… y su cama empieza a sacudirse sola.", {"cambia", "cama"}),
 ({"fondo": F("exorcista_x08", "hospital"), "cam": (1, 1.06, 0, 0)}, "Chris la lleva a los mejores médicos. Exámenes, inyecciones, pruebas del cerebro… Nada. Los doctores no encuentran ninguna explicación.", {"médicos"}),
 ("H", "Desesperados, le sugieren algo que ella jamás imaginó: un exorcismo. No porque crean en demonios, sino como un golpe psicológico que podría ayudarla.", {"exorcismo"}),
 ("H", "Aquí entra el segundo protagonista: el padre Damien Karras. Sacerdote jesuita… y psiquiatra.", {"karras"}),
 ({"fondo": F("exorcista_x09", "iglesia"), "vineta": .9, "cam": (1, 1.1, 0, 0)}, "Karras está roto por dentro. Su madre murió sola y él se siente culpable. Y lo peor: está perdiendo la fe.", {"fe"}),
 ({"fondo": F("exorcista_x10", "calle"), "fx": ["niebla"], "pulso": .7, "bpm": 90, "cam": (1, 1.15, 0, 0)}, "Mientras tanto, el director de la película de Chris, Burke Dennings, aparece muerto al pie de unas escaleras junto a la casa. Un detective, Kinderman, empieza a hacer preguntas.", {"muerto", "kinderman"}),
 ("H", "Chris busca a Karras. Él visita a Regan convencido de que es una enfermedad mental. Pero lo que ve no tiene explicación médica.", {"explicación"}),
 ({"fondo": F("exorcista_x11", "habitacion"), "fx": ["particulas"], "pulso": 1.1, "bpm": 130, "cam": (1, 1.15, 0, 0)}, "La niña habla con voces que no son suyas, sabe cosas de él que nadie podría saber, y en su piel aparecen marcas que piden ayuda.", {"voces", "ayuda"}),
 ({"fondo": F("exorcista_x12", "casa"), "fx": ["niebla"], "cam": (1, 1.12, 0, 0)}, "Karras acepta pedir permiso a la Iglesia. Y la Iglesia envía a alguien con experiencia: el padre Merrin, el mismo del desierto.", {"merrin"}),
 ({"fondo": F("exorcista_x13", "habitacion"), "pulso": 1.2, "bpm": 140, "flash": True, "cam": (1, 1.2, 0, 0)}, "Los dos sacerdotes empiezan el exorcismo. Horas de rezos y gritos, en un cuarto helado, contra algo que se burla de ellos.", {"exorcismo"}),
 ({"fondo": F("exorcista_x11", "habitacion"), "vineta": .95, "pulso": .8, "bpm": 60, "cam": (1.15, 1.0, 0, 0)}, "El padre Merrin, débil y enfermo del corazón, no resiste. Muere en medio del ritual.", {"muere"}),
 ("H", "Karras, furioso y sin salida, desafía al demonio: que deje a la niña… y lo tome a él.", {"desafía"}),
 ({"fondo": F("exorcista_x10", "calle"), "flash": True, "pulso": 1.0, "bpm": 120, "cam": (1.2, 1.0, 0, 0)}, "El demonio acepta. Y en su último momento de control, Karras se lanza por la ventana para salvar a Regan. Lo da todo… hasta su vida.", {"salvar"}),
 ({"fondo": F("exorcista_x04", "casa"), "cam": (1, 1.06, 0, 0)}, "Días después, Regan está bien. No recuerda nada. Ella y su mamá se van de esa casa para siempre.", {"recuerda"}),
]
D = [
 ("H", "Lo más inquietante: la historia está inspirada en un caso real. En mil novecientos cuarenta y nueve, en Estados Unidos, unos sacerdotes jesuitas hicieron un exorcismo a un niño conocido con el nombre falso de Roland Doe.", {"real", "roland"}),
 ({"fondo": "biblioteca", "cam": (1, 1.06, 0, 0)}, "El escritor William Peter Blatty leyó sobre ese caso, y en mil novecientos setenta y uno publicó la novela. Fue un éxito enorme. Él mismo escribió el guion de la película.", {"blatty", "novela"}),
 ({"fondo": F("exorcista_x14", "set"), "cam": (1, 1.08, 0, 0)}, "La dirigió William Friedkin, que venía de ganar el Óscar. Su idea era filmar el terror como si fuera un documental: frío, realista, sin trucos baratos.", {"friedkin", "documental"}),
 ({"fondo": "set", "cam": (1, 1.06, 0, 0)}, "El reparto: Ellen Burstyn como la mamá, Linda Blair como Regan, con apenas catorce años en el rodaje, Jason Miller como Karras y Max von Sydow como Merrin.", {"reparto"}),
 ("H", "Dato curioso: Max von Sydow tenía cuarenta y cuatro años. Todo lo viejo que se ve el padre Merrin… es maquillaje.", {"maquillaje"}),
 ({"fondo": F("exorcista_x11", "habitacion"), "tag": "−29 °C", "tag_y": 1380, "tag_col": FRIO, "cam": (1, 1.12, 0, 0)}, "Friedkin quería que se viera el aliento de los actores, así que el cuarto de Regan se construyó dentro de un congelador. Llegó a estar a veintinueve grados bajo cero.", {"congelador", "bajo"}),
 ({"fondo": "atico", "vineta": .9, "cam": (1, 1.1, 0, 0)}, "Y la voz del demonio no es de Linda Blair. Es de la actriz Mercedes McCambridge, que la grabó forzando la garganta hasta lograr ese sonido imposible.", {"voz", "mercedes"}),
 ({"fondo": "cine", "cam": (1, 1.1, 0, 0)}, "Se estrenó el veintiséis de diciembre de mil novecientos setenta y tres. Hubo filas enormes, y se contaba que había espectadores que se desmayaban en la sala.", {"desmayaban"}),
 ({"fondo": "cine", "tag": "441 MILLONES USD", "tag_y": 1380, "tag_col": VERDE_T, "cam": (1, 1.08, 0, 0)}, "Costó alrededor de doce millones de dólares y recaudó más de cuatrocientos cuarenta millones en todo el mundo.", {"millones"}),
 ({"fondo": "set", "tag": "10 NOMINACIONES · 2 ÓSCAR", "tag_y": 1380, "tag_col": ORO, "cam": (1, 1.08, 0, 0)}, "Y fue la primera película de terror nominada al Óscar a mejor película. Tuvo diez nominaciones y ganó dos: mejor guion adaptado y mejor sonido.", {"primera", "óscar"}),
]
O = [
 ("H", "Y el padre Karras es el verdadero corazón de la historia. Un hombre que perdió la fe… y la recupera en el peor momento posible.", {"karras", "fe"}),
 ("H", "El ritmo es lento, y eso puede aburrir a quien está acostumbrado al terror de hoy. Pero esa calma es a propósito: cuando llega el horror, te agarra desprevenido.", {"lento"}),
 ("H", "Los efectos son de hace más de cincuenta años, sin computadoras, y aun así siguen impresionando. Algunas escenas son tan fuertes que todavía incomodan.", {"efectos"}),
 ({"fondo": F("exorcista_x06", "atico")}, "Mi calificación: cuatro punto cinco de cinco. Una obra maestra del cine de terror, que hay que ver al menos una vez en la vida… con las luces prendidas.", {"cinco", "obra"}),
]
esc, g = resena_completa("EL", "EXORCISTA", "1973 · WILLIAM FRIEDKIN", "cruz", GANCHO,
    "Hay películas de terror… y está El exorcista. Para millones de personas, sigue siendo la más aterradora de la historia. Hoy te cuento de qué trata, cómo se hizo… y si vale la pena.", H, D, O, 4.5,
    "Mi calificación: cuatro punto cinco de cinco. Una obra maestra del cine de terror, que hay que ver al menos una vez en la vida… con las luces prendidas.", obj1="amuleto",
    gancho_detras="Y lo que pasó detrás de cámaras… fue casi tan aterrador como la película. Hasta se habló de una maldición.")
if __name__ == "__main__": correr(esc, g, "exorcista", PRON)
