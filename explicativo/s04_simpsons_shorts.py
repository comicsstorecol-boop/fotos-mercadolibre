"""10 shorts de datos curiosos de Los Simpson (fórmula explicador vectorial + figuras de Fernando).
FORMATO=vertical python3 s04_simpsons_shorts.py <tema> out.mp4      (HOJA=1 -> hoja de revisión)
Temas: moe homero cbg milhouse radioactivo planta krusty apu burns flanders
Figuras: biblioteca/figuras/simpsons · Fondos: biblioteca/fondos/simpsons (01..30, ver s01_simpsons.py)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); BIB = os.path.join(AQUI, "..", "biblioteca")
os.environ.setdefault("FIG_DIR", os.path.join(BIB, "figuras", "simpsons"))
os.environ.setdefault("IMG_DIR", os.path.join(BIB, "fondos", "simpsons"))
import s01_simpsons as S1
from s01_simpsons import *
from s01_simpsons import _amb
from teoria_figuras import _fig
import efectos_vector as EV
from PIL import ImageOps

PRON = dict(PRON); PRON.update({w.lower(): ("es", v) for w, v in {
    "Szyslak": "síslak", "Pacino": "pachíno", "Jeff": "yef", "Albertson": "álbertson", "Nixon": "níxon", "Milhous": "mílhaus",
    "Mussolini": "musolíni", "Van": "van", "Houten": "jáuten", "Pamela": "pámela", "Hayden": "jéiden", "Butterfinger": "báterfinguer",
    "Radioactive": "radioáktiv", "Man": "man", "Fallout": "fólaut", "Boy": "boi", "Bongo": "bongo", "Martin": "mártin",
    "Trojan": "tróyan", "Castellaneta": "castelanéta", "Hari": "jári", "Kondabolu": "kondabólu", "Problem": "próblem", "with": "uid",
    "the": "de", "Forbes": "forbs", "Harry": "jári", "Shearer": "shírer", "Street": "estrít", "Android's": "ándroids", "Dungeon": "dányen",
    "Richard": "ríchard", "Comic": "cómic", "Book": "buk", "Guy": "gai", "Worst": "uorst", "Episode": "épisod", "Ever": "éver"}.items()})
VSUB = {"moe": ((255, 170, 60), (90, 200, 255)), "homero": ((255, 220, 40), (90, 200, 255)), "cbg": ((60, 255, 140), (255, 220, 40)),
        "milhouse": ((90, 200, 255), (255, 120, 190)), "radioactivo": ((120, 255, 60), (255, 220, 40)), "planta": ((120, 255, 60), (255, 220, 40)),
        "krusty": ((255, 80, 120), (90, 200, 255)), "apu": ((255, 170, 60), (60, 255, 140)), "burns": ((120, 255, 60), (255, 220, 40)),
        "flanders": ((90, 255, 160), (255, 120, 190))}

def _fit(txt, base=100, ancho=940):
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = d0.textlength(txt, font=F(base)) + 16
    return int(base * min(1, ancho / w))

def billete(w=260):
    im = Image.new("RGBA", (w, int(w * .5)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); h = im.height
    d.rounded_rectangle((2, 2, w - 3, h - 3), int(h * .12), fill=(70, 160, 80, 255), outline=(20, 80, 30, 255), width=max(2, w // 60))
    d.ellipse((w * .38, h * .18, w * .62, h * .82), fill=(150, 220, 150, 255)); d.text((w / 2, h / 2), "$", font=F(int(h * .5)), fill=(20, 80, 30, 255), anchor="mm")
    return im

def radiar(img, k):
    if k <= .01: return img
    a = img.getchannel("A"); lum = ImageOps.autocontrast(img.convert("L"))
    v = ImageOps.colorize(lum, (0, 40, 0), (210, 255, 120), mid=(60, 220, 40)).convert("RGBA")
    out = Image.blend(img, v, min(.75, .65 * k)); out.putalpha(a); return out

def _figs(c, t, figs, alto, fx_k=0, fx=None):
    figs = [f for f in figs if f]
    if not figs: return
    n = len(figs); xs = [W / 2] if n == 1 else [W * .29, W * .71]
    for i, (fig, x) in enumerate(zip(figs, xs)):
        h = h_fit(fig, FH * alto * (1 if n == 1 else .9), W * (.8 if n == 1 else .44))
        if fx in ("calor", "radiacion") and fx_k > .01:
            im = _fig(fig, int(h)); im = (EV.calentar if fx == "calor" else radiar)(im, fx_k)
            col = (255, 120, 40) if fx == "calor" else (120, 255, 60)
            glow(c, x, PISO - h * .5, h * .55, col, int(170 * fx_k)); c.alpha_composite(im, (int(x - im.width / 2), int(PISO - h)))
        else:
            figura(c, fig, x, PISO, h, t, "sube" if n == 1 else ("izq" if i == 0 else "der"), col=AMARILLO, retraso=.15 * i)

def E(n, figs=(), grande=None, chip_txt=None, valor=None, unidad="", miles=True, fx=None, mood=None, mov=1, col=AMARILLO, alto=1.0, icono=None, total=0):
    """Escena genérica: fondo vivo + figura(s) + número/título/chip + efecto opcional."""
    figs = [figs] if isinstance(figs, str) else list(figs or [])
    def f(t, d):
        if fx == "mosaico":
            c = Image.new("RGBA", (W, H), (20, 26, 20, 255)); EV.mosaico(c, t, .1, icono, total, W, H, d * .7)
            c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(110 * MV.tween(t, d * .55, .4)))))
        else:
            c, cam = fondo_vivo(n, t, d, mov, prof=bool(figs), z=(1.1, 1.0) if fx else (1.0, 1.08))
            c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 55)))
            k = MV.tween(t, .3, d * .75, "p2_in") if fx in ("calor", "radiacion") else 0
            _figs(c, t, figs, alto, k, fx)
            if fx == "calor": EV.vapor(c, t, W / 2, PISO - FH * .85, 260, int(160 * k))
            if fx == "radiacion": EV.ondas(c, t, W / 2, PISO - FH * .5, (120, 255, 60)); EV.rayos_electricos(c, t, W * .7, H * .33, 220, (150, 255, 120))
            if fx == "alerta": EV.anillo_carga(c, t, .2, W / 2, PISO - FH * .5, FH * .5, col=(255, 70, 70), dur=d * .8)
            if fx == "igual": e = MV.entrada(t, .6, "golpe"); texto(c, "=", W / 2, PISO - FH * .45, int(170 * e["escala"]), (255, 255, 255), alpha=e["alpha"], glow_col=col, stroke=8)
        if valor is not None: EV.contador_chip(c, t, .35, W / 2, H * .2, valor, unidad, 108, col=col, miles=miles)
        if grande: e = MV.entrada(t, .25, "golpe"); texto(c, grande, W / 2, H * .2, int(_fit(grande) * e["escala"]), (255, 255, 255), alpha=e["alpha"], glow_col=col, stroke=8)
        if chip_txt: chip(c, chip_txt, W / 2, H * .285, ORO if col != ORO else ROSA, 40, MV.tween(t, .8, .3, "back_out"))
        out = vineta(c, 140) or c
        return shake(out, t, 7 * max(0., 1 - t / .9)) if (grande and n and fx != "mosaico" and t < 1) else out
    return _amb(S("dato", f), n if fx != "mosaico" else 30, mood or ("tension" if fx in ("calor", "radiacion", "alerta") else None))

def CTA(fig, palabra, col=AMARILLO):
    def f(t, d):
        c, cam = fondo_vivo(30, t, d, 0, prof=True)
        figura(c, fig, W / 2, PISO, h_fit(fig, FH * .72, W * .7), t, "sube", col=col)
        caja_comentario(c, t, palabra, x=W / 2, y=H * .2, col=col)
        chip(c, "LOS SIMPSON COMPLETO EN YOUTUBE", W / 2, H * .3, ROJO, 38, MV.tween(t, 1.6, .3), (40, 6, 10))
        barra_suscribir(c, t, x=W / 2, y=H * .9, inicio=2.0)
        return vineta(c, 130) or c
    return _amb(S("cta", f), 30, "epico")

CIERRE = "La historia completa de Los Simpson está en nuestro canal de YouTube."
TEMAS = {
 "moe": lambda: [
  L(E(28, "moe_brazos", "¿DE QUIÉN ES ESTA VOZ?", mood="misterio"), "La voz de Moe es la imitación de una estrella de Hollywood. ¿Adivinas de quién?", "voz", "hollywood"),
  L(E(16, "moe_telefono", None, "AL PACINO · TARDE DE PERROS", 1975, "", miles=False), "Hank Azaria hizo su prueba imitando a Al Pacino joven, el de la película Tarde de perros.", "pacino", "perros"),
  L(E(16, "moe_s7", "MÁS RASPOSA"), "Los productores le pidieron que la hiciera más rasposa… y así nació Moe.", "rasposa", "moe"),
  L(E(8, "moe_brazos", "SU PRIMERA VOZ", "HANK AZARIA"), "Moe fue la primera voz que Azaria hizo en Los Simpson. Después vinieron Wiggum, Apu y muchos más.", "primera", "más"),
  L(E(8, "moe_s7", None, "DESDE EL PRIMER CAPÍTULO", 1989, "", miles=False), "Y está en la serie desde el primer capítulo, en mil novecientos ochenta y nueve.", "primer", "nueve"),
  L(E(28, "moe_telefono", "¡RING, RING!", "LAS BROMAS DE BART", fx="alerta"), "¿Su castigo eterno? Las llamadas de broma de Bart, preguntando por nombres que suenan a groserías.", "llamadas", "groserías"),
  L(CTA("moe_brazos", "MOE"), "¿Ya escuchas a Al Pacino cuando habla Moe? Comenta MOE. " + CIERRE, "pacino", "youtube")],
 "homero": lambda: [
  L(E(21, "homer_clasico", "¿POR QUÉ HOMERO?", mood="misterio"), "Homero se llama así por una persona real. Y la historia es más loca de lo que crees.", "real", "loca"),
  L(E(4, "homer_corbata", "HOMER GROENING", "EL PAPÁ DE MATT GROENING"), "Matt Groening le puso Homero por su propio papá, Homer Groening.", "papá", "groening"),
  L(E(4, "homer_capa", "SU HIJO: HOMER", "EL NOMBRE NO SIGNIFICABA NADA"), "Y para demostrar que el nombre no significaba nada… le puso Homero a su propio hijo.", "demostrar", "hijo"),
  L(E(26, "homer_funko", "SIMP = SIMPLÓN"), "¿Y por qué Simpson? Porque tiene la palabra simp, que en inglés es simplón.", "simpson", "simplón"),
  L(E(16, "homer_astronauta", "¡D'OH!", "EN EL GUION: GRUÑIDO DE MOLESTIA"), "Su famoso D'oh, en el guion, solo dice: gruñido de molestia.", "guion", "molestia"),
  L(E(9, "homer_dona", None, "DICCIONARIO OXFORD", 2001, "", miles=False), "Y desde dos mil uno, D'oh está en el diccionario Oxford.", "dos", "oxford"),
  L(CTA("homer_rey", "HOMERO"), "¿Cuál es tu frase favorita de Homero? Comenta HOMERO. " + CIERRE, "frase", "youtube")],
 "cbg": lambda: [
  L(E(30, "cbg", "¿CÓMO SE LLAMA?", mood="misterio", col=VERDE), "¿Sabías que el señor de la tienda de cómics de Los Simpson sí tiene nombre?", "cómics", "nombre"),
  L(E(30, "cbg2", None, "TRES HOMBRES Y UN CÓMIC", 1991, "", miles=False, col=VERDE), "Apareció en mil novecientos noventa y uno, en el capítulo Tres hombres y un cómic.", "noventa", "cómic"),
  L(E(18, "cbg", "JEFF ALBERTSON", "REVELADO EN 2005", col=VERDE), "Durante años nadie dijo su nombre. Hasta que en dos mil cinco reveló que se llama Jeff Albertson.", "años", "albertson"),
  L(E(15, "cbg2", "WORST. EPISODE. EVER.", "PEOR EPISODIO DE LA HISTORIA", col=VERDE), "Su frase, peor episodio de la historia, se inspiró en un fan real que criticaba cada capítulo en internet.", "frase", "internet"),
  L(E(18, "cbg", "¡ANTES DE VERLO!", fx="alerta", col=VERDE), "Y lo escribía minutos después de cada estreno… y a veces, antes de que saliera.", "minutos", "saliera"),
  L(E(30, ["cbg2", "fallout_boy"], "ANDROID'S DUNGEON", "SU TIENDA DE CÓMICS", col=VERDE), "Su tienda se llama El calabozo del androide. Como la nuestra… pero con peor atención.", "calabozo", "atención"),
  L(CTA("cbg", "CÓMICS", VERDE), "¿Conoces a alguien igualito a él? Comenta CÓMICS. " + CIERRE, "igualito", "youtube")],
 "milhouse": lambda: [
  L(E(24, "milhouse", "UN PRESIDENTE", mood="misterio", col=CIELO), "El nombre de Milhouse viene de un presidente de Estados Unidos.", "milhouse", "presidente"),
  L(E(9, "milhouse_squishee", "EL PEOR NOMBRE", "PARA UN NIÑO", col=CIELO), "Matt Groening buscó el nombre más desafortunado que podía tener un niño.", "nombre", "niño"),
  L(E(24, "milhouse", "MILHOUS", "RICHARD MILHOUS NIXON", col=CIELO), "Y escogió Milhous, el segundo nombre del presidente Richard Nixon.", "milhous", "nixon"),
  L(E(22, "milhouse_squishee", "MUSSOLINI", "MILHOUSE MUSSOLINI VAN HOUTEN", col=CIELO), "¿Y su segundo nombre? Mussolini. Se llama Milhouse Mussolini Van Houten.", "mussolini", "houten"),
  L(E(9, "milhouse", None, "NACIÓ EN UN COMERCIAL", 1988, "", miles=False, col=CIELO), "Nació en un comercial de chocolatinas en mil novecientos ochenta y ocho, antes de tener serie propia.", "comercial", "ocho"),
  L(E(24, "milhouse_squishee", None, "PAMELA HAYDEN · SU VOZ", 35, "años", col=CIELO), "Pamela Hayden le dio la voz durante treinta y cinco años, hasta retirarse en dos mil veinticinco.", "treinta", "veinticinco"),
  L(CTA("milhouse", "MILHOUSE", CIELO), "¿Bart o Milhouse? Comenta MILHOUSE. " + CIERRE, "milhouse", "youtube")],
 "radioactivo": lambda: [
  L(E(30, "fallout_boy", "¡CÓMICS DE VERDAD!", mood="epico", col=VERDE), "El superhéroe favorito de Bart tiene cómics de verdad.", "superhéroe", "verdad"),
  L(E(18, "bartman", "RADIOACTIVE MAN", "PRIMERA TEMPORADA", col=VERDE), "Radioactive Man apareció por primera vez en la portada de un cómic, en la primera temporada.", "radioactive", "temporada"),
  L(E(18, ["milhouse", "bart_patineta"], "#1", "TRES HOMBRES Y UN CÓMIC", col=VERDE), "Bart, Milhouse y Martin juntaron su plata para comprar el número uno… y terminaron peleando.", "número", "peleando"),
  L(E(12, "fallout_boy", "¡BOMBA ATÓMICA!", "SU COMPAÑERO: FALLOUT BOY", fx="radiacion", col=VERDE), "Ganó sus poderes sobreviviendo a una bomba atómica. Y su compañero es Fallout Boy.", "atómica", "boy"),
  L(E(30, "cbg", None, "BONGO COMICS · LA VIDA REAL", 1994, "", miles=False, col=VERDE), "En la vida real, Bongo Comics empezó a publicar sus cómics en mil novecientos noventa y cuatro.", "real", "cuatro"),
  L(E(15, "cbg2", "#1000", "UNO DE SUS NÚMEROS", col=VERDE), "Y uno de sus números salió marcado como el número mil… de broma.", "mil", "broma"),
  L(E(10, "milhouse", "¡FALLOUT BOY!", "LA PELÍCULA EN SPRINGFIELD", col=VERDE), "Y cuando filmaron la película en Springfield, escogieron a Milhouse como Fallout Boy.", "película", "boy"),
  L(CTA("fallout_boy", "RADIOACTIVO", VERDE), "¿Comprarías ese cómic? Comenta RADIOACTIVO. " + CIERRE, "cómic", "youtube")],
 "planta": lambda: [
  L(E(23, "homer_clasico", "¿EXISTE?", mood="misterio", col=VERDE), "La planta nuclear donde trabaja Homero se inspira en una planta de verdad.", "planta", "verdad"),
  L(E(5, "burns", "TROJAN", "OREGÓN · CERCA DE PORTLAND", col=VERDE), "Es la planta Trojan, cerca de Portland, la ciudad de Matt Groening.", "trojan", "groening"),
  L(E(23, "lenny_carl", "LA ÚNICA", "PLANTA NUCLEAR COMERCIAL DE OREGÓN", col=VERDE), "Fue la única planta nuclear comercial que tuvo el estado de Oregón.", "única", "oregón"),
  L(E(5, "smithers", None, "FUNCIONÓ HASTA 1993", 1976, "", miles=False, col=VERDE), "Empezó a producir energía en mil novecientos setenta y seis, y cerró en mil novecientos noventa y tres.", "setenta", "tres"),
  L(E(23, "homer_corbata", "SECTOR 7G", "INSPECTOR DE SEGURIDAD", fx="radiacion", col=VERDE), "Homero trabaja en el sector siete G… como inspector de seguridad.", "siete", "seguridad"),
  L(E(5, "homer_clasico", "NO CALIFICADO", "SEGÚN LOS INSPECTORES", fx="alerta", col=VERDE), "Y en un capítulo, los inspectores dijeron que no estaba calificado para su propio trabajo.", "inspectores", "trabajo"),
  L(E(23, "burns_busto", "¡HASTA EL GOBIERNO!", "DEPARTAMENTO DE ENERGÍA DE EE. UU.", col=VERDE), "Hasta el Departamento de Energía de Estados Unidos escribió lo que Los Simpson hacen mal con lo nuclear.", "energía", "nuclear"),
  L(CTA("homer_corbata", "PLANTA", VERDE), "¿Dejarías a Homero cuidando tu planta? Comenta PLANTA. " + CIERRE, "homero", "youtube")],
 "krusty": lambda: [
  L(E(1, "krusty_s7", "¿KRUSTY ES HOMERO?", mood="misterio", col=ROSA), "Krusty y Homero se parecen demasiado… y no es casualidad.", "parecen", "casualidad"),
  L(E(1, ["krusty_s7", "homer_clasico"], None, "MISMO DISEÑO", fx="igual", col=ROSA), "Matt Groening diseñó a Krusty como Homero con maquillaje de payaso.", "diseñó", "payaso"),
  L(E(1, "krusty_bata", "EL PLAN SECRETO", col=ROSA), "La idea original era esta: Bart adora a un payaso de televisión… que en secreto es su propio papá.", "payaso", "papá"),
  L(E(26, ["homer_clasico", "krusty_s7"], None, "+ PELO + MECHÓN", fx="igual", col=ROSA), "Groening lo dijo: Krusty es solo Homero con más pelo y un mechón en la cabeza.", "homero", "mechón"),
  L(E(17, "krusty_busto", "MUY COMPLICADO", "POR ESO LO DESCARTARON", col=ROSA), "Pero al principio iban tan rápido que les pareció muy complicado… y lo descartaron.", "rápido", "descartaron"),
  L(E(16, ["krusty_s7", "homer_corbata"], "LA MISMA VOZ", "DAN CASTELLANETA", col=ROSA), "Y un detalle: los dos tienen la misma voz, la de Dan Castellaneta.", "misma", "castellaneta"),
  L(CTA("krusty_s7", "KRUSTY", ROSA), "¿Te diste cuenta antes? Comenta KRUSTY. " + CIERRE, "cuenta", "youtube")],
 "apu": lambda: [
  L(E(25, "apu", "¿QUÉ PASÓ CON APU?", mood="misterio", col=NARANJA), "¿Por qué Apu dejó de hablar en Los Simpson?", "apu", "hablar"),
  L(E(25, "lego_kwik_e_mart", None, "EL DUEÑO DEL KWIK-E-MART", 1990, "", miles=False, col=NARANJA), "Apu atendía el Kwik-E-Mart desde mil novecientos noventa.", "kwik-e-mart", "noventa"),
  L(E(16, "apu_manos", "HANK AZARIA", "UN ACTOR BLANCO", col=NARANJA), "Su voz la hacía Hank Azaria, un actor blanco imitando un acento de la India.", "azaria", "india"),
  L(E(17, "apu", None, "THE PROBLEM WITH APU", 2017, "", miles=False, col=NARANJA), "En dos mil diecisiete, el comediante Hari Kondabolu estrenó el documental The Problem with Apu.", "diecisiete", "apu"),
  L(E(25, "apu_manos", "ESTEREOTIPOS", "LA CRÍTICA DEL DOCUMENTAL", col=NARANJA), "El documental decía que Apu reforzaba estereotipos de las personas del sur de Asia.", "estereotipos", "asia"),
  L(E(17, "apu", "SU ÚLTIMA FRASE", "TEMPORADA 29 · OCTUBRE 2017", col=NARANJA), "Su última frase salió en el estreno de la temporada veintinueve, en octubre de dos mil diecisiete.", "última", "diecisiete"),
  L(E(16, "apu_manos", None, "AZARIA DEJA LA VOZ", 2020, "", miles=False, col=NARANJA), "Y en enero de dos mil veinte, Azaria anunció que no volvería a hacer su voz.", "veinte", "voz"),
  L(CTA("apu", "APU", NARANJA), "¿Qué opinas: debería volver? Comenta APU. " + CIERRE, "volver", "youtube")],
 "burns": lambda: [
  L(E(17, "burns", "¿CUÁNTO TIENE?", mood="misterio", col=VERDE), "¿Cuánta plata tiene el señor Burns? La revista Forbes hizo la cuenta.", "plata", "forbes"),
  L(E(17, "burns_busto", None, "SEGÚN FORBES", 16800, "millones USD", col=VERDE), "Forbes llegó a calcular su fortuna en dieciséis mil ochocientos millones de dólares.", "dieciséis", "dólares"),
  L(E(0, None, None, None, 1300, "millones USD", fx="mosaico", icono=billete(), total=1300, col=VERDE), "Hoy la cifra que más se repite es mil trescientos millones.", "trescientos", "millones"),
  L(E(15, "burns_osito", None, "¡FUERA DEL CAMPAMENTO DE MULTIMILLONARIOS!", 996, "millones", col=VERDE), "Una vez bajó a novecientos noventa y seis millones… y lo sacaron del campamento de multimillonarios.", "noventa", "multimillonarios"),
  L(E(5, "burns", None, "EN OTRO CAPÍTULO: 81", 104, "años", col=VERDE), "¿Su edad? En un capítulo dice que tiene ochenta y uno. En otros, ciento cuatro.", "edad", "cuatro"),
  L(E(23, ["burns_busto", "smithers"], "EXCELENTE…", "CON LOS DEDOS JUNTOS", col=VERDE), "Y su frase eterna, excelente, la dice despacio… juntando las puntas de los dedos.", "excelente", "dedos"),
  L(CTA("burns", "EXCELENTE", VERDE), "¿Qué harías con su fortuna? Comenta EXCELENTE. " + CIERRE, "fortuna", "youtube")],
 "flanders": lambda: [
  L(E(3, "flanders_saluda", "¡HOLA, VECINILLO!", mood="alegre", col=VERDE), "Flanders se llama así por una calle de verdad.", "flanders", "verdad"),
  L(E(22, "flanders", "FLANDERS STREET", "PORTLAND · OREGÓN", col=VERDE), "Su apellido viene de Flanders Street, en Portland, la ciudad de Matt Groening.", "street", "groening"),
  L(E(3, "flanders_saluda", "SOLO UN VECINO", "AL QUE HOMERO ENVIDIABA", col=VERDE), "Al principio iba a ser solo un vecino buena gente al que Homero envidiaba.", "vecino", "envidiaba"),
  L(E(29, "flanders", "VOZ MUY DULCE", "HARRY SHEARER", col=VERDE), "Pero la voz de Harry Shearer sonó tan dulce que decidieron volverlo cristiano.", "dulce", "cristiano"),
  L(E(21, "flanders_saluda", "FLANDERIZACIÓN", "UNA PALABRA NUEVA", col=VERDE), "Su fanatismo creció tanto que nació una palabra: flanderización, cuando un personaje se vuelve una caricatura de sí mismo.", "flanderización", "mismo"),
  L(E(23, "flanders_diablo", "¡EL DIABLO!", "ESPECIAL DE NOCHE DE BRUJAS", fx="calor", col=ROJO), "Y en un especial de terror… el buen Flanders resultó ser el mismísimo diablo.", "terror", "diablo"),
  L(CTA("flanders_diablo_busto", "FLANDERS", VERDE), "¿Lo querrías de vecino? Comenta FLANDERS. " + CIERRE, "vecino", "youtube")],
}

if __name__ == "__main__":
    tema, out = sys.argv[1], sys.argv[2]; esc = preparar(TEMAS[tema]())
    if os.environ.get("HOJA"):
        fr = [e[0](t, 4.0).convert("RGB").resize((W // 6, H // 6)) for e in esc for t in (1.2, 3.5)]
        cols = 8; sh = Image.new("RGB", (fr[0].width * cols, fr[0].height * ((len(fr) + cols - 1) // cols)))
        [sh.paste(im, ((i % cols) * fr[0].width, (i // cols) * fr[0].height)) for i, im in enumerate(fr)]; sh.save(out); sys.exit()
    render(esc, out, musica="sitcom", pron=PRON, estilo="neon", colores=VSUB[tema], formato="vertical", y_sub=250)
