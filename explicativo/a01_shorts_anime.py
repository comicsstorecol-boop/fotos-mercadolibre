"""Comics Store · Shorts de ANIME (línea anime, experimento 24 shorts) — día 1.
Figuras = fotos de productos de Fernando recortadas (FIG_DIR), contorno neón del color del personaje.
Nada de imágenes del anime ni personajes dibujados: solo figuras, escenarios y animaciones de código.
Uso: python3 a01_shorts_anime.py 1..6 salida.mp4   (CONTAR=1 → palabras; HOJA=1 → hoja de contacto)"""
import os, sys, math, json
os.environ.setdefault("FIG_DIR", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "biblioteca", "figuras", "anime", "_todas"))
os.environ["VOZ_MODO"] = "clonada"; os.environ["VOZ_ACENTO"] = "es-419"   # ORDEN FIJA: voz B (Alex + Fernando), latino
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from teoria_figuras import *
import teoria_figuras as TF
from motor import render
from compositor import fondo as _fondo_bib

def base(t, d, pal, foto=None):
    """Fondo: foto de la biblioteca (ChatGPT de Fernando) con acercamiento lento, o cosmos de código."""
    if not foto: return cosmos(t, pal)
    im = _fondo_bib(foto); k = 1.0 + .07 * min(1, t / max(d, .1)); w, h = int(W * k), int(H * k)
    z = im.resize((w, h), Image.BILINEAR); x0, y0 = (w - W) // 2, (h - H) // 2
    return z.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")

# ---------------------------------------------------------------- colores de figura y escenarios de código
COLOR_FIG.update({"naruto": (255, 140, 30), "luffy": (255, 60, 60), "zoro": (60, 255, 120), "shanks": (255, 40, 40),
                  "zenitsu": (255, 220, 40), "tanjiro": (40, 230, 190), "nezuko": (255, 120, 190), "shinobu": (170, 90, 255),
                  "muzan": (255, 30, 60), "dbz": (255, 200, 40)})
TF.PALETAS.update({"ninja": [(0, (30, 10, 4)), (.55, (110, 40, 10)), (1, (14, 6, 4))],
                   "mar": [(0, (2, 14, 30)), (.55, (8, 50, 90)), (1, (2, 8, 18))],
                   "sangre": [(0, (20, 0, 6)), (.55, (70, 6, 24)), (1, (8, 0, 4))],
                   "castillo": [(0, (14, 4, 26)), (.55, (60, 14, 50)), (1, (8, 2, 14))],
                   "saiyajin": [(0, (24, 14, 2)), (.55, (90, 60, 10)), (1, (10, 6, 2))]})
TF.NEB.update({"ninja": [NARANJA, ROJO, ORO], "mar": [AZUL, (40, 230, 190), ROJO], "sangre": [ROJO, MORADO, (255, 30, 60)],
               "castillo": [MORADO, ROJO, NARANJA], "saiyajin": [ORO, AZUL, NARANJA]})
COLOR_FULL = {"goku_ssj4": (255, 40, 60), "goku_ssj3": (255, 200, 40), "goku_ssj": (255, 200, 40), "goku_blue": (60, 200, 255), "goku_god": (255, 40, 90),
    "goku_ultra": (210, 225, 255), "goku_nino": (255, 140, 30), "goku": (255, 140, 30), "vegeta_blue": (60, 200, 255), "vegeta_ssj": (255, 200, 40), "vegeta": (60, 110, 255),
    "luffy_gear5": (240, 240, 255), "luffy": (255, 60, 60), "zoro": (60, 255, 120), "tanjiro": (40, 230, 190), "nezuko": (255, 120, 190), "zenitsu": (255, 220, 40),
    "inosuke": (120, 170, 255), "shinobu": (170, 90, 255), "giyu": (230, 80, 120), "muzan": (255, 30, 60), "kokushibo": (170, 60, 255), "akaza": (255, 80, 160),
    "zohakuten": (190, 120, 255), "gyutaro": (120, 255, 80), "itadori": (255, 70, 70), "gojo": (120, 190, 255), "naruto": (255, 140, 30), "kakashi": (80, 170, 255),
    "hashirama": (60, 255, 120), "madara": (255, 40, 40), "sasuke": (160, 90, 255)}
_cd0 = TF.color_de
def color_de(n, defecto=VERDE):
    for k in sorted(COLOR_FULL, key=len, reverse=True):
        if n.startswith(k): return COLOR_FULL[k]
    return _cd0(n, defecto)
TF.color_de = color_de
FH = 1180; PISO = 1760

def h_fit(fig, h, maxw):
    im = Image.open(os.path.join(TF.FIG_DIR, fig + ".png")); return min(h, maxw * im.height / im.width)

def S_(n, f): f.__name__ = n; return f

def e_fig(fig, chip_txt=None, pal="mistico", entra="pop", efecto="mandala", sacude=False, flip=False, foto=None):
    def f(t, d):
        col = color_de(fig); c = base(t, d, pal, foto)
        if foto: pass
        elif efecto == "mandala": mandala(c, W / 2, 950, 430, t, col, .4)
        elif efecto == "hilos": hilos(c, W / 2, 700, t, col, n=30)
        figura(c, fig, W / 2, PISO, h_fit(fig, FH, W * .86), t, entra, flip=flip)
        particulas(c, t, col, n=30)
        if chip_txt: chip(c, chip_txt, W / 2, 1840, col, 44, eo(pr(t, .5, .3)))
        flash(c, t, .15); c = zoom(c, t, d, 1.08, 1.0)
        return shake(c, t, 14) if sacude else c
    return S_("fig", f)

def e_dos(a, b, chip_txt=None, pal="mistico", vs=False, chip_col=None, foto=None):
    def f(t, d):
        c = base(t, d, pal, foto); hc = min(h_fit(a, FH * .8, W * .48), h_fit(b, FH * .8, W * .48))
        figura(c, a, W * .28, PISO, hc, t, "izq"); figura(c, b, W * .72, PISO, hc, t, "der", retraso=.15)
        if vs: texto(c, "VS", W / 2, 760, 150, (255, 255, 255), alpha=eo(pr(t, .3, .3)), glow_col=color_de(b)); rayos_velocidad(c, t, color_de(a))
        if chip_txt: chip(c, chip_txt, W / 2, 1840, chip_col or color_de(a), 42, eo(pr(t, .6, .3)))
        return zoom(c, t, d, 1.0, 1.07)
    return S_("dos", f)

def e_grupo(figs, chip_txt=None, pal="mistico", chip_col=ORO, foto=None):
    def f(t, d):
        c = base(t, d, pal, foto); n = len(figs); m = .2; mw = W * (1 - 2 * m) / max(1, n - 1) * 1.2
        hc = min(h_fit(fg, 640, mw) for fg in figs)
        for i, fg in enumerate(figs):
            x = W * (m + (1 - 2 * m) * i / max(1, n - 1))
            figura(c, fg, x, PISO - (0 if i % 2 == 0 else 60), hc, t, "sube", retraso=i * .12)
        if chip_txt: chip(c, chip_txt, W / 2, 1840, chip_col, 42, eo(pr(t, .6, .3)))
        return zoom(c, t, d, 1.0, 1.06)
    return S_("grupo", f)

def e_impacto(txt, col=ROJO, pal="sangre", fig=None, sub=None, foto=None):
    def f(t, d):
        c = base(t, d, pal, foto) if foto else cosmos(t, pal, velocidad=2)
        if not foto: mandala(c, W / 2, 900, 460, t, col, .35); particulas(c, t, col, n=35)
        if fig: figura(c, fig, W / 2, PISO + 200, h_fit(fig, FH, W * .9), t, "sube", alpha=.55)
        rayos_velocidad(c, t, col, .7); L = txt.split("\n")
        for i, ln in enumerate(L):
            k = eb(pr(t, .05 + i * .15, .4)); fs = min(120, int((W - 140) / (len(ln) * .62))); texto(c, ln, W / 2, 900 + (i - (len(L) - 1) / 2) * 170, int(fs * max(.05, k)), (255, 255, 255), glow_col=col, stroke=8)
        if sub: chip(c, sub, W / 2, 1300, col, 44, eo(pr(t, .6, .4)))
        flash(c, t, .2, col, 150); return shake(c, t, 16)
    return S_("impacto", f)

def e_contador(valor, etiqueta, col=ORO, pal="mistico", fig=None, prefijo="", sufijo="", chip_txt=None, foto=None):
    """Cifra que sube como contador (dato verificado) con la figura atrás."""
    def f(t, d):
        c = base(t, d, pal, foto)
        if fig: figura(c, fig, W / 2, 1880, h_fit(fig, 760, W * .8), t, "sube", alpha=.6, reflejo=False)
        u = eo(pr(t, .15, 1.3)); v = int(round(valor * u))
        glow(c, W / 2, 760, 380, col, 60 if foto else 90)
        texto(c, f"{prefijo}{v:,}{sufijo}".replace(",", "."), W / 2, 760, 190, (255, 255, 255), glow_col=col, stroke=9)
        texto(c, etiqueta, W / 2, 920, 64, col, alpha=eo(pr(t, .4, .3)), stroke=5)
        if chip_txt: chip(c, chip_txt, W / 2, 1840, col, 42, eo(pr(t, .7, .3)))
        return zoom(c, t, d, 1.0, 1.06)
    return S_("contador", f)

def e_calendario(dia, mes, chip_txt=None, col=NARANJA, pal="mistico", fig=None, foto=None):
    def f(t, d):
        c = base(t, d, pal, foto)
        if fig: figura(c, fig, W / 2, 1880, h_fit(fig, 700, W * .8), t, "sube", alpha=.55, reflejo=False)
        bw, bh = 560, 620; L = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); dd = ImageDraw.Draw(L)
        dd.rounded_rectangle((4, 4, bw - 5, bh - 5), 40, fill=(245, 245, 250, 255), outline=col + (255,), width=10)
        dd.rounded_rectangle((4, 4, bw - 5, 170), 40, fill=col + (255,)); dd.rectangle((4, 120, bw - 5, 170), fill=col + (255,))
        dd.text((bw / 2, 90), mes, font=F(84), fill=(255, 255, 255, 255), anchor="mm")
        dd.text((bw / 2, 400), dia, font=F(230 if len(dia) <= 2 else 150), fill=(25, 25, 35, 255), anchor="mm")
        for k in (0, 1): dd.ellipse((bw * (.3 + .4 * k) - 22, -6, bw * (.3 + .4 * k) + 22, 38), fill=(60, 60, 70, 255))
        glow(c, W / 2, 800, 420, col, 100)
        place(c, L, W / 2, 800, scale=.6 + .4 * eb(pr(t, .05, .5)), rot=math.sin(t * 2) * 2)
        if chip_txt: chip(c, chip_txt, W / 2, 1260, col, 44, eo(pr(t, .6, .3)))
        return zoom(c, t, d, 1.0, 1.06)
    return S_("calendario", f)

def e_ranking(items, foco=None, titulo=None, pal="ninja", fig=None, foto=None):
    """Barras de poder animadas: items=[(nombre, valor 0-100, color)]; foco = índice que brilla."""
    def f(t, d):
        c = base(t, d, pal, foto)
        if fig: figura(c, fig, W * .79, 1900, h_fit(fig, 940, W * .44), t, "der", alpha=.9, reflejo=False)
        if titulo: texto(c, titulo, W / 2, 520, 70, (255, 255, 255), alpha=eo(pr(t, .05, .3)), glow_col=ORO)
        dd = ImageDraw.Draw(c); x0, y0, bw, bh, gap = 80, 640, 500, 74, 128
        for i, (nom, val, col) in enumerate(items):
            u = eo(pr(t, .2 + i * .18, .7)); y = y0 + i * gap; a = 255 if (foco is None or foco == i) else 120
            dd.text((x0, y - 6), nom, font=F(44), fill=(255, 255, 255, a), anchor="ls")
            dd.rounded_rectangle((x0, y + 8, x0 + bw, y + 8 + bh * .55), 20, fill=(255, 255, 255, 40))
            if u > 0:
                dd.rounded_rectangle((x0, y + 8, x0 + bw * val / 100 * u, y + 8 + bh * .55), 20, fill=col + (a,))
                if foco == i: glow(c, x0 + bw * val / 100 * u, y + 28, 60, col, 160)
        return zoom(c, t, d, 1.0, 1.04)
    return S_("ranking", f)

def e_lunas(fase=0, chip_txt=None):
    """12 lunas en código: fila de 6 superiores (rojo) y 6 inferiores. fase 1 = se separan, 2 = purga (se apagan menos 1), 3 = solo una."""
    def f(t, d):
        c = cosmos(t, "sangre"); dd = ImageDraw.Draw(c); r = 62
        for fila, (y, col) in enumerate(((720, (255, 40, 70)), (1060, (170, 90, 255)))):
            if fase >= 1: texto(c, "SUPERIORES" if fila == 0 else "INFERIORES", W / 2, y - 120, 50, col, alpha=eo(pr(t, .3, .3)))
            for i in range(6):
                x = W / 2 + (i - 2.5) * 165; u = eb(pr(t, .05 + (fila * 6 + i) * .07, .4))
                if u <= 0: continue
                vivo = 1.
                if fase >= 2 and fila == 1 and i != 0: vivo = 1 - eo(pr(t, 1.0 + i * .15, .4))
                rr = r * u; glow(c, x, y, rr * 1.9, col, int(150 * vivo))
                dd.ellipse((x - rr, y - rr, x + rr, y + rr), fill=mix(col, (255, 255, 255), .35 * vivo) + (int(60 + 195 * vivo),))
                dd.ellipse((x - rr + rr * .45, y - rr - rr * .1, x + rr + rr * .45, y + rr - rr * .1), fill=(20, 0, 8, int(200 * u)))   # creciente
                dd.text((x - rr * .25, y), str(i + 1), font=F(max(1, int(44 * u))), fill=(255, 255, 255, int(255 * max(.35, vivo))), anchor="mm")
                if fase >= 2 and fila == 1 and i != 0 and vivo < .6:
                    dd.line([(x - rr, y - rr), (x + rr, y + rr)], fill=(255, 30, 50, 255), width=10); dd.line([(x + rr, y - rr), (x - rr, y + rr)], fill=(255, 30, 50, 255), width=10)
                if fase >= 3 and fila == 1 and i == 0: glow(c, x, y, 140, (255, 230, 255), int(120 + 80 * math.sin(t * 6)))
        figura(c, "muzan", W / 2, 1880, 560, t, "sube", alpha=.75, reflejo=False)
        if chip_txt: chip(c, chip_txt, W / 2, 1840, ROJO, 42, eo(pr(t, .6, .3)))
        return zoom(c, t, d, 1.0, 1.05)
    return S_("lunas", f)

def e_trilogia(chip_txt=None):
    def f(t, d):
        c = cosmos(t, "castillo"); dd = ImageDraw.Draw(c)
        for i, (nom, est, col) in enumerate((("PARTE 1", "2025", (40, 230, 190)), ("PARTE 2", "¿2027?", MORADO), ("PARTE 3", "?", ROJO))):
            u = eb(pr(t, .1 + i * .3, .45)); x = W / 2 + (i - 1) * 320; y = 820
            if u <= 0: continue
            bw, bh = 280 * u, 420 * u; glow(c, x, y, 220 * u, col, 110)
            dd.rounded_rectangle((x - bw / 2, y - bh / 2, x + bw / 2, y + bh / 2), 26, fill=(14, 8, 24, 235), outline=col + (255,), width=8)
            if u > .9:
                dd.text((x, y - 60), nom, font=F(48), fill=(255, 255, 255, 255), anchor="mm"); dd.text((x, y + 60), est, font=F(58), fill=col + (255,), anchor="mm")
        figura(c, "tanjiro_guardia", W / 2, 1880, 640, t, "sube", alpha=.8, reflejo=False)
        if chip_txt: chip(c, chip_txt, W / 2, 1840, MORADO, 42, eo(pr(t, .9, .3)))
        return zoom(c, t, d, 1.0, 1.05)
    return S_("trilogia", f)

def e_castillo(fig=None, chip_txt=None):
    """Escenario en código del castillo imposible: rejilla de escaleras y faroles rojos que giran en perspectiva."""
    def f(t, d):
        c = cosmos(t, "castillo", velocidad=.5); dd = ImageDraw.Draw(c); cx, cy = W / 2, 760
        for k in range(14):
            z = ((k / 14 + t * .06) % 1); s = 80 + z ** 2 * 1500; a = int(40 + 180 * z)
            dd.rectangle((cx - s, cy - s * .7, cx + s, cy + s * .7), outline=(200, 120, 255, a), width=max(2, int(6 * z)))
            for j in range(4):
                ang = j * math.pi / 2 + t * .3 + k; lx, ly = cx + math.cos(ang) * s, cy + math.sin(ang) * s * .7
                glow(c, lx, ly, 30 + 50 * z, (255, 60, 40), int(a * .8)); dd.ellipse((lx - 8 - 14 * z, ly - 12 - 20 * z, lx + 8 + 14 * z, ly + 12 + 20 * z), fill=(255, 90, 50, a))
        if fig: figura(c, fig, W / 2, PISO, h_fit(fig, FH * .9, W * .8), t, "pop")
        if chip_txt: chip(c, chip_txt, W / 2, 1840, MORADO, 42, eo(pr(t, .5, .3)))
        return zoom(c, t, d, 1.0, 1.06)
    return S_("castillo", f)

def e_gear(n, chip_txt, col, fig="luffy_golpe", foto=None):
    """Número de gear gigante con engranaje girando (código) y Luffy al lado."""
    def f(t, d):
        c = base(t, d, "mar", foto); dd = ImageDraw.Draw(c); cx, cy, R = W * .3, 760, 230
        ang = t * (1.2 + n * .5); pts = []
        for i in range(24):
            a = ang + i * math.pi / 12; rr = R if i % 2 == 0 else R * .82; pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
        glow(c, cx, cy, R * 1.4, col, 120); dd.polygon(pts, fill=col + (230,)); dd.ellipse((cx - R * .55, cy - R * .55, cx + R * .55, cy + R * .55), fill=(10, 14, 30, 255))
        texto(c, str(n), cx, cy, int(180 * eb(pr(t, .1, .4)) + 1), (255, 255, 255), glow_col=col, stroke=8)
        figura(c, fig, W * .66, PISO, h_fit(fig, FH * .9, W * .62), t, "der")
        if n == 5: particulas(c, t, (255, 255, 255), n=45, a=230)
        chip(c, chip_txt, W / 2, 1840, col, 42, eo(pr(t, .5, .3)))
        flash(c, t, .15, col, 120); return zoom(c, t, d, 1.0, 1.06)
    return S_("gear", f)

def e_primero(filas, chip_txt=None, fig="goku_ssj", foto=None):
    """Tabla: quién llegó primero a cada transformación (Goku / Vegeta)."""
    def f(t, d):
        c = base(t, d, "saiyajin", foto); dd = ImageDraw.Draw(c)
        texto(c, "¿QUIÉN LLEGÓ PRIMERO?", W / 2, 520, 66, (255, 255, 255), glow_col=ORO)
        for i, (forma, quien) in enumerate(filas):
            u = eo(pr(t, .2 + i * .3, .4)); y = 660 + i * 130
            if u <= 0: continue
            col = ORO if quien == "GOKU" else AZUL if quien == "VEGETA" else (200, 200, 220)
            dd.rounded_rectangle((90 + (1 - u) * -300, y, W - 90, y + 100), 24, fill=(14, 10, 4, 220), outline=col + (255,), width=5)
            dd.text((130, y + 50), forma, font=F(44), fill=(255, 255, 255, 255), anchor="lm"); dd.text((W - 130, y + 50), quien, font=F(46), fill=col + (255,), anchor="rm")
        figura(c, fig, W / 2, 1900, h_fit(fig, 720, W * .9), t, "sube", alpha=.95, reflejo=False)
        if chip_txt: chip(c, chip_txt, W / 2, 1840, ORO, 42, eo(pr(t, .6, .3)))
        return zoom(c, t, d, 1.0, 1.04)
    return S_("primero", f)

def e_cta(figs, palabra, col=ORO, pal="mistico", foto=None):
    def f(t, d):
        c = base(t, d, pal, foto); n = len(figs)
        for i, fg in enumerate(figs):
            x = W * (.5 if n == 1 else .25 + .5 * i / (n - 1))
            figura(c, fg, x, 1180, h_fit(fg, 620, W * .5), t, "pop", retraso=i * .1, reflejo=False)
        caja_comentario(c, t, palabra, x=W / 2, y=1320, col=col)
        chip(c, "MÁS ANIME EN NUESTRO YOUTUBE", W / 2, 1560, ROJO, 40, eo(pr(t, 1.6, .3)), (40, 6, 10))
        barra_suscribir(c, t, x=W / 2, y=1740, inicio=2.0)
        return c
    return S_("cta", f)

def L(esc, txt, *clave): return (esc, txt, set(clave))
CIERRE = "y mira más historias de anime en nuestro canal de YouTube."

# ---------------------------------------------------------------- los 6 shorts del día 1
SHORTS = {}

SHORTS[1] = dict(slug="anime_s01_gears_luffy", colores=(ROJO, ORO), formato="personaje", etiquetas=["one-piece", "luffy", "gear-5", "transformaciones"],
    tipo_gancho="dato_shock", gancho="LOS 4 GEARS DE LUFFY",
    titulos={"tt": "Los 4 Gears de Luffy en 60 segundos 🔥", "fb": "Luffy: del Gear 2 al Gear 5 (el último lo vuelve un dios)", "yt": "Todos los GEARS de Luffy explicados #shorts"},
    escenas=lambda: [
    L(e_impacto("LOS 4 GEARS\nDE LUFFY", ROJO, "mar", fig="luffy_pop_base", foto="anime_barco_pirata"), "Luffy tiene cuatro gears… y el último lo convierte en un dios.", "dios"),
    L(e_fig("luffy_salto", "GOMU GOMU NO MI", "mar", foto="anime_barco"), "Todo empieza con su fruta del diablo: un cuerpo de goma que se estira como ningún otro.", "goma"),
    L(e_gear(2, "GEAR 2 · ENIES LOBBY", (255, 120, 150), "luffy_golpe"), "Gear dos: bombea su sangre más rápido y se vuelve rapidísimo. Lo estrena en Enies Lobby.", "rapidísimo"),
    L(e_gear(3, "GEAR 3 · PUÑOS GIGANTES", NARANJA, "luffy_brazos_arriba"), "Gear tres: sopla aire en sus huesos y sus puños se vuelven gigantes.", "gigantes"),
    L(e_gear(4, "GEAR 4 · EPISODIO 726", ROJO, "luffy_wano"), "Gear cuatro: infla sus músculos con haki. Aparece en Dressrosa, en el episodio setecientos veintiséis.", "haki"),
    L(e_impacto("Y EL\nGEAR 5…", (255, 255, 255), "mar", fig="luffy_gear5_pie", foto="anime_cielo"), "Pero el gear cinco lo cambió todo.", "cinco"),
    L(e_contador(1044, "CAPÍTULO DEL MANGA", (255, 255, 255), "mar", "luffy_gear5_corriendo", chip_txt="AÑO 2022", foto="anime_cielo_dorado"), "Llegó en el capítulo mil cuarenta y cuatro del manga, en dos mil veintidós, peleando contra Kaido.", "kaido"),
    L(e_fig("luffy_gear5_pie", "EL DIOS DEL SOL NIKA", "mar", foto="anime_cielo"), "Su fruta despierta, y resulta ser la del dios del sol Nika. Oda se inspiró en las caricaturas clásicas.", "nika", "caricaturas"),
    L(e_fig("luffy_gear5_corriendo", "EPISODIO 1071 · AGOSTO 2023", "mar", entra="der", foto="anime_cielo_dorado"), "En el anime llegó en el episodio mil setenta y uno, y fue de los más comentados de toda la serie.", "comentados"),
    L(e_cta(["luffy_merry", "luffy_gear5_pie"], "GEAR 5", ROJO, "mar", foto="anime_barco_pirata"), "¿Cuál es tu gear favorito? Comenta, " + CIERRE, "favorito"),
])

SHORTS[2] = dict(slug="anime_s02_lunas_demoniacas", colores=(ROJO, MORADO), formato="datos", etiquetas=["demon-slayer", "muzan", "lunas-demoniacas", "villanos"],
    tipo_gancho="dato_shock", gancho="MUZAN MATÓ A SUS LUNAS",
    titulos={"tt": "Muzan mató a sus propios demonios 😱", "fb": "Las 12 Lunas Demoníacas de Demon Slayer explicadas", "yt": "Las 12 Lunas Demoníacas en 60 segundos #shorts"},
    escenas=lambda: [
    L(e_impacto("MUZAN MATÓ\nA SUS LUNAS", ROJO, "sangre", fig="muzan", foto="anime_calle2"), "Muzan mató a sus propios demonios. Esta es la historia de las doce Lunas Demoníacas.", "mató"),
    L(e_fig("muzan", "MUZAN KIBUTSUJI", "sangre", foto="anime_calle"), "Muzan Kibutsuji es el rey de los demonios en Demon Slayer.", "rey"),
    L(e_lunas(0, "LAS 12 LUNAS DEMONÍACAS"), "Bajo su mando están las doce Lunas: sus doce demonios más poderosos.", "doce"),
    L(e_lunas(1, "SU RANGO VA EN LOS OJOS"), "Se dividen en seis Lunas Superiores y seis Inferiores. Y su rango lo llevan grabado en los ojos.", "ojos"),
    L(e_grupo(["kokushibo", "akaza_pie", "zohakuten_hantengu", "gyutaro"], "LUNAS SUPERIORES 1 · 3 · 4 · 6", "castillo", (170, 60, 255), foto="anime_castillo"), "Entre las Superiores están Kokushibo, Akaza, Hantengu y los hermanos Gyutaro y Daki.", "superiores"),
    L(e_fig("akaza_salto", "SU SANGRE = SU PODER", "sangre", entra="der", foto="anime_calle2"), "Entre más sangre de Muzan reciben, más fuertes se vuelven.", "sangre"),
    L(e_impacto("+100 AÑOS", MORADO, "castillo", fig="kokushibo", foto="anime_castillo"), "Las Lunas Superiores no cambiaron en más de cien años.", "cien"),
    L(e_lunas(2, "LA PURGA"), "Pero cuando cae Rui, la Luna Inferior cinco, Muzan reúne a las inferiores… y las mata a casi todas.", "mata"),
    L(e_lunas(3, "SOLO SOBREVIVE ENMU"), "Solo deja vivo a Enmu, la Luna Inferior uno, porque le divirtió lo sádico que era.", "enmu"),
    L(e_dos("tanjiro_espada", "kokushibo", "LUNA SUPERIOR 1: KOKUSHIBO", "castillo", vs=True, chip_col=(170, 60, 255), foto="anime_castillo"), "Desde ahí, Tanjiro y los cazadores van por las Superiores. Y la más fuerte es Kokushibo, la Luna Superior uno.", "kokushibo"),
    L(e_cta(["muzan", "tanjiro_fuego"], "LUNAS", ROJO, "sangre", foto="anime_calle"), "¿Cuál es tu Luna favorita? Comenta, " + CIERRE, "favorita"),
])

SHORTS[3] = dict(slug="anime_s03_jump_festa_2027", colores=(NARANJA, AZUL), formato="noticia", etiquetas=["jump-festa", "one-piece", "naruto", "demon-slayer", "jujutsu-kaisen"],
    tipo_gancho="urgencia", gancho="19 DE DICIEMBRE: JUMP FESTA",
    titulos={"tt": "Jump Festa 2027: lo que viene el 19 de diciembre 🔥", "fb": "Jump Festa 2027: One Piece, Naruto y Demon Slayer confirmados", "yt": "Jump Festa 2027: qué esperar #shorts"},
    escenas=lambda: [
    L(e_impacto("19 DE DICIEMBRE:\nJUMP FESTA", NARANJA, "ninja", fig="luffy_brazos_arriba", foto="anime_escenario"), "El diecinueve de diciembre llega el evento de anime más esperado del año.", "diecinueve"),
    L(e_calendario("19-20", "DICIEMBRE", "MAKUHARI MESSE · JAPÓN", NARANJA, "ninja", foto="anime_escenario"), "Es la Jump Festa dos mil veintisiete: diecinueve y veinte de diciembre, en Chiba, Japón.", "chiba"),
    L(e_contador(34, "SERIES CONFIRMADAS", NARANJA, "ninja", chip_txt="3 ESCENARIOS", foto="anime_escenario"), "Ya hay treinta y cuatro series confirmadas en tres escenarios.", "treinta"),
    L(e_fig("luffy_pop_base", "ONE PIECE", "mar", foto="anime_barco"), "One Piece llega con los diez actores de voz de su elenco principal.", "diez"),
    L(e_fig("naruto_rasengan_pie", "NARUTO", "ninja", foto="anime_arena"), "Naruto también tiene escenario, con Junko Takeuchi, su voz original en japonés.", "takeuchi"),
    L(e_dos("tanjiro_ataque", "zenitsu", "DEMON SLAYER", "castillo", chip_col=(40, 230, 190), foto="anime_calle"), "Demon Slayer está en el escenario principal, y muchos esperan noticias del Castillo Infinito parte dos.", "castillo"),
    L(e_dos("itadori_pelea", "gojo_pie", "JUJUTSU KAISEN", "castillo", chip_col=(120, 190, 255), foto="anime_calle2"), "Y Jujutsu Kaisen podría mostrar algo de su cuarta temporada.", "cuarta"),
    L(e_impacto("¿Y DRAGON\nBALL?", ORO, "saiyajin", fig="goku_ssj", foto="anime_namek"), "¿Y Dragon Ball? No aparece en el escenario principal.", "dragon"),
    L(e_grupo(["luffy_golpe", "naruto_rasengan_corre", "tanjiro_guardia", "itadori_pie"], "EN VIVO · JUMP CHANNEL", "ninja", ROJO, foto="anime_escenario"), "Todo se transmite en vivo por el canal oficial de YouTube, Jump Channel.", "vivo"),
    L(e_cta(["naruto_rasengan_salto", "luffy_salto"], "JUMP FESTA", NARANJA, "ninja", foto="anime_escenario"), "¿Qué anuncio esperas? Comenta, " + CIERRE, "anuncio"),
])

SHORTS[4] = dict(slug="anime_s04_castillo_infinito_2", colores=(MORADO, (255, 60, 90)), formato="noticia", etiquetas=["demon-slayer", "castillo-infinito", "taquilla", "estrenos"],
    tipo_gancho="dato_shock", gancho="CASI 800 MILLONES DE DÓLARES",
    titulos={"tt": "Castillo Infinito parte 2: la mala noticia 😢", "fb": "Demon Slayer Castillo Infinito 2: cuándo sale y qué viene", "yt": "Castillo Infinito parte 2: lo que viene #shorts"},
    escenas=lambda: [
    L(e_impacto("CASI 800 MILLONES\nDE DÓLARES", MORADO, "castillo", fig="tanjiro_fuego", foto="anime_castillo"), "La primera parte hizo casi ochocientos millones de dólares. ¿Y la segunda?", "ochocientos"),
    L(e_fig("tanjiro_espada", "CASTILLO INFINITO · PARTE 1", "castillo", foto="anime_castillo"), "Demon Slayer: Castillo Infinito se estrenó en Japón el dieciocho de julio de dos mil veinticinco.", "dieciocho"),
    L(e_contador(793, "MILLONES DE DÓLARES", MORADO, "castillo", "akaza_salto", chip_txt="LA PELÍCULA JAPONESA MÁS TAQUILLERA", foto="anime_castillo"), "Se volvió la película japonesa más taquillera de la historia.", "historia"),
    L(e_trilogia("UNA TRILOGÍA"), "Y es solo la primera de una trilogía que cierra la historia.", "trilogía"),
    L(e_contador(17, "DE 44 CAPÍTULOS", (40, 230, 190), "castillo", "shinobu", foto="anime_calle2"), "La parte uno adaptó apenas diecisiete de los cuarenta y cuatro capítulos del arco.", "diecisiete"),
    L(e_impacto("NO SALE\nEN 2026", ROJO, "sangre", fig="muzan", foto="anime_castillo"), "La mala noticia: Ufotable confirmó que la parte dos no sale en dos mil veintiséis.", "ufotable"),
    L(e_fig("giyu", "¿2027?", "castillo", foto="anime_calle"), "Se espera para dos mil veintisiete, pero todavía no tiene fecha.", "fecha"),
    L(e_dos("tanjiro_ataque", "kokushibo", "LO QUE VIENE", "castillo", vs=True, chip_col=MORADO, foto="anime_castillo"), "Y viene lo más duro del castillo: las peleas contra las Lunas Superiores que quedan.", "lunas"),
    L(e_calendario("19", "DICIEMBRE", "¿NOTICIAS EN LA JUMP FESTA?", MORADO, "castillo", foto="anime_calle2"), "¿Habrá noticias en la Jump Festa del diecinueve de diciembre? Muchos fans lo esperan.", "jump"),
    L(e_cta(["tanjiro_guardia", "nezuko"], "2027", MORADO, "castillo", foto="anime_calle"), "¿Cuándo crees que sale? Comenta, " + CIERRE, "crees"),
])

SHORTS[5] = dict(slug="anime_s05_vegeta_vs_goku", colores=(ORO, AZUL), formato="datos", etiquetas=["dragon-ball", "goku", "vegeta", "rivalidad"],
    tipo_gancho="contradiccion", gancho="VEGETA SIEMPRE LLEGA SEGUNDO",
    titulos={"tt": "¿Por qué Vegeta NUNCA supera a Goku? 🤔", "fb": "Vegeta vs Goku: por qué el príncipe siempre llega segundo", "yt": "Por qué Vegeta nunca supera a Goku #shorts"},
    escenas=lambda: [
    L(e_impacto("VEGETA SIEMPRE\nLLEGA SEGUNDO", AZUL, "saiyajin", fig="vegeta_ssjpie", foto="anime_namek"), "Vegeta siempre llega segundo. ¿Por qué nunca supera a Goku?", "segundo"),
    L(e_dos("goku_base_pie", "vegeta_scouter", "EL ETERNO RIVAL", "saiyajin", vs=True, chip_col=ORO, foto="anime_arena"), "Vegeta, el príncipe de los saiyajin, lleva décadas persiguiendo a Goku.", "príncipe"),
    L(e_primero([("SÚPER SAIYAJIN", "GOKU")], "NAMEK · CONTRA FREEZER", "goku_ssj", foto="anime_namek"), "Goku fue el primero en volverse súper saiyajin, en Namek, peleando contra Freezer.", "namek"),
    L(e_primero([("SÚPER SAIYAJIN", "GOKU"), ("SAIYAJIN 2", "GOKU"), ("SAIYAJIN 3", "GOKU"), ("SAIYAJIN DIOS", "GOKU")], None, "goku_ssj3_pie"), "Y también llegó antes que Vegeta al súper saiyajin dos, al tres y al súper saiyajin dios.", "dios"),
    L(e_dos("goku_blue", "vegeta_blue", "SAIYAJIN AZUL · RESURRECCIÓN DE FREEZER", "saiyajin", chip_col=(60, 200, 255), foto="anime_cielo"), "El súper saiyajin azul lo mostraron casi al mismo tiempo, contra Freezer.", "azul"),
    L(e_impacto("LA CLAVE:\nEL ORGULLO", AZUL, "saiyajin", fig="vegeta_brazos", foto="anime_arena"), "Pero la clave no es el poder. Es el orgullo.", "orgullo"),
    L(e_fig("goku_ultra_instinto", "ULTRA INSTINTO", "saiyajin", foto="anime_cielo"), "Goku domina el Ultra Instinto, que se mueve sin pensar. Vegeta no sirve para eso.", "instinto"),
    L(e_fig("vegeta_ssjpatada", "ULTRA EGO", "saiyajin", entra="der", foto="anime_namek"), "Así que creó su propio camino: el Ultra Ego. Entre más golpes recibe, más se enciende.", "ego"),
    L(e_impacto("SUPER HERO:\nGANA VEGETA", AZUL, "saiyajin", fig="vegeta_esfera", foto="anime_arena"), "Y en Super Hero, Vegeta por fin le gana un entrenamiento a Goku.", "gana"),
    L(e_cta(["goku_ssj", "vegeta_ssj"], "VEGETA", ORO, "saiyajin", foto="anime_namek"), "¿Quién es más fuerte para ti? Comenta Goku o Vegeta, " + CIERRE, "goku", "vegeta"),
])

_R = [("HASHIRAMA", 78, (60, 255, 120)), ("MADARA", 84, ROJO), ("SASUKE", 90, MORADO), ("NARUTO", 94, NARANJA), ("HAGOROMO", 100, ORO)]
SHORTS[6] = dict(slug="anime_s06_ninjas_naruto", colores=(NARANJA, ROJO), formato="datos", etiquetas=["naruto", "ranking", "ninjas", "top"],
    tipo_gancho="promesa", gancho="EL #1 NO ES NARUTO",
    titulos={"tt": "Los 5 ninjas más poderosos de Naruto 🍥", "fb": "Top 5 ninjas más poderosos de Naruto (el #1 no es Naruto)", "yt": "Los 5 ninjas MÁS PODEROSOS de Naruto #shorts"},
    escenas=lambda: [
    L(e_impacto("EL #1 NO\nES NARUTO", NARANJA, "ninja", fig="naruto_rasengan_salto", foto="anime_arena"), "Estos son los cinco ninjas más poderosos de Naruto. Y el número uno no es Naruto.", "naruto"),
    L(e_contador(700, "CAPÍTULOS · 1999 A 2014", NARANJA, "ninja", "kakashi_chidori", chip_txt="72 TOMOS"), "Setecientos capítulos en quince años. Y estos cinco son los más fuertes.", "setecientos"),
    L(e_ranking(_R, 0, "5. HASHIRAMA", fig="hashirama_ataque"), "Número cinco: Hashirama Senju, fundador de la aldea de la Hoja. Lo llamaban el dios de los shinobi.", "hashirama"),
    L(e_ranking(_R, 1, "4. MADARA", fig="madara_base"), "Número cuatro: Madara Uchiha. Llegó a volverse el jinchuriki del Diez Colas.", "madara"),
    L(e_ranking(_R, 2, "3. SASUKE", fig="sasuke_chidori"), "Número tres: Sasuke, con el Rinnegan y el poder del Sabio de los Seis Caminos.", "sasuke"),
    L(e_impacto("¿Y EL\nNÚMERO 1?", ROJO, "ninja", foto="anime_arena"), "Y ojo, que el número uno te va a sorprender.", "sorprender"),
    L(e_ranking(_R, 3, "2. NARUTO", fig="naruto_rasengan_pie"), "Número dos: Naruto, con el chakra de Kurama y de las demás bestias con cola.", "kurama"),
    L(e_ranking(_R, 4, "1. HAGOROMO"), "Y el número uno: Hagoromo Ōtsutsuki, el Sabio de los Seis Caminos, el que creó el camino ninja.", "hagoromo"),
    L(e_dos("naruto_rasengan_corre", "sasuke_espada", "SUS HEREDEROS", "ninja", chip_col=ORO, foto="anime_arena"), "Sus hijos, Ashura e Indra, reencarnaron una y otra vez… hasta llegar a Naruto y Sasuke.", "ashura", "indra"),
    L(e_cta(["naruto_rasengan_pie", "sasuke_pie"], "TOP 5", NARANJA, "ninja", foto="anime_arena"), "¿Tú a quién pondrías de número uno? Comenta, " + CIERRE, "uno"),
])

PRON = {"luffy": ("es", "lúfi"), "gear": ("es", "guír"), "gomu": ("es", "gómu"), "enies": ("es", "énies"), "lobby": ("es", "lóbi"), "haki": ("es", "jáqui"),
        "dressrosa": ("es", "dresrósa"), "kaido": ("es", "káido"), "nika": ("es", "níca"), "oda": ("es", "óda"), "muzan": ("es", "múzan"), "kibutsuji": ("es", "kibutsúyi"),
        "rui": ("es", "rúi"), "enmu": ("es", "énmu"), "tanjiro": ("es", "tanyíro"), "kokushibo": ("es", "kokushíbo"), "demon": ("es", "dímon"), "slayer": ("es", "sléyer"),
        "jump": ("es", "yamp"), "festa": ("es", "fésta"), "chiba": ("es", "chíba"), "one": ("es", "uán"), "piece": ("es", "pís"), "junko": ("es", "yúnko"), "takeuchi": ("es", "takeúchi"),
        "jujutsu": ("es", "yuyútsu"), "kaisen": ("es", "káisen"), "dragon": ("es", "drágon"), "ball": ("es", "bol"), "channel": ("es", "chánel"), "youtube": ("es", "yutúb"),
        "ufotable": ("es", "iufotéibol"), "saiyajin": ("es", "saiyayín"), "namek": ("es", "námek"), "freezer": ("es", "fríser"), "goku": ("es", "gokú"), "super": ("es", "súper"), "hero": ("es", "jíro"),
        "hashirama": ("es", "jashiráma"), "senju": ("es", "sényu"), "shinobi": ("es", "shinóbi"), "madara": ("es", "madára"), "uchiha": ("es", "uchíja"), "jinchuriki": ("es", "yinchuríki"),
        "rinnegan": ("es", "rínegan"), "kurama": ("es", "kuráma"), "hagoromo": ("es", "jagorómo"), "ōtsutsuki": ("es", "otsutsúki"), "ashura": ("es", "ashúra"), "indra": ("es", "índra"), "zoro": ("es", "zóro")}

def meta(n):
    s = SHORTS[n]; return {k: s[k] for k in ("slug", "formato", "etiquetas", "tipo_gancho", "gancho", "titulos")} | {"linea": "anime", "marca": "comics-store"}

if __name__ == "__main__":
    n = int(sys.argv[1]); out = sys.argv[2]; s = SHORTS[n]; esc = s["escenas"]()
    for fn, _, _ in esc:
        if fn.__name__ in ("impacto",) and not getattr(fn, "amb", None): fn.amb = "impacto+magia"
    if os.environ.get("CONTAR"):
        print(n, s["slug"], len(esc), "escenas", sum(len(e[1].split()) for e in esc), "palabras", "| gancho:", len(s["gancho"].split()), "palabras"); sys.exit()
    if os.environ.get("HOJA"):
        tiles = []
        for fn, txt, cl in esc:
            fr = fn(1.8, 4.0).convert("RGB"); tiles.append(fr.resize((fr.width // 5, fr.height // 5)))
        tw, th = tiles[0].size; cols = 5; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (tw * cols, th * rows))
        for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * tw, (i // cols) * th))
        sh.save(out); print("hoja", len(tiles)); sys.exit()
    render(esc, out, musica="epica", pron=PRON, estilo="neon", colores=s["colores"], formato="vertical", y_sub=250)
    json.dump(meta(n), open(out + ".meta.json", "w"), indent=1, ensure_ascii=False)
