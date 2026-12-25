"""Comics Store · AVENGERS: DOOMSDAY EXPLICADO — errores, post-créditos, cómics y teorías (YouTube 40+ min).
Uso: FORMATO=horizontal python3 t12_doomsday_explicado.py yt salida.mp4
     CONTAR=1 ... yt x   (palabras)   |   HOJA=1 ... yt hoja.jpg   (hoja de escenas)
     SOLO=cap3 ...  (un bloque para probar)
Figuras (fotos de Fernando, recortadas) en FIG_DIR=/home/claude/dday/fig.
Fondos en IMG_DIR=/home/claude/dday/img: 01..13 nuevos de ChatGPT (dd_*), 21..38 copiados de la biblioteca.
Si falta un dd_*, se usa su reemplazo de la biblioteca (RESPALDO)."""
import os, sys, shutil, math, random
os.environ.setdefault("SEMILLA", "doomsday_explicado")
os.environ.setdefault("NARR_TOMAS_H", "h1_0r,h2_0r")
os.environ.setdefault("FIG_DIR", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "biblioteca", "figuras", "marvel"))
os.environ.setdefault("IMG_DIR", "/home/claude/dday/img")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
KIT = os.path.dirname(HERE); IMG = os.environ["IMG_DIR"]; BIB = os.path.join(KIT, "biblioteca", "fondos")

# ---------------------------------------------------------------- fondos
NUEVOS = {1: "dd_battleworld", 2: "dd_trono_blanco", 3: "dd_capsula", 4: "dd_tierra_salvaje", 5: "dd_yggdrasil", 6: "dd_valhalla",
          7: "dd_cuantico", 8: "dd_cocina", 9: "dd_canon", 10: "dd_sala_premium", 11: "dd_arena", 12: "dd_taquilla", 13: "dd_comic_tienda",
          41: "dd_dos_tierras", 42: "dd_nave_espacio", 43: "dd_sotano", 44: "dd_cuantico2", 45: "dd_arena2", 46: "dd_canon2", 47: "dd_sotano2",
          48: "dd_cocina2", 49: "dd_sala_premium2", 50: "dd_tierra_salvaje2", 51: "dd_capsula2", 52: "dd_battleworld2", 53: "dd_trono_blanco2",
          54: "dd_yggdrasil2", 55: "dd_valhalla2", 56: "dd_tierra_salvaje3", 57: "dd_capsula3", 58: "dd_battleworld3", 59: "dd_trono_blanco3"}
BIBLIO = {21: "doom/13", 22: "incursiones/01", 23: "doom/11", 24: "doom/10", 25: "illuminati/02", 26: "illuminati/03", 27: "illuminati/04",
          28: "illuminati/05", 29: "incursiones/02", 30: "incursiones/06", 31: "cuatro/03", 32: "cuatro/04", 33: "illuminati/01",
          34: "incursiones/05", 35: "doom/14", 36: "doom/06", 37: "cuatro/01", 38: "doom/04", 39: "doom/12", 40: "incursiones/03"}

def preparar_fondos():
    """Copia a IMG_DIR (numerados) los fondos de la biblioteca: biblioteca/fondos/doomsday/dd_*.jpg y los de la serie."""
    os.makedirs(IMG, exist_ok=True)
    for n, rel in BIBLIO.items():
        dst = os.path.join(IMG, f"{n:02d}.png")
        if not os.path.exists(dst): shutil.copy(os.path.join(BIB, rel + ".png"), dst)
    for n, nombre in NUEVOS.items():
        dst = os.path.join(IMG, f"{n:02d}.jpg")
        src = next((os.path.join(BIB, "doomsday", nombre + e) for e in (".jpg", ".png") if os.path.exists(os.path.join(BIB, "doomsday", nombre + e))), None)
        if src and not os.path.exists(dst) and not os.path.exists(dst[:-4] + ".png"): shutil.copy(src, dst)
preparar_fondos()

import lib as _lib, teoria_figuras as _TF
if not _lib.HORIZONTAL:   # en vertical no hay clips del narrador (los cortos no lo usan)
    _TF.narrador_escena = lambda *a, **k: (lambda t, d: _TF.cosmos(t, "doom"))
import clima
from t03_asi_nacio_doom import *
from t03_asi_nacio_doom import _tramo, _lista, L, _foto
from t01_strange_doom import e_comic, e_spoilers, e_battleworld
from t05_incursiones import e_revela
import teoria_figuras as TF
from motor import render


import poderes; poderes.activar()
import movimiento as MV
from functools import lru_cache as _lru

@_lru(maxsize=24)
def _foto_dof(n):
    im = _foto(n)
    if im is None: return None
    sm = im.resize((im.width // 3, im.height // 3)).filter(ImageFilter.GaussianBlur(1.2)).resize(im.size, Image.BILINEAR)
    sm.alpha_composite(Image.new("RGBA", sm.size, (0, 0, 0, 50))); return sm

@_lru(maxsize=8)
def _rayos_luz(ang, col):
    L = Image.new("RGBA", (W // 3, H // 3), (0, 0, 0, 0)); d = ImageDraw.Draw(L); rng = random.Random(ang)
    for i in range(7):
        x = rng.uniform(0, W / 3); w_ = rng.uniform(15, 45)
        d.polygon([(x, -10), (x + w_, -10), (x + w_ + 160, H / 3 + 10), (x + 160, H / 3 + 10)], fill=col + (rng.randint(18, 40),))
    return L.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR)

POLVO = [(random.Random(i).random(), random.Random(i + 50).random(), random.Random(i + 9).uniform(.02, .06), random.Random(i + 3).uniform(1.5, 3.5)) for i in range(40)]
CHOQUE = {21, 22, 41}; HUMO_F = {3, 51, 57, 28, 9, 46}; LUZ = {2, 53, 59, 6, 55, 35, 23, 5, 54, 40}

def fondo_vivo(n, t, d, mov=1, prof=False):
    """Cámara de cine (arranca y frena), fondo desenfocado detrás de las figuras, rayos de luz y polvo."""
    im = _foto_dof(n) if prof else _foto(n)
    if im is None: return cosmos(t, "doom")
    u = MV.tween(t, 0, max(.1, d), "sine_inout"); zz = 1.0 + .08 * u
    mx, my = im.width - W / zz, im.height - H / zz
    modos = [(.5, .5, .5, .5), (.3, .5, .7, .5), (.7, .5, .3, .5), (.5, .65, .5, .35), (.4, .4, .6, .6)]
    x0, y0, x1, y1 = modos[mov % len(modos)]
    ox = mx * (x0 + (x1 - x0) * u); oy = my * (y0 + (y1 - y0) * u)
    c = im.crop((int(ox), int(oy), int(ox + W / zz), int(oy + H / zz))).resize((W, H), Image.BILINEAR)
    if n in LUZ: c.alpha_composite(_rayos_luz(n, (255, 235, 190)))
    dd = ImageDraw.Draw(c)
    for x, y, v, s_ in POLVO:
        X = (x * W + math.sin(t * .7 + y * 9) * 30) % W; Y = (y * H - t * v * H) % H
        dd.ellipse((X - s_, Y - s_, X + s_, Y + s_), fill=(255, 240, 210, 110))
    if n in HUMO_F: poderes.humo(c, t, W * .5, H * 1.05, H * .9, (90, 80, 80), n=16, seed=n, fuerza=.7)
    return c

def e_foto(n, fig=None, chip_txt=None, mov=0, lado="c", pal="mistico", sacude=False, oscuro=.18, alto=None, particula=None):
    def f(t, d):
        c = fondo_vivo(n, t, d, mov or 1, prof=bool(fig))
        if oscuro: c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * oscuro))))
        if n in CHOQUE: poderes.explosion(c, t, W / 2, H * .47, t0=.35)
        if fig:
            x = {"c": W / 2, "i": P(W * .3, W * .26), "d": P(W * .7, W * .74)}[lado]
            figura(c, fig, x, PISO, alto or h_fit(fig, FH * 1.05, P(W * .8, W * .48)), t, {"c": "sube", "i": "izq", "d": "der"}[lado])
        if chip_txt: chip(c, chip_txt, W / 2, P(1840, 1010), color_de(fig) if fig else ORO, P(44, 42), MV.tween(t, .45, .35, "back_out"))
        flash(c, t, .12); vineta(c, 140)
        return shake(c, t, 14) if (sacude or n in CHOQUE) else c
    f = S("foto", f); f.foto = n; return f

def e_nave():
    """La cápsula genérica cae sobre Battleworld y se estrella (sin logos)."""
    def f(t, d):
        corte = d * .62
        if t < corte:
            c = fondo_vivo(52, t, d, 1); poderes.nave_cayendo(c, t, corte, -W * .05, H * .05, W * .6, H * .72, 190)
            flash(c, t, .1); return vineta(c, 130) or c
        u = t - corte; c = fondo_vivo(57, u, d - corte, 3)
        poderes.explosion(c, u, W * .3, H * .55, t0=0, col=(255, 170, 80), escala=.5)
        poderes.humo(c, u, W * .3, H * .7, H * .9, (70, 65, 65), n=20, seed=4, fuerza=1.2)
        chip(c, "STARK SOLUTIONS", W / 2, P(1840, 1010), ORO, P(44, 42), MV.tween(u, .5, .35, "back_out"))
        return shake(c, u, 22, .6)
    f = S("foto", f); f.foto = 3; return f

TF.COLOR_FIG.update({"redhulk": (255, 50, 40), "deadpool": (255, 40, 70), "peggy": (230, 190, 120), "steve": (70, 140, 255),
    "guardianes": (255, 140, 60), "capmarvel": (255, 200, 60), "talokan": (40, 230, 190), "cuatro": (60, 210, 255)})
VER = VERDE; BLANCO = (235, 240, 255); ROJ = (255, 60, 70); AZ = (90, 170, 255); ROSA = (255, 90, 200)
COLORES = (VERDE, ORO)

import motor as _M
PRON = {k: v for k, v in dict(PRON).items() if k not in _M.PRON_BASE}   # los nombres en inglés de PRON_BASE no se pisan con versiones en español
PRON.update({w.lower(): ("en", w) for w in ["Stark", "Tony", "Nomad", "Malice", "Madvillain", "Back", "Black", "All", "Caps", "Devil", "Dinosaur",
    "Kamala", "Khan", "Cassie", "Kate", "Bishop", "Pym", "Quill", "Star-Lord", "Rocket", "Groot", "Gamora", "Drax", "Mantis", "Nebula", "Gunn",
    "Pratt", "Brie", "Larson", "Cumberbatch", "Wong", "Holloway", "Wesley", "Ross", "Thunderbolt", "Rivals", "Infinity", "Vision", "Kirby",
    "Russo", "Mobius", "Walker", "John", "Moon", "Girl", "Hawkeye", "Daredevil", "Sylvie", "America", "Chavez", "Rune", "King", "Bifrost",
    "Odinforce", "Variety", "Reporter", "Hollywood", "Avengerz", "Thunderbolts", "Dunesday", "Wakanda", "Talokan", "Red", "Guardian",
    "Savage", "Land", "Greenlands", "Battleworld", "Herbie", "Encore", "VisionQuest", "Brand", "New", "Day", "Hugh", "Jackman", "Ryan", "Reynolds"]})
PRON.update({w.lower(): ("en", w) for w in ["James", "Tobey", "Maguire", "Hulks", "Peggy", "Namor", "Johnny", "Ben", "Grimm", "Kirby", "Stan", "Lee", "Jack",
    "Galactus", "Silver", "Surfer", "Black", "Panther", "Wolverine", "Hulk", "Thor", "Rogers", "Deadpool", "Magneto", "Logan", "Bucky", "Kang", "Majors", "Jonathan", "Malachi", "Valeria", "Mobius", "Gary", "Feige", "Kevin", "Jane", "Foster", "Hailee", "Steinfeld", "Iman", "Vellani", "Hiddleston", "Downey"]})
PRON.update({"x-men": ("en", "X-Men"), "mf": ("es", "em ef"), "ac/dc": ("es", "ei ci di ci"), "yggdrasil": ("es", "ígdrasil"), "odín": ("es", "odín"), "valhalla": ("es", "valjala"),
             "shuri": ("es", "shúri"), "sam": ("es", "sam"), "dune": ("en", "Dune")})

# ---------------------------------------------------------------- escenas nuevas

def e_impacto(txt, col=VERDE, pal="doom", sub=None, fig=None):
    """Texto de impacto. Con figura: la figura entera y nítida a un lado (no fantasma detrás del texto)."""
    def f(t, d):
        c = cosmos(t, pal, velocidad=2); particulas(c, t, col, n=35); rayos_velocidad(c, t, col, .7)
        tx, ty = W / 2, P(560, 470)
        if fig:
            mandala(c, P(W / 2, W * .73), P(1250, 560), P(420, 380), t, col, .35)
            figura(c, fig, P(W / 2, W * .73), PISO, h_fit(fig, P(980, 820), P(W * .8, W * .42)), t, "der")
            tx = P(W / 2, W * .31)
        else:
            mandala(c, W / 2, P(900, 470), P(460, 400), t, col, .35); ty = P(900, 470)
        lineas = txt.split("\n"); sz = P(118, 112) if fig else P(130, 128)
        for i, ln in enumerate(lineas):
            k = eb(pr(t, .05 + i * .15, .4)); texto(c, ln, tx, ty + (i - (len(lineas) - 1) / 2) * sz * 1.25, int(sz * max(.05, k)), (255, 255, 255), glow_col=col, stroke=8)
        if sub: chip(c, sub, tx, ty + P(330, 300), col, P(44, 44), eo(pr(t, .6, .4)))
        flash(c, t, .2, col, 150); return shake(c, t, 16)
    return S("impacto", f)

if not HZ:   # en vertical no hay clips del narrador: esas escenas se quitan de los cortos
    def e_narrador(*a, **k): return S("narrador", lambda t, d: cosmos(t, "doom"))

def e_ff(fig, chip_txt=None, n=1, mov=1, lado="c", sacude=False):
    """Figura sobre fondo HD."""
    return e_foto(n, fig=fig, chip_txt=chip_txt, mov=mov, lado=lado, sacude=sacude)

def e_cifra(valor, etiqueta, fig=None, pal="doom", col=ORO, chip_txt=None):
    def f(t, d):
        c = cosmos(t, pal)
        if fig: figura(c, fig, P(W * .5, W * .2), PISO, P(700, 640), t, "izq", alpha=1.)
        contador_futuros(c, t, P(W / 2, W * .6), P(950, 470), valor, col=col, etiqueta=etiqueta)
        if chip_txt: chip(c, chip_txt, P(W / 2, W * .6), P(1250, 700), col, P(42, 40), eo(pr(t, 1.2, .3)))
        particulas(c, t, col, n=25); return zoom(c, t, d, 1.0, 1.06)
    return S("cifra", f)

def e_error(n, titulo, fig=None, col=ROJ):
    """Tarjeta de ERROR Nº n con sello y figura."""
    def f(t, d):
        c = cosmos(t, "rojo", velocidad=1.6)
        if fig: figura(c, fig, P(W / 2, W * .74), PISO, P(820, 700), t, "der", alpha=1., reflejo=False)
        texto(c, f"ERROR Nº {n}", P(W / 2, W * .36), P(720, 380), P(120, 120), (255, 255, 255), alpha=eo(pr(t, .05, .25)), glow_col=col, stroke=8)
        for i, li in enumerate(titulo.split("\n")):
            texto(c, li, P(W / 2, W * .36), P(880, 520) + i * P(84, 78), P(66, 62), col, alpha=eo(pr(t, .35 + i * .12, .3)))
        k = eb(pr(t, .7, .35))
        if k > 0: chip(c, "NO CUADRA", P(W / 2, W * .36), P(560, 760), ROJ, P(44, 40), k, (40, 6, 10))
        flash(c, t, .14, col); return shake(c, t, 16, .35)
    return S("error", f)

def e_teoria(n, titulo, fig=None, col=ROSA):
    def f(t, d):
        c = cosmos(t, "mistico", velocidad=1.4); mandala(c, P(W / 2, W * .74), P(950, 520), P(420, 360), t, col, .45)
        if fig: figura(c, fig, P(W / 2, W * .74), PISO, P(820, 720), t, "sube", alpha=1.)
        texto(c, f"TEORÍA {n}", P(W / 2, W * .35), P(720, 380), P(110, 110), (255, 255, 255), alpha=eo(pr(t, .05, .3)), glow_col=col)
        for i, li in enumerate(titulo.split("\n")):
            texto(c, li, P(W / 2, W * .35), P(880, 520) + i * P(84, 78), P(64, 60), col, alpha=eo(pr(t, .35 + i * .12, .3)))
        flash(c, t, .12, col); return zoom(c, t, d, 1.04, 1.0)
    return S("teoria", f)

def e_pregunta(txt, fig=None, pal="mistico", col=ORO):
    """Pregunta grande con signos que flotan y la figura a un lado."""
    def f(t, d):
        c = cosmos(t, pal)
        if fig: figura(c, fig, P(W / 2, W * .25), PISO, P(820, 760), t, "izq", alpha=1.)
        for i in range(6):
            a = .6 * eo(pr(t, .1 + i * .1, .4)); x = P(W * (.15 + i * .14), W * (.5 + i * .08)); y = P(300, 220) + math.sin(t * 2 + i) * 30
            texto(c, "?", x, y, P(110, 90), col, alpha=a, glow_col=col)
        for i, li in enumerate(txt.split("\n")):
            texto(c, li, P(W / 2, W * .64), P(470, 470) + i * P(90, 84), P(72, 66), (255, 255, 255), alpha=eo(pr(t, .2 + i * .15, .3)), glow_col=col)
        return zoom(c, t, d, 1.0, 1.06)
    return S("pregunta", f)

def e_receta():
    """Los 4 huevos de la receta = 4 viales de partículas Pym."""
    def f(t, d):
        c = fondo_foto(8, t, d, "rojo", 2); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
        for i in range(4):
            u = eb(pr(t, .3 + i * .35, .35)); x = W / 2 + (i - 1.5) * P(230, 260); y = P(900, 500)
            if u <= 0: continue
            glow(c, x, y, P(90, 90), ROJ, int(160 * u))
            ImageDraw.Draw(c).rounded_rectangle((x - 40 * u, y - 110 * u, x + 40 * u, y + 110 * u), 30, fill=(255, 70, 80, 220), outline=(255, 255, 255, 255), width=5)
        texto(c, "4 HUEVOS = 4 PARTÍCULAS PYM", W / 2, P(1250, 800), P(60, 58), (255, 255, 255), alpha=eo(pr(t, 1.8, .3)), glow_col=ROJ)
        return zoom(c, t, d, 1.0, 1.06)
    return S("receta", f)

def e_mascara():
    """Doom → la máscara cae → silueta de Stark (solo luz, sin dibujar a nadie)."""
    def f(t, d):
        c = cosmos(t, "doom"); u = eio(pr(t, .6, 1.2))
        figura(c, "doom_magia", W / 2 - u * P(0, 380), PISO, FH, t, "pop", alpha=1 - .55 * u)
        if u > 0:
            figura(c, "iron_tony", W / 2 + u * P(0, 380), PISO, FH * .95, t - .6, "pop", alpha=u)
            texto(c, "LA MISMA CARA", W / 2, P(560, 160), P(80, 76), ORO, alpha=eo(pr(t, 1.6, .3)), glow_col=ORO)
        flash(c, t - .6, .25, VERDE, 200); return zoom(c, t, d, 1.0, 1.08)
    return S("mascara", f)

def e_cuatro():
    return e_grupo(["reed_pie", "sue_campo", "cosa_pelea", "antorcha_manos"], "LOS 4 FANTÁSTICOS · TIERRA-828", "azul", AZ)

def e_estrellas_x(titulo, nota):
    def f(t, d):
        c = cosmos(t, "doom"); figura(c, "doom_emperador", P(W / 2, W * .8), PISO, P(560, 680), t, "der", alpha=1., reflejo=False)
        texto(c, titulo, P(W / 2, W * .4), P(620, 300), P(64, 64), (255, 255, 255), glow_col=VER)
        estrellas(c, t, int(nota), P(W / 2, W * .4), P(900, 520))
        texto(c, f"{str(nota).replace('.', ',')} / 5", P(W / 2, W * .4), P(1120, 700), P(90, 84), ORO, alpha=eo(pr(t, 1.5, .3)), glow_col=ORO)
        return zoom(c, t, d, 1.0, 1.05)
    return S("estrellas", f)

def e_cta_x(youtube=False):
    def f(t, d):
        c = cosmos(t, "doom")
        figura(c, "doom_emperador", P(W / 2, W * .24), P(1180, 900), P(760, 760), t, "pop", reflejo=False)
        caja_comentario(c, t, "ERROR", x=P(W / 2, W * .68), y=P(1320, 400), col=VER)
        if youtube: chip(c, "VIDEO COMPLETO EN YOUTUBE", W / 2, P(1560, 900), ROJO, P(40, 38), eo(pr(t, 1.6, .3)), (40, 6, 10))
        barra_suscribir(c, t, x=P(W / 2, W * .68), y=P(1740, 600), inicio=2.0 if youtube else 1.4)
        return c
    return S("cta", f)

# ---------------------------------------------------------------- guion
def bloques():
    B = {}
    B["intro"] = [
        L(e_mascara(), "Doom dice que ha matado a miles de Tony Stark. Y al final de la película… uno cae del cielo.", "miles", "cielo"),
        L(e_narrador(), INTRO_GAMER[0], *INTRO_GAMER[1]),
        L(e_ff("thor_rayos", "THOR CON LA FUERZA ODÍN", 35, 1), "Vengadores Doomsday tiene momentos increíbles: Thor con la Fuerza Odín, Steve Rogers de vuelta, y la máscara de Doom cayendo al suelo.", "odín", "máscara"),
        L(e_pregunta("ALGO\nNO CUADRA", "steve_mjolnir", "rojo", ROJ), "Pero cuando sales del cine y empiezas a pensar un poco, algo no cuadra. Y luego otra cosa. Y luego otra.", "cuadra", "otra"),
        L(e_grupo(["doom_mcu", "iron_alas", "redhulk_pie", "antman_scott"], "HOY LO EXPLICAMOS TODO", "doom", VER), "Hoy te explico todo: las escenas post créditos, lo que nadie entendió, los errores, y las teorías que están explotando en internet.", "explico", "teorías"),
        L(e_impacto("+40 MIN\nDE DOOMSDAY", ORO, "doom", fig="doom_emperador"), "Es el video más completo que vas a encontrar en español. Y al final te dejo el error más grande de toda la película: uno que no tiene ninguna explicación.", "completo", "explicación"),
        L(e_spoilers(), "Eso sí: aquí va todo. El final, las muertes y las sorpresas. Si todavía no la has visto, guarda este video y vuelve cuando salgas del cine.", "todo", "cine"),
        L(e_dos("doom_brazos", "cap_avengers", "FIGURAS DE COMICS STORE", "doom", chip_col=ORO), "Y como siempre, todas las figuras que vas a ver son de nuestra tienda, Comics Store. Empezamos.", "figuras", "empezamos"),
    ]
    B["antes"] = [
        L(e_impacto("CÓMO LLEGAMOS\nAQUÍ", ORO, "doom", fig="iron_alas"), "Pero antes, un repaso rápido: cómo llegamos hasta aquí. Porque Doomsday es el final de siete años de historias.", "repaso", "siete"),
        L(e_ff("iron_tony", "ENDGAME · 2019", 29, 1), "Todo cambió en Endgame, en dos mil diecinueve. Tony Stark chasqueó los dedos, salvó el universo y murió. Y Steve Rogers se quedó en el pasado con Peggy.", "endgame", "peggy"),
        L(e_foto(5, chip_txt="LOKI · EL ÁRBOL", mov=2), "Después vino la serie de Loki. En su final, Loki se sienta en el trono del fin del tiempo y sostiene todas las ramas del multiverso, como un árbol vivo. Ese árbol es Yggdrasil.", "loki", "yggdrasil"),
        L(e_dos("strange_escudo", "wanda_manos", "LA SAGA DEL MULTIVERSO", "mistico", chip_col=ORO), "Doctor Strange en el Multiverso de la Locura, Spider-Man Sin Camino a Casa, The Marvels… cada película fue abriendo más grietas entre universos.", "multiverso", "grietas"),
        L(e_impacto("ADIÓS\nKANG", (180, 80, 255), "mistico", fig="doom_magia"), "El villano de la saga iba a ser Kang. Pero Marvel despidió a Jonathan Majors, y en julio de dos mil veinticuatro, en la Comic-Con, cambió todo.", "kang", "comic-con"),
        L(e_fig("doom_mcu", "COMIC-CON 2024", "doom"), "Robert Downey Junior se quitó la máscara de Doctor Doom frente a miles de fans. El hombre que empezó el universo de Marvel… volvía para destruirlo.", "downey", "destruirlo"),
        L(e_grupo(["sam_pie", "shangchi_baston", "antman_scott"], "LOS NUEVOS VENGADORES", "azul", AZ), "En dos mil veinticinco llegó Thunderbolts, y el mundo empezó a llamar a ese equipo los Nuevos Vengadores. Su escena post créditos era, en realidad, una versión de una escena de Doomsday: la llegada de la nave de los Cuatro Fantásticos.", "thunderbolts", "nave"),
        L(e_cuatro(), "Ese mismo año, Los Cuatro Fantásticos Primeros Pasos nos presentó su universo retro. Y en su escena post créditos, Doom ya aparecía junto al pequeño Franklin.", "primeros", "franklin"),
        L(e_ff("spidey_salta", "BRAND NEW DAY · JULIO 2026", 31, 3), "Y en dos mil veintiséis, Spider-Man Brand New Day rompió récords de taquilla en julio. Su reestreno incluyó una escena extra con Strange y Wong, que explica dónde están en Doomsday.", "brand", "strange"),
        L(e_dos("wanda_libro", "hulk_brazos", "VISIONQUEST Y ENCORE", "rojo", chip_col=ROJ), "La serie VisionQuest terminó con una escena de Doom y Wanda. Y el reestreno de Endgame, llamado Encore, sumó escenas con Bruce Banner. Todo apuntaba al dieciocho de diciembre.", "visionquest", "diciembre"),
    ]
    B["cap1"] = [
        L(e_capitulo(1, "DOOMSDAY EN 5 MINUTOS", ORO, "doom"), "Capítulo uno. Doomsday en cinco minutos.", "cinco"),
        L(e_ff("doom_mcu", "TIERRA-828", 31, 2), "Todo empieza en la Tierra ochocientos veintiocho, el universo retro de los Cuatro Fantásticos. Allí vive Víctor von Doom, con su esposa y su hijo.", "ochocientos", "hijo"),
        L(e_dos("steve_mjolnir", "peggy_pie", "STEVE Y PEGGY", "azul", chip_col=AZ), "Y allí también se escondieron Steve Rogers y Peggy Carter. Para escapar de un reinicio de la TVA, viajaron a ese universo, donde ninguno de los dos existía.", "steve", "escapar"),
        L(e_ff("doom_magia", "LA TRAGEDIA", 38, 3, sacude=True), "Pero su llegada liberó energía multiversal. Esa energía desfiguró la cara de Doom… y mató a su esposa y a su hijo.", "energía", "hijo"),
        L(e_fig("doom_magia", "VENGANZA", "doom", efecto="hilos"), "Desde ese día, Doom decidió que el multiverso era una abominación. Y que había que terminar con él.", "abominación", "terminar"),
        L(e_foto(5, chip_txt="EL CORAZÓN DEL MUNDO", mov=1), "Para eso fue al árbol que sostiene todas las realidades, Yggdrasil, y le arrancó el corazón. Ese golpe mató a Loki… y empezó a romper el multiverso.", "corazón", "loki"),
        L(e_foto(21, chip_txt="INCURSIONES", mov=2, sacude=True), "Los universos empezaron a chocar entre sí. Incursiones. Uno tras otro, hasta que solo quedaron tres.", "chocar", "tres"),
        L(e_grupo(["sam_pie", "thor_hacha", "antman_scott", "shangchi_baston"], "TIERRA-616 · VENGADORES", "azul", AZ), "El nuestro, el de los Vengadores. Con Sam Wilson, Thor, los Nuevos Vengadores, Wakanda y Talokan.", "vengadores", "wakanda"),
        L(e_cuatro(), "El de los Cuatro Fantásticos, con Reed, Sue, Johnny y Ben.", "fantásticos"),
        L(e_grupo(["xavier_silla", "magneto_pie", "ciclope_pie", "gambit_baston"], "TIERRA-10005 · X-MEN", "mistico", ORO), "Y el de los X-Men del cine de Fox, con Xavier, Magneto, Cíclope y Gambito.", "x-men", "fox"),
        L(e_foto(9, chip_txt="LOS CAÑONES", mov=1), "El plan de los héroes: construir cañones gigantes para destruir los mundos que se acercan, y salvar el propio. Pero para apuntarlos y dispararlos… necesitaban a Doom.", "cañones", "doom"),
        L(e_dos("reed_pie", "doom_brazos", "LA ALIANZA", "doom", chip_col=VER), "Reed Richards confía en él. Y Doom acepta ayudar. Pero en realidad, todo era parte de su plan.", "confía", "plan"),
        L(e_ff("xavier_silla", "XAVIER Y SENTRY", 33, 2), "En nuestra Tierra, Xavier entra en la mente de Bob, el Sentry de Thunderbolts, para que use todo su poder sin despertar a su lado oscuro, el Vacío. Y por unos segundos, Sentry logra separar dos planetas.", "sentry", "vacío"),
        L(e_grupo(["ciclope_arriba", "wolverine_garras", "nightcrawler_salta"], "CENTINELAS", "rojo", ROJ), "Mientras tanto, en el universo de los X-Men, los Centinelas atacan. Los X-Men de Fox pelean su última batalla en su propio mundo.", "centinelas", "batalla"),
        L(e_grupo(["shangchi_anillos", "magneto_capa", "namor_lanza"], "LA ÚLTIMA RESISTENCIA", "azul", (40, 230, 190)), "Shang-Chi, Magneto y Namor unen sus poderes, los anillos, el metal y el agua, para frenar la incursión final. Y fallan.", "shang-chi", "fallan"),
        L(e_ff("antman_salta", "EL SACRIFICIO", 9, 3), "Ant-Man se sacrifica para destruir uno de los cañones desde adentro. Antes de morir, llama a su hija Cassie.", "sacrifica", "cassie"),
        L(e_ff("thor_rayos", "LA FUERZA ODÍN", 35, 4), "Thor reza a su padre Odín, recibe la Fuerza Odín, y pelea contra Doom como nunca. Incluso le arranca la máscara.", "odín", "máscara"),
        L(e_mascara(), "Y debajo está la cara de Tony Stark. Thor se congela. Y en ese segundo, Doom lo mata.", "stark", "mata"),
        L(e_ff("steve_mjolnir", "JAMES ROGERS", 30, 2), "Para terminar su hechizo, Doom necesita un sacrificio puro. Rechaza a Steve… y sacrifica a James, el hijo de Steve y Peggy.", "sacrificio", "james"),
        L(e_foto(1, chip_txt="BATTLEWORLD", mov=1), "Los dos últimos mundos chocan, y con esa energía Doom crea uno nuevo: Battleworld, un planeta hecho con pedazos de todos los universos.", "battleworld", "pedazos"),
        L(e_ff("doom_emperador", "GOD EMPEROR DOOM", 2, 1), "Y Doom se sienta en el trono, vestido de blanco, como el Dios Emperador. El villano ganó.", "emperador", "ganó"),
        L(e_narrador(), "Ese es el resumen. Pero ahora viene lo bueno: lo que pasa después de los créditos.", "resumen", "créditos"),
    ]
    B["cap2"] = [
        L(e_capitulo(2, "LAS ESCENAS POST CRÉDITOS", VERDE, "doom"), "Capítulo dos. Las escenas post créditos, explicadas.", "post"),
        L(e_impacto("¿CUÁNTAS\nHAY?", ORO, "doom", fig="doom_emperador"), "Primero: ¿cuántas hay? Técnicamente, tres momentos: una escena antes de los créditos, un homenaje, y una escena al final de todo.", "tres", "homenaje"),
        L(e_foto(58, chip_txt="ESCENA 1 · BATTLEWORLD", mov=3), "La primera llega justo después del discurso final de Reed. La pantalla se va a negro, y vemos Battleworld desde el espacio.", "negro", "espacio"),
        L(e_nave(), "Una pequeña nave entra en la atmósfera, envuelta en fuego, y se estrella. Es la misma cápsula del comienzo de la película, la que escapó de dos Tierras chocando.", "nave", "cápsula"),
        L(e_ff("iron_tony", "STARK SOLUTIONS", 3, 2), "En la nave dice Stark Solutions. Y adentro hay una variante de Tony Stark, con el pelo más largo y un traje futurista inspirado en Iron Man.", "stark", "variante"),
        L(e_pregunta("¿VOLVIÓ\nIRON MAN?", "iron_alas", "rojo", ORO), "Ojo: no es el Tony que murió en Endgame. Ese murió de verdad. Este es otro Tony, de otro universo, que sobrevivió a una incursión.", "endgame", "otro"),
        L(e_dos("doom_mcu", "iron_pie", "DOWNEY VS DOWNEY", "doom", vs=True), "Y eso prepara algo enorme para Secret Wars: Robert Downey Junior contra Robert Downey Junior. Doom contra Stark.", "downey", "stark"),
        L(e_ff("doom_brazos", "¿POR QUÉ NO HAY STARKS?", 23, 4), "Y fíjate en este detalle: Doom coleccionó héroes de todos los universos… pero ni un solo Tony Stark. Ninguno.", "coleccionó", "ninguno"),
        L(e_teoria(1, "DOOM ELIMINA\nA LOS STARK", "doom_magia"), "Una de las teorías más fuertes: Doom ha estado cazando a todas las versiones de Stark en el multiverso. Él mismo dice que ha matado a miles.", "cazando", "miles"),
        L(e_impacto("BACK IN\nBLACK", ROJ, "rojo", fig="iron_alas"), "Por cierto, los créditos principales usan el mismo mármol blanco y dorado del castillo de Doom. Y suena Back in Black, de AC/DC. La canción de Iron Man.", "mármol", "iron"),
        L(e_ff("xavier_silla", "NUESTRO PROFESOR", 40, 0), "Después viene el momento más emotivo: un homenaje a Patrick Stewart, con su perfil y dos palabras: Nuestro Profesor.", "stewart", "profesor"),
        L(e_cifra(28, "OCTUBRE", "xavier_silla", "mistico", ORO, "PATRICK STEWART · 2026"), "Stewart murió el veintiocho de octubre, unos meses antes del estreno. Doomsday es su última aparición como el Profesor Xavier.", "octubre", "última"),
        L(e_comic("2004", "MF DOOM", "doom_mcu", "ALL CAPS"), "Y en la segunda tanda de créditos suena All Caps, de Madvillain. Un homenaje al rapero MF DOOM, que creó su personaje inspirado en Doctor Doom.", "rapero", "doom"),
        L(e_narrador(), "Y ahora sí: la escena que casi nadie vio.", "nadie"),
        L(e_foto(4, chip_txt="ESCENA FINAL", mov=1), "Después de todos los créditos, volvemos a Battleworld. Una selva prehistórica. Y aparece un dinosaurio rojo gigante.", "selva", "dinosaurio"),
        L(e_ff("redhulk_salta", "RED HULKS", 4, 3, sacude=True), "Encima van Hulks rojos, armados, con pintura de guerra. Un ejército entero, montando tiranosaurios. Y se acaba. Dura unos tres segundos.", "rojos", "tiranosaurios"),
        L(e_foto(49, chip_txt="SOLO EN INFINITY VISION", mov=2), "Y aquí está lo raro: Disney puso esa escena solo en las salas Infinity Vision. Si la viste en una sala normal, no la viste.", "infinity", "normal"),
        L(e_cifra(5500, "SALAS", None, "azul", AZ, "PANTALLA DE +45 PIES"), "Infinity Vision es un formato premium nuevo: pantalla de al menos cuarenta y cinco pies y mejor sonido. Unas cinco mil quinientas salas en el mundo.", "cuarenta", "salas"),
        L(e_pregunta("¿QUIÉN ES\nESE HULK?", "redhulk_pie", "rojo", ROJ), "¿Es el Red Hulk de Thunderbolt Ross, el de Capitán América Un Nuevo Mundo? La película no lo dice. Un Hulk rojo sí aparecía congelado en la colección de Doom.", "ross", "colección"),
        L(e_comic("1978", "#1", "redhulk_estatua", "DEVIL DINOSAUR"), "¿Y el dinosaurio? Todo apunta a Devil Dinosaur, un tiranosaurio rojo creado por Jack Kirby en mil novecientos setenta y ocho.", "devil", "kirby"),
        L(e_impacto("MARVEL\nRIVALS", ROSA, "mistico", fig="redhulk_salta"), "Y hubo una pista: Devil Dinosaur llegó al videojuego Marvel Rivals el quince de mayo. Muchos fans lo vieron como un aviso.", "rivals", "aviso"),
        L(e_comic("2015", "TIE-IN", "redhulk_pie", "GREENLANDS"), "En los cómics de Secret Wars de dos mil quince, Battleworld tenía un reino llamado Greenlands, gobernado por el Rey Rojo, una variante de Red Hulk.", "greenlands", "rey"),
        L(e_foto(50, chip_txt="LA TIERRA SALVAJE", mov=4), "Y Reed nombra la Tierra Salvaje en su discurso final: la selva de dinosaurios de Marvel. Todo eso podría estar mezclado en Battleworld.", "salvaje", "dinosaurios"),
        L(e_impacto("GOD EMPEROR\nDOOM VOLVERÁ", VERDE, "doom", fig="doom_emperador"), "Y el mensaje final en pantalla: God Emperor Doom volverá en Avengers Secret Wars. El diecisiete de diciembre de dos mil veintisiete.", "volverá", "diecisiete"),
    ]
    B["cap3"] = [
        L(e_capitulo(3, "LO QUE NADIE ENTENDIÓ", AZ, "azul"), "Capítulo tres. Lo que nadie entendió, explicado con los cómics.", "cómics"),
        L(e_comic("1962", "#5", "doom_blanco", "FANTASTIC FOUR"), "Primero, el Doom de los cómics: apareció por primera vez en mil novecientos sesenta y dos, en Fantastic Four número cinco, creado por Stan Lee y Jack Kirby.", "sesenta", "kirby"),
        L(e_dos("reed_pie", "doom_blanco", "RIVALES DESDE LA UNIVERSIDAD", "doom", chip_col=VER), "En los cómics, Víctor y Reed estudiaron juntos. Víctor hizo un experimento para hablar con su madre muerta, Reed le advirtió que los cálculos estaban mal… y la máquina le explotó en la cara. Desde ese día, culpa a Reed.", "experimento", "reed"),
        L(e_impacto("EN LA PELÍCULA\nLA CULPA ES DE STEVE", ROJ, "rojo", fig="steve_mjolnir"), "La película cambia eso: la culpa ya no es de Reed, sino de Steve Rogers. Por eso Doom quiere que Steve lo recuerde todo.", "culpa", "steve"),
        L(e_comic("2015", "#1", "doom_emperador", "SECRET WARS"), "Doomsday se basa en Secret Wars de dos mil quince, de Jonathan Hickman y Esad Ribić. En ese cómic, el multiverso muere… y Doom lo rehace.", "hickman", "rehace"),
        L(e_foto(52, chip_txt="BATTLEWORLD = RETAZOS", mov=2), "Battleworld es un solo planeta hecho con los restos de muchos mundos. Cada pedazo es un reino distinto, con su propio gobernante, y todos le obedecen a Doom.", "planeta", "reino"),
        L(e_ff("doom_emperador", "EL DIOS EMPERADOR", 53, 2), "En el cómic, Doom se vuelve casi todopoderoso y se viste de blanco. La película copia esa idea: Doom de blanco, en un castillo de mármol blanco y oro.", "blanco", "mármol"),
        L(e_fig("doom_blanco", "NI DIOS SE CURA LA CARA", "doom"), "Y un detalle precioso del cómic: aun siendo un dios, Doom no se pudo curar la cara. Su máscara sigue ahí.", "dios", "cara"),
        L(e_dos("reed_pie", "strange_pie", "EL PROFETA", "azul", chip_col=AZ), "En la película, Reed se vuelve el predicador de Doom. En el cómic, ese papel era del Doctor Strange, que era el sheriff y la mano derecha de Doom.", "reed", "strange"),
        L(e_dos("sue_escudo", "doom_emperador", "SUE Y MALICE", "doom", chip_col=VER), "Sue aparece vestida como Malice, su versión oscura de los cómics. Y en Secret Wars, Doom la convierte en su esposa.", "malice", "esposa"),
        L(e_dos("cosa_pelea", "antorcha_vuela", "EL MURO Y EL SOL", "rojo", chip_col=ORO), "En el cómic, Ben Grimm se convierte en un muro gigante que protege el reino. Y Johnny Storm se convierte… en el sol de Battleworld.", "muro", "sol"),
        L(e_foto(43, chip_txt="SIN RECUERDOS", mov=2), "En la película, los héroes despiertan en Battleworld sin memoria, con vidas nuevas que Doom escribió para ellos.", "memoria", "nuevas"),
        L(e_ff("steve_mjolnir", "STEVE = NOMAD", 11, 1), "Menos uno: Steve Rogers. Doom quiere que recuerde todo. Su castigo es pelear como gladiador en los fosos. Y se llama Nomad.", "nomad", "gladiador"),
        L(e_comic("1974", "#180", "cap_corre", "NOMAD"), "Nomad tiene historia: en los cómics de mil novecientos setenta y cuatro, Steve dejó de ser Capitán América y se hizo llamar Nomad, el hombre sin patria.", "nomad", "patria"),
        L(e_dos("doom_emperador", "reed_brazo", "¿CÓMO TERMINA?", "doom", vs=True), "¿Y cómo termina en el cómic? El Hombre Molécula le pasa el poder de Doom a Reed Richards… y Reed reconstruye el multiverso.", "molécula", "reconstruye"),
        L(e_comic("2015", "#1", "doom_magia", "LOS BEYONDERS"), "¿Y de dónde sacó Doom el poder para rehacer la realidad? En el cómic, se lo roba a los Beyonders, los seres que estaban destruyendo el multiverso, con ayuda de Strange y del Hombre Molécula.", "beyonders", "molécula"),
        L(e_comic("2015", "#1", "redhulk_pie", "MOON GIRL"), "Y un dato extra sobre Devil Dinosaur: en los cómics modernos, es el compañero de Moon Girl, una niña genio. Si aparece el dinosaurio, Moon Girl podría venir detrás.", "moon", "genio"),
        L(e_teoria(2, "REED SALVARÁ\nEL MULTIVERSO", "reed_pie"), "Por eso muchos creen que Reed, aunque hoy sea el fiel de Doom, va a ser la clave para ganar en Secret Wars.", "reed", "clave"),
        L(e_narrador(), "Y ahora viene la parte que más se está comentando: los errores. Y hay muchos.", "errores", "muchos"),
    ]
    B["cap4"] = [
        L(e_capitulo(6, "LOS ERRORES SIN SENTIDO", ROJ, "rojo"), "Capítulo seis. Los errores sin sentido.", "errores"),
        L(e_error(1, "EL ANCIANO\nDEL BANCO", "cap_avengers"), "Empezamos por el que más se ha comentado: el del banco.", "banco"),
        L(e_ff("cap_avengers", "ENDGAME · 2019", 29, 2), "Al final de Endgame, Steve devuelve las gemas al pasado y se queda a vivir con Peggy. En la última escena, un Steve anciano le entrega el escudo a Sam.", "endgame", "anciano"),
        L(e_dos("steve_mjolnir", "peggy_pie", "OTRO UNIVERSO", "azul", chip_col=AZ), "Pero Doomsday dice otra cosa: que Steve y Peggy no se quedaron en nuestro universo. Que se fueron al de los Cuatro Fantásticos. Y Steve está joven, con barba.", "otro", "joven"),
        L(e_pregunta("¿QUIÉN ES EL\nDEL BANCO?", "sam_escudo", "azul", AZ), "Entonces, si Steve se fue a otro universo, ¿quién envejeció en el nuestro? ¿Quién le dio el escudo a Sam?", "envejeció", "escudo"),
        L(e_dos("sam_escudo", "cap_corre", "UNA BROMA Y YA", "azul", chip_col=ORO), "La película lo resuelve con una broma: le dicen a Sam que el Steve que le dio el escudo era viejo… y que mire a este, que está guapísimo. Y ya.", "broma", "guapísimo"),
        L(e_impacto("NI LOS\nCREADORES", ROJ, "rojo", fig="cap_corre"), "Y no es nuevo: en dos mil diecinueve, los directores y los guionistas de Endgame ya se contradijeron sobre de dónde venía el Steve del banco.", "contradijeron", "banco"),
        L(e_fig("cap_corre", "LA DEFENSA", "azul"), "Para ser justos, hay una forma de salvarlo: si el Steve del banco es otra versión, de otra rama del tiempo, todo encaja. Pero la película nunca lo dice en voz alta.", "justos", "versión"),
        L(e_error(2, "¿POR QUÉ LOKI\nAYUDÓ A STEVE?", "cap_corre"), "Y eso nos lleva al segundo problema: Loki.", "loki"),
        L(e_foto(5, chip_txt="LOKI LOS SALVÓ", mov=3), "Según la película, fue Loki quien salvó a Steve y a Peggy de la TVA, y los llevó al único universo donde ninguno de los dos existía.", "loki", "tva"),
        L(e_pregunta("¿DESDE CUÁNDO\nSON AMIGOS?", "cap_avengers", "mistico", (170, 255, 60)), "¿Pero por qué? La última vez que se vieron de verdad, en Nueva York, Loki quería conquistar la Tierra y Steve le daba puñetazos. Nunca fueron amigos.", "amigos", "puñetazos"),
        L(e_foto(54, chip_txt="EL TRONO DEL FIN DEL TIEMPO", mov=1), "Y hay otro problema: el cuándo. Al final de la serie de Loki, él se sienta en el fin del tiempo y se convierte en el árbol que sostiene el multiverso. Para siempre.", "árbol", "siempre"),
        L(e_pregunta("¿Y TUVO TIEMPO\nPARA ESTO?", None, "mistico", (170, 255, 60)), "Entonces, ¿en qué momento tuvo tiempo de rescatar a Steve y a Peggy, llevarlos a otro universo y darles consejos de vida? No cuadra.", "tiempo", "cuadra"),
        L(e_error(3, "12 AÑOS SIN\nVER A DOOM", "doom_mcu"), "Error número tres. Y este es el que más me rompe la cabeza.", "tres"),
        L(e_cifra(12, "AÑOS", "steve_mjolnir", "azul", AZ, "STEVE EN TIERRA-828"), "Steve vive doce años en el universo de los Cuatro Fantásticos. Doce años.", "doce"),
        L(e_ff("doom_mcu", "UN DICTADOR FAMOSO", 24, 2), "Y en ese universo hay un hombre muy famoso: Víctor von Doom, el genio que gobierna un país entero, Latveria. Sale en la prensa, estudió con Reed Richards.", "famoso", "latveria"),
        L(e_pregunta("¿NI UNA\nPORTADA?", "steve_mjolnir", "azul", ORO), "¿Y en doce años, Steve nunca vio su cara? ¿Ni una portada, ni un noticiero? Porque si la hubiera visto, habría dicho: ese es Tony Stark, mi amigo.", "portada", "stark"),
        L(e_ff("doom_magia", "JUSTO SU LABORATORIO", 36, 3), "Y al revés: la llegada de Steve y Peggy provocó la explosión que mató a la familia de Doom. Ellos llegaron a una casa de campo… pero la energía viaja justo hasta el laboratorio de Doom. No a la ciudad. A él.", "explosión", "laboratorio"),
        L(e_impacto("¿STEVE TUVO\nLA CULPA?", ROJ, "rojo", fig="steve_mjolnir"), "Por eso muchos se preguntan si Steve realmente causó la tragedia de Doom. Loki le había dicho que ese viaje era seguro.", "culpa", "seguro"),
        L(e_narrador(), "Espera, que el siguiente es todavía más raro. Y tiene que ver con los X-Men.", "raro", "x-men"),
        L(e_fig("doom_brazos", "LA DEFENSA", "doom"), "¿La posible defensa? Doom es un hechicero. Pudo esconder su cara con magia, o Steve pudo evitar a propósito todo lo que pasaba fuera de su granja. Pero de nuevo: no se explica.", "hechicero", "explica"),
        L(e_error(4, "LA BOMBA\nDE MAGNETO", "magneto_capa"), "Error número cuatro: la bomba de Magneto.", "magneto"),
        L(e_foto(41, chip_txt="DOS TIERRAS", mov=2, sacude=True), "Al principio, en el universo de los X-Men, hay otra Tierra en el cielo, a punto de chocar con la suya. Y en esa otra Tierra vive… un Spider-Man con la cara de Tobey Maguire.", "tierra", "chocar"),
        L(e_dos("wolverine_garras", "deadpool_katanas", "MISIÓN SIN REGRESO", "rojo", chip_col=ORO), "Cíclope manda a dos en una nave, con una bomba: Wolverine y Deadpool. Un viaje solo de ida. Allá, Wolverine termina peleando con ese Spider-Man.", "wolverine", "deadpool"),
        L(e_ff("magneto_capa", "MAGNETO LA DETONA", 21, 4, sacude=True), "La bomba no explota… y entonces Magneto la mete en el planeta con su poder, y la otra Tierra desaparece. Con ese Spider-Man adentro.", "magneto", "desaparece"),
        L(e_pregunta("¿PARA QUÉ\nLOS MANDARON?", "magneto_pie", "mistico", (235, 60, 200)), "Un momento: si Magneto solo podía hacerlo, ¿para qué mandaron a Wolverine y a Deadpool en una misión suicida? Y además, Magneto estaba dentro de la atmósfera y no muere.", "magneto", "muere"),
        L(e_dos("wolverine_pie", "deadpool_saluda", "VIVOS… EN EL SÓTANO", "rojo", chip_col=ROJ), "Y lo de Wolverine y Deadpool tampoco se queda ahí. Parecen muertos, y después resulta que Doom los tenía guardados en su colección. ¿Cuándo? ¿Cómo? Pasa fuera de pantalla.", "colección", "pantalla"),
        L(e_error(5, "¿DÓNDE ESTÁ\nLA GENTE?", "hulk_ruge"), "Error número cinco: ¿dónde está la gente?", "gente"),
        L(e_foto(28, chip_txt="CIUDADES VACÍAS", mov=1), "En esta película chocan universos y desaparecen Tierras enteras con miles de millones de personas. Pero no vemos civiles corriendo. Las ciudades parecen vacías.", "civiles", "vacías"),
        L(e_ff("guardianes_grupo", "¿Y EL ESPACIO?", 42, 2), "Y no es solo la Tierra: un universo también es el espacio. ¿Qué pasa con los skrulls, con los Guardianes? Nadie en el espacio parece preocuparse.", "espacio", "guardianes"),
    ]
    B["cap5"] = [
        L(e_capitulo(7, "MÁS ERRORES", ROJ, "rojo"), "Capítulo siete. Más errores… y todavía no llegamos al peor.", "errores", "peor"),
        L(e_error(6, "TALOKAN NO ERA\nTAN FÁCIL", "namor_lanza"), "Error número seis: Talokan.", "talokan"),
        L(e_ff("namor_pie", "WAKANDA Y TALOKAN", 34, 1), "Para el plan de los héroes en nuestra Tierra, la fuente de energía está en el fondo del mar. Hay que juntar a Wakanda y Talokan, dos reinos que no se soportan.", "wakanda", "talokan"),
        L(e_pregunta("¿NO ERA\nSECRETO?", "talokan_pie", "azul", (40, 230, 190)), "¿Pero Talokan no estaba escondido en lo más profundo del océano, tan oculto que nadie sabía que existía? En la película, parece que llegas y ya.", "escondido", "nadie"),
        L(e_error(7, "LA LLAMADA ENTRE\nUNIVERSOS", "antman_agacha"), "Error número siete. Y este duele, porque es la escena más emotiva.", "siete", "emotiva"),
        L(e_ff("antman_salta", "DENTRO DEL CAÑÓN", 9, 2), "Scott Lang está dentro del cañón, en el universo de los Cuatro Fantásticos. Sabe que no va a salir. Y llama a su hija Cassie para dictarle la receta de su bizcocho favorito.", "cañón", "cassie"),
        L(e_pregunta("¿QUÉ COMPAÑÍA\nTIENE SEÑAL?", "antman_scott", "rojo", ROJ), "Pero Scott está en un universo y Cassie en otro. ¿Cómo funciona esa llamada? ¿Qué compañía de teléfono tiene cobertura entre universos?", "llamada", "universos"),
        L(e_comic("MCU", "PORTALES", "strange_escudo", "CRUZAR UNIVERSOS"), "Hasta ahora, para cruzar el multiverso hacía falta un portal, la magia de Strange o una máquina gigante. Aquí basta un celular.", "portal", "celular"),
        L(e_fig("antman_scott", "LA DEFENSA", "rojo"), "La defensa más usada: la llamada pasa por la nave de los Cuatro Fantásticos, que sí viaja entre universos. Tiene sentido… pero la película no lo muestra.", "nave", "muestra"),
        L(e_error(8, "LOKI MUERE\nFUERA DE PANTALLA", "doom_magia"), "Error número ocho, y para muchos fans es el peor: Loki y la TVA.", "loki", "tva"),
        L(e_foto(54, chip_txt="LOKI YA ESTABA MUERTO", mov=2), "Dos temporadas enteras de la serie de Loki… y Thor llega al árbol y se encuentra a Loki muerto. Lo mataron antes de que empezara la película.", "temporadas", "muerto"),
        L(e_ff("doom_magia", "MAGIA EN LA TVA", 33, 3), "Y en la serie nos explicaron que la TVA está fuera del espacio y del tiempo. Allí las gemas del infinito no sirven de nada: las usaban como pisapapeles. ¿Cómo usa Doom su magia ahí dentro?", "tva", "magia"),
        L(e_ff("thor_hacha", "EL BIFROST", 6, 1), "Y Thor llega al árbol con el Bifrost, el puente de Asgard. Pero el Bifrost sirve para viajar entre los nueve reinos… no para salir del tiempo.", "bifrost", "tiempo"),
        L(e_impacto("EL ÚNICO QUE\nVIAJABA", (170, 255, 60), "mistico"), "Loki era el único personaje que podía moverse por el multiverso a su antojo. Y en la película más multiversal de todas… aparece muerto en la primera escena.", "multiverso", "muerto"),
        L(e_error(9, "EL PODER DE ODÍN\nNO ALCANZA", "thor_rayos"), "Error número nueve: Thor.", "thor"),
        L(e_foto(30, chip_txt="INFINITY WAR · LA ESTRELLA", mov=1), "Acuérdate de Infinity War: Thor, sin martillo, se pone delante del rayo de una estrella entera para encender la forja. Y sobrevive.", "estrella", "sobrevive"),
        L(e_ff("thor_rayos", "LA FUERZA ODÍN", 35, 3), "En Doomsday reza a su padre, recibe la Fuerza Odín, el poder más grande de Asgard… y Doom lo mata.", "odín", "mata"),
        L(e_pregunta("¿AGUANTA UNA\nESTRELLA PERO NO A DOOM?", "thor_grito", "azul", (120, 200, 255)), "O sea: sin poderes extra, aguanta una estrella. Con el poder de Odín, no aguanta a Doom. La película lo justifica con un segundo de duda al ver la cara de Tony.", "estrella", "duda"),
        L(e_foto(55, chip_txt="¿UN VALHALLA COMPARTIDO?", mov=2), "Y otra pregunta: Thor está en el universo de los Cuatro Fantásticos y le reza a Odín, que es de nuestro universo. ¿Cómo le llega la oración? ¿Hay un solo cielo para todos?", "oración", "cielo"),
        L(e_fig("thor_rayos", "LA DEFENSA", "azul"), "La defensa: Thor no murió por falta de poder, sino por dudar. Ver la cara de su mejor amigo lo desarmó. Y eso es muy Thor: su corazón siempre fue su punto débil.", "dudar", "corazón"),
        L(e_error(10, "¿DIGNO O\nNO DIGNO?", "steve_mjolnir"), "Error número diez: el martillo.", "martillo"),
        L(e_ff("steve_mjolnir", "MJOLNIR NO SE MUEVE", 21, 2), "Después de la muerte de Thor, Steve corre por el martillo, como en Endgame. Y esta vez no se mueve. Ya no es digno.", "martillo", "digno"),
        L(e_fig("doom_brazos", "LA EXPLICACIÓN DE DOOM", "doom"), "Doom dice que Steve, después de una vida de sacrificio, eligió algo para él mismo: irse con Peggy. Y por eso el martillo ya no le responde.", "peggy", "responde"),
        L(e_pregunta("¿EN QUÉ\nQUEDAMOS?", "steve_mjolnir", "azul", AZ), "Pero eso pasó hace doce años, y en otras partes de la película Steve sí puede levantar el martillo. ¿En qué quedamos? Además, quien lo explica es Doom, el que lleva toda la película mintiendo.", "doce", "mintiendo"),
        L(e_narrador(), "Y ya que hablamos de Doom, vamos con su plan. Porque cuanto más lo piensas, más agujeros tiene.", "plan", "agujeros"),
        L(e_error(11, "EL PLAN\nDE DOOM", "doom_mcu"), "Error número once: el plan de Doom.", "plan"),
        L(e_dos("reed_pelea", "doom_mcu", "¿CONFIAR EN ÉL?", "doom", vs=True), "Reed, el hombre más listo de su mundo, le da la llave de los cañones a un dictador con máscara, capucha y poderes de hechicero. Y no ve venir la traición.", "reed", "traición"),
        L(e_pregunta("SI NO AYUDABA,\n¿NO GANABA IGUAL?", "doom_magia", "doom", VER), "Y algo peor: si Doom simplemente se negaba a ayudar, los cañones no se disparaban y su plan funcionaba igual. ¿Para qué tanto teatro?", "negaba", "teatro"),
        L(e_foto(46, chip_txt="EL APAGADO DEL CAÑÓN", mov=3), "Doom cambia la secuencia para que nadie pueda apagar el cañón antes de disparar. Solo se puede apagar mientras dispara. Justo el hueco perfecto para que alguien se sacrifique.", "apagar", "sacrifique"),
        L(e_fig("doom_magia", "DEPENDÍA DE MAGNETO", "doom"), "Y todo su plan dependía de que Magneto destruyera la Tierra de enfrente. Si Magneto fallaba, el plan de Doom se caía.", "magneto", "plan"),
        L(e_impacto("LAS BRUJAS\nINMORTALES", VERDE, "doom", fig="doom_magia"), "Y sus brujas vuelven a la vida cuando las matas. Nadie puede vencerlas. Si Doom tenía eso desde el principio, ¿para qué necesitaba los cañones?", "brujas", "cañones"),
        L(e_error(12, "SHURI Y\nJOHN WALKER", "sam_escudo"), "Y antes de cerrar los errores, dos más que los fans no perdonan. Shuri, la mente más brillante de Marvel, la que construye armas y trajes que nadie más puede hacer…", "shuri", "brillante"),
        L(e_pregunta("¿LA SOLUCIÓN\nERA WALKER?", "sam_pie", "azul", AZ), "…y la solución termina saliendo de John Walker, el Agente de Estados Unidos. Shuri y Walker salvando el mundo casi de rebote.", "walker", "rebote"),
        L(e_error(13, "EL DOLOR DEL\nGUARDIÁN ROJO", "antman_scott"), "Y el Guardián Rojo, el padre de Yelena, se derrumba por la muerte de Ant-Man y se lo echa en cara a los Cuatro Fantásticos.", "guardián", "ant-man"),
        L(e_pregunta("¿SE CONOCÍAN\nDE ANTES?", "antman_agacha", "rojo", ROJ), "Pero el Guardián Rojo no conocía a Scott. Se vieron por primera vez unas horas antes. Es bonito que le duela, pero parece más una escena puesta para que nosotros lloremos.", "conocía", "lloremos"),
        L(e_error(14, "STEVE TIENE\n126 AÑOS", "cap_corre"), "Y uno de números: Peggy dice que Steve tiene ciento veintiséis años.", "ciento", "años"),
        L(e_impacto("1918 → 117 AÑOS\n¿NO ERAN 126?", AZ, "azul", fig="cap_avengers"), "Steve nació en mil novecientos dieciocho. Endgame pasa en dos mil veintitrés, y después vivió doce años con Peggy. Haz la cuenta: no te da ciento veintiséis.", "dieciocho", "cuenta"),
        L(e_ff("xavier_silla", "¿QUÉ X-MEN SON?", 40, 2), "Y otra: ¿de qué línea de tiempo son estos X-Men? Mística aparece viva y con poderes… pero en X-Men La Batalla Final, esa versión de Mística perdió su mutación.", "mística", "mutación"),
        L(e_pregunta("¿QUÉ CAUSÓ LA\nPRIMERA INCURSIÓN?", "doom_magia", "rojo", ROJ), "Y la pregunta que nadie responde: ¿qué causó la incursión del principio, la de la cápsula de Stark? ¿Chocan universos o chocan planetas? La película mezcla las dos cosas.", "causó", "planetas"),
        L(e_error(15, "MÍSTICA\nDESAPARECE", "mistica_pie"), "Error número quince: Mística.", "mística"),
        L(e_ff("mistica_pie", "¿DÓNDE ESTÁ?", 41, 1), "Aparece en el universo de los X-Men, dice un par de frases… y desaparece. Rondador Nocturno dice que la buscó y no la encontró. Y la película no lo vuelve a tocar.", "rondador", "encontró"),
        L(e_dos("nightcrawler_salta", "mistica_pie", "MADRE E HIJO", "mistico", chip_col=(80, 210, 255)), "Para colmo, en los cómics Mística es la madre de Rondador Nocturno. Y ni Magneto ni Xavier, que la conocen hace décadas, preguntan por ella.", "madre", "décadas"),
        L(e_dos("gambit_carta", "antorcha_fuego", "¿NO TE SUENA?", "rojo", chip_col=ROSA), "Y otro detallito: en Deadpool y Wolverine, Gambito peleó al lado de una Antorcha Humana con la cara de Chris Evans. Y en Doomsday ve a Steve Rogers… y ni pestañea.", "gambito", "evans"),
    ]
    B["reinos"] = [
        L(e_capitulo(4, "LOS REINOS DE BATTLEWORLD", VERDE, "doom"), "Y ya que Battleworld va a ser el escenario de Secret Wars, veamos cómo era en los cómics. Porque ahí están las pistas.", "battleworld", "pistas"),
        L(e_foto(58, chip_txt="DOOMSTADT · LA CAPITAL", mov=1), "En el centro está Doomstadt, la capital, donde vive el Dios Emperador en su castillo. Desde ahí gobierna todos los reinos.", "doomstadt", "capital"),
        L(e_ff("thor_hacha", "LOS THORS", 52, 2), "La policía de Battleworld son los Thors: cientos de versiones de Thor de distintos universos, con sus martillos, al servicio de Doom.", "thors", "policía"),
        L(e_pregunta("¿Y SI THOR VUELVE\nCOMO POLICÍA?", "thor_grito", "azul", (120, 200, 255)), "Imagínate eso en el cine: Thor muere en Doomsday… y en Secret Wars aparece otro Thor, sin memoria, trabajando para Doom.", "thor", "memoria"),
        L(e_ff("cosa_pelea", "EL ESCUDO", 39, 3), "Al sur hay un muro gigante llamado el Escudo. Del otro lado están las Tierras Muertas, llenas de zombis, Ultrones y monstruos. Y en el cómic, ese muro protector es Ben Grimm, la Cosa.", "escudo", "grimm"),
        L(e_foto(45, chip_txt="EL KILLISEUM", mov=2), "Hay un coliseo donde los prisioneros pelean a muerte, el Killiseum. Igual que los fosos donde Doomsday deja a Steve Rogers como gladiador.", "coliseo", "gladiador"),
        L(e_foto(56, chip_txt="LA TIERRA SALVAJE", mov=1), "Y hay reinos de todo tipo: la Tierra Salvaje con dinosaurios, las Greenlands del Rey Rojo, un mundo de mutantes, uno de zombis… Cada uno es un pedazo de un universo muerto.", "dinosaurios", "muerto"),
        L(e_dos("wolverine_pie", "deadpool_saluda", "¿DÓNDE DESPIERTAN?", "rojo", chip_col=ORO), "Por eso es tan interesante dónde despiertan Wolverine, Deadpool y los demás en la película: cada uno podría vivir en un reino distinto.", "despiertan", "reino"),
        L(e_comic("2016", "#1", "doom_blanco", "INFAMOUS IRON MAN"), "Y un dato que conecta todo: después de Secret Wars, en dos mil dieciséis, Doom se convirtió en Infamous Iron Man. Víctor von Doom con la armadura de Iron Man, tratando de ser un héroe.", "infamous", "héroe"),
        L(e_dos("doom_mcu", "iron_alas", "DOOM + IRON MAN", "doom", chip_col=ORO), "O sea: en los cómics, Doom ya tomó el lugar de Tony Stark una vez. Y en el cine, tiene su cara. No puede ser casualidad.", "lugar", "casualidad"),
    ]
    B["cap6"] = [
        L(e_capitulo(8, "LAS TEORÍAS DE ANT-MAN", ROJ, "rojo"), "Capítulo ocho. Las teorías de Ant-Man.", "ant-man"),
        L(e_ff("antman_scott", "SCOTT LANG", 9, 1), "La muerte de Ant-Man fue el momento más triste de la película. Pero en internet hay una teoría que se volvió viral el diecinueve de diciembre.", "triste", "viral"),
        L(e_receta(), "Al principio de la película, antes de salir, Scott toma cuatro viales de partículas Pym. Y en la llamada, le dice a Cassie que cuatro huevos nunca son demasiados.", "cuatro", "huevos"),
        L(e_foto(48, chip_txt="LA RECETA ERA UN CÓDIGO", mov=2), "Los fans creen que la receta del bizcocho era un mensaje en clave: ponte el traje, junta a tus amigos, y actúa rápido, sin perder tiempo.", "clave", "rápido"),
        L(e_foto(44, chip_txt="EL REINO CUÁNTICO", mov=1), "Y después, Cassie entra al reino cuántico con Kate Bishop y Kamala Khan. Ellas tres no mueren en la película.", "cuántico", "mueren"),
        L(e_teoria(3, "ANT-MAN SE\nENCOGIÓ A TIEMPO", "antman_salta"), "La teoría: Scott usó las partículas Pym para encogerse y escapar al reino cuántico justo antes de la explosión.", "encogerse", "explosión"),
        L(e_impacto("SIN CUERPO\nNO HAY MUERTE", ORO, "rojo", fig="antman_agacha"), "Y la regla de oro de los cómics: si no ves el cuerpo, no está muerto. Y en el reino cuántico, los cuerpos son… muy pequeños.", "cuerpo", "pequeños"),
        L(e_grupo(["antman_scott", "capmarvel_pie", "spidey_salta"], "¿JÓVENES VENGADORES?", "rojo", ROJ), "Y eso abriría la puerta a los Jóvenes Vengadores en Secret Wars: Cassie, Kate, Kamala… la nueva generación.", "jóvenes", "generación"),
        L(e_pregunta("¿TE LA\nCREES?", "antman_agacha", "rojo", ROJ), "¿El problema? Si Scott sobrevive, su sacrificio pierde fuerza. Y Marvel ya lo hizo con el reino cuántico en Endgame. ¿Tú te la crees?", "sacrificio", "crees"),
        L(e_capitulo(9, "¿THOR MURIÓ DE VERDAD?", (120, 200, 255), "azul"), "Capítulo nueve. ¿Thor murió de verdad?", "thor"),
        L(e_ff("thor_grito", "UNA EJECUCIÓN", 35, 2), "La muerte de Thor fue rapidísima: casi no hubo tiempo de procesarla. Y por eso muchos fans no se la creen.", "rapidísima", "creen"),
        L(e_foto(6, chip_txt="VALHALLA", mov=3), "Teoría uno: Valhalla. Los asgardianos que mueren van allí, donde ya están Odín, Loki y Jane Foster. Y Odín ya le dio poderes a Thor desde el más allá.", "valhalla", "más allá"),
        L(e_teoria(4, "RUNE KING\nTHOR", "thor_rayos"), "Teoría dos: el Rey de las Runas. En los cómics, Thor se sacrifica en Yggdrasil y regresa como Rune King Thor, uno de los seres más poderosos de Marvel. Y la película tiene todas las piezas: la Fuerza Odín y el árbol.", "runas", "árbol"),
        L(e_cifra(3, "VECES", "doom_magia", "mistico", (170, 255, 60), "LOKI MURIÓ EN LOS CÓMICS"), "Y en Marvel la muerte casi nunca es definitiva: solo en el cine, Loki ya murió tres veces.", "muerte", "tres"),
    ]
    B["cap8"] = [
        L(e_capitulo(10, "¿DÓNDE ESTÁN LOS DEMÁS?", (255, 140, 60), "mistico"), "Capítulo diez. ¿Dónde están los Guardianes de la Galaxia… y los demás?", "guardianes"),
        L(e_ff("guardianes_vol3", "LOS GUARDIANES", 27, 1), "En la película más grande del multiverso no aparece ni un solo Guardián de la Galaxia. Ni Star-Lord, ni Rocket, ni Groot.", "guardianes", "groot"),
        L(e_impacto("MARVEL NO LO\nHA EXPLICADO", ROJ, "rojo", fig="guardianes_grupo"), "Y lo importante: Marvel no ha explicado por qué. Ni los Russo ni Kevin Feige lo han dicho.", "explicado", "feige"),
        L(e_foto(42, chip_txt="EL FINAL DE VOL. 3", mov=2), "Lo que sí sabemos: al final de Guardianes Volumen tres, el equipo se separó. Rocket lidera un equipo nuevo, y Quill volvió a la Tierra con su abuelo.", "separó", "abuelo"),
        L(e_impacto("STAR-LORD\nVOLVERÁ", ORO, "mistico", fig="guardianes_vol3"), "Y la película terminaba con un mensaje: el legendario Star-Lord volverá. Chris Pratt bromeó que su silla en el anuncio del elenco debía estar muy lejos.", "volverá", "silla"),
        L(e_pregunta("¿SU TIERRA\nCHOCA Y NO VIENE?", "guardianes_grupo", "rojo", ORO), "Y aquí el error: dos planetas a punto de chocar con la Tierra natal de Quill, donde está su abuelo… y él ni aparece.", "chocar", "abuelo"),
        L(e_pregunta("¿Y JAMES GUNN?", "guardianes_vol3", "mistico", (255, 140, 60)), "Y otro detalle real: James Gunn, el director que creó a los Guardianes en el cine, se fue a dirigir DC Studios. Sin él, el equipo quedó en pausa.", "gunn", "pausa"),
        L(e_teoria(5, "LOS GUARDIANES\nLLEGAN EN SECRET WARS", "guardianes_grupo"), "Por eso muchos fans creen que Marvel los guardó a propósito: una gran entrada en Secret Wars, como cuando llegaron en Infinity War y cambiaron toda la película.", "guardó", "infinity"),
        L(e_cuatro(), "La explicación más lógica: los Cuatro Fantásticos ocupan el lugar cósmico que antes tenían los Guardianes, y meter más personajes saturaba la película.", "cósmico", "saturaba"),
        L(e_dos("strange_escudo", "capmarvel_pie", "STRANGE Y CAPITANA MARVEL", "mistico", chip_col=ORO), "Doctor Strange y la Capitana Marvel tampoco están. Su ausencia se explica en una escena extra del reestreno de Spider-Man Brand New Day, con Strange y Wong.", "strange", "brand"),
        L(e_fig("strange_pie", "CUMBERBATCH LO CONFIRMÓ", "mistico"), "Benedict Cumberbatch ya había confirmado que no estaría en Doomsday, pero sí en Secret Wars. En la película, Strange apenas sale en una broma.", "cumberbatch", "broma"),
        L(e_ff("spidey_amazing", "¿QUÉ SPIDER-MAN ES?", 31, 3), "¿Y el Spider-Man de Tom Holland? No aparece. El que sí sale es una variante de Tobey Maguire, con el traje del arte conceptual de Alex Ross para las películas de Sam Raimi. En su mundo el periódico se llama el Weekly Bugle, no el Daily Bugle: por eso se cree que es otra versión. Y muere cuando su Tierra explota.", "metálico", "raimi"),
        L(e_dos("wanda_manos", "hulk_pie", "WANDA Y BANNER", "rojo", chip_col=ROJ), "Wanda tuvo su escena con Doom al final de VisionQuest. Y Bruce Banner apareció en el reestreno de Endgame, Encore. Pero en Doomsday no pelean.", "visionquest", "encore"),
        L(e_grupo(["strange_pie", "wanda_pie", "spidey_pose", "hulk_brazos"], "LOS QUE FALTAN", "mistico", ORO), "Se acaba el mundo, se acaban todos los universos… y la mitad de los héroes de Marvel no se enteran, o están demasiado ocupados para venir.", "universos", "ocupados"),
        L(e_narrador(), "Y ahora sí: el error más grande de toda la película. El que no tiene ninguna explicación.", "grande", "explicación"),
    ]
    B["cap9"] = [
        L(e_capitulo(12, "EL ERROR MÁS GRANDE", ORO, "doom"), "Capítulo doce. El error más grande.", "grande"),
        L(e_mascara(), "Doom es Robert Downey Junior. Tiene la cara de Tony Stark. Thor se la ve, lo llama Tony, y Doom le responde que ha matado a miles de versiones de Stark.", "downey", "miles"),
        L(e_pregunta("¿POR QUÉ TIENE\nLA CARA DE TONY?", "doom_mcu", "doom", VER), "Pero la película nunca explica por qué Doom tiene la cara de Tony. Nunca. ¿Es una versión de Stark de otro universo? Nada. Se queda en el aire.", "cara", "aire"),
        L(e_dos("doom_emperador", "iron_tony", "DOS DOWNEY EN UN MUNDO", "doom", vs=True), "Y lo peor: en la escena de la cápsula, llega otro Tony. Ya tenemos a dos Robert Downey en el mismo mundo. Uno es dios. El otro es Tony. Y nadie sabe por qué se parecen.", "dos", "dios"),
        L(e_ff("cap_avengers", "STEVE LO SABRÍA", 13, 1), "Y vuelve el error del principio: si Doom se parece tanto a Tony, ¿cómo es que Steve, que conocía esa cara mejor que nadie, vivió doce años en su universo sin darse cuenta?", "steve", "doce"),
        L(e_pregunta("¿THOR Y STEVE\nSOSPECHABAN?", "thor_hacha", "azul", (120, 200, 255)), "Hay un detalle: durante la película, Steve y Thor miran a Doom con sospecha, mucho antes de que se quite la máscara. ¿Reconocían sus gestos? La película no responde.", "sospecha", "gestos"),
        L(e_teoria(6, "DOOM ES UN STARK\nDE OTRO UNIVERSO", "doom_mcu"), "La teoría más popular: Doom es la versión de Tony Stark de su universo. Un Stark que eligió otro camino. Y por eso caza a los demás Stark: no quiere que nadie le recuerde quién pudo ser.", "versión", "pudo"),
        L(e_teoria(7, "EL ÚLTIMO STARK\nVIENE A ACABARLO", "iron_alas"), "Y la otra: el Tony que llega en la cápsula es el único que puede vencerlo, porque es el único que lo conoce por dentro. Lo veremos en Secret Wars.", "cápsula", "secret"),
    ]
    B["cap10"] = [
        L(e_capitulo(15, "TAQUILLA HISTÓRICA", ORO, "doom"), "Capítulo quince. Una taquilla histórica.", "taquilla"),
        L(e_cifra(180, "MILLONES", "doom_mcu", "doom", ORO, "PRIMER DÍA · EE. UU."), "A pesar de las críticas, Doomsday hizo ciento ochenta millones de dólares en su primer día en Estados Unidos. Récord absoluto.", "ciento ochenta", "récord"),
        L(e_cifra(365, "MILLONES", "doom_emperador", "doom", VER, "FIN DE SEMANA · RÉCORD"), "Y trescientos sesenta y cinco millones en su primer fin de semana. El mejor estreno de la historia en Estados Unidos, por encima de Spider-Man Brand New Day.", "trescientos", "historia"),
        L(e_cifra(975, "MILLONES", "thor_rayos", "azul", AZ, "EN TODO EL MUNDO"), "En todo el mundo, novecientos setenta y cinco millones en un solo fin de semana. El segundo mejor estreno global de la historia.", "novecientos", "global"),
        L(e_foto(12, chip_txt="DUNESDAY", mov=2), "Y eso compitiendo el mismo fin de semana con Dune Parte Tres, que se quedó con las pantallas IMAX. A ese duelo lo llamaron Dunesday.", "dune", "dunesday"),
        L(e_cifra(2943, "MILLONES", "iron_alas", "rojo", ROJ, "ENDGAME · RÉCORD MUNDIAL"), "La gran pregunta es si podrá alcanzar a Endgame, que volvió a ser la película más taquillera de la historia, con dos mil novecientos cuarenta y tres millones de dólares.", "endgame", "taquillera"),
        L(e_dos("doom_magia", "thor_grito", "CRÍTICA VS PÚBLICO", "rojo", vs=True), "Pero la crítica fue dura. Muchos críticos la destrozaron, mientras que el público le dio un ochenta y cuatro por ciento de aprobación.", "crítica", "ochenta"),
    ]
    B["muertes"] = [
        L(e_capitulo(5, "QUIÉN MURIÓ Y QUIÉN NO", ROJ, "rojo"), "Antes de los errores, aclaremos algo que confunde a todo el mundo: quién murió de verdad… y quién solo desapareció.", "murió", "desapareció"),
        L(e_grupo(["thor_grito", "antman_salta"], "MUERTOS CONFIRMADOS", "rojo", ROJ), "Muertos confirmados: Thor, ejecutado por Doom. Ant-Man, dentro del cañón. Y Loki, con el corazón del árbol arrancado.", "thor", "loki"),
        L(e_dos("ciclope_rayo", "nightcrawler_salta", "LOS X-MEN CAEN", "mistico", chip_col=ORO), "Cíclope se queda atrás y suelta todo su poder contra los Centinelas para que los demás escapen. Veintiséis años después de su primera película, James Marsden tiene su gran final. Y Rondador Nocturno muere apuñalado, sin encontrar a Mística.", "cíclope", "rondador"),
        L(e_ff("spidey_sentado", "SPIDER-MAN DE TOBEY", 41, 2), "El Spider-Man de Tobey Maguire muere cuando su Tierra explota. Y Mobius, junto a casi toda la TVA, muere fuera de pantalla por orden de Doom.", "tobey", "mobius"),
        L(e_ff("doom_magia", "VALERIA Y MALACHI", 38, 1), "Y las dos muertes que mueven toda la historia: Valeria y Malachi von Doom, la esposa y el hijo de Víctor. Y después, James Rogers.", "valeria", "james"),
        L(e_ff("xavier_silla", "XAVIER · ¿MUERTO?", 40, 3), "Xavier intenta ayudar a Bob a controlar su poder de Sentry, metido en su mente. Pero una de las brujas de Doom lo ataca con magia oscura, y se presume que muere.", "xavier", "brujas"),
        L(e_grupo(["gambit_carta", "shangchi_anillos", "magneto_capa", "namor_lanza"], "DESTINO DESCONOCIDO", "mistico", ORO), "Y una lista enorme queda en el aire: Yelena, Gambito, Sentry, Shang-Chi, Magneto y Namor. Pelean hasta el final para separar las Tierras… y la película no vuelve a mostrarlos.", "yelena", "aire"),
        L(e_foto(41, chip_txt="SENTRY · ¿CAYÓ?", mov=3), "De todos ellos, el que parece más muerto es Sentry: se ve su cuerpo cayendo mientras las dos Tierras chocan. Pero, otra vez, no hay un plano final que lo confirme.", "sentry", "confirme"),
        L(e_pregunta("¿Y CASSIE, KATE\nY KAMALA?", "antman_scott", "rojo", ROJ), "Y Cassie, Kate Bishop y Kamala Khan tampoco aparecen muertas. Entraron al reino cuántico. Guarda ese dato, que lo vamos a necesitar en las teorías.", "cassie", "cuántico"),
        L(e_ff("doom_emperador", "LA COLECCIÓN DE DOOM", 47, 2), "Y los que Doom guardó en su colección, como Wolverine y Deadpool, despiertan en Battleworld con vidas nuevas. No están muertos: están reescritos.", "colección", "reescritos"),
    ]
    B["huevos"] = [
        L(e_capitulo(11, "EASTER EGGS QUE TE PERDISTE", ROSA, "mistico"), "Capítulo once. Los easter eggs que seguro te perdiste.", "easter"),
        L(e_ff("doom_brazos", "EL CASCO DE KANG", 23, 2), "Uno: cuando Reed visita a Doom en Latveria, en el salón del trono hay un casco de Kang roto, sobre un pedestal. Nadie dice su nombre, pero el mensaje es claro.", "kang", "roto"),
        L(e_impacto("KANG ERA EL\nPLAN ORIGINAL", (180, 80, 255), "mistico", fig="doom_magia"), "Y tiene sentido: Kang iba a ser el gran villano de esta saga. Marvel cambió de rumbo después de despedir a Jonathan Majors.", "kang", "villano"),
        L(e_fig("doom_magia", "KHONSHU Y EL DARKHOLD", "doom"), "En ese mismo salón hay un báculo roto que parece el de Khonshu, el dios de Moon Knight. Y un libro abierto que recuerda al Darkhold, el libro maldito de Wanda.", "khonshu", "darkhold"),
        L(e_dos("doom_mcu", "wanda_libro", "DIOSES Y BEYONDERS", "doom", chip_col=VER), "Doom cuenta que recorrió el multiverso absorbiendo el poder de seres enormes: dioses, Beyonders, hechiceros. Y que ninguno fue tan difícil como la Bruja Escarlata.", "beyonders", "escarlata"),
        L(e_comic("1984", "#1", "doom_blanco", "BEYONDERS"), "Y los Beyonders son clave: en el cómic de Secret Wars, son los seres que destruyen el multiverso. Su nombre aquí no es casualidad.", "beyonders", "casualidad"),
        L(e_dos("reed_pie", "doom_mcu", "COMPAÑEROS EN EL MIT", "azul", chip_col=AZ), "Se confirma que Reed y Víctor fueron amigos en el MIT, como en los cómics. Y el MIT también es la universidad de Tony Stark en nuestro universo.", "mit", "stark"),
        L(e_ff("antorcha_fuego", "¿PAPÁ SE PRENDE EN FUEGO?", 31, 1), "James, el hijo de Steve, le pregunta a su papá si él también puede convertirse en fuego. Un guiño a cuando Chris Evans fue la Antorcha Humana en dos mil cinco y dos mil siete.", "fuego", "antorcha"),
        L(e_dos("cap_corre", "peggy_pie", "TODO EL DÍA", "azul", chip_col=AZ), "Cuando Steve intenta liberar a Peggy, le dice: puedo hacerlo. Y ella le responde: ¿todo el día? La frase de Steve desde la primera película.", "puedo", "día"),
        L(e_ff("peggy_pie", "LA CANCIÓN DEL BAILE", 31, 3), "Y vuelve a sonar la canción con la que Steve y Peggy bailaron al final de Endgame. Ese baile por fin pasó.", "canción", "baile"),
        L(e_grupo(["ciclope_arriba", "wolverine_pie", "gambit_baston", "nightcrawler_agacha"], "A MÍ, MIS X-MEN", "mistico", ORO), "Cíclope por fin dice la frase clásica de los cómics en plena batalla: a mí, mis X-Men.", "cíclope", "x-men"),
        L(e_dos("xavier_silla", "magneto_pie", "EL TABLERO DE AJEDREZ", "mistico", chip_col=ORO), "Patrick Stewart e Ian McKellen comparten una escena en la mansión, junto a un tablero de ajedrez. Como en las películas de Fox.", "ajedrez", "fox"),
        L(e_dos("deadpool_saluda", "wolverine_garras", "POR TU IZQUIERDA", "rojo", chip_col=ROJ), "Deadpool se queja de que debió decir por tu izquierda cuando llegó a salvar a Wolverine. La frase de Sam en Endgame.", "izquierda", "endgame"),
        L(e_ff("antman_scott", "SUPER AMIGOS", 8, 2), "Scott habla de los aspirantes a súper amigos de Cassie, un guiño a los Jóvenes Vengadores. Y le muestra su libro de memorias, el de Quantumania.", "amigos", "memorias"),
        L(e_fig("antman_agacha", "EL MONSTRUO COME GALLETAS", "rojo"), "Más easter eggs: cuando Scott ve a Bestia por primera vez, lo compara con el Monstruo Come Galletas de Plaza Sésamo.", "bestia", "galletas"),
        L(e_ff("antman_scott", "EN VIVO DESDE NUEVA YORK", 31, 2), "Y en otro momento, Scott suelta la frase con la que empieza Saturday Night Live: en vivo desde Nueva York.", "saturday", "nueva york"),
        L(e_dos("wolverine_garras", "spidey_sentado", "EL TEMA DE DOC OCK", "rojo", chip_col=ROJ), "Cuando aparece Spider-Man para enfrentar a Wolverine, suena el tema de Doctor Octopus de Spider-Man dos. Y Spider-Man le dice a Wolverine que está cerca de los cincuenta años.", "octopus", "cincuenta"),
        L(e_foto(33, chip_txt="UN CÓDIGO PARA STAN LEE", mov=2), "En la TVA hay un código escondido en homenaje a Stan Lee, el creador de casi todos estos personajes.", "stan", "homenaje"),
        L(e_foto(28, chip_txt="SAQUEOS EN LA TIERRA", mov=1), "Kate Bishop y Kamala Khan hablan de saqueos en las calles, y en una televisión aparece el congresista Gary dando un mensaje al público. El mundo real también se está cayendo.", "kate", "kamala"),
        L(e_fig("thor_rayos", "PRIMERA VEZ CONFIRMADA", "azul"), "Y un dato para los fans: los fans sospechaban que Thor ya había usado la Fuerza Odín, pero Doomsday es la primera vez que se confirma en pantalla.", "odín", "confirma"),
    ]
    B["top10"] = [
        L(e_capitulo(14, "10 COSAS SIN SENTIDO", ROJ, "rojo"), "Y antes de la taquilla, un repaso rápido, a toda velocidad: las diez cosas que no tienen ningún sentido en Doomsday.", "diez", "sentido"),
        L(e_error(10, "UN CELULAR\nMULTIVERSAL", "antman_scott"), "Número diez. Scott le habla por celular a su hija, que está en otro universo. Los demás necesitan una nave para comunicarse. ¿Qué plan de datos tiene Ant-Man?", "celular", "datos"),
        L(e_error(9, "SOBREVIVEN A\nUN PLANETA", "deadpool_saluda"), "Número nueve. Un planeta explota con Deadpool y Wolverine encima… y después aparecen enteritos en la colección de Doom. ¿Los sacó antes? Nadie lo mostró.", "planeta", "colección"),
        L(e_error(8, "MIL AÑOS EN\nUN ÁRBOL NUEVO", "thor_hacha"), "Número ocho. Thor dice que visitó el árbol del multiverso hace mil años. Pero ese árbol nació al final de la serie de Loki. ¿Qué visitó entonces? ¿El terreno?", "árbol", "terreno"),
        L(e_error(7, "EL MARTILLO SE\nENTERÓ TARDE", "steve_mjolnir2"), "Número siete. Steve usa el martillo de Thor… hasta que deja de ser digno. La razón, según Doom: se fue con Peggy. ¡Pero eso pasó años antes! ¿Al martillo le avisaron tarde?", "martillo", "tarde"),
        L(e_error(6, "LA BRUJA\nDISFRAZADA", "doom_magia"), "Número seis. Una bruja de Doom se disfraza de Mobius para engañar a Steve… y le cuenta dónde está la copia de seguridad del universo. ¿Es espía o soporte técnico?", "bruja", "soporte"),
        L(e_error(5, "¿QUÉ\nEXPERIMENTO?", "doom_mcu"), "Número cinco. Doom culpa a Steve por la muerte de su familia, porque su llegada arruinó un experimento. ¿Cuál experimento? No se sabe. ¿Por qué estaba su hijo ahí? Tampoco. ¿La prueba? La palabra del villano.", "experimento", "villano"),
        L(e_error(4, "UN ÁLBUM DE\nFIGURITAS", "hulk_brazos"), "Número cuatro. ¿Cómo atrapó Doom a Hulk? Te lo cuentan en el reestreno de Endgame. ¿Y a Strange? En el de Spider-Man. ¿Y a la Capitana Marvel? En ninguna parte. Más que una trama, parece un álbum de figuritas.", "hulk", "álbum"),
        L(e_error(3, "EL SEÑOR\nDE LA BANCA", "cap_avengers"), "Número tres. En Endgame, un Steve anciano le entrega el escudo a Sam. Ahora resulta que se mudó a otro universo y termina joven, de gladiador de Doom. Entonces, ¿quién era el señor de la banca?", "banca", "gladiador"),
        L(e_error(2, "¿Y LOS DEMÁS\nPLANETAS?", "guardianes_vol3"), "Número dos. Antes, en una incursión chocaban universos enteros. Ahora solo chocan las Tierras. ¿Y los demás planetas? ¿Y los Guardianes de la Galaxia? ¿Nadie les avisó? Este iba a ser el número uno… hasta que recordé el siguiente.", "planetas", "guardianes"),
        L(e_error(1, "LO MÁS IMPORTANTE\nPASA FUERA", "doom_brazos"), "Número uno. Loki sostiene todo el multiverso, y Doom lo mata y le arranca el corazón. ¿Cómo supo dónde estaba? ¿Cómo llegó? ¿Cómo lo venció? Fuera de cámara. Lo más importante de la película… no está en la película.", "loki", "cámara"),
        L(e_pregunta("¿DOS ENTRADAS PARA\nUNA SOLA PELÍCULA?", "doom_emperador", "doom", VER), "Y antes de que alguien diga que todo esto lo van a explicar en Secret Wars: ¿desde cuándo hay que comprar dos entradas para entender una sola película? Dime en los comentarios cuál de estas diez tiene una explicación que se me escapa.", "entradas", "comentarios"),
    ]
    B["detras"] = [
        L(e_capitulo(13, "DETRÁS DE CÁMARAS", ORO, "doom"), "Capítulo trece. Detrás de cámaras.", "cámaras"),
        L(e_foto(13, chip_txt="REINO UNIDO · ABRIL 2025", mov=1), "El rodaje empezó en el Reino Unido en abril de dos mil veinticinco. Los Russo lo anunciaron con una foto de una silla… con un guiño a Doom.", "rodaje", "silla"),
        L(e_dos("doom_mcu", "cap_avengers", "DOS PELÍCULAS SEGUIDAS", "doom", chip_col=ORO), "Doomsday y Secret Wars se rodaron una detrás de la otra, en Londres, para ahorrar tiempo. Los Russo dijeron que la historia sería un reto para el público.", "londres", "reto"),
        L(e_foto(31, chip_txt="WINDSOR GREAT PARK", mov=2), "Parte se filmó en Windsor Great Park, donde reconstruyeron la casa de Steve y Peggy de Endgame. Según la prensa británica, Marvel pagó millones por usar ese parque.", "windsor", "millones"),
        L(e_impacto("MAYO → DICIEMBRE\n2026", VER, "doom", fig="doom_brazos"), "Al principio iba a estrenarse en mayo de dos mil veintiséis. Al final llegó el dieciocho de diciembre.", "mayo", "diciembre"),
        L(e_cifra(150, "MINUTOS", "thor_hacha", "azul", AZ, "DURACIÓN"), "Dura ciento cincuenta minutos. Y en Infinity Vision, como un minuto más, por la escena extra.", "ciento cincuenta", "minuto"),
        L(e_cifra(563, "MILLONES", "steve_mjolnir", "rojo", ROJ, "VISTAS DEL TRÁILER EN 24 H"), "Y el tráiler final tuvo quinientos sesenta y tres millones de vistas en veinticuatro horas.", "quinientos", "horas"),
    ]
    B["secret"] = [
        L(e_capitulo(16, "LO QUE VIENE EN SECRET WARS", VERDE, "doom"), "Capítulo dieciséis. Lo que viene en Secret Wars.", "secret"),
        L(e_impacto("17 DIC\n2027", VERDE, "doom", fig="doom_emperador"), "Avengers Secret Wars llega el diecisiete de diciembre de dos mil veintisiete. Un año exacto para armar todas las teorías.", "diecisiete", "teorías"),
        L(e_dos("iron_tony", "doom_emperador", "STARK CONTRA DOOM", "doom", vs=True), "Uno: el Tony de la cápsula contra el Dios Emperador. La pelea que nos prometieron cuando Downey volvió.", "tony", "emperador"),
        L(e_ff("steve_mjolnir", "NOMAD EN LA ARENA", 45, 3), "Dos: Steve, el único que recuerda todo, peleando en los fosos de Battleworld. Él es la chispa de la rebelión.", "steve", "rebelión"),
        L(e_dos("reed_pie", "sue_campo", "¿DESPERTARÁN?", "azul", chip_col=AZ), "Tres: los Cuatro Fantásticos recordando quiénes son. Y si el cómic es la guía, Reed tendrá la última palabra.", "recordando", "reed"),
        L(e_grupo(["strange_escudo", "spidey_salta", "capmarvel_pie", "wanda_manos"], "LOS QUE FALTAN", "mistico", ORO), "Cuatro: los que faltaron. Strange ya está confirmado. Y Spider-Man, la Capitana Marvel y Wanda tienen todo para volver.", "strange", "volver"),
        L(e_grupo(["guardianes_vol3"], "¿LOS GUARDIANES?", "rojo", ORO), "Cinco: los Guardianes. Si Star-Lord va a volver, como prometieron, Secret Wars es la oportunidad perfecta.", "guardianes", "perfecta"),
        L(e_ff("redhulk_salta", "LOS REINOS DE BATTLEWORLD", 56, 4), "Y seis: los reinos de Battleworld. Si ya vimos la Tierra Salvaje con Hulks rojos y dinosaurios, imagínate lo que falta.", "reinos", "dinosaurios"),
    ]
    B["ver"] = [
        L(e_capitulo(17, "QUÉ VER ANTES DE SECRET WARS", AZ, "azul"), "Y como regalo: lo que tienes que ver antes de Secret Wars, para llegar al cine sin perderte nada.", "ver", "secret"),
        L(e_ff("iron_tony", "1 · ENDGAME", 29, 1), "Uno: Avengers Endgame. Para entender a Steve, a Peggy, al escudo y al banco. Y la muerte de Tony, que ahora pesa el doble.", "endgame", "tony"),
        L(e_foto(54, chip_txt="2 · LOKI, TEMPORADA 2", mov=1), "Dos: la segunda temporada de Loki. Ahí nace el árbol que Doom destruye. Sin esa serie, la muerte de Loki no tiene sentido.", "loki", "árbol"),
        L(e_ff("strange_escudo", "3 · MULTIVERSO DE LA LOCURA", 30, 2), "Tres: Doctor Strange en el Multiverso de la Locura. Ahí se explican las incursiones por primera vez en el cine.", "strange", "incursiones"),
        L(e_ff("spidey_pose", "4 · SIN CAMINO A CASA", 31, 3), "Cuatro: Spider-Man Sin Camino a Casa. Para entender por qué volver a ver a Tobey Maguire es tan especial.", "spider-man", "tobey"),
        L(e_dos("deadpool_katanas", "wolverine_garras", "5 · DEADPOOL Y WOLVERINE", "rojo", chip_col=ROJ), "Cinco: Deadpool y Wolverine. Ahí volvió Gambito, y ahí está la broma de Chris Evans como la Antorcha Humana.", "deadpool", "gambito"),
        L(e_grupo(["sam_pie", "redhulk_pie"], "6 · UN NUEVO MUNDO", "rojo", ROJ), "Seis: Capitán América Un Nuevo Mundo. Ahí Thunderbolt Ross se convierte en Red Hulk. Clave para la escena de los dinosaurios.", "ross", "dinosaurios"),
        L(e_grupo(["antman_scott", "shangchi_baston"], "7 · THUNDERBOLTS", "azul", AZ), "Siete: Thunderbolts. Ahí nace el equipo de Yelena y aparece Bob, el Sentry.", "thunderbolts", "sentry"),
        L(e_cuatro(), "Ocho: Los Cuatro Fantásticos Primeros Pasos. Para conocer la Tierra ochocientos veintiocho, el universo donde empieza todo.", "fantásticos", "veintiocho"),
        L(e_dos("wanda_libro", "spidey_salta", "9 · VISIONQUEST Y BRAND NEW DAY", "mistico", chip_col=ORO), "Nueve: VisionQuest y Spider-Man Brand New Day, con sus escenas extra. Ahí se explica qué pasó con Wanda, con Strange y con Wong.", "visionquest", "wong"),
        L(e_ff("doom_emperador", "10 · DOOMSDAY OTRA VEZ", 49, 2), "Y diez: Doomsday otra vez. En una sala Infinity Vision, para ver la escena de los Hulks rojos.", "doomsday", "hulks"),
        L(e_dos("doom_magia", "doom_emperador", "EL VILLANO MÁS GRANDE", "doom", chip_col=VER), "Y una última reflexión: Thanos borró a la mitad del universo. Doom borró el multiverso entero… y lo rehízo a su gusto. Por eso muchos fans ya lo llaman el villano más grande que ha tenido Marvel en el cine.", "thanos", "villano"),
    ]
    B["momentos"] = [
        L(e_impacto("LOS 10 MEJORES\nMOMENTOS", ORO, "doom", fig="thor_grito"), "Y ahora, para quitarnos el mal sabor de los errores: los diez mejores momentos de Doomsday.", "diez", "momentos"),
        L(e_ff("doom_emperador", "#10 · EL NACIMIENTO DE BATTLEWORLD", 1, 1), "Número diez: el nacimiento de Battleworld. Dos mundos chocando, y de esa energía, un planeta nuevo hecho de pedazos.", "diez", "battleworld"),
        L(e_ff("xavier_silla", "#9 · STEWART Y McKELLEN", 40, 2), "Número nueve: Patrick Stewart e Ian McKellen juntos una última vez, frente al tablero de ajedrez. Sabiendo que fue la despedida de Stewart, duele el doble.", "nueve", "despedida"),
        L(e_dos("wolverine_garras", "spidey_sentado", "#8 · WOLVERINE VS SPIDER-MAN", "rojo", vs=True), "Número ocho: Wolverine contra el Spider-Man de Tobey Maguire. Con el tema de Doctor Octopus de Spider-Man dos sonando de fondo.", "ocho", "octopus"),
        L(e_ff("xavier_silla", "#7 · SENTRY SEPARA PLANETAS", 41, 3, sacude=True), "Número siete: Sentry sosteniendo un planeta entero para que no choque con otro. El poder más bruto que hemos visto en Marvel.", "siete", "planeta"),
        L(e_grupo(["ciclope_rayo", "wolverine_pie", "gambit_carta", "nightcrawler_salta"], "#6 · A MÍ, MIS X-MEN", "mistico", ORO), "Número seis: Cíclope gritando a mí, mis X-Men. Veintiséis años esperando escucharlo en el cine.", "seis", "x-men"),
        L(e_ff("ciclope_arriba", "#5 · EL ÚLTIMO RAYO", 30, 4, sacude=True), "Número cinco: el sacrificio de Cíclope, soltando todo su rayo contra los Centinelas para que los demás escapen.", "cinco", "rayo"),
        L(e_ff("peggy_pie", "#4 · EL BAILE", 48, 1), "Número cuatro: Steve y Peggy, en su casa, con la canción del baile de Endgame. La vida que Steve se ganó.", "cuatro", "baile"),
        L(e_ff("antman_scott", "#3 · LA LLAMADA", 48, 2), "Número tres: la llamada de Scott a Cassie. Con o sin teoría, es la escena más humana de toda la película.", "tres", "humana"),
        L(e_ff("thor_rayos", "#2 · LA FUERZA ODÍN", 35, 3, sacude=True), "Número dos: Thor rezando a su padre y recibiendo la Fuerza Odín. Por primera vez confirmada en pantalla.", "dos", "odín"),
        L(e_mascara(), "Y número uno: la máscara de Doom cayendo al suelo. Thor ve la cara de Tony… y todo el cine se queda en silencio.", "uno", "silencio"),
    ]
    B["cierre"] = [
        L(e_capitulo(18, "MI OPINIÓN", VERDE, "doom"), "Y para terminar: mi opinión.", "opinión"),
        L(e_narrador(), "Doomsday tiene momentos enormes: Thor con la Fuerza Odín, Steve de vuelta, la máscara cayendo, y un villano que gana de verdad.", "enormes", "gana"),
        L(e_ff("doom_emperador", "UN VILLANO QUE GANA", 59, 1), "Downey como Doom es de lo mejor de la película. Frío, triste y aterrador.", "downey", "aterrador"),
        L(e_pregunta("PERO TIENE\nAGUJEROS", "steve_mjolnir", "rojo", ROJ), "Pero tiene agujeros por todas partes. Y muchos se los deja a Secret Wars para que los arregle.", "agujeros", "secret"),
        L(e_dos("steve_mjolnir", "doom_emperador", "EL HÉROE Y EL DIOS", "doom", vs=True), "Lo que más me gustó: la película se atreve a que los héroes pierdan. Como Infinity War, termina con el villano sentado en su trono. Y eso deja con ganas de más.", "pierdan", "trono"),
        L(e_pregunta("¿DEMASIADOS\nPERSONAJES?", "guardianes_grupo", "rojo", ROJ), "Lo que menos: son tantos personajes que muchos aparecen poco, y momentos clave, como la muerte de Loki, pasan fuera de pantalla.", "personajes", "pantalla"),
        L(e_ff("redhulk_salta", "LA ESCENA QUE CASI NADIE VIO", 56, 1), "Y una crítica que comparten muchos fans: poner la escena post créditos solo en salas Infinity Vision. Es una escena de tres segundos, pero es la que prepara Secret Wars, y la mayoría del público no la vio.", "crítica", "público"),
        L(e_ff("xavier_silla", "UNA DESPEDIDA DIGNA", 40, 2), "Y lo más emotivo, sin duda: la despedida de Patrick Stewart. Verlo una última vez como Xavier, sabiendo que ya no está, le da a la película un peso que no esperábamos.", "stewart", "peso"),
        L(e_estrellas_x("MI NOTA PARA DOOMSDAY", 4), "¿Mi nota? Cuatro de cinco. Épica, emocionante… pero con demasiadas preguntas sin respuesta.", "cuatro"),
        L(e_grupo(["doom_mcu", "thor_hacha", "antman_scott", "redhulk_pie"], "COMICS-STORE.COM.CO", "doom", ORO), "Y si quieres las figuras de este video, como Doom, Thor, Ant-Man o Red Hulk, las encuentras en Comics Store: comics store punto com punto co.", "figuras", "comics"),
        L(e_cta_x(), "Ahora te toca a ti: ¿cuál de estos errores te pareció el peor? ¿Y cuál se me escapó? Comenta ERROR, y si hay suficientes, hacemos la segunda parte. Suscríbete. ¡Nos vemos en el próximo video!", "error", "próximo"),
    ]
    return B

ORDEN = ("intro", "antes", "cap1", "cap2", "cap3", "reinos", "muertes", "cap4", "cap5", "cap6", "cap8", "huevos", "cap9", "detras", "top10", "cap10", "secret", "ver", "momentos", "cierre")

FOTO_AMB = {1: "cosmos+viento", 2: "magia", 3: "explosion+fuego", 4: "viento+trueno", 5: "magia+cosmos", 6: "magia+campanas", 7: "cosmos+magia",
            8: None, 9: "maquina+tension", 10: None, 11: "multitud", 12: None, 21: "explosion+cosmos", 22: "explosion+cosmos", 23: "magia", 24: "tormenta",
            26: "maquina", 27: "cosmos", 28: "viento+fuego", 29: "cosmos", 30: "explosion+cosmos", 31: "noche", 33: "magia", 34: None, 35: "magia", 36: "maquina", 38: "explosion+magia", 40: "magia"}
FOTO_CLIMA = {3: "fuego", 4: "viento", 9: "tormenta", 21: "explosion", 22: "explosion", 24: "tormenta", 28: "fuego", 38: "explosion"}
CLAVE_AMB = [("thor", "tormenta"), ("odín", "trueno+magia"), ("doom", "magia"), ("incursi", "explosion+cosmos"), ("loki", "magia"), ("cañón", "maquina"), ("hulk", "impacto"), ("dinosaur", "impacto+viento")]

def preparar(esc):
    for fn, txt, _ in esc:
        low = txt.lower(); a = None
        if getattr(fn, "foto", None): a = FOTO_AMB.get(fn.foto); fn.clima = FOTO_CLIMA.get(fn.foto)
        else:
            a = next((v for k, v in CLAVE_AMB if k in low), None)
            if not a: a = {"impacto": "magia+impacto", "capitulo": "cosmos", "error": "impacto", "teoria": "magia", "estrellas": "magia", "cifra": "maquina"}.get(fn.__name__)
        if a and fn.__name__ != "narrador": fn.amb = a
    return clima.envolver(esc)

def guion_yt():
    B = bloques(); solo = os.environ.get("SOLO"); esc = []
    partes = {"1": ("intro", "antes", "cap1", "cap2"), "2": ("cap3", "reinos", "muertes", "cap4"), "3": ("cap5", "cap6", "cap8", "huevos"),
              "4": ("cap9", "detras", "top10", "cap10"), "5": ("secret", "ver", "momentos", "cierre")}
    p_ = os.environ.get("PARTE")
    for k in (partes[p_] if p_ else [solo] if solo else ORDEN): esc += B[k]
    esc = preparar(esc)
    re_ = [i for i, e in enumerate(esc) if e[0].__name__ == "narrador" and i > 1]
    return esc, re_


# ---------------------------------------------------------------- versiones cortas (verticales nativas 1080x1920)
def _sin_narr(esc): return [e for e in esc if e[0].__name__ != "narrador"]
def _todo():
    B = bloques(); esc = []
    for k in ORDEN: esc += B[k]
    return esc
def _tr(esc, desde, hasta): return _sin_narr(_tramo(esc, desde, hasta))
CTA_YT = "Esto es solo una parte. Mira Doomsday explicado completo, cuarenta minutos, en nuestro canal de YouTube. Comenta DOOM."
def guion_corto(v):
    esc = _todo()
    G_ = {
     "fb1": (L(e_impacto("LAS ESCENAS\nPOST CRÉDITOS", VERDE, "doom", fig="doom_emperador"), "Las escenas post créditos de Doomsday, explicadas.", "post"),
             _tr(esc, "La primera llega justo después", "Y eso prepara algo enorme") + _tr(esc, "Después de todos los créditos, volvemos", "Y hubo una pista")),
     "fb2": (L(e_impacto("¿ANT-MAN Y THOR\nSIGUEN VIVOS?", ROJ, "rojo", fig="antman_salta"), "¿Ant-Man y Thor siguen vivos? Las teorías que están explotando.", "vivos"),
             _tr(esc, "La muerte de Ant-Man fue el momento", "Y en Marvel la muerte casi nunca")),
     "fb3": (L(e_impacto("10 COSAS SIN\nSENTIDO", ROJ, "rojo", fig="doom_brazos"), "Diez cosas que no tienen ningún sentido en Doomsday.", "diez"),
             _tr(esc, "Número diez. Scott le habla", "Número uno. Loki sostiene")),
     "fb4": (L(e_impacto("¿DÓNDE ESTÁN LOS\nGUARDIANES?", ORO, "mistico", fig="guardianes_vol3"), "¿Dónde están los Guardianes de la Galaxia en Doomsday?", "guardianes"),
             _tr(esc, "En la película más grande del multiverso", "Se acaba el mundo, se acaban todos")),
     "tt1": (L(e_impacto("RED HULK\nSOBRE UN T-REX", ROJ, "rojo", fig="redhulk_salta"), "Un Hulk rojo montando un tiranosaurio. Te explico esa escena.", "tiranosaurio"),
             _tr(esc, "Después de todos los créditos, volvemos", "En los cómics de Secret Wars de dos mil quince")),
     "tt2": (L(e_impacto("IRON MAN\nVUELVE", ORO, "rojo", fig="iron_tony"), "Al final de Doomsday… vuelve Tony Stark.", "stark"),
             _tr(esc, "La primera llega justo después", "Una de las teorías más fuertes")),
     "tt3": (L(e_impacto("LA RECETA ERA\nUN CÓDIGO", ROJ, "rojo", fig="antman_scott"), "La receta de Ant-Man era un mensaje en clave.", "clave"),
             _tr(esc, "Al principio de la película, antes de salir, Scott", "Y la regla de oro de los cómics")),
     "tt4": (L(e_impacto("LA CARA\nDE DOOM", VERDE, "doom", fig="doom_mcu"), "¿Por qué Doom tiene la cara de Tony Stark?", "cara"),
             _tr(esc, "Doom es Robert Downey Junior. Tiene la cara", "La teoría más popular: Doom es la versión")),
    }
    g, tramo = G_[v]; g[0].amb = "impacto+magia"
    return preparar([g] + tramo + [L(e_cta_x(youtube=True), CTA_YT, "youtube", "doom")])

if __name__ == "__main__":
    v = sys.argv[1]; out = sys.argv[2]
    esc, re_ = guion_yt() if v == "yt" else (guion_corto(v), None)
    if os.environ.get("CONTAR"):
        n = sum(len(e[1].split()) for e in esc); print(v, len(esc), "escenas", n, "palabras ≈", round(n / 171, 1), "min"); sys.exit()
    if os.environ.get("HOJA"):
        tiles = []
        for fn, txt, cl in esc:
            fr = fn(1.8, 4.0).convert("RGB"); tiles.append(fr.resize((fr.width // 6, fr.height // 6)))
        tw, th = tiles[0].size; cols = 8; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (tw * cols, th * rows))
        for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * tw, (i // cols) * th))
        sh.save(out); print("hoja", len(tiles)); sys.exit()
    render(esc, out, regancho_idx=re_, musica="epica", pron=PRON, estilo="neon", colores=COLORES,
           formato="horizontal" if lib.HORIZONTAL else "vertical", y_sub=250)
