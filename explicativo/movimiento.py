"""Movimiento natural para la Fábrica (idea tomada de GSAP y Motion Skills, hecho en Python).

Las cosas no se mueven a velocidad fija como un robot: arrancan, frenan, se pasan un poco y vuelven.

Curvas (todas reciben k en 0..1 y devuelven 0..1, salvo back/elastic que se pasan un poco):
    lineal, p1_out .. p4_out, p2_in, p2_inout, p3_inout, expo_out, back_out, elastic_out, bounce_out
Ayudas:
    tween(t, inicio, dur, curva)          -> 0..1 ya con la curva aplicada
    valor(t, inicio, dur, a, b, curva)    -> interpola de a a b
    entrada(t, inicio, estilo)            -> dict(dx, dy, escala, alpha, rot) para usar con lib.place
    pop(t, t0, dur=.22, fuerza=.18)       -> escala de "golpe" (sube, se pasa y se asienta en 1)
    camara(img, t, dur, z0, z1, dx, dy, curva) -> igual que lib.camera pero con curva elegible
Estilos de entrada: "sube", "baja", "izq", "der", "zoom", "golpe", "rebote", "giro", "fundido".
"""
import math

def _c(k): return 0. if k <= 0 else 1. if k >= 1 else k

def lineal(k): return _c(k)
def p1_out(k): k = _c(k); return 1 - (1 - k) ** 2
def p2_out(k): k = _c(k); return 1 - (1 - k) ** 3
def p3_out(k): k = _c(k); return 1 - (1 - k) ** 4
def p4_out(k): k = _c(k); return 1 - (1 - k) ** 5
def p2_in(k): k = _c(k); return k ** 3
def p2_inout(k): k = _c(k); return 4 * k ** 3 if k < .5 else 1 - (-2 * k + 2) ** 3 / 2
def p3_inout(k): k = _c(k); return 8 * k ** 4 if k < .5 else 1 - (-2 * k + 2) ** 4 / 2
def expo_out(k): k = _c(k); return 1. if k >= 1 else 1 - 2 ** (-10 * k)
def sine_inout(k): k = _c(k); return -(math.cos(math.pi * k) - 1) / 2

def back_out(k, s=1.70158):
    """Se pasa un poco del destino y vuelve (rebote suave de los títulos)."""
    k = _c(k); c3 = s + 1
    return 1 + c3 * (k - 1) ** 3 + s * (k - 1) ** 2

def elastic_out(k, amp=1., periodo=.35):
    k = _c(k)
    if k in (0., 1.): return k
    return amp * 2 ** (-10 * k) * math.sin((k - periodo / 4) * (2 * math.pi) / periodo) + 1

def bounce_out(k):
    """Rebota contra el piso como una pelota."""
    k = _c(k); n, d = 7.5625, 2.75
    if k < 1 / d: return n * k * k
    if k < 2 / d: k -= 1.5 / d; return n * k * k + .75
    if k < 2.5 / d: k -= 2.25 / d; return n * k * k + .9375
    k -= 2.625 / d; return n * k * k + .984375

CURVAS = {n: f for n, f in globals().items() if callable(f) and not n.startswith("_") and n not in ("tween", "valor", "entrada", "pop", "camara")}

def _curva(c): return CURVAS[c] if isinstance(c, str) else c

def tween(t, inicio, dur, curva="p2_out"):
    return _curva(curva)((t - inicio) / max(1e-6, dur))

def valor(t, inicio, dur, a, b, curva="p2_out"):
    return a + (b - a) * tween(t, inicio, dur, curva)

_ESTILOS = {   # (dx, dy, escala inicial, rot, curva, duración)
    "sube": (0, 90, 1., 0, "p3_out", .5), "baja": (0, -90, 1., 0, "p3_out", .5),
    "izq": (-160, 0, 1., 0, "p3_out", .5), "der": (160, 0, 1., 0, "p3_out", .5),
    "zoom": (0, 0, .6, 0, "back_out", .55), "golpe": (0, 0, 1.6, 0, "p4_out", .35),
    "rebote": (0, -260, 1., 0, "bounce_out", .9), "giro": (0, 40, .7, -12, "back_out", .6),
    "fundido": (0, 0, 1., 0, "p1_out", .4),
}

def entrada(t, inicio=0., estilo="sube", dur=None):
    """Valores para animar la aparición de algo: usar dx/dy sobre la posición, escala y alpha en lib.place."""
    dx, dy, s0, r0, cv, d0 = _ESTILOS[estilo]; k = tween(t, inicio, dur or d0, cv)
    alpha = p1_out((t - inicio) / max(1e-6, (dur or d0) * .6))
    return dict(dx=dx * (1 - k), dy=dy * (1 - k), escala=s0 + (1 - s0) * k, alpha=alpha, rot=r0 * (1 - k))

def pop(t, t0, dur=.22, fuerza=.18):
    """Escala de golpe: 1 -> 1+fuerza -> 1 (la palabra que se está diciendo 'salta')."""
    k = (t - t0) / max(1e-6, dur)
    if k <= 0 or k >= 1.6: return 1.
    if k < 1: return 1 + fuerza * back_out(k) * (1 - k * .4)
    return 1 + fuerza * .6 * (1 - p2_out((k - 1) / .6))

def camara(img, t, dur, z0=1.0, z1=1.08, dx=0, dy=0, curva="sine_inout"):
    """Movimiento de cámara con curva (por defecto arranca y frena suave)."""
    from PIL import Image
    W, H = img.size; k = tween(t, 0, dur, curva); z = z0 + (z1 - z0) * k
    big = img.resize((int(W * z), int(H * z)), Image.BILINEAR)
    ox = (big.width - W) / 2 + dx * k; oy = (big.height - H) / 2 + dy * k
    return big.crop((int(ox), int(oy), int(ox) + W, int(oy) + H))
