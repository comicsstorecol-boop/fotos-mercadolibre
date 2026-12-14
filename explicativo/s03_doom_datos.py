"""Short de datos curiosos: Doctor Doom (Comics Store). Fórmula explicador vectorial + figuras de Fernando.
FORMATO=vertical python3 s03_doom_datos.py out.mp4   |  HOJA=1 ... hoja.jpg
Fondos: biblioteca/fondos/doom/01..14.png · Figuras recortadas en FIG_DIR (doom_*.png)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("IMG_DIR", os.path.join(AQUI, "..", "biblioteca", "fondos", "doom"))
os.environ.setdefault("FIG_DIR", os.path.join(AQUI, "..", "biblioteca", "figuras", "doom"))
import s01_simpsons as S1
from s01_simpsons import *
from s01_simpsons import _amb
import efectos_vector as EV

S1.FX.clear(); S1.FX.update({
    7: [("particulas", (255, 160, 60)), ("humo", .5, .4, (120, 255, 120))],
    9: [("particulas", (255, 150, 40)), ("humo", .3, .5, (240, 240, 240))],
    10: [("lluvia", .4), ("flashes",)], 11: [("luz", .5, .3, .2, (80, 255, 120), .35), ("polvo",)],
    12: [("luz", .5, .4, .25, (80, 255, 120), .3), ("lluvia", .2)], 13: [("particulas", (255, 200, 120))],
    14: [("luz", .5, .35, .2, (80, 255, 120), .35), ("particulas", (120, 255, 160))]})
S1.AMB.clear(); S1.AMB.update({7: "fabrica", 9: "fabrica", 10: "lluvia", 11: "noche", 12: "lluvia", 13: "viento", 14: "noche"})
PRON = dict(PRON); PRON.update({"downey": ("en", "Downey"), "junior": ("en", "Junior"), "stan": ("es", "estan"), "lee": ("es", "li"),
    "jack": ("es", "yac"), "kirby": ("es", "kérbi"), "ign": ("es", "i yi en"), "latveria": ("es", "latvéria")})
FIGS = sorted(f[:-4] for f in os.listdir(os.environ["FIG_DIR"]) if f.endswith(".png")) if os.path.isdir(os.environ["FIG_DIR"]) else []
def fg(i): return FIGS[i % len(FIGS)] if FIGS else None

def _poner(c, t, nombre, alto=1.0, entra="sube"):
    if nombre: figura(c, nombre, W / 2, PISO, h_fit(nombre, FH * alto, W * .8), t, entra, col=VERDE)

def e_dato(n, fig, chip_txt=None, valor=None, unidad="", grande=None, mood=None, mov=1, miles=True):
    def f(t, d):
        c, cam = fondo_vivo(n, t, d, mov, prof=True); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 60)))
        _poner(c, t, fig)
        if valor is not None: EV.contador_chip(c, t, .4, W / 2, H * .2, valor, unidad, 112, col=VERDE, miles=miles)
        if grande: e = MV.entrada(t, .3, "golpe"); texto(c, grande, W / 2, H * .2, int(100 * e["escala"]), (255, 255, 255), alpha=e["alpha"], glow_col=VERDE, stroke=8)
        if chip_txt: chip(c, chip_txt, W / 2, H * .29, ORO, 42, MV.tween(t, .9, .3, "back_out"))
        return vineta(c, 140) or c
    return _amb(S("dato", f), n, mood)

def e_explota(fig):
    def f(t, d):
        c, cam = fondo_vivo(7, t, d, 4, prof=True, z=(1.12, 1.0)); _poner(c, t, fig)
        EV.ondas(c, t, W / 2, H * .45, (120, 255, 120)) if hasattr(EV, "ondas") else None
        chip(c, "EXPERIMENTO FALLIDO", W / 2, H * .2, ROJO, 46, MV.tween(t, .4, .3, "back_out"))
        chip(c, "KIRBY: SOLO UNA CICATRIZ PEQUEÑA", W / 2, H * .27, ORO, 38, MV.tween(t, 2.0, .3, "back_out"))
        return shake(vineta(c, 140) or c, t, 6 * max(0, 1 - t / 1.2))
    return _amb(S("calor", f), 7, "tension")

def e_mascara(fig):
    def f(t, d):
        c, cam = fondo_vivo(9, t, d, 1, prof=True, z=(1.0, 1.1)); k = MV.tween(t, .3, d * .7, "p2_in")
        if fig:
            from teoria_figuras import _fig
            im = EV.calentar(_fig(fig, int(h_fit(fig, FH, W * .8))), k)
            glow(c, W / 2, PISO - im.height * .5, im.height * .55, (255, 120, 40), int(170 * k)); c.alpha_composite(im, (int(W / 2 - im.width / 2), int(PISO - im.height)))
            EV.vapor(c, t, W / 2, PISO - im.height * .85, 260, int(160 * k))
        chip(c, "MÁSCARA AL ROJO VIVO", W / 2, H * .2, ROJO, 48, MV.tween(t, .5, .3, "back_out"))
        return shake(vineta(c, 140) or c, t, 4 * k)
    return _amb(S("calor", f), 9, "tension")

def e_cta():
    def f(t, d):
        c, cam = fondo_vivo(14, t, d, 0, prof=True); _poner(c, t, "doom_06", .75, "izq")
        caja_comentario(c, t, "DOOM", x=W / 2, y=H * .2, col=VERDE)
        chip(c, "ASÍ NACIÓ DOOM · COMPLETO EN YOUTUBE", W / 2, H * .3, ROJO, 38, MV.tween(t, 1.6, .3), (40, 6, 10))
        barra_suscribir(c, t, x=W / 2, y=H * .9, inicio=2.0)
        return vineta(c, 130) or c
    return _amb(S("cta", f), 14, "epico")

def guion():
    return preparar([
        L(e_dato(14, "doom_09", "18 DIC · AVENGERS: DOOMSDAY", 4, "días", mood="tension"), "Faltan cuatro días para que Robert Downey Junior se ponga la máscara de Doom. Pero hay cosas de Doom que casi nadie sabe.", "cuatro", "nadie"),
        L(e_dato(10, "doom_05", "FANTASTIC FOUR #5 · STAN LEE Y JACK KIRBY", 1962, "", mood="epico", miles=False), "Nació en mil novecientos sesenta y dos, en el número cinco de Los Cuatro Fantásticos, creado por Stan Lee y Jack Kirby.", "sesenta", "kirby"),
        L(e_dato(11, "doom_03", "SIMPLE… Y AMENAZANTE", grande="DOCTOR DOOM", mood="misterio"), "Stan Lee escogió el nombre Doctor Doom porque era simple… y amenazante.", "nombre", "amenazante"),
        L(e_explota("doom_07"), "Su cara se dañó cuando explotó un experimento en la universidad. Pero Jack Kirby lo imaginaba con apenas una cicatriz pequeña en la mejilla.", "explotó", "pequeña"),
        L(e_mascara("doom_01"), "¿Lo peor? Se puso la máscara recién forjada, todavía al rojo vivo. Y esas quemaduras fueron mucho peores que la cicatriz.", "rojo", "peores"),
        L(e_dato(13, "doom_04", "IGN · TOP 100 VILLANOS DEL CÓMIC", grande="TOP 3", mood="epico"), "La página IGN lo puso de tercero entre los cien mejores villanos del cómic. Y después lo llamó el mejor villano de Marvel.", "tercero", "marvel"),
        L(e_dato(12, "doom_02", "REY DE LATVERIA", grande="UN PAÍS ENTERO", mood="epico"), "Y no es un villano cualquiera: es el rey de su propio país, Latveria.", "rey", "latveria"),
        L(e_cta(), "¿Downey Junior será un buen Doom? Comenta DOOM. Y mira Así nació Doom completo en nuestro canal de YouTube.", "doom", "youtube"),
    ])

if __name__ == "__main__":
    out = sys.argv[1]; esc = guion()
    if os.environ.get("HOJA"):
        fr = [e[0](t, 4.0).convert("RGB").resize((W // 5, H // 5)) for e in esc for t in (1.0, 3.5)]
        cols = 6; sh = Image.new("RGB", (fr[0].width * cols, fr[0].height * ((len(fr) + cols - 1) // cols)))
        [sh.paste(im, ((i % cols) * fr[0].width, (i // cols) * fr[0].height)) for i, im in enumerate(fr)]; sh.save(out); sys.exit()
    render(esc, out, musica="sitcom", pron=PRON, estilo="neon", colores=(VERDE, ORO), formato="vertical", y_sub=250)
