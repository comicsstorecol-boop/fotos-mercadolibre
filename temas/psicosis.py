"""Tema: Psicosis (1960) — reseña. Reutiliza los guiones aprobados."""
import sys, os
os.environ.setdefault("VOZ_MODO", "clonada"); os.environ.setdefault("VOZ_ACENTO", "es-419"); os.environ.setdefault("VOZ_BLEND", "0.42,0.56,0.6,0.50")  # voz B aprobada (28-nov)
ENTRADA_2S = True
MARCA, LINEA, FORMATO_TIPO = "comics-store", "terror", "resena"
ETIQUETAS = ["psicosis", "hitchcock", "terror-clasico", "1960"]
TIPO_GANCHO = "dato_shock"; GANCHO = "La película que mató a su protagonista a mitad de la historia"
META = {"linea": "terror", "categoria": "terror-clasico", "personajes": ["Psicosis", "Hitchcock"], "formato": "resena", "gancho": {"texto": "MATÓ A SU PROTAGONISTA", "formula": "dato_shock"}, "titulos": {"yt": "Psicosis (1960): la película que cambió el terror", "fb": "¿Por qué Psicosis sigue dando miedo?", "tt": "El secreto de la ducha de Psicosis"}}
   # 2 s de plano general quieto al inicio del YouTube
SLUG, TITULO = "psicosis", "Psicosis (1960)"
PELICULA = True    # película clásica: rayones y polvo de cine antiguo
COLORES = ((255, 60, 60), (255, 255, 255))        # rojo sangre + blanco (tema Hitchcock / ducha)
def _largo_mod():
    import r02_psicosis as L; return L
PRON = None
def largo():
    L = _largo_mod(); globals()["PRON"] = L.PRON; return L.esc, [2, 4 + len(L.H), 6 + len(L.H) + len(L.D)]
def corto(red):
    saved = sys.argv[:]; sys.argv = ["c02", red]
    try:
        sys.modules.pop('c02_psicosis', None); import c02_psicosis as C
    finally: sys.argv = saved
    globals()["PRON"] = C.L.PRON; return C.esc, C.g
import r02_psicosis as _L; PRON = _L.PRON
