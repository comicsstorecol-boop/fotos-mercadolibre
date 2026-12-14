"""Paneles explicativos animados (estilo "RAYOS X / CORTE" de los videos virales), para poner encima de cualquier escena.
- panel(c, t, t0, x, y, w, h, titulo, contenido)  -> marco oscuro con rejilla, punto rojo que parpadea, entra con rebote
- rayos_x(img, t)  -> convierte una foto recortada (figura) en radiografía azul con bordes brillantes y barrido
- corte_capas(w, h, t, capas, pin=True, particulas=None) -> corte transversal animado (capas, tornillo/pin, partículas)
- callout(c, t, t0, x, y, tx, ty, titulo, sub, col) -> etiqueta con línea guía que se dibuja sola
Todo con curvas de movimiento.py (entran, frenan y rebotan)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageChops
import movimiento as MV
from lib import F, glow

AZUL_RX = (90, 170, 255); FONDO_P = (14, 20, 34)

def _grid(w, h, paso=36):
    g = Image.new("RGBA", (w, h), FONDO_P + (235,)); d = ImageDraw.Draw(g)
    for x in range(0, w, paso): d.line([(x, 0), (x, h)], fill=(40, 60, 95, 120))
    for y in range(0, h, paso): d.line([(0, y), (w, y)], fill=(40, 60, 95, 120))
    return g

def panel(c, t, t0, x, y, w, h, titulo, contenido=None, dur=None, col=(120, 170, 255)):
    """Panel tipo monitor. contenido(w, h, tl) -> RGBA del tamaño interior. Entra subiendo con rebote y sale con fundido."""
    tl = t - t0
    if tl < 0 or (dur and tl > dur + .35): return
    e = MV.entrada(t, t0, "zoom", .5); sal = 1 - MV.tween(t, t0 + dur, .3, "p2_in") if dur else 1
    p = _grid(w, h)
    if contenido: p.alpha_composite(contenido(w, h, tl))
    d = ImageDraw.Draw(p); d.rounded_rectangle((1, 1, w - 2, h - 2), 18, outline=col + (255,), width=4)
    if int(tl * 2.5) % 2 == 0: d.ellipse((22, 22, 36, 36), fill=(255, 60, 60, 255))
    d.text((48, 18), titulo.upper(), font=F(26), fill=(220, 230, 255, 255))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w, h), 18, fill=255); p.putalpha(ImageChops.multiply(p.getchannel("A"), m))
    s = max(.05, e["escala"]); pw, ph = int(w * s), int(h * s)
    q = p.resize((pw, ph), Image.BILINEAR)
    if e["alpha"] * sal < 1: q.putalpha(q.getchannel("A").point(lambda v: int(v * e["alpha"] * sal)))
    sombra = Image.new("RGBA", (pw + 60, ph + 60), (0, 0, 0, 0)); ImageDraw.Draw(sombra).rounded_rectangle((30, 40, pw + 30, ph + 40), 24, fill=(0, 0, 0, int(140 * e["alpha"] * sal)))
    c.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(18)), (int(x - pw / 2 - 30), int(y - ph / 2 - 30)))
    c.alpha_composite(q, (int(x - pw / 2), int(y - ph / 2)))

def rayos_x(img, t, alto, col=AZUL_RX):
    """Radiografía de una figura recortada: cuerpo azul translúcido, bordes que brillan y barrido de escáner."""
    k = alto / img.height; im = img.resize((max(1, int(img.width * k)), int(alto)), Image.LANCZOS)
    a = im.getchannel("A"); g = ImageOps.autocontrast(ImageOps.invert(im.convert("L")))
    bordes = g.filter(ImageFilter.FIND_EDGES).point(lambda v: min(255, v * 3))
    cuerpo = Image.new("RGBA", im.size, col + (0,)); cuerpo.putalpha(ImageChops.multiply(a, g.point(lambda v: int(60 + v * .45))))
    linea = Image.new("RGBA", im.size, (230, 245, 255, 0)); linea.putalpha(ImageChops.multiply(a, bordes))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.alpha_composite(cuerpo.filter(ImageFilter.GaussianBlur(2))); out.alpha_composite(linea)
    y = int((t * .45 % 1) * im.height); d = ImageDraw.Draw(out)   # barrido
    for i in range(18): d.line([(0, y - i * 3), (im.width, y - i * 3)], fill=(150, 220, 255, max(0, 90 - i * 5)))
    return out

def corte_capas(w, h, tl, capas, pin=True, particulas=None, flecha=None):
    """Corte transversal: capas onduladas que crecen de izquierda a derecha, un pin que entra atornillándose y partículas."""
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    y0 = int(h * .25); alto_total = h - y0 - 20; u = MV.tween(tl, .2, .9, "p3_out")
    yy = y0
    for i, (nombre, col, frac) in enumerate(capas):
        hh = alto_total * frac; xs = np.linspace(0, w * u, 60)
        arriba = [(x, yy + 6 * math.sin(x / 40 + i + tl * 2)) for x in xs]; abajo = [(x, yy + hh + 6 * math.sin(x / 40 + i + 1 + tl * 2)) for x in xs[::-1]]
        if len(arriba) > 2: d.polygon(arriba + abajo, fill=col + (255,), outline=(20, 20, 30, 255))
        if u > .9: d.text((14, yy + hh / 2 - 12), nombre.upper(), font=F(22), fill=(20, 20, 30, 230))
        yy += hh
    if pin:
        k = MV.tween(tl, 1.0, 1.2, "back_out"); px = w * .72; top = y0 - 70 + (1 - k) * -160; bot = top + alto_total * .8
        d.rounded_rectangle((px - 14, top, px + 14, bot), 8, fill=(215, 222, 235, 255), outline=(60, 70, 90, 255), width=3)
        for j in range(int((bot - top) / 22)):   # rosca que gira
            yj = top + 30 + j * 22 + (tl * 40 % 22); d.line([(px - 14, yj), (px + 14, yj - 8)], fill=(90, 100, 120, 255), width=3)
        d.rounded_rectangle((px - 34, top - 18, px + 34, top + 4), 6, fill=(200, 208, 222, 255), outline=(60, 70, 90, 255), width=3)
    if particulas:
        col, n = particulas; r = random.Random(3)
        for i in range(n):
            f = (tl * .35 + r.random()) % 1; x = f * w; y = y0 + 8 + r.random() * 30 + math.sin(tl * 3 + i) * 6
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=col + (230,))
    if flecha:
        ya = y0 - 30; k = MV.tween(tl, 1.4, .6, "p3_out"); d.line([(30, ya), (30 + (w * .4) * k, ya)], fill=flecha + (255,), width=6)
        if k > .95: d.polygon([(30 + w * .4, ya - 12), (30 + w * .4 + 22, ya), (30 + w * .4, ya + 12)], fill=flecha + (255,))
    return L

def callout(c, t, t0, x, y, tx, ty, titulo, sub=None, col=(255, 80, 80)):
    """Etiqueta con línea guía: el punto aparece, la línea se dibuja y la caja entra con rebote."""
    if t < t0: return
    d = ImageDraw.Draw(c); k = MV.tween(t, t0, .35, "p3_out")
    d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=col + (255,)); glow(c, x, y, 40, col, 120)
    d.line([(x, y), (x + (tx - x) * k, y + (ty - y) * k)], fill=(255, 255, 255, 230), width=4)
    if k < .98: return
    e = MV.entrada(t, t0 + .3, "zoom", .4); f1, f2 = F(34), F(24)
    tw = max(d.textlength(titulo.upper(), font=f1), d.textlength(sub or "", font=f2)) + 40; th = 58 + (34 if sub else 0)
    b = Image.new("RGBA", (int(tw), th), (0, 0, 0, 0)); db = ImageDraw.Draw(b)
    db.rounded_rectangle((0, 0, tw - 1, th - 1), 12, fill=(14, 18, 30, 240), outline=col + (255,), width=3)
    db.text((tw / 2, 30), titulo.upper(), font=f1, fill=col + (255,), anchor="mm")
    if sub: db.text((tw / 2, 70), sub, font=f2, fill=(235, 235, 245, 255), anchor="mm")
    s = max(.05, e["escala"]); b = b.resize((max(1, int(tw * s)), max(1, int(th * s))), Image.BILINEAR)
    c.alpha_composite(b, (int(tx - b.width / 2), int(ty - b.height / 2)))
