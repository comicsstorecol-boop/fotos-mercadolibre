"""Motor de render del estilo explicativo: voz, karaoke, música (alegre o terror), transiciones y video final."""
import os, sys, subprocess, tempfile
import numpy as np, soundfile as sf
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
os.environ.setdefault("VOZ_MODO", "clonada"); os.environ.setdefault("VOZ_ACENTO", "es-419"); os.environ.setdefault("VOZ_BLEND", "0.42,0.56,0.6,0.33")  # voz B para todos los videos del narrador (28-nov)
import generador as G
from lib import W, H, karaoke, tiempos_palabras, eio

def musica_terror(total, N, SR):
    t = np.arange(N) / SR; rng = np.random.default_rng(13)
    drone = (np.sin(2 * np.pi * 55 * t) + .6 * np.sin(2 * np.pi * 55.7 * t) + .4 * np.sin(2 * np.pi * 82.4 * t)) * .18
    drone *= .7 + .3 * np.sin(2 * np.pi * .07 * t)
    n = rng.standard_normal(N); wind = np.zeros(N); a = 0.
    for i in range(0, N, 1):  # paso bajo simple (viento)
        a += .004 * (n[i] - a); wind[i] = a
    wind = wind / (np.abs(wind).max() + 1e-6) * .25 * (.6 + .4 * np.sin(2 * np.pi * .05 * t + 1))
    eerie = np.sin(2 * np.pi * (880 + 6 * np.sin(2 * np.pi * 5 * t)) * t) * .03 * (np.sin(2 * np.pi * .03 * t) > .6)
    return (drone + wind + eerie).astype(np.float32)

# Palabras que siempre se dicen en inglés (o con su pronunciación usual) en todos los videos
PRON_BASE = {"x-men": ("en", "X-Men"),   # nombres en inglés con fonemas en inglés (Fernando, 28-nov-2026: "inglés, suena mejor")
    **{w.lower(): ("en", w) for w in ["Store", "Comics", "Steve", "Rogers", "Avengers", "Doomsday", "Doom", "Thor", "Marvel",
        "Iron", "Man", "Spider-Man", "Secret", "Wars", "Reed", "Richards", "Latveria", "Endgame", "Hulk", "Loki", "Thanos",
        "Wolverine", "Magneto", "Batman", "Superman", "Joker", "Gotham", "Venom", "Deadpool", "Strange", "Stark", "Tony",
        "Peter", "Parker", "Bruce", "Banner", "Wayne", "Wanda", "Vision", "Black", "Panther", "Widow", "Fantastic", "Four",
        "Galactus", "Silver", "Surfer", "Kang", "Multiverse", "Netflix", "Disney", "Halloween", "Freddy", "Krueger"]},
    "tva": ("es", "te ve a")}
# CORRECCIONES DE FERNANDO (mandan sobre todo lo anterior): pronunciacion.json {"palabra": ["en"|"es"|"ipa", "forma"]}
_PJ = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pronunciacion.json")
if os.path.exists(_PJ):
    import json as _json; PRON_BASE.update({k: tuple(v[:2]) for k, v in _json.load(open(_PJ, encoding="utf-8")).items() if not k.startswith("_")})
TTS_CACHE = os.environ.get("TTS_CACHE", "/home/claude/tts_cache")
NIVEL = 0.0  # apertura de boca del narrador en el cuadro actual (0..1)

def render(ESCENAS, OUT, regancho_idx=None, musica="alegre", lead=.15, y_sub=250, pron=None, estilo=None, formato="vertical", colores=None, pelicula=False):
    global NIVEL
    import lib; lib.ESTILO_SUB = estilo or "clasico"
    if colores: lib.NEON, lib.NEON2 = colores
    if lib.HORIZONTAL: y_sub = 960
    HORIZ = lib.HORIZONTAL
    if formato == "horizontal" and not HORIZ: raise SystemExit("Para horizontal ejecutar con la variable de entorno FORMATO=horizontal")
    if False:
        def _h(fn):
            fit = fn.__name__ in ("cierre",)
            def g(t, d): return lib.horizontal(fn(t, d), fit=fit)
            g.__name__ = fn.__name__; return g
        pass
    pron = {**PRON_BASE, **(pron or {})}
    SR = G.SR; plan = []
    _eng = [None]
    def speak(txt, pron=None):
        """Caché de voz en disco: un segundo render (o retomar tras un corte) no vuelve a cargar los modelos de voz."""
        import hashlib as _h
        os.makedirs(TTS_CACHE, exist_ok=True)
        k = _h.sha1(repr(("sin_ese3", os.environ.get("VOZ_MODO"), os.environ.get("VOZ_ACENTO"), os.environ.get("VOZ_BLEND"), sorted((pron or {}).items()), txt)).encode()).hexdigest()[:16]
        ruta = os.path.join(TTS_CACHE, k + ".wav")
        if os.path.exists(ruta): return sf.read(ruta, dtype="float32")[0]
        if _eng[0] is None: _eng[0] = G.tts_engine()
        a = _eng[0](txt, pron) if pron else _eng[0](txt); sf.write(ruta, a, SR); return a
    LIPS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "biblioteca", "narrador", "gamer", "lipsync")
    import hashlib
    for fn, txt, clave in ESCENAS:
        a = None
        if fn.__name__ == "narrador":   # frase del narrador: audio fijo en disco (para lipsync en Higgsfield) y video lipsync si existe
            os.makedirs(LIPS, exist_ok=True); key = hashlib.sha1((os.environ.get("VOZ_MODO", "clonada") + ":" + os.environ.get("VOZ_ACENTO", "es-419") + ":" + os.environ.get("VOZ_BLEND", "") + ":" + txt.strip()).encode()).hexdigest()[:10]; wav = os.path.join(LIPS, key + ".wav")
            if os.path.exists(wav): a, _sr = sf.read(wav, dtype="float32")
            else:
                a = speak(txt, pron) if pron else speak(txt); sf.write(wav, a, SR); open(os.path.join(LIPS, key + ".txt"), "w").write(txt)
            fn.lipkey = key; fn.lipsync = next((os.path.join(LIPS, key + e) for e in ("_h.mp4", "_v.mp4", ".mp4") if os.path.exists(os.path.join(LIPS, key + e))), None)
        if a is None: a = speak(txt, pron) if pron else speak(txt)
        dur = round((lead + len(a) / SR + .35) * 30) / 30
        env = np.abs(a); hop = SR // 30; lv = np.array([env[i:i + hop].mean() if i < len(env) else 0 for i in range(0, len(env), hop)])
        lv = np.clip(lv / (np.percentile(lv, 90) + 1e-6), 0, 1)
        sm = np.zeros_like(lv); v = 0.   # boca natural: abre rápido, cierra suave; silencios cerrados
        for i, x in enumerate(lv):
            x = 0. if x < .1 else x ** .85; v += (x - v) * (.6 if x > v else .3); sm[i] = v
        lv = sm
        _g = fn
        while _g is not None: _g.voz, _g.lead = lv, lead; _g = getattr(_g, "_inner", None)   # también a la escena envuelta (clima)
        fn.voz, fn.lead = lv, lead   # actividad de la voz por cuadro: la usan los narradores en video para sincronizar la boca
        plan.append(dict(lv=lv, fn=fn, txt=txt, clave={c.lower() for c in clave}, audio=a, dur=dur, words=tiempos_palabras(txt, a, SR, lead)))
        print(f"{fn.__name__}: {dur:.1f}s", flush=True)
    total = sum(p["dur"] for p in plan); N = int(total * SR) + SR
    if os.environ.get("PREVIEW"):
        tiles = []
        for p in plan:
            t = p["dur"] * .7; fr = p["fn"](t, p["dur"]); karaoke(fr, p["words"], t, y_sub, p["clave"]); tiles.append(fr.convert("RGB").resize((480, 270) if HORIZ else (270, 480)))
        tw, th = tiles[0].size; cols = 8 if not HORIZ else 5; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (tw * cols, th * rows))
        for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * tw, (i // cols) * th))
        sh.save(OUT.replace(".mp4", "_preview.jpg")); print("preview", round(total, 1), "s"); return
    vo = np.zeros(N, np.float32); fx = np.zeros(N, np.float32); POP, WH, ST = G.sfx(); off = 0
    import efectos as EF   # banco de efectos variados: nunca el mismo whoosh seguido (28-nov)
    EF.SR = SR; sel = EF.Selector(abs(hash(os.environ.get("SEMILLA", "x"))) % 10000)
    for i, p in enumerate(plan):
        G._add(vo, p["audio"], off + lead)
        if i > 0: G._add(fx, sel.transicion(), max(0, off - .15))
        if regancho_idx is not None and (i == regancho_idx if isinstance(regancho_idx, int) else i in regancho_idx): G._add(fx, ST * .9, off)
        off += p["dur"]
    for t_ac, nom_ac in [a_ for a_ in EF.acentos_para(plan, abs(hash(os.environ.get("SEMILLA", "x"))) % 10000) if a_[0] > 4]:   # golpes, tensión, terror, explosiones
        G._add(fx, EF.acento(nom_ac), max(0., t_ac)); print("acento", nom_ac, round(t_ac, 1), flush=True)
    am = np.zeros(N, np.float32); off2 = 0
    import sonido as SN
    for p in plan:   # ambientes por escena (atributo fn.amb, uno o varios separados por '+')
        amb = getattr(p["fn"], "amb", None)
        if amb:
            for a_ in amb.split("+"): G._add(am, SN.ambiente(a_, p["dur"] + .4, SR) * .55, max(0, off2 - .2))
        off2 += p["dur"]
    if musica == "terror": m = musica_terror(total, N, SR)
    elif musica == "epica": m = SN.musica_epica(total, N, SR)
    elif musica == "sitcom":
        import sonido_sitcom; m = sonido_sitcom.musica_sitcom(total, N, SR, plan)
    else: m = G.music(total, N)
    env = np.convolve(np.abs(vo), np.ones(int(.25 * SR)) / int(.25 * SR), "same")
    fade = np.ones(N); fe = int(total * SR); fl = int(1.2 * SR); fade[fe - fl:fe] = np.linspace(1, 0, fl); fade[fe:] = 0
    duck = .6 if musica != "terror" else .35
    mix_ = (m * fade * (1 - duck * np.clip(env / .03, 0, 1)) * (.45 if musica != "terror" else .7) + vo + fx * .45 + am * (1 - .45 * np.clip(env / .03, 0, 1)) * .5)[:int(total * SR)]
    mix_ = mix_ / max(1e-6, np.abs(mix_).max()) * .92
    with tempfile.TemporaryDirectory() as td:
        sf.write(f"{td}/a.wav", mix_, SR)
        pr_ = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{lib.W}x{lib.H}", "-r", "30", "-i", "-",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", f"{td}/v.mp4"], stdin=subprocess.PIPE)
        prev = None
        t_ini = 0.
        for p in plan:
            nf = int(round(p["dur"] * 30))
            for f in range(nf):
                t = f / 30; k = int((t - lead) * 30); NIVEL = float(p["lv"][k]) if 0 <= k < len(p["lv"]) else 0.
                fr = p["fn"](t, p["dur"])
                if prev is not None and t < .25: fr = Image.blend(prev, fr, eio(t / .25))
                if pelicula:
                    import compositor as _C; fr = fr.convert("RGBA"); _C.fx_pelicula(fr, (t_ini + t))
                karaoke(fr, p["words"], t, y_sub, p["clave"]); pr_.stdin.write(fr.convert("RGB").tobytes())
            t_ini += p["dur"]; prev = p["fn"](p["dur"], p["dur"]); print("ok", p["fn"].__name__, flush=True)
        pr_.stdin.close(); pr_.wait()
        tmp = OUT + ".tmp.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{td}/v.mp4", "-i", f"{td}/a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", tmp], check=True)
        os.replace(tmp, OUT)
    print("LISTO", OUT, round(total, 1), "s")
