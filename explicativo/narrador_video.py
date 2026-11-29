"""Narrador con video real (clips que genera Fernando) sincronizado con la voz.

Cada clip trae la apertura de boca medida cuadro a cuadro (biblioteca/narrador/<estilo>/boca.json,
herramientas/medir_boca.py). Para cada escena se arma una edición de los clips cuya boca sigue a la
voz: trozos de ~0,3 s elegidos por parecido de apertura, velocidad ajustable (0,8x–1,2x) y, cuando hay
que saltar a otro punto, fundido corto. En silencios se eligen tramos con la boca cerrada.
"""
import os, json, glob, math, subprocess
import numpy as np
from PIL import Image, ImageFilter
import lib, motor
from lib import W, H, HORIZONTAL

HERE = os.path.dirname(os.path.abspath(__file__))
BIB = os.path.join(os.path.dirname(HERE), "biblioteca", "narrador")
CACHE = "/tmp/narrador_frames"
FPS_SRC = 24.
RATES = (.64, .72, .8, .88, .96)        # cuadros de origen por cuadro de salida (0,8 = tiempo real)
K = 9                                    # cuadros por trozo (0,3 s)
MASCARA = os.environ.get("NARR_MASCARA", "1") == "1"   # máscara LED roja (terror), tomas largas sin cortes


def _frames(estilo, ori, nombre):
    d = os.path.join(CACHE, estilo, ori, nombre)
    if not os.path.isdir(d) or not os.listdir(d):
        os.makedirs(d, exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(BIB, estilo, ori, nombre + ".mp4"), "-q:v", "2", f"{d}/%05d.jpg"], check=True)
    return sorted(glob.glob(f"{d}/*.jpg"))


def _norm(v):
    v = np.array([np.nan if x is None else x for x in v], float)
    if np.isnan(v).any():   # huecos sin cara: interpolar
        i = np.arange(len(v)); ok = ~np.isnan(v); v = np.interp(i, i[ok], v[ok])
    v = np.convolve(v, [.25, .5, .25], "same")
    lo, hi = np.percentile(v, 8), np.percentile(v, 97)
    return np.clip((v - lo) / max(1e-6, hi - lo), 0, 1)


class NarradorVideo:
    def __init__(self, estilo="terror", zoom=1.0, foco_y=.0):
        self.ori = "h" if HORIZONTAL else "v"; self.zoom, self.foco_y = zoom, foco_y
        data = json.load(open(os.path.join(BIB, estilo, "boca.json")))
        self.clips = []
        for nombre in sorted(os.path.basename(p)[:-4] for p in glob.glob(os.path.join(BIB, estilo, self.ori, "*.mp4"))):
            d = data[f"{self.ori}/{nombre}"]; fr = _frames(estilo, self.ori, nombre)
            bb = np.array([b for b in d["bbox"] if b]); cx = float(np.median((bb[:, 0] + bb[:, 2]) / 2)); cy = float(np.median((bb[:, 1] + bb[:, 3]) / 2)); fh = float(np.median(bb[:, 3] - bb[:, 1]))
            self.clips.append(dict(mp4=os.path.join(BIB, estilo, self.ori, nombre + ".mp4"), frames=fr, m=_norm(d["boca"])[:len(fr)], cx=cx, cy=cy, fh=fh))
        self.uso = [np.zeros(len(c["frames"])) for c in self.clips]
        self._esc = None; self._plan = None; self._lru = {}

    # ------------------------------------------------------------------ edición sincronizada
    def _M(self, c, pos):
        m = self.clips[c]["m"]; pos = np.clip(pos, 0, len(m) - 1); i = np.floor(pos).astype(int); j = np.minimum(i + 1, len(m) - 1); a = pos - i
        return m[i] * (1 - a) + m[j] * a

    def planificar(self, lv, lead, nf):
        """Velocidad real (24 fps del clip), sin acelerar. Solo se cambia de tramo en las pausas de la voz,
        con fundido suave; cada frase se reproduce de corrido desde el tramo cuya boca mejor la sigue."""
        T = np.zeros(nf); off = int(round(lead * 30)) - 1
        for f in range(nf):
            k = f - off
            if 0 <= k < len(lv): T[f] = lv[k]
        T = np.clip(T / max(.35, np.percentile(T[T > 0], 85) if (T > 0).any() else 1), 0, 1)
        habla = T > .08; tramos = []; f = 0           # tramos: frases y pausas (pausas cortas < 0,3 s se unen a la frase)
        while f < nf:
            g = f
            while g < nf and habla[g] == habla[f]: g += 1
            tramos.append([f, g, bool(habla[f])]); f = g
        uni = []
        for t in tramos:
            if uni and (not t[2] and t[1] - t[0] < 9 or uni[-1][2] == t[2] or (not uni[-1][2] and uni[-1][1] - uni[-1][0] < 9)):
                uni[-1][1] = t[1]; uni[-1][2] = uni[-1][2] or t[2]
            else: uni.append(t)
        piezas = []   # frases largas: partir en huecos entre palabras (piezas de 0,8 s o más) para seguir mejor la boca
        for a, b, h in uni:
            if not h or b - a < 48: piezas.append((a, b, h)); continue
            ini = a
            while b - ini >= 48:
                seg = T[ini + 24:min(b - 24, ini + 60)]
                if not len(seg): break
                cut = ini + 24 + int(np.argmin(seg)); piezas.append((ini, cut, h)); ini = cut
            piezas.append((ini, b, h))
        uni = piezas
        R = .8; plan = []; cur = None
        for a, b, _ in uni:
            n = b - a; tgt = T[a:b]; idx = np.arange(n); best = None
            for c, cl in enumerate(self.clips):
                L = len(cl["m"]); maxs = L - 2 - R * n
                if maxs < 0: continue
                starts = np.arange(0, maxs + 1, 1.0); P = starts[:, None] + R * idx[None, :]
                cost = np.abs(self._M(c, P) - tgt[None, :]).mean(1) + .04 * self.uso[c][starts.astype(int)]
                if cur is not None: cost = cost + (.06 if cur[0] == c else .35)
                if cur is not None and cur[0] == c:   # seguir de corrido sin corte si viene bien
                    cont = cur[1] + R
                    if cont <= maxs:
                        cc = np.abs(self._M(c, cont + R * idx) - tgt).mean() + .04 * self.uso[c][int(cont)]
                        if best is None or cc < best[0]: best = (cc, c, cont, False)
                j = int(np.argmin(cost))
                if best is None or cost[j] < best[0]: best = (float(cost[j]), c, float(starts[j]), cur is not None)
            if best is None:   # frase más larga que cualquier clip: recorrer el más largo en bucle
                c = int(np.argmax([len(cl["m"]) for cl in self.clips])); L = len(self.clips[c]["m"]) - 2
                best = (0, c, 0., cur is not None); pos = (R * idx) % L
            else: pos = best[2] + R * idx
            _, c, _, salto = best
            for i, p in enumerate(pos):
                fade = None
                if salto and i < 8 and cur is not None:
                    pc, ps = cur; fade = (pc, min(ps + R * (i + 1), len(self.clips[pc]["frames"]) - 1), (i + 1) / 9)
                plan.append((c, float(p), fade))
            cur = (c, float(pos[-1]))
            u = self.uso[c]; u *= .9; u[max(0, int(pos[0]) - 24):int(pos[-1]) + 24] += 1
        return plan

    # ------------------------------------------------------------------ cuadros
    def _img(self, c, p):
        k = (c, int(round(p)))
        if k not in self._lru:
            if len(self._lru) > 24: self._lru.pop(next(iter(self._lru)))
            fr = self.clips[c]["frames"]; self._lru[k] = Image.open(fr[min(len(fr) - 1, k[1])]).convert("RGB")
        return self._lru[k]

    # ------------------------------------------------------------------ máscara LED (aprobada 28-nov-2026)
    def _plan_toma_larga(self, nf):
        """Boca tapada por la máscara: una sola toma continua a velocidad real por aparición, sin cortes
        (va y vuelve si la escena es más larga). Cada aparición usa la toma menos usada y nunca la anterior."""
        import random
        self._n = getattr(self, "_n", 0) + 1; usos = self.__dict__.setdefault("_usos", {})
        rg = random.Random(hash(os.environ.get("SEMILLA", "")) % 100000 + self._n * 7919)
        ult = getattr(self, "_ult", None)
        c = sorted(range(len(self.clips)), key=lambda i: (i == ult, usos.get(i, 0), rg.random()))[0]
        self._ult = c; usos[c] = usos.get(c, 0) + 1
        L = len(self.clips[c]["frames"]) - 1; need = nf * .8
        p = rg.uniform(0, max(0, L - need)) if need < L else rg.uniform(0, L / 3); d = .8; plan = []
        if self._n == 1:   # 1.ª aparición (intro): misma toma y cuadro que la entrada quieta de 2 s, para que empate
            c, p = 0, 0.; usos[c] = usos.get(c, 0) + 1; self._ult = c; L = len(self.clips[c]["frames"]) - 1
        for _ in range(nf):
            plan.append((c, p, None))
            if not 0 <= p + d <= L: d = -d
            p += d
        return plan

    def _mascara(self, c, p, im, t, voz, lead):
        import sys
        h = os.path.join(os.path.dirname(HERE), "herramientas")
        if h not in sys.path: sys.path.insert(0, h)
        os.environ.setdefault("MODELOS_CARA", "/home/claude/narr")
        import mascara as M
        caras = self.__dict__.setdefault("_caras", {})
        if c not in caras: caras[c] = M.puntos(self.clips[c]["mp4"])
        lms = caras[c]; lm = lms[min(len(lms) - 1, int(round(p)))]
        nivel = 0.
        if voz is not None and len(voz):
            if getattr(self, "_vref", (None,))[0] is not voz:
                v = np.asarray(voz, float); ref = max(1e-6, np.percentile(v[v > 0], 90) if (v > 0).any() else 1)
                sm = np.clip(v / ref, 0, 1).copy()
                for k in range(1, len(sm)): sm[k] = max(sm[k], sm[k - 1] * .7)
                self._vref = (voz, sm)
            sm = self._vref[1]; k = int((t - lead) * 30)
            if 0 <= k < len(sm): nivel = float(sm[k])
        rojo = (255, int(25 + 20 * math.sin(t * 3.1)), int(25 + 15 * math.sin(t * 2.3)))   # terror: solo luz roja
        out = im.convert("RGBA"); M.dibujar(out, lm, nivel, t, col=rojo, tono=.7); return out

    def escena(self, z0=1.0, z1=1.15, cy=.42, nombre="anf"):
        zoom, foco_y = self.zoom, self.foco_y; masc = MASCARA
        if masc: z0, z1, zoom = 1.0, 1.03, 1.0   # plano abierto, sin acercamientos bruscos
        def f(t, d):
            voz, lead = getattr(f, "voz", None), getattr(f, "lead", .15); nf = max(1, int(round(d * 30)))
            if voz is None and motor.__dict__.get("ESCENA"): voz, lead = motor.ESCENA["lv"], motor.ESCENA["lead"]
            key = (id(voz), nf)
            if self._esc != key:
                self._esc = key
                self._plan = self._plan_toma_larga(nf) if masc else self.planificar(voz if voz is not None else np.zeros(1), lead, nf)
            i = min(len(self._plan) - 1, max(0, int(round(t * 30))))
            if masc and voz is not None and len(voz):   # quieto hasta que empieza a hablar: ahí se mueve y se encienden las luces
                k0 = int(lead * 30) + int(np.argmax(np.asarray(voz) > .08)); i = max(0, i - k0)
            c, p, fade = self._plan[i]; im = self._img(c, p)
            if fade: im = Image.blend(self._img(fade[0], fade[1]), im, fade[2])
            if masc: im = self._mascara(c, p, im, t, voz, lead)
            cl = self.clips[c]; SW, SH = im.size
            z = (min(z0, z1) + (max(z0, z1) - min(z0, z1)) * .5 * (1 - math.cos(math.pi * min(1, t / max(d, .1))))) * zoom
            z = max(1.0, z * (1 + (0 if masc else .004 * math.sin(t * 1.6))))
            w, h = SW / z, SH / z
            fx = cl["cx"]; fy = cl["cy"] + cl["fh"] * foco_y
            x0 = min(max(fx - w / 2, 0), SW - w); y0 = min(max(fy - h * (.42 if zoom > 1.2 else cy), 0), SH - h)
            out = im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).convert("RGBA")
            if t < .25 and not masc: out.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * (1 - t / .25)))))
            return out
        f.__name__ = nombre; return f


def disponible(estilo="terror"):
    ori = "h" if HORIZONTAL else "v"
    return os.path.exists(os.path.join(BIB, estilo, "boca.json")) and bool(glob.glob(os.path.join(BIB, estilo, ori, "*.mp4")))
