"""Efectos de PODER por personaje para las figuras (humo, rayos, fuego, energía) + explosiones y nave que llega.
Uso: import poderes; poderes.activar()  → envuelve teoria_figuras.figura (y las copias importadas) para que cada figura
lleve su efecto según el prefijo de su nombre (thor_*, doom_*, wanda_*…). Sin dibujar personajes: solo luz y partículas.
Todo barato: sprites cacheados, rayos en capa a 1/3 de tamaño."""
import math, random, sys
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter
import teoria_figuras as TF
from teoria_figuras import W, H, glow, place, flash
from lib import clamp

# tipo de efecto y colores por prefijo del nombre de la figura
PODER = {
    "thor": ("rayos", (140, 200, 255)), "doom": ("humo", (60, 255, 120)), "doom_blanco": ("humo", (235, 240, 255)),
    "doom_emperador": ("humo", (240, 240, 255)), "wanda": ("humo", (255, 40, 70)), "redhulk": ("humo", (255, 70, 30)),
    "hulk": ("humo", (90, 255, 70)), "antorcha": ("fuego", (255, 140, 30)), "capmarvel": ("energia", (255, 200, 60)),
    "shangchi": ("energia", (255, 220, 60)), "ciclope": ("energia", (255, 50, 60)), "sue": ("burbuja", (130, 210, 255)),
    "strange": ("chispas", (255, 160, 40)), "gambit": ("chispas", (255, 70, 200)), "nightcrawler": ("humo", (120, 80, 255)),
    "magneto": ("energia", (235, 60, 200)), "xavier": ("ondas", (170, 120, 255)), "antman": ("chispas", (255, 60, 60)),
    "namor": ("humo", (40, 200, 230)), "talokan": ("humo", (40, 200, 230)), "loki": ("humo", (120, 255, 60)),
    "iron": ("energia", (120, 220, 255)), "steve": ("rayos", (140, 200, 255)), "deadpool": ("chispas", (255, 40, 60)),
    "wolverine": ("chispas", (255, 220, 60)), "spidey": ("chispas", (255, 60, 60)), "reed": ("ondas", (60, 210, 255)),
    "cosa": ("humo", (255, 150, 60)), "mistica": ("humo", (60, 170, 255)), "guardianes": ("chispas", (255, 150, 60)),
    "cap": ("energia", (90, 160, 255)), "sam": ("energia", (90, 160, 255)), "peggy": (None, None),
    # Battleworld (28-dic-2026)
    "craneo": ("humo", (230, 40, 40)), "miles": ("energia", (90, 170, 255)), "venom": ("humo", (40, 40, 60)),
    "apocalipsis": ("energia", (80, 140, 255)), "shehulk": ("humo", (90, 255, 120)), "panther": ("energia", (170, 110, 255)),
    "sinister": ("humo", (220, 30, 60)), "ultron": ("energia", (255, 50, 50)), "thanos": ("energia", (255, 200, 60)),
    "gwen": ("chispas", (255, 120, 220)), "zombi": ("humo", (120, 255, 80)), "blackbolt": ("ondas", (200, 210, 255)), "khonshu": ("ondas", (230, 230, 255)), "molecula": ("energia", (230, 60, 230)), "hyperion": ("energia", (255, 210, 60)), "knowhere": (None, None), "britania": ("energia", (90, 140, 255)),
    # Harry Potter (24-dic-2026)
    "harry": ("chispas", (255, 200, 80)), "ron": ("chispas", (255, 140, 60)), "hermione": ("chispas", (255, 220, 140)),
    "trio": ("chispas", (255, 200, 80)), "dumbledore": ("ondas", (200, 170, 255)), "mcgonagall": ("chispas", (80, 230, 140)),
    "snape": ("humo", (90, 110, 130)), "voldemort": ("humo", (60, 255, 120)), "draco": ("humo", (90, 220, 140)),
    "quirrell": ("humo", (150, 80, 220)), "hagrid": ("fuego", (255, 160, 60)), "ollivander": ("chispas", (255, 230, 170)),
    "fluffy": ("humo", (120, 90, 70)), "hedwig": (None, None), "varita": ("chispas", (255, 230, 170)), "varitas": (None, None),
}

def poder_de(nombre):
    p = nombre.split("_")
    return PODER.get("_".join(p[:2])) or PODER.get(p[0]) or (None, None)

@lru_cache(maxsize=64)
def _bola(r, col, a):
    s = int(r * 4); L = Image.new("RGBA", (s, s), tuple(col) + (0,)); d = ImageDraw.Draw(L)
    d.ellipse((s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r), fill=tuple(col) + (a,))
    return L.filter(ImageFilter.GaussianBlur(r * .45))

def humo(c, t, cx, pie, h, col, n=22, seed=1, fuerza=1.):
    """Volutas de humo que suben por los lados de la figura y se abren (no una mancha)."""
    rng = random.Random(seed)
    for i in range(n):
        ph = rng.random(); vel = .16 + rng.random() * .14; u = (t * vel + ph) % 1.
        lado = -1 if i % 2 else 1
        x = cx + lado * h * (.12 + .22 * rng.random()) + math.sin(t * 1.7 + i * 1.3) * h * .05 * (1 + u)
        y = pie - h * .05 - u * h * 1.0
        r = h * (.05 + .10 * u); a = min(110, int(110 * fuerza * math.sin(math.pi * u) ** 1.5))
        if a > 6: place(c, _bola(64, tuple(col), 160), x, y, scale=r / 64, alpha=a / 160)

def rayos(c, t, cx, pie, h, col, seed=3):
    """Relámpagos que nacen alrededor de la figura y parpadean."""
    k = int(t * 12); rng = random.Random(seed * 999 + k)
    if rng.random() < .35: return
    s = 3; L = Image.new("RGBA", (W // s, H // s), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for _ in range(rng.randint(2, 4)):
        x, y = (cx + (rng.random() - .5) * h * .5) / s, (pie - h * (.55 + rng.random() * .4)) / s
        ang = rng.uniform(0, 6.28); pts = [(x, y)]
        for j in range(9):
            ang += rng.uniform(-.8, .8); x += math.cos(ang) * h * .05 / s; y += math.sin(ang) * h * .05 / s; pts.append((x, y))
        d.line(pts, fill=tuple(col) + (255,), width=3); d.line(pts, fill=(255, 255, 255, 255), width=1)
    G = L.filter(ImageFilter.GaussianBlur(4)); G.alpha_composite(L)
    c.alpha_composite(G.resize((W, H), Image.BILINEAR))
    glow(c, cx, pie - h * .6, h * .5, col, 60)

def fuego(c, t, cx, pie, h, col):
    humo(c, t * 2.2, cx, pie, h * .9, col, n=24, seed=5, fuerza=1.3)
    humo(c, t * 2.6 + .3, cx, pie, h * .6, (255, 230, 120), n=10, seed=9, fuerza=1.)

def energia(c, t, cx, pie, h, col):
    for i in range(3):   # anillos que suben y se abren
        u = (t * .45 + i / 3) % 1.; r = h * (.25 + .35 * u); y = pie - h * (.15 + .7 * u)
        L = Image.new("RGBA", (int(r * 2 + 20), int(r * .6 + 20)), (0, 0, 0, 0))
        ImageDraw.Draw(L).ellipse((10, 10, L.width - 10, L.height - 10), outline=tuple(col) + (int(200 * (1 - u)),), width=4)
        place(c, L.filter(ImageFilter.GaussianBlur(2)), cx, y)
    glow(c, cx, pie - h * .5, h * .45, col, 55 + int(25 * math.sin(t * 6)))

def chispas(c, t, cx, pie, h, col, n=26, seed=7):
    rng = random.Random(seed); d = ImageDraw.Draw(c)
    for i in range(n):
        ph = rng.random(); u = (t * (.3 + rng.random() * .3) + ph) % 1.
        ang = rng.uniform(0, 6.28); rr = h * (.25 + .45 * u)
        x = cx + math.cos(ang + t * .6) * rr * .6; y = pie - h * .5 + math.sin(ang + t * .6) * rr * .7
        s = 2 + 4 * (1 - u); a = int(230 * (1 - u))
        d.ellipse((x - s, y - s, x + s, y + s), fill=tuple(col) + (a,))
    glow(c, cx, pie - h * .5, h * .4, col, 45)

def ondas(c, t, cx, pie, h, col):
    for i in range(3):
        u = (t * .5 + i / 3) % 1.; r = h * (.2 + .5 * u)
        L = Image.new("RGBA", (int(r * 2 + 20),) * 2, (0, 0, 0, 0))
        ImageDraw.Draw(L).ellipse((10, 10, L.width - 10, L.height - 10), outline=tuple(col) + (int(170 * (1 - u)),), width=5)
        place(c, L, cx, pie - h * .75)

def burbuja(c, t, cx, pie, h, col):
    r = h * .55; L = Image.new("RGBA", (int(r * 2 + 30),) * 2, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    a = 90 + int(40 * math.sin(t * 3))
    d.ellipse((15, 15, L.width - 15, L.height - 15), outline=tuple(col) + (a + 60,), width=6, fill=tuple(col) + (28,))
    place(c, L.filter(ImageFilter.GaussianBlur(2)), cx, pie - h * .5)

ATRAS = {"humo": humo, "fuego": fuego, "energia": energia, "ondas": ondas}
DELANTE = {"rayos": rayos, "chispas": chispas, "burbuja": burbuja}

_orig = TF.figura
def figura(c, nombre, x, pie, h, t, *a, **k):
    tipo, col = poder_de(nombre)
    alpha = k.get("alpha", 1.); entra = clamp((t - k.get("retraso", 0.)) / .6)
    on = tipo and alpha > .4 and entra > .2 and h > 250
    if on and tipo in ATRAS: ATRAS[tipo](c, t, x, pie, h, col)
    _orig(c, nombre, x, pie, h, t, *a, **k)
    if on and tipo in DELANTE: DELANTE[tipo](c, t, x, pie, h, col)
    if on and tipo in ("humo", "fuego"): humo(c, t + 3.1, x, pie, h * .5, col, n=6, seed=21, fuerza=.5)

@lru_cache(maxsize=64)
def _glow_sprite(r, col, a):
    """Halo sin bordes cuadrados (el original recortaba el desenfoque)."""
    s = int(r * 3.6); L = Image.new("RGBA", (s, s), tuple(col) + (0,)); c = s / 2
    ImageDraw.Draw(L).ellipse((c - r, c - r, c + r, c + r), fill=tuple(col) + (a,))
    return L.resize((s // 4, s // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(max(1, r * .14))).resize((s, s), Image.BILINEAR)

def activar():
    """Reemplaza `figura` en teoria_figuras y en todos los módulos que ya la importaron."""
    TF._glow_sprite = _glow_sprite
    for m in list(sys.modules.values()):
        if m is not None and getattr(m, "figura", None) is _orig: setattr(m, "figura", figura)

# ------------------------------------------------------------------ explosión de mundos
def explosion(c, t, cx, cy, t0=.3, col=(255, 200, 120), escala=1.):
    u = t - t0
    if u < 0: return
    k = clamp(u / 1.4)
    for i, (rmax, w, cc) in enumerate(((W * .55, 18, (255, 255, 255)), (W * .75, 10, col), (W * .95, 6, (255, 120, 60)))):
        r = rmax * escala * (1 - (1 - k) ** 3) * (1 - i * .1); a = int(230 * (1 - k))
        if r < 4 or a <= 0: continue
        L = Image.new("RGBA", (int(r * 2 + 40), int(r * .9 + 40)), (0, 0, 0, 0))
        ImageDraw.Draw(L).ellipse((20, 20, L.width - 20, L.height - 20), outline=cc + (a,), width=w)
        place(c, L.filter(ImageFilter.GaussianBlur(9)), cx, cy)
    glow(c, cx, cy, W * .25 * escala * (1 + k), col, int(220 * (1 - k)))
    rng = random.Random(11); d = ImageDraw.Draw(c)
    for i in range(70):   # escombros
        ang = rng.uniform(0, 6.28); v = rng.uniform(.3, 1.) * W * .6 * escala
        x = cx + math.cos(ang) * v * k; y = cy + math.sin(ang) * v * k * .7; s = rng.uniform(2, 7) * (1 - k * .5)
        d.ellipse((x - s, y - s, x + s, y + s), fill=(255, rng.randint(140, 230), 80, int(255 * (1 - k))))
    if u < .25: c.alpha_composite(Image.new("RGBA", (W, H), (255, 245, 230, int(230 * (1 - u / .25)))))

# ------------------------------------------------------------------ nave genérica que cae (sin logos)
@lru_cache(maxsize=4)
def _nave(s):
    k = 3; w, h = int(s * 2.4 * k), int(s * k); L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(w * .3, h * .08), (w * .55, h * .0), (w * .48, h * .3)], fill=(170, 170, 180, 255))      # aleta superior
    d.polygon([(w * .3, h * .92), (w * .55, h * 1.), (w * .48, h * .7)], fill=(150, 150, 160, 255))      # aleta inferior
    d.rounded_rectangle((w * .08, h * .26, w * .8, h * .74), radius=int(h * .24), fill=(232, 232, 238, 255), outline=(80, 80, 95, 255), width=k * 2)
    d.polygon([(w * .7, h * .26), (w * .99, h * .5), (w * .7, h * .74)], fill=(232, 232, 238, 255))      # nariz
    d.polygon([(w * .7, h * .34), (w * .9, h * .5), (w * .7, h * .5)], fill=(40, 70, 110, 255))           # cabina
    d.rectangle((w * .14, h * .47, w * .72, h * .53), fill=(255, 140, 40, 255))                           # franja genérica
    for yy in (.36, .64): d.rounded_rectangle((w * .0, h * yy - h * .08, w * .1, h * yy + h * .08), radius=int(h * .06), fill=(90, 90, 100, 255))
    L = L.resize((w // k, h // k), Image.LANCZOS)
    G = Image.new("RGBA", L.size, (120, 220, 255, 0)); ImageDraw.Draw(G).ellipse((0, L.height * .25, L.width * .14, L.height * .75), fill=(120, 220, 255, 220))
    G = G.filter(ImageFilter.GaussianBlur(6)); G.alpha_composite(L); return G

def nave_cayendo(c, t, d, x0, y0, x1, y1, s=140):
    """Nave que entra en la atmósfera con estela de fuego, de (x0,y0) a (x1,y1)."""
    u = clamp(t / max(.1, d)); x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u ** 1.4
    ang = math.degrees(math.atan2(-(y1 - y0), x1 - x0))
    for i in range(22):   # estela de fuego
        v = i / 22; xx = x - (x1 - x0) * .025 * i; yy = y - (y1 - y0) * .025 * i * (.6 + u)
        place(c, _bola(64, (255, 230 - i * 7, 90 - i * 3), 200), xx, yy, scale=s * (1.1 - .035 * i) / 64, alpha=(1 - v))
    glow(c, x, y, s * 1.3, (255, 170, 60), 160)
    place(c, _nave(s), x, y, rot=ang)
