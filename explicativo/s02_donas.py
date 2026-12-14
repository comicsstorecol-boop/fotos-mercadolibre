"""Short viral (fórmula del explicador vectorial): ¿Cuántas donas necesitó Homero para llegar a 300 libras? (King-Size Homer, T7E7, 1995)
python3 s02_donas.py salida.mp4  |  HOJA=1 python3 s02_donas.py hoja.jpg
Cuenta: 300 - 239 = 61 libras; regla clásica aproximada 3.500 cal por libra -> 213.500 cal; dona glaseada clásica 190 cal -> ~1.124 donas; /12 -> ~94 cajas."""
import os, sys
from s01_simpsons import *
from s01_simpsons import _amb
import efectos_vector as EV

DONA = EV.icono_dona(520)

def _dona_en(c, t, x, y, w, t0=0, estilo="rebote"):
    e = MV.entrada(t, t0, estilo); im = DONA.resize((int(w * max(.05, e["escala"])),) * 2, Image.LANCZOS).rotate(t * 25, resample=Image.BICUBIC)
    glow(c, x, y + e["dy"], w * .7, (255, 120, 190), int(110 * e["alpha"])); c.alpha_composite(im, (int(x - im.width / 2), int(y + e["dy"] - im.height / 2)))

def e_gancho():
    def f(t, d):
        c, cam = fondo_vivo(26, t, d, 4, prof=True, z=(1.15, 1.0))
        figura(c, "homer_rey", W / 2, PISO, FH * .95, t, "sube")
        for i, (x, y) in enumerate([(.18, .3), (.82, .26), (.2, .62), (.84, .6)]): _dona_en(c, t, W * x, H * y, 170, .2 + i * .15)
        e = MV.entrada(t, .1, "golpe"); texto(c, "¿CUÁNTAS DONAS?", W / 2, H * .17, int(96 * e["escala"]), (255, 255, 255), alpha=e["alpha"], glow_col=ROSA, stroke=8)
        return shake(vineta(c, 130) or c, t, 8)
    return _amb(S("impacto", f), 26, "top")

def e_peso(n_fondo, fig, valor, unidad, t0=.4, titulo=None):
    def f(t, d):
        c, cam = fondo_vivo(n_fondo, t, d, 1, prof=True)
        figura(c, fig, W / 2, PISO, FH * 1.0, t, "sube")
        EV.contador_chip(c, t, t0, W / 2, H * .28, valor, unidad, 110, col=AMARILLO)
        if titulo: chip(c, titulo, W / 2, H * .37, ROSA, 42, MV.tween(t, t0 + .6, .3, "back_out"))
        return vineta(c, 130) or c
    return _amb(S("dato", f), n_fondo)

def e_dona_cal():
    def f(t, d):
        c = Image.new("RGBA", (W, H), (30, 20, 28, 255)); c, cam = fondo_vivo(25, t, d, 2, prof=True)
        c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 110)))
        _dona_en(c, t, W / 2, H * .45, 620, .1, "zoom"); EV.contador_chip(c, t, .6, W / 2, H * .72, 190, "calorías", 96, col=ROSA)
        return vineta(c, 130) or c
    return _amb(S("dato", f), 25)

def e_regla():
    def f(t, d):
        c, cam = fondo_vivo(9, t, d, 1, prof=True); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
        chip(c, "1 LIBRA DE PESO", W / 2, H * .36, CIELO, 64, MV.tween(t, .3, .35, "back_out")); texto(c, "=", W / 2, H * .46, 110, (255, 255, 255), alpha=MV.tween(t, .8, .3))
        EV.contador_chip(c, t, 1.0, W / 2, H * .56, 3500, "calorías", 110, col=AMARILLO)
        chip(c, "REGLA CLÁSICA (APROXIMADA)", W / 2, H * .68, CIELO, 40, MV.tween(t, 1.6, .3, "back_out"))
        return vineta(c, 130) or c
    return _amb(S("dato", f), 9, "tension")

def e_mosaico():
    ic = DONA
    def f(t, d):
        c = Image.new("RGBA", (W, H), (26, 18, 26, 255)); EV.mosaico(c, t, .1, ic, 1124, W, H, d * .7)
        c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(90 * MV.tween(t, d * .6, .4)))))
        EV.contador_chip(c, t, d * .5, W / 2, H * .5, 1124, "donas", 120, col=ROSA)
        return vineta(c, 160) or c
    return _amb(S("mosaico", f), 25, "epico")

def e_cajas():
    def f(t, d):
        c, cam = fondo_vivo(30, t, d, 2, prof=True); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 100)))
        for i in range(12): _dona_en(c, t, W * (.2 + (i % 4) * .2), H * (.3 + (i // 4) * .12), 170, .1 + i * .06)
        EV.contador_chip(c, t, 1.0, W / 2, H * .7, 94, "cajas de 12", 110, col=AMARILLO)
        return vineta(c, 130) or c
    return _amb(S("dato", f), 30, "epico")

def e_peligro():
    base = Image.open(os.path.join(os.environ["FIG_DIR"], "homer_rey.png")).convert("RGBA")
    def f(t, d):
        c, cam = fondo_vivo(23, t, d, 4, prof=True, z=(1.0, 1.12)); k = MV.tween(t, .3, d * .8, "p2_in")
        h = FH * 1.0; im = EV.calentar(base, k).resize((int(base.width * h / base.height), int(h)), Image.LANCZOS)
        glow(c, W / 2, PISO - h * .45, h * .6, (255, 120, 40), int(160 * k)); c.alpha_composite(im, (int(W / 2 - im.width / 2), int(PISO - h)))
        EV.vapor(c, t, W / 2, PISO - h * .9, 280, int(150 * k)); EV.anillo_carga(c, t, .3, W / 2, PISO - h * .5, h * .5, dur=d * .8)
        EV.rayos_electricos(c, t, W * .62, H * .2, 240, (150, 255, 120))
        chip(c, "¡CASI UN DESASTRE NUCLEAR!", W / 2, H * .14, ROJO, 46, MV.tween(t, 1.0, .3, "back_out"))
        return shake(vineta(c, 130) or c, t, 8 * k)
    return _amb(S("calor", f), 23, "tension")

def guion():
    return preparar([
        L(e_gancho(), "¿Cuántas donas tendría que comer Homero para llegar a trescientas libras?", "donas", "trescientas"),
        L(e_peso(26, "homer_clasico", 239, "libras", titulo="HOMERO TAMAÑO KING · 1995"), "En el capítulo Homero tamaño king, Homero pesa doscientas treinta y nueve libras.", "doscientas", "libras"),
        L(e_peso(5, "homer_rey", 61, "libras más", titulo="META: 300 PARA TRABAJAR DESDE CASA"), "Y quiere llegar a trescientas, para trabajar desde la casa. Le faltan sesenta y una libras.", "casa", "sesenta"),
        L(e_dona_cal(), "Una dona glaseada clásica tiene unas ciento noventa calorías.", "dona", "noventa"),
        L(e_regla(), "Y según la regla clásica, una libra son, más o menos, tres mil quinientas calorías.", "regla", "quinientas"),
        L(e_mosaico(), "Haz la cuenta: necesitaría unas mil ciento veinticuatro donas de más.", "cuenta", "veinticuatro"),
        L(e_cajas(), "Eso son casi noventa y cuatro cajas de una docena.", "noventa", "docena"),
        L(e_peligro(), "Y lo peor: en el capítulo lo logra… pero su plan casi provoca un desastre nuclear.", "logra", "nuclear"),
        L(e_cta_s(youtube=True), "Envíaselo a ese amigo que no perdona una dona. Y comenta SIMPSON: la historia completa está en nuestro canal.", "amigo", "simpson"),
    ])

if __name__ == "__main__":
    out = sys.argv[1]; esc = guion()
    if os.environ.get("HOJA"):
        fr = [e[0](t, 4.0).convert("RGB").resize((W // 5, H // 5)) for e in esc for t in (1.0, 3.5)]
        n = len(fr); cols = 6; sh = Image.new("RGB", (fr[0].width * cols, fr[0].height * ((n + cols - 1) // cols)))
        [sh.paste(im, ((i % cols) * fr[0].width, (i // cols) * fr[0].height)) for i, im in enumerate(fr)]; sh.save(out); sys.exit()
    render(esc, out, musica="sitcom", pron=PRON, estilo="neon", colores=(ROSA, AMARILLO), formato="vertical", y_sub=250)
