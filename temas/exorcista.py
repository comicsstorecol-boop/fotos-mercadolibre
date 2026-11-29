"""Tema: El exorcista (1973) — reseña. Escenas clave exorcista_x01..x14 en biblioteca."""
import sys, os
os.environ.setdefault("VOZ_MODO", "clonada"); os.environ.setdefault("VOZ_ACENTO", "es-419"); os.environ.setdefault("VOZ_BLEND", "0.42,0.56,0.6,0.50")  # voz B aprobada (28-nov)
ENTRADA_2S = True
MARCA, LINEA, FORMATO_TIPO = "comics-store", "terror", "resena"
ETIQUETAS = ["el-exorcista", "friedkin", "caso-real", "terror-clasico", "1973"]
TIPO_GANCHO = "dato_shock"; GANCHO = "La película que hizo desmayar a la gente en los cines"
META = {"linea": "terror", "categoria": "terror-clasico", "personajes": ["El Exorcista", "Friedkin"], "formato": "resena", "gancho": {"texto": "SE DESMAYABAN EN EL CINE", "formula": "dato_shock"}, "titulos": {"yt": "El Exorcista (1973): la maldición detrás de la película", "fb": "El Exorcista: el caso real detrás del terror", "tt": "El Exorcista y su caso real"}}
   # 2 s de plano general quieto al inicio del YouTube
SLUG, TITULO = "exorcista", "El exorcista (1973)"
PELICULA = True
COLORES = ((120, 180, 255), (255, 255, 255))       # azul helado del cuarto + blanco
PRON = None
def largo():
    sys.modules.pop("r12_exorcista", None); import r12_exorcista as L
    globals()["PRON"] = L.PRON; return L.esc, [2, 4 + len(L.H), 6 + len(L.H) + len(L.D)]
def corto(red):
    saved = sys.argv[:]; sys.argv = ["cortos", "exorcista", red]
    try:
        sys.modules.pop("cortos", None); import cortos as C
    finally: sys.argv = saved
    globals()["PRON"] = C.L.PRON; return C.esc, C.g
