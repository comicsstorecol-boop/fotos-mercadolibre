"""10 shorts de datos de Homero (fórmula de las donas: pregunta → contador → comparación → mosaico → peligro → CTA).
FORMATO=vertical python3 s05_homero10.py <tema> out.mp4   (HOJA=1 -> hoja)
Temas: iq trabajos auto astronauta besharps doh pelo plow queso cerebro"""
import os, sys
sys.argv_backup = list(sys.argv)
import s04_simpsons_shorts as S4
from s04_simpsons_shorts import *
from teoria_figuras import _fig

PRON = dict(S4.PRON); PRON.update({w.lower(): ("es", v) for w, v in {
    "HOMR": "jómer", "Dimoxinil": "dimoxinil", "Karl": "karl", "Miami": "maiámi", "Vice": "vais", "Plow": "pláu", "Mister": "míster",
    "Ronstadt": "rónstat", "Adam": "ádam", "West": "uest", "Buzz": "bas", "Aldrin": "óldrin", "Be": "bi", "Sharps": "sharps",
    "George": "yorch", "Harrison": "járison", "Dapper": "dáper", "Dans": "dans", "Disneylandia": "disnilandia", "Herb": "jerb",
    "Powell": "páuel", "Rosebud": "rósbad", "Hibbert": "jíbert", "Drederick": "drédrik", "Tatum": "téitum", "Nein": "nain", "King": "king",
    "Linda": "linda"}.items()})
AM, CI = AMARILLO, CIELO

def queso(w=200):
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w - 5, w - 5), w // 14, fill=(255, 196, 40, 255), outline=(220, 140, 20, 255), width=max(2, w // 40))
    d.polygon([(w * .62, w - 5), (w - 5, w - 5), (w - 5, w * .62)], fill=(245, 170, 30, 255)); return im

def crayon(w=240, col=(240, 70, 60)):
    im = Image.new("RGBA", (w, w // 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); h = im.height
    d.rounded_rectangle((h * .4, 4, w - 6, h - 4), h // 5, fill=col + (255,))
    d.polygon([(h * .45, 4), (2, h / 2), (h * .45, h - 4)], fill=tuple(max(0, c - 60) for c in col) + (255,))
    d.rectangle((w * .45, 4, w * .7, h - 4), fill=(30, 30, 30, 200)); return im

def burbuja(w=260, txt="D'OH!"):
    im = Image.new("RGBA", (w, int(w * .75)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); h = im.height
    d.ellipse((4, 4, w - 5, h * .78), fill=(255, 255, 255, 255), outline=(30, 30, 30, 255), width=max(3, w // 45))
    d.polygon([(w * .25, h * .66), (w * .12, h - 3), (w * .42, h * .74)], fill=(255, 255, 255, 255), outline=(30, 30, 30, 255))
    d.text((w / 2, h * .4), txt, font=F(int(h * .32)), fill=(230, 40, 40, 255), anchor="mm"); return im

def mini(fig, w=200):
    im = _fig(fig, w); return im

CIERRE = S4.CIERRE
TEMAS = {
 "iq": lambda: [
  L(E(7, "homer_clasico", "¿POR QUÉ ES ASÍ?", mood="misterio"), "¿Por qué Homero es tan… Homero? Unos médicos encontraron la respuesta.", "homero", "respuesta"),
  L(E(7, "homer_corbata", None, "EL IQ DE HOMERO", 55, "de IQ"), "En el capítulo HOMR, su coeficiente intelectual es de apenas cincuenta y cinco.", "cincuenta", "cinco"),
  L(E(0, None, None, None, 16, "crayones", fx="mosaico", icono=crayon(), total=16), "¿La razón? De niño se metió dieciséis crayones en la nariz… y uno nunca salió.", "dieciséis", "salió"),
  L(E(7, "homer_clasico", "¡UN CRAYÓN EN EL CEREBRO!", "DESDE LOS 6 AÑOS", fx="alerta"), "Ese crayón quedó atascado en su cerebro desde los seis años.", "crayón", "años"),
  L(E(9, "homer_corbata", None, "+50 PUNTOS", 105, "de IQ", col=CI), "Se lo sacaron… y su coeficiente subió cincuenta puntos, hasta ciento cinco.", "cincuenta", "cinco"),
  L(E(24, ["homer_corbata", "lisa_libros"], "POR FIN, CON LISA", col=CI), "Por fin pudo entenderse con Lisa.", "fin", "lisa"),
  L(E(28, ["moe_brazos", "homer_clasico"], "¡QUE LO VUELVAN A PONER!", "LO HIZO MOE, SIN LICENCIA", fx="alerta"), "Pero ser inteligente lo hizo infeliz… y Moe, sin licencia de médico, le volvió a meter el crayón.", "infeliz", "crayón"),
  L(CTA("homer_clasico", "CRAYÓN"), "¿Tú te sacarías el crayón? Comenta CRAYÓN. " + CIERRE, "crayón", "youtube")],
 "trabajos": lambda: [
  L(E(17, "homer_corbata", "¿CUÁNTOS TRABAJOS?", mood="misterio"), "¿Cuántos trabajos ha tenido Homero? La cifra es una locura.", "trabajos", "locura"),
  L(E(0, None, None, None, 188, "trabajos", fx="mosaico", icono=mini("homer_clasico"), total=188), "Según Matt Groening, en los primeros cuatrocientos capítulos tuvo ciento ochenta y ocho trabajos.", "cuatrocientos", "ocho"),
  L(E(6, "homer_clasico", None, "UNO NUEVO CADA 2 CAPÍTULOS", 400, "capítulos"), "Eso es, más o menos, un trabajo nuevo cada dos capítulos.", "nuevo", "dos"),
  L(E(27, "homer_astronauta", "¡ASTRONAUTA!", "BOXEADOR · MASCOTA · CRÍTICO DE COMIDA", col=CI), "Ha sido astronauta, boxeador, mascota y hasta crítico de comida.", "astronauta", "comida"),
  L(E(29, "homer_rey", "¡ALCALDE!", "Y GUARDAESPALDAS DEL ALCALDE"), "También fue alcalde… y guardaespaldas del alcalde.", "alcalde", "alcalde"),
  L(E(5, "homer_corbata", "SIEMPRE VUELVE", "A LA PLANTA NUCLEAR", fx="radiacion", col=VERDE), "Pero, pase lo que pase, siempre vuelve a la planta nuclear.", "siempre", "nuclear"),
  L(E(15, "homer_capa", None, "Y LA SERIE SIGUE", 200, "y contando"), "Y como la serie sigue, la cuenta ya pasa de doscientos.", "sigue", "doscientos"),
  L(CTA("homer_corbata", "TRABAJO"), "¿Cuál fue su mejor trabajo? Comenta TRABAJO. " + CIERRE, "mejor", "youtube")],
 "auto": lambda: [
  L(E(22, "homer_clasico", "EL CARRO DE HOMERO", mood="misterio"), "Homero diseñó un carro… y quebró a una empresa entera.", "diseñó", "entera"),
  L(E(17, "homer_corbata", None, "SU MEDIO HERMANO HERB", 1991, "", miles=False), "En mil novecientos noventa y uno conoce a su medio hermano Herb, dueño de la fábrica Powell.", "hermano", "powell"),
  L(E(20, "homer_corbata", "EL CARRO DEL HOMBRE PROMEDIO"), "Herb le pide que diseñe el carro para el estadounidense promedio.", "diseñe", "promedio"),
  L(E(20, "homer_rey", None, "\"THE HOMER\"", 82000, "dólares", col=VERDE), "Resultado: The Homer, un carro de ochenta y dos mil dólares.", "homer", "dólares"),
  L(E(0, None, None, None, 82, "fajos de $1.000", fx="mosaico", icono=S4.billete(), total=82, col=VERDE), "Eso son ochenta y dos fajos de mil dólares… por un solo carro.", "fajos", "carro"),
  L(E(20, "homer_clasico", "¡QUIEBRA!", "POWELL MOTORS SE HUNDE", fx="alerta", col=ROJO), "El carro fue un desastre… y la empresa de Herb quebró.", "desastre", "quebró"),
  L(E(22, "homer_dona", "LO PERDIÓ TODO", "HERB QUEDÓ SIN MANSIÓN"), "Herb perdió hasta su mansión. Y todo por pedirle ayuda a Homero.", "mansión", "homero"),
  L(CTA("homer_clasico", "CARRO"), "¿Te comprarías The Homer? Comenta CARRO. " + CIERRE, "comprarías", "youtube")],
 "astronauta": lambda: [
  L(E(27, "homer_astronauta", "¿HOMERO EN EL ESPACIO?", mood="misterio", col=CI), "Homero fue al espacio… y todo empezó por un premio que no ganó.", "espacio", "ganó"),
  L(E(5, "homer_corbata", "TRABAJADOR DE LA SEMANA", "SE LO DIERON A UNA BARRA DE CARBONO", col=CI), "Burns le dio el premio de trabajador de la semana… a una barra de carbono.", "premio", "carbono"),
  L(E(26, "homer_clasico", "NASA", "BUSCABA A UN HOMBRE PROMEDIO", col=CI), "Mientras tanto, la NASA buscaba a un hombre promedio para recuperar audiencia.", "nasa", "audiencia"),
  L(E(27, "homer_astronauta", None, "CON BUZZ ALDRIN DE VERDAD", 1994, "", miles=False, col=CI), "Y en mil novecientos noventa y cuatro voló con Buzz Aldrin, el astronauta real del Apolo once.", "buzz", "once"),
  L(E(23, "homer_astronauta", "PAPAS + HORMIGAS", "CAOS EN LA NAVE", fx="alerta", col=CI), "En la nave regó papas fritas… y soltó una granja de hormigas.", "papas", "hormigas"),
  L(E(27, "homer_astronauta", "¡SALVÓ LA NAVE!", "CERRÓ LA PUERTA CON UNA BARRA", col=CI), "Al final salvó la nave, trancando la puerta con una barra de carbono.", "salvó", "carbono"),
  L(E(22, "homer_clasico", "DESFILE… PARA LA BARRA", "Y PORTADA DE REVISTA", col=CI), "¿Y el desfile de héroe? Se lo hicieron a la barra.", "desfile", "barra"),
  L(CTA("homer_astronauta", "ESPACIO", CI), "¿Lo mandarías al espacio? Comenta ESPACIO. " + CIERRE, "espacio", "youtube")],
 "besharps": lambda: [
  L(E(10, "homer_corbata", "¿HOMERO, ESTRELLA?", mood="misterio", col=ROSA), "Antes de todo, Homero fue una estrella de la música.", "estrella", "música"),
  L(E(28, ["homer_clasico", "apu"], None, "UN CUARTETO DE BARBERÍA", 1985, "", miles=False, col=ROSA), "En mil novecientos ochenta y cinco formó un cuarteto de barbería.", "ochenta", "barbería"),
  L(E(28, ["skinner", "barney"], "THE BE SHARPS", "HOMERO · APU · SKINNER · BARNEY", col=ROSA), "Con Apu, Skinner y Barney: los Be Sharps.", "apu", "sharps"),
  L(E(10, "homer_rey", "¡UN GRAMMY!", "MEJOR ÁLBUM DE BARBERÍA", col=ROSA), "Y ganaron un Grammy… en la categoría de álbum de barbería del año.", "grammy", "año"),
  L(E(15, "homer_corbata", "GEORGE HARRISON", "UN BEATLE DE INVITADO", col=ROSA), "Su historia imita a los Beatles. Y hasta aparece George Harrison, de los Beatles reales.", "beatles", "reales"),
  L(E(16, "homer_capa", "THE DAPPER DANS", "CANTAN DE VERDAD EN DISNEYLANDIA", col=ROSA), "Y parte de las voces que cantan son de los Dapper Dans, el cuarteto de Disneylandia.", "dapper", "disneylandia"),
  L(CTA("homer_corbata", "BESHARPS", ROSA), "¿Sabías que Homero tiene un Grammy? Comenta BESHARPS. " + CIERRE, "grammy", "youtube")],
 "doh": lambda: [
  L(E(4, "homer_clasico", "¿CUÁNTOS D'OH?", mood="misterio"), "¿Cuántas veces ha dicho Homero D'oh?", "veces", "d'oh"),
  L(E(0, None, None, None, 1130, "D'oh", fx="mosaico", icono=burbuja(), total=1130, col=ROJO), "En las primeras veintiocho temporadas: mil ciento treinta veces.", "veintiocho", "treinta"),
  L(E(26, "homer_funko", "1,83 POR CAPÍTULO", "UNO CADA 12 MINUTOS"), "Eso es menos de dos por capítulo. Uno cada doce minutos, más o menos.", "dos", "minutos"),
  L(E(15, "homer_rey", None, "TEMPORADA 4: EL RÉCORD", 100, "D'oh"), "La temporada cuatro tiene el récord: cien D'oh.", "cuatro", "cien"),
  L(E(17, "homer_corbata", None, "TEMPORADA 6", 2, "D'oh", fx="alerta"), "Y en toda la temporada seis… solo dijo dos.", "seis", "dos"),
  L(E(16, "homer_capa", "NEIN!", "ASÍ SE DICE EN ALEMÁN"), "En el doblaje alemán, su D'oh se volvió Nein: no.", "alemán", "nein"),
  L(CTA("homer_clasico", "DOH"), "¿Cuántos D'oh dices tú al día? Comenta DOH. " + CIERRE, "dices", "youtube")],
 "pelo": lambda: [
  L(E(21, "homer_clasico", "¿HOMERO CON PELO?", mood="misterio"), "Hubo un capítulo donde Homero tuvo pelo… y le cambió la vida.", "pelo", "vida"),
  L(E(26, "homer_funko", "DIMOXINIL", "UNA FÓRMULA MILAGROSA"), "Vio en televisión una fórmula milagrosa para el pelo: el Dimoxinil.", "milagrosa", "dimoxinil"),
  L(E(7, "homer_corbata", "¡CON EL SEGURO DE LA PLANTA!", "Y MINTIENDO EN EL FORMULARIO", fx="alerta"), "Y la pagó con el seguro médico de la planta nuclear… mintiendo.", "seguro", "mintiendo"),
  L(E(17, "homer_corbata", "¡ASCENSO!", "AHORA ES EJECUTIVO"), "Con pelo, lo ascendieron a ejecutivo y hasta tuvo secretario: Karl.", "ascendieron", "karl"),
  L(E(17, "homer_rey_busto", "MIAMI VICE", "SU ÚLTIMO PEINADO"), "Le cambiaban el peinado en casi cada escena. El último se inspiró en Miami Vice.", "peinado", "vice"),
  L(E(21, "homer_clasico", "¡SE LE CAYÓ!", "PIERDE EL PELO Y EL PUESTO", fx="alerta", col=ROJO), "Pero Bart regó la fórmula… y Homero perdió el pelo y el puesto.", "regó", "puesto"),
  L(E(1, "homer_funko", None, "SIMPSON Y DALILA", 1990, "", miles=False), "Es el capítulo Simpson y Dalila, de mil novecientos noventa.", "dalila", "noventa"),
  L(CTA("homer_clasico", "PELO"), "¿Homero se ve mejor con pelo? Comenta PELO. " + CIERRE, "pelo", "youtube")],
 "plow": lambda: [
  L(E(22, "homer_clasico", "¡MISTER PLOW!", mood="alegre", col=CI), "Homero tuvo su propio negocio… y fue un éxito.", "negocio", "éxito"),
  L(E(22, "homer_corbata", None, "SEÑOR QUITANIEVES", 1992, "", miles=False, col=CI), "En mil novecientos noventa y dos compró un camión quitanieves y se volvió Mister Plow.", "quitanieves", "plow"),
  L(E(26, "homer_funko", "CALL MR. PLOW!", "SU JINGLE PEGAJOSO", col=CI), "Su comercial era pegajosísimo: llama a Mister Plow, ese es mi nombre.", "comercial", "nombre"),
  L(E(29, "homer_rey", "LA LLAVE DE LA CIUDAD", col=CI), "Le fue tan bien que le dieron la llave de la ciudad.", "llave", "ciudad"),
  L(E(28, "barney", "PLOW KING", "SU RIVAL: BARNEY", fx="alerta", col=CI), "Hasta que Barney, celoso, montó la competencia: Plow King.", "barney", "king"),
  L(E(10, "barney2", "LINDA RONSTADT", "CANTÓ EL JINGLE DE BARNEY", col=CI), "Y su comercial lo cantó Linda Ronstadt, una estrella de verdad.", "ronstadt", "verdad"),
  L(E(16, "homer_corbata", "¡UN EMMY!", "DAN CASTELLANETA: HOMERO Y BARNEY", col=CI), "Dan Castellaneta, la voz de Homero y de Barney, ganó un Emmy por su trabajo en este capítulo.", "castellaneta", "emmy"),
  L(CTA("homer_corbata", "PLOW", CI), "¿Le contratarías el servicio? Comenta PLOW. " + CIERRE, "contratarías", "youtube")],
 "queso": lambda: [
  L(E(26, "homer_clasico", "¿CUÁNTO QUESO?", mood="misterio"), "¿Cuánto queso puede comer Homero en una sola noche?", "queso", "noche"),
  L(E(0, None, None, None, 64, "tajadas", fx="mosaico", icono=queso(), total=64), "En el capítulo Rosebud: sesenta y cuatro tajadas de queso americano.", "sesenta", "americano"),
  L(E(26, "homer_funko", "TODA LA NOCHE", "CUIDANDO EL OSITO DE MAGGIE"), "Se quedó despierto toda la noche… cuidando el osito de Maggie.", "noche", "maggie"),
  L(E(26, ["burns_osito", "smithers"], "COLGADOS DEL TECHO", "BURNS Y SMITHERS"), "Mientras tanto, Burns y Smithers colgaban del techo esperando robarlo.", "techo", "robarlo"),
  L(E(26, "homer_clasico", "\"CREO QUE ESTOY CIEGO\"", "LO QUE DIJO AL FINAL", fx="alerta", col=ROJO), "Al terminar, Homero dijo: creo que estoy ciego.", "terminar", "ciego"),
  L(E(13, "homer_dona", None, "FANS EN CANADÁ QUISIERON ROMPERLO", 64, "el récord"), "Y en Canadá, unos fans hicieron por años un concurso para romper ese récord.", "canadá", "récord"),
  L(CTA("homer_dona_base", "QUESO"), "¿Cuántas tajadas te comerías tú? Comenta QUESO. " + CIERRE, "tajadas", "youtube")],
 "cerebro": lambda: [
  L(E(28, "homer_clasico", "¿LA CABEZA MÁS DURA?", mood="misterio"), "Homero tiene la cabeza más dura de Springfield. Y tiene explicación médica.", "dura", "médica"),
  L(E(7, "homer_corbata", "SÍNDROME DE HOMERO SIMPSON"), "El doctor Hibbert le encontró una condición única: el síndrome de Homero Simpson.", "hibbert", "simpson"),
  L(E(7, "homer_clasico", "+3 MM DE LÍQUIDO", "1/8 DE PULGADA MÁS GRUESA", fx="radiacion", col=CI), "La capa de líquido de su cerebro es un octavo de pulgada más gruesa. Unos tres milímetros.", "octavo", "milímetros"),
  L(E(7, "homer_beisbol", "UN CASCO ADENTRO", "COMO DE FÚTBOL AMERICANO", col=CI), "Es como tener un casco de fútbol americano dentro de la cabeza.", "casco", "cabeza"),
  L(E(28, ["moe_brazos", "homer_clasico"], "¡BOXEADOR!", "SU MÁNAGER: MOE"), "Moe lo vio aguantar golpes sin caerse… y lo volvió boxeador.", "golpes", "boxeador"),
  L(E(10, "homer_clasico", "DREDERICK TATUM", "EL CAMPEÓN", fx="alerta", col=ROJO), "Hasta que le tocó pelear contra el campeón, Drederick Tatum.", "campeón", "tatum"),
  L(E(15, "homer_corbata", None, "TEMPORADA 8", 1996, "", miles=False), "Pasó en mil novecientos noventa y seis, en la temporada ocho.", "noventa", "ocho"),
  L(CTA("homer_clasico", "CABEZA"), "¿Conoces a alguien con este síndrome? Comenta CABEZA. " + CIERRE, "síndrome", "youtube")],
}
VS = {"iq": (AM, CI), "trabajos": (AM, CI), "auto": ((60, 255, 140), AM), "astronauta": (CI, AM), "besharps": ((255, 120, 190), AM),
      "doh": ((255, 80, 80), AM), "pelo": (AM, (255, 120, 190)), "plow": (CI, AM), "queso": ((255, 196, 40), CI), "cerebro": (CI, AM)}

if __name__ == "__main__":
    tema, out = sys.argv[1], sys.argv[2]; esc = preparar(TEMAS[tema]())
    if os.environ.get("HOJA"):
        fr = [e[0](t, 4.0).convert("RGB").resize((W // 6, H // 6)) for e in esc for t in (1.2, 3.5)]
        cols = 8; sh = Image.new("RGB", (fr[0].width * cols, fr[0].height * ((len(fr) + cols - 1) // cols)))
        [sh.paste(im, ((i % cols) * fr[0].width, (i // cols) * fr[0].height)) for i, im in enumerate(fr)]; sh.save(out); sys.exit()
    render(esc, out, musica="sitcom", pron=PRON, estilo="neon", colores=VS[tema], formato="vertical", y_sub=250)
