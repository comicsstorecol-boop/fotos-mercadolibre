"""Comics Store · "Los Simpson: la historia completa" — edición de lujo (YouTube 20-35 min) + FB/IG (~2 min) + TikTok (60-90 s).
Uso: FORMATO=horizontal python3 s01_simpsons.py yt salida.mp4   |   python3 s01_simpsons.py fb|tt salida.mp4
     CONTAR=1 ... (palabras)   HOJA=1 ... hoja.jpg (un cuadro por escena)
Figuras = fotos de Fernando recortadas en FIG_DIR (no se suben). Fondos de Fernando (ChatGPT) en IMG_DIR: 01..30.png
(01 estudio tv, 02 lobby, 03 suburbio, 04 sala, 05 planta, 06 animación, 07 hospital, 08 bar neón, 09 aula, 10 alfombra roja,
 11 conspiración, 12 bola de cristal, 13 Oregón, 14 calle rara, 15 trofeos, 16 doblaje, 17 sala de juntas, 18 vitrina, 19 juguetería,
 20 fábrica, 21 casa amarilla, 22 calle del pueblo, 23 planta de noche, 24 escuela, 25 tienda de la esquina, 26 sala de noche,
 27 pueblo desde arriba, 28 bar de barrio, 29 ayuntamiento, 30 tienda de cómics).
Fondos VIVOS: cámara con curva, profundidad (fondo desenfocado detrás de las figuras + paralaje), rayos de luz, polvo,
luces que parpadean, humo, lluvia, flashes. Música "sitcom" por ánimo (fn.mood) y ambiente por fondo (fn.amb)."""
import os, sys, math, random
from functools import lru_cache
os.environ.setdefault("SEMILLA", "simpsons")
os.environ.setdefault("FIG_DIR", "/home/claude/simpsons/fig"); os.environ.setdefault("IMG_DIR", "/home/claude/simpsons/img")
os.environ.setdefault("VOZ_MODO", "clonada"); os.environ.setdefault("VOZ_ACENTO", "es-419"); os.environ.setdefault("VOZ_BLEND", "0.42,0.56,0.6,0.50")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import teoria_figuras as _TF
_narr_orig = _TF.narrador_escena
def _narr_seguro(*a, **k):   # si faltan los clips del narrador (p. ej. verticales), no se cae: aquí se usa e_host()
    try: return _narr_orig(*a, **k)
    except Exception: return lambda t, d: _TF.cosmos(t, "azul")
_TF.narrador_escena = _narr_seguro
from t03_asi_nacio_doom import *
from t03_asi_nacio_doom import _tramo, L
from teoria_figuras import _logo
import movimiento as MV, clima
from motor import render

IMG_DIR = os.environ["IMG_DIR"]
AMARILLO = (255, 217, 15); CIELO = (70, 150, 255); ROSA = (255, 110, 190); NAR = (255, 140, 40); VERDE_S = (120, 230, 60)
COLORES = (AMARILLO, CIELO)
COLOR_FIG.update({"homer": AMARILLO, "marge": CIELO, "bart": (255, 90, 50), "bartman": (160, 80, 255), "lisa": (255, 70, 60), "maggie": (120, 200, 255),
    "moe": (60, 190, 170), "burns": (90, 220, 120), "flanders": VERDE_S, "krusty": ROSA, "wiggum": CIELO, "policia": CIELO, "policias": CIELO,
    "apu": (90, 230, 140), "milhouse": (90, 140, 255), "fallout": VERDE_S, "ralph": (130, 200, 255), "nelson": NAR, "skinner": (80, 210, 255),
    "abuelo": (255, 170, 190), "kang": VERDE_S, "kodos": VERDE_S, "mcbain": CIELO, "troy": NAR, "tomy": (180, 180, 200), "familia": AMARILLO,
    "grupo": AMARILLO, "lenny": VERDE_S, "carl": ROSA, "barney": NAR, "ayudante": NAR, "mascotas": NAR, "pieman": CIELO, "disco": ROSA, "hans": VERDE_S, "hombre": AMARILLO, "edna": VERDE_S, "patty": (200, 150, 255), "selma": CIELO, "smithers": (180, 130, 255), "cbg": CIELO, "otto": (200, 120, 255), "tony": (80, 200, 160), "bob": (255, 70, 90), "diorama": (190, 110, 255), "caja": AMARILLO, "lego": AMARILLO, "playset": NAR})

PRON = dict(PRON); PRON.update({w.lower(): ("es", v) for w, v in {
    "Groening": "gréning", "Matt": "mat", "Brooks": "bruks", "James": "yéims", "Tracey": "tréisi", "Ullman": "úlman", "Simpson": "símpson",
    "Simpsons": "símpsons", "Springfield": "springfild", "Portland": "pórtland", "Smithsonian": "smitsónian", "brat": "brat", "simpleton": "símpelton",
    "Nancy": "nánsi", "Cartwright": "cártrait", "Danny": "dáni", "Elfman": "élfman", "Homer": "jómer", "Bart": "bart", "Lisa": "lisa", "Maggie": "mágui",
    "Marge": "march", "Moe": "mou", "Burns": "berns", "Flanders": "flánders", "Ned": "ned", "Krusty": "krósti", "Apu": "ápu", "Milhouse": "mílhaus",
    "Ralph": "ralf", "Nelson": "nélson", "Skinner": "eskíner", "Gorgory": "gorgóri", "Kang": "kang", "Kodos": "kódos", "McBain": "macbéin",
    "Troy": "troi", "McClure": "macclúr", "Phil": "fil", "Hartman": "jártman", "Marcia": "mársia", "Wallace": "uálas", "Kelsey": "kélsi",
    "Grammer": "grámer", "Hank": "jank", "Azaria": "azaría", "Guinness": "guínes", "Siegfried": "sígfrid", "Roy": "roi", "Higgs": "jigs",
    "Disney": "dísni", "Fox": "fox", "Trump": "tromp", "Mattel": "matél", "Playmates": "pléimeits", "McFarlane": "macfárlen", "NECA": "néca",
    "LEGO": "légo", "Funko": "fánko", "Jakks": "yaks", "Pacific": "pasífic", "Super7": "súper séven", "Ultimates": "últimeits",
    "Scorpio": "escórpio", "IMDb": "ai em di bi", "Reddit": "rédit", "Al": "al", "Jean": "yin", "Vélez": "vélez", "Humberto": "umbérto",
    "Bob": "bob", "Grimes": "gráims", "Frank": "frank", "Oregón": "oregón", "Vermont": "vermónt", "Bradbury": "brádburi", "Smithers": "esmíders",
    "Kwik-E-Mart": "kuik i mart", "Oxford": "ócsford", "Silverman": "sílverman", "Emmy": "émi", "Emmys": "émis", "Gunsmoke": "gánsmok",
    "Time": "táim", "Loki": "lóqui", "Elfman": "élfman", "Evergreen": "évergrin", "Terrace": "térras", "Lovejoy": "lóvyoi", "Kearney": "kérni",
    "Life": "laif", "in": "in", "Hell": "jel", "Squishee": "escuíshi", "Itchy": "íchi", "Scratchy": "escráchi", "McBain": "macbéin"}.items()})

# ------------------------------------------------------------------ fondos vivos
@lru_cache(maxsize=6)
def _foto2(n):
    p_ = os.path.join(IMG_DIR, f"{n:02d}.png")
    if not os.path.exists(p_): return None
    im = Image.open(p_).convert("RGB"); k = max(W * 1.22 / im.width, H * 1.22 / im.height)
    return im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS).convert("RGBA")

@lru_cache(maxsize=6)
def _foto_dof(n):   # profundidad de campo: fondo desenfocado y un poco más oscuro detrás de las figuras
    im = _foto2(n); b = im.filter(ImageFilter.GaussianBlur(P(6, 7)))
    return Image.blend(b, Image.new("RGBA", b.size, (0, 0, 0, 255)), .12)

@lru_cache(maxsize=6)
def _rayos(ang, col, a):
    """Rayos de luz volumétricos (se dibujan una vez y luego solo se desplazan)."""
    s = 4; w, h = int(W * 1.4) // s, H // s; Lr = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(Lr); r = random.Random(ang)
    ox = w * (.15 if ang < 0 else .85)
    for i in range(9):
        x0 = ox + r.uniform(-w * .06, w * .06); ancho = r.uniform(.03, .09) * w; dx = math.tan(math.radians(ang + r.uniform(-12, 12))) * h
        d.polygon([(x0, -10), (x0 + ancho * .3, -10), (x0 + dx + ancho, h), (x0 + dx - ancho * .2, h)], fill=tuple(col) + (int(a * r.uniform(.4, 1)),))
    return Lr.filter(ImageFilter.GaussianBlur(10)).resize((int(W * 1.4), H), Image.BILINEAR)

def _rayos_fx(c, t, ang=-25, col=(255, 230, 170), a=55):
    Lr = _rayos(ang, col, a); dx = int(-W * .2 + math.sin(t * .35) * W * .05); c.alpha_composite(Lr, (dx, 0)) if dx >= 0 else c.alpha_composite(Lr.crop((-dx, 0, -dx + W, H)))

def _luz(c, t, x, y, r, col, flick=.15, seed=0):
    k = 1 - flick * (.5 + .5 * math.sin(t * 7 + seed)) - (flick * 1.5 if (int(t * 9 + seed * 3) % 23 == 0) else 0)
    glow(c, x * W, y * H, r * P(W, H) * .5 * (.9 + .1 * k), col, int(150 * max(.1, k)))

def _flashes(c, t, zona=(0, .2, .45, .75)):
    r = random.Random(int(t * 6));
    if r.random() < .55:
        x = W * r.uniform(zona[0], zona[2]); y = H * r.uniform(zona[1], zona[3]); u = 1 - (t * 6 % 1)
        glow(c, x, y, P(120, 160) * u, (255, 255, 255), int(230 * u))

def _humo(c, t, x, y, col, n=5):
    for i in range(n):
        f = (t * .12 + i / n) % 1; glow(c, x * W + math.sin(t * .6 + i) * 40 + f * 90, y * H - f * H * .25, P(130, 180) * (.6 + f), col, int(70 * (1 - f)))

FX = {   # efectos por fondo: (tipo, parámetros) en coordenadas relativas
    1: [("luz", .39, .13, .1, (255, 210, 140), .2), ("luz", .57, .16, .12, (255, 210, 140), .2), ("luz", .76, .15, .1, (255, 210, 140), .2), ("luz", .13, .1, .07, (255, 40, 40), .5), ("rayos", 18, (255, 220, 170), 45), ("polvo",)],
    2: [("luz", .08, .3, .12, (255, 210, 150), .08), ("luz", .9, .25, .08, (255, 210, 150), .08), ("rayos", -28, (255, 220, 180), 50), ("polvo",)],
    3: [("rayos", 22, (255, 245, 210), 40), ("polvo",)],
    4: [("luz", .88, .37, .14, (190, 220, 255), .35), ("rayos", -20, (255, 225, 170), 55), ("polvo",)],
    5: [("humo", .53, .12, (90, 255, 90)), ("humo", .76, .14, (90, 255, 90)), ("luz", .62, .5, .25, (90, 255, 90), .25)],
    6: [("luz", .42, .14, .12, (255, 220, 150), .1), ("humo", .07, .5, (230, 230, 230)), ("polvo",)],
    7: [("lluvia", .5), ("luz", .47, .33, .07, (60, 255, 120), .6)],
    8: [("luz", .17, .15, .12, (255, 170, 60), .4), ("luz", .65, .2, .1, (60, 255, 120), .5), ("luz", .56, .1, .1, (255, 190, 100), .1)],
    9: [("rayos", -30, (255, 220, 160), 60), ("polvo",)],
    10: [("flashes",), ("rayos", 10, (200, 220, 255), 40)],
    11: [("luz", .22, .1, .14, (255, 200, 120), .35), ("polvo",)],
    12: [("luz", .51, .5, .22, (200, 90, 255), .3), ("particulas", (200, 120, 255))],
    13: [("niebla",), ("lluvia", .25)],
    14: [("luz", .19, .2, .12, (80, 230, 255), .5), ("luz", .43, .32, .1, (255, 220, 60), .5), ("luz", .6, .45, .1, (255, 80, 140), .4), ("lluvia", .3)],
    15: [("rayos", 0, (255, 230, 160), 55), ("particulas", (255, 220, 120))],
    16: [("luz", .85, .33, .12, (255, 200, 130), .1), ("polvo",)],
    17: [("luz", .27, .07, .07, (220, 230, 255), .05), ("luz", .15, .2, .1, (255, 200, 120), .08)],
    18: [("luz", .16, .5, .2, (60, 255, 120), .25), ("luz", .9, .5, .2, (60, 255, 120), .25), ("particulas", (120, 255, 180))],
    19: [("luz", .45, .07, .2, (240, 240, 255), .3), ("polvo",)],
    20: [("humo", .8, .3, (255, 120, 60)), ("humo", .72, .3, (80, 120, 255)), ("particulas", (255, 200, 80))],
    21: [("rayos", -22, (255, 190, 140), 55), ("luz", .47, .45, .06, (255, 210, 130), .15), ("luz", .62, .45, .06, (255, 210, 130), .15)],
    22: [("rayos", -30, (255, 240, 200), 55), ("polvo",)],
    23: [("humo", .55, .2, (110, 255, 80)), ("humo", .73, .15, (110, 255, 80)), ("luz", .65, .45, .25, (110, 255, 80), .3), ("lluvia", .35)],
    24: [("hojas",), ("rayos", -25, (255, 220, 170), 40)],
    25: [("rayos", -25, (255, 230, 180), 45), ("luz", .5, .35, .12, (255, 240, 200), .1)],
    26: [("luz", .75, .4, .16, (170, 200, 255), .45), ("luz", .33, .32, .1, (255, 200, 120), .08)],
    27: [("rayos", 30, (255, 190, 140), 55), ("humo", .8, .12, (240, 240, 240)), ("humo", .86, .12, (240, 240, 240))],
    28: [("luz", .28, .1, .14, (255, 190, 90), .2), ("luz", .6, .26, .08, (255, 180, 90), .2), ("luz", .73, .26, .08, (90, 220, 120), .25)],
    29: [("rayos", -18, (255, 240, 200), 45), ("polvo",)],
    30: [("luz", .3, .05, .15, (240, 245, 255), .2), ("luz", .9, .65, .14, (255, 220, 140), .2), ("polvo",)],
}
AMB = {1: "oficina", 2: "oficina", 3: "pajaros", 4: "pajaros", 5: "maquina", 6: "aula", 7: "monitor", 8: "bar", 9: "aula", 10: "flashes",
       11: "noche", 12: "magia", 13: "viento", 14: "lluvia", 15: "vitrina", 16: "oficina", 17: "noche", 18: "vitrina", 19: "tienda", 20: "fabrica",
       21: "pajaros", 22: "pajaros", 23: "lluvia", 24: "pajaros", 25: "tienda", 26: "tv", 27: "viento", 28: "bar", 29: "pajaros", 30: "tienda"}

def _fx(c, n, t):
    for e in FX.get(n, []):
        k = e[0]
        if k == "luz": _luz(c, t, e[1], e[2], e[3], e[4], e[5], seed=int(e[1] * 50))
        elif k == "rayos": _rayos_fx(c, t, e[1], e[2], e[3])
        elif k == "polvo": particulas(c, t, (255, 235, 200), sube=True, n=22, a=110)
        elif k == "particulas": particulas(c, t, e[1], n=30, a=170)
        elif k == "lluvia": clima.lluvia(c, t, e[1])
        elif k == "humo": _humo(c, t, e[1], e[2], e[3])
        elif k == "flashes": _flashes(c, t)
        elif k == "niebla": niebla(c, t, y=P(H * .8, H * .8), col=(200, 210, 220), a=60) if "niebla" in globals() else None
        elif k == "hojas": particulas(c, t, (255, 140, 40), sube=False, n=26, a=200)

def fondo_vivo(n, t, d, mov=1, prof=False, z=(1.0, 1.08)):
    """Foto con cámara cinematográfica (arranca y frena), paralaje y efectos vivos. Devuelve (lienzo, desplazamiento de cámara)."""
    im = _foto_dof(n) if prof else _foto2(n)
    if im is None:
        return cosmos(t, "azul"), 0.
    u = MV.tween(t, 0, max(.1, d), "sine_inout"); zz = z[0] + (z[1] - z[0]) * u
    mx, my = im.width - W / zz, im.height - H / zz
    modos = [(.5, .5, .5, .5), (.3, .5, .7, .5), (.7, .5, .3, .5), (.5, .65, .5, .35), (.4, .4, .6, .6)]
    x0, y0, x1, y1 = modos[mov % len(modos)]
    ox = mx * (x0 + (x1 - x0) * u); oy = my * (y0 + (y1 - y0) * u)
    c = im.crop((int(ox), int(oy), int(ox + W / zz), int(oy + H / zz))).resize((W, H), Image.BILINEAR)
    _fx(c, n, t)
    return c, (ox - mx * .5)

def _final(c, t, d):
    vineta(c, 150); flash(c, t, .12); return c

# ------------------------------------------------------------------ escenas
PAR = .45 if HZ else .1   # paralaje (en vertical casi nada, para que no se corte la figura)

def _amb(f, n, mood=None):
    f.foto_n = n; f.amb = AMB.get(n)
    if mood: f.mood = mood
    return f

def e_f(n, fig=None, chip_txt=None, lado="c", mov=1, titulo=None, col=AMARILLO, alto=None, mood=None, sub=None):
    """Fondo vivo + figura (con profundidad y paralaje) + texto."""
    def f(t, d):
        c, cam = fondo_vivo(n, t, d, mov, prof=bool(fig))
        c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 40)))
        if fig:
            ld = lado if HZ else "c"   # en vertical la figura va centrada (si no, se corta)
            x = {"c": W / 2, "i": P(W * .3, W * .27), "d": P(W * .7, W * .73)}[ld] - cam * PAR
            figura(c, fig, x, PISO, alto or h_fit(fig, FH * 1.12, P(W * .72, W * .5)), t, {"c": "sube", "i": "izq", "d": "der"}[ld])
        if titulo:
            e = MV.entrada(t, .15, "golpe")
            texto(c, titulo, W / 2 + e["dx"], P(300, 170), int(P(96, 92) * e["escala"]), (255, 255, 255), alpha=e["alpha"], glow_col=col, stroke=7)
            if sub: texto(c, sub, W / 2, P(400, 260), P(44, 44), col, alpha=MV.tween(t, .5, .4), stroke=5)
        if chip_txt: chip(c, chip_txt, W / 2, P(1840, 1010), color_de(fig, col) if fig else col, P(44, 42), MV.tween(t, .5, .35, "back_out"))
        return _final(c, t, d)
    return _amb(S("foto", f), n, mood)

def e_f2(n, a, b, chip_txt=None, mov=1, vs=False, col=AMARILLO, mood=None):
    def f(t, d):
        c, cam = fondo_vivo(n, t, d, mov, prof=True); mw = P(W * .5, W * .4)
        hc = min(h_fit(a, FH * 1.08, mw), h_fit(b, FH * 1.08, mw))
        figura(c, a, P(W * .29, W * .3) - cam * PAR, PISO, hc, t, "izq")
        figura(c, b, P(W * .72, W * .7) - cam * PAR, PISO, hc, t, "der", retraso=.15)
        if vs: texto(c, "VS", W / 2, P(760, 450), P(150, 150), (255, 255, 255), alpha=MV.tween(t, .3, .3), glow_col=col); rayos_velocidad(c, t, col)
        if chip_txt: chip(c, chip_txt, W / 2, P(1840, 1010), col, P(44, 42), MV.tween(t, .6, .35, "back_out"))
        return _final(c, t, d)
    return _amb(S("dos", f), n, mood)

def e_fg(n, figs, chip_txt=None, mov=1, col=AMARILLO, alto=None, mood=None):
    def f(t, d):
        c, cam = fondo_vivo(n, t, d, mov, prof=True); k = len(figs); h = alto or P(860 if k <= 3 else 720, 700)
        m = P(.17, .18) if k > 2 else P(.27, .3); mw = W * (1 - 2 * m) / max(1, k - 1) * 1.1 if k > 1 else W * .8
        hc = min(h_fit(fg, h, mw) for fg in figs)
        for i, fg in enumerate(figs):
            x = (W * (m + (1 - 2 * m) * i / max(1, k - 1)) if k > 1 else W / 2) - cam * PAR * (1 + .1 * i)
            figura(c, fg, x, PISO - (0 if i % 2 == 0 else P(50, 30)), hc * (1 if i % 2 == 0 else .93), t, "sube", retraso=i * .12)
        if chip_txt: chip(c, chip_txt, W / 2, P(1840, 1010), col, P(44, 42), MV.tween(t, .7, .35, "back_out"))
        return _final(c, t, d)
    return _amb(S("grupo", f), n, mood)

def e_titulo(n, txt, col=AMARILLO, sub=None, fig=None, mood=None, estilo="golpe"):
    """Frase gigante sobre la foto, con golpe de cámara."""
    def f(t, d):
        c, cam = fondo_vivo(n, t, d, 4, prof=True, z=(1.12, 1.0)); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
        if fig: figura(c, fig, W / 2 - cam * .4, PISO + P(240, 180), FH, t, "sube", alpha=.6, reflejo=False)
        lineas = txt.split("\n"); base = min(P(130, 124), int(W * .92 / (.62 * max(len(x) for x in lineas))))
        for i, ln in enumerate(lineas):
            e = MV.entrada(t, .05 + i * .15, estilo)
            texto(c, ln, W / 2 + e["dx"], P(860, 450) + (i - (len(lineas) - 1) / 2) * base * 1.25 + e["dy"], int(base * max(.05, e["escala"])), (255, 255, 255), alpha=e["alpha"], glow_col=col, stroke=8)
        if sub: chip(c, sub, W / 2, P(1300, 800), col, P(44, 44), MV.tween(t, .6, .4, "back_out"))
        flash(c, t, .2, col, 140); return shake(vineta(c, 150) or c, t, 12)
    return _amb(S("impacto", f), n, mood)

def e_cap(num, titulo, col=AMARILLO, n=27, mood=None):
    def f(t, d):
        c, _ = fondo_vivo(n, t, d, 0, prof=True, z=(1.15, 1.0)); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
        glow(c, W / 2, H / 2, P(520, 420), col, 80)
        e1 = MV.entrada(t, .1, "baja"); e2 = MV.entrada(t, .3, "zoom")
        texto(c, f"CAPÍTULO {num}", W / 2, H / 2 - P(100, 90) + e1["dy"], P(62, 58), col, alpha=e1["alpha"])
        texto(c, titulo, W / 2, H / 2 + P(40, 40), int(P(100, 100) * e2["escala"]), (255, 255, 255), alpha=e2["alpha"], glow_col=col)
        k = MV.tween(t, .5, .6, "p3_out"); ImageDraw.Draw(c).line([(W / 2 - P(380, 300) * k, H / 2 + P(130, 120)), (W / 2 + P(380, 300) * k, H / 2 + P(130, 120))], fill=col + (255,), width=6)
        flash(c, t, .15, col); return vineta(c, 160) or c
    return _amb(S("capitulo", f), n, mood)

def e_barras(n, titulo, items, sufijo="", col=AMARILLO, fig=None, mood=None, fmt=None):
    """Barras animadas: crecen una tras otra con frenado, el número cuenta hasta su valor y la mayor brilla."""
    fmt = fmt or (lambda v: f"{int(round(v)):,}".replace(",", "."))
    def f(t, d):
        c, cam = fondo_vivo(n, t, d, 0, prof=True); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
        if fig and HZ: figura(c, fig, W * .86 - cam * .4, PISO, FH * .75, t, "der", alpha=.95)
        texto(c, titulo, (W * .43 if (fig and HZ) else W / 2), P(260, 120), P(62, 60), (255, 255, 255), glow_col=col, alpha=MV.tween(t, .05, .3))
        k = len(items); vmax = max(v for _, v in items); x0 = P(160, 150); x1 = (W * .7 if (fig and HZ) else W - P(300, 260))
        y0 = P(560, 300); paso = min(P(190, 165), (P(1560, 1000) - y0) / max(1, k)); dr = ImageDraw.Draw(c); bh = paso * .3
        for i, (lab, v) in enumerate(items):
            y = y0 + i * paso; u = MV.tween(t, .35 + i * .28, .9, "p4_out"); w_ = (x1 - x0) * v / vmax * u
            mayor = v == vmax; cc = col if mayor else (230, 230, 240)
            texto(c, lab, x0, y - bh - P(26, 24), P(38, 36), (255, 255, 255), alpha=MV.tween(t, .3 + i * .28, .3), anchor="lm", stroke=4)
            if w_ > 2:
                if mayor: glow(c, x0 + w_ / 2, y, max(40, w_ * .35), col, int(90 * u))
                dr.rounded_rectangle((x0, y - bh * .5, x0 + w_, y + bh), int(bh * .5), fill=cc + (235,))
                texto(c, fmt(v * u) + sufijo, x0 + w_ + 20, y + bh * .25, P(42, 40), cc, alpha=u, anchor="lm", stroke=4)
        return _final(c, t, d)
    return _amb(S("barras", f), n, mood or "alegre")

def e_top(n, rank, titulo, sub, nota, fig=None, col=AMARILLO):
    """Cuenta regresiva: número gigante que cae con golpe, título, nota IMDb que se llena."""
    def f(t, d):
        c, cam = fondo_vivo(n, t, d, 3, prof=True); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 110)))
        if fig: figura(c, fig, P(W * .5, W * .76) - cam * PAR, PISO, h_fit(fig, FH * (1.05 if HZ else .6), P(W * .42, W * .6)), t, "der", retraso=.3)
        e = MV.entrada(t, .05, "rebote"); xr = P(W / 2, W * .3)
        texto(c, f"#{rank}", xr, P(420, 300) + e["dy"], P(260, 240), col, alpha=e["alpha"], glow_col=col, stroke=10)
        e2 = MV.entrada(t, .5, "izq"); texto(c, titulo, xr + e2["dx"], P(700, 560), P(56, 58), (255, 255, 255), alpha=e2["alpha"], stroke=6)
        texto(c, sub, xr + e2["dx"] * .6, P(790, 640), P(36, 38), col, alpha=MV.tween(t, .7, .3), stroke=4)
        u = MV.tween(t, 1.0, 1.2, "p3_out"); bw = P(560, 700); bx = xr - bw / 2; by = P(900, 760); dr = ImageDraw.Draw(c)
        dr.rounded_rectangle((bx, by, bx + bw, by + 34), 17, fill=(40, 40, 50, 220)); dr.rounded_rectangle((bx, by, bx + bw * nota / 10 * u, by + 34), 17, fill=col + (255,))
        texto(c, f"IMDb {nota * u:.1f}".replace(".", ","), xr, by + P(90, 90), P(54, 56), (255, 255, 255), alpha=MV.tween(t, 1.0, .3), glow_col=col)
        flash(c, t, .18, col); return shake(vineta(c, 150) or c, t, 10, .3)
    return _amb(S("top", f), n, "top")

def e_linea_f(n, items, titulo=None, col=AMARILLO, mood=None):
    def f(t, d):
        c, _ = fondo_vivo(n, t, d, 1, prof=True); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
        if titulo: texto(c, titulo, W / 2, P(300, 200), P(64, 60), (255, 255, 255), glow_col=col, alpha=MV.tween(t, .05, .3))
        linea_tiempo(c, t, items, col=col); return _final(c, t, d)
    return _amb(S("linea", f), n, mood)

def e_estrellas_s(titulo, nota=5):
    def f(t, d):
        c, _ = fondo_vivo(15, t, d, 0, prof=True); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 100)))
        texto(c, titulo, W / 2, P(560, 280), P(64, 64), (255, 255, 255), glow_col=AMARILLO)
        estrellas(c, t, nota, W / 2, P(860, 500)); texto(c, f"{nota} / 5", W / 2, P(1080, 690), P(90, 84), AMARILLO, alpha=MV.tween(t, 1.5, .3), glow_col=AMARILLO)
        return _final(c, t, d)
    return _amb(S("estrellas", f), 15, "epico")

def e_portada():
    def f(t, d):
        c, cam = fondo_vivo(27, t, d, 0, prof=True, z=(1.15, 1.0))
        figura(c, "familia_jakks", W / 2 - cam * .4, PISO, h_fit("familia_jakks", FH * .8, P(W * .55, W * .9)), t, "sube", retraso=.2)
        e = MV.entrada(t, .4, "golpe"); texto(c, "LOS SIMPSON", W / 2, P(220, 170), int(P(130, 120) * e["escala"]), AMARILLO, alpha=e["alpha"], glow_col=AMARILLO, stroke=9)
        texto(c, "LA HISTORIA COMPLETA", W / 2, P(350, 290), P(60, 58), (255, 255, 255), alpha=MV.tween(t, .8, .3), glow_col=CIELO)
        chip(c, "EDICIÓN DE LUJO · COMICS STORE", W / 2, P(1840, 1010), CIELO, P(42, 40), MV.tween(t, 1.1, .35, "back_out"))
        return _final(c, t, d)
    return _amb(S("portada", f), 27, "epico")

def e_cta_s(youtube=False):
    def f(t, d):
        c, cam = fondo_vivo(30, t, d, 0, prof=True)
        figura(c, "homer_dona", P(W * .24, W * .5) - cam * .4, P(1150, 900), h_fit("homer_dona", P(620, 640), P(W * .4, W * .35)), t, "izq", reflejo=False)
        caja_comentario(c, t, "SIMPSON", x=P(W / 2, W * .7), y=P(1320, 400), col=AMARILLO)
        if youtube: chip(c, "LA HISTORIA COMPLETA EN YOUTUBE", W / 2, P(1560, 900), ROJO, P(40, 38), MV.tween(t, 1.6, .3), (40, 6, 10))
        barra_suscribir(c, t, x=P(W / 2, W * .7), y=P(1740, 600), inicio=2.0 if youtube else 1.4)
        return vineta(c, 130) or c
    return _amb(S("cta", f), 30, "epico")

def e_host():
    """Presentador Comics Store: logo que late con la voz (ondas alrededor) sobre la tienda de cómics.
    (Se usa en vez del narrador en video cuando sus clips no están en el kit.)"""
    def f(t, d):
        c, _ = fondo_vivo(30, t, d, 0, prof=True, z=(1.0, 1.06)); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
        voz = getattr(f, "voz", None); lead = getattr(f, "lead", .15); k = int((t - lead) * 30)
        v = float(voz[k]) if voz is not None and 0 <= k < len(voz) else 0.
        cx, cy, R = W / 2, P(800, 470), P(230, 210)
        glow(c, cx, cy, R * (1.5 + .5 * v), AMARILLO, int(90 + 120 * v)); dr = ImageDraw.Draw(c)
        for i in range(48):   # ondas de voz alrededor del logo
            a = i / 48 * 2 * math.pi; hh = R * (.12 + .45 * v * (.5 + .5 * math.sin(i * 1.7 + t * 9)))
            x0, y0 = cx + math.cos(a) * R * 1.12, cy + math.sin(a) * R * 1.12; x1, y1 = cx + math.cos(a) * (R * 1.12 + hh), cy + math.sin(a) * (R * 1.12 + hh)
            dr.line([(x0, y0), (x1, y1)], fill=(AMARILLO if i % 2 else CIELO) + (230,), width=8)
        e = MV.entrada(t, 0, "zoom"); lg = _logo().resize((int(R * 2), int(R * 2)), Image.LANCZOS)
        place(c, lg, cx, cy, scale=e["escala"] * (1 + .05 * v), alpha=e["alpha"])
        chip(c, "COMICS STORE", W / 2, P(1180, 830), AMARILLO, P(46, 44), MV.tween(t, .3, .35, "back_out"))
        return vineta(c, 150) or c
    return _amb(S("host", f), 30)

_GEEK = {}
def _geek():
    """Narrador geek de Comics Store (capucha y tapabocas LED): clips gamer h1/h2 a 30 fps, ida y vuelta, con sus puntos de cara."""
    if "seq" not in _GEEK:
        import json, glob, subprocess
        sys.path.insert(0, os.path.join(KIT, "herramientas")); import mascara as MC
        seq = []
        for nom in ("h1_0r", "h2_0r"):
            clip = os.path.join(KIT, "biblioteca", "narrador", "gamer", "h", nom + ".mp4"); d = f"/home/claude/frames/geek/{nom}"
            if not glob.glob(f"{d}/*.jpg"):
                os.makedirs(d, exist_ok=True); subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", clip, "-q:v", "2", f"{d}/%04d.jpg"], check=True)
            fr = sorted(glob.glob(f"{d}/*.jpg")); lm = MC.puntos(clip); n = min(len(fr), len(lm))
            ida = [(fr[i], lm[i]) for i in range(n)]; seq += ida + ida[::-1][1:-1]
        _GEEK["seq"] = seq; _GEEK["mc"] = MC
    return _GEEK["seq"], _GEEK["mc"]

def e_geek(mood=None):
    """Narrador geek con tapabocas LED que se ilumina con la voz de Fernando (no necesita sincronizar labios)."""
    seq, MC = _geek(); off = random.Random(len(_GEEK.setdefault("n", [])) * 37 + 5).randrange(len(seq)); _GEEK["n"].append(1)
    def f(t, d):
        ruta, lm = seq[(int(t * 30) + off) % len(seq)]
        im = Image.open(ruta).convert("RGBA"); voz = getattr(f, "voz", None); k = int((t - getattr(f, "lead", .15)) * 30)
        v = float(voz[k]) if voz is not None and 0 <= k < len(voz) else 0.
        im = MC.dibujar(im, lm, v, t)
        if HZ: c = im.resize((W, H), Image.BILINEAR) if im.size != (W, H) else im
        else:
            cw = im.height * W / H; x0 = (im.width - cw) / 2; c = im.crop((int(x0), 0, int(x0 + cw), im.height)).resize((W, H), Image.BILINEAR)
        c = zoom(c, t, d, 1.0, 1.05)
        return vineta(c, 120) or c
    f2 = S("host", f)
    if mood: f2.mood = mood
    return f2

def NARR(mood=None):
    try: return e_geek(mood)
    except Exception as ex: print("narrador geek no disponible:", ex)
    f = e_host()
    if mood: f.mood = mood
    return f

# ------------------------------------------------------------------ guion
def bloques():
    B = {}
    B["intro"] = [
        L(e_titulo(12, "LA SERIE QUE\nPREDIJO EL FUTURO", (200, 120, 255), fig="homer_astronauta", mood="misterio"), "Una caricatura que predijo un presidente, una compra de miles de millones y hasta una partícula de la física… años antes de que pasaran.", "presidente", "partícula"),
        L(e_portada(), "Hoy te cuento la historia completa de Los Simpson.", "simpson"),
        L(NARR("alegre"), INTRO_GAMER[0], *INTRO_GAMER[1]),
        L(e_fg(21, ["homer_dona", "marge_maggie", "bart_patineta", "lisa_saxo"], "LA FAMILIA MÁS FAMOSA DE LA TELE"), "Cómo nacieron en quince minutos, de dónde salió cada personaje, sus voces, sus famosos invitados, sus predicciones y sus teorías más locas.", "quince", "teorías"),
        L(e_f(18, "lego_kwik_e_mart", "TODAS SON FIGURAS DE COMICS STORE"), "Y todo, con las figuras de nuestra tienda, Comics Store. Al final te muestro la guerra de marcas que se ha peleado por hacerlas.", "figuras", "guerra"),
        L(NARR(), "Quédate, porque el top cinco de los mejores capítulos de la historia te va a sorprender.", "top", "capítulos"),
    ]
    B["cap1"] = [
        L(e_cap(1, "EL ORIGEN", AMARILLO, 2), "Capítulo uno. El origen.", "origen"),
        L(e_f(2, None, "HOLLYWOOD · 1987", mov=1), "Estamos en mil novecientos ochenta y siete, en la sala de espera de la oficina de James L. Brooks, uno de los productores más importantes de la televisión.", "ochenta", "brooks"),
        L(e_f(13, None, "MATT GROENING · PORTLAND, 1954", mov=1), "Pero primero, conozcamos al creador. Matt Groening nació en mil novecientos cincuenta y cuatro, en Portland, Oregón. Y antes de Los Simpson, era un caricaturista casi desconocido.", "creador", "portland"),
        L(e_f(6, None, "CONEJOS QUE SUFREN", mov=2), "Su tira cómica, Life in Hell, mostraba conejos amargados quejándose del trabajo, la escuela y el amor. Llegó a publicarse en unos doscientos cincuenta periódicos.", "conejos", "periódicos"),
        L(e_f(2, None, "LIFE IN HELL", mov=2), "Brooks quería convertir en dibujos animados la tira cómica de un caricaturista de Portland, Matt Groening, llamada Life in Hell.", "groening", "portland"),
        L(e_titulo(2, "15 MINUTOS", AMARILLO, sub="PARA INVENTAR UNA FAMILIA"), "Pero Groening tenía miedo de perder los derechos de su cómic. Así que, mientras esperaba, en unos quince minutos inventó otra cosa.", "derechos", "quince"),
        L(e_f(6, None, "UNA FAMILIA DISFUNCIONAL", mov=1), "Dibujó una familia disfuncional, y les puso los nombres de su propia familia.", "disfuncional", "familia"),
        L(e_f(21, "homer_clasico", "HOMERO = SU PAPÁ", lado="d"), "Homero, como su papá. Marge, como su mamá. Y Lisa y Maggie, como sus hermanas.", "homero", "hermanas"),
        L(e_f(21, "bart_patineta2", "BART = BRAT", lado="i"), "¿Y Bart? Debía llamarse Matt, como él. Pero lo cambió por Bart, que es un anagrama de brat, mocoso en inglés.", "bart", "mocoso"),
        L(e_f(3, "homer_bolos", "SIMPSON ≈ SIMPLETON"), "Y el apellido Simpson le dio risa, porque en inglés suena parecido a simpleton, que significa bobalicón.", "simpson", "bobalicón"),
        L(e_f(1, None, "THE TRACEY ULLMAN SHOW", mov=1), "El diecinueve de abril de mil novecientos ochenta y siete, la familia apareció por primera vez, en cortos dentro del programa de comedia The Tracey Ullman Show.", "diecinueve", "ullman"),
        L(e_f(6, None, "TRAZOS DE BORRADOR", mov=3), "Y aquí un dato curioso: Groening solo entregó bocetos básicos, y los animadores los calcaron tal cual. Por eso los primeros Simpson se ven tan toscos.", "bocetos", "calcaron"),
        L(e_titulo(26, "17 DE DICIEMBRE\nDE 1989", CIELO, sub="NACE LA SERIE"), "Los cortos gustaron tanto, que el diecisiete de diciembre de mil novecientos ochenta y nueve se estrenó la serie, con un especial de Navidad.", "diciembre", "navidad"),
        L(e_f(1, None, "13 EPISODIOS", mov=2), "La primera temporada tuvo trece episodios, entre diciembre de mil novecientos ochenta y nueve y mayo de mil novecientos noventa. Y fue un éxito inmediato.", "trece", "éxito"),
        L(e_f(4, "familia_mini", "TEMA DE DANNY ELFMAN"), "La canción de entrada la compuso Danny Elfman. Y el resto… es historia de la televisión.", "elfman", "historia"),
    ]
    B["cap2"] = [
        L(e_cap(2, "¿DÓNDE QUEDA SPRINGFIELD?", CIELO, 22), "Capítulo dos. ¿Dónde queda Springfield?", "springfield"),
        L(e_f(22, None, "EL MISTERIO MÁS VIEJO", mov=1), "Durante décadas, la serie escondió en qué estado queda Springfield. Hay decenas de pueblos con ese nombre en Estados Unidos, y ese era el chiste.", "estado", "chiste"),
        L(e_f(27, None, "OHIO · NEVADA · MAINE · KENTUCKY", mov=2), "En la película, un personaje dice que el estado limita con Ohio, Nevada, Maine y Kentucky. Algo que, en un mapa real, es imposible.", "película", "imposible"),
        L(e_titulo(13, "SPRINGFIELD,\nOREGÓN", VERDE_S, sub="REVELADO EN 2012"), "Hasta que en dos mil doce, Groening lo confesó a la revista Smithsonian: el nombre viene de Springfield, Oregón, el estado donde él creció.", "smithsonian", "oregón"),
        L(e_f(4, None, "'PAPÁ LO SABE TODO'", mov=1), "¿Por qué? Porque de niño veía una serie llamada Papá lo sabe todo, que pasaba en un pueblo llamado Springfield, y él imaginaba que era el de al lado.", "niño", "pueblo"),
        L(e_f(13, "flanders", "CALLES DE PORTLAND", lado="d"), "Y hay más: Flanders, Lovejoy y Kearney son nombres de calles de Portland, la ciudad de Groening.", "flanders", "calles"),
        L(e_f(21, "homer_corbata", "EVERGREEN TERRACE", lado="i"), "Hasta la calle de los Simpson, Evergreen Terrace, es la calle donde vivía la familia de Groening.", "evergreen", "calle"),
        L(e_f(29, None, "14 SPRINGFIELDS COMPITIERON", mov=3), "Para el estreno de la película, en dos mil siete, catorce pueblos llamados Springfield compitieron por la premier. Ganó Springfield, Vermont.", "catorce", "vermont"),
        L(e_f(13, None, "'EL VERDADERO SPRINGFIELD'", mov=2), "Pero Groening le firmó una placa al de Oregón que dice: al verdadero Springfield.", "placa", "verdadero"),
    ]
    B["cap3"] = [
        L(e_cap(3, "LA FAMILIA", AMARILLO, 21), "Capítulo tres. La familia.", "familia"),
        L(e_fg(21, ["homer_clasico", "marge_s7", "bart_patineta", "lisa_saxo", "maggie_pelea"], "RECONOCIBLES EN SILUETA"), "Los cinco Simpson se diseñaron con formas muy simples, para que sus caras cambiaran fácil, y para que los reconocieras solo con ver su silueta.", "simples", "silueta"),
        L(e_f(26, "homer_dona", "HOMERO", lado="d"), "Homero. Trabaja como inspector de seguridad en la planta nuclear, y ama tres cosas: la cerveza, las donas y su sofá.", "homero", "donas"),
        L(e_f(22, "homer_bolos", "COMO EL POETA GRIEGO", lado="i"), "Y su nombre tiene doble historia: el papá de Groening se llamaba Homer, en honor a Homero, el poeta griego de la Odisea.", "poeta", "odisea"),
        L(e_f(23, "homer_pintura", "¡D'OH!", lado="i", mood="epico"), "Su grito, D'oh, se volvió tan famoso, que en dos mil once entró al diccionario de Oxford.", "d'oh", "oxford"),
        L(e_f2(26, "homer_rey", "homer_astronauta", "MIL VERSIONES DE HOMERO"), "Y ha sido de todo: astronauta, rey del muumuu, beisbolista…", "astronauta", "beisbolista"),
        L(e_f(22, "pieman_homer_bart", "EL HOMBRE PAY", mood="epico"), "Y hasta superhéroe: el Hombre Pay, con Bart como su ayudante.", "superhéroe", "pay"),
        L(e_f(4, "marge_maggie", "MARGE", lado="d"), "Marge. La paciencia hecha persona, con su torre de pelo azul. Es el corazón de la familia, y la única que mantiene la casa en pie.", "marge", "corazón"),
        L(e_f(9, "bart_patineta2", "BART", lado="i"), "Bart. El rebelde de diez años, con su patineta y su resortera. En las primeras temporadas, él era la gran estrella de la serie.", "bart", "estrella"),
        L(e_f(16, "bartman", "LA VOZ DE BART ES UNA MUJER"), "Y un dato que muchos no saben: la voz original de Bart es una mujer, Nancy Cartwright. Ella fue a la audición para hacer de Lisa, pero pidió hacer a Bart.", "mujer", "cartwright"),
        L(e_f(9, "lisa_saxo", "LISA", lado="d"), "Lisa. La más inteligente de Springfield. Y su saxofón tiene historia.", "lisa", "saxofón"),
        L(e_f(16, "lisa_saxo_estatua", "IDEA DE DAVID SILVERMAN", lado="i"), "En la entrada de la serie, a Lisa le faltaba un chiste. El animador David Silverman propuso que tocara la tuba. Brooks dijo: mejor un saxofón barítono, y que lo toque muy bien.", "tuba", "barítono"),
        L(e_f(4, "maggie_pelea", "MAGGIE"), "Y Maggie. La bebé del chupete, que casi nunca habla… pero que más de una vez ha salvado a toda la familia.", "maggie", "salvado"),
        L(e_f2(21, "mascotas", "abuelo", "LAS MASCOTAS Y EL ABUELO"), "Sin olvidar al Ayudante de Santa, el perro, a Bola de Nieve, la gata, y al abuelo Simpson, que siempre tiene una historia larguísima para contar.", "perro", "abuelo"),
    ]
    B["cap4"] = [
        L(e_cap(4, "LOS VECINOS DE SPRINGFIELD", VERDE_S, 22), "Capítulo cuatro. Los vecinos de Springfield.", "vecinos"),
        L(e_f(23, "burns_busto", "EL SEÑOR BURNS", lado="d", mood="tension"), "El señor Burns. El dueño de la planta nuclear, el hombre más rico y más malvado del pueblo. Excelente.", "burns", "malvado"),
        L(e_f(17, "burns_osito", "SU OSITO BOBO", lado="i"), "Pero hasta Burns tiene corazón: su osito de peluche, Bobo, al que perdió de niño y buscó durante toda su vida.", "bobo", "niño"),
        L(e_f(17, "smithers", "SMITHERS", lado="d"), "Y siempre a su lado, Smithers, su asistente leal, que haría cualquier cosa por su jefe.", "smithers", "asistente"),
        L(e_f2(5, "lenny", "carl", "LENNY Y CARL"), "En la planta, Homero trabaja con sus mejores amigos, Lenny y Carl. Inseparables, en el trabajo y en el bar.", "lenny", "carl"),
        L(e_f(28, "moe_telefono", "MOE", lado="d"), "Moe. El cantinero gruñón de la taberna, víctima eterna de las llamadas de broma de Bart por teléfono.", "moe", "llamadas"),
        L(e_f2(28, "moe_brazos", "moe_s7", "LA TABERNA DE MOE"), "Su bar es el segundo hogar de Homero, y uno de los lugares más famosos de toda la serie.", "bar", "hogar"),
        L(e_f(28, "barney", "BARNEY", lado="i"), "Y en la barra, siempre, Barney, el compañero de tragos de Homero, y su amigo desde la infancia.", "barney", "amigo"),
        L(e_f(3, "flanders_saluda", "NED FLANDERS", lado="i"), "Ned Flanders. El vecino perfecto, amable y religioso, que Homero no soporta. Hola holita, vecinillo.", "flanders", "vecino"),
        L(e_f(25, "apu", "APU", lado="d"), "Apu. El dueño del Kwik-E-Mart, la tienda que nunca cierra. Gracias, vuelva pronto.", "apu", "tienda"),
        L(e_f(25, "apu_manos", "HANK AZARIA DEJÓ EL PERSONAJE", lado="i"), "Su voz original, Hank Azaria, lo interpretó durante treinta años, hasta que en dos mil veinte decidió dejar el personaje.", "azaria", "veinte"),
        L(e_f(1, "krusty_s7", "KRUSTY EL PAYASO", lado="d"), "Krusty, el payaso. La estrella de la televisión infantil de Springfield, y el ídolo de Bart.", "krusty", "ídolo"),
        L(e_f(1, "krusty_bata", "LA VIDA REAL DE KRUSTY", lado="i"), "Aunque detrás de cámaras es un desastre: malhumorado, apostador y sin ganas de trabajar.", "cámaras", "desastre"),
        L(e_f(29, "wiggum", "JEFE GORGORY", lado="d"), "El jefe Gorgory. El policía más flojo del mundo, que prefiere una dona a resolver un crimen.", "gorgory", "dona"),
        L(e_fg(29, ["policia_lou", "wiggum_dona", "policias_grupo"], "LA POLICÍA DE SPRINGFIELD"), "Y lo acompañan Lou y Eddie, sus fieles y no muy brillantes ayudantes.", "lou", "eddie"),
        L(e_f2(21, "patty_selma", "selma", "PATTY Y SELMA"), "Patty y Selma, las hermanas gemelas de Marge, que odian a Homero desde el primer día.", "patty", "gemelas"),
        L(e_f(24, "otto", "OTTO", lado="i"), "Otto, el conductor del bus escolar, más interesado en su música que en la carretera.", "otto", "bus"),
        L(e_fg(24, ["milhouse", "ralph", "nelson"], "LOS NIÑOS DE LA ESCUELA"), "En la escuela están Milhouse, el mejor amigo de Bart. Ralph, el hijo del jefe Gorgory, con sus frases inolvidables. Y Nelson, el bravucón del ja ja.", "milhouse", "nelson"),
        L(e_f(9, "edna", "EDNA KRABAPPEL", lado="i"), "Edna Krabappel, la maestra de Bart, con su famosa risa: ja.", "edna", "maestra"),
        L(e_f(24, "skinner", "DIRECTOR SKINNER", lado="d"), "Y el director Skinner, que vive con su mamá y pasa los días tratando de atrapar a Bart.", "skinner", "atrapar"),
        L(e_f(17, "tony_gordo", "TONY EL GORDO", lado="d", mood="tension"), "Y Tony el Gordo, el jefe de la mafia de Springfield, siempre con algún negocio turbio.", "tony", "mafia"),
        L(NARR(), "Y espera, porque ahora vienen los personajes más raros que ha tenido la serie.", "raros"),
    ]
    B["cap5"] = [
        L(e_cap(5, "LOS MÁS RAROS", ROSA, 14), "Capítulo cinco. Los personajes más raros.", "raros"),
        L(e_f(14, "kang", "KANG Y KODOS", lado="d", mood="misterio"), "Kang y Kodos. Dos extraterrestres babosos de un solo ojo, que aparecen en todos los especiales de Noche de Brujas.", "extraterrestres", "brujas"),
        L(e_f(14, "kang_accesorios", "'CÓMO COCINAR PARA CUARENTA HUMANOS'", lado="i", mood="misterio"), "Su accesorio más famoso es un libro de cocina: cómo cocinar para cuarenta humanos.", "cocina", "humanos"),
        L(e_f(1, "tomy_daly", "TOMY Y DALY", lado="d"), "Tomy y Daly. El gato y el ratón de la caricatura favorita de Bart y Lisa, la más violenta de la tele.", "tomy", "daly"),
        L(e_f(10, "mcbain", "MCBAIN", lado="i"), "McBain. El héroe de acción de las películas de Springfield, una parodia de los héroes duros de los ochenta.", "mcbain", "ochenta"),
        L(e_f(1, "troy_mcclure_traje", "TROY MCCLURE", lado="d"), "Troy McClure. El actor de los videos educativos: ¿te acuerdas de mí? Seguro me recuerdas de películas como…", "mcclure", "educativos"),
        L(e_f(16, "troy_mcclure_traje", "LA VOZ: PHIL HARTMAN"), "Lo hacía Phil Hartman, que apareció cincuenta y dos veces en la serie.", "hartman", "cincuenta"),
        L(e_f(14, "hans_topo", "HANS TOPO", lado="i"), "Hans Topo. El viejito al que todo le sale mal: lo atropellan, lo aplastan, le explotan cosas… y siempre vuelve.", "topo", "vuelve"),
        L(e_f(14, "disco_stu", "DISCO STU", lado="d"), "Disco Stu. Se quedó en los años setenta, con su bola de espejos, y habla de sí mismo en tercera persona.", "disco", "setenta"),
        L(e_f(1, "hombre_abeja", "EL HOMBRE ABEJA", lado="i"), "El Hombre Abeja. El comediante en disfraz de abeja del canal en español, que siempre termina en desastre.", "abeja", "desastre"),
        L(e_f(30, "fallout_boy", "EL CHICO RADIACTIVO", lado="i"), "Milhouse disfrazado del Chico Radiactivo, el ayudante del superhéroe favorito de Bart.", "radiactivo", "superhéroe"),
        L(e_f(30, "cbg", "EL SUJETO DE LAS HISTORIETAS", lado="d"), "Y uno de mis favoritos: el sujeto de las historietas. ¿Sabías que Groening lo creó para burlarse de los fans de internet que decían que cada capítulo nuevo era el peor de la historia?", "historietas", "peor"),
        L(e_titulo(30, "¡EL PEOR\nEPISODIO DE LA HISTORIA!", ROSA, fig="cbg2"), "El peor episodio de la historia.", "peor"),
    ]
    B["cap6"] = [
        L(e_cap(6, "EL DOBLAJE LATINO", NAR, 16), "Capítulo seis. El doblaje latino.", "doblaje"),
        L(e_f(16, None, "LA VOZ QUE CRECIMOS ESCUCHANDO", mov=1), "Para nosotros, en Latinoamérica, Homero tiene una sola voz: la de Humberto Vélez.", "latinoamérica", "vélez"),
        L(e_f(16, "homer_beisbol", "15 TEMPORADAS", lado="d"), "Vélez fue la voz de Homero durante las primeras quince temporadas. Y lo curioso: ni siquiera estaba entre los cientos de actores que hicieron la prueba.", "quince", "prueba"),
        L(e_f(26, "homer_capa", "FRASES INOLVIDABLES", lado="i"), "Frases como a la grande le puse Cuca, o se dice atómico, salieron de ese doblaje y se volvieron parte de nuestra cultura.", "cuca", "atómico"),
        L(e_fg(16, ["homer_clasico", "marge_s7", "bart_patineta", "lisa_saxo", "burns"], "EL ELENCO CLÁSICO"), "Y no era solo él: Nancy MacKenzie era Marge, Claudia Motta era Bart, Patricia Acevedo era Lisa, y Gabriel Chávez era el señor Burns.", "mackenzie", "chávez"),
        L(e_titulo(17, "LA HUELGA\nDE 2005", ROJO, mood="tension"), "Pero en dos mil cinco, hubo una huelga en el doblaje mexicano, y Vélez y las voces originales salieron de la serie. Más de ciento cincuenta actores de doblaje participaron en esa protesta.", "huelga", "ciento"),
        L(e_f(16, None, "TEMPORADA 16: VOCES NUEVAS", mov=2, mood="tension"), "Desde la temporada dieciséis, Homero, Bart, Lisa y Marge sonaron diferente. Y muchos fans dejaron de verla.", "dieciséis", "diferente"),
        L(e_titulo(16, "EL REGRESO", VERDE_S, sub="2021 · TEMPORADA 32", mood="epico"), "Hasta que, en dos mil veintiuno, Vélez y otras voces originales regresaron, a partir de la temporada treinta y dos.", "regresaron", "treinta"),
        L(e_f(30, "homer_funko", "AHORA ES UN PERSONAJE OFICIAL", mood="epico"), "Y en dos mil veinticinco pasó algo histórico: Humberto Vélez apareció animado, como personaje oficial, en un episodio que pasa en México.", "veinticinco", "méxico"),
        L(e_f(16, "hombre_abeja", "VÉLEZ, AHORA TAMBIÉN EL HOMBRE ABEJA", mood="epico"), "Y en ese episodio, además de interpretarse a sí mismo, le puso la voz al Hombre Abeja.", "abeja", "voz"),
        L(NARR(), "Cuéntame en los comentarios: ¿con cuál voz de Homero creciste tú? Y si te está gustando este viaje, suscríbete, que apenas vamos por la mitad.", "voz", "mitad"),
    ]
    B["cap7"] = [
        L(e_cap(7, "LOS FAMOSOS", AMARILLO, 10), "Capítulo siete. Los famosos.", "famosos"),
        L(e_f(10, None, "RÉCORD GUINNESS", mov=1), "Los Simpson tienen el récord Guinness de más estrellas invitadas en una serie de televisión.", "guinness", "invitadas"),
        L(e_barras(10, "ESTRELLAS INVITADAS", [("2016", 712), ("2020", 810), ("2024", 978), ("2026", 1098)], fig="krusty_busto"), "Mira cómo ha crecido: setecientos doce en dos mil dieciséis, ochocientos diez en dos mil veinte, y ya van más de mil noventa y ocho.", "setecientos", "noventa"),
        L(e_f(10, "lisa_libros", "LOS PRIMEROS INVITADOS", lado="d"), "Desde la primera temporada llegaron famosos, aunque al principio casi todos hacían personajes inventados. Con los años, empezaron a aparecer como ellos mismos.", "primera", "mismos"),
        L(e_f(15, "edna", "MARCIA WALLACE · 176 VECES"), "La invitada que más veces apareció fue Marcia Wallace, la voz de la maestra Edna Krabappel: ciento setenta y seis veces.", "wallace", "setenta"),
        L(e_barras(15, "LOS QUE MÁS VOLVIERON", [("Marcia Wallace", 176), ("Phil Hartman", 52)], " veces", col=ROSA), "Le sigue Phil Hartman, la voz de Troy McClure, con cincuenta y dos.", "hartman", "cincuenta"),
        L(e_f(10, "bob_cuchillo", "ACTOR SECUNDARIO BOB"), "Y el gran villano de la serie, el Actor Secundario Bob, lo hace un actor invitado: Kelsey Grammer.", "bob", "grammer"),
        L(e_f(15, "bob", "EMMYS POR SER INVITADOS"), "Y varios invitados hasta se ganaron un Emmy solo por su voz en la serie, como el mismo Kelsey Grammer, o la actriz Anne Hathaway.", "emmy", "hathaway"),
    ]
    B["cap7b"] = [
        L(e_cap("7½", "RÉCORDS Y CURIOSIDADES", CIELO, 15), "Y antes de seguir, una pausa para los récords y curiosidades más locos.", "récords", "curiosidades"),
        L(e_f(1, None, "49 CORTOS DE SEGUNDOS", mov=1), "Antes de ser serie, la familia apareció en cuarenta y nueve cortos de apenas quince a veinte segundos cada uno, entre los sketches del programa de Tracey Ullman.", "cuarenta", "segundos"),
        L(e_f(16, "burns", "HARRY SHEARER · 3 LLAMADAS", lado="d"), "Harry Shearer, la voz del señor Burns, de Flanders y del director Skinner, no quería hacer la serie. Brooks lo convenció después de tres llamadas.", "shearer", "llamadas"),
        L(e_f(22, "homer_corbata", "EL GPS CON LA VOZ DE HOMERO", lado="i"), "En dos mil once, la voz de Homero ganó un récord Guinness muy raro: la voz de GPS más descargada, con ciento veintiocho mil quinientas descargas.", "gps", "descargas"),
        L(e_barras(26, "RÉCORDS DE LOS SIMPSON", [("Me gusta en Facebook (millones, 2016)", 67.6), ("Horas seguidas de maratón en TV (2016)", 300), ("Premios People's Choice", 8)], col=CIELO, fmt=lambda v: (f"{v:.1f}".replace(".", ",") if v < 100 and v % 1 else f"{int(round(v))}")), "Fue la serie con más me gusta en Facebook, más de sesenta y siete millones. Un canal la transmitió trescientas horas seguidas. Y ganó ocho premios People's Choice, más que cualquier caricatura.", "facebook", "trescientas"),
        L(e_f(29, "bart_patineta", "'LO MÁS TONTO QUE HE VISTO'", lado="d"), "Pero no todos la amaban. En mil novecientos noventa, la primera dama de Estados Unidos, Barbara Bush, dijo que era lo más tonto que había visto en su vida.", "barbara", "tonto"),
        L(e_f(25, "milhouse_squishee", "2007: 12 KWIK-E-MARTS DE VERDAD", lado="i"), "Y en dos mil siete, para la película, una cadena de tiendas convirtió doce de sus locales en Kwik-E-Marts de verdad, con Squishees, cereal de Krusty y la Buzz Cola.", "squishees", "buzz"),
        L(e_barras(25, "LO QUE SE VENDIÓ EN UN MES", [("Latas de Buzz Cola", 960000), ("Vasos de Squishee", 1100000)], col=VERDE_S, fig="apu"), "En pocas semanas se tomaron más de novecientas sesenta mil latas de Buzz Cola, y se vendieron un millón cien mil vasos de Squishee.", "novecientas", "millón"),
        L(e_f(27, None, "NUNCA ENVEJECEN", mov=2), "Y el secreto de su éxito, según sus productores: no hay una gran historia que avance. Cada capítulo termina donde empezó, y por eso nadie envejece.", "envejece", "capítulo"),
        L(NARR(), "Y ahora sí, prepárate, porque viene el capítulo que más me pidieron: las predicciones.", "predicciones"),
    ]
    B["cap8"] = [
        L(e_cap(8, "LAS PREDICCIONES", (200, 120, 255), 12, mood="misterio"), "Capítulo ocho. Las predicciones.", "predicciones"),
        L(e_f(12, None, "¿VEN EL FUTURO?", mov=1, mood="misterio"), "Es la fama más extraña de la serie: dicen que Los Simpson predicen el futuro. Y algunos casos son escalofriantes.", "futuro", "escalofriantes"),
        L(e_f(10, "krusty_bata", "1993 A 2003", lado="d", mood="misterio"), "En mil novecientos noventa y tres, un capítulo mostró a dos magos parecidos a Siegfried y Roy, atacados por su tigre blanco. Diez años después, en dos mil tres, le pasó de verdad a Roy.", "tigre", "verdad"),
        L(e_f(9, "homer_corbata", "1998 A 2012", lado="d", mood="misterio"), "En mil novecientos noventa y ocho, Homero escribe en un tablero una ecuación. Un autor de ciencia calculó que da casi la masa del bosón de Higgs, la partícula que se confirmó en dos mil doce.", "ecuación", "higgs"),
        L(e_f(17, "familia_jakks", "1998 A 2019", mood="misterio"), "También en mil novecientos noventa y ocho, aparece un letrero: Fox, una división de Disney. En dos mil diecinueve, Disney completó la compra de Fox por setenta y un mil millones de dólares.", "disney", "millones"),
        L(e_f(29, "lisa_libros", "2000 A 2017", lado="d", mood="misterio"), "Y la más famosa: en el año dos mil, Lisa es presidenta, y dice que heredó problemas del presidente Trump. Diecisiete años después, Trump llegó a la Casa Blanca.", "presidenta", "trump"),
        L(e_f(26, "bart_patineta2", "1994 A 2007", lado="d", mood="misterio"), "En mil novecientos noventa y cuatro, un niño escribe en un aparato una nota, y el aparato la cambia sola por otra palabra. Trece años después, llegó el autocorrector a los celulares.", "autocorrector", "celulares"),
        L(e_f(29, "homer_clasico", "2008 A 2012", lado="d", mood="misterio"), "En dos mil ocho, Homero vota en una máquina que le cambia el voto. En dos mil doce, en Estados Unidos se reportó una máquina de votación que hacía algo parecido.", "vota", "máquina"),
        L(e_f(22, "lisa_saxo", "1995 A 2014", lado="d", mood="misterio"), "Y en mil novecientos noventa y cinco, un personaje habla por un reloj que funciona como teléfono. El reloj inteligente llegó casi veinte años después.", "reloj", "teléfono"),
        L(e_barras(12, "AÑOS DE ADELANTO", [("Tigre", 10), ("Autocorrector", 13), ("Bosón de Higgs", 14), ("Trump", 17), ("Reloj inteligente", 19), ("Disney + Fox", 21)], " años", col=(200, 120, 255), mood="misterio"), "Y hay más: el reloj inteligente, el autocorrector del celular… Mira cuántos años de adelanto tuvo cada una.", "reloj", "adelanto"),
        L(e_f(11, None, "¿CÓMO LO HACEN?", mov=1, mood="misterio"), "Pero, ¿cómo lo hacen? El productor Al Jean tiene una respuesta muy simple.", "jean", "simple"),
        L(e_titulo(11, "SI LANZAS SUFICIENTES\nDARDOS…", (200, 120, 255), sub="…ALGUNO DA EN EL BLANCO", mood="misterio"), "Si escribes setecientos episodios y no predices nada, eres muy malo. Si lanzas suficientes dardos, alguno da en el blanco.", "dardos", "blanco"),
        L(NARR(), "Y ojo, que lo que viene ahora es todavía más raro: las teorías conspirativas.", "teorías"),
    ]
    B["cap9"] = [
        L(e_cap(9, "TEORÍAS CONSPIRATIVAS", ROJO, 11, mood="misterio"), "Capítulo nueve. Teorías conspirativas.", "teorías"),
        L(e_f(7, None, "TEORÍA 1: HOMERO EN COMA", mov=1, mood="tension"), "La más famosa: Homero lleva en coma desde mil novecientos noventa y tres.", "coma", "noventa"),
        L(e_f(7, "homer_marge_galletas", "ABRIL DE 1993", lado="d", mood="tension"), "En un capítulo de abril de mil novecientos noventa y tres, por una broma de Bart, Homero termina en el hospital, y una máquina de dulces le cae encima.", "hospital", "máquina"),
        L(e_f(7, None, "¿NUNCA DESPERTÓ?", mov=3, mood="tension"), "Un fan en Reddit dijo que Homero nunca despertó, y que todo lo que vimos después es un sueño en su mente. Por eso nadie envejece, y por eso la serie se volvió cada vez más loca.", "despertó", "sueño"),
        L(e_titulo(11, "INTRIGANTE\nPERO FALSA", ROJO, mood="misterio"), "La teoría se hizo tan viral, que en dos mil quince el productor Al Jean salió a responder: intrigante, pero falsa.", "intrigante", "falsa"),
        L(e_f(11, "bart_ayudante", "TEORÍA 2: EL BART MUERTO", lado="i", mood="misterio"), "Otra teoría decía que existía un capítulo prohibido, donde Bart moría, guardado bajo llave. Al Jean también la desmintió.", "prohibido", "desmintió"),
        L(e_f(9, "lisa_libros", "TEORÍA 3: TODOS SON GENIOS", lado="d", mood="misterio"), "Y una de mis favoritas: que todos los Simpson son genios, pero solo Lisa decidió aprovecharlo. Marge, por ejemplo, era una alumna excelente.", "genios", "lisa"),
        L(e_f(22, "flanders", "TEORÍA 5: MAUDE FLANDERS", lado="i", mood="misterio"), "Hay hasta una teoría oscura sobre Maude, la esposa de Flanders, que nació en un foro de fans, y dice que escondía un lado muy distinto al de la vecina perfecta.", "maude", "foro"),
        L(e_f(26, None, "LA SERIE SE BURLA DE SUS FANS", mov=1, mood="misterio"), "Y lo mejor: la serie se burló de sus propias teorías. Hasta hizo un capítulo llamado Bart no está muerto, jugando con la del Bart muerto.", "burló", "muerto"),
        L(e_f(12, "homer_astronauta", "TEORÍA 4: ¿VIAJEROS DEL TIEMPO?", mood="misterio"), "Y la más loca: que los guionistas viajan en el tiempo. Aunque ellos mismos dicen que solo piensan un año adelante.", "tiempo", "año"),
        L(NARR("misterio"), "¿Tú cuál crees? Déjame en los comentarios tu teoría favorita.", "teoría", "comentarios"),
    ]
    B["cap10"] = [
        L(e_cap(10, "LA GUERRA DE LAS FIGURAS", NAR, 19, mood="epico"), "Capítulo diez. La guerra de las figuras.", "figuras"),
        L(e_f(19, None, "BARTMANÍA · 1990", mov=1, mood="epico"), "En mil novecientos noventa, la serie desató la Bartmanía. Bart estaba en todas partes: camisetas, muñecos, relojes, afiches.", "bartmanía", "camisetas"),
        L(e_barras(19, "BARTMANÍA EN NÚMEROS", [("Camisetas de Bart (1990)", 15), ("Ventas (primeros 14 meses)", 2000)], "", col=NAR, mood="epico", fmt=lambda v: f"{int(round(v)):,}".replace(",", ".") + (" millones USD" if v > 100 else " millones")), "Solo en mil novecientos noventa se vendieron unos quince millones de camisetas de Bart. Y en los primeros catorce meses, los productos de la serie vendieron dos mil millones de dólares.", "quince", "dos"),
        L(e_titulo(24, "PROHIBIDA EN\nLOS COLEGIOS", ROJO, sub="'UNDERACHIEVER… AND PROUD OF IT'"), "Una camiseta se volvió leyenda: Bart diciendo que era mal estudiante, y orgulloso de serlo. Varios colegios de Estados Unidos la prohibieron.", "colegios", "prohibieron"),
        L(e_f(20, None, "MATTEL · 1990", mov=1), "La primera línea de figuras la hizo Mattel, en mil novecientos noventa. Fue cortica: siete figuras, y tres exclusivas, que decían frases.", "mattel", "siete"),
        L(e_f(18, "homer_bolos", "PLAYMATES · WORLD OF SPRINGFIELD", lado="d"), "Luego llegó la línea más completa de la historia: World of Springfield, de Playmates, de diciembre de mil novecientos noventa y nueve a diciembre de dos mil cuatro.", "playmates", "completa"),
        L(e_fg(18, ["apu", "homer_clasico", "policia_lou"], "LA IDEA: ARMAR SPRINGFIELD EN MINIATURA"), "La idea era armar todo Springfield en miniatura, con figuras y escenarios interactivos.", "miniatura", "escenarios"),
        L(e_f2(20, "homer_ahorca_bart", "diorama_homer_infierno", "MCFARLANE TOYS"), "Después, McFarlane Toys revivió a los coleccionistas con dioramas como este: Homero ahorcando a Bart, o Homero en el infierno de las donas.", "mcfarlane", "dioramas"),
        L(e_f(30, "diorama_burns_robot", "ESCENAS DE NOCHE DE BRUJAS", lado="d", mood="misterio"), "Y escenas de los especiales de terror, como el señor Burns robot y Smithers.", "burns", "smithers"),
        L(e_f(17, "smithers_chimenea", "ESCENAS DE COLECCIÓN", lado="i"), "O pequeñas escenas como esta, de Smithers junto a sus retratos del señor Burns.", "smithers", "retratos"),
        L(e_f(15, "krusty_busto", "NECA · 25 ESTRELLAS INVITADAS"), "Para los veinticinco años de la serie, NECA sacó una línea muy especial: las veinticinco mejores estrellas invitadas, convertidas en figuras.", "neca", "veinticinco"),
        L(e_f(18, "lego_casa", "LEGO · 2014 · 2.523 PIEZAS", mov=1), "En dos mil catorce, LEGO lanzó la casa de los Simpson: dos mil quinientas veintitrés piezas, y seis minifiguras.", "lego", "piezas"),
        L(e_f(21, "lego_casa", "HASTA UN CAPÍTULO EN LEGO"), "Y la serie lo celebró en grande: en mayo de dos mil catorce emitió un capítulo completo donde Springfield era de LEGO.", "mayo", "lego"),
        L(e_f(18, "lego_kwik_e_mart", "Y EL KWIK-E-MART", mov=2), "Y después vino el Kwik-E-Mart. Hoy, esas cajas son joyas de colección.", "kwik-e-mart", "colección"),
        L(e_f(18, "homer_funko", "FUNKO POP!", lado="i"), "Y claro, también hay Funko Pop, para la vitrina.", "funko", "vitrina"),
        L(e_titulo(17, "LA GUERRA\nDE LICENCIAS", ROJO, mood="tension"), "Pero aquí viene la guerra de licencias.", "guerra", "licencias"),
        L(e_f2(17, "krusty_s7", "homer_rey_cielo", "SUPER7 · ULTIMATES", mood="tension"), "Super7 hacía las figuras más detalladas, como estas Ultimates de Krusty y Homero. Pero Super7 perdió la licencia de todo lo de Disney… y desde la compra de Fox, Los Simpson son de Disney.", "super7", "disney"),
        L(e_f(19, "familia_jakks", "JAKKS PACIFIC · HOY", mood="epico"), "Así que la licencia pasó a Jakks Pacific, que hoy hace las figuras nuevas en dos tamaños, con escenarios como la sala o el Krusty Burger.", "jakks", "tamaños"),
        L(e_f2(19, "playset_sala", "playset_krusty_burger", "LAS MÁS BUSCADAS", mood="epico"), "Y fueron tan buscadas, que en dos mil veinticinco se volvieron de las más difíciles de conseguir.", "buscadas", "conseguir"),
        L(e_linea_f(18, [("MATTEL", "1990"), ("PLAYMATES", "1999"), ("MCFARLANE", "2007"), ("LEGO", "2014"), ("SUPER7", "ULTIMATES"), ("JAKKS", "HOY")], "TREINTA AÑOS DE FIGURAS", mood="epico"), "Treinta y cinco años de figuras, y la guerra sigue.", "treinta", "guerra"),
        L(NARR(), "¿Cuál de estas tienes tú en tu colección? Si quieres alguna, las tienes en Comics Store.", "colección", "store"),
    ]
    B["cap11"] = [
        L(e_cap(11, "TOP 5 CAPÍTULOS", AMARILLO, 15, mood="top"), "Capítulo once. El top cinco de los mejores capítulos, según los usuarios de IMDb.", "top", "imdb"),
        L(e_f(15, None, "MÁS DE 800 EPISODIOS", mov=1, mood="tension"), "Elegir cinco, entre más de ochocientos episodios, parece imposible. Por eso, este top viene de las notas de miles de fans en IMDb.", "ochocientos", "imdb"),
        L(e_top(21, 5, "SÓLO SE MUDA DOS VECES", "TEMPORADA 8 · 1996", 9.2, "homer_capa"), "Número cinco: Sólo se muda dos veces. La familia se muda a otra ciudad, y el nuevo jefe de Homero es un villano al estilo James Bond, Hank Scorpio.", "cinco", "scorpio"),
        L(e_f(21, "homer_capa", "UN JEFE PERFECTO… Y MALVADO", lado="d", mood="tension"), "Lo genial es que Scorpio es el mejor jefe que Homero ha tenido: amable, generoso… mientras planea dominar el mundo detrás de él.", "scorpio", "mundo"),
        L(e_top(23, 4, "¿QUIÉN LE DISPARÓ AL SR. BURNS?", "TEMPORADA 6 · 1995", 9.2, "burns"), "Número cuatro: ¿Quién le disparó al señor Burns? Burns tapa el sol de todo Springfield… y alguien le dispara.", "cuatro", "dispara"),
        L(e_f(23, "burns_busto", "EL MISTERIO DEL VERANO", lado="i", mood="tension"), "Fue el primer gran misterio de la serie: el capítulo terminó sin decir quién fue, y los fans tuvieron que esperar todo el verano para saberlo.", "misterio", "verano"),
        L(e_top(11, 3, "LA CASITA DEL HORROR V", "TEMPORADA 6 · 1994", 9.2, "kodos"), "Número tres: el especial de Noche de Brujas número cinco, con parodias de Ray Bradbury y de El resplandor.", "tres", "resplandor"),
        L(e_top(14, 2, "EL CABO DEL MIEDO", "TEMPORADA 5 · 1993", 9.2, "bob"), "Número dos: El cabo del miedo. El Actor Secundario Bob vuelve a perseguir a Bart.", "dos", "bob"),
        L(e_f(14, "bob_cuchillo", "LOS RASTRILLOS", lado="d", mood="tension"), "Y tiene una de las bromas más famosas de la tele: Bob pisando rastrillos, uno tras otro, una y otra vez.", "rastrillos", "bromas"),
        L(e_f(15, None, "MENCIÓN: MARGE CONTRA EL MONORRIEL", mov=2, mood="tension"), "Mención especial, de nueve punto uno: Marge contra el monorriel, donde un estafador le vende a Springfield un monorriel que no necesita.", "monorriel", "estafador"),
        L(e_top(5, 1, "EL ENEMIGO DE HOMERO", "TEMPORADA 8 · 1997", 9.3, "homer_beisbol"), "Y el número uno, con nueve punto tres: El enemigo de Homero. Frank Grimes, Grimey, no soporta a Homero… y el final es de los más oscuros de la serie.", "uno", "grimes"),
        L(e_titulo(15, "NINGUNO DESPUÉS\nDE LA TEMPORADA 9", AMARILLO, mood="tension"), "Y un dato que duele: en el top veinticinco de IMDb, no hay ni un solo capítulo después de la temporada nueve.", "veinticinco", "nueve"),
    ]
    B["cap12"] = [
        L(e_cap(12, "LOS NÚMEROS", CIELO, 27, mood="epico"), "Capítulo doce. Los números de una leyenda.", "números"),
        L(e_titulo(1, "800\nEPISODIOS", AMARILLO, sub="15 DE FEBRERO DE 2026", mood="epico"), "El quince de febrero de dos mil veintiséis, Los Simpson llegaron a ochocientos episodios.", "ochocientos", "febrero"),
        L(e_f(1, "ayudante_santa", "EPISODIO 800: 'IRRATIONAL TREASURE'"), "En ese episodio, Marge lleva al perro, el Ayudante de Santa, a una exposición canina en Filadelfia… y Homero se cuela en el viaje.", "perro", "filadelfia"),
        L(e_f(10, "lenny_carl", "Y ESA MISMA NOCHE, EL 801", lado="d"), "Y esa misma noche emitieron el capítulo ochocientos uno. Dos episodios de un solo golpe.", "ochocientos", "golpe"),
        L(e_barras(15, "LOS SIMPSON EN NÚMEROS", [("Temporadas", 37), ("Premios Emmy", 37), ("Estrellas invitadas", 1098), ("Episodios", 800)], mood="epico"), "Treinta y siete temporadas, treinta y siete premios Emmy, más de ochocientos episodios, y más de mil estrellas invitadas.", "temporadas", "emmy"),
        L(e_f(1, None, "LA SERIE MÁS LARGA DE LA TV", mov=1, mood="epico"), "En dos mil dieciocho superó a Gunsmoke, y se convirtió en la serie con guion de horario estelar más larga de la historia de la televisión.", "gunsmoke", "historia"),
        L(e_f(15, None, "MEJOR SERIE DEL SIGLO XX", mov=2, mood="epico"), "La revista Time la eligió como la mejor serie del siglo veinte.", "time", "siglo"),
        L(e_f(10, None, "PELÍCULA 2: JULIO DE 2027", mov=3, mood="epico"), "Y no termina: ya está renovada hasta la temporada cuarenta, y la segunda película está anunciada para julio de dos mil veintisiete.", "cuarenta", "película"),
    ]
    B["cierre"] = [
        L(NARR("epico"), "¿Mi opinión? No hay otra serie como Los Simpson. Nos enseñó a reírnos de nosotros mismos, y lleva casi cuarenta años haciéndolo.", "opinión", "cuarenta"),
        L(e_fg(27, ["homer_clasico", "burns", "krusty_s7", "bob", "cbg"], "TODO EN UN VIDEO", mood="epico"), "Hoy vimos cómo una idea de quince minutos se volvió la serie más larga de la televisión. Conocimos a la familia, a sus vecinos, a los personajes más raros, la voz latina de Homero, sus predicciones, sus teorías, y la guerra de sus figuras.", "quince", "figuras"),
        L(e_estrellas_s("¿LA MEJOR CARICATURA DE LA HISTORIA?", 5), "¿Mi nota? Cinco de cinco.", "cinco"),
        L(e_fg(21, ["homer_clasico", "marge_s7", "bart_patineta2", "lisa_saxo", "maggie_pelea"], "GRACIAS POR VER", mood="epico"), "Gracias por acompañarme en este viaje por Springfield.", "springfield"),
        L(e_cta_s(), "Comenta SIMPSON y dime cuál es tu capítulo favorito, suscríbete y activa la campanita. ¡Nos vemos en el próximo video!", "simpson", "favorito"),
    ]
    return B

ORDEN = ("intro", "cap1", "cap2", "cap3", "cap4", "cap5", "cap6", "cap7", "cap7b", "cap8", "cap9", "cap10", "cap11", "cap12", "cierre")

def preparar(esc):
    for fn, txt, _ in esc:
        if not hasattr(fn, "mood"): fn.mood = "alegre"
        if fn.__name__ == "narrador": fn.amb = None
    return esc

def guion_yt():
    B = bloques(); esc = []
    for k in ORDEN: esc += B[k]
    esc = preparar(esc)
    re_ = [i for i, e in enumerate(esc) if e[0].__name__ in ("capitulo",) and i > 0]
    return esc, re_

def _short(gancho, tramo):
    return [gancho] + tramo + [L(e_cta_s(youtube=True), "Comenta SIMPSON, y mira la historia completa en nuestro canal de YouTube.", "simpson", "youtube")]

def guion_corto(red):
    esc, _ = guion_yt()
    if red == "tt":   # 60-90 s: las predicciones
        return preparar(_short(L(e_titulo(12, "PREDIJERON A\nTRUMP EN 2000", (200, 120, 255), fig="homer_astronauta", mood="misterio"), "Los Simpson predijeron a un presidente diecisiete años antes.", "diecisiete"),
                       _tramo(esc, "En mil novecientos noventa y tres, un capítulo", "En mil novecientos noventa y cuatro, un niño") + _tramo(esc, "Si escribes setecientos episodios", "Si escribes setecientos episodios")))
    return preparar(_short(L(e_titulo(2, "LOS INVENTÓ EN\n15 MINUTOS", AMARILLO, fig="homer_dona"), "Los Simpson se inventaron en quince minutos, en una sala de espera.", "quince"),   # fb ~2 min
                   _tramo(esc, "Pero Groening tenía miedo", "Y aquí un dato curioso")
                   + _tramo(esc, "Para nosotros, en Latinoamérica", "Pero en dos mil cinco") + _tramo(esc, "Hasta que, en dos mil veintiuno", "Y en ese episodio, además")))

def guion_ys(k):
    """4 YouTube Shorts sacados del video principal (verticales, ~50-60 s, cierran invitando al video completo)."""
    esc, _ = guion_yt()
    def por(*inicios): return [next(e for e in esc if e[1].startswith(i)) for i in inicios]
    if k == 1:   # teoría del coma
        g = L(e_titulo(7, "¿HOMERO ESTÁ\nEN COMA?", ROJO, fig="homer_clasico", mood="tension"), "¿Y si Homero lleva en coma desde mil novecientos noventa y tres?", "coma")
        cuerpo = _tramo(esc, "En un capítulo de abril de mil novecientos noventa y tres", "La teoría se hizo tan viral") + por("Y lo mejor: la serie se burló")
    elif k == 2:   # la camiseta prohibida y la guerra de figuras
        g = L(e_titulo(24, "PROHIBIERON\nESTA CAMISETA", ROJO, fig="bart_patineta2"), "Esta camiseta de Bart fue prohibida en los colegios.", "prohibida")
        t1, t2, t3 = _tramo(esc, "En mil novecientos noventa, la serie desató", "Una camiseta se volvió leyenda")
        t1 = (e_f(19, "bartman", "BARTMANÍA · 1990", mood="epico"),) + tuple(t1[1:])
        t2 = (e_titulo(19, "15 MILLONES\nDE CAMISETAS", NAR, sub="US$2.000 MILLONES EN 14 MESES", fig="bart_ayudante", mood="epico"),) + tuple(t2[1:])
        cuerpo = [t1, t2, t3] + _tramo(esc, "Pero aquí viene la guerra de licencias", "Así que la licencia pasó a Jakks")
    elif k == 3:   # top 5 IMDb
        g = L(e_titulo(15, "EL MEJOR CAPÍTULO\nDE LOS SIMPSON", AMARILLO, fig="homer_beisbol", mood="top"), "Este es el mejor capítulo de Los Simpson, según miles de fans.", "mejor")
        cuerpo = por("Número cinco", "Número cuatro", "Número tres", "Número dos", "Y el número uno")
    else:   # dónde queda Springfield
        g = L(e_titulo(13, "SPRINGFIELD\nSÍ EXISTE", VERDE_S, fig="flanders_saluda"), "Springfield sí existe, y Groening tardó veinticinco años en decir cuál es.", "existe")
        cuerpo = _tramo(esc, "Durante décadas, la serie escondió", "Pero Groening le firmó una placa")
    return preparar(_short(g, cuerpo))

if __name__ == "__main__":
    v = sys.argv[1]; out = sys.argv[2]
    if v == "yt": esc, re_ = guion_yt()
    elif v.startswith("ys"): esc, re_ = guion_ys(int(v[2:])), None
    else: esc, re_ = guion_corto(v), None
    if os.environ.get("SOLO"):   # SOLO=cap3 A render de un bloque para revisar
        esc = preparar(bloques()[os.environ["SOLO"]]); re_ = None
    if os.environ.get("CONTAR"):
        print(v, len(esc), "escenas", sum(len(e[1].split()) for e in esc), "palabras"); sys.exit()
    if os.environ.get("HOJA"):
        tiles = []
        for fn, txt, cl in esc:
            fr = fn(1.8, 4.0).convert("RGB"); tiles.append(fr.resize((fr.width // 5, fr.height // 5)))
        tw, th = tiles[0].size; cols = 8 if tw < th else 6; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (tw * cols, th * rows))
        for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * tw, (i // cols) * th))
        sh.save(out); print("hoja", len(tiles)); sys.exit()
    render(esc, out, regancho_idx=re_, musica="sitcom", pron=PRON, estilo="neon", colores=COLORES,
           formato="horizontal" if lib.HORIZONTAL else "vertical", y_sub=250)
