"""Comics Store · Serie "Camino a Doomsday" Cap. 7 — Loki: el dios que sostiene el multiverso.
Uso: FORMATO=horizontal python3 t08_loki.py yt salida.mp4  |  python3 t08_loki.py s1..s4 salida.mp4
Imágenes en IMG_DIR: 01 árbol cósmico, 02 oficina retro con relojes, 03 castillo al final del tiempo, 04 trono dorado con ramas, 05 telar de luz roto."""
import os, sys
os.environ.setdefault("SEMILLA", "loki")
os.environ.setdefault("VOZ_MODO", "clonada"); os.environ.setdefault("VOZ_ACENTO", "es-419"); os.environ.setdefault("VOZ_BLEND", "0.42,0.56,0.6,0.50")  # voz B
os.environ.setdefault("IMG_DIR", "/home/claude/loki/img")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import clima
from t03_asi_nacio_doom import *
from t03_asi_nacio_doom import _tramo, _lista, L
from t01_strange_doom import e_comic
from t05_incursiones import e_revela
from motor import render

PRON = {w.lower(): ("en", w) for w in ["Tom", "Hiddleston", "Owen", "Wilson", "Mobius", "Sylvie", "Sophia", "Di", "Martino", "Richard", "Grant",
        "Kenneth", "Branagh", "Kang", "Ragnarok", "Laufey", "Asgard", "Journey", "Into", "Mystery", "Larry", "Lieber", "Stan", "Lee", "Jack",
        "Kirby", "Kieron", "Gillen", "Infinity", "War", "Endgame", "Quantumania", "Kid", "Loki", "Thor", "Odin", "Hulk", "Thanos", "Russo",
        "Ke", "Huy", "Quan", "Glorious", "Purpose", "Disney", "Marvel", "Comic-Con", "Ant-Man", "Quantumanía"]}
PRON.update({"ava": ("es", "a ve a"), "yggdrasil": ("es", "ígdrasil"), "teseracto": ("es", "teseracto"), "ouroboros": ("es", "uróboros")})
VER = (120, 255, 90)
COLORES = (VER, ORO)

def e_estrellas_l(titulo, nota=5):
    def f(t, d):
        c = cosmos(t, "doom"); figura(c, "loki_cetro", P(W / 2, W * .82), PISO, P(560, 560), t, "der", alpha=P(.35, 1), reflejo=False)
        texto(c, titulo, P(W / 2, W * .4), P(620, 300), P(64, 64), (255, 255, 255), glow_col=VER)
        estrellas(c, t, nota, P(W / 2, W * .4), P(900, 520)); texto(c, f"{nota} / 5", P(W / 2, W * .4), P(1120, 700), P(90, 84), ORO, alpha=eo(pr(t, 1.5, .3)), glow_col=ORO)
        return zoom(c, t, d, 1.0, 1.05)
    return S("estrellas", f)

def e_continuara_l():
    def f(t, d):
        c = cosmos(t, "doom", velocidad=.5); figura(c, "doom_trono", W / 2, PISO, FH * .9, t, "pop", alpha=.6)
        c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
        texto(c, "CONTINUARÁ…", W / 2, P(860, 470), P(130, 140), (255, 255, 255), alpha=eo(pr(t, .5, .6)), glow_col=VERDE, stroke=8)
        chip(c, "CAP. 8 · GOD EMPEROR DOOM", W / 2, P(1100, 650), ORO, P(40, 40), eo(pr(t, 1.2, .4)))
        return c
    return S("continuara", f)

def e_cta_l(youtube=False):
    def f(t, d):
        c = cosmos(t, "doom")
        figura(c, "loki_avengers_pie", P(W / 2, W * .24), P(1180, 880), P(760, 700), t, "pop", reflejo=False)
        caja_comentario(c, t, "LOKI", x=P(W / 2, W * .68), y=P(1320, 400), col=VER)
        if youtube: chip(c, "HISTORIA COMPLETA EN YOUTUBE", W / 2, P(1560, 900), ROJO, P(40, 38), eo(pr(t, 1.6, .3)), (40, 6, 10))
        barra_suscribir(c, t, x=P(W / 2, W * .68), y=P(1740, 600), inicio=2.0 if youtube else 1.4)
        return c
    return S("cta", f)

def bloques():
    B = {}
    B["intro"] = [
        L(e_narrador(), INTRO_GAMER[0], *INTRO_GAMER[1]),
        L(e_foto(1, chip_txt="EL ÁRBOL DEL MUNDO", mov=1), "El villano que atacó Nueva York… hoy es lo único que impide que el multiverso desaparezca.", "villano", "multiverso"),
        L(e_impacto("LOKI", VER, "doom", fig="loki_cetro"), "Él es Loki, el dios del engaño.", "loki", "engaño"),
        L(e_grupo(["loki_clasico", "loki_thor2011", "loki_avengers_pie", "sylvie_pie"], "CAMINO A DOOMSDAY · CAP. 7", "doom", VER), "Bienvenido al capítulo siete de Camino a Doomsday: Loki, el dios que sostiene el multiverso.", "siete", "multiverso"),
        L(e_dos("mobius_pie", "kang_ht", "FIGURAS DE COMICS STORE", "mistico", chip_col=ORO), "Y como siempre, todas las figuras que vas a ver son de nuestra tienda, Comics Store.", "figuras", "store"),
        L(e_narrador(), "Quédate hasta el final, porque Loki vuelve en Avengers Doomsday. Y su papel podría ser el más importante de todos.", "final", "doomsday"),
    ]
    B["cap1"] = [
        L(e_capitulo(1, "EL DIOS DEL ENGAÑO", VER, "doom"), "Capítulo uno. El dios del engaño.", "engaño"),
        L(e_foto(1, chip_txt="MITOLOGÍA NÓRDICA", mov=2), "Mucho antes de los cómics, Loki ya existía en la mitología nórdica: un dios tramposo, capaz de cambiar de forma.", "nórdica", "forma"),
        L(e_foto(1, chip_txt="PADRE DE MONSTRUOS", mov=3), "En esos mitos, Loki es el padre del lobo gigante Fenrir y de la serpiente que rodea el mundo. Y en el Ragnarok, el fin del mundo, pelea contra los dioses.", "fenrir", "ragnarok"),
        L(e_comic("1962", "#85", fig="loki_clasico", titulo="JOURNEY INTO MYSTERY"), "En Marvel apareció en octubre de mil novecientos sesenta y dos, en Journey into Mystery número ochenta y cinco, creado por Stan Lee, Larry Lieber y Jack Kirby.", "sesenta", "kirby"),
        L(e_fig("loki_clasico_ht", "ATRAPADO EN UN ÁRBOL", "doom"), "Dato curioso: en esa primera historia, Loki estaba atrapado dentro de un árbol. Y mira cómo termina su historia… pero eso te lo cuento más adelante.", "árbol", "adelante"),
        L(e_dos("loki_thor2011", "thor_clasico", "HERMANOS", "doom", vs=True), "Loki es hijo de Laufey, el rey de los gigantes de hielo. Odín lo adoptó y lo crio como hermano de Thor.", "laufey", "thor"),
        L(e_fig("loki_clasico", "CELOS", "doom"), "Y ahí nació todo: los celos. Loki siempre quiso el trono de Asgard, y siempre vivió a la sombra de su hermano.", "celos", "sombra"),
        L(e_fig("loki_clasico_ht", "SUS PODERES", "doom"), "Sus armas no son la fuerza. Son la magia, las ilusiones, cambiar de forma… y sobre todo, la mentira.", "magia", "mentira"),
        L(e_fig("sylvie_busto", "LADY LOKI", "doom"), "Y como puede cambiar de forma, en los cómics incluso volvió en un cuerpo de mujer: Lady Loki. Una idea que después inspiró a Sylvie.", "mujer", "sylvie"),
        L(e_impacto("CREÓ A LOS\nVENGADORES", ORO, "azul", fig="loki_clasico"), "Y aquí viene lo más loco: Loki fue la razón por la que se formaron los Vengadores.", "razón", "vengadores"),
        L(e_grupo(["thor_clasico", "hulk_pie", "iron_clasico"], "AVENGERS #1 · 1963", "azul", ORO), "En Avengers número uno, de mil novecientos sesenta y tres, Loki engañó a Hulk para atacar a Thor… y los héroes se unieron para detenerlo.", "engañó", "unieron"),
        L(e_fig("loki_kid_pareja", "KID LOKI", "doom"), "Con los años murió y renació muchas veces. Incluso volvió como un niño: Kid Loki, que intentó ser bueno por primera vez.", "niño", "bueno"),
        L(e_narrador(), "Y fíjate en algo: el Loki de los cómics siempre ha buscado lo mismo que el del cine. No el poder… sino que alguien crea en él.", "mismo", "crea"),
    ]
    B["cap2"] = [
        L(e_capitulo(2, "LOKI EN EL CINE", ORO, "azul"), "Capítulo dos. Loki en el cine.", "cine"),
        L(e_fig("loki_thor2011", "THOR · 2011", "doom"), "En dos mil once llegó Thor, dirigida por Kenneth Branagh, con Tom Hiddleston como Loki.", "branagh", "hiddleston"),
        L(e_narrador(), "Y un dato que pocos saben: Tom Hiddleston primero hizo audición para ser Thor. Pero se quedó con el papel que lo hizo famoso en todo el mundo.", "audición", "famoso"),
        L(e_fig("loki_cetro", "LA BATALLA DE NUEVA YORK", "doom", sacude=True), "En Los Vengadores, de dos mil doce, Loki trajo un ejército alienígena a Nueva York usando el Teseracto.", "nueva", "teseracto"),
        L(e_fig("loki_cetro", "EL CETRO", "azul"), "Con su cetro, que escondía la Gema de la Mente, controló a Ojo de Halcón y al doctor Selvig para abrir el portal.", "cetro", "portal"),
        L(e_dos("loki_avengers_pie", "hulk_puno", "¡DIOS ENCLENQUE!", "doom", chip_col=VER), "Y terminó estrellado contra el suelo por Hulk, en una de las escenas más recordadas de Marvel.", "hulk", "recordadas"),
        L(e_fig("loki_avengers_pie", "RAGNAROK", "doom"), "Después fingió su muerte, se hizo rey de Asgard disfrazado de Odín, y en Ragnarok por fin peleó al lado de su hermano.", "fingió", "hermano"),
        L(e_fig("thor_mjolnir", "THOR · 2013", "azul"), "En Thor: el mundo oscuro, de dos mil trece, Loki engañó a todos con una muerte falsa, y nadie lo descubrió hasta el final.", "falsa", "final"),
        L(e_dos("loki_avengers_pie", "thor_hacha", "AYÚDENME", "azul", chip_col=ORO), "Y en Ragnarok, de dos mil diecisiete, los hermanos por fin se entendieron, entre bromas y peleas, mientras escapaban del planeta Sakaar.", "ragnarok", "sakaar"),
        L(e_dos("loki_lanza", "thanos_guante", "INFINITY WAR", "doom", vs=True), "Pero en Infinity War, Thanos lo mató frente a Thor. Parecía el final definitivo de Loki.", "thanos", "final"),
        L(e_impacto("PERO…", VER, "doom", fig="loki_cubo"), "Pero no lo era.", "pero"),
    ]
    B["cap3"] = [
        L(e_capitulo(3, "LA VARIANTE DE 2012", (120, 200, 255), "azul"), "Capítulo tres. La variante de dos mil doce.", "variante"),
        L(e_fig("loki_cubo", "ESCAPA CON EL TESERACTO", "azul", sacude=True), "En Endgame, cuando los Vengadores viajaron al pasado, el Loki de dos mil doce tomó el Teseracto y escapó.", "endgame", "escapó"),
        L(e_foto(2, chip_txt="LA AVT", mov=1), "Pero lo atrapó la AVT, la Autoridad de Variación Temporal: una oficina que vigila que nadie se salga de la línea del tiempo.", "atrapó", "tiempo"),
        L(e_foto(2, chip_txt="PODADOS", mov=3), "A las variantes que se salen del camino las podan: las borran de la existencia y las mandan al Vacío, un lugar donde vive un monstruo de nubes que se las come.", "podan", "vacío"),
        L(e_impacto("ERAN\nROBOTS", (255, 170, 60), "rojo"), "Y la AVT decía obedecer a los Guardianes del Tiempo. Pero Loki descubrió que solo eran robots. Alguien más estaba detrás de todo.", "robots", "detrás"),
        L(e_fig("mobius_baston", "MOBIUS", "rojo"), "Ahí conoció a Mobius, interpretado por Owen Wilson, un agente que se volvió su mejor amigo.", "mobius", "amigo"),
        L(e_foto(2, chip_txt="SU PROPIA VIDA", mov=4), "Y Mobius le mostró algo terrible: el futuro que le esperaba. Loki vio cómo causaba la muerte de su madre… y cómo moría a manos de Thanos.", "madre", "thanos"),
        L(e_narrador(), "Ese fue el momento en que este Loki empezó a cambiar. Por primera vez, vio el daño que hacía.", "cambiar", "daño"),
        L(e_fig("mobius_corbata", "EL TONO DE LA SERIE", "rojo"), "La serie Loki se estrenó en junio de dos mil veintiuno en Disney plus, y mezcló humor, misterio y ciencia ficción.", "veintiuno", "ficción"),
        L(e_narrador(), "Y en esa serie, Loki tuvo que hacer algo que nunca había hecho: mirarse a sí mismo… y cambiar.", "mirarse", "cambiar"),
    ]
    B["cap4"] = [
        L(e_capitulo(4, "SYLVIE Y EL QUE PERMANECE", (120, 230, 90), "doom"), "Capítulo cuatro. Sylvie y El Que Permanece.", "sylvie"),
        L(e_fig("sylvie_espada", "SYLVIE", "doom"), "En la temporada uno apareció Sylvie, otra variante de Loki, interpretada por Sophia Di Martino.", "sylvie", "variante"),
        L(e_dos("loki_avengers_pie", "sylvie_busto", "LAMENTIS", "doom", chip_col=VER), "Loki y Sylvie quedaron atrapados juntos en Lamentis, una luna a punto de ser destruida por su planeta. Y ahí se volvieron aliados.", "lamentis", "aliados"),
        L(e_grupo(["loki_clasico_ht", "loki_kid_pareja", "sylvie_pie"], "LAS VARIANTES", "doom", VER), "También conocimos a otras variantes: un Loki anciano interpretado por Richard E. Grant, un Kid Loki… y hasta un Loki cocodrilo.", "variantes", "cocodrilo"),
        L(e_foto(3, chip_txt="EL FINAL DEL TIEMPO", mov=4), "Juntos llegaron a la Ciudadela al final del tiempo, el castillo donde vivía quien controlaba la AVT.", "ciudadela", "tiempo"),
        L(e_fig("kang_ht", "EL QUE PERMANECE", "mistico"), "Era El Que Permanece, una variante de Kang el Conquistador, el villano que viaja por el tiempo.", "permanece", "kang"),
        L(e_fig("kang_trono_pie", "LA GUERRA MULTIVERSAL", "mistico"), "Él les contó su secreto: hace mucho, sus propias variantes pelearon una guerra entre universos. Él la ganó, y desde entonces cuidaba una sola línea del tiempo.", "guerra", "línea"),
        L(e_revela("kang_sentado", "¿QUIÉN ES KANG?", "KANG", (180, 80, 255)), "En los cómics, Kang debutó en Avengers número ocho, en mil novecientos sesenta y cuatro, y conquistó siglos enteros.", "kang", "siglos"),
        L(e_dos("sylvie_espada", "kang_ht", "EL GOLPE", "doom", vs=True), "Él les ofreció un trato. Pero Sylvie no quiso escuchar… y lo mató.", "trato", "mató"),
        L(e_impacto("VIENEN SUS\nVARIANTES", (180, 80, 255), "mistico", fig="kang_dispara"), "Antes de morir, les advirtió: si él caía, vendrían sus otras variantes. Variantes mucho peores que él.", "advirtió", "peores"),
        L(e_impacto("NACE EL\nMULTIVERSO", VER, "doom"), "Y con ese golpe, la línea del tiempo se rompió en miles de ramas. Así nació el multiverso.", "ramas", "multiverso"),
    ]
    B["cap5"] = [
        L(e_capitulo(5, "EL TELAR TEMPORAL", (90, 200, 255), "azul"), "Capítulo cinco. El Telar Temporal.", "telar"),
        L(e_foto(5, chip_txt="EL TELAR TEMPORAL", mov=1, sacude=True), "En la temporada dos, de dos mil veintitrés, el problema fue el Telar Temporal, la máquina que convertía el tiempo en líneas ordenadas.", "telar", "máquina"),
        L(e_fig("mobius_pie", "SIN SALIDA", "rojo"), "Con tantas ramas nuevas, el Telar no aguantó. Iba a explotar y destruir todo.", "explotar", "destruir"),
        L(e_fig("mobius_baston", "EL EQUIPO", "rojo"), "Loki, Mobius, Sylvie y un nuevo técnico de la AVT, Ouroboros, interpretado por Ke Huy Quan, intentaron repararlo de todas las formas posibles.", "ouroboros", "repararlo"),
        L(e_fig("kang_ht", "VICTOR TIMELY", "mistico"), "Incluso buscaron a Victor Timely, otra variante de Kang que vivía en el siglo diecinueve, porque él había diseñado el Telar.", "timely", "diseñado"),
        L(e_dos("loki_avengers_pie", "mobius_corbata", "ESCENA POST CRÉDITOS", "rojo", chip_col=ORO), "De hecho, Timely ya se había visto antes: en la escena post créditos de Ant-Man y la Avispa: Quantumanía, Loki y Mobius lo observan dando una conferencia a principios del siglo veinte.", "timely", "quantumanía"),
        L(e_fig("loki_avengers_pie", "SALTA EN EL TIEMPO", "doom"), "Loki aprendió a saltar en el tiempo a voluntad, y lo intentó una y otra vez. Siglos de intentos para salvarlo.", "saltar", "siglos"),
        L(e_impacto("SIGLOS\nDE INTENTOS", (90, 200, 255), "azul", fig="loki_cubo"), "Estudió durante siglos. Aprendió física, ingeniería, todo. Y aun así, el Telar siempre explotaba.", "siglos", "explotaba"),
        L(e_narrador(), "Pero entendió algo muy duro: no había forma de arreglar la máquina. La única salida… era él mismo.", "duro", "mismo"),
    ]
    B["cap6"] = [
        L(e_capitulo(6, "EL SACRIFICIO", ORO, "doom"), "Capítulo seis. El sacrificio.", "sacrificio"),
        L(e_foto(5, chip_txt="DESTRUYE EL TELAR", mov=3), "Loki destruyó el Telar, caminó hasta el final del tiempo… y tomó todas las líneas del tiempo con sus propias manos.", "destruyó", "manos"),
        L(e_foto(4, chip_txt="EL TRONO", mov=1), "Se sentó en el trono, solo, para siempre. No por poder. Por sus amigos.", "trono", "amigos"),
        L(e_fig("mobius_pie", "UNA VIDA NUEVA", "rojo"), "Y gracias a ese sacrificio, Mobius pudo ir a conocer la vida normal que la AVT le había quitado.", "mobius", "vida"),
        L(e_foto(1, chip_txt="YGGDRASIL", mov=4), "Y las líneas del tiempo tomaron forma de un árbol gigante: Yggdrasil, el Árbol del Mundo de la mitología nórdica.", "yggdrasil", "árbol"),
        L(e_narrador(), "El último capítulo de la serie se llamó Propósito Glorioso, igual que el primero. Y Loki por fin encontró el suyo.", "propósito", "suyo"),
        L(e_impacto("12\nEPISODIOS", ORO, "doom"), "En total fueron doce episodios, en dos temporadas. Y para muchos fans, Loki es la mejor serie de Marvel.", "doce", "mejor"),
        L(e_narrador(), "Pero ojo, porque un final así en Marvel nunca es un final de verdad. Y Doomsday lo va a demostrar.", "final", "demostrar"),
        L(e_fig("loki_clasico_ht", "DE UN ÁRBOL A OTRO", "doom"), "¿Te acuerdas de que en su primer cómic estaba atrapado en un árbol? Sesenta años después, él mismo se convirtió en el árbol que sostiene todo.", "árbol", "sostiene"),
        L(e_impacto("EL DIOS DE\nLAS HISTORIAS", ORO, "doom", fig="loki_cetro"), "El villano que quería un trono, al final lo consiguió. Pero para salvar a todos.", "trono", "salvar"),
    ]
    B["cap7"] = [
        L(e_capitulo(7, "RUMBO A DOOMSDAY", VERDE, "doom"), "Capítulo siete. Rumbo a Doomsday.", "doomsday"),
        L(e_dos("kang_dispara", "doom_pie3", "DE KANG A DOOM", "doom", chip_col=VERDE), "Marvel tenía planeado que Kang fuera el gran villano de esta etapa. Pero cambió de planes: en la Comic-Con de dos mil veinticuatro anunció a Doctor Doom.", "kang", "doom"),
        L(e_fig("loki_avengers_pie", "CONFIRMADO", "doom"), "Y en marzo de dos mil veinticinco, Marvel confirmó que Tom Hiddleston vuelve como Loki en Avengers Doomsday.", "confirmó", "hiddleston"),
        L(e_fig("loki_cetro", "15 AÑOS COMO LOKI", "doom"), "Desde dos mil once, Hiddleston lleva quince años interpretando al personaje. Pocos actores han estado tanto tiempo en Marvel.", "quince", "marvel"),
        L(e_narrador(), "Hiddleston dijo que su historia con Loki todavía no ha terminado. Y si Loki sostiene todas las realidades… todo pasa por él.", "terminado", "realidades"),
        L(e_foto(1, chip_txt="TEORÍA", mov=2), "Una teoría de los fans: si Doom quiere controlar el multiverso, tarde o temprano tendrá que llegar al árbol de Loki. Pero eso, por ahora, es solo una teoría.", "teoría", "árbol"),
        L(e_dos("loki_cetro", "doom_trono", "¿QUÉ HARÁ DOOM?", "doom", vs=True), "Imagina esto: el hombre que quiere ser Dios frente al dios que sostiene el multiverso. ¿Doom intentará quitarle el trono?", "dios", "trono"),
        L(e_impacto("18 DE\nDICIEMBRE", VERDE, "doom", fig="doom_trono"), "Lo descubriremos el dieciocho de diciembre de dos mil veintiséis, cuando llegue Avengers Doomsday a los cines.", "dieciocho", "cines"),
    ]
    B["cierre"] = [
        L(e_narrador(), "¿Mi opinión? Loki tiene uno de los mejores arcos de Marvel. Pasó de villano a dios… por elegir a sus amigos.", "opinión", "amigos"),
        L(e_dos("loki_thor2011", "loki_avengers_pie", "¿VILLANO O HÉROE?", "doom", vs=True), "Y te pregunto: ¿prefieres al Loki villano o al Loki héroe? Te leo en los comentarios.", "villano", "comentarios"),
        L(e_estrellas_l("¿EL MEJOR ARCO DE MARVEL?", 5), "¿Mi nota? Cinco de cinco.", "cinco"),
        L(e_grupo(["sylvie_pie", "mobius_pie", "kang_trono_pie"], "COMICS-STORE.COM.CO", "doom", ORO), "Y si quieres estas figuras, como Sylvie, Mobius o Kang, las encuentras en Comics Store: comics store punto com punto co.", "sylvie", "kang"),
        L(e_continuara_l(), "En el próximo capítulo: God Emperor Doom, el villano que se convirtió en Dios. Continuará…", "doom", "continuará"),
        L(e_cta_l(), "Comenta LOKI si quieres el capítulo ocho, suscríbete y activa la campanita. ¡Nos vemos en el próximo video!", "loki"),
    ]
    return B

FOTO_AMB_L = {1: "cosmos+magia", 2: "maquina", 3: "viento+cosmos", 4: "magia", 5: "maquina+explosion"}
FOTO_CLIMA_L = {1: None, 2: None, 3: "viento", 4: None, 5: "explosion"}
CLAVE_AMB_L = [("thanos", "impacto"), ("teseracto", "magia"), ("hulk", "impacto"), ("doom", "magia"), ("kang", "maquina")]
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
    for k in ("intro", "cap1", "cap2", "cap3", "cap4", "cap5", "cap6", "cap7", "cierre"): esc += B[k]
    esc = preparar(esc)
    re_ = [i for i, e in enumerate(esc) if e[0].__name__ == "narrador" and i > 0]
    return esc, re_

def _short(gancho, tramo):
    gancho[0].amb = "impacto+magia"
    return [gancho] + tramo + [L(e_cta_l(youtube=True), "Comenta LOKI, y mira la historia completa en nuestro canal de YouTube.", "loki", "youtube")]

def guion_short(n):
    esc, _ = guion_yt()
    if n == 1: return _short(L(e_impacto("DE VILLANO\nA DIOS", VER, "doom", fig="loki_cetro"), "Loki pasó de villano… a dios.", "dios"),
                             _tramo(esc, "En Los Vengadores, de dos mil doce", "Pero no lo era.") + _tramo(esc, "Loki destruyó el Telar", "¿Te acuerdas de que"))
    if n == 2: return _short(L(e_impacto("EL ÁRBOL QUE\nSOSTIENE TODO", VER, "doom", fig="loki_clasico_ht"), "Su historia empezó en un árbol… y terminó siendo uno.", "árbol"),
                             _tramo(esc, "En Marvel apareció en octubre", "Loki es hijo de Laufey") + _tramo(esc, "Loki destruyó el Telar", "El villano que quería un trono"))
    if n == 3: return _short(L(e_impacto("LOKI EN\nDOOMSDAY", VERDE, "doom", fig="loki_avengers_pie"), "Loki vuelve en Avengers Doomsday. ¿Qué papel tendrá?", "doomsday"),
                             _tramo(esc, "Loki destruyó el Telar", "Y las líneas del tiempo") + _tramo(esc, "Marvel tenía planeado que Kang", "¿Mi opinión?"))
    if n == 4: return _short(L(e_impacto("LOKI CREÓ A LOS\nVENGADORES", ORO, "azul", fig="loki_clasico"), "Sin Loki, los Vengadores nunca se habrían formado.", "vengadores"),
                             _tramo(esc, "Y aquí viene lo más loco", "Con los años murió") + _tramo(esc, "En dos mil once llegó Thor", "Y terminó estrellado"))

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
