"""Demo de efectos_vector.py con la figura de Homero en la planta nuclear (vertical, voz B).
python3 demo_vector.py salida.mp4  |  FOTO=1 python3 demo_vector.py hoja.jpg"""
import os, sys
from s01_simpsons import *
from s01_simpsons import _amb
import efectos_vector as EV

FIG = "homer_clasico"
def _fig_img():
    return Image.open(os.path.join(os.environ["FIG_DIR"], FIG + ".png")).convert("RGBA")

def e1():
    def f(t, d):
        c, cam = fondo_vivo(23, t, d, 3, z=(1.0, 1.12))
        EV.ondas(c, t, W * .62, H * .28); EV.rayos_electricos(c, t, W * .62, H * .3, 260)
        figura(c, FIG, W / 2, PISO, FH * .8, t, "sube")
        return vineta(c, 130) or c
    return _amb(S("foto", f), 23)

def e2():
    def f(t, d):
        c, cam = fondo_vivo(5, t, d, 0, z=(1.25, 1.0))
        EV.ondas(c, t, W * .62, H * .35, (150, 255, 150)); EV.contador_chip(c, t, .4, W / 2, H * .62, 1_000_000_000, "W", 96)
        return vineta(c, 130) or c
    return _amb(S("dato", f), 5, "tension")

def e3():
    ic = EV.icono_microondas(600)
    def f(t, d):
        c = Image.new("RGBA", (W, H), (18, 16, 22, 255)); EV.mosaico(c, t, .2, ic, 1_000_000, W, H, d * .75)
        EV.contador_chip(c, t, d * .55, W / 2, H * .62, 1_000_000, "microondas", 84, col=(255, 200, 90))
        return vineta(c, 160) or c
    return _amb(S("mosaico", f), 20, "epico")

def e4():
    base = _fig_img()
    def f(t, d):
        c, cam = fondo_vivo(23, t, d, 4, prof=True, z=(1.0, 1.1)); k = MV.tween(t, .5, d * .8, "p2_in")
        h = FH * 1.05; im = EV.calentar(base, k).resize((int(base.width * h / base.height), int(h)), Image.LANCZOS)
        glow(c, W / 2, PISO - h * .45, h * .55, (255, 120, 40), int(160 * k))
        c.alpha_composite(im, (int(W / 2 - im.width / 2), int(PISO - h)))
        EV.vapor(c, t, W / 2, PISO - h * .85, 260, int(140 * k)); EV.anillo_carga(c, t, .5, W / 2, PISO - h * .5, h * .42, dur=d * .8)
        return shake(vineta(c, 130) or c, t, 6 * k)
    return _amb(S("calor", f), 23, "tension")

if __name__ == "__main__":
    out = sys.argv[1]
    esc = preparar([
        L(e1(), "Homero trabaja en una planta nuclear. ¿Sabes cuánta energía sale de una central como esa?", "planta", "energía"),
        L(e2(), "Un reactor grande produce unos mil millones de vatios.", "mil", "vatios"),
        L(e3(), "Eso alcanza para prender, al mismo tiempo, un millón de microondas.", "millón", "microondas"),
        L(e4(), "Y si el reactor se recalienta… mejor que Homero no esté de turno.", "recalienta", "turno"),
    ])
    if os.environ.get("FOTO"):
        fr = [e[0](t, 5.0).convert("RGB").resize((W // 4, H // 4)) for e in esc for t in (.6, 2.5, 4.5)]
        sh = Image.new("RGB", (fr[0].width * 6, fr[0].height * 2)); [sh.paste(im, ((i % 6) * fr[0].width, (i // 6) * fr[0].height)) for i, im in enumerate(fr)]; sh.save(out); sys.exit()
    render(esc, out, musica="sitcom", pron=PRON, estilo="neon", colores=COLORES, formato="vertical", y_sub=250)
