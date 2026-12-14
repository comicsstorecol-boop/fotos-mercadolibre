"""Demo del estilo "RAYOS X / CORTE" con las figuras de Fernando (vertical, ~25 s, voz B).
python3 demo_paneles.py salida.mp4   |   FOTO=1 python3 demo_paneles.py cuadro.jpg (cuadros de prueba)"""
import os, sys
sys.argv = [sys.argv[0]] + sys.argv[1:]
from s01_simpsons import *
from s01_simpsons import _amb
import paneles as PN
from teoria_figuras import _fig

FIG = "bart_patineta2"
JUNTAS = [(.16, .52, "CODO", "gira 360°"), (.47, .40, "HOMBRO", "pin escondido"), (.38, .72, "CADERA", "bisagra")]   # relativo a la figura

def _rx_frame(c, t, t0, cx, cy, alto, dur):
    img = Image.open(os.path.join(os.environ["FIG_DIR"], FIG + ".png")).convert("RGBA")
    def cont(w, h, tl):
        L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); rx = PN.rayos_x(img, tl, h * .86)
        ox, oy = int(w / 2 - rx.width / 2), int(h * .1); L.alpha_composite(rx, (ox, oy)); d = ImageDraw.Draw(L)
        for i, (jx, jy, _, _) in enumerate(JUNTAS):   # pines metálicos que se encienden uno a uno
            if tl > 1.0 + i * .9:
                x, y = ox + jx * rx.width, oy + jy * rx.height; glow(L, x, y, 50, (200, 235, 255), 160)
                d.rounded_rectangle((x - 9, y - 26, x + 9, y + 26), 7, fill=(245, 250, 255, 255), outline=(120, 170, 220, 255), width=3)
        return L
    W_, H_ = P(980, 900), P(1180, 900)
    PN.panel(c, t, t0, cx, cy, W_, H_, "RAYOS X · BART", cont, dur)
    if t > t0 + .6 and t < t0 + dur:
        img_h = H_ * .86; img_w = img.width * img_h / img.height; ox = cx - img_w / 2; oy = cy - H_ / 2 + H_ * .1
        for i, (rx_, ry_, tit, sub) in enumerate(JUNTAS):
            x = ox + rx_ * img_w; y = oy + ry_ * img_h
            tx = cx + (-W_ * .32 if rx_ < .4 else W_ * .3); ty = y - P(70, 50) + i * 10
            PN.callout(c, t, t0 + 1.0 + i * .9, x, y, tx, ty, tit, sub, [(255, 80, 80), (255, 200, 60), (90, 200, 255)][i])

def e_demo1():
    def f(t, d):
        c, cam = fondo_vivo(26, t, d, 1, prof=True)
        figura(c, FIG, W / 2, PISO, FH * 1.0, t, "sube")
        PN.callout(c, t, 1.2, W * .5, H * .3, W * .76, H * .17, "BART", "figura de 5 pulgadas", (255, 90, 50))
        return vineta(c, 130) or c
    return _amb(S("foto", f), 26)

def e_demo2():
    def f(t, d):
        c, cam = fondo_vivo(26, t, d, 2, prof=True)
        figura(c, FIG, W / 2, PISO, FH * 1.0, t, "sube", alpha=.6)
        _rx_frame(c, t, .2, W / 2, P(1020, 560), 0, d - .3)
        return vineta(c, 130) or c
    return _amb(S("rayosx", f), 26, "misterio")

def e_demo3():
    def f(t, d):
        c, cam = fondo_vivo(30, t, d, 1, prof=True)
        figura(c, FIG, W / 2, PISO, FH * .9, t, "sube", alpha=.55)
        capas = [("pintura", (255, 210, 40), .16), ("base", (240, 240, 230), .08), ("plástico PVC", (250, 190, 120), .5), ("núcleo", (210, 150, 90), .26)]
        PN.panel(c, t, .2, W / 2, P(1050, 560), P(980, 1000), P(720, 640), "CORTE DEL BRAZO",
                 lambda w, h, tl: PN.corte_capas(w, h, tl, capas, pin=True, particulas=((255, 255, 255), 14), flecha=(255, 80, 80)), d - .3)
        PN.callout(c, t, 2.2, W * .66, P(880, 400), W * .78, P(640, 210), "PIN", "sostiene la articulación", (90, 200, 255))
        return vineta(c, 130) or c
    return _amb(S("corte", f), 30, "tension")

if __name__ == "__main__":
    out = sys.argv[1]
    esc = preparar([
        L(e_demo1(), "Así se ve por dentro una figura de Bart.", "dentro", "bart"),
        L(e_demo2(), "Con rayos equis verías sus articulaciones: el codo, el hombro y la cadera. Cada una esconde un pin, que le deja mover el cuerpo.", "rayos", "pin"),
        L(e_demo3(), "Y si la cortas, encuentras varias capas de pintura, una base, el plástico, y el pin que lo sostiene todo.", "capas", "pin"),
    ])
    if os.environ.get("FOTO"):
        fr = [e[0](t, 7.0).convert("RGB").resize((W // 3, H // 3)) for e in esc for t in (1.2, 3.5, 6.0)]
        sh = Image.new("RGB", (fr[0].width * 3, fr[0].height * 3)); [sh.paste(im, ((i % 3) * fr[0].width, (i // 3) * fr[0].height)) for i, im in enumerate(fr)]; sh.save(out); sys.exit()
    render(esc, out, musica="sitcom", pron=PRON, estilo="neon", colores=COLORES, formato="vertical", y_sub=250)
