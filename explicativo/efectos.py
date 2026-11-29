"""Banco de efectos de sonido variados (pedido de Fernando, 28-nov-2026: el mismo whoosh en cada figura cansa).
- transicion(i): uno de 10 efectos distintos para cada cambio de escena, sin repetir los últimos 3.
- acento(nombre): golpes, tensión, terror, explosión, latido, etc. para los momentos fuertes.
- acentos_para(escenas): decide dónde va cada acento según el tipo de escena y las palabras de la frase.
Todo se genera con código (sin archivos ni derechos)."""
import numpy as np

SR = 22050
_rng = np.random.default_rng


def _lp(x, a):
    y = np.zeros_like(x); v = 0.
    for i in range(len(x)): v += a * (x[i] - v); y[i] = v
    return y


def _lpv(x, alphas):
    y = np.zeros_like(x); v = 0.
    for i in range(len(x)): v += alphas[i] * (x[i] - v); y[i] = v
    return y


def _t(d): n = int(d * SR); return n, np.arange(n) / SR


def _norm(x, v=.9): return (x / max(1e-6, np.abs(x).max()) * v).astype(np.float32)


# ---------------------------------------------------------------- transiciones (10)
def _whoosh(d=.45, lo=.02, hi=.25, seed=1, rev=False):
    n, tt = _t(d); w = _rng(seed).standard_normal(n); env = np.sin(np.linspace(0, np.pi, n)) ** 2
    if rev: env = np.linspace(0, 1, n) ** 2.2
    return _norm(_lpv(w, lo + hi * env) * env)

def _swipe():   # rápido y agudo
    return _whoosh(.22, .08, .5, 11)

def _whoosh_grave():
    return _whoosh(.7, .006, .06, 12)

def _aire():   # soplo suave con brillo
    n, tt = _t(.55); a = _whoosh(.55, .03, .3, 13); sh = np.sin(2 * np.pi * (2400 + 1800 * tt) * tt) * np.exp(-tt * 6) * .12
    return _norm(a + sh, .8)

def _reverso():   # whoosh al revés que corta seco
    return _whoosh(.5, .01, .35, 14, rev=True)

def _glitch():   # digital, tipo videojuego
    n, tt = _t(.3); r = _rng(15); x = np.zeros(n)
    for k in range(8):
        a = int(r.integers(0, n - 800)); L = int(r.integers(300, 900)); f = r.uniform(300, 2400)
        x[a:a + L] += np.sign(np.sin(2 * np.pi * f * tt[:L])) * .4
    return _norm(x * np.exp(-tt * 5), .6)

def _laser():
    n, tt = _t(.35); f = 2200 * np.exp(-tt * 9) + 180
    return _norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 7), .55)

def _tela():   # capa/tela que se mueve
    n, tt = _t(.4); w = _rng(17).standard_normal(n); env = np.exp(-((tt - .15) / .09) ** 2)
    return _norm(_lp(w, .35) * env * (1 + .5 * np.sin(2 * np.pi * 38 * tt)), .7)

def _sub_whoosh():   # pasa algo grande cerca
    n, tt = _t(.8); env = np.sin(np.linspace(0, np.pi, n)) ** 3
    boom = np.sin(2 * np.pi * np.cumsum(55 + 25 * env) / SR) * env
    return _norm(boom * .8 + _whoosh(.8, .01, .12, 18) * .5)

def _campanita():   # brillo mágico corto
    n, tt = _t(.6); x = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * (5 + i)) for i, f in enumerate((1568, 2093, 2637, 3136)))
    return _norm(x * np.minimum(1, tt / .01) + _whoosh(.6, .05, .3, 19) * .4, .55)

TRANSICIONES = [lambda: _whoosh(), _swipe, _whoosh_grave, _aire, _reverso, _glitch, _laser, _tela, _sub_whoosh, _campanita]
VOL_T = [.5, .45, .55, .45, .5, .3, .28, .4, .55, .35]
_cache = {}

def _get(nombre, f):
    if nombre not in _cache: _cache[nombre] = f()
    return _cache[nombre]

class Selector:
    """Elige transiciones al azar (con semilla) sin repetir ninguna de las últimas 3."""
    def __init__(self, semilla=0): self.r = _rng(semilla); self.ult = []
    def transicion(self):
        ops = [i for i in range(len(TRANSICIONES)) if i not in self.ult[-3:]]
        i = int(self.r.choice(ops)); self.ult.append(i)
        return _get(f"t{i}", TRANSICIONES[i]) * VOL_T[i]


# ---------------------------------------------------------------- acentos
def golpe():   # golpe de cine
    n, tt = _t(1.8); boom = np.sin(2 * np.pi * np.cumsum(42 + 70 * np.exp(-tt * 10)) / SR) * np.exp(-tt * 2.6)
    nz = _lp(_rng(21).standard_normal(n), .2) * np.exp(-tt * 14)
    return _norm(boom + nz * .6)

def braam():   # metal grave tipo tráiler
    n, tt = _t(2.6); f0 = 55; x = sum(np.tanh(3 * np.sin(2 * np.pi * f0 * k * tt * (1 + .002 * k))) / k for k in (1, 2, 3, 4))
    env = np.minimum(1, tt / .05) * np.exp(-tt * 1.1)
    return _norm(_lp(x, .12) * env)

def riser():   # sube la tensión hacia un golpe
    n, tt = _t(2.2); f = 120 * np.exp(tt * 1.6); s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    nz = _lpv(_rng(23).standard_normal(n), .01 + .3 * (tt / 2.2) ** 2)
    env = (tt / 2.2) ** 2
    return _norm((s * .5 + nz) * env)

def tension():   # zumbido grave inquietante
    n, tt = _t(3.5); x = np.sin(2 * np.pi * 49 * tt) + .7 * np.sin(2 * np.pi * 51.5 * tt) + .3 * np.sin(2 * np.pi * 73.4 * tt)
    env = np.sin(np.linspace(0, np.pi, n)) ** 1.5
    return _norm(x * env * (.8 + .2 * np.sin(2 * np.pi * .7 * tt)), .7)

def latido():
    n, tt = _t(2.4); x = np.zeros(n)
    for b in (0, .28, 1.0, 1.28, 2.0):
        k = int(b * SR); m = min(n - k, int(.25 * SR)); u = np.arange(m) / SR
        x[k:k + m] += np.sin(2 * np.pi * (60 - 20 * u) * u) * np.exp(-u * 18) * (1 if b % 1 == 0 else .7)
    return _norm(x)

def terror():   # cuerdas disonantes que chirrían
    n, tt = _t(2.2); x = sum(np.sin(2 * np.pi * f * tt + 3 * np.sin(2 * np.pi * 6.5 * tt)) for f in (880, 932, 987))
    env = np.minimum(1, tt / .03) * np.exp(-tt * 1.6)
    return _norm(x * env, .5)

def trueno():
    n, tt = _t(3.0); nz = _lp(_rng(27).standard_normal(n), .05)
    env = np.exp(-tt * 1.3) * (1 + 2 * np.exp(-((tt - .15) / .05) ** 2))
    return _norm(nz * env)

def brillo():   # momento épico / cósmico
    n, tt = _t(2.0); x = sum(np.sin(2 * np.pi * f * tt) for f in (523.25, 659.25, 783.99, 1046.5, 1318.5))
    return _norm(x * np.minimum(1, tt / .4) * np.exp(-tt * 1.2), .45)

def explosion():
    import sonido as SN
    return _norm(SN.ambiente("explosion", 2.5, SR))

ACENTOS = dict(golpe=(golpe, .9), braam=(braam, .8), riser=(riser, .55), tension=(tension, .5), latido=(latido, .7),
               terror=(terror, .4), trueno=(trueno, .7), brillo=(brillo, .4), explosion=(explosion, .75))

def acento(nombre):
    f, v = ACENTOS[nombre]; return _get("a_" + nombre, f) * v

# palabras de la frase → acento (el primero que coincide)
CLAVES = [
    (("explot", "explosi", "destruy", "estall", "bomba", "consumir una estrella"), "explosion"),
    (("muert", "muere", "murió", "asesin", "sacrific", "mató", "cazan", "exterminio", "holocausto"), "terror"),
    (("miedo", "odia", "odió", "temía", "persegu", "oscur", "secreto", "nadie lo sabía"), "tension"),
    (("doom", "villano", "enemigo", "amenaza", "dios"), "braam"),
    (("tormenta", "rayo", "trueno"), "trueno"),
    (("cósmic", "infinit", "poder", "renació", "fénix"), "brillo"),
    (("corazón", "familia", "vuelve", "volvió", "regresa"), "latido"),
]
POR_TIPO = {"impacto": ["golpe", "braam", "explosion"], "capitulo": ["riser"], "continuara": ["braam"], "revela": ["golpe"]}

def acentos_para(plan, semilla=0, gap=9.0):
    """Devuelve [(segundo, nombre_acento)] con al menos `gap` segundos entre acentos por palabras clave."""
    r = _rng(semilla + 99); out = []; off = 0.; ultimo = -99.; ult_nom = None
    for p in plan:
        nom = p["fn"].__name__; txt = (p.get("txt") or "").lower(); a = None
        if nom in POR_TIPO:
            ops = [x for x in POR_TIPO[nom] if x != ult_nom] or POR_TIPO[nom]; a = str(r.choice(ops))
            t0 = off + (max(0., p["dur"] - 2.2) * 0 if a != "riser" else -1.6)
            if a == "riser": out.append((max(0., off - 1.9), a))
            else: out.append((off, a))
            ult_nom = a; ultimo = off
        elif off - ultimo >= gap:
            for claves, ac in CLAVES:
                if any(c in txt for c in claves):
                    if ac == ult_nom: break
                    out.append((off + .3, ac)); ultimo = off; ult_nom = ac; break
        off += p["dur"]
    return out
