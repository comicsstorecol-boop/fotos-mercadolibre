"""Música de comedia animada y ambientes de pueblo, 100 % generados por código (composición original, sin derechos).
musica_sitcom(total, N, SR, plan) -> la música cambia de ánimo por escena según fn.mood:
    "alegre" (swing jazz: contrabajo caminante, batería con escobillas, vibráfono y metales),
    "misterio" (menor, theremín y pulso grave), "tension" (bordón + latido + subida), "epico" (alegre con metales llenos),
    "top" (redoble y platillo para cuentas regresivas).
ambiente2(nombre, dur, SR): bar, tv, pajaros, aula, lluvia, flashes, multitud, monitor, tienda, fabrica, oficina, vitrina."""
import numpy as np
from sonido import _lp, _ruido, _saw, hz

def _sin(f, t): return np.sin(2 * np.pi * f * t)

def _nota_vib(f, k, SR, dec=2.2):
    t = np.arange(k) / SR
    return (_sin(f, t) + .35 * _sin(f * 4, t) * np.exp(-t * 6) + .2 * _sin(f * 2, t)) * np.exp(-t * dec)

def _metal(fs, k, SR):
    t = np.arange(k) / SR; a = np.minimum(1, t / .02) * np.exp(-t * 5)
    s = sum(_saw(f, t) + _saw(f * 1.004, t) for f in fs)
    return _lp(s.astype(np.float32), .18) * a

def _bombo(k, SR):
    t = np.arange(k) / SR; return np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 9)

def _escobilla(k, SR, seed):
    t = np.arange(k) / SR; return _lp(_ruido(k, seed), .5) * np.exp(-t * 14) * .5

def _ride(k, SR, seed):
    t = np.arange(k) / SR; n = _ruido(k, seed); hp = n - _lp(n, .3)
    return hp * np.exp(-t * 9) * .25 + _sin(5200, t) * np.exp(-t * 7) * .03

def _capa_alegre(L, SR, llena=False):
    """Swing a 132 bpm en Fa: I-vi-ii-V con contrabajo caminante, escobillas, ride, vibráfono y metales."""
    m = np.zeros(L, np.float32); bpm = 132; beat = 60 / bpm; bar = 4 * beat; sw = beat * 2 / 3
    prog = [(41, [53, 57, 60, 64]), (38, [50, 53, 57, 60]), (43, [55, 58, 62, 65]), (36, [52, 55, 58, 60])]   # F6 Dm7 Gm7 C7
    camino = [[0, 4, 7, 9], [0, 3, 7, 5], [0, 3, 5, 6], [0, 4, 7, 10]]
    nb = int(L / (bar * SR)) + 1
    for b in range(nb):
        raiz, acorde = prog[b % 4]; t0 = b * bar
        for i in range(4):   # contrabajo
            j = int((t0 + i * beat) * SR); k = min(L - j, int(beat * .95 * SR))
            if k <= 0: continue
            tt = np.arange(k) / SR; f = hz(raiz - 12 + camino[b % 4][i])
            m[j:j + k] += ((_sin(f, tt) * .8 + _sin(f * 2, tt) * .25) * np.minimum(1, tt / .01) * np.exp(-tt * 3) * .55).astype(np.float32)
        for i in range(4):   # batería: ride con swing, escobilla en 2 y 4, bombo suave
            for off in ((0,) if i % 2 == 0 else (0, sw)):
                j = int((t0 + i * beat + off) * SR); k = min(L - j, int(.35 * SR))
                if k > 0: m[j:j + k] += _ride(k, SR, b * 10 + i).astype(np.float32) * .6
            if i in (1, 3):
                j = int((t0 + i * beat) * SR); k = min(L - j, int(.3 * SR))
                if k > 0: m[j:j + k] += _escobilla(k, SR, b * 7 + i).astype(np.float32) * .7
            if i in (0, 2) or (llena and i == 3):
                j = int((t0 + i * beat) * SR); k = min(L - j, int(.3 * SR))
                if k > 0: m[j:j + k] += _bombo(k, SR).astype(np.float32) * .5
        for off in ((1 * beat + sw), (2.5 * beat + sw * .5)):   # vibráfono a contratiempo
            j = int((t0 + off) * SR); k = min(L - j, int(1.2 * SR))
            if k > 0: m[j:j + k] += sum(_nota_vib(hz(n_), k, SR) for n_ in acorde).astype(np.float32) * .08
        melod = [acorde[3] + 12, acorde[2] + 12, acorde[3] + 12, acorde[1] + 12]   # motivo saltarín (original)
        if b % 2 == 0:
            for i, n_ in enumerate(melod):
                j = int((t0 + i * beat + (sw if i % 2 else 0)) * SR); k = min(L - j, int(.5 * SR))
                if k > 0: m[j:j + k] += _nota_vib(hz(n_), k, SR, 4).astype(np.float32) * .09
        if llena or b % 4 == 3:   # golpe de metales al final de cada vuelta
            j = int((t0 + 3.5 * beat) * SR); k = min(L - j, int(.6 * SR))
            if k > 0: m[j:j + k] += _metal([hz(n_) for n_ in acorde[:3]], k, SR).astype(np.float32) * (.11 if llena else .07)
    return m

def _capa_misterio(L, SR):
    m = np.zeros(L, np.float32); tt = np.arange(L) / SR; beat = 60 / 76
    m += (_sin(hz(38), tt) * .25 + _sin(hz(45), tt) * .12) * (.7 + .3 * _sin(.15, tt))
    vib = 5 * _sin(5.5, tt); notas = [62, 65, 64, 61, 62, 69, 68, 65]; seg = beat * 2
    f = np.array([hz(notas[int(x / seg) % len(notas)]) for x in tt[::SR // 50]]); f = np.repeat(f, SR // 50)[:L]
    if len(f) < L: f = np.pad(f, (0, L - len(f)), mode="edge")
    m += np.sin(2 * np.pi * np.cumsum(f + vib) / SR) * .08 * (.5 + .5 * _sin(.25, tt))
    for x in np.arange(0, L / SR, beat):   # pulso grave tipo pizzicato
        j = int(x * SR); k = min(L - j, int(.4 * SR)); t2 = np.arange(k) / SR
        m[j:j + k] += _sin(hz(38), t2) * np.exp(-t2 * 8) * .35
    return m

def _capa_tension(L, SR):
    tt = np.arange(L) / SR; m = (_saw(hz(26), tt) + _saw(hz(26) * 1.01, tt)) * .08
    m = _lp(m.astype(np.float32), .02) * 3 + _sin(hz(50), tt) * .05 * (tt / max(1, L / SR))
    for x in np.arange(0, L / SR, .85):
        for o, a in ((0, .5), (.18, .35)):
            j = int((x + o) * SR); k = min(L - j, int(.2 * SR))
            if k > 0: m[j:j + k] += _bombo(k, SR) * a
    return m.astype(np.float32)

def _capa_top(L, SR):
    """Redoble que crece y platillo al final del tramo."""
    m = np.zeros(L, np.float32); tt = np.arange(L) / SR; dur = L / SR; fin = max(.5, min(2.2, dur * .45))
    for x in np.arange(0, fin, .045):
        j = int(x * SR); k = min(L - j, int(.06 * SR))
        if k > 0: m[j:j + k] += _escobilla(k, SR, int(x * 100)) * (.2 + .9 * x / fin)
    j = int(fin * SR); k = min(L - j, int(2.5 * SR))
    if k > 0:
        t2 = np.arange(k) / SR; n = _ruido(k, 5); m[j:j + k] += (n - _lp(n, .2)) * np.exp(-t2 * 2) * .7 + _bombo(k, SR) * .8
    if L - j > SR: m[j:] += _capa_alegre(L - j, SR, llena=True) * .6
    return m

CAPAS = {"alegre": lambda L, SR: _capa_alegre(L, SR), "epico": lambda L, SR: _capa_alegre(L, SR, llena=True),
         "misterio": _capa_misterio, "tension": _capa_tension, "top": _capa_top}

def musica_sitcom(total, N, SR, plan):
    """Une tramos de música por ánimo, con fundidos de 0,8 s entre ánimos distintos (el tramo alegre sigue su compás)."""
    m = np.zeros(N, np.float32); tramos = []; off = 0.
    for p in plan:
        mood = getattr(p["fn"], "mood", "alegre")
        if tramos and tramos[-1][0] == mood and mood != "top": tramos[-1][2] = off + p["dur"]
        else: tramos.append([mood, off, off + p["dur"]])
        off += p["dur"]
    cache = {}
    for mood, a, b in tramos:
        j0 = max(0, int((a - .4) * SR)); j1 = min(N, int((b + .4) * SR)); L = j1 - j0
        if L <= 0: continue
        if mood == "top": seg = _capa_top(L, SR)
        else:
            if mood not in cache: cache[mood] = CAPAS[mood](int(total * SR) + SR, SR)
            seg = cache[mood][j0:j1]
            if len(seg) < L: seg = np.pad(seg, (0, L - len(seg)))
        f = min(L // 2, int(.8 * SR)); e = np.ones(L, np.float32)
        if f: e[:f] = np.linspace(0, 1, f); e[-f:] = np.linspace(1, 0, f)
        m[j0:j1] += seg * e * (.75 if mood in ("misterio", "tension") else 1.)
    return m / max(1e-6, np.abs(m).max()) * .9

def ambiente2(nombre, dur, SR):
    n = int(dur * SR); tt = np.arange(n) / SR; rng = np.random.default_rng(abs(hash(nombre)) % 999); z = np.zeros(n, np.float32)
    def golpe(j, k, f, a, dec=30):
        k = min(n - j, k)
        if k > 0: t2 = np.arange(k) / SR; z[j:j + k] += (_sin(f, t2) + .5 * _sin(f * 2.7, t2)) * np.exp(-t2 * dec) * a
    if nombre in ("bar", "multitud", "oficina"):
        z += _lp(_ruido(n, 3), .04) * (2.5 if nombre != "oficina" else 1.2) * (.7 + .3 * _sin(.4, tt))   # murmullo
        for x in rng.uniform(0, dur, int(dur * (1.2 if nombre == "bar" else .4))): golpe(int(x * SR), int(.3 * SR), rng.uniform(2200, 3400), .25)   # vasos
    elif nombre == "tv":
        n_ = _ruido(n, 4); z += (n_ - _lp(n_, .2)) * .5 * (.6 + .4 * _sin(.3, tt)) + _sin(15734 / 2, tt) * .01
    elif nombre == "pajaros":
        z += _lp(_ruido(n, 5), .01) * .8
        for x in rng.uniform(0, dur, int(dur * 1.5)):
            j = int(x * SR); k = min(n - j, int(.18 * SR))
            if k > 0: t2 = np.arange(k) / SR; f0 = rng.uniform(2500, 4200); z[j:j + k] += np.sin(2 * np.pi * np.cumsum(f0 + 900 * _sin(18, t2)) / SR) * np.sin(np.pi * t2 / (k / SR)) * .18
    elif nombre == "aula":
        z += _lp(_ruido(n, 6), .05) * 1.2
        for x in np.arange(.5, dur, 3.1): golpe(int(x * SR), int(.25 * SR), 700, .2, 18)   # tiza/lápiz
    elif nombre == "lluvia":
        n_ = _ruido(n, 7); z += (n_ - _lp(n_, .15)) * .8 + _lp(_ruido(n, 8), .03) * 1.2
    elif nombre == "flashes":
        z += ambiente2("multitud", dur, SR) * .6
        for x in rng.uniform(0, dur, int(dur * 3)):
            j = int(x * SR); k = min(n - j, int(.08 * SR))
            if k > 0: z[j:j + k] += _ruido(k, j) * np.exp(-np.arange(k) / SR * 60) * .6   # obturador
    elif nombre == "monitor":
        z += ambiente2("lluvia", dur, SR) * .5
        for x in np.arange(.4, dur, 1.0): golpe(int(x * SR), int(.15 * SR), 1000, .2, 25)   # bip
    elif nombre == "tienda":
        z += _lp(_ruido(n, 9), .03) * .9; golpe(int(.3 * SR), int(1.2 * SR), 1568, .3, 4); golpe(int(.45 * SR), int(1.2 * SR), 1319, .25, 4)   # campanita de puerta
    elif nombre == "fabrica":
        z += (_sin(60, tt) * .3 + _lp(_ruido(n, 10), .2) * .3)
        for x in np.arange(.2, dur, .7): golpe(int(x * SR), int(.2 * SR), 180, .5, 20)   # prensa
    elif nombre == "vitrina":
        z += _sin(110, tt) * .08 + _lp(_ruido(n, 11), .01) * .5
        for x in np.arange(.3, dur, 2.2): golpe(int(x * SR), int(1.5 * SR), 2093, .12, 3)   # brillo
    elif nombre == "redoble":
        for x in np.arange(0, min(dur, 2.0), .045):
            j = int(x * SR); k = min(n - j, int(.06 * SR))
            if k > 0: z[j:j + k] += _ruido(k, j) * np.exp(-np.arange(k) / SR * 40) * (.3 + .7 * x / 2)
    return z
