"""Máscara LED sobre la boca del narrador (idea de Fernando, 28-nov-2026).
Con la boca tapada no hace falta sincronizar labios: las tomas se usan largas y a 1x.
- puntos(clip): detecta los 106 puntos de la cara por cuadro (insightface) y los guarda en <clip>.cara.json
- dibujar(img_rgba, lm, nivel, t): pinta la máscara y las luces LED que se encienden con la voz (nivel 0..1)
"""
import os, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter

MODELOS = os.environ.get("MODELOS_CARA", "/home/claude/modelos")
_app = None

def _detector():
    global _app
    if _app is None:
        from insightface.app import FaceAnalysis
        _app = FaceAnalysis(name="buffalo_s", root=MODELOS, allowed_modules=["detection", "landmark_2d_106"], providers=["CPUExecutionProvider"])
        _app.prepare(ctx_id=-1, det_size=(640, 640))
    return _app

_LUT = np.array([((i / 255) ** .55) * 255 for i in range(256)], np.uint8)

def _cara(app, im):
    """Aclara la sombra de la capucha y repite la detección ampliada x2 sobre la cara: así la boca cae en su sitio."""
    b = cv2.LUT(im, _LUT); fs = app.get(b)
    if not fs: return None
    f = max(fs, key=lambda x: (x.bbox[2] - x.bbox[0]) * (x.bbox[3] - x.bbox[1]))
    x0, y0, x1, y1 = f.bbox; pw, ph = (x1 - x0) * .6, (y1 - y0) * .6
    X0, Y0 = int(max(0, x0 - pw)), int(max(0, y0 - ph)); X1, Y1 = int(min(im.shape[1], x1 + pw)), int(min(im.shape[0], y1 + ph))
    z = 2 if (X1 - X0) < 700 else 1
    cr = cv2.resize(b[Y0:Y1, X0:X1], None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); fs2 = app.get(cr)
    if not fs2: return f.landmark_2d_106.astype(float)
    g = max(fs2, key=lambda x: (x.bbox[2] - x.bbox[0]) * (x.bbox[3] - x.bbox[1]))
    return g.landmark_2d_106.astype(float) / z + [X0, Y0]

def puntos(clip, forzar=False):
    out = clip.rsplit(".", 1)[0] + ".cara.json"
    if os.path.exists(out) and not forzar: return json.load(open(out))
    app = _detector(); cap = cv2.VideoCapture(clip); res = []; prev = None
    while True:
        ok, im = cap.read()
        if not ok: break
        lm = _cara(app, im)
        if lm is not None:
            prev = lm if prev is None else prev * .45 + lm * .55   # suaviza el temblor
        res.append(None if prev is None else prev.round(2).tolist())
    first = next((r for r in res if r is not None), None)
    res = [r if r is not None else first for r in res]
    json.dump(res, open(out, "w")); return res

# contorno de la cara de oreja a oreja pasando por la barbilla (orden de insightface 2d106)
IZQ = [12, 13, 14, 15, 16, 2, 3, 4, 5, 6, 7, 8]
DER = [24, 23, 22, 21, 20, 19, 18, 32, 31, 30, 29, 28]
NEON = (60, 255, 170)
FUCSIA = (255, 40, 200)

COLORES_NEON = [(60, 255, 170), (255, 40, 200), (40, 220, 255), (170, 70, 255), (255, 230, 50), (255, 90, 40)]

def color_letrero(t, per=1.1, fade=.15):
    """Recorre varios colores neón como un letrero LED, con cambios rápidos."""
    k = int(t // per); x = min(1, (t % per) / fade)
    a = COLORES_NEON[(k - 1) % len(COLORES_NEON)]; b = COLORES_NEON[k % len(COLORES_NEON)]
    return tuple(int(b[i] * x + a[i] * (1 - x)) for i in range(3))

def _poligono(lm):
    lm = np.asarray(lm); fh = np.linalg.norm(lm[0] - lm[74]) or 1
    abajo = (lm[0] - lm[74]) / fh; der = (lm[27] - lm[11]); der = der / (np.linalg.norm(der) or 1)
    pts = [lm[i] for i in IZQ] + [lm[0] + abajo * fh * .10] + [lm[i] for i in DER]
    # borde superior: justo debajo de la nariz (aprobado por Fernando, 28-nov)
    # pero siempre por encima del labio superior (63-71-67) con margen, para que nunca asome la boca
    def alto(i, k):
        p_ = lm[i] + abajo * fh * k
        labio = min((lm[j] for j in (63, 71, 67, 52, 61)), key=lambda q: float(np.dot(q, abajo)))
        lim = float(np.dot(labio, abajo)) - fh * .09
        d = float(np.dot(p_, abajo)) - lim
        return p_ - abajo * d if d > 0 else p_
    pts += [alto(84, .03) + der * fh * .07, alto(85, .01), alto(80, .02), alto(79, .01), alto(78, .03) - der * fh * .07]
    # el contorno exterior se abre un poco para cubrir la barba hasta las orejas
    c = np.mean(pts, axis=0)
    pts = [c + (p - c) * 1.06 for p in pts]
    return np.array(pts), fh, abajo, der

def dibujar(img, lm, nivel, t=0.0, col=None, tono=1.0):
    """img: PIL RGBA del cuadro. lm: 106 puntos en coordenadas de img. nivel: volumen de la voz 0..1."""
    if lm is None: return img
    if col is None: col = color_letrero(t)
    W, H = img.size; pts, fh, abajo, der = _poligono(lm)
    x0, y0 = np.floor(pts.min(0) - fh * .3).astype(int); x1, y1 = np.ceil(pts.max(0) + fh * .3).astype(int)
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0: return img
    S = 3; w, h = (x1 - x0) * S, (y1 - y0) * S   # supermuestreo para bordes limpios
    P = [((x - x0) * S, (y - y0) * S) for x, y in pts]
    alfa = Image.new("L", (w, h), 0); ImageDraw.Draw(alfa).polygon(P, fill=255)
    alfa = alfa.filter(ImageFilter.GaussianBlur(S * 1.2))
    # tela negra mate con volumen: más clara al centro, sombra en los bordes y bajo la nariz
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = np.mean([p[0] for p in P]), np.mean([p[1] for p in P])
    r = np.sqrt(((xx - cx) / (w * .5)) ** 2 + ((yy - cy) / (h * .55)) ** 2)
    base = np.clip(34 - r * 26, 6, 40)
    tela = np.stack([base * .9, base * .9, base * 1.05], -1)
    ruido = np.random.default_rng(7).normal(0, 2.2, (h, w, 1)); tela = np.clip(tela + ruido, 0, 255)
    borde = np.asarray(alfa.filter(ImageFilter.GaussianBlur(S * 5)), np.float32) / 255
    tela *= (.55 + .45 * borde[..., None])
    tela *= tono
    capa = Image.fromarray(np.dstack([tela.astype(np.uint8), np.asarray(alfa)]), "RGBA")
    # luces LED: una boca de puntos que se abre con la voz (ecualizador)
    lm_ = np.asarray(lm); boca = np.mean(lm_[52:72], 0); ancho = np.linalg.norm(lm_[61] - lm_[52]) * 1.7
    led = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dl = ImageDraw.Draw(led)
    cols, paso = 11, ancho / 11; rad = max(1.5, paso * .26) * S
    alto_max = fh * .17
    for i in range(cols):
        u = (i - (cols - 1) / 2) / ((cols - 1) / 2)
        forma = (1 - u * u) ** .6
        osc = .75 + .25 * np.sin(t * 17 + i * 1.7)
        hgt = alto_max * forma * min(1, nivel * 1.35) * osc
        nfil = int(round(hgt / paso))
        for j in range(-nfil, nfil + 1):
            p = boca + der * u * ancho / 2 + abajo * j * paso
            q = ((p[0] - x0) * S, (p[1] - y0) * S)
            a = 255 if abs(j) < nfil or nfil == 0 else 170
            dl.ellipse([q[0] - rad, q[1] - rad, q[0] + rad, q[1] + rad], fill=col + (a,))
    brillo = led.filter(ImageFilter.GaussianBlur(S * 3.5))
    capa = Image.alpha_composite(capa, brillo); capa = Image.alpha_composite(capa, brillo); capa = Image.alpha_composite(capa, led)
    capa.putalpha(Image.fromarray(np.minimum(np.asarray(capa.getchannel("A")), np.asarray(alfa))))
    capa = capa.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    # resplandor de las luces sobre la piel y la capucha alrededor
    halo = brillo.resize((x1 - x0, y1 - y0), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8))
    halo.putalpha(halo.getchannel("A").point(lambda v: int(v * .35 * min(1, nivel * 1.5))))
    img.alpha_composite(halo, (x0, y0)); img.alpha_composite(capa, (x0, y0))
    return img
