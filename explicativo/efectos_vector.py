"""Efectos estilo "explicador vectorial" (videos virales de datos: reactor, centrales, microondas).
- rayos_electricos(c, t, x, y, r, col)      arcos eléctricos que saltan alrededor de un punto
- ondas(c, t, x, y, col)                     anillos de energía que se expanden y se desvanecen
- anillo_carga(c, t, t0, x, y, r, col)       anillo de rayitas que se llena (cuenta regresiva / sobrecarga)
- calentar(fig_rgba, k)                      tiñe una figura de naranja incandescente (k 0..1) para "se está calentando"
- vapor(c, t, x, y, ancho, a)                bocanadas de vapor que suben
- contador_chip(c, t, t0, x, y, valor, unidad)  número grande en chip oscuro que cuenta hasta el valor
- icono_microondas(w)                        microondas vectorial (ejemplo de objeto cotidiano para comparar)
- mosaico(c, t, t0, icono, total, x0..)      1 objeto -> se aleja la cámara -> pared de miles (comparación por escala)"""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import movimiento as MV
from lib import F, glow

def rayos_electricos(c, t, x, y, r, col=(200, 230, 255), n=4):
    d = ImageDraw.Draw(c); rnd = random.Random(int(t * 14))   # cambian 14 veces por segundo
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi); px, py = x + math.cos(a) * r * .4, y + math.sin(a) * r * .4; pts = [(px, py)]
        for k in range(7):
            a += rnd.uniform(-.7, .7); paso = r * rnd.uniform(.12, .22); px += math.cos(a) * paso; py += math.sin(a) * paso; pts.append((px, py))
        for wdt, al in ((22, 50), (9, 150), (4, 255)): d.line(pts, fill=col + (al,), width=wdt)
    glow(c, x, y, r * 1.2, col, 120)

def ondas(c, t, x, y, col=(170, 220, 255), periodo=1.4, rmax=420):
    d = ImageDraw.Draw(c)
    for j in range(3):
        f = ((t / periodo) + j / 3) % 1; r = 40 + f * rmax; a = int(200 * (1 - f) ** 1.5)
        d.ellipse((x - r, y - r, x + r, y + r), outline=col + (a,), width=4)

def anillo_carga(c, t, t0, x, y, r, col=(140, 220, 255), dur=2.5, n=72):
    if t < t0: return
    d = ImageDraw.Draw(c); k = MV.tween(t, t0, dur, "p2_inout"); on = int(n * k)
    for i in range(n):
        a = -math.pi / 2 + i / n * 2 * math.pi; r0, r1 = r, r + (26 if i < on else 16)
        cc = (255, 90, 60) if (i < on and k > .85) else col
        d.line([(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1)], fill=cc + (255 if i < on else 70,), width=5)

def calentar(img, k):
    """k=0 normal, k=1 al rojo vivo: mezcla naranja + brillo propio."""
    if k <= .01: return img
    a = img.getchannel("A"); naranja = Image.new("RGBA", img.size, (255, 120, 30, 255))
    out = Image.blend(img, naranja, .42 * k); brillo = Image.new("RGBA", img.size, (255, 200, 80, 255))
    out = Image.blend(out, brillo, .12 * k * (.8 + .2 * math.sin(k * 40))); out.putalpha(a); return out

def vapor(c, t, x, y, ancho=200, a=110, n=7):
    for i in range(n):
        f = (t * .35 + i / n) % 1; px = x + (i / n - .5) * ancho + math.sin(t * 1.3 + i) * 25; py = y - f * 380
        glow(c, px, py, 50 + 110 * f, (235, 235, 240), int(a * math.sin(math.pi * f)))

def contador_chip(c, t, t0, x, y, valor, unidad="", size=84, dur=1.6, col=(255, 255, 255)):
    if t < t0: return
    k = MV.tween(t, t0, dur, "expo_out"); v = valor * k; e = MV.entrada(t, t0, "zoom", .45)
    txt = f"{int(round(v)):,}".replace(",", ".") if valor >= 10 else f"{v:.1f}".replace(".", ",")
    d0 = ImageDraw.Draw(c); f1, f2 = F(int(size * e["escala"])), F(int(size * .45 * e["escala"]))
    w = d0.textlength(txt, font=f1) + d0.textlength(" " + unidad, font=f2) + 60; h = size * 1.35 * e["escala"]
    b = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0)); db = ImageDraw.Draw(b)
    db.rounded_rectangle((0, 0, w - 1, h - 1), int(h * .3), fill=(25, 25, 30, 215), outline=(255, 255, 255, 50), width=2)
    tw = db.textlength(txt, font=f1); db.text((30, h / 2), txt, font=f1, fill=col + (255,), anchor="lm")
    db.text((30 + tw + 8, h / 2 + size * .2 * e["escala"]), unidad, font=f2, fill=(200, 200, 210, 255), anchor="lm")
    c.alpha_composite(b, (int(x - w / 2), int(y - h / 2)))

def icono_microondas(w=300, encendido=True):
    h = int(w * .62); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), int(w * .06), fill=(205, 208, 214, 255), outline=(120, 124, 132, 255), width=max(2, w // 80))
    pw = int(w * .66); d.rounded_rectangle((w * .05, h * .1, pw, h * .9), int(w * .03), fill=(30, 25, 20, 255))
    if encendido:
        luz = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(luz).rounded_rectangle((w * .07, h * .13, pw - w * .02, h * .87), int(w * .03), fill=(255, 170, 60, 230))
        im.alpha_composite(luz.filter(ImageFilter.GaussianBlur(max(1, w // 60))))
        d.rectangle((w * .25, h * .45, w * .45, h * .78), fill=(200, 90, 60, 255))
    d.rectangle((w * .72, h * .12, w * .95, h * .3), fill=(20, 30, 20, 255)); d.text((w * .835, h * .21), "2:00", font=F(max(8, w // 16)), fill=(80, 255, 120, 255), anchor="mm")
    for i in range(3):
        for j in range(3): d.ellipse((w * (.75 + i * .065), h * (.42 + j * .12), w * (.79 + i * .065), h * (.48 + j * .12)), fill=(110, 112, 120, 255))
    return im

def mosaico(c, t, t0, icono, total, W, H, dur=3.0):
    """Arranca con 1 objeto grande y la cámara se aleja hasta una pared de objetos (comparación por escala)."""
    if t < t0: return
    k = MV.tween(t, t0, dur, "p2_inout"); cols = max(1, int(round(16 ** k)))   # 1 -> 2 -> 4 -> ... -> 16 columnas
    tam = W / max(1, cols) * .92; ic = icono.resize((max(4, int(tam)), max(3, int(tam * icono.height / icono.width))), Image.BILINEAR)
    paso_x = W / cols; paso_y = ic.height + tam * .08; filas = int(H / paso_y) + 2
    oy = (H - filas * paso_y) / 2
    for fy in range(filas):
        for fx in range(cols): c.alpha_composite(ic, (int(fx * paso_x + (paso_x - ic.width) / 2), int(oy + fy * paso_y)))
