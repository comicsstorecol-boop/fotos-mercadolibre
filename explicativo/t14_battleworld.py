"""Comics Store · BATTLEWORLD: los 41 dominios del imperio de Doom (YouTube ~40 min) + 4 TikTok + 4 FB/IG.
Mismo formato que t12/t13. Globo animado en bw_mapa.py (41 dominios, bordes dorados, Knowhere, el Escudo). Ambiente "espacio" = terror cósmico.
  FORMATO=horizontal python3 t14_battleworld.py yt salida.mp4  (PARTE=1..5)   |  CONTAR=1 / HOJA=1  |  cortos: tt1..tt4, fb1..fb4
Figuras: biblioteca/figuras/marvel · Fondos: biblioteca/fondos/battleworld + doomsday."""
import os, sys, shutil, math, random
os.environ.setdefault("SEMILLA", "battleworld_41")
os.environ.setdefault("NARR_TOMAS_H", "h1_0r,h2_0r")
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(HERE)
os.environ.setdefault("FIG_DIR", os.path.join(KIT, "biblioteca", "figuras", "marvel"))
os.environ.setdefault("IMG_DIR", "/home/claude/bw/img")
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "hp"))
IMG = os.environ["IMG_DIR"]

import bw_mapa as _BM
FONDOS = {n: _BM._ruta_fondo(d["fondo"]) for n, d in _BM.DOM.items() if d["fondo"]}
FONDOS.update({56: os.path.join(_BM.BW, "bw_limbo2.jpg"), 50: os.path.join(_BM.BW, "bw_espacio.jpg"), 51: os.path.join(_BM.DD, "dd_battleworld.jpg"), 52: os.path.join(_BM.DD, "dd_trono_blanco3.jpg"),
               53: os.path.join(_BM.DD, "dd_yggdrasil.jpg"), 54: os.path.join(_BM.DD, "dd_dos_tierras.jpg")})
os.makedirs(IMG, exist_ok=True)
for n, ruta in FONDOS.items():
    dst = os.path.join(IMG, f"{n:02d}.jpg")
    if not os.path.exists(dst): shutil.copy(ruta, dst)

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
from PIL import ImageFont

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
HUMO_F = {2, 3, 5, 25, 26, 37, 38}; LUZ = {12, 15, 19, 29, 35, 52}; CHISPA_F = {10, 18, 19, 40, 53}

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
TF.COLOR_FIG.update({"doom": VER, "thanos": ORO_, "ultron": ROJ, "apocalipsis": AZ, "sinister": ROJ, "khonshu": PLATA, "hyperion": ORO_,
    "blackbolt": PLATA, "zombi": VER, "zombis": VER, "molecula": MOR, "shehulk": VER, "panther": MOR, "craneo": ROJ, "britania": AZ, "gwen": (255, 120, 220)})
COLORES = (ORO_, VER)
_EN = ["Battleworld", "Greenland", "Dystopia", "Technopolis", "Utopolis", "Weirdworld", "Arachnia", "Marville", "Agamotto", "Warzone", "Quack",
 "Hala", "Field", "Westchester", "Killville", "Arcadia", "Sinister", "Mister", "Perfection", "Xandar", "Avalon", "Higher", "Spider", "Island", "Knowhere",
 "Beyonders", "Shang-Chi", "Zheng", "Zu", "Hyperion", "Nighthawk", "Braddock", "Jamie", "Brian", "Elizabeth", "Osborn", "Norman", "Bolt", "Holy", "Wood",
 "Forest", "Hills", "Yinsen", "Mondo", "City", "Nomad", "Miguel", "Stone", "Jacqueline", "Cochran", "Carol", "Danvers", "Erik", "Magnus", "Robert", "Kelly",
 "Logan", "Cassandra", "Nova", "Mordo", "Jennifer", "Walters", "Madelyne", "Pryor", "Colossus", "Ultron", "Abigail", "Brand", "Ben", "Grimm", "Roxxon",
 "Kiri", "Oshiro", "Timely", "Morgan", "Fay", "Devil", "Dinosaur", "Moon", "Boy", "Susan", "Storm", "Franklin", "Strange", "Gwen", "Hulks", "Thor",
 "Peter", "Parker", "Stark", "Tony", "Reed", "Richards", "Hickman", "Doomsday", "Secret", "Wars", "Ultimate", "Hydra", "Inferno", "Mutopia", "Doom",
 "Doomstadt", "Doomgard", "Wastelands", "Marvel", "Comics", "Store", "Bast", "Namor", "Panther", "Black", "Avengers", "X-Men"]
PRON = {w.lower(): ("en", w) for w in _EN}
PRON.update({"khonshu": ("es", "Jónshu"), "modok": ("es", "Módok"), "corps": ("es", "cor"), "kun": ("es", "kun"), "yggdrasil": ("es", "ígdrasil"),
             "she-hulk": ("en", "She-Hulk"), "k'un-l'un": ("es", "kun lun"), "nick": ("en", "Nick")})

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


# ---------------------------------------------------------------- Battleworld: globo, vuelos y dominios
import bw_mapa as BM
DOM = BM.DOM
_KH = Image.open(os.path.join(os.environ["FIG_DIR"], "knowhere_cabeza.png")).convert("RGBA")
GOT = BM.FUENTE

def _gotico(c, txt, x, y, tam, col=(255, 235, 190), a=1., glow_col=ORO_):
    if a <= 0: return
    f = ImageFont.truetype(GOT, int(tam)); w = f.getlength(txt)
    L_ = Image.new("RGBA", (int(w + 60), int(tam * 1.8)), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    d.text((30, tam * .2), txt, font=f, fill=col + (int(255 * a),), stroke_width=max(3, int(tam / 14)), stroke_fill=(25, 10, 0, int(255 * a)))
    g = L_.filter(ImageFilter.GaussianBlur(tam / 6)); g = Image.eval(g, lambda v: v)
    gl = Image.new("RGBA", L_.size, glow_col + (0,)); gl.putalpha(g.getchannel("A").point(lambda v: int(v * .7 * a)))
    c.alpha_composite(gl, (int(x - L_.width / 2), int(y - L_.height / 2))); c.alpha_composite(L_, (int(x - L_.width / 2), int(y - L_.height / 2)))

def _knowhere(c, t, R, cx, cy, delante):
    ang = -1.2 + t * .25; kx = cx + math.cos(ang) * R * 1.7; ky = cy - P(150, 330) + math.sin(ang) * P(120, 200)
    fr = math.sin(ang) > 0
    if fr != delante: return
    ks = int(P(200, 170) + P(70, 60) * math.sin(ang)); k2 = _KH.copy(); k2.thumbnail((ks, ks))
    c.alpha_composite(k2, (int(kx - k2.width / 2), int(ky - k2.height / 2)))

def e_espacio(chip_txt=None, lon=0., lat=12., R0=None, R1=None, giro=25., resalta=None, kh=True, titulo=None):
    """El planeta en el espacio: gira, la cámara se acerca, Knowhere orbita. Ambiente de terror cósmico."""
    def f(t, d):
        u = MV.tween(t, 0, max(.1, d), "sine_inout"); c = BM.espacio(W, H)
        r0 = R0 or P(340, 300); r1 = R1 or P(470, 420); R = r0 + (r1 - r0) * u; cx, cy = W / 2, P(H * .53, H * .5)
        if kh: _knowhere(c, t, R, cx, cy, False)
        BM.halo(c, R, cx, cy, fuerza=140); BM.globo(c, lon + giro * u, lat, R, cx, cy, resalta=resalta, t=t)
        if kh: _knowhere(c, t, R, cx, cy, True)
        if titulo: _gotico(c, titulo, W / 2, P(140, 260), P(96, 100), a=eo(pr(t, .2, .5)))
        if chip_txt: chip(c, chip_txt, W / 2, P(1000, 1640), ORO_, P(42, 40), MV.tween(t, .4, .35, "back_out"))
        vineta(c, 160); return c
    f = S("espacio", f); f.amb = "espacio"; return f

def e_vuelo(n, sub=None):
    """La cámara gira el planeta hasta el dominio n, lo ilumina y se acerca; nombre en gótico."""
    d0 = DOM[n]
    def f(t, d):
        u = MV.tween(t, 0, min(d, 3.0), "sine_inout"); c = BM.espacio(W, H)
        lon = d0["lon"] - 40 * (1 - u); lat = 12 * (1 - u) + d0["lat"] * .9 * u
        R = P(420, 380) + (P(1250, 1050) - P(420, 380)) * u; cx, cy = W / 2, P(H * .5, H * .44)
        BM.halo(c, R, cx, cy, fuerza=int(140 * (1 - u * .6))); BM.globo(c, lon, lat, R, cx, cy, resalta=n, t=t)
        k = eo(pr(t, .6, .5))
        if k > 0:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(ov)
            y0 = P(820, 1420); dd.rectangle((0, y0, W, y0 + P(240, 300)), fill=(0, 0, 0, int(150 * k))); c.alpha_composite(ov)
            texto(c, f"DOMINIO {n}" if n != 41 else "LA FRONTERA", W / 2, y0 + P(50, 60), P(40, 46), ORO_, alpha=k)
            _gotico(c, d0["nombre"], W / 2, y0 + P(140, 170), P(92, 96), a=k)
            if sub: texto(c, sub, W / 2, y0 + P(215, 260), P(32, 34), (230, 230, 230), alpha=k)
        flash(c, t, .1, ORO_); vineta(c, 150); return c
    f = S("vuelo", f); f.amb = "espacio+magia"; return f

FN = {n: n for n, d_ in DOM.items() if d_["fondo"]}   # número de fondo = número de dominio (si tiene imagen)
def e_dom(n, fig=None, chip_txt=None, mov=1, lado="c", sacude=False, boom=False):
    """Dentro del dominio: su escenario con la figura de quien lo habita. Si no hay escenario, el globo muy de cerca."""
    if n in FN: return e_foto(FN[n], fig=fig, chip_txt=chip_txt, mov=mov, lado=lado, sacude=sacude, boom=boom)
    d0 = DOM[n]
    def f(t, d):
        c = BM.espacio(W, H); R = P(2300, 1900); u = MV.tween(t, 0, d, "sine_inout")
        BM.globo(c, d0["lon"] - 6 + 12 * u, d0["lat"] * .9, R, W / 2, P(H * .62, H * .55), resalta=n, t=t)
        if fig: figura(c, fig, {"c": W / 2, "i": P(W * .3, W * .26), "d": P(W * .7, W * .74)}[lado], PISO, h_fit(fig, FH * 1.05, P(W * .8, W * .48)), t, "sube")
        if chip_txt: chip(c, chip_txt, W / 2, P(1840, 1010), color_de(fig) if fig else ORO_, P(44, 42), MV.tween(t, .45, .35, "back_out"))
        vineta(c, 150); return shake(c, t, 12) if sacude else c
    f = S("foto", f); return f

def e_ley(num, titulo, fig, col=ORO_, pal="doom"):
    return e_tarjeta(f"LEY {num}", titulo, fig, col, pal)

def e_cta_x(youtube=False, palabra="DOMINIO"):
    def f(t, d):
        c = cosmos(t, "doom")
        figura(c, "doom_emperador", P(W / 2, W * .24), P(1180, 900), P(760, 760), t, "pop", reflejo=False)
        caja_comentario(c, t, palabra, x=P(W / 2, W * .68), y=P(1320, 400), col=VER)
        if youtube: chip(c, "VIDEO COMPLETO EN YOUTUBE", W / 2, P(1560, 900), ROJO, P(40, 38), eo(pr(t, 1.6, .3)), (40, 6, 10))
        barra_suscribir(c, t, x=P(W / 2, W * .68), y=P(1740, 600), inicio=2.0 if youtube else 1.4)
        return c
    return S("cta", f)

def e_suscribete():
    """Incursión del narrador a mitad del video: suscríbete."""
    def f(t, d):
        c = cosmos(t, "rojo"); particulas(c, t, ROJ, n=40)
        figura(c, "doom_brazos", P(W * .22, W * .5), PISO, P(820, 700), t, "izq", alpha=1.)
        texto(c, "¡SUSCRÍBETE!", P(W * .62, W / 2), P(380, 300), P(120, 110), (255, 255, 255), glow_col=ROJ, stroke=8, alpha=eo(pr(t, .1, .3)))
        barra_suscribir(c, t, x=P(W * .62, W / 2), y=P(640, 1500), inicio=.6)
        chip(c, "SE VIENEN COSAS MUY INTERESANTES", P(W * .62, W / 2), P(860, 1700), ORO_, P(40, 36), eo(pr(t, 1.4, .3)))
        flash(c, t, .1, ROJ); return c
    return S("cta", f)

# ---------------------------------------------------------------- guion
def bloques():
    B = {}
    B["intro"] = [
        L(e_espacio("UN PLANETA HECHO DE UNIVERSOS MUERTOS", -40, 10, giro=30), "En el espacio vacío, donde antes había infinitos universos, hoy solo queda un planeta. Y tiene un solo dios.", "planeta", "dios"),
        L(e_ff("doom_emperador", "DIOS EMPERADOR DOOM", 19, 1), "Su nombre es Doom. Y este es su mundo: Battleworld.", "doom", "battleworld"),
        L(e_narrador(), INTRO_GAMER[0], *INTRO_GAMER[1]),
        L(e_impacto("41\nDOMINIOS", ORO_, "doom", fig="doom_magia"), "Hoy vamos a recorrer los cuarenta y un dominios de Battleworld. Uno por uno. Quién los gobierna, quién vive ahí y qué reglas tienen.", "cuarenta", "reglas"),
        L(e_espacio("EL MAPA COMPLETO", 0, 14, giro=60, R0=P(300, 280), R1=P(430, 400)), "Vamos a verlo desde afuera, como un mapa vivo. Y vamos a entrar a cada territorio con las figuras de nuestra tienda.", "afuera", "territorio"),
        L(e_pregunta("¿DÓNDE\nVIVIRÍAS TÚ?", "thor_rayos", "doom", VER), "Y al final quiero que me digas en los comentarios: si te tocara vivir en Battleworld, ¿en qué dominio vivirías?", "comentarios", "vivirías"),
        L(e_dos("doom_brazos", "thanos_mano", "FIGURAS DE COMICS STORE", "doom", chip_col=ORO_), "Todas las figuras que vas a ver son de Comics Store. Empezamos.", "figuras", "empezamos"),
    ]
    B["que"] = [
        L(e_capitulo(1, "¿QUÉ ES BATTLEWORLD?", VER, "doom"), "Capítulo uno. ¿Qué es Battleworld?", "battleworld"),
        L(e_foto(54, chip_txt="LAS INCURSIONES", mov=1, boom=True), "Todo empieza con las incursiones. En los cómics de Secret Wars de dos mil quince, el multiverso se está muriendo: dos Tierras de realidades vecinas chocan.", "incursiones", "chocan"),
        L(e_cifra(8, "HORAS", "reed_pie", "azul", AZ, "O SE DESTRUYE UNA TIERRA, O MUEREN LAS DOS"), "Si en ocho horas ninguna de las dos es destruida, los dos universos completos desaparecen.", "ocho", "desaparecen"),
        L(e_dos("cap_infinity", "iron_tony", "616 CONTRA 1610", "azul", vs=True), "La última incursión enfrenta a la Tierra seiscientos dieciséis, la de los héroes clásicos, contra la Tierra mil seiscientos diez, el universo Ultimate.", "seiscientos", "ultimate"),
        L(e_ff("molecula_pie", "EL HOMBRE MOLÉCULA", 53, 2), "Y en ese último segundo, Doom hace lo impensable: le roba su poder a los Beyonders, los seres que estaban destruyendo el multiverso, y lo guarda dentro del Hombre Molécula.", "beyonders", "molécula"),
        L(e_foto(51, chip_txt="BATTLEWORLD", mov=2), "Con ese poder, Doom recoge los pedazos que quedaban de cada universo y los cose en un solo planeta.", "pedazos", "planeta"),
        L(e_impacto("CADA PEDAZO\nES UN DOMINIO", ORO_, "doom", fig="doom_blanco"), "Cada pedazo se convierte en un dominio. Y cada dominio tiene un barón, un gobernante que le jura lealtad a Doom.", "dominio", "barón"),
        L(e_ff("doom_emperador", "CASTILLO DOOM", 19, 3), "Doom gobierna desde Doomstadt, la capital, en el Castillo Doom. Su trono es Yggdrasil, el Árbol del Mundo, que crece a través del castillo.", "doomstadt", "árbol"),
        L(e_dos("sue_campo", "doom_emperador", "LA FAMILIA DEL EMPERADOR", "doom", chip_col=VER), "Y a su lado tiene algo que nunca tuvo: a Susan Storm como esposa, y a Franklin y Valeria como sus hijos.", "susan", "hijos"),
        L(e_pregunta("¿Y NADIE\nSE ACUERDA?", "reed_brazo", "doom", VER), "¿Y nadie recuerda que antes existía otra cosa? No. Doom reescribió la memoria de todos. Para los habitantes de Battleworld, Doom creó el mundo. Es su dios.", "memoria", "dios"),
        L(e_cifra(8, "AÑOS DE REINADO", "doom_magia", "doom", VER), "Y así gobernó durante ocho años.", "ocho"),
    ]
    B["emperador"] = [
        L(e_capitulo(3, "EL DIOS EMPERADOR: DATOS RAROS", VER, "doom"), "Capítulo tres. El Dios Emperador Doom: los datos más raros y las anomalías de su mundo.", "emperador", "anomalías"),
        L(e_ff("doom_emperador", "LA RELIGIÓN DE DOOM", 19, 1), "Dato uno: en Battleworld, Doom no es un rey. Es la religión. Sus textos sagrados dicen que Dios Doom creó la luz… y después la tierra.", "religión", "luz"),
        L(e_espacio("LA LUNA DE BATTLEWORLD", 30, 12, giro=25, R0=P(300, 280), R1=P(330, 300)), "Anomalía uno: la luna de Battleworld es una cabeza. Es Knowhere, la cabeza cortada de un Celestial.", "luna", "cabeza"),
        L(e_ff("knowhere_cabeza", "UN CELESTIAL DECAPITADO", 50, 2), "Según la historia del planeta, un Celestial vino a reclamar Battleworld… y Doom lo destruyó. Dejó su cabeza flotando en el cielo como recordatorio de su poder.", "celestial", "recordatorio"),
        L(e_ff("antorcha_fuego", "EL SOL ES JOHNNY STORM", 50, 3), "Anomalía dos: el sol. El sol de Battleworld es Johnny Storm, la Antorcha Humana, colgado en el cielo para iluminar el mundo de Doom.", "sol", "johnny"),
        L(e_ff("cosa_pelea", "LA MURALLA ES BEN GRIMM", 41, 2), "Anomalía tres: la Cosa, Ben Grimm, forma parte del Escudo, la gran muralla del sur. Doom convirtió a dos miembros de los Cuatro Fantásticos en partes del paisaje.", "grimm", "paisaje"),
        L(e_ff("sue_campo", "LA FAMILIA ROBADA", 19, 3), "Anomalía cuatro: la familia. Lo primero que hizo Doom al volverse dios fue reemplazar a Reed. Borró a Reed de la memoria de todos, se casó con Sue Storm y crió a Franklin y Valeria como sus hijos.", "reemplazar", "hijos"),
        L(e_dos("sue_escudo", "doom_emperador", "VALERIA SOSPECHA", "doom", chip_col=VER), "Pero hay grietas. Valeria, que es un genio, empieza a sospechar de su «padre». Y en Battleworld ella dirige una escuela con el nombre de su «padre»: el Instituto Victor von Doom para jóvenes dotados.", "valeria", "instituto"),
        L(e_ff("doom_blanco", "GALACTUS, EL GUARDIA", 52, 2), "Anomalía cinco: en el Castillo Doom, uno de los centinelas es Galactus. El devorador de mundos, convertido en guardia de la puerta.", "galactus", "guardia"),
        L(e_ff("molecula_pie", "EL PODER DE BATTLEWORLD", 53, 1), "Dato dos: ¿de dónde sale el poder que sostiene Battleworld? Doom, el Doctor Strange y el Hombre Molécula mataron a los Beyonders, los seres que destruyeron el multiverso. Su poder quedó guardado dentro del Hombre Molécula… y Doom lo usa para mantener su mundo.", "poder", "molécula"),
        L(e_ff("strange_escudo", "STRANGE MUERE", 18, 2, sacude=True), "Dato tres: Doom mata a su propio sheriff. Cuando Strange ayuda a los sobrevivientes y le dice que en el fondo le tiene miedo a Reed, Doom lo mata.", "sheriff", "miedo"),
        L(e_ff("ciclope_rayo", "CÍCLOPE CON EL FÉNIX", 19, 3, sacude=True), "Dato cuatro: Cíclope, con el poder del Fénix, intenta derrotar a Doom. Doom lo mata casi sin esfuerzo.", "fénix", "esfuerzo"),
        L(e_ff("thanos_pie", "THANOS SE NIEGA", 19, 2, sacude=True), "Dato cinco: Thanos se niega a servirle… y Doom también lo mata.", "thanos", "mata"),
        L(e_impacto("EL ÚNICO DEFECTO\nDE SU MUNDO", VER, "doom", fig="doom_brazos"), "Y el dato más humano: a solas con Sue, Doom confiesa que siente que está fallando como dios. Su mundo es perfecto… y el único defecto es él.", "fallando", "defecto"),
        L(e_ff("doom_mcu", "LA CARA QUE NI DIOS PUDO CURAR", 19, 4), "Y hay algo que ni con todo el poder del universo pudo arreglar: las cicatrices de su cara.", "cicatrices", "cara"),
        L(e_cifra(8, "AÑOS COMO DIOS", "doom_magia", "doom", VER, "NADIE RECUERDA OTRA COSA"), "Y el último dato: Doom gobierna Battleworld durante ocho años. Para sus habitantes, el mundo siempre fue así. Nadie recuerda que antes existía un multiverso.", "ocho", "multiverso"),
    ]
    B["leyes"] = [
        L(e_capitulo(2, "LAS LEYES DE DOOM", ROJ, "rojo"), "Capítulo dos. Las leyes de Doom.", "leyes"),
        L(e_ley(1, "DOOM ES DIOS", "doom_emperador", VER), "Ley número uno: Doom es dios. Es la ley y la religión al mismo tiempo, y su historia oficial es la única que se enseña.", "dios", "religión"),
        L(e_ley(2, "LOS BARONES GOBIERNAN…\nMIENTRAS DOOM QUIERA", "sinister_capa", ROJ, "rojo"), "Ley número dos: cada barón tiene control total de su dominio, siempre que obedezca a Doom. Pero Doom puede quitarlo, desterrarlo o matarlo cuando quiera.", "barón", "matarlo"),
        L(e_ley(3, "PROHIBIDO CRUZAR\nSIN PERMISO", "thor_rayos", AZ, "azul"), "Ley número tres: nadie cruza de un dominio a otro sin permiso de su barón o de Doom. El que lo intente, se encuentra con los Thor.", "cruza", "thor"),
        L(e_foto(14, chip_txt="LOS THOR CORPS", mov=1), "Porque la policía de Battleworld no son humanos. Son los Thor: un ejército de versiones de Thor de todas las realidades, todos dignos, y todos al servicio de Doom.", "policía", "thor"),
        L(e_ff("strange_escudo", "SHERIFF STRANGE", 18, 2), "Y al mando de la ley está el Doctor Strange, ahora el Sheriff Strange. Cuando dos dominios pelean, el juicio es en el Castillo Doom, con Strange como fiscal y juez.", "sheriff", "juez"),
        L(e_ley(4, "LOS CONDENADOS\nVAN AL ESCUDO", "cosa_pelea", PLATA, "mistico"), "Ley número cuatro: los criminales y los exiliados políticos son condenados a vigilar el Escudo, la muralla del sur. Y créeme: es casi una sentencia de muerte.", "escudo", "muerte"),
        L(e_espacio("EL MAPA", 0, 8, giro=90, R0=P(380, 330), R1=P(400, 360)), "Ahora sí. Este es el mapa. Vamos dominio por dominio, de norte a sur.", "mapa", "sur"),
    ]
    def D(n, sub, lineas):
        """Bloque de un dominio: vuelo + escenas dentro."""
        return [L(e_vuelo(n, sub), lineas[0][0], *lineas[0][1:])] + [L(*x) for x in lineas[1:]]
    B["norte"] = [L(e_capitulo(4, "EL NORTE: DOMINIOS 1 AL 10", ORO_, "doom"), "Capítulo cuatro. El norte de Battleworld. Dominios del uno al diez.", "norte", "diez")]
    B["norte"] += D(1, "PLANET HULK", [("Dominio uno: Greenland. Un territorio empapado de radiación gamma, donde hasta las plantas pueden matarte y casi ningún forastero sale vivo.", "greenland", "plantas"),
        (e_dom(1, "redhulk_salta", "EL REY ROJO", 1), "Aquí viven tribus de Hulks, y su gobernante era el Rey Rojo, que mandaba a punta de miedo.", "hulks", "miedo"),
        (e_dom(1, "cap_corre", "EL TRATO DE DOOM", 3), "Doom manda a una versión gladiadora de Steve Rogers con un trato: matar al Rey Rojo y, a cambio, encontrar a su compañero perdido, Bucky.", "rogers", "bucky"),
        (e_dom(1, "hulk_pie", "DOC GREEN", 2), "Su guía es Doc Green, un Hulk inteligente. Y su compañero de viaje, Devil Dinosaur: un tiranosaurio rojo.", "green", "tiranosaurio"),
        (e_dom(1, "redhulk_estatua", "SIN BARÓN", 4, sacude=True), "Al final, Rogers mata al Rey Rojo y se va. Las tribus se quedan con la tierra: sin barón y más peligrosa que nunca. Después de los Hulk rojos sobre dinosaurios de Doomsday, este dominio da qué pensar.", "rey", "doomsday")])
    B["norte"] += D(2, "FUTURE IMPERFECT", [("Dominio dos: Dystopia. El mundo donde Hulk ganó… y ese fue el problema.", "dystopia", "problema"),
        (e_dom(2, "hulk_ruge", "EL MAESTRO", 1, sacude=True), "Lo gobernaba el Maestro: un Hulk viejo que conservó la inteligencia de Banner pero perdió la conciencia. Construyó una ciudad donde los fuertes comen primero.", "maestro", "fuertes"),
        (e_dom(2, "cosa_pelea", "LA REBELIÓN", 3), "Contra él pelea un grupo rebelde liderado por Thunderbolt Ross… que aquí tiene el cuerpo de piedra de la Cosa.", "ross", "cosa"),
        (e_dom(2, "hulk_brazos", "LA ARMADURA DEL DESTRUCTOR", 2), "El plan del Maestro: encontrar la armadura del Destructor y usarla contra Doom. La consigue, cree que le quitó el trono… pero en realidad cae en una trampa.", "destructor", "trampa")])
    B["norte"] += D(3, "AGE OF APOCALYPSE", [("Dominio tres: el Dominio de Apocalipsis.", "apocalipsis"),
        (e_dom(3, "apocalipsis_pie", "LA ERA DE APOCALIPSIS", 1), "Aquí Charles Xavier murió antes de fundar a los X-Men, y Apocalipsis conquistó todo el continente. Sus antiguos Jinetes se arrodillan ante él… y él solo se arrodilla ante Doom.", "xavier", "jinetes"),
        (e_dom(3, "magneto_capa", "LOS X-MEN DE MAGNETO", 3), "Los X-Men de este mundo los lidera Magneto, y protegen a Cypher, un mutante capaz de leer cualquier idioma, hasta el genético.", "magneto", "cypher"),
        (e_dom(3, "apocalipsis_arma", "EL FINAL", 2, sacude=True), "Al final, un virus mata a Apocalipsis, y Jean Grey, como Fénix, cura a los sobrevivientes. Pero esa cura borra el gen mutante.", "virus", "fénix")])
    B["norte"] += D(4, "FOREVER YESTERDAY", [("Dominio cuatro: Egyptia. Un reino al estilo del antiguo Egipto.", "egyptia", "egipto"),
        (e_dom(4, "khonshu_lanza", "KHONSHU Y BAST", 1), "Lo gobiernan dos dioses vivos: Khonshu y Bast. Es uno de los pocos dominios donde no se adora a Doom… y Doom lo tolera mientras acepten que él manda.", "dioses", "tolera"),
        (e_dom(4, "khonshu_baston", "CABALLEROS LOBO", 3), "El orden lo mantienen los Caballeros de la Luna de Khonshu, que se convierten en hombres lobo. Y los mutantes esclavizados construyen los monumentos.", "lobo", "esclavizados"),
        (e_dom(4, "panther_lanza", "EL PROFETA", 2), "Egyptia cae antes que Battleworld: un rebelde llamado el Profeta, que resulta ser Maximus, se toma los dos reinos y marcha contra el castillo de Doom. Por aquí aparecen también Black Panther y Namor.", "profeta", "panther")])
    B["norte"] += D(5, "ARMOR WARS", [("Dominio cinco: Technopolis. La ciudad más avanzada de Battleworld.", "technopolis", "avanzada"),
        (e_dom(5, "iron_alas", "EL AIRE ES VENENO", 1), "Pero una plaga en el aire hace que respirar sea mortal. Todos, sin excepción, tienen que vivir dentro de una armadura.", "plaga", "armadura"),
        (e_dom(5, "iron_tony", "LOS HERMANOS STARK", 3), "El negocio de las armaduras lo controlan dos hermanos: Tony y Arno Stark. Y cuando asesinan a un héroe de los barrios pobres, James Rhodes empieza a investigar.", "hermanos", "rhodes"),
        (e_dom(5, "iron_pie", "EL CULPABLE", 2), "El culpable es Tony: mató para ocultar que fue su padre, Howard Stark, quien soltó la plaga. Al final, Kiri Oshiro infecta las armaduras de los dos hermanos y se convierte en la nueva baronesa.", "howard", "baronesa")])
    B["norte"] += D(6, "1872", [("Dominio seis: el Valle de Doom. El viejo oeste, congelado para siempre en mil ochocientos setenta y dos.", "oeste", "setenta"),
        (e_dom(6, "cap_avengers", "EL SHERIFF ROGERS", 1), "En el pueblo de Timely, el sheriff es Steve Rogers. El alcalde es Wilson Fisk, y el gobernador, Roxxon, represó el río mientras el pueblo de abajo se muere de sed.", "timely", "río"),
        (e_dom(6, "iron_tony", "TONY, EL BORRACHO", 3), "Tony Stark es el borracho del pueblo, y Red Wolf, un guerrero cheyenne, intentó volar la represa.", "borracho", "represa"),
        (e_dom(6, "sam_pie", "LA ESTRELLA DEL SHERIFF", 2), "El final es duro: Rogers es asesinado, Bruce Banner muere destruyendo la represa, y Red Wolf se pone la estrella de sheriff.", "asesinado", "sheriff")])
    B["norte"] += D(7, "SPIDER-ISLAND", [("Dominio siete: Spider-Island.", "spider"),
        (e_dom(7, "spidey_salta", "TODOS SON ARAÑAS"), "Un Manhattan donde todos recibieron poderes de araña. Y después, la Reina Araña los convirtió en monstruos araña bajo su control.", "araña", "reina"),
        (e_dom(7, "venom_ruge", "AGENTE VENOM", 3), "La última resistencia la lidera Flash Thompson, el Agente Venom: su simbionte lo hace inmune. Su plan es loco: convertir a los Vengadores en vampiros y hombres lobo, porque así no pueden ser arañas.", "venom", "vampiros"),
        (e_dom(7, "spidey_pose", "BARÓN PETER PARKER", 2), "Flash muere salvando a Peter, la Reina cae, y Peter Parker se convierte en barón de una ciudad de monstruos que recuperaron su libertad.", "flash", "barón")])
    B["norte"] += D(8, "RENEW YOUR VOWS", [("Dominio ocho: la Regencia.", "regencia"),
        (e_dom(8, "spidey_sentado", "EL REGENTE"), "Aquí el Regente mató a los Vengadores, a los X-Men y a casi todos los que tenían poderes, y se quedó con sus habilidades.", "regente", "habilidades"),
        (e_dom(8, "spidey_agacha", "LA FAMILIA PARKER", 2), "Peter Parker colgó el traje para proteger a Mary Jane y a su hija Annie, que tiene poderes. Hasta que los cazadores del Regente vienen por ella. La familia pelea unida… y el Regente cae.", "annie", "unida")])
    B["norte"] += D(9, "1602", [("Dominio nueve: la Inglaterra del Rey James. Un mil seiscientos dos eterno.", "inglaterra", "eterno"),
        (e_dom(9, "xavier_silla", "LOS BRUJOS", 1), "Aquí a los mutantes los llaman brujos, y los héroes hablan en verso. El rey James caza la magia… hasta que descubre que él mismo es uno de ellos.", "brujos", "james"),
        (e_dom(9, "wanda_libro", "LA CAZADORA ANGELA", 3), "La historia sigue a Angela, una cazadora de brujos que termina persiguiendo a los que le vendieron el alma a la Encantadora. Al final, James cae y gobierna Carlos Javier.", "angela", "javier")])
    B["norte"] += D(10, "WEIRDWORLD", [("Dominio diez: Weirdworld. Una isla flotante hecha con los restos de reinos mágicos perdidos.", "weirdworld", "flotante"),
        (e_dom(10, "wanda_manos", "MORGAN LE FAY", 2), "La gobierna la hechicera Morgan le Fay, y está llena de dragones, guerreros de cristal y simios submarinos.", "morgan", "dragones"),
        (e_dom(10, "thor_armas", "ARKON, EL BÁRBARO", 1), "Su protagonista es Arkon, un bárbaro que busca su hogar con un mapa que él mismo dibujó. Y un dato: Weirdworld sobrevive a Battleworld. Cuando todo se reconstruye, aparece en el Triángulo de las Bermudas.", "arkon", "bermudas")])
    B["centro"] = [L(e_capitulo(5, "EL CENTRO: DOMINIOS 11 AL 20", AZ, "azul"), "Capítulo cinco. El centro del mundo. Dominios del once al veinte.", "centro", "veinte")]
    B["centro"] += D(11, "MASTER OF KUNG FU", [("Dominio once: K'un-L'un. El reino de las artes marciales.", "kun", "marciales"),
        (e_tarjeta("LA REGLA DE K'UN-L'UN", "LAS 13 CÁMARAS", "shangchi_baston", ROJ, "rojo"), "Su ley es única: cada trece años, los maestros de las escuelas pelean a través de las Trece Cámaras, y el ganador se convierte en emperador.", "trece", "emperador"),
        (e_dom(11, "shangchi_anillos", "SHANG-CHI EN EL EXILIO", 1), "Shang-Chi está exiliado, borracho y buscado por matar a un maestro rival. Y entrena a un grupo de marginados que ninguna escuela quiso.", "exiliado", "marginados"),
        (e_dom(11, "shangchi_baston", "EMPERADOR SHANG-CHI", 3), "Al final, Shang-Chi derrota a su padre, Zheng Zu, en las Cámaras y se convierte en emperador.", "padre", "emperador")])
    B["centro"] += D(12, "SQUADRON SINISTER", [("Dominio doce: Utopolis. Una ciudad dorada… con reglas de hierro.", "utopolis", "hierro"),
        (e_dom(12, "hyperion_pie", "BARÓN HYPERION", 1), "La gobierna el Escuadrón Siniestro, con el barón Hyperion a la cabeza: una versión de la Liga de la Justicia convertida en conquistadores.", "hyperion", "conquistadores"),
        (e_tarjeta("LEYES DE UTOPOLIS", "TRIBUTO MENSUAL\nY MOSTRAR DEBILIDAD = MUERTE", "hyperion_pie", ORO_, "doom"), "Las tierras anexadas pagan un tributo pesado cada mes, y mostrar debilidad se castiga con la muerte.", "tributo", "debilidad"),
        (e_dom(12, None, "LA TRAICIÓN DE NIGHTHAWK", 3), "Pero Nighthawk, el único sin poderes, pone a sus compañeros unos contra otros y termina matando a Hyperion. Doom lo castiga desterrándolo más allá del Escudo, con los Ultron.", "nighthawk", "ultron")])
    B["centro"] += D(13, "SIN SERIE PROPIA", [("Dominio trece: Nuevo Marte. Uno de los grandes misterios: nunca tuvo serie propia y nadie sabe quién lo gobierna.", "marte", "misterio"),
        (e_dom(13, "guardianes_vol3", "EL FUTURO DE LOS GUARDIANES", 2), "Lo único que se sabe es su origen: el futuro lejano de los Guardianes de la Galaxia originales, donde la humanidad colonizó el sistema solar.", "guardianes", "solar")])
    B["centro"] += D(14, "THORS", [("Dominio catorce: Doomgard. El cuartel de los Thor Corps.", "doomgard", "cuartel"),
        (e_dom(14, "thor_rayos", "LOS MARTILLOS CAEN DEL CIELO", 1), "Aquí los martillos caen del cielo, y el que logra levantar uno se convierte en policía. Hay Thor de todas las formas: ranas, caballos, Groots y hasta X-Men.", "martillos", "ranas"),
        (e_dom(14, "steve_mjolnir", "EL CASO JANE FOSTER", 3), "La historia de los Thor es un caso policial: alguien está asesinando mujeres en distintos dominios… y todas son Jane Foster.", "asesinando", "foster"),
        (e_dom(14, "thor_grito", "LA VERDAD", 2, sacude=True), "La investigación lleva a uno de los suyos, y a una mentira sobre su propio dios. Al final, los Thor se vuelven contra Doom.", "mentira", "doom")])
    B["centro"] += D(15, "AVALON", [("Dominio quince: Higher Avalon. Una tierra de castillos y caballeros.", "avalon", "caballeros"),
        (e_dom(15, "britania_espada", "LOS BRADDOCK", 1), "Es el hogar de la familia Braddock. Su barón era Jamie Braddock.", "braddock", "jamie"),
        (e_dom(15, "sinister_capa", "LA ACUSACIÓN", 3), "Mister Sinister lo acusa de herejía contra Doom. En realidad el que conspiraba era su hermano Brian, pero Jamie carga con la culpa.", "herejía", "culpa"),
        (e_dom(15, "britania_pie", "BARÓN BRIAN", 2), "Jamie es desterrado más allá del Escudo y muere en las Tierras Muertas. Brian, el Capitán Britania, hereda el título… y la culpa. Así funciona la justicia de Doom: en público y sin apelación.", "desterrado", "justicia")])
    B["centro"] += D(16, "SPIDER-VERSE", [("Dominio dieciséis: Arachnia.", "arachnia"),
        (e_dom(16, "craneo_pie", "ALCALDE OSBORN", 1), "Un Nueva York que perdió a Gwen Stacy, después perdió a Spider-Man, y ahora lo gobierna Norman Osborn como alcalde.", "gwen", "osborn"),
        (e_dom(16, "gwen_salta", "LAS ARAÑAS DESPIERTAN", 3), "Un grupo de arañas despierta aquí sin recordar cómo llegó: una Gwen Stacy con poderes, Spider-Ham, Spider-Man Noir y otros.", "despierta", "noir"),
        (e_dom(16, "miles_pie", "EQUIPO ARAÑA", 2), "Sienten que ya pelearon juntos antes, aunque no se recuerdan. Al final forman un equipo y sacan a Osborn del poder.", "juntos", "osborn")])
    B["centro"] += D(17, "LITTLE MARVEL", [("Dominio diecisiete: Marville. El más ridículo de todos.", "marville", "ridículo"),
        (e_dom(17, "antman_salta", "VENGADORES DE OCHO AÑOS"), "Vengadores y X-Men de unos ocho años, viviendo en la misma calle. Llegan unos gemelos nuevos, los dos equipos quieren reclutarlos, y empieza una guerra absurda y destructiva. ¿El final? Nadie muere y nadie aprende nada.", "gemelos", "nada")])
    B["centro"] += D(18, "SHERIFF STRANGE", [("Dominio dieciocho: la Isla de Agamotto.", "agamotto"),
        (e_dom(18, "strange_pie", "EL SANTUARIO SECRETO", 1), "El refugio del Sheriff Strange, la mano derecha de Doom. Pero Strange esconde un secreto: en esta isla guarda los recuerdos de la Tierra seiscientos dieciséis.", "strange", "recuerdos"),
        (e_dom(18, "reed_pie", "LOS SOBREVIVIENTES", 3), "Cuando aparecen los sobrevivientes del viejo universo, Reed Richards y los demás, Strange tiene que escoger entre Doom y sus amigos.", "sobrevivientes", "escoger"),
        (e_dom(18, "strange_escudo", "EL PRECIO", 2, sacude=True), "Escoge a sus amigos: los dispersa por todo el mapa para salvarlos. Y Doom lo mata.", "dispersa", "mata")])
    B["centro"] += D(19, "LA CAPITAL", [("Dominio diecinueve: Doomstadt. La capital.", "doomstadt", "capital"),
        (e_dom(19, "doom_emperador", "EL TRONO DE YGGDRASIL", 1), "Aquí Doom tiene su corte sobre el Árbol del Mundo, con Sue como esposa y Franklin y Valeria como hijos.", "árbol", "valeria"),
        (e_dom(19, "antorcha_vuela", "JOHNNY STORM ES EL SOL", 3), "¿Y Johnny Storm? En Battleworld, la Antorcha Humana cuelga en el cielo. Es el sol.", "johnny", "sol"),
        (e_foto(52, fig="doom_magia", chip_txt="EL KILLISEUM Y LOS RUNAWAYS", mov=2), "En Doomstadt está el Killiseum, una arena de combate, y una escuela de élite de donde salen los Runaways… los peores alumnos.", "killiseum", "runaways"),
        (e_dom(19, "molecula_pie", "EL SECRETO DEL JARDÍN", 4), "Y el secreto mejor guardado: el Hombre Molécula, escondido bajo una estatua en los jardines del castillo. Él es la verdadera fuente del poder de Doom.", "molécula", "fuente"),
        (e_tarjeta("DATO", "EL GUANTELETE\nSOLO FUNCIONA AQUÍ", "thanos_mano", ORO_, "doom"), "Y un dato de los cómics: dentro de este dominio, el Guantelete del Infinito sí funciona.", "guantelete", "funciona")])
    B["centro"] += D(20, "ULTIMATE END", [("Dominio veinte: el Reino de Manhattan.", "manhattan"),
        (e_dom(20, "iron_tony", "DOS MANHATTAN EN UNO", 1), "Aquí el Manhattan clásico y el Manhattan Ultimate se fundieron en uno solo. Por eso hay dos Tony Stark, dos Spider-Man y dos de casi todo.", "fundieron", "dos"),
        (e_dom(20, "blackbolt_pie", "LA CIUDAD INHUMANA", 3), "Arriba flota Nueva Attilan, la capital Inhumana, y abajo está la Metrópolis de los Monstruos. Primero gobernaba Medusa; después, Black Bolt.", "attilan", "bolt"),
        (e_dom(20, "miles_venom", "MILES MORALES", 2), "Y de aquí sale Miles Morales, que al final se queda con un hogar en el universo reconstruido.", "miles", "hogar")])
    B["mitad"] = [
        L(e_narrador(), "Ey, espera. Antes de seguir con el sur del mapa: si llegaste hasta aquí, suscríbete al canal. De verdad nos ayuda muchísimo a seguir haciendo videos así.", "suscríbete", "ayuda"),
        L(e_suscribete(), "Y activa la campanita, porque se vienen muchas cosas interesantes: Secret Wars, más figuras y más análisis como este. Ahora sí, vamos al sur.", "campanita", "interesantes"),
    ]
    B["sur"] = [L(e_capitulo(6, "EL SUR: DOMINIOS 21 AL 37", ROJ, "rojo"), "Capítulo seis. El sur. Dominios del veintiuno al treinta y siete.", "sur", "treinta")]
    B["sur"] += D(21, "KORVAC SAGA", [("Dominio veintiuno: la Ciudad. En realidad son cuatro dominios pequeños, cada uno con su gobierno.", "ciudad", "cuatro"),
        (e_dom(21, None, "HOLY WOOD · FOREST HILLS · YINSEN · MONDO", 1), "Holy Wood y Forest Hills los manejan Wonder Man y Michael Korvac. Yinsen City es una utopía fundada por Ho Yinsen, el hombre que sobrevivió en lugar de Tony Stark. Y Mondo City es un estado policial.", "korvac", "policial"),
        (e_dom(21, "guardianes_grupo", "LOCURA", 3), "Los ciudadanos empiezan a enloquecer al ver la verdad del universo, y llegan a investigar los Guardianes del año tres mil. Al final, Doom manda a los Thor a destruir Holy Wood y Forest Hills.", "enloquecer", "destruir")])
    B["sur"] += D(22, "CIVIL WAR", [("Dominio veintidós: la Zona de Guerra.", "guerra"),
        (e_dom(22, "iron_pie", "EL HIERRO", 1, sacude=True), "Aquí la Guerra Civil de los superhéroes nunca terminó. El país se partió en dos: el Hierro, del presidente Tony Stark, y el Azul, del general Steve Rogers.", "hierro", "azul"),
        (e_dom(22, "cap_infinity", "EL AZUL", 3), "Un último intento de paz termina en un asesinato, y los dos bandos preparan un arma final.", "paz", "arma"),
        (e_dom(22, "shehulk_punos", "LOS SKRULLS", 2), "Pero detrás de todo estaban los Skrulls. Stark y Rogers mueren deteniéndolos, y las dos mitades quedan en manos de She-Hulk y Peter Parker.", "skrulls", "parker")])
    B["sur"] += D(23, "HOWARD THE HUMAN", [("Dominio veintitrés: New Quack City. Una ciudad de cine negro donde todos son animales que hablan… menos uno.", "quack", "animales"),
        (e_dom(23, None, "HOWARD, EL HUMANO"), "Howard, el único humano del lugar, es un detective privado acusado de asesinato, y tiene una sola noche para limpiar su nombre. Sobrevive… pero sigue igual de pobre.", "detective", "pobre")])
    B["sur"] += D(24, "WHERE MONSTERS DWELL", [("Dominio veinticuatro: el Lejano Oriente.", "oriente"),
        (e_dom(24, None, "EL ÁGUILA FANTASMA", 1), "Una selva llena de dinosaurios. Aquí se estrella Karl Kaufmann, un piloto egoísta llamado el Águila Fantasma, con una pasajera rica, Clementine.", "piloto", "clementine"),
        (e_dom(24, None, "LAS GUERRERAS", 3), "Él cree que es el héroe de la aventura. Ella resulta mucho más capaz. Ella termina feliz con una tribu de guerreras; él, no tanto.", "héroe", "guerreras")])
    B["sur"] += D(25, "VALLEY OF FLAME", [("Dominio veinticinco: el Valle de las Llamas. Volcánico y salvaje.", "llamas", "volcánico"),
        (e_dom(25, "redhulk_estatua", "DEVIL DINOSAUR", 2), "Aquí viven Moon Boy y Devil Dinosaur, el tiranosaurio rojo. Muchos fans conectan este valle con los dinosaurios rojos de Doomsday.", "devil", "rojos")])
    B["sur"] += D(26, "HAIL HYDRA", [("Dominio veintiséis: el Imperio Hydra.", "hydra"),
        (e_dom(26, "craneo_pie", "HYDRA YA NO SE ESCONDE", 1), "Un Nueva York donde Hydra ganó tan completamente que ya ni se esconde. Lo gobierna la Confederación Unida de Hydra.", "ganó", "confederación"),
        (e_dom(26, "cap_endgame_pie", "NOMAD", 3), "El protagonista es Ian Rogers, hijo de Arnim Zola y criado por Steve Rogers, que se hace llamar Nomad. Podría buscar el camino a casa, pero se queda a pelear junto a la resistencia.", "nomad", "resistencia")])
    B["sur"] += D(27, "SECRET WARS 2099", [("Dominio veintisiete: dos mil noventa y nueve.", "noventa"),
        (e_dom(27, "miles_venom", "ALCHEMAX MANDA", 1), "El futuro corporativo: la empresa Alchemax controla el gobierno, la policía y hasta a los superhéroes. El jefe es Miguel Stone.", "alchemax", "stone"),
        (e_dom(27, "cap_ultron", "VENGADORES EMPLEADOS", 3), "Los Vengadores de dos mil noventa y nueve son empleados, con un Capitán América dos mil noventa y nueve y un Hércules borracho. Y cuando llegan los Defensores sin licencia, la empresa tiene que decidir si salvar vidas vale lo que cuesta.", "empleados", "cuesta")])
    B["sur"] += D(28, "CAROL CORPS", [("Dominio veintiocho: Hala Field. Una base aérea al estilo de los años cuarenta.", "hala", "cuarenta"),
        (e_dom(28, "capmarvel_pie", "ESCUADRÓN BANSHEE", 1), "Aquí la capitana Carol Danvers lidera el escuadrón Banshee, de mujeres piloto, bajo la baronesa Jacqueline Cochran.", "danvers", "cochran"),
        (e_tarjeta("LA HEREJÍA DE HALA", "¿QUÉ HAY MÁS ALLÁ\nDEL CIELO?", "capmarvel_pie", ORO_, "mistico"), "Su ley es extraña: nadie vuela por encima de cierta altura. La enseñanza oficial dice que arriba no hay nada… y preguntarlo es herejía. Al final, Carol y su escuadrón rompen el cielo para ver qué hay.", "herejía", "cielo")])
    B["sur"] += D(29, "HOUSE OF M", [("Dominio veintinueve: la Monarquía de M. Nació de un deseo de la Bruja Escarlata.", "monarquía", "bruja"),
        (e_dom(29, "magneto_capa", "EL REY ERIK MAGNUS", 1), "Lo gobierna Magneto como el rey Erik Magnus. Los mutantes son la clase dominante y los humanos quedan en segundo lugar.", "magneto", "humanos"),
        (e_dom(29, "namor_lanza", "LA TRAICIÓN", 3), "Su hijo Quicksilver, impaciente por el trono, se alía con Namor para derrocarlo. Magneto termina viviendo entre la gente que antes gobernaba… y recupera la corona entendiendo lo que cuesta.", "quicksilver", "corona")])
    B["sur"] += D(30, "YEARS OF FUTURE PAST", [("Dominio treinta: los Territorios Centinela.", "centinela"),
        (e_dom(30, "iron_ultron", "LOS ESTADOS DE DOOM", 1), "Días del Futuro Pasado, una generación después. El presidente Robert Kelly gobierna los Estados de Doom, y los mutantes viven en campos, marcados y esterilizados.", "kelly", "campos"),
        (e_dom(30, "wolverine_garras", "CHRISTINA PRYDE", 3), "La esperanza es Christina, hija de Kitty Pryde y Coloso, la única niña mutante nacida en años. Huye con un Wolverine viejo, y el final expone las mentiras del gobierno a un precio terrible.", "christina", "precio")])
    B["sur"] += D(31, "OLD MAN LOGAN", [("Dominio treinta y uno: las Tierras Baldías.", "baldías"),
        (e_dom(31, "wolverine_pie2", "OLD MAN LOGAN", 1), "El mundo de Old Man Logan, que aquí está criando a un bebé Hulk.", "logan", "bebé"),
        (e_dom(31, "ultron_plata", "LA CABEZA DE ULTRON", 3), "Un día cae del cielo una cabeza de Ultron, venida de otro dominio. Logan cruza la frontera y pasa por el Dominio de Apocalipsis, Technopolis y las Tierras Muertas.", "ultron", "cruza"),
        (e_dom(31, "wolverine_garras", "EL NUEVO WOLVERINE", 2), "Y al final despierta en el universo reconstruido, donde por años fue el Wolverine principal tras la muerte del original.", "despierta", "wolverine")])
    B["sur"] += D(32, "E IS FOR EXTINCTION", [("Dominio treinta y dos: Mutopia. Humanos y mutantes viven juntos, y ser mutante está de moda.", "mutopia", "moda"),
        (e_dom(32, "magneto_pie", "LA ESCUELA DE MAGNETO", 1), "Xavier está muerto, y Magneto dirige la vieja escuela con un equipo nuevo y más joven.", "magneto", "escuela"),
        (e_dom(32, "ciclope_pie", "LOS VETERANOS", 3), "Cíclope, Emma Frost y Wolverine, la generación anterior y fuera de forma, sospechan que algo crece dentro del instituto. Hacen una última misión, y la convivencia sobrevive.", "cíclope", "misión")])
    B["sur"] += D(33, "X-MEN 92", [("Dominio treinta y tres: Westchester. ¿Te acuerdas de la caricatura de los X-Men de los noventa? Este es su dominio.", "noventa", "caricatura"),
        (e_dom(33, "ciclope_rayo", "LOS X-MEN DE LOS 90", 1), "Aquí viven Cíclope, Jean Grey y Wolverine como en la serie animada, con el Blackbird, láser tag y peleas contra Centinelas en un centro comercial.", "blackbird", "centinelas"),
        (e_dom(33, "gambit_carta", "CASSANDRA NOVA", 3), "El barón Robert Kelly los invita a un instituto que promete reformar a mutantes malvados. Pero su directora es Cassandra Nova. Escapan… y el éxito fue tan grande que después hubo serie propia.", "cassandra", "serie")])
    B["sur"] += D(34, "M.O.D.O.K. ASSASSIN", [("Dominio treinta y cuatro: Killville. No quedan héroes, el crimen es la industria principal y la gente no sale de su casa.", "killville", "crimen"),
        (e_dom(34, "deadpool_katanas", "MODOK SE ENAMORA", 1), "El barón es Mordo, y su mejor asesino es MODOK. Hasta que MODOK se enamora de Angela, una de las Thor.", "modok", "angela"),
        (e_dom(34, "deadpool_salta", "BARÓN MODOK", 3), "Por ella pelea contra toda la ciudad, mata a Mordo y se queda como barón. Del romance, mejor no hablamos.", "mordo", "barón")])
    B["sur"] += D(35, "A-FORCE", [("Dominio treinta y cinco: Arcadia. Uno de los pocos dominios que funcionan bien.", "arcadia", "bien"),
        (e_dom(35, "shehulk_pie", "BARONESA SHE-HULK", 1), "Lo gobierna She-Hulk, Jennifer Walters, con A-Force: Medusa, Dazzler, Nico Minoru y la Capitana Marvel.", "walters", "force"),
        (e_dom(35, "shehulk_punos", "LA LEY ES LA LEY", 3), "Pero aquí se ve lo cruel que es la ley de Doom: América Chavez lanza a un tiburón prehistórico al otro lado de la frontera… y los Thor la condenan a cadena perpetua en el Escudo.", "chavez", "escudo"),
        (e_dom(35, "gwen_agacha", "SINGULARITY", 2), "Después cae del cielo Singularity, una niña cósmica que se une a Nico, y que al final lleva al equipo al universo principal.", "singularity", "universo")])
    B["sur"] += D(36, "BAR SINISTER", [("Dominio treinta y seis: Bar Sinister. El reino más perturbador.", "sinister"),
        (e_dom(36, "sinister_capa", "UN REINO DE CLONES", 1), "Lo gobierna Mister Sinister, y todos sus habitantes son sus clones y sus experimentos. Cada uno cree que es el original.", "clones", "original"),
        (e_dom(36, "sinister_puno", "EL DUELO", 3), "Él fue quien acusó a Jamie Braddock, y perdió el duelo… pero pareció disfrutarlo. Doom tolera a Sinister, un barón abiertamente cínico en una corte basada en la fe.", "duelo", "cínico")])
    B["sur"] += D(37, "INFERNO", [("Dominio treinta y siete: Limbo. Los demonios se tomaron Manhattan, encerrada en un campo de fuerza.", "limbo", "demonios"),
        (e_dom(37, None, "LA REINA DARKCHYLDE", 1, boom=True), "Su reina es Darkchylde, antes Illyana Rasputin, la hermanita de Coloso. Cada año, el barón Scott Summers deja que Coloso intente rescatarla… y siempre sale mal.", "illyana", "coloso"),
        (e_foto(56, chip_txt="LA REINA DUENDE", mov=3), "Esta vez se alía con Madelyne Pryor, la Reina Duende. Coloso llega hasta su hermana, pero el precio es altísimo, y Madelyne se queda como baronesa.", "madelyne", "baronesa")])
    B["escudo"] = [
        L(e_capitulo(7, "EL ESCUDO", PLATA, "mistico"), "Capítulo siete. El Escudo.", "escudo"),
        L(e_vuelo(41, "LA MURALLA DEL FIN DEL MUNDO"), "Al sur de todo, atravesando el planeta de lado a lado, hay una muralla gigantesca: el Escudo. Su trabajo es uno solo: que lo que hay detrás nunca cruce.", "muralla", "cruce"),
        L(e_foto(41, chip_txt="LA GUARNICIÓN DE LOS CONDENADOS", mov=1), "Su comandante es Abigail Brand, y la guarnición son exiliados y criminales. Entre ellos, Kate Bishop y Leah de Hel.", "brand", "bishop"),
        L(e_tarjeta("LEY DEL ESCUDO", "DAÑARLO, AUNQUE SEA\nSIN QUERER = EXILIO", "cap_ultron", PLATA, "mistico"), "Y la ley es tan dura que dañar el Escudo, aunque sea por accidente, se castiga con el exilio al otro lado.", "dañar", "exilio"),
        L(e_foto(41, chip_txt="SABEN QUE VA A CAER", mov=3, sacude=True), "Los defensores saben que la muralla va a caer en cuestión de semanas… y siguen trabajando igual.", "caer", "semanas"),
        L(e_ff("cosa_pelea", "EL SECRETO DEL ESCUDO", 41, 2), "Y aquí viene el secreto más loco de Battleworld: el Escudo no es solo una muralla. Es Ben Grimm, la Cosa, convertido en una pared gigante que aceptó sostenerlo todo.", "grimm", "pared"),
        L(e_ff("thanos_pie", "THANOS, EL PRISIONERO", 41, 3, sacude=True), "Y Thanos, que estaba prisionero, le cuenta la verdad sobre Doom. Ben se pone de pie, la muralla se derrumba, y todos los horrores cruzan. La Cosa va directo por el Dios Emperador.", "thanos", "emperador"),
        L(e_pregunta("¿Y QUÉ HAY\nDETRÁS?", "zombi_hulk", "doom", VER), "¿Y qué era lo que había detrás? Tres dominios que ni Doom quiso gobernar.", "detrás", "gobernar"),
    ]
    B["prohibidos"] = [
        L(e_capitulo(8, "LOS 3 DOMINIOS PROHIBIDOS", VER, "doom"), "Capítulo ocho. Los tres dominios prohibidos.", "prohibidos"),
        L(e_espacio("FUERA DE LA LEY DE DOOM", 40, -45, giro=60, R0=P(420, 380), R1=P(520, 470), kh=False), "Detrás del Escudo quedan tres dominios separados del resto, porque cada uno guardaba una amenaza capaz de destruir a todos los demás.", "separados", "destruir"),
    ]
    B["prohibidos"] += D(38, "MARVEL ZOMBIES", [("Dominio treinta y ocho: las Tierras Muertas.", "muertas"),
        (e_dom(38, "zombis_grupo", "LA PRISIÓN DE DOOM", 1), "Doom no las gobierna: las usa como prisión. El que rompe la ley es lanzado al otro lado del muro.", "prisión", "muro"),
        (e_dom(38, "zombi_hulk", "ZOMBIS QUE PIENSAN", 3, sacude=True), "Aquí viven versiones zombis de casi todos los héroes. Hambrientos… pero pensantes. Y su existencia hace que el reinado de Doom parezca razonable en comparación.", "zombis", "razonable"),
        (e_dom(38, "zombi_wanda", "ELSA BLOODSTONE", 2), "En su historia, la cazadora de monstruos Elsa Bloodstone cruza este infierno protegiendo a un niño que no recuerda nada.", "bloodstone", "niño"),
        (e_dom(38, "panther_garras", "EL REY DE LOS MUERTOS", 4, sacude=True), "Y al final, Black Panther, con un Guantelete del Infinito, levanta a los muertos como ejército y marcha con Namor contra el castillo de Doom. La prisión se convierte en rebelión.", "panther", "rebelión")])
    B["prohibidos"] += D(39, "AGE OF ULTRON", [("Dominio treinta y nueve: Perfección.", "perfección"),
        (e_dom(39, "ultron_pie", "LORD ULTRON", 1), "Ultron ganó en su mundo y lo llamó Perfección. Solo hay máquinas y Centinelas Ultron. No queda un solo humano libre.", "ultron", "máquinas"),
        (e_dom(39, "ultron_plata", "SALVACIÓN", 3), "Salvo en un refugio escondido llamado Salvación, protegido por la Visión, Wonder Man y la Antorcha Humana original.", "salvación", "visión"),
        (e_dom(39, "zombi_iron", "MÁQUINAS CONTRA ZOMBIS", 2, sacude=True), "Perfección pelea una guerra eterna contra las Tierras Muertas. Hank Pym cae justo en medio… y al final Ultron y los zombis empiezan a fusionarse.", "guerra", "fusionarse")])
    B["prohibidos"] += D(40, "INFINITY GAUNTLET", [("Dominio cuarenta: Nuevo Xandar.", "xandar"),
        (e_dom(40, None, "LA OLA DE ANIQUILACIÓN", 1), "Un mundo arrasado por la Ola de Aniquilación, un enjambre de insectos que derrotó a los Nova Corps.", "insectos", "nova"),
        (e_dom(40, "thanos_mano", "UNA FAMILIA Y UNA GEMA", 3), "Aquí sobrevive una familia: la de Anwen Bakian. Su madre vuelve del espacio con una Gema del Infinito, y Thanos aparece ofreciendo ayuda.", "anwen", "thanos"),
        (e_dom(40, "thanos_espada", "THANOS PIERDE", 2, sacude=True), "Thanos completa el Guantelete… y aun así lo derrota una familia común. Anwen se convierte en Nova.", "guantelete", "nova")])
    B["caida"] = [
        L(e_capitulo(9, "CÓMO CAE BATTLEWORLD", ORO_, "doom"), "Capítulo nueve. Cómo cae Battleworld.", "cae"),
        L(e_dos("reed_pelea", "doom_brazos", "REED CONTRA DOOM", "doom", vs=True), "Unos pocos sobrevivientes del viejo multiverso llegan a Battleworld recordando la verdad. Entre ellos, Reed Richards.", "sobrevivientes", "reed"),
        L(e_grupo(["panther_lanza", "namor_lanza", "cosa_pelea", "thor_rayos"], "TODOS CONTRA DOOM", "doom", VER), "Y todo explota al mismo tiempo: los muertos de Black Panther y Namor, la Cosa que se levanta, los Thor que se rebelan y el ejército del Profeta.", "muertos", "rebelan"),
        L(e_ff("reed_brazo", "LA PREGUNTA DE REED", 19, 2), "En el Castillo Doom, Reed obliga a Doom a admitir lo que más le duele: que Reed lo habría hecho mejor.", "admitir", "mejor"),
        L(e_ff("molecula_pie", "EL PODER CAMBIA DE MANOS", 19, 3), "En ese momento, el Hombre Molécula le pasa el poder de los Beyonders a Reed. Y sin ese poder, Doom ya no puede mantener unido Battleworld.", "molécula", "unido"),
        L(e_espacio("EL OCTAVO COSMOS", 0, 14, giro=120, R0=P(470, 420), R1=P(150, 140)), "Battleworld se derrumba, y Reed reconstruye el multiverso: el Octavo Cosmos. Así empieza una nueva era de Marvel.", "derrumba", "cosmos"),
        L(e_ff("doom_blanco", "¿Y DOOM?", 19, 1), "¿Y Doom? Sobrevive. Sin poder, sin trono… pero con la cara curada. Y eso, en los cómics, lo cambia todo.", "sobrevive", "cara"),
    ]
    B["primero"] = [
        L(e_capitulo(10, "EL PRIMER BATTLEWORLD (1984)", ORO_, "mistico"), "Capítulo diez. Pero este no es el primer Battleworld.", "primer"),
        L(e_foto(54, chip_txt="SECRET WARS · 1984", mov=2), "En mil novecientos ochenta y cuatro, en las primeras Secret Wars, un ser llamado el Beyonder crea un planeta en una galaxia lejana y lo llena de armas.", "beyonder", "armas"),
        L(e_grupo(["spidey_amazing", "cap_avengers", "doom_mcu", "ultron_pie"], "HÉROES CONTRA VILLANOS", "mistico", ORO_), "Secuestra a héroes y villanos de la Tierra y los obliga a pelear allí. Ese fue el primer Battleworld.", "héroes", "pelear"),
        L(e_tarjeta("DATO CURIOSO", "EL NOMBRE LO ESCOGIÓ\nUNA JUGUETERA", "iron_alas", ORO_, "mistico"), "Dato curioso: el nombre Secret Wars salió de un estudio de Mattel, la empresa de juguetes. A los niños les gustaban las palabras «guerras» y «secreto». Y por eso las armaduras de Doom y de Iron Man se volvieron más tecnológicas: para vender figuras.", "mattel", "figuras"),
        L(e_ff("venom_lengua", "EL TRAJE NEGRO", 54, 1), "Y de ese primer Battleworld salió algo enorme: el traje negro de Spider-Man, el simbionte que años después se convertiría en Venom.", "simbionte", "venom"),
        L(e_ff("doom_blanco", "DOOM YA LO HABÍA HECHO", 54, 3), "Y Doom… ya había robado el poder del Beyonder una vez. En mil novecientos ochenta y cuatro lo perdió porque no pudo dejar de dudar de sí mismo. En dos mil quince lo volvió a robar, y esta vez lo mantuvo ocho años.", "robado", "dudar"),
    ]
    B["mcu"] = [
        L(e_capitulo(11, "BATTLEWORLD EN EL CINE", ROJ, "rojo"), "Capítulo once. Battleworld en el cine.", "cine"),
        L(e_ff("doom_mcu", "AVENGERS: DOOMSDAY", 51, 1), "Al final de Avengers: Doomsday, las últimas Tierras chocan y Doom crea su propio Battleworld.", "doomsday", "battleworld"),
        L(e_ff("redhulk_salta", "HULKS ROJOS Y DINOSAURIOS", 25, 2), "Ya vimos pistas: los Hulk rojos sobre dinosaurios, que recuerdan a Greenland y al Valle de las Llamas.", "dinosaurios", "greenland"),
        L(e_cifra(17, "DE DICIEMBRE DE 2027", "doom_emperador", "doom", VER, "AVENGERS: SECRET WARS"), "Y Avengers: Secret Wars llega el diecisiete de diciembre de dos mil veintisiete. Ahí vamos a ver cuántos de estos cuarenta y un dominios llegan al cine.", "diecisiete", "dominios"),
        L(e_pregunta("¿CUÁLES\nVEREMOS?", "thor_rayos", "doom", VER), "Lo más probable es que la película no visite más de cinco o seis. ¿Cuáles crees que van a aparecer?", "cinco", "aparecer"),
    ]
    B["top5"] = [
        L(e_impacto("TOP 5\nMÁS PELIGROSOS", ROJ, "rojo", fig="zombi_iron"), "Y antes de irnos: los cinco dominios más peligrosos de Battleworld.", "cinco", "peligrosos"),
        L(e_dom(34, "deadpool_salta", "#5 · KILLVILLE", 2), "Número cinco: Killville. Donde matar es la forma de ganarse la vida.", "cinco", "killville"),
        L(e_dom(37, None, "#4 · LIMBO", 2), "Número cuatro: Limbo. Demonios por todas partes.", "cuatro", "limbo"),
        L(e_dom(36, "sinister_puno", "#3 · BAR SINISTER", 2), "Número tres: Bar Sinister. Un reino entero de clones de un científico loco.", "tres", "sinister"),
        L(e_dom(39, "ultron_plata", "#2 · PERFECTION", 2), "Número dos: Perfección. Ultron y un ejército infinito de máquinas.", "dos", "perfección"),
        L(e_dom(38, "zombi_cap", "#1 · DEADLANDS", 2, sacude=True), "Y número uno: las Tierras Muertas. Si el Escudo cae, ellos son los primeros en cruzar.", "uno", "muertas"),
    ]
    B["cierre"] = [
        L(e_espacio("BATTLEWORLD", 20, 10, giro=40, R0=P(420, 380), R1=P(300, 280)), "Ese es Battleworld: cuarenta y un pedazos de universos muertos, un dios con máscara y una muralla que no aguantará para siempre.", "muertos", "muralla"),
        L(e_grupo(["doom_emperador", "thanos_pie", "ultron_pie", "apocalipsis_pie"], "COMICS-STORE.COM.CO", "doom", ORO_), "Si quieres alguna de las figuras de este video, Doom, Thanos, Ultron, Apocalipsis o cualquiera de los barones, las encuentras en Comics Store: comics store punto com punto co.", "figuras", "comics"),
        L(e_cta_x(), "Y ahora sí: escribe en los comentarios en qué dominio vivirías. Suscríbete, y nos vemos en Secret Wars.", "dominio", "secret"),
    ]
    return B

ORDEN = ("intro", "que", "leyes", "emperador", "norte", "centro", "mitad", "sur", "escudo", "prohibidos", "caida", "primero", "mcu", "top5", "cierre")
PARTES = {"1": ("intro", "que", "leyes"), "2": ("emperador", "norte"), "3": ("centro", "mitad"), "4": ("sur",), "5": ("escudo", "prohibidos", "caida"), "6": ("primero", "mcu", "top5", "cierre")}

FOTO_AMB = {1: "viento+tension", 2: "viento", 3: "tormenta", 4: "viento+fuego", 5: "maquina", 6: "viento", 9: "fuego+noche", 10: "magia", 11: "viento+campanas",
            12: "magia+campanas", 13: "viento", 14: "trueno", 15: "campanas", 18: "magia+cosmos", 19: "magia+campanas", 22: "multitud", 24: "viento",
            25: "fuego", 26: "maquina", 27: "maquina+lluvia", 28: "viento", 29: "magia", 30: "maquina", 31: "viento", 32: "magia", 33: "viento",
            34: "multitud", 35: "magia", 36: "tension+noche", 37: "infierno", 38: "tension+viento", 39: "maquina+tension", 40: "espacio", 41: "tormenta+trueno",
            50: "espacio", 51: "espacio", 53: "magia+cosmos", 54: "espacio+explosion"}
FOTO_CLIMA = {3: "tormenta", 41: "tormenta", 25: "fuego", 37: "fuego"}
CLAVE_AMB = [("doom", "magia+tension"), ("thor", "trueno"), ("zombi", "tension"), ("ultron", "maquina")]

def preparar(esc):
    for fn, txt, _ in esc:
        low = txt.lower(); a = getattr(fn, "amb", None)
        if a: continue
        if getattr(fn, "foto", None): a = FOTO_AMB.get(fn.foto); fn.clima = FOTO_CLIMA.get(fn.foto)
        else:
            a = next((v for k, v in CLAVE_AMB if k in low), None)
            if not a: a = {"impacto": "magia+impacto", "capitulo": "espacio", "tarjeta": "magia", "cifra": "magia"}.get(fn.__name__)
        if a and fn.__name__ != "narrador": fn.amb = a
    return clima.envolver(esc)

def guion_yt():
    B = bloques(); solo = os.environ.get("SOLO"); p_ = os.environ.get("PARTE"); esc = []
    for k in (PARTES[p_] if p_ else [solo] if solo else ORDEN): esc += B[k]
    esc = preparar(esc)
    return esc, [i for i, e in enumerate(esc) if e[0].__name__ == "narrador" and i > 1]

# ---------------------------------------------------------------- cortos verticales
def _sin_narr(esc): return [e for e in esc if e[0].__name__ not in ("narrador",) and not e[1].startswith("Ey, espera")]
def _todo():
    B = bloques(); esc = []
    for k in ORDEN: esc += B[k]
    return esc
def _tr(esc, desde, hasta): return _sin_narr(_tramo(esc, desde, hasta))
CTA_YT = "Esto es solo una parte. El recorrido completo por los cuarenta y un dominios de Battleworld está en nuestro canal de YouTube. Comenta en qué dominio vivirías."
def guion_corto(v):
    B = bloques()
    def b(k, *idx): return _sin_narr([B[k][n] for n in idx])
    G_ = {
     "tt1": (L(e_impacto("LAS LEYES\nDE DOOM", VER, "doom", fig="doom_emperador"), "Si vivieras en Battleworld, estas son las leyes que no puedes romper.", "leyes"),
             b("leyes", 1, 2, 3, 4, 5, 6)),
     "tt2": (L(e_impacto("EL ESCUDO\nESTÁ VIVO", PLATA, "mistico", fig="cosa_pelea"), "La muralla que protege Battleworld… está viva.", "viva"),
             b("escudo", 1, 2, 3, 4, 5, 6)),
     "tt3": (L(e_impacto("3 DOMINIOS\nPROHIBIDOS", VER, "doom", fig="zombis_grupo"), "Hay tres dominios que ni Doom quiso gobernar.", "tres"),
             b("prohibidos", 1, 2, 3, 4, 7, 8, 9, 11, 12, 14)),
     "tt4": (L(e_impacto("EL SOL ES\nUNA PERSONA", VER, "doom", fig="antorcha_fuego"), "En Battleworld, el sol es una persona… y la luna es una cabeza.", "sol"),
             b("emperador", 2, 4, 5, 6, 8, 13, 14)),
     "fb1": (L(e_impacto("BATTLEWORLD\nEN 2 MINUTOS", VER, "doom", fig="doom_magia"), "Qué es Battleworld, el mundo de Doom, explicado en dos minutos.", "battleworld"),
             b("que", 1, 2, 3, 4, 5, 6, 7, 8, 9, 10) + b("leyes", 1, 4) + b("caida", 4, 5, 6)),
     "fb2": (L(e_impacto("TOP 5\nMÁS PELIGROSOS", ROJ, "rojo", fig="zombi_iron"), "Los cinco dominios más peligrosos de Battleworld.", "peligrosos"),
             b("top5", 1) + b("sur", 40, 41) + b("top5", 2) + b("sur", 50, 51) + b("top5", 3) + b("sur", 47, 48) + b("top5", 4) + b("prohibidos", 8, 10) + b("top5", 5) + b("prohibidos", 3, 4)),
     "fb3": (L(e_impacto("LOS THOR\nCORPS", AZ, "azul", fig="thor_rayos"), "La policía de Battleworld es un ejército de Thor.", "thor"),
             b("leyes", 3, 4, 5) + b("centro", 11, 12, 13, 14, 26, 27, 28)),
     "fb4": (L(e_impacto("LOS MUTANTES\nDE BATTLEWORLD", MOR, "mistico", fig="apocalipsis_pie"), "Así viven los mutantes en Battleworld.", "mutantes"),
             b("norte", 10, 11, 12, 13) + b("sur", 24, 25, 26, 27, 28, 29, 37, 38, 39)),
    }
    g, tramo = G_[v]; g[0].amb = "impacto+espacio"
    return preparar([g] + tramo + [L(e_cta_x(youtube=True), CTA_YT, "youtube", "dominio")])

if __name__ == "__main__":
    v = sys.argv[1]; out = sys.argv[2]
    esc, re_ = guion_yt() if v == "yt" else (guion_corto(v), None)
    if os.environ.get("CONTAR"):
        n = sum(len(e[1].split()) for e in esc); print(v, len(esc), "escenas", n, "palabras ≈", round(n / 175, 1), "min"); sys.exit()
    if os.environ.get("HOJA"):
        tiles = []
        for fn, txt, cl in esc:
            fr = fn(1.8, 4.0).convert("RGB"); tiles.append(fr.resize((fr.width // 6, fr.height // 6)))
        tw, th = tiles[0].size; cols = 8; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (tw * cols, th * rows))
        for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * tw, (i // cols) * th))
        sh.save(out); print("hoja", len(tiles)); sys.exit()
    render(esc, out, regancho_idx=re_, musica="epica", pron=PRON, estilo="neon", colores=COLORES,
           formato="horizontal" if lib.HORIZONTAL else "vertical", y_sub=250)
