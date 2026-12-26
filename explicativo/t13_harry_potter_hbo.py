"""Comics Store · HARRY POTTER (HBO) EPISODIOS 1 Y 2 EXPLICADOS — casas, varitas, personajes, diferencias y teorías (YouTube ~40 min).
Mismo formato que t12 (Doomsday). Uso:
  FORMATO=horizontal python3 t13_harry_potter_hbo.py yt salida.mp4      (PARTE=1..5 para renderizar por partes)
  CONTAR=1 ... yt x   |   HOJA=1 ... yt hoja.jpg   |   SOLO=casas ...
  Cortos verticales: python3 t13_harry_potter_hbo.py tt1|tt2|tt3|tt4|fb1|fb2|fb3|fb4 salida.mp4
Figuras: biblioteca/figuras/harrypotter (tienda de Fernando). Fondos: biblioteca/fondos/harrypotter (ChatGPT de Fernando).
Pronunciación: hp/pron_hp.py (todo en español, inglés solo para personas reales)."""
import os, sys, shutil, math, random
os.environ.setdefault("SEMILLA", "harry_potter_hbo")
os.environ.setdefault("NARR_TOMAS_H", "h1_0r,h2_0r")
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(HERE)
os.environ.setdefault("FIG_DIR", os.path.join(KIT, "biblioteca", "figuras", "harrypotter"))
os.environ.setdefault("IMG_DIR", "/home/claude/hp/img")
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "hp"))
IMG = os.environ["IMG_DIR"]; BIB = os.path.join(KIT, "biblioteca", "fondos", "harrypotter")

FONDOS = {1: "hp_godric", 2: "hp_privet", 3: "hp_alacena", 4: "hp_zoo", 5: "hp_cartas", 6: "hp_choza", 7: "hp_callejon", 8: "hp_banco",
          9: "hp_boveda", 10: "hp_varitas", 11: "hp_anden", 12: "hp_tren", 13: "hp_lago", 14: "hp_gran_salon", 15: "hp_taburete",
          16: "hp_dormitorio", 17: "hp_piedra"}
os.makedirs(IMG, exist_ok=True)
for n, nombre in FONDOS.items():
    dst = os.path.join(IMG, f"{n:02d}.jpg")
    if not os.path.exists(dst): shutil.copy(os.path.join(BIB, nombre + ".jpg"), dst)

import lib as _lib, teoria_figuras as _TF
if not _lib.HORIZONTAL:
    _TF.narrador_escena = lambda *a, **k: (lambda t, d: _TF.cosmos(t, "mistico"))
import clima
from t03_asi_nacio_doom import *
from t03_asi_nacio_doom import _tramo, _foto, L
from t01_strange_doom import e_spoilers
import teoria_figuras as TF
from motor import render
import poderes; poderes.activar()
import movimiento as MV
from functools import lru_cache as _lru
from pron_hp import PRON as PRON_HP

@_lru(maxsize=24)
def _foto_dof(n):
    im = _foto(n)
    if im is None: return None
    sm = im.resize((im.width // 3, im.height // 3)).filter(ImageFilter.GaussianBlur(1.2)).resize(im.size, Image.BILINEAR)
    sm.alpha_composite(Image.new("RGBA", sm.size, (0, 0, 0, 50))); return sm

@_lru(maxsize=8)
def _rayos_luz(ang, col):
    L_ = Image.new("RGBA", (W // 3, H // 3), (0, 0, 0, 0)); d = ImageDraw.Draw(L_); rng = random.Random(ang)
    for i in range(7):
        x = rng.uniform(0, W / 3); w_ = rng.uniform(15, 45)
        d.polygon([(x, -10), (x + w_, -10), (x + w_ + 160, H / 3 + 10), (x + 160, H / 3 + 10)], fill=col + (rng.randint(18, 40),))
    return L_.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR)

POLVO = [(random.Random(i).random(), random.Random(i + 50).random(), random.Random(i + 9).uniform(.02, .06), random.Random(i + 3).uniform(1.5, 3.5)) for i in range(40)]
HUMO_F = {9}; LUZ = {14, 15, 11, 8, 10}; CHISPA_F = {7, 10, 14, 15, 17}

def fondo_vivo(n, t, d, mov=1, prof=False):
    """Cámara de cine, fondo desenfocado detrás de las figuras, rayos de luz, polvo mágico."""
    im = _foto_dof(n) if prof else _foto(n)
    if im is None: return cosmos(t, "mistico")
    u = MV.tween(t, 0, max(.1, d), "sine_inout"); zz = 1.0 + .08 * u
    mx, my = im.width - W / zz, im.height - H / zz
    modos = [(.5, .5, .5, .5), (.3, .5, .7, .5), (.7, .5, .3, .5), (.5, .65, .5, .35), (.4, .4, .6, .6)]
    x0, y0, x1, y1 = modos[mov % len(modos)]
    ox = mx * (x0 + (x1 - x0) * u); oy = my * (y0 + (y1 - y0) * u)
    c = im.crop((int(ox), int(oy), int(ox + W / zz), int(oy + H / zz))).resize((W, H), Image.BILINEAR)
    if n in LUZ: c.alpha_composite(_rayos_luz(n, (255, 235, 190)))
    dd = ImageDraw.Draw(c); col = (255, 225, 150, 130) if n in CHISPA_F else (255, 240, 210, 100)
    for x, y, v, s_ in POLVO:
        X = (x * W + math.sin(t * .7 + y * 9) * 30) % W; Y = (y * H - t * v * H) % H
        dd.ellipse((X - s_, Y - s_, X + s_, Y + s_), fill=col)
    if n in HUMO_F: poderes.humo(c, t, W * .5, H * 1.05, H * .9, (90, 80, 80), n=16, seed=n, fuerza=.7)
    return c

def e_foto(n, fig=None, chip_txt=None, mov=0, lado="c", sacude=False, oscuro=.18, alto=None, boom=False):
    def f(t, d):
        c = fondo_vivo(n, t, d, mov or 1, prof=bool(fig))
        if oscuro: c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * oscuro))))
        if boom: poderes.explosion(c, t, W * .62, H * .45, t0=.35, col=(120, 255, 140))
        if fig:
            x = {"c": W / 2, "i": P(W * .3, W * .26), "d": P(W * .7, W * .74)}[lado]
            figura(c, fig, x, PISO, alto or h_fit(fig, FH * 1.05, P(W * .8, W * .48)), t, {"c": "sube", "i": "izq", "d": "der"}[lado])
        if chip_txt: chip(c, chip_txt, W / 2, P(1840, 1010), color_de(fig) if fig else ORO, P(44, 42), MV.tween(t, .45, .35, "back_out"))
        flash(c, t, .12); vineta(c, 140)
        return shake(c, t, 14) if (sacude or boom) else c
    f = S("foto", f); f.foto = n; return f

def e_ff(fig, chip_txt=None, n=14, mov=1, lado="c", sacude=False):
    return e_foto(n, fig=fig, chip_txt=chip_txt, mov=mov, lado=lado, sacude=sacude)

ORO_ = (255, 200, 80); ROJ = (220, 40, 50); VER = (60, 200, 110); AZ = (70, 130, 255); AMA = (255, 210, 40); BRONCE = (205, 140, 70)
MOR = (170, 110, 255); PLATA = (200, 210, 220)
TF.COLOR_FIG.update({"harry": ORO_, "ron": (255, 140, 60), "hermione": (255, 200, 140), "trio": ORO_, "dumbledore": MOR, "mcgonagall": VER,
    "snape": PLATA, "voldemort": (60, 255, 120), "draco": VER, "quirrell": MOR, "hagrid": (255, 160, 60), "ollivander": (255, 230, 170),
    "fluffy": ROJ, "hedwig": (230, 240, 255), "varita": ORO_, "varitas": ORO_, "hogwarts": ORO_})
COLORES = (ORO_, ROJ)
PRON = dict(PRON_HP)

def e_impacto(txt, col=ORO_, pal="mistico", sub=None, fig=None):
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

if not HZ:
    def e_narrador(*a, **k): return S("narrador", lambda t, d: cosmos(t, "mistico"))

def e_cifra(valor, etiqueta, fig=None, pal="mistico", col=ORO_, chip_txt=None):
    def f(t, d):
        c = cosmos(t, pal)
        if fig: figura(c, fig, P(W * .5, W * .2), PISO, P(700, 640), t, "izq", alpha=1.)
        contador_futuros(c, t, P(W / 2, W * .6), P(950, 470), valor, col=col, etiqueta=etiqueta)
        if chip_txt: chip(c, chip_txt, P(W / 2, W * .6), P(1250, 700), col, P(42, 40), eo(pr(t, 1.2, .3)))
        particulas(c, t, col, n=25); return zoom(c, t, d, 1.0, 1.06)
    return S("cifra", f)

def e_pregunta(txt, fig=None, pal="mistico", col=ORO_):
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

def e_tarjeta(etiqueta, titulo, fig=None, col=ORO_, pal="mistico", sello=None):
    """Tarjeta numerada (DIFERENCIA 3, EASTER EGG 5, TEORÍA 2...) con la figura a un lado."""
    def f(t, d):
        c = cosmos(t, pal, velocidad=1.4); mandala(c, P(W / 2, W * .74), P(950, 520), P(420, 360), t, col, .4)
        if fig: figura(c, fig, P(W / 2, W * .74), PISO, h_fit(fig, P(820, 720), P(W * .8, W * .42)), t, "sube", alpha=1.)
        texto(c, etiqueta, P(W / 2, W * .35), P(720, 380), P(104, 100), (255, 255, 255), alpha=eo(pr(t, .05, .3)), glow_col=col, stroke=8)
        for i, li in enumerate(titulo.split("\n")):
            texto(c, li, P(W / 2, W * .35), P(880, 520) + i * P(84, 78), P(62, 58), col, alpha=eo(pr(t, .35 + i * .12, .3)))
        k = eb(pr(t, .7, .35))
        if sello and k > 0: chip(c, sello, P(W / 2, W * .35), P(560, 770), col, P(42, 38), k)
        flash(c, t, .12, col); return zoom(c, t, d, 1.04, 1.0)
    return S("tarjeta", f)

CASAS = {"gry": ("GRYFFINDOR", ROJ, ORO_, "rojo", "VALENTÍA · LEÓN"), "sly": ("SLYTHERIN", VER, PLATA, "doom", "AMBICIÓN · SERPIENTE"),
         "rav": ("RAVENCLAW", AZ, BRONCE, "azul", "SABIDURÍA · ÁGUILA"), "huf": ("HUFFLEPUFF", AMA, (40, 40, 40), "mistico", "LEALTAD · TEJÓN")}

def _escudo(c, x, y, s, col, col2, t, k=1.):
    """Escudo heráldico genérico (sin logos): forma de blasón con los dos colores de la casa."""
    if k <= 0: return
    w, h = s * k, s * 1.2 * k; L_ = Image.new("RGBA", (int(w * 2 + 40), int(h * 2 + 40)), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    cx, cy = L_.width / 2, L_.height / 2
    pts = [(cx - w, cy - h * .8), (cx + w, cy - h * .8), (cx + w, cy + h * .1), (cx, cy + h), (cx - w, cy + h * .1)]
    d.polygon(pts, fill=col + (235,)); d.polygon([(cx, cy - h * .8), (cx + w, cy - h * .8), (cx + w, cy + h * .1), (cx, cy + h)], fill=col2 + (235,))
    d.line(pts + [pts[0]], fill=(255, 230, 160, 255), width=max(3, int(s * .05)))
    glow(c, x, y, s * 1.4 * k, col, int(110 * k)); c.alpha_composite(L_, (int(x - cx), int(y - cy)))

def e_casa(clave, fig=None, extra=None):
    nombre, col, col2, pal, lema = CASAS[clave]
    def f(t, d):
        c = cosmos(t, pal, velocidad=1.3); particulas(c, t, col, n=30)
        _escudo(c, P(W / 2, W * .3), P(640, 430), P(170, 170), col, col2, t, eb(pr(t, .05, .5)))
        texto(c, nombre, P(W / 2, W * .3), P(980, 760), P(96, 92), (255, 255, 255), alpha=eo(pr(t, .3, .3)), glow_col=col, stroke=8)
        chip(c, lema, P(W / 2, W * .3), P(1110, 880), col, P(40, 38), eo(pr(t, .6, .3)))
        if extra: texto(c, extra, P(W / 2, W * .3), P(1230, 980), P(46, 42), col2 if clave != "huf" else (255, 240, 200), alpha=eo(pr(t, .9, .3)))
        if fig: figura(c, fig, P(W / 2, W * .72), PISO, h_fit(fig, P(700, 820), P(W * .8, W * .42)), t, "der", alpha=1.)
        flash(c, t, .15, col); return zoom(c, t, d, 1.0, 1.05)
    return S("casa", f)

def e_cuatro_casas(titulo="LAS 4 CASAS"):
    def f(t, d):
        c = cosmos(t, "mistico"); ks = ["gry", "sly", "rav", "huf"]
        for i, k in enumerate(ks):
            nombre, col, col2, _, _ = CASAS[k]; u = eb(pr(t, .15 + i * .22, .4))
            x = P(W * (.25 + .5 * (i % 2)), W * (.14 + i * .24)); y = P(560 + (i // 2) * 620, 520)
            _escudo(c, x, y, P(120, 130), col, col2, t, u)
            texto(c, nombre, x, y + P(210, 220), P(50, 46), (255, 255, 255), alpha=u, glow_col=col)
        texto(c, titulo, W / 2, P(160, 120), P(80, 76), ORO_, alpha=eo(pr(t, .05, .3)), glow_col=ORO_)
        return zoom(c, t, d, 1.0, 1.05)
    return S("casas", f)

def e_puntos():
    """La Copa de las Casas: cuatro barras de puntos que suben."""
    def f(t, d):
        c = cosmos(t, "mistico"); vals = [482, 472, 426, 352]; ks = ["gry", "sly", "rav", "huf"]; base = P(1500, 900); alto = P(800, 560)
        for i, (k, v) in enumerate(zip(ks, vals)):
            nombre, col, col2, _, _ = CASAS[k]; u = eio(pr(t, .2 + i * .1, 1.4)); x = W / 2 + (i - 1.5) * P(230, 330)
            h = alto * v / 500 * u; d_ = ImageDraw.Draw(c)
            d_.rounded_rectangle((x - P(80, 110), base - h, x + P(80, 110), base), 16, fill=col + (230,), outline=col2 + (255,), width=5)
            glow(c, x, base - h, P(60, 70), col, int(90 * u))
            texto(c, str(int(v * u)), x, base - h - P(50, 50), P(50, 46), (255, 255, 255), alpha=u)
            texto(c, nombre[:4], x, base + P(50, 50), P(40, 36), col, alpha=u)
        texto(c, "LA COPA DE LAS CASAS", W / 2, P(300, 120), P(76, 72), ORO_, alpha=eo(pr(t, .05, .3)), glow_col=ORO_)
        return c
    return S("cifra", f)

def e_varita(madera, nucleo, largo, fig=None, col=ORO_, quien=""):
    """Ficha de varita: madera + núcleo + largo, con la varita de la tienda girando."""
    def f(t, d):
        c = fondo_vivo(10, t, d, 2, prof=True); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
        if fig: figura(c, fig, P(W / 2, W * .74), PISO, h_fit(fig, P(760, 760), P(W * .7, W * .4)), t, "der", alpha=1.)
        x0 = P(W / 2, W * .34)
        if quien: texto(c, quien, x0, P(430, 250), P(84, 80), (255, 255, 255), alpha=eo(pr(t, .05, .3)), glow_col=col, stroke=8)
        for i, (lab, val) in enumerate([("MADERA", madera), ("NÚCLEO", nucleo), ("LARGO", largo)]):
            u = eb(pr(t, .35 + i * .3, .35)); y = P(640, 430) + i * P(170, 150)
            if u <= 0: continue
            chip(c, lab, x0 - P(250, 290), y, col, P(36, 34), u)
            texto(c, val, x0 + P(120, 110), y, P(58, 54), (255, 255, 255), alpha=u, glow_col=col)
        particulas(c, t, col, n=30); flash(c, t, .12, col); return c
    f = S("foto", f); f.foto = 10; return f

def e_estrellas_x(titulo, nota):
    def f(t, d):
        c = cosmos(t, "mistico"); figura(c, "harry_varita", P(W / 2, W * .8), PISO, P(560, 720), t, "der", alpha=1., reflejo=False)
        texto(c, titulo, P(W / 2, W * .4), P(620, 300), P(64, 64), (255, 255, 255), glow_col=ORO_)
        estrellas(c, t, int(nota), P(W / 2, W * .4), P(900, 520))
        texto(c, f"{str(nota).replace('.', ',')} / 5", P(W / 2, W * .4), P(1120, 700), P(90, 84), ORO_, alpha=eo(pr(t, 1.5, .3)), glow_col=ORO_)
        return zoom(c, t, d, 1.0, 1.05)
    return S("estrellas", f)

def e_cta_x(youtube=False, palabra="CASA"):
    def f(t, d):
        c = cosmos(t, "rojo")
        figura(c, "mcgonagall_sombrero", P(W / 2, W * .24), P(1180, 900), P(760, 760), t, "pop", reflejo=False)
        caja_comentario(c, t, palabra, x=P(W / 2, W * .68), y=P(1320, 400), col=ORO_)
        if youtube: chip(c, "VIDEO COMPLETO EN YOUTUBE", W / 2, P(1560, 900), ROJO, P(40, 38), eo(pr(t, 1.6, .3)), (40, 6, 10))
        barra_suscribir(c, t, x=P(W / 2, W * .68), y=P(1740, 600), inicio=2.0 if youtube else 1.4)
        return c
    return S("cta", f)

def e_spoilers_hp():
    def f(t, d):
        c = cosmos(t, "rojo"); k = eb(pr(t, .1, .5))
        texto(c, "!", W / 2, P(780, 380), int(P(300, 240) * max(.05, k)), ORO_, glow_col=ROJ, stroke=10)
        texto(c, "SPOILERS", W / 2, P(1060, 600), P(130, 120), (255, 255, 255), alpha=eo(pr(t, .3, .3)), glow_col=ROJ)
        for i, ch_ in enumerate(["EPISODIO 1", "EPISODIO 2", "LIBRO 1"]):
            chip(c, ch_, W / 2 + (i - 1) * P(300, 420), P(1260, 760), ORO_, P(38, 36), eo(pr(t, .6 + i * .15, .3)))
        flash(c, t, .15, ROJ); return shake(c, t, 12)
    return S("spoilers", f)

# ---------------------------------------------------------------- guion
def bloques():
    B = {}
    B["intro"] = [
        L(e_foto(1, chip_txt="HALLOWEEN · 1981", mov=1, boom=True), "Halloween de mil novecientos ochenta y uno. Una luz verde en la ventana. Y un bebé que sobrevive a lo imposible.", "verde", "bebé"),
        L(e_narrador(), INTRO_GAMER[0], *INTRO_GAMER[1]),
        L(e_impacto("HARRY POTTER\nVOLVIÓ", ORO_, "rojo", fig="harry_varita"), "Harry Potter volvió. Y esta vez no es una película: es la nueva serie de HBO, y ya se estrenaron los dos primeros capítulos.", "volvió", "serie"),
        L(e_grupo(["harry_pie", "ron_pie", "hermione_pie"], "EL NUEVO TRÍO", "rojo", ORO_), "Nuevo Harry, nueva Hermione, nuevo Ron. Un nuevo Snape, un nuevo Dumbledore. Y una pregunta que todos se hacen: ¿es mejor que las películas?", "nuevo", "películas"),
        L(e_impacto("TODO\nEXPLICADO", ORO_, "mistico", fig="dumbledore_pie"), "Hoy te lo explico todo. Lo que pasa en el episodio uno y en el dos, lo que cambiaron del libro, lo que no salía en la película, y los detalles escondidos que casi nadie vio.", "explico", "escondidos"),
        L(e_cuatro_casas("CASAS Y VARITAS"), "Y además, una guía completa: las cuatro casas de Hogwarts y las varitas, desde lo más básico hasta lo más complejo. Si nunca has visto Harry Potter, aquí lo vas a entender todo.", "casas", "varitas"),
        L(e_spoilers_hp(), "Eso sí, vamos con todos los detalles de los dos episodios. Si todavía no los has visto, guarda este video y vuelve después.", "detalles", "después"),
        L(e_dos("hagrid_fang", "mcgonagall_sombrero", "FIGURAS DE COMICS STORE", "mistico", chip_col=ORO_), "Y como siempre, todas las figuras que vas a ver son de nuestra tienda, Comics Store. Empezamos.", "figuras", "empezamos"),
    ]
    B["antes"] = [
        L(e_capitulo(1, "¿POR QUÉ UNA SERIE?", ORO_, "mistico"), "Capítulo uno. ¿Por qué una serie de Harry Potter?", "serie"),
        L(e_cifra(7, "LIBROS", "harry_pie", "mistico", ORO_), "Todo empieza con siete libros escritos por J. K. Rowling. El primero, Harry Potter y la Piedra Filosofal, salió en mil novecientos noventa y siete.", "siete", "piedra"),
        L(e_cifra(8, "PELÍCULAS", "dumbledore_pie", "mistico", ORO_, "7.700 MILLONES DE DÓLARES"), "Después llegaron ocho películas, de dos mil uno a dos mil once. En total recaudaron unos siete mil setecientos millones de dólares en taquilla.", "ocho", "millones"),
        L(e_pregunta("¿ENTONCES\nPARA QUÉ?", "ron_pie", "mistico", ORO_), "¿Entonces para qué contarla otra vez? Porque las películas tenían dos horas y media para un libro entero. Y se quedaron por fuera personajes, escenas y explicaciones.", "otra", "fuera"),
        L(e_impacto("1 LIBRO\n= 1 TEMPORADA", ORO_, "rojo", fig="hermione_pie"), "La promesa de HBO es simple: un libro por temporada. Siete temporadas, en unos diez años. Y la primera temporada tiene ocho episodios solo para La Piedra Filosofal.", "temporada", "ocho"),
        L(e_ff("mcgonagall_pie", "LEAVESDEN · JULIO 2025", 14, 1), "Se filmó en los estudios de Warner en Leavesden, Inglaterra, los mismos donde se hicieron las películas. El rodaje arrancó en julio de dos mil veinticinco.", "leavesden", "películas"),
        L(e_dos("snape_varita", "dumbledore_fenix", "GARDINER Y MYLOD", "mistico", chip_col=MOR), "La serie la dirige como showrunner Francesca Gardiner, que ganó el Emmy con Succession. Y los dos primeros episodios los dirige Mark Mylod, que también viene de Succession.", "gardiner", "mylod"),
        L(e_ff("harry_varita", "ESTRENO · 25 DE DICIEMBRE", 14, 2), "Se estrenó el veinticinco de diciembre con dos episodios. Y desde el tres de enero, sale un episodio nuevo cada domingo, hasta el siete de febrero.", "veinticinco", "domingo"),
        L(e_ff("hagrid_pie", "TEMPORADA 2 · CONFIRMADA", 13, 3), "Y un dato importante: HBO ya renovó la serie. La segunda temporada será La Cámara Secreta.", "renovó", "secreta"),
    ]
    B["cap1"] = [
        L(e_capitulo(3, "EPISODIO 1 · EL NIÑO QUE VIVIÓ", ROJ, "rojo"), "Capítulo tres. Episodio uno: El niño que vivió. Así se llama, igual que el primer capítulo del libro.", "vivió", "libro"),
        L(e_foto(1, chip_txt="EL VALLE DE GODRIC", mov=2), "La serie no empieza como el libro. Empieza la noche de Halloween de mil novecientos ochenta y uno, en el Valle de Godric, frente a la casa de James y Lily Potter.", "halloween", "potter"),
        L(e_ff("voldemort_varita", "ÉL HA LLEGADO", 1, 3), "Una figura oscura camina hacia la puerta. Es Lord Voldemort, el mago tenebroso más temido de todos los tiempos.", "voldemort", "temido"),
        L(e_foto(1, chip_txt="LUZ VERDE", mov=4, boom=True), "Desde afuera vemos dos destellos verdes: uno abajo, otro arriba. Son James y Lily. Y cuando Voldemort intenta matar al bebé… la casa explota.", "verdes", "explota"),
        L(e_ff("harry_pie", "EL NIÑO QUE VIVIÓ", 1, 1), "Voldemort desaparece. Y Harry queda vivo, con una cicatriz en forma de rayo en la frente.", "desaparece", "rayo"),
        L(e_fig("voldemort_brazos", "MYLOD: «EL INCIDENTE»", "doom"), "El director, Mark Mylod, explicó por qué empezar así: para él, el asesinato de los padres es el verdadero inicio de la historia. Y quería mostrar desde el primer minuto de qué es capaz el villano.", "mylod", "capaz"),
        L(e_foto(14, chip_txt="EL MUNDO CELEBRA", mov=1), "Después vemos algo que la película no mostró: magos de todo el mundo celebrando, porque el Señor Tenebroso cayó.", "celebrando", "cayó"),
        L(e_foto(2, chip_txt="PRIVET DRIVE", mov=1), "Y ahora sí, llegamos al número cuatro de Privet Drive. La casa de los Dursley, la familia más normal de Inglaterra. O eso dicen ellos.", "privet", "normal"),
        L(e_foto(2, chip_txt="UN GATO QUE LEE MAPAS", mov=2), "La serie se toma su tiempo con el día raro de Vernon Dursley: un gato que parece leer un mapa, gente con capas en la calle, lechuzas volando de día.", "vernon", "lechuzas"),
        L(e_pregunta("¿HARRY\nPOTTER?", None, "mistico", ORO_), "Y Vernon escucha a unos desconocidos hablar de un tal Harry Potter. Su sobrino. Esa es la escena con la que empieza el libro, y las películas nunca la usaron.", "sobrino", "nunca"),
        L(e_ff("dumbledore_pie", "EL APAGADOR", 2, 3), "Esa noche aparece Albus Dumbledore. Con un aparato que parece un encendedor, apaga una por una las luces de la calle.", "dumbledore", "luces"),
        L(e_ff("mcgonagall_pie", "LA GATA ERA ELLA", 2, 4), "Y el gato que vigilaba la casa todo el día era la profesora Minerva McGonagall, que se puede convertir en gata.", "mcgonagall", "gata"),
        L(e_ff("hagrid_fang", "LA MOTO VOLADORA", 2, 1), "Entonces llega Hagrid, el gigante, en una moto voladora. La moto es de Sirius Black, un nombre que todavía no significa nada… pero que va a ser clave.", "moto", "sirius"),
        L(e_grupo(["dumbledore_pie", "mcgonagall_pie", "hagrid_pie"], "LA CARTA", "mistico", ORO_), "Dejan al bebé en la puerta, con una carta que lo explica todo. ¿Por qué ahí? Porque los Dursley son su única familia. Petunia es la hermana de Lily.", "carta", "petunia"),
        L(e_foto(3, chip_txt="LA ALACENA", mov=1), "Diez años después, Harry duerme en la alacena debajo de la escalera. Con arañas, un bombillo y una cama mínima.", "alacena", "arañas"),
        L(e_impacto("LOS DURSLEY\nDEL LIBRO", ROJ, "rojo", fig="harry_fuego"), "Y aquí la serie hace algo que muchos críticos notaron: los Dursley son tan crueles como en el libro. A veces es difícil de ver.", "crueles", "difícil"),
        L(e_ff("harry_pie", "EN EL TECHO DE LA ESCUELA", 2, 2), "Vemos cosas del libro que la película se saltó. Harry huye de Dudley y su pandilla, y de pronto aparece en el techo de la escuela, sin saber cómo llegó ahí.", "techo", "llegó"),
        L(e_ff("harry_varita", "EL PELO QUE CRECE", 3, 3), "Y Petunia le corta el pelo casi a ras. Al día siguiente, le vuelve a crecer completo. Magia que Harry no sabe controlar.", "pelo", "magia"),
        L(e_foto(4, chip_txt="EL CRISTAL QUE DESAPARECE", mov=1), "Luego, el zoológico. Es el cumpleaños de Dudley y tienen que llevar a Harry, porque la vecina que lo cuidaba, la señora Figg, se rompió una pierna.", "zoológico", "figg"),
        L(e_foto(4, chip_txt="HABLA CON SERPIENTES", mov=3, sacude=True), "En el serpentario, Harry habla con una serpiente gigante. El vidrio desaparece, la serpiente escapa… y Dudley queda encerrado.", "serpiente", "encerrado"),
        L(e_ff("harry_pie", "BUSCANDO A LOS POTTER", 3, 2), "Y aquí viene la escena más triste que agregó la serie: de noche, Harry sale de la alacena, abre la guía telefónica, y con las monedas que encuentra llama a cada Potter de la lista.", "guía", "potter"),
        L(e_impacto("NADIE\nCONTESTA", ROJ, "rojo"), "Busca a alguien, a quien sea, que sea su familia. Nadie lo es. Es una escena que no está en el libro, pero que explica en un minuto toda la soledad de Harry.", "familia", "soledad"),
        L(e_foto(5, chip_txt="LAS CARTAS", mov=1), "Y entonces llegan las cartas. Una carta para Harry, dirigida a la alacena debajo de la escalera. Vernon la rompe. Llegan dos. Llegan diez. Llegan cientos, por la chimenea.", "cartas", "chimenea"),
        L(e_ff("hedwig", "LECHUZAS", 5, 2), "Las lechuzas llenan los tejados. Y Vernon pierde la cabeza.", "lechuzas", "cabeza"),
        L(e_pregunta("¿Y SI LO\nENTRENAN?", None, "rojo", ROJ), "Hay una diferencia interesante: Vernon quiere que los magos se lleven a Harry de una vez. Pero Petunia tiene miedo de que, si lo entrenan, Harry pueda enfrentarlos.", "petunia", "miedo"),
        L(e_foto(6, chip_txt="LA CHOZA EN LA ROCA", mov=2), "Huyen primero a un hotel. Las cartas los encuentran. Y al final terminan en una choza sobre una roca, en medio del mar, en plena tormenta.", "choza", "tormenta"),
        L(e_foto(6, chip_txt="11 AÑOS", mov=4, sacude=True), "Medianoche. Harry cumple once años, y lo celebra solo, en silencio. Y alguien derriba la puerta.", "once", "puerta"),
        L(e_ff("hagrid_pie", "«ERES UN MAGO»", 6, 1), "Es Hagrid. Le trae un pastel, que en la serie dice feliz cumpleaños bien escrito, no como en la película. Le dobla la escopeta a Vernon, prepara salchichas, y le dice la frase: Harry, eres un mago.", "pastel", "mago"),
        L(e_ff("hagrid_fang", "LA COLA DE CERDO", 6, 3), "Hagrid saca su paraguas rosado y le pone a Dudley una cola de cerdo. Ese paraguas esconde un secreto que veremos más adelante.", "paraguas", "cerdo"),
        L(e_foto(12, chip_txt="LA VERDAD", mov=1), "En el viaje a Londres, Hagrid por fin le cuenta lo que pasó la noche que murieron sus padres. No fue un accidente de carro, como le dijeron los Dursley. Fue Voldemort.", "londres", "voldemort"),
        L(e_foto(7, chip_txt="EL CALLEJÓN DIAGON", mov=1), "Y el episodio termina con la primera mirada de Harry al Callejón Diagon, donde descubre que todo el mundo mágico sabe quién es él.", "diagon", "quién"),
        L(e_narrador(), "Ese es el episodio uno: un episodio completo para contar lo que la película resolvía en unos veinte minutos. ¿Lo bueno? Por fin entendemos a Harry. Ahora, el episodio dos.", "hora", "dos"),
    ]
    B["cap2"] = [
        L(e_capitulo(4, "EPISODIO 2 · EL SOMBRERO", ORO_, "mistico"), "Capítulo cuatro. Episodio dos: El Sombrero Seleccionador. Igual que el capítulo siete del libro.", "sombrero", "siete"),
        L(e_foto(7, chip_txt="DE COMPRAS", mov=2), "Harry recorre el Callejón Diagon con Hagrid: calderos, escobas, túnicas, libros. Todo lo que pide la carta de Hogwarts.", "callejón", "hogwarts"),
        L(e_foto(8, chip_txt="GRINGOTTS", mov=1), "Primera parada: Gringotts, el banco de los magos, manejado por duendes. Paredes de mármol, balanzas de oro… y una herencia que Harry no sabía que tenía.", "gringotts", "herencia"),
        L(e_foto(9, chip_txt="LAS BÓVEDAS", mov=2), "Bajan a las bóvedas en un carrito, por túneles que no terminan. Y Hagrid saca de una bóveda secreta un paquetito pequeño. Muy pequeño. Muy importante.", "bóvedas", "paquetito"),
        L(e_pregunta("¿QUÉ HABÍA\nEN EL PAQUETE?", "hagrid_pie", "mistico", ORO_), "La serie le da más tiempo a ese misterio que el libro y la película: el robo en Gringotts se vuelve una historia propia. Acuérdate de ese paquete, que vamos a volver a él.", "misterio", "paquete"),
        L(e_ff("hedwig", "HEDWIG", 7, 2), "Hagrid le regala a Harry su primera mascota, una lechuza blanca. Se llamará Hedwig. Y sí: en la serie Hedwig es más pequeña y adorable que nunca.", "lechuza", "hedwig"),
        L(e_ff("ollivander_pie", "OLLIVANDER", 10, 1), "Y por último, la tienda de varitas de Olivánder. Fabricantes de varitas desde el año trescientos ochenta y dos antes de Cristo.", "varitas", "cristo"),
        L(e_ff("varita_harry", "LA VARITA ESCOGE AL MAGO", 10, 3), "Harry prueba una, y rompe cosas. Prueba otra, y otra. Hasta que una varita lo escoge a él. Te explico esa escena con todo detalle en el capítulo de las varitas.", "escoge", "detalle"),
        L(e_ff("hermione_pie", "CONOCEMOS A HERMIONE", 2, 1), "Y aquí la serie hace algo nuevo: antes de que Harry la conozca, conocemos a Hermione en su casa. La profesora McGonagall va a visitar a sus padres, que no son magos.", "hermione", "padres"),
        L(e_dos("mcgonagall_pie", "hermione_cerca", "LA VISITA", "mistico", chip_col=VER), "En el libro eso nunca se ve, porque todo se cuenta desde los ojos de Harry. Pero alguien tenía que explicarles a unos dentistas que su hija es una bruja.", "dentistas", "bruja"),
        L(e_ff("ron_pie", "LA MADRIGUERA", 13, 2), "Y también conocemos a Ron antes del tren: los Weasley en casa, y una charla sobre un regalo que le prometen a Ron. Un detalle que podría ser una pista para la tercera temporada.", "weasley", "regalo"),
        L(e_foto(11, chip_txt="ANDÉN 9 ¾", mov=1), "Llega el primero de septiembre. Estación de King's Cross. Harry busca el andén nueve y tres cuartos… que no existe en ningún mapa muggle.", "andén", "muggle"),
        L(e_foto(11, chip_txt="ATRAVESAR LA PARED", mov=3), "El truco: caminar derecho contra la pared entre el andén nueve y el diez. Sin miedo. Y del otro lado, una locomotora roja.", "pared", "locomotora"),
        L(e_foto(12, chip_txt="«DOS DE CADA UNO»", mov=2), "En el tren, Harry y Ron comparten compartimento. Llega el carrito de dulces, y Harry dice: dos de cada uno. Un guiño a la película, donde decía: nos llevamos todo. Esa frase no está en el libro.", "dulces", "guiño"),
        L(e_grupo(["harry_pie", "ron_pie", "hermione_pie"], "EL TRÍO SE ENCUENTRA", "rojo", ORO_), "Y aparece Hermione, sabiéndose todo de memoria y corrigiendo a todos. Así nace el trío.", "hermione", "trío"),
        L(e_foto(13, chip_txt="EL LAGO", mov=1), "Al llegar, los de primer año cruzan el lago en botes. Y por primera vez, aparece el castillo: Hogwarts.", "lago", "hogwarts"),
        L(e_foto(14, chip_txt="EL GRAN COMEDOR", mov=1), "Entran al Gran Comedor. Miles de velas flotando, cuatro mesas largas, y un techo encantado que muestra el cielo de la noche.", "velas", "cielo"),
        L(e_cifra(350, "NIÑOS EN EL SET", "mcgonagall_sombrero", "mistico", ORO_), "Dato de producción: en el set de ese comedor llegaron a reunir unos trescientos cincuenta niños al mismo tiempo.", "trescientos", "niños"),
        L(e_foto(15, chip_txt="EL SOMBRERO SELECCIONADOR", mov=2), "Y en el centro, un taburete, y sobre él, un sombrero viejo y remendado. El Sombrero Seleccionador. En la serie le pone la voz el actor David Threlfall.", "sombrero", "threlfall"),
        L(e_ff("quirrell_pie", "EL DEL TURBANTE", 14, 3), "Mientras Harry espera su turno, fíjate en la mesa de los profesores: un profesor con turbante. Guarda ese detalle, porque es la pista más importante de toda la temporada.", "turbante", "pista"),
        L(e_ff("harry_varita", "GRYFFINDOR", 15, 1), "Harry se sienta, el sombrero duda… y grita: ¡Gryffindor! En la siguiente parte te explico por qué dudó.", "gryffindor", "dudó"),
        L(e_foto(16, chip_txt="PRIMERA NOCHE", mov=1), "Y el episodio termina con Harry en su primera noche en Hogwarts, en el dormitorio de Gryffindor. Por fin en casa.", "noche", "casa"),
        L(e_impacto("2 EPISODIOS\n= 45 MINUTOS", ORO_, "mistico", fig="harry_pie"), "Para que tengas una idea: estos dos episodios llegan hasta el minuto cuarenta y cinco de la película. Así de lento, y así de detallado, va la serie.", "cuarenta", "detallado"),
    ]
    B["casas"] = [
        L(e_capitulo(6, "LAS 4 CASAS DE HOGWARTS", ROJ, "rojo"), "Capítulo seis. Las cuatro casas de Hogwarts. Desde lo más básico hasta lo más complejo.", "casas", "complejo"),
        L(e_foto(13, chip_txt="HOGWARTS", mov=2), "Empecemos por lo básico. Hogwarts es el colegio de magia de Gran Bretaña. Los niños llegan a los once años y estudian siete cursos.", "colegio", "siete"),
        L(e_cuatro_casas(), "Al llegar, cada alumno es asignado a una de cuatro casas: Gryffindor, Slytherin, Ravenclaw y Hufflepuff.", "gryffindor", "hufflepuff"),
        L(e_pregunta("¿Y QUÉ ES\nUNA CASA?", "hermione_pie", "mistico", ORO_), "¿Y qué es una casa? Piensa en un equipo y una familia al mismo tiempo. Con tu casa duermes, comes, estudias y compites durante siete años.", "equipo", "familia"),
        L(e_foto(14, chip_txt="HACE MÁS DE MIL AÑOS", mov=1), "Hogwarts fue fundado hace más de mil años por los cuatro magos más grandes de su época. Y cada uno creó una casa con su propio nombre.", "fundado", "nombre"),
        L(e_casa("gry", "harry_fuego", "GODRIC GRYFFINDOR"), "Gryffindor, de Godric Gryffindor. Valora la valentía, el coraje y la caballerosidad. Su animal es el león, y sus colores, rojo y dorado.", "valentía", "león"),
        L(e_ff("mcgonagall_pie", "JEFA: McGONAGALL", 16, 2), "La jefa de la casa es la profesora McGonagall. Su sala común está en una torre, detrás del retrato de la Señora Gorda, que pide una contraseña para entrar.", "torre", "contraseña"),
        L(e_grupo(["harry_pie", "ron_pie", "hermione_pie", "dumbledore_pie"], "FAMOSOS DE GRYFFINDOR", "rojo", ROJ), "Su fantasma es Nick Casi Decapitado. Y de Gryffindor salieron Harry, Ron, Hermione, Hagrid y el propio Dumbledore.", "fantasma", "dumbledore"),
        L(e_casa("sly", "snape_capa", "SALAZAR SLYTHERIN"), "Slytherin, de Salazar Slytherin. Valora la ambición, la astucia y la determinación. Su animal es la serpiente, y sus colores, verde y plata.", "ambición", "serpiente"),
        L(e_ff("snape_pie", "JEFE: SNAPE", 13, 4), "El jefe de la casa es Severus Snape. Su sala común está en las mazmorras, debajo del lago. Por las ventanas se ve el agua verde.", "mazmorras", "lago"),
        L(e_dos("draco_varita", "voldemort_brazos", "FAMOSOS DE SLYTHERIN", "doom", chip_col=VER), "Su fantasma es el Barón Sanguinario. Y de Slytherin salieron Draco Malfoy… y el mismísimo Voldemort. Por eso tiene tan mala fama.", "draco", "voldemort"),
        L(e_impacto("NO TODOS\nSON MALOS", VER, "doom", fig="snape_varita"), "Pero ojo: no todos los de Slytherin son malos. La ambición no es maldad. Y más adelante, la serie nos va a enseñar que uno de los más valientes de toda la historia… es de Slytherin.", "ambición", "valientes"),
        L(e_casa("rav", "hermione_cerca", "ROWENA RAVENCLAW"), "Ravenclaw, de Rowena Ravenclaw. Valora la inteligencia, la creatividad y la sabiduría. Su animal es el águila, y sus colores, azul y bronce.", "inteligencia", "águila"),
        L(e_foto(16, chip_txt="JEFE: FLITWICK", mov=3), "El jefe de la casa es el profesor Flitwick, interpretado en la serie por Warwick Davis, el mismo actor que lo hizo en las películas. Su sala común está en una torre, y para entrar no se usa contraseña: hay que responder un acertijo.", "flitwick", "acertijo"),
        L(e_pregunta("¿Y SI NO SABES\nLA RESPUESTA?", None, "azul", AZ), "Si no sabes la respuesta, te quedas afuera hasta que alguien la adivine. Así de seria es Ravenclaw con el conocimiento. Su fantasma es la Dama Gris.", "acertijo", "dama"),
        L(e_casa("huf", "hagrid_pie", "HELGA HUFFLEPUFF"), "Hufflepuff, de Helga Hufflepuff. Valora la lealtad, el trabajo duro, la paciencia y la justicia. Su animal es el tejón, y sus colores, amarillo y negro.", "lealtad", "tejón"),
        L(e_foto(14, chip_txt="JEFA: SPROUT", mov=1), "La jefa de la casa es la profesora Sprout, de Herbología. Su sala común está cerca de las cocinas, y su fantasma es el Fraile Gordo.", "sprout", "cocinas"),
        L(e_impacto("LA CASA MÁS\nSUBESTIMADA", AMA, "mistico"), "Mucha gente cree que Hufflepuff es la casa aburrida. Error. Helga Hufflepuff aceptaba a todos los alumnos, sin importar su talento. Es la casa más justa de las cuatro.", "subestimada", "justa"),
        L(e_puntos(), "Ahora, un nivel más. Durante el año, las casas ganan y pierden puntos. Una buena respuesta en clase suma. Romper las reglas resta.", "puntos", "resta"),
        L(e_ff("dumbledore_pie", "LA COPA DE LAS CASAS", 14, 2), "Al final del curso, la casa con más puntos gana la Copa de las Casas, y el Gran Comedor se decora con sus colores. Y créeme: esa copa va a ser muy importante en el último episodio de esta temporada.", "copa", "último"),
        L(e_ff("mcgonagall_sombrero", "¿CÓMO DECIDE?", 15, 1), "Ahora lo complejo: ¿cómo decide el Sombrero? El sombrero perteneció a Godric Gryffindor. Los cuatro fundadores le dieron su inteligencia para que siguiera escogiendo alumnos cuando ellos ya no estuvieran.", "sombrero", "fundadores"),
        L(e_foto(15, chip_txt="LEE TU MENTE", mov=3), "Cuando te lo pones, el Sombrero mira dentro de tu cabeza: tus talentos, tus miedos… y lo que tú valoras.", "cabeza", "valoras"),
        L(e_dos("harry_fuego", "snape_capa", "«SLYTHERIN NO»", "doom", vs=True), "Y aquí está la clave. El Sombrero vio que Harry podía ser grande en Slytherin. Pero Harry pensó con todas sus fuerzas: Slytherin no, Slytherin no.", "slytherin", "fuerzas"),
        L(e_impacto("TU ELECCIÓN\nIMPORTA", ROJ, "rojo", fig="harry_varita"), "Y el Sombrero lo escuchó. Esa es la gran lección de Harry Potter: no te definen tus habilidades, sino lo que tú decides.", "decides", "lección"),
        L(e_ff("draco_pie", "AL INSTANTE", 15, 2), "En cambio, a Draco Malfoy el sombrero casi ni le toca la cabeza: Slytherin, de inmediato. Igual que toda su familia.", "draco", "inmediato"),
        L(e_ff("hermione_pie", "¿RAVENCLAW?", 15, 4), "Y un dato que muchos no saben: el Sombrero pensó en serio poner a Hermione en Ravenclaw. Ella escogió Gryffindor.", "ravenclaw", "escogió"),
        L(e_ff("mcgonagall_sombrero", "SOMBRERO EN DUDA", 15, 3), "Otro dato para expertos: cuando el Sombrero tarda más de cinco minutos en decidir, se le llama empate de sombrero. Pasa muy pocas veces. Y una de esas veces fue con McGonagall, que estuvo entre Gryffindor y Ravenclaw.", "minutos", "mcgonagall"),
        L(e_foto(15, chip_txt="NEVILLE PIDIÓ HUFFLEPUFF", mov=4), "Y Neville Longbottom, el niño tímido que pierde a su mascota en el tren, le pidió al Sombrero ir a Hufflepuff. El Sombrero se negó: lo vio valiente. Y tenía razón.", "neville", "valiente"),
        L(e_pregunta("¿SE PUEDE\nCAMBIAR?", "ron_pie", "mistico", ORO_), "¿Y se puede cambiar de casa? No. La decisión del Sombrero es para los siete años. Por eso esa noche pesa tanto.", "cambiar", "siete"),
        L(e_impacto("LA ESPADA\nDEL SOMBRERO", ROJ, "rojo", fig="mcgonagall_sombrero"), "Y un secreto del Sombrero que veremos en la segunda temporada: de él puede salir la espada de Godric Gryffindor. Pero solo para un verdadero Gryffindor que la necesite.", "espada", "gryffindor"),
        L(e_impacto("LA PELEA DE\nLOS FUNDADORES", VER, "doom", fig="voldemort_ataque"), "Y lo más complejo: los fundadores no terminaron como amigos. Salazar Slytherin quería aceptar solo a hijos de magos, y despreciaba a los hijos de muggles. Godric Gryffindor se opuso.", "slytherin", "muggles"),
        L(e_pregunta("¿QUÉ DEJÓ\nSLYTHERIN?", "snape_varita", "doom", VER), "Slytherin se fue del castillo. Pero dice la leyenda que antes de irse dejó algo escondido dentro de Hogwarts. Y eso, exactamente eso, es la segunda temporada: La Cámara Secreta.", "escondido", "secreta"),
        L(e_narrador(), "Ahora cuéntame en los comentarios: ¿a qué casa perteneces tú? Escríbela, quiero ver cuál gana. Y ahora, las varitas.", "casa", "varitas"),
    ]
    B["varitas"] = [
        L(e_capitulo(7, "LAS VARITAS", ORO_, "mistico"), "Capítulo siete. Las varitas. Lo básico, lo intermedio y lo que ni los fans saben.", "varitas", "fans"),
        L(e_ff("varitas_8", "¿QUÉ ES UNA VARITA?", 10, 1), "Lo básico: una varita es la herramienta que usa un mago para canalizar su magia. Sin varita se puede hacer magia, como Harry en el zoológico, pero es salvaje e imposible de controlar.", "herramienta", "controlar"),
        L(e_ff("ollivander_pie", "«LA VARITA ESCOGE»", 10, 2), "Olivánder lo dice clarito: no es el mago el que escoge la varita. Es la varita la que escoge al mago.", "olivánder", "escoge"),
        L(e_ff("varitas_12", "3 INGREDIENTES", 10, 3), "Toda varita tiene tres partes: la madera, el núcleo mágico que va por dentro, y el largo.", "madera", "largo"),
        L(e_tarjeta("NÚCLEO 1", "PLUMA DE FÉNIX", "dumbledore_fenix", ROJ, "rojo", "LA MÁS RARA"), "Olivánder usa solo tres núcleos. El primero: pluma de fénix. Es el más raro, el más poderoso en variedad de hechizos, y el más difícil de dominar. Escoge a muy pocos.", "fénix", "difícil"),
        L(e_tarjeta("NÚCLEO 2", "FIBRA DE CORAZÓN\nDE DRAGÓN", "hagrid_fang", (255, 120, 40), "rojo", "LA MÁS PODEROSA"), "El segundo: fibra de corazón de dragón. Produce las varitas más poderosas, aprenden rápido, pero también son las más temperamentales.", "dragón", "poderosas"),
        L(e_tarjeta("NÚCLEO 3", "PELO DE UNICORNIO", "hedwig", (230, 240, 255), "azul", "LA MÁS FIEL"), "Y el tercero: pelo de unicornio. Es la varita más fiel y más estable. Pero si se maltrata, el pelo se puede morir.", "unicornio", "fiel"),
        L(e_ff("varitas_8", "LAS CAJAS DE LA SERIE", 10, 4), "Y aquí un detalle de la serie que solo ven los más atentos: en la tienda de Olivánder, cada caja tiene una etiqueta con letras y números. La letra es el núcleo, después viene la madera y después el largo.", "etiqueta", "largo"),
        L(e_impacto("U · HOLLY\n12½", ORO_, "mistico", fig="varitas_12"), "Por ejemplo: U, acebo, doce y medio. Unicornio, madera de acebo, doce pulgadas y media. Los diseñadores del set pensaron en cada caja.", "unicornio", "caja"),
        L(e_ff("ollivander_pie", "UN CORAZÓN DE DRAGÓN", 10, 1), "Y en el escritorio de Olivánder hay un corazón de dragón de verdad, ensangrentado, listo para hacer varitas.", "corazón", "dragón"),
        L(e_ff("varitas_12", "LAS QUE NO FUNCIONARON", 10, 2), "En el libro, antes de la varita correcta, Harry prueba varias: haya y corazón de dragón, nueve pulgadas. Arce y pluma de fénix, siete pulgadas. Ébano y pelo de unicornio, ocho y media. Ninguna lo quiso.", "haya", "ninguna"),
        L(e_cifra(7, "GALEONES", "varita_harry", "mistico", ORO_, "EL PRECIO DE SU VARITA"), "¿Cuánto pagó por la suya? Siete galeones de oro.", "siete", "galeones"),
        L(e_ff("ollivander_pie", "«GRANDES COSAS»", 10, 3), "Y Olivánder le dice algo inquietante: que el que le hizo la cicatriz hizo grandes cosas. Terribles, sí. Pero grandes. Y que de Harry espera lo mismo.", "grandes", "terribles"),
        L(e_varita("ACEBO", "PLUMA DE FÉNIX", "11 PULGADAS", "varita_harry", ORO_, "HARRY"), "Ahora, lo intermedio. La varita de Harry: madera de acebo, pluma de fénix, once pulgadas. El acebo es una madera que protege.", "acebo", "once"),
        L(e_varita("TEJO", "PLUMA DE FÉNIX", "13 ½ PULGADAS", "voldemort_varita", (60, 255, 120), "VOLDEMORT"), "La varita de Voldemort: madera de tejo, también pluma de fénix, trece pulgadas y media. El tejo está ligado a la muerte y a la vida eterna.", "tejo", "muerte"),
        L(e_impacto("VARITAS\nHERMANAS", (60, 255, 120), "doom", fig="voldemort_brazos"), "Y aquí está lo que asusta a Olivánder: las dos plumas vienen del mismo fénix. Ese fénix solo dio dos plumas en su vida. Una está en la varita de Harry. La otra, en la de quien le hizo la cicatriz.", "mismo", "cicatriz"),
        L(e_ff("dumbledore_fenix", "EL FÉNIX DE DUMBLEDORE", 14, 3), "La serie ya lo confirmó en las fichas oficiales: varitas hermanas. Y ese fénix, aunque Harry todavía no lo sabe, vive en la oficina de Dumbledore. Se llama Fawkes.", "hermanas", "fawkes"),
        L(e_varita("VID", "CORAZÓN DE DRAGÓN", "10 ¾ PULGADAS", "hermione_pie", (255, 200, 140), "HERMIONE"), "La de Hermione: madera de vid, fibra de corazón de dragón, diez pulgadas y tres cuartos. La vid escoge a magos que buscan un propósito más grande. Le queda perfecto.", "vid", "propósito"),
        L(e_ff("ron_pie", "UNA VARITA HEREDADA", 12, 2), "¿Y Ron? Ron no compra varita nueva. Usa una vieja de su hermano Charlie, gastada, con el pelo de unicornio asomándose por la punta. Ser el sexto hijo de una familia sin plata tiene sus costos.", "charlie", "unicornio"),
        L(e_ff("hagrid_fang", "EL PARAGUAS ROSADO", 6, 3), "¿Y el paraguas rosado de Hagrid? Hagrid fue expulsado de Hogwarts y le partieron su varita. Muchos fans creen que los pedazos están escondidos dentro de ese paraguas. Por eso la cola de cerdo funcionó.", "expulsado", "paraguas"),
        L(e_impacto("LO QUE NI LOS\nFANS SABEN", MOR, "mistico", fig="varitas_8"), "Y ahora, lo complejo. Una varita no es solo una herramienta: tiene lealtad. Si alguien te derrota, tu varita puede cambiar de dueño y empezar a obedecerle a él.", "lealtad", "dueño"),
        L(e_ff("voldemort_ataque", "PRIORI INCANTATEM", 1, 3, sacude=True), "Y cuando dos varitas hermanas se enfrentan, no se pueden hacer daño de verdad. Sus hechizos chocan y se conectan en un hilo de luz. Eso lo vamos a ver en la cuarta temporada, con El Cáliz de Fuego.", "hermanas", "cáliz"),
        L(e_tarjeta("LA VARITA", "DE SAÚCO", "dumbledore_pie", MOR, "mistico", "LA MÁS PODEROSA DE LA HISTORIA"), "Y la última: existe una varita que se dice invencible. La Varita de Saúco, una de las tres Reliquias de la Muerte. Y aunque nadie lo sabe todavía, esa varita está dentro de Hogwarts, en la mano de alguien muy importante.", "saúco", "reliquias"),
        L(e_narrador(), "Comenta qué varita te escogería a ti: ¿fénix, dragón o unicornio? Y ahora, los personajes.", "fénix", "personajes"),
    ]
    B["personajes"] = [
        L(e_capitulo(9, "LOS PERSONAJES Y SUS ACTORES", ORO_, "mistico"), "Capítulo nueve. Los personajes, uno por uno, con los actores de la serie.", "personajes", "actores"),
        L(e_ff("harry_varita", "HARRY · DOMINIC McLAUGHLIN", 14, 1), "Harry Potter. Lo interpreta Dominic McLaughlin, un niño que nunca había hecho algo tan grande. Fue el más elogiado de las primeras reacciones.", "mclaughlin", "elogiado"),
        L(e_ff("harry_pie", "EL HARRY DEL LIBRO", 3, 2), "Este Harry se parece más al del libro: flaco, pequeño, con anteojos redondos remendados. Y con un humor que la película casi no le dio.", "libro", "humor"),
        L(e_ff("hermione_pie", "HERMIONE · ARABELLA STANTON", 16, 2), "Hermione Granger. La interpreta Arabella Stanton. Hija de dentistas muggles, la mejor estudiante del curso, y la que se sabe todos los libros antes de abrirlos.", "stanton", "libros"),
        L(e_ff("ron_pie", "RON · ALASTAIR STOUT", 12, 3), "Ron Weasley. Lo interpreta Alastair Stout. El sexto de siete hermanos, gracioso, inseguro, y el primer amigo de verdad que tiene Harry.", "stout", "amigo"),
        L(e_ff("hagrid_pie", "HAGRID · NICK FROST", 6, 1), "Rubeus Hagrid, el guardián de las llaves de Hogwarts. Lo interpreta Nick Frost, conocido por sus comedias con Simon Pegg. Su Hagrid es más cálido y más gracioso.", "frost", "cálido"),
        L(e_ff("dumbledore_pie", "DUMBLEDORE · JOHN LITHGOW", 14, 2), "Albus Dumbledore, el director de Hogwarts. Lo interpreta John Lithgow, uno de los actores más premiados de la televisión de Estados Unidos.", "lithgow", "director"),
        L(e_ff("mcgonagall_sombrero", "McGONAGALL · JANET McTEER", 15, 3), "Minerva McGonagall, subdirectora y profesora de Transformaciones. La interpreta Janet McTeer. Y tiene un homenaje precioso escondido en su vestuario, que te cuento en un momento.", "mcteer", "homenaje"),
        L(e_ff("snape_varita", "SNAPE · PAAPA ESSIEDU", 16, 4), "Severus Snape, profesor de Pociones. Lo interpreta Paapa Essiedu, actor británico de teatro, conocido por la serie I May Destroy You. Frío, misterioso, y con un odio por Harry que nadie entiende… todavía.", "essiedu", "todavía"),
        L(e_ff("draco_varita", "DRACO MALFOY", 7, 2), "Draco Malfoy, el niño rico de Slytherin, que desprecia a los Weasley y a los hijos de muggles. Va a ser el gran rival de Harry.", "draco", "rival"),
        L(e_ff("quirrell_pie", "QUIRRELL", 14, 4), "El profesor Quirrell, de Defensa Contra las Artes Oscuras. Tímido, tartamudo, nervioso. Y siempre con ese turbante.", "quirrell", "turbante"),
        L(e_ff("ollivander_pie", "OLLIVANDER", 10, 2), "El señor Olivánder, el fabricante de varitas, que recuerda cada varita que ha vendido en su vida.", "olivánder", "vendido"),
        L(e_foto(16, chip_txt="Y MÁS", mov=1), "Y hay más: Warwick Davis vuelve como Flitwick, Sirine Saba es la profesora Sprout, Peter Serafinowicz es Pifs, el fantasma travieso, y Gracie Cochrane es Ginny Weasley.", "davis", "ginny"),
        L(e_foto(14, chip_txt="LOS FANTASMAS", mov=3), "Los fantasmas también tienen actores: Andrew Brooke es el Barón Sanguinario, Daniel Fearn es el Fraile Gordo, y Laura Smyth es la Señora Gorda del retrato.", "brooke", "smyth"),
        L(e_ff("harry_varita", "LILY Y CHARLIE", 1, 1), "Hannah Chinn interpreta a Lily Potter, la mamá de Harry. Y Harry Gilby es Charlie Weasley, el hermano que trabaja con dragones.", "lily", "dragones"),
        L(e_ff("voldemort_brazos", "¿QUIÉN ES VOLDEMORT?", 1, 2), "Y el gran misterio: ¿quién interpreta a Voldemort? HBO no lo ha revelado. Es el único actor del elenco que sigue en secreto.", "voldemort", "secreto"),
        L(e_pregunta("¿QUIÉN CREES\nQUE ES?", "voldemort_ataque", "doom", VER), "¿Tú quién crees que es? Déjamelo en los comentarios.", "quién", "comentarios"),
    ]
    B["nuevo"] = [
        L(e_capitulo(10, "LO QUE CAMBIÓ DEL LIBRO", ROJ, "rojo"), "Capítulo diez. Lo que cambió del libro.", "cambió", "libro"),
        L(e_impacto("UNA\nEXPANSIÓN", ORO_, "mistico", fig="trio_grupo"), "La serie es muy fiel al libro. Algunas frases están copiadas palabra por palabra. Pero no es solo una adaptación: es una expansión, porque no se queda en los ojos de Harry.", "fiel", "expansión"),
        L(e_tarjeta("CAMBIO 1", "EMPIEZA EN EL\nVALLE DE GODRIC", "voldemort_varita", VER, "doom"), "Cambio uno: el libro empieza en Privet Drive. La serie empieza con la muerte de James y Lily, una escena que el libro solo cuenta de pasada.", "privet", "muerte"),
        L(e_tarjeta("CAMBIO 2", "HARRY LLAMA\nA LOS POTTER", "harry_pie", ROJ, "rojo"), "Cambio dos: la escena de Harry llamando a todos los Potter de la guía telefónica. Inventada para la serie. Y de las más comentadas.", "potter", "comentadas"),
        L(e_tarjeta("CAMBIO 3", "McGONAGALL VISITA\nA LOS GRANGER", "mcgonagall_pie", VER, "mistico"), "Cambio tres: McGonagall visitando a los padres de Hermione. En el libro se da por hecho. Aquí lo vemos.", "mcgonagall", "hermione"),
        L(e_tarjeta("CAMBIO 4", "RON Y HERMIONE\nANTES DEL TREN", "ron_pie", (255, 140, 60), "mistico"), "Cambio cuatro: conocemos a Ron y a Hermione en sus casas antes de que se crucen con Harry.", "casas", "harry"),
        L(e_tarjeta("CAMBIO 5", "EL MISTERIO\nDE GRINGOTTS", "hagrid_pie", ORO_, "mistico"), "Cambio cinco: el robo en Gringotts, que en el libro es una noticia en el periódico, aquí se convierte en una subtrama.", "gringotts", "subtrama"),
        L(e_tarjeta("CAMBIO 6", "PETUNIA TIENE\nMIEDO", None, ROJ, "rojo"), "Y cambio seis: Petunia. No solo odia la magia: le tiene miedo a lo que Harry puede llegar a ser. Un detalle que le da más capas al personaje.", "petunia", "miedo"),
    ]
    B["difpeli"] = [
        L(e_capitulo(11, "DIFERENCIAS CON LA PELÍCULA", AZ, "azul"), "Capítulo once. Las diferencias con la película de dos mil uno.", "diferencias", "uno"),
        L(e_cifra(48, "DIFERENCIAS", "harry_varita", "azul", AZ), "Los periodistas de GamesRadar contaron cuarenta y ocho diferencias entre estos dos episodios y la película. Te dejo las más importantes.", "cuarenta", "importantes"),
        L(e_tarjeta("DIFERENCIA 1", "VERNON TIENE\nSU DÍA RARO", None, AZ, "azul"), "Uno: el día de Vernon en el trabajo. Es el primer capítulo del libro, y la película lo cortó.", "vernon", "cortó"),
        L(e_tarjeta("DIFERENCIA 2", "EL TECHO\nY EL PELO", "harry_pie", AZ, "azul"), "Dos: la magia accidental de Harry. El techo de la escuela y el pelo que vuelve a crecer. Dos escenas del libro que no estaban en el cine.", "techo", "pelo"),
        L(e_tarjeta("DIFERENCIA 3", "FELIZ CUMPLEAÑOS\nBIEN ESCRITO", "hagrid_pie", AZ, "azul"), "Tres: el pastel de Hagrid. En la película decía feliz cumpleaños con errores de ortografía. En la serie está bien escrito.", "pastel", "escrito"),
        L(e_tarjeta("DIFERENCIA 4", "«DOS DE\nCADA UNO»", "ron_pie", AZ, "azul"), "Cuatro: la frase del tren. Dos de cada uno, en lugar de nos llevamos todo. Un guiño a la película sin copiarla.", "frase", "guiño"),
        L(e_tarjeta("DIFERENCIA 5", "UNA HEDWIG\nBEBÉ", "hedwig", AZ, "azul"), "Cinco: Hedwig. Llega más pequeña, casi bebé. Ya la están llamando la Hedwig más adorable de la historia.", "hedwig", "adorable"),
        L(e_tarjeta("DIFERENCIA 6", "EL TIEMPO", "dumbledore_pie", AZ, "azul"), "Y seis, la más grande: el tiempo. La película contaba todo esto en cuarenta y cinco minutos. La serie usa dos episodios completos. Para unos es un regalo. Para otros, es lento.", "tiempo", "lento"),
    ]
    B["huevos"] = [
        L(e_capitulo(12, "EASTER EGGS QUE NADIE VIO", MOR, "mistico"), "Capítulo doce. Los detalles escondidos que casi nadie vio.", "detalles", "nadie"),
        L(e_tarjeta("EASTER EGG 1", "EL LOGO DE HBO", "harry_varita", MOR, "mistico"), "Uno: antes de empezar, el logo de HBO recibe un cambio de imagen al estilo del quidditch. Primer guiño, antes del primer hechizo.", "logo", "quidditch"),
        L(e_tarjeta("EASTER EGG 2", "LA TELA DE\nMAGGIE SMITH", "mcgonagall_pie", MOR, "mistico"), "Dos, el más bonito: la blusa de McGonagall en su primera escena está hecha exactamente con la misma tela que usó Maggie Smith en la primera película. Un homenaje a la actriz que hizo el papel.", "tela", "maggie"),
        L(e_tarjeta("EASTER EGG 3", "LENTES DE GATO", "mcgonagall_sombrero", MOR, "mistico"), "Tres: sus lentes son rectangulares, como dice el libro. Y su color y su textura recuerdan el pelaje de un gato atigrado. Porque ella es la gata.", "lentes", "gata"),
        L(e_tarjeta("EASTER EGG 4", "LA CAMISETA\nDE HARRY", "harry_pie", MOR, "mistico"), "Cuatro: una camiseta que usa Harry en el episodio uno esconde la fecha de publicación del primer libro: el veintiséis de junio de mil novecientos noventa y siete.", "camiseta", "noventa"),
        L(e_tarjeta("EASTER EGG 5", "LOS OJOS\nDE LILY", "harry_varita", MOR, "mistico"), "Cinco: a Harry le dicen una y otra vez que tiene los ojos de su madre. La serie encuentra una forma muy sutil de mostrarlo en el episodio uno. Búscala cuando lo repitas.", "ojos", "madre"),
        L(e_tarjeta("EASTER EGG 6", "EL TEMA\nDE HEDWIG", "hedwig", MOR, "mistico"), "Seis: el tema de Hedwig, la música de John Williams de las películas, suena en el Valle de Godric, cuando Harry abre su carta, y cuando aparece la lechuza.", "música", "lechuza"),
        L(e_tarjeta("EASTER EGG 7", "PERCY Y SU\nINSIGNIA", "ron_pie", MOR, "mistico"), "Siete: en los avances ya vimos a Percy recibiendo su insignia de prefecto, con su mamá orgullosa al lado. Y como en el libro… no va a parar de mencionarla.", "percy", "insignia"),
        L(e_tarjeta("EASTER EGG 8", "UN BUSTO\nDE BOWIE", "dumbledore_fenix", MOR, "mistico"), "Ocho: según las notas oficiales de producción, en Hogwarts hay escondido un busto de David Bowie. Te reto a encontrarlo.", "bowie", "reto"),
    ]
    B["teorias"] = [
        L(e_capitulo(13, "TEORÍAS Y LO QUE VIENE", VER, "doom"), "Capítulo trece. Las pistas y lo que viene en los próximos episodios.", "pistas", "próximos"),
        L(e_ff("quirrell_pie", "PISTA 1 · EL TURBANTE", 14, 1), "Pista uno: el turbante de Quirrell. En la mesa de los profesores, junto a Snape. En el libro, en ese banquete, a Harry le duele la cicatriz al mirar hacia esa mesa. Y él cree que es por Snape.", "turbante", "snape"),
        L(e_dos("snape_varita", "quirrell_pie", "¿SNAPE O QUIRRELL?", "doom", vs=True), "Los que leyeron el libro ya saben la respuesta. Los que no: miren muy bien hacia dónde está mirando ese turbante.", "turbante", "mirando"),
        L(e_foto(17, chip_txt="PISTA 2 · EL PAQUETE", mov=1), "Pista dos: el paquete de Gringotts. La bóveda que alguien intentó robar estaba vacía, porque Hagrid ya había sacado lo que había adentro: la Piedra Filosofal.", "paquete", "filosofal"),
        L(e_foto(17, chip_txt="LA PIEDRA FILOSOFAL", mov=3), "¿Y qué es la Piedra Filosofal? Una piedra roja que convierte cualquier metal en oro y produce el Elixir de la Vida, que te hace inmortal.", "oro", "inmortal"),
        L(e_foto(17, chip_txt="NICOLÁS FLAMEL", mov=2), "Su creador, Nicolás Flamel, tiene más de seiscientos años gracias a ella. Y alguien en Hogwarts la quiere. Alguien que necesita volver a la vida.", "flamel", "vida"),
        L(e_ff("fluffy", "PISTA 3 · FLUFFY", 9, 2), "Pista tres: un perro de tres cabezas. En los trailers ya vimos a Fluffy, el perro de Hagrid, cuidando una puerta en el tercer piso. ¿Qué cuida?", "perro", "cuida"),
        L(e_pregunta("¿EL ESPEJO\nDE OESED?", "harry_pie", "mistico", ORO_), "Pista cuatro: el Espejo de Oesed, que muestra lo que más deseas. Para un niño que llamaba a todos los Potter de la guía, ese espejo va a ser devastador.", "espejo", "devastador"),
        L(e_ff("voldemort_brazos", "PISTA 5 · VOLDEMORT", 1, 4), "Y pista cinco: Voldemort no murió. Está débil, escondido, sin cuerpo. Y más cerca de Harry de lo que nadie imagina.", "voldemort", "cerca"),
        L(e_ff("harry_fuego", "QUIDDITCH Y CAPA", 13, 2), "Lo que viene: el quidditch con la escoba Nimbus dos mil y la capa de invisibilidad, que ya vimos en los trailers. Y del libro faltan el trol de Halloween y el ajedrez gigante.", "quidditch", "ajedrez"),
    ]
    B["critica"] = [
        L(e_capitulo(14, "¿QUÉ DICE LA CRÍTICA?", ORO_, "mistico"), "Capítulo catorce. ¿Qué dice la crítica?", "crítica"),
        L(e_cifra(83, "% ROTTEN TOMATOES", "harry_varita", "rojo", ROJ, "LA PELÍCULA DE 2001: 80 %"), "En Rotten Tomatoes la temporada tiene ochenta y tres por ciento de críticas positivas. Más que la película de dos mil uno, que tiene ochenta.", "ochenta", "película"),
        L(e_ff("dumbledore_pie", "THE GUARDIAN · 5 ESTRELLAS", 14, 2), "El más entusiasta fue el diario británico The Guardian: le dio cinco estrellas y dijo que es más divertida que las películas.", "guardian", "divertida"),
        L(e_grupo(["harry_pie", "ron_pie", "hermione_pie"], "«SON NATURALES»", "rojo", ORO_), "La revista Empire dijo que los tres niños protagonistas son naturales, y elogió a Lithgow, Frost, McTeer y Essiedu.", "empire", "naturales"),
        L(e_dos("snape_pie", "quirrell_pie", "LOS QUE NO", "doom", chip_col=ROJ), "Pero no todos aplauden. The Telegraph, The Independent y TheWrap la encontraron lenta o sin alma. Y en SlashFilm dijeron que está muy bien hecha, pero que no aporta nada nuevo.", "lenta", "nuevo"),
        L(e_impacto("¿NI MEJOR\nNI PEOR?", ORO_, "mistico", fig="trio_grupo"), "Una reseña lo resumió muy bien: esta adaptación no es ni mejor ni peor que la película. Es simplemente diferente.", "diferente"),
        L(e_ff("hagrid_fang", "LOS FANS", 6, 2), "¿Y los fans? Divididos entre los que aman que por fin se vea el libro completo, y los que sienten que va demasiado despacio. La pregunta es: ¿tú de qué lado estás?", "fans", "lado"),
    ]
    B["cierre"] = [
        L(e_capitulo(15, "MI OPINIÓN", ROJ, "rojo"), "Y para terminar: mi opinión.", "opinión"),
        L(e_narrador(), "Lo mejor: por fin entendemos a Harry. Los Dursley, la alacena, las llamadas a los Potter… la película nunca tuvo tiempo para eso.", "entendemos", "tiempo"),
        L(e_ff("harry_varita", "EL NUEVO HARRY", 3, 1), "Dominic McLaughlin es el gran acierto: un Harry pequeño, triste, gracioso y valiente al mismo tiempo.", "mclaughlin", "valiente"),
        L(e_pregunta("¿DEMASIADO\nLENTA?", "ron_pie", "rojo", ROJ), "Lo que menos me gustó: en algunos momentos se siente lenta, sobre todo si ya te sabes la historia de memoria.", "lenta", "memoria"),
        L(e_ff("dumbledore_fenix", "UNA NUEVA GENERACIÓN", 13, 1), "Pero hay que entender para quién es: para una nueva generación de niños que va a conocer Hogwarts por primera vez. Y para ellos, esta serie es un regalo.", "generación", "regalo"),
        L(e_estrellas_x("MI NOTA · EPISODIOS 1 Y 2", 4), "¿Mi nota para estos dos episodios? Cuatro de cinco. Fiel, bonita y llena de detalles… aunque sin prisa.", "cuatro"),
        L(e_grupo(["harry_varita", "hermione_pie", "dumbledore_pie", "hagrid_fang"], "COMICS-STORE.COM.CO", "rojo", ORO_), "Y si quieres las figuras de este video, Harry, Hermione, Dumbledore, Hagrid o Voldemort, las encuentras en Comics Store: comics store punto com punto co.", "figuras", "comics"),
        L(e_cta_x(), "Ahora te toca a ti: escribe en los comentarios tu casa de Hogwarts. Gryffindor, Slytherin, Ravenclaw o Hufflepuff. Suscríbete, y nos vemos en el análisis del episodio tres.", "casa", "tres"),
    ]

    B["libro"] = [
        L(e_capitulo(2, "EL LIBRO QUE LO EMPEZÓ TODO", ORO_, "mistico"), "Capítulo dos. El libro que lo empezó todo.", "libro"),
        L(e_ff("harry_pie", "1990 · UN TREN", 12, 1), "La idea de Harry Potter nació en mil novecientos noventa, durante un viaje en tren. J. K. Rowling iba sentada, mirando por la ventana, y apareció en su cabeza un niño que no sabía que era mago.", "tren", "mago"),
        L(e_pregunta("¿QUIÉN LO\nQUERÍA?", "ron_pie", "mistico", ORO_), "Rowling terminó el libro, y las editoriales lo rechazaron una tras otra. Hasta que una pequeña editorial de Londres, Bloomsbury, dijo que sí.", "rechazaron", "bloomsbury"),
        L(e_cifra(500, "EJEMPLARES", "hedwig", "mistico", ORO_, "26 DE JUNIO DE 1997"), "El veintiséis de junio de mil novecientos noventa y siete salió La Piedra Filosofal. La primera impresión fue de apenas quinientos ejemplares.", "veintiséis", "quinientos"),
        L(e_cifra(471000, "DÓLARES", "dumbledore_pie", "mistico", ORO_, "UNA PRIMERA EDICIÓN · 2021"), "Hoy esos libros valen una fortuna. En dos mil veintiuno, una primera edición en perfecto estado se vendió por cuatrocientos setenta y un mil dólares. Un récord.", "fortuna", "récord"),
        L(e_ff("hermione_pie", "¿PIEDRA O HECHICERA?", 7, 2), "Dato curioso: en Estados Unidos le cambiaron el nombre. Allá se llama La Piedra del Hechicero, porque creían que los niños no iban a entender qué era un filósofo.", "estados", "hechicero"),
        L(e_cifra(500, "MILLONES DE LIBROS", "trio_grupo", "rojo", ROJ, "+80 IDIOMAS"), "Hoy la saga ha vendido más de quinientos millones de libros en más de ochenta idiomas. Y el más vendido de los siete sigue siendo el primero.", "quinientos", "primero"),
        L(e_cifra(11, "MILLONES EN 24 HORAS", "voldemort_brazos", "doom", VER), "El último libro, Las Reliquias de la Muerte, vendió once millones de copias en sus primeras veinticuatro horas. El libro de ficción más rápido de la historia.", "once", "historia"),
        L(e_impacto("¿UNA\nTORTUGA?", VER, "mistico", fig="hagrid_pie"), "Y un dato para nosotros: en la traducción al español, Trevor, la mascota de Neville, no es un sapo como en inglés. Es una tortuga.", "español", "tortuga"),
    ]
    B["mundo"] = [
        L(e_capitulo(5, "EL MUNDO MÁGICO EXPLICADO", ORO_, "mistico"), "Capítulo cinco. El mundo mágico explicado, para los que llegan por primera vez.", "mundo", "primera"),
        L(e_ff("harry_pie", "MUGGLES", 2, 1), "Lo primero: los muggles. Así llaman los magos a las personas sin magia. Como los Dursley. Como nosotros.", "muggles", "nosotros"),
        L(e_ff("dumbledore_pie", "UN MUNDO ESCONDIDO", 7, 2), "Los magos viven escondidos entre los muggles. Tienen su propio gobierno, el Ministerio de Magia, y una de sus leyes más importantes es que los muggles nunca descubran que la magia existe.", "ministerio", "existe"),
        L(e_foto(7, chip_txt="EL CALDERO CHORREANTE", mov=3), "Para llegar al Callejón Diagon, hay que entrar a un bar viejo de Londres, el Caldero Chorreante, salir al patio de atrás y tocar unos ladrillos de la pared con la varita. La pared se abre.", "caldero", "pared"),
        L(e_cifra(17, "SICKLES = 1 GALEÓN", "hagrid_fang", "mistico", ORO_, "29 KNUTS = 1 SICKLE"), "El dinero también es distinto. Galeones de oro, sickles de plata y knuts de bronce. Diecisiete sickles hacen un galeón, y veintinueve knuts hacen un sickle.", "galeones", "veintinueve"),
        L(e_ff("hagrid_pie", "LOS DUENDES", 8, 2), "Y todo ese oro lo guardan en Gringotts, el banco de los duendes. Es el lugar más seguro del mundo mágico… después de Hogwarts. Eso lo dice Hagrid, y lo vamos a poner a prueba.", "duendes", "seguro"),
        L(e_ff("hedwig", "EL CORREO", 5, 3), "El correo lo llevan las lechuzas. Por eso a Privet Drive llegaron cientos: el mundo mágico no se rinde cuando quiere entregar una carta.", "lechuzas", "carta"),
        L(e_ff("harry_fuego", "QUIDDITCH", 13, 1), "Y el deporte de los magos es el quidditch. Se juega en el aire, sobre escobas voladoras, con siete jugadores por equipo.", "quidditch", "siete"),
        L(e_cuatro_casas("4 EQUIPOS"), "Cada casa de Hogwarts tiene su equipo, y durante el año juegan entre ellas por la copa de quidditch.", "equipo", "copa"),
        L(e_tarjeta("3 PELOTAS", "QUAFFLE · BLUDGERS\nSNITCH", "harry_varita", ORO_, "mistico"), "Hay tres tipos de pelota. La quaffle, para meter goles por unos aros. Las dos bludgers, que vuelan solas y tratan de tumbar a los jugadores. Y la snitch dorada.", "quaffle", "snitch"),
        L(e_cifra(150, "PUNTOS LA SNITCH", "harry_fuego", "rojo", ORO_), "Atrapar la snitch vale ciento cincuenta puntos y termina el partido. El jugador que la busca se llama buscador. Y Harry va a ser el buscador más joven en un siglo.", "ciento", "buscador"),
        L(e_ff("mcgonagall_pie", "LA NIMBUS 2000", 14, 3), "¿Cómo llega a ese puesto? Gracias a la profesora McGonagall, que lo ve volar y le consigue una escoba de regalo: la Nimbus dos mil. En los trailers ya la vimos.", "nimbus", "trailers"),
    ]
    B["materias"] = [
        L(e_capitulo(8, "LAS CLASES DE HOGWARTS", VER, "mistico"), "Capítulo ocho. Las clases de Hogwarts y sus profesores.", "clases", "profesores"),
        L(e_ff("harry_pie", "EL HORARIO DE HARRY", 16, 1), "Un detalle del tráiler: si pausas en el momento justo, se ve el horario de clases de Harry para toda la semana, escrito a mano y con colores.", "horario", "colores"),
        L(e_ff("mcgonagall_pie", "TRANSFORMACIONES", 14, 2), "Transformaciones, con McGonagall: convertir un objeto en otro. Una de las materias más difíciles. En el tráiler, en esa clase, se escucha un hechizo nuevo: Acufors.", "transformaciones", "acufors"),
        L(e_ff("snape_varita", "POCIONES", 9, 4), "Pociones, con Snape, en las mazmorras. En su primera clase, en el libro, humilla a Harry con tres preguntas que nadie de primer año podría responder.", "pociones", "humilla"),
        L(e_foto(16, chip_txt="ENCANTAMIENTOS", mov=2), "Encantamientos, con el profesor Flitwick. Ahí aprenden su primer hechizo de levitación: Wingardium Leviosa. Y Hermione le corrige la pronunciación a Ron. Es leviósa, no leviosá.", "leviosa", "ron"),
        L(e_foto(7, chip_txt="HERBOLOGÍA", mov=4), "Herbología, con la profesora Sprout, en los invernaderos. Plantas mágicas, algunas peligrosas. El tráiler ya nos llevó a esos invernaderos.", "herbología", "invernaderos"),
        L(e_ff("quirrell_pie", "DEFENSA CONTRA LAS ARTES OSCURAS", 14, 4), "Defensa Contra las Artes Oscuras, con Quirrell. Dicen que ese puesto está maldito: ningún profesor dura más de un año. Recuerda esa maldición.", "defensa", "maldición"),
        L(e_ff("hedwig", "HISTORIA Y ASTRONOMÍA", 13, 3), "Historia de la Magia, la clase más aburrida, porque el profesor es un fantasma que ni siquiera se dio cuenta de que murió. Y Astronomía, a medianoche, en la torre más alta.", "fantasma", "astronomía"),
        L(e_ff("harry_fuego", "CLASE DE VUELO", 13, 1), "Y la favorita de Harry: la clase de vuelo. Ahí descubre que tiene un talento natural sobre una escoba.", "vuelo", "escoba"),
    ]
    B["top10"] = [
        L(e_impacto("LOS 10 MEJORES\nMOMENTOS", ORO_, "rojo", fig="harry_varita"), "Y ahora, los diez mejores momentos de los dos primeros episodios.", "diez", "momentos"),
        L(e_ff("dumbledore_pie", "#10 · LAS LUCES DE PRIVET DRIVE", 2, 3), "Número diez: Dumbledore apagando, una por una, las luces de Privet Drive. Pura magia, sin un solo efecto exagerado.", "diez", "luces"),
        L(e_foto(4, chip_txt="#9 · LA SERPIENTE", mov=2), "Número nueve: la serpiente del zoológico. La primera vez que Harry hace magia frente a todos… sin saberlo.", "nueve", "serpiente"),
        L(e_foto(5, chip_txt="#8 · LA LLUVIA DE CARTAS", mov=1), "Número ocho: cientos de cartas saliendo por la chimenea, y Vernon perdiendo la cabeza.", "ocho", "cartas"),
        L(e_ff("hagrid_pie", "#7 · «ERES UN MAGO»", 6, 1), "Número siete: Hagrid derribando la puerta en la tormenta, y la frase que todos esperábamos.", "siete", "frase"),
        L(e_foto(7, chip_txt="#6 · EL CALLEJÓN DIAGON", mov=2), "Número seis: la primera mirada de Harry al Callejón Diagon. El final perfecto para el episodio uno.", "seis", "diagon"),
        L(e_ff("varita_harry", "#5 · LA VARITA LO ESCOGE", 10, 1), "Número cinco: la varita que escoge a Harry, y el silencio de Olivánder cuando entiende de quién es hermana.", "cinco", "hermana"),
        L(e_foto(12, chip_txt="#4 · «DOS DE CADA UNO»", mov=3), "Número cuatro: Harry, que nunca tuvo nada, comprando dulces para compartir con su primer amigo.", "cuatro", "amigo"),
        L(e_foto(13, chip_txt="#3 · HOGWARTS", mov=1), "Número tres: los botes cruzando el lago, y el castillo apareciendo por primera vez.", "tres", "castillo"),
        L(e_foto(15, chip_txt="#2 · EL SOMBRERO", mov=2), "Número dos: Harry bajo el Sombrero, susurrando: Slytherin no.", "dos", "slytherin"),
        L(e_ff("harry_pie", "#1 · LAS LLAMADAS", 3, 1), "Y número uno: Harry, solo, de noche, llamando a cada Potter de la guía telefónica. La escena que no está en el libro… y que mejor entiende a Harry.", "uno", "llamando"),
    ]
    return B

ORDEN = ("intro", "antes", "libro", "cap1", "cap2", "mundo", "casas", "varitas", "materias", "personajes", "nuevo", "difpeli", "huevos", "top10", "teorias", "critica", "cierre")
PARTES = {"1": ("intro", "antes", "libro", "cap1"), "2": ("cap2", "mundo"), "3": ("casas", "varitas"), "4": ("materias", "personajes", "nuevo", "difpeli"), "5": ("huevos", "top10", "teorias", "critica", "cierre")}

FOTO_AMB = {1: "noche+tension", 2: "viento", 3: "noche", 4: "tension", 5: "magia+viento", 6: "tormenta", 7: "multitud+magia", 8: "campanas",
            9: "fuego+maquina", 10: "magia", 11: "maquina+multitud", 12: "maquina", 13: "noche+viento", 14: "magia+campanas", 15: "magia",
            16: "fuego+noche", 17: "magia+cosmos"}
FOTO_CLIMA = {6: "tormenta", 9: "fuego"}
CLAVE_AMB = [("voldemort", "magia+tension"), ("varita", "magia"), ("sombrero", "magia"), ("slytherin", "magia"), ("fénix", "fuego+magia"), ("dragón", "fuego")]

def preparar(esc):
    for fn, txt, _ in esc:
        low = txt.lower(); a = None
        if getattr(fn, "foto", None): a = FOTO_AMB.get(fn.foto); fn.clima = FOTO_CLIMA.get(fn.foto)
        else:
            a = next((v for k, v in CLAVE_AMB if k in low), None)
            if not a: a = {"impacto": "magia+impacto", "capitulo": "cosmos", "tarjeta": "magia", "casa": "magia+campanas", "casas": "magia", "estrellas": "magia", "cifra": "magia"}.get(fn.__name__)
        if a and fn.__name__ != "narrador": fn.amb = a
    return clima.envolver(esc)

def guion_yt():
    B = bloques(); solo = os.environ.get("SOLO"); p_ = os.environ.get("PARTE"); esc = []
    for k in (PARTES[p_] if p_ else [solo] if solo else ORDEN): esc += B[k]
    esc = preparar(esc)
    return esc, [i for i, e in enumerate(esc) if e[0].__name__ == "narrador" and i > 1]

# ---------------------------------------------------------------- cortos verticales
def _sin_narr(esc): return [e for e in esc if e[0].__name__ != "narrador"]
def _todo():
    B = bloques(); esc = []
    for k in ORDEN: esc += B[k]
    return esc
def _tr(esc, desde, hasta): return _sin_narr(_tramo(esc, desde, hasta))
CTA_YT = "Esto es solo una parte. Mira el análisis completo de los episodios uno y dos de Harry Potter en nuestro canal de YouTube. Comenta tu casa."
def guion_corto(v):
    esc = _todo()
    G_ = {
     "fb1": (L(e_impacto("LAS 4 CASAS\nEXPLICADAS", ROJ, "rojo", fig="mcgonagall_sombrero"), "Las cuatro casas de Hogwarts, explicadas en dos minutos.", "casas"),
             _tr(esc, "Al llegar, cada alumno es asignado", "Su fantasma es el Barón") + _tr(esc, "Ravenclaw, de Rowena", "Hufflepuff, de Helga") + _tr(esc, "Mucha gente cree que Hufflepuff", "Mucha gente cree que Hufflepuff")),
     "fb2": (L(e_impacto("LAS VARITAS\nEXPLICADAS", ORO_, "mistico", fig="varitas_8"), "Todo lo que tienes que saber de las varitas de Harry Potter.", "varitas"),
             _tr(esc, "Olivánder lo dice clarito", "Y el tercero: pelo de unicornio") + _tr(esc, "Ahora, lo intermedio. La varita de Harry", "La de Hermione: madera de vid")),
     "fb3": (L(e_impacto("LO QUE CAMBIÓ\nDEL LIBRO", ROJ, "rojo", fig="trio_grupo"), "Todo lo que la serie de HBO cambió del libro.", "cambió"),
             _tr(esc, "Cambio uno: el libro empieza", "Y cambio seis: Petunia") + _tr(esc, "Uno: el día de Vernon", "Tres: el pastel de Hagrid")),
     "fb4": (L(e_impacto("EASTER EGGS\nQUE NADIE VIO", MOR, "mistico", fig="mcgonagall_pie"), "Los detalles escondidos de Harry Potter que casi nadie vio.", "detalles"),
             _tr(esc, "Uno: antes de empezar, el logo", "Ocho: según las notas")),
     "tt1": (L(e_impacto("«SLYTHERIN\nNO»", VER, "doom", fig="harry_fuego"), "Harry pudo haber quedado en Slytherin. Te explico por qué no.", "slytherin"),
             _tr(esc, "Ahora lo complejo: ¿cómo decide", "Y el Sombrero lo escuchó") + _tr(esc, "Y un dato que muchos no saben", "Y Neville Longbottom")),
     "tt2": (L(e_impacto("VARITAS\nHERMANAS", (60, 255, 120), "doom", fig="voldemort_varita"), "La varita de Harry y la de Voldemort son hermanas.", "hermanas"),
             _tr(esc, "Ahora, lo intermedio. La varita de Harry", "¿Y Ron? Ron no compra")),
     "tt3": (L(e_impacto("LA ESCENA\nMÁS TRISTE", ROJ, "rojo", fig="harry_pie"), "La escena más triste de la nueva serie de Harry Potter no está en el libro.", "triste"),
             _tr(esc, "Diez años después, Harry duerme", "Y aquí la serie hace algo que muchos") + _tr(esc, "Y aquí viene la escena más triste", "Busca a alguien, a quien sea") + _tr(esc, "Y número uno: Harry, solo", "Y número uno: Harry, solo") + _tr(esc, "Medianoche. Harry cumple", "Es Hagrid. Le trae")),
     "tt4": (L(e_impacto("LA TELA DE\nMAGGIE SMITH", VER, "mistico", fig="mcgonagall_sombrero"), "El homenaje escondido a Maggie Smith en la serie de Harry Potter.", "maggie"),
             _tr(esc, "Minerva McGonagall, subdirectora", "Minerva McGonagall, subdirectora") + _tr(esc, "Dos, el más bonito", "Cuatro: una camiseta") + _tr(esc, "Transformaciones, con McGonagall", "Transformaciones, con McGonagall")),
    }
    g, tramo = G_[v]; g[0].amb = "impacto+magia"
    return preparar([g] + tramo + [L(e_cta_x(youtube=True), CTA_YT, "youtube", "casa")])

if __name__ == "__main__":
    v = sys.argv[1]; out = sys.argv[2]
    esc, re_ = guion_yt() if v == "yt" else (guion_corto(v), None)
    if os.environ.get("CONTAR"):
        n = sum(len(e[1].split()) for e in esc); print(v, len(esc), "escenas", n, "palabras ≈", round(n / 150, 1), "min"); sys.exit()
    if os.environ.get("HOJA"):
        tiles = []
        for fn, txt, cl in esc:
            fr = fn(1.8, 4.0).convert("RGB"); tiles.append(fr.resize((fr.width // 6, fr.height // 6)))
        tw, th = tiles[0].size; cols = 8; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (tw * cols, th * rows))
        for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * tw, (i // cols) * th))
        sh.save(out); print("hoja", len(tiles)); sys.exit()
    render(esc, out, regancho_idx=re_, musica="epica", pron=PRON, estilo="neon", colores=COLORES,
           formato="horizontal" if lib.HORIZONTAL else "vertical", y_sub=250)
