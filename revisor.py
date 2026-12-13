#!/usr/bin/env python3
"""REVISOR — mira y escucha cada video antes de entregarlo (idea de "Gemini ve tu video", hecho en local).

Revisa:
  1. Formato: resolución y duración según la red (yt 1920x1080 5–10 min · fb vertical ~2 min · tt vertical 60–90 s)
  2. Audio: volumen final (-14 LUFS ±2), picos, silencios largos (voz cortada o escena muda)
  3. Imagen: pantallazos negros y cuadros congelados
  4. Voz vs guion: transcribe el audio (recortador/transcribir.py, si hay modelo) y avisa palabras que no se oyen
  5. Hoja de contacto: 12 cuadros del video en un JPG para mirarlo de un vistazo

Uso:  python3 revisor.py video.mp4 [yt|fb|tt] [guion.txt]
Salida: <video>_revision.txt y <video>_hoja.jpg ; código 0 = aprobado, 1 = tiene errores.
"""
import os, re, sys, json, subprocess, unicodedata, difflib

RAIZ = os.path.dirname(os.path.abspath(__file__))
METAS = {"yt": dict(w=1920, h=1080, dmin=300, dmax=600), "fb": dict(w=1080, h=1920, dmin=90, dmax=150),
         "tt": dict(w=1080, h=1920, dmin=60, dmax=90)}

def _ff(args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *args, "-f", "null", "-"], capture_output=True, text=True).stderr

def _probe(v):
    r = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_streams", "-show_format", v], capture_output=True, text=True)
    j = json.loads(r.stdout); vs = next(s for s in j["streams"] if s["codec_type"] == "video")
    aud = any(s["codec_type"] == "audio" for s in j["streams"])
    return int(vs["width"]), int(vs["height"]), float(j["format"]["duration"]), aud

def _norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z0-9ñ]+", s)

def hoja(v, dur, out, n=12):
    cols = 4 if n % 4 == 0 else 3; paso = dur / (n + 1)
    filtros = f"fps=1/{paso:.3f},scale=480:-2,tile={cols}x{(n + cols - 1) // cols}:padding=6:color=black"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{paso / 2:.2f}", "-i", v, "-vf", filtros, "-frames:v", "1", "-q:v", "4", out])
    return os.path.exists(out)

def revisar(v, red=None, guion=None):
    errores, avisos, ok = [], [], []
    w, h, dur, aud = _probe(v)
    meta = dict(METAS[red]) if red in METAS else None
    if meta and os.environ.get("DURACION_META"):   # el tema puede fijar otra duración, ej. "1200,2100" (20-35 min)
        meta["dmin"], meta["dmax"] = (float(x) for x in os.environ["DURACION_META"].split(","))
    if meta:
        if (w, h) != (meta["w"], meta["h"]): errores.append(f"Resolución {w}x{h}, debería ser {meta['w']}x{meta['h']}")
        else: ok.append(f"Formato {w}x{h}")
        if not meta["dmin"] <= dur <= meta["dmax"]:
            (errores if dur < meta["dmin"] * .9 or dur > meta["dmax"] * 1.15 else avisos).append(
                f"Duración {dur:.0f} s (meta {meta['dmin']}–{meta['dmax']} s)")
        else: ok.append(f"Duración {dur:.0f} s")
    if not aud: errores.append("El video NO tiene audio")
    else:
        e = _ff(["-i", v, "-map", "0:a", "-af", "ebur128=peak=true"])
        m = re.findall(r"I:\s+(-?[\d.]+) LUFS", e); p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)
        if m:
            lufs = float(m[-1])
            (ok.append if abs(lufs + 14) <= 2 else avisos.append)(f"Volumen {lufs:.1f} LUFS (meta -14)")
        if p and float(p[-1]) > -.5: avisos.append(f"Picos muy altos ({p[-1]} dBFS): puede sonar saturado")
        s = _ff(["-i", v, "-map", "0:a", "-af", "silencedetect=noise=-42dB:d=1.6"])
        sil = [(float(a), float(b)) for a, b in zip(re.findall(r"silence_start: (-?[\d.]+)", s), re.findall(r"silence_end: ([\d.]+)", s))]
        sil = [(a, b) for a, b in sil if a > 2.5 and b < dur - 2]   # ignora la entrada muda y el final
        if sil: avisos.append("Silencios largos en: " + ", ".join(f"{a:.0f}-{b:.0f} s" for a, b in sil[:6]))
        else: ok.append("Sin silencios raros")
    b = _ff(["-i", v, "-vf", "blackdetect=d=0.4:pix_th=0.06", "-an"])
    neg = [(float(a), float(c)) for a, c in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", b) if float(a) > .3]
    if neg: errores.append("Pantalla negra en: " + ", ".join(f"{a:.1f}-{c:.1f} s" for a, c in neg[:6]))
    else: ok.append("Sin pantallazos negros")
    fz = _ff(["-i", v, "-vf", "freezedetect=n=0.002:d=3", "-an"])
    con = [(float(a), float(c)) for a, c in zip(re.findall(r"freeze_start: ([\d.]+)", fz), re.findall(r"freeze_end: ([\d.]+)", fz))]
    if con: avisos.append("Imagen quieta más de 3 s en: " + ", ".join(f"{a:.0f}-{c:.0f} s" for a, c in con[:6]))
    else: ok.append("Siempre hay movimiento")
    if guion and os.path.exists(guion):
        tr = os.path.join(RAIZ, "recortador", "transcribir.py"); js = v + ".transcripcion.json"
        r = subprocess.run([sys.executable, tr, v, js], capture_output=True, text=True) if os.path.exists(tr) else None
        if r is not None and r.returncode == 0 and os.path.exists(js):
            oido = _norm(" ".join(x["text"] for x in json.load(open(js))["palabras"])); esc = _norm(open(guion).read())
            sm = difflib.SequenceMatcher(None, esc, oido, autojunk=False); pct = sum(bl.size for bl in sm.get_matching_blocks()) / max(1, len(esc))
            faltan = [" ".join(esc[i1:i2]) for op, i1, i2, _, _ in sm.get_opcodes() if op in ("delete", "replace") and i2 - i1 >= 3]
            (ok.append if pct >= .85 else avisos.append)(f"Voz vs guion: se entiende el {pct * 100:.0f}% de las palabras")
            if faltan and pct < .85: avisos.append("No se oye bien: " + " | ".join(f"«{x}»" for x in faltan[:4]))
        else: avisos.append("No se pudo transcribir (falta el modelo: correr setup.sh con RECORTADOR=1)")
    base = os.path.splitext(v)[0]; jpg = base + "_hoja.jpg"; hoja(v, dur, jpg)
    estado = "❌ CON ERRORES" if errores else ("⚠️ REVISAR" if avisos else "✅ APROBADO")
    txt = "\n".join([f"REVISIÓN {os.path.basename(v)} [{red or '-'}]: {estado}", *("❌ " + x for x in errores), *("⚠️ " + x for x in avisos),
                     *("✅ " + x for x in ok), f"Hoja de contacto: {jpg}"])
    open(base + "_revision.txt", "w").write(txt + "\n"); print(txt, flush=True)
    return not errores

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    sys.exit(0 if revisar(a[0], a[1] if len(a) > 1 else None, a[2] if len(a) > 2 else None) else 1)
