"""Globo de BATTLEWORLD hecho en código (sin arte de Marvel): 41 dominios con textura propia (fondos de Fernando),
bordes dorados brillantes, nombres en letra gótica, el Escudo como muralla al sur y Knowhere flotando como luna.
Uso:
  import bw_mapa as BM
  BM.globo(canvas, lon, lat, radio, cx, cy, resalta=None, t=0)   # dibuja el planeta
  BM.DOM[n] -> dict(nombre, lon, lat, ...)
  python3 bw_mapa.py prueba.jpg    # vista previa
"""
import os, math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(HERE)
BW = os.path.join(KIT, "biblioteca", "fondos", "battleworld"); DD = os.path.join(KIT, "biblioteca", "fondos", "doomsday")
FUENTE = os.path.join(KIT, "biblioteca", "fuentes", "UnifrakturMaguntia.ttf")
CACHE = os.environ.get("BW_CACHE", "/home/claude/bw/cache"); os.makedirs(CACHE, exist_ok=True)
TW, TH = 2400, 1200   # textura equirectangular

# n: (nombre en el mapa, fondo, color base)
_D = {
 1: ("Greenland", "bw_greenland", (60, 160, 60)), 2: ("Dystopia", "bw_dystopia", (150, 110, 70)), 3: ("Apocalypse", "bw_apocalipsis", (190, 140, 70)),
 4: ("Egyptia", "bw_egyptia", (200, 150, 80)), 5: ("Technopolis", "bw_technopolis", (150, 60, 60)), 6: ("Valley of Doom", "bw_oeste", (190, 120, 70)),
 7: ("Spider-Island", None, (120, 60, 150)), 8: ("The Regency", None, (110, 40, 70)), 9: ("King James' England", "bw_1602", (150, 90, 50)),
 10: ("Weirdworld", "bw_weirdworld", (150, 80, 190)), 11: ("K'un-L'un", "bw_kunlun", (210, 120, 150)), 12: ("Utopolis", "bw_utopolis", (230, 210, 150)),
 13: ("New Mars", "dd:dd_capsula", (190, 80, 50)), 14: ("Doomgard", "bw_doomgard", (90, 110, 160)), 15: ("Higher Avalon", "dd:dd_valhalla", (210, 180, 90)),
 16: ("Arachnia", None, (70, 40, 90)), 17: ("Marville", None, (240, 170, 60)), 18: ("Isle of Agamotto", "dd:dd_yggdrasil2", (120, 110, 200)),
 19: ("Doomstadt", "dd:dd_trono_blanco", (60, 140, 80)), 20: ("Manhattan", None, (80, 110, 160)), 21: ("The City", None, (130, 130, 140)),
 22: ("Warzone", "dd:dd_arena", (160, 90, 60)), 23: ("New Quack City", None, (210, 190, 80)), 24: ("Far East", "dd:dd_tierra_salvaje2", (90, 140, 70)),
 25: ("Valley of Flame", "dd:dd_tierra_salvaje", (200, 70, 40)), 26: ("Hydra Empire", "dd:dd_canon", (140, 40, 40)), 27: ("2099", "bw_2099", (80, 60, 170)),
 28: ("Hala Field", "bw_hala", (200, 110, 50)), 29: ("Monarchy of M", "dd:dd_trono_blanco2", (170, 40, 60)), 30: ("Sentinel Territories", "dd:dd_canon2", (110, 80, 150)),
 31: ("Wastelands", "bw_wastelands", (210, 150, 80)), 32: ("Mutopia", "dd:dd_sotano2", (60, 160, 110)), 33: ("Westchester", "bw_westchester", (90, 140, 200)),
 34: ("Killville", "dd:dd_arena2", (180, 60, 60)), 35: ("Arcadia", "dd:dd_valhalla2", (220, 180, 110)), 36: ("Bar Sinister", "bw_bar_sinister", (170, 40, 60)),
 37: ("Limbo", "bw_limbo", (200, 50, 30)), 38: ("Deadlands", "bw_deadlands", (80, 120, 60)), 39: ("Perfection", "bw_perfection", (150, 150, 160)),
 40: ("New Xandar", "bw_xandar", (130, 70, 180)), 41: ("The Shield", "bw_escudo", (90, 90, 95)),
}
# posiciones (lon, lat) en grados: 5 franjas; Doomstadt al centro; el Escudo es una franja a lat -40; detrás, los 3 dominios prohibidos
_POS = {}
def _fila(nums, lat, off, paso):
    for i, n in enumerate(nums): _POS[n] = (((off + i * paso + 180) % 360) - 180, lat)
_fila([1, 2, 3, 4, 5, 6, 7, 8], 62, -150, 45)
_fila([9, 10, 11, 12, 13, 14, 15, 16, 17, 18], 36, -162, 36)
_fila([19, 20, 21, 22, 23, 24, 25, 26, 27, 28], 10, 0, 36)
_fila([29, 30, 31, 32, 33, 34, 35, 36, 37], -17, -160, 40)
_fila([38, 39, 40], -64, -120, 120)
_POS[41] = (0, -40)
_rng = random.Random(41)
for n in list(_POS):
    if n not in (19, 41): lo, la = _POS[n]; _POS[n] = (lo + _rng.uniform(-7, 7), la + _rng.uniform(-4, 4))
DOM = {n: dict(nombre=_D[n][0], fondo=_D[n][1], color=_D[n][2], lon=_POS[n][0], lat=_POS[n][1]) for n in _D}
ESCUDO_LAT = (-43.5, -36.5)

def _ruta_fondo(f):
    if not f: return None
    if f.startswith("dd:"): return os.path.join(DD, f[3:] + ".jpg")
    return os.path.join(BW, f + ".jpg")

def _ruido(w, h, seed, esc=6):
    r = np.random.RandomState(seed); acc = np.zeros((h, w), np.float32); amp = 1.
    for o in range(5):
        g = r.rand(esc * 2 ** o // 2 + 2, esc * 2 ** o + 2).astype(np.float32)
        acc += amp * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); amp *= .5
    return (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)

def _construir():
    ys, xs = np.mgrid[0:TH, 0:TW].astype(np.float32)
    lon = xs / TW * 360 - 180; lat = 90 - ys / TH * 180
    # bordes orgánicos: deformar coordenadas con ruido
    nx = (_ruido(TW // 4, TH // 4, 3) - .5); ny = (_ruido(TW // 4, TH // 4, 7) - .5)
    nx = cv2.resize(nx, (TW, TH)); ny = cv2.resize(ny, (TW, TH))
    lonj = lon + nx * 14; latj = lat + ny * 9
    la, lo = np.radians(latj), np.radians(lonj)
    P = np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], -1)
    ids = np.zeros((TH, TW), np.uint8); best = np.full((TH, TW), -9, np.float32)
    for n, d in DOM.items():
        if n == 41: continue
        a, b = math.radians(d["lat"]), math.radians(d["lon"])
        v = np.array([math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)], np.float32)
        dot = P @ v
        norte = d["lat"] > ESCUDO_LAT[0]
        dot = np.where((latj > ESCUDO_LAT[1]) == norte, dot, -5)   # nadie cruza el Escudo
        m = dot > best; ids[m] = n; best[m] = dot[m]
    escudo = (latj > ESCUDO_LAT[0]) & (latj < ESCUDO_LAT[1]); ids[escudo] = 41
    # océano: polos y algunos mares
    mar = (_ruido(TW // 2, TH // 2, 11, 5) > .72); mar = cv2.resize(mar.astype(np.uint8), (TW, TH)) > 0
    mar |= (lat > 76) | (lat < -78)
    mar &= ~escudo
    ids[mar & (lat > 20) & (lat < 76)] = ids[mar & (lat > 20) & (lat < 76)]  # (mares solo decorativos fuera de dominios clave)
    costa = cv2.resize(_ruido(TW // 4, TH // 4, 31, 8), (TW, TH)) * 9
    polo = (lat > 74 + costa - 4) | (lat < -80 - costa + 4)
    ids[polo] = 0
    # texturas
    tex = np.zeros((TH, TW, 3), np.uint8)
    for n, d in DOM.items():
        m = ids == n
        if not m.any(): continue
        yy, xx = np.nonzero(m)
        cx = (d["lon"] + 180) / 360 * TW; cy = (90 - d["lat"]) / 180 * TH
        dx = ((xx - cx + TW / 2) % TW) - TW / 2; dy = yy - cy
        ruta = _ruta_fondo(d["fondo"])
        if ruta and os.path.exists(ruta):
            im = cv2.cvtColor(cv2.imread(ruta), cv2.COLOR_BGR2RGB)
            im = cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA)
            esc = min(640 / max(1., np.ptp(dx) + 30), 360 / max(1., np.ptp(dy) + 30))
            u = dx * esc + 320; v = dy * esc + 180
            u = (639 - np.abs((u % 1278) - 639)).astype(np.int32); v = (359 - np.abs((v % 718) - 359)).astype(np.int32)
            px = im[v, u].astype(np.float32)
            col = np.array(d["color"], np.float32)
            px = px * .78 + col * .22
        else:
            r = _ruido(256, 256, n, 4); rr = r[(yy % 256), (xx % 256)][:, None]
            col = np.array(d["color"], np.float32); px = col * (.55 + .7 * rr)
            # "ciudad": cuadrícula de luces para dominios urbanos
            if n in (7, 8, 16, 17, 20, 21, 23):
                g = ((xx % 14 < 2) | (yy % 14 < 2))[:, None]; px = np.where(g, px * .55, px)
                luz = ((np.random.RandomState(n).rand(len(xx)) > .985))[:, None]; px = np.where(luz, [255, 230, 150], px)
        tex[yy, xx] = np.clip(px, 0, 255).astype(np.uint8)
    # el Escudo: piedra con almenas y antorchas
    yy, xx = np.nonzero(ids == 41)
    piedra = 70 + 50 * _ruido(512, 64, 5, 8)[(yy % 64), (xx % 512)]
    ladr = ((xx % 18 < 1) | (yy % 9 < 1)); piedra = np.where(ladr, piedra * .6, piedra)
    tex[yy, xx] = np.stack([piedra, piedra * .97, piedra * .93], -1).astype(np.uint8)
    # océano
    o = ids == 0; on = _ruido(512, 256, 21, 6)
    oc = on[(np.nonzero(o)[0] % 256), (np.nonzero(o)[1] % 512)]
    tex[o] = np.stack([20 + 20 * oc, 60 + 50 * oc, 90 + 60 * oc], -1).astype(np.uint8)
    # sombra suave hacia el borde de cada dominio + bordes dorados
    borde = np.zeros((TH, TW), np.uint8)
    for sh in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        borde |= (ids != np.roll(ids, sh, axis=(0, 1))).astype(np.uint8)
    borde[:, 0] = borde[:, -1] = 0
    dist = cv2.distanceTransform((1 - borde).astype(np.uint8), cv2.DIST_L2, 3)
    sombra = np.clip(dist / 26., 0, 1) * .35 + .65
    tex = (tex.astype(np.float32) * sombra[..., None])
    glow = cv2.GaussianBlur(cv2.dilate(borde * 255, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 9) / 255.
    linea = cv2.GaussianBlur(cv2.dilate(borde * 255, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.2) / 255.
    oro = np.array([255, 196, 70], np.float32)
    tex = tex * (1 - np.clip(linea, 0, 1)[..., None]) + oro * np.clip(linea * 1.3, 0, 1)[..., None]
    tex = np.clip(tex + oro * (glow * 1.2)[..., None], 0, 255).astype(np.uint8)
    img = Image.fromarray(tex)
    # nombres góticos (estirados según la latitud para que en el globo se vean derechos)
    d_ = ImageDraw.Draw(img)
    for n, d in DOM.items():
        if n == 41: continue
        _etiqueta(img, d["nombre"], d["lon"], d["lat"], 34 if n != 19 else 46)
    for lo in (-150, -30, 90): _etiqueta(img, "The Shield", lo, -40, 30, col=(255, 235, 200))
    return np.array(img), ids

def _etiqueta(img, txt, lon, lat, tam, col=(255, 240, 210)):
    lineas = [txt]
    if len(txt) > 11 and " " in txt:
        p_ = txt.split(" "); m_ = (len(p_) + 1) // 2; lineas = [" ".join(p_[:m_]), " ".join(p_[m_:])]
    if abs(lat) > 50: tam = int(tam * .8)
    f = ImageFont.truetype(FUENTE, tam)
    w = int(max(f.getlength(l) for l in lineas)) + 20; h = int(tam * 1.25 * len(lineas) + tam * .3)
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, l in enumerate(lineas):
        d.text(((w - f.getlength(l)) / 2, tam * .1 + i * tam * 1.2), l, font=f, fill=col + (255,), stroke_width=3, stroke_fill=(30, 15, 5, 255))
    k = min(1.7, 1 / max(.35, math.cos(math.radians(lat))))
    L = L.resize((int(w * k), h), Image.LANCZOS)
    cx = (lon + 180) / 360 * TW; cy = (90 - lat) / 180 * TH
    img.paste(L, (int(cx - L.width / 2), int(cy - h / 2)), L)

_TEX = None
def textura():
    global _TEX
    if _TEX is None:
        f1, f2 = os.path.join(CACHE, "bw_tex.png"), os.path.join(CACHE, "bw_ids.png")
        if os.path.exists(f1) and os.path.exists(f2):
            _TEX = (cv2.cvtColor(cv2.imread(f1), cv2.COLOR_BGR2RGB), cv2.imread(f2, 0))
        else:
            tex, ids = _construir(); cv2.imwrite(f1, cv2.cvtColor(tex, cv2.COLOR_RGB2BGR)); cv2.imwrite(f2, ids); _TEX = (tex, ids)
    return _TEX

def globo(canvas, lon0, lat0, R, cx, cy, resalta=None, t=0., luz=(-.5, .55, .67)):
    """Pinta el planeta (proyección ortográfica) sobre canvas PIL RGBA. resalta = número de dominio que late."""
    tex, ids = textura(); W, H = canvas.size
    x0, y0 = max(0, int(cx - R)), max(0, int(cy - R)); x1, y1 = min(W, int(cx + R) + 1), min(H, int(cy + R) + 1)
    if x1 <= x0 or y1 <= y0: return
    ys, xs = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    X = (xs - cx) / R; Y = -(ys - cy) / R; r2 = X * X + Y * Y; m = r2 <= 1
    Z = np.sqrt(np.clip(1 - r2, 0, 1))
    a = math.radians(lat0)
    yy = Y * math.cos(a) + Z * math.sin(a); zz = -Y * math.sin(a) + Z * math.cos(a)
    lat = np.degrees(np.arcsin(np.clip(yy, -1, 1))); lon = lon0 + np.degrees(np.arctan2(X, zz))
    mx = ((lon + 180) % 360) / 360 * TW; my = (90 - lat) / 180 * TH
    col = cv2.remap(tex, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32)
    lx, ly, lz = luz; ln = math.sqrt(lx * lx + ly * ly + lz * lz)
    lam = np.clip((X * lx + Y * ly + Z * lz) / ln, 0, 1) * .75 + .35
    col *= lam[..., None]
    if resalta:
        idm = cv2.remap(ids, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_NEAREST, borderMode=cv2.BORDER_WRAP)
        sel = (idm == resalta).astype(np.float32)
        pul = .5 + .5 * math.sin(t * 5)
        col = col * (1 - .45 * (1 - sel)[..., None])          # oscurece lo demás
        col += sel[..., None] * np.array([255, 210, 120], np.float32) * (.12 + .18 * pul)
    # atmósfera en el borde
    rim = np.clip((np.sqrt(r2) - .82) / .18, 0, 1) ** 2
    col = col * (1 - rim[..., None] * .5) + np.array([120, 170, 255], np.float32) * rim[..., None] * .55
    out = np.clip(col, 0, 255).astype(np.uint8)
    alpha = (m * 255).astype(np.uint8); alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
    rgba = np.dstack([out, alpha])
    base = np.array(canvas)
    sub = base[y0:y1, x0:x1].astype(np.float32); a_ = alpha[..., None].astype(np.float32) / 255
    sub[..., :3] = sub[..., :3] * (1 - a_) + out * a_
    base[y0:y1, x0:x1] = sub.astype(np.uint8)
    canvas.paste(Image.fromarray(base))

def halo(canvas, R, cx, cy, col=(110, 160, 255), fuerza=150):
    """Resplandor de atmósfera alrededor del planeta (detrás)."""
    W, H = canvas.size; s = 4
    L = Image.new("RGBA", (W // s, H // s), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    r = R * 1.12 / s; d.ellipse((cx / s - r, cy / s - r, cx / s + r, cy / s + r), fill=col + (fuerza,))
    L = L.filter(ImageFilter.GaussianBlur(R * .08 / s + 2)).resize((W, H), Image.BILINEAR); canvas.alpha_composite(L)

_ESTRELLAS = {}
def espacio(W, H, t=0., seed=3):
    k = (W, H, seed)
    if k not in _ESTRELLAS:
        im = np.zeros((H, W, 3), np.float32)
        neb = _ruido(W // 8, H // 8, seed, 3); neb2 = _ruido(W // 8, H // 8, seed + 1, 3)
        neb = cv2.resize(neb, (W, H)); neb2 = cv2.resize(neb2, (W, H))
        im += np.dstack([neb * 80, neb * 22, neb * 110]) * (np.clip(neb - .35, 0, 1) ** 1.6)[..., None] * 1.6
        im += np.dstack([neb2 * 15, neb2 * 40, neb2 * 95]) * (np.clip(neb2 - .4, 0, 1) ** 1.6)[..., None] * 1.6
        im = cv2.GaussianBlur(im, (0, 0), 6)
        r = np.random.RandomState(seed)
        for _ in range(int(W * H / 2500)):
            x, y = r.randint(0, W), r.randint(0, H); b = r.uniform(80, 255)
            cv2.circle(im, (x, y), 1 if r.rand() < .9 else 2, (b, b, b * 1.05), -1)
        _ESTRELLAS[k] = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).convert("RGBA")
    return _ESTRELLAS[k].copy()

def punto_pantalla(n, lon0, lat0, R, cx, cy):
    """Dónde cae en pantalla el centro del dominio n (y si está de frente)."""
    d = DOM[n]; la, lo = math.radians(d["lat"]), math.radians(d["lon"] - lon0); a = math.radians(lat0)
    x = math.cos(la) * math.sin(lo); y = math.sin(la); z = math.cos(la) * math.cos(lo)
    Y = y * math.cos(a) - z * math.sin(a); Z = y * math.sin(a) + z * math.cos(a)
    return cx + x * R, cy - Y * R, Z > 0

if __name__ == "__main__":
    import sys
    W, H = 1920, 1080; c = espacio(W, H)
    halo(c, 470, W * .45, H * .52)
    globo(c, 0, 14, 470, W * .45, H * .52, resalta=None, t=.3)
    kh = Image.open(os.path.join(KIT, "biblioteca", "figuras", "marvel", "knowhere_cabeza.png")); kh.thumbnail((260, 300))
    c.alpha_composite(kh, (int(W * .78), 90))
    c.convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/bw/prueba.jpg", quality=90)
    tex, _ = textura(); Image.fromarray(tex).resize((1600, 800)).save("/home/claude/bw/textura.jpg", quality=85)
