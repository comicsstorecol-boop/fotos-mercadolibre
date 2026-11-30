"""Tema: Halloween (1978) — reseña. Escenas clave halloween_w01..w12 en biblioteca."""
import sys, os
os.environ.setdefault("VOZ_MODO", "clonada"); os.environ.setdefault("VOZ_ACENTO", "es-419"); os.environ.setdefault("VOZ_BLEND", "0.42,0.56,0.6,0.50")  # voz B aprobada (28-nov)
ENTRADA_2S = True
MARCA, LINEA, FORMATO_TIPO = "comics-store", "terror", "resena"
ETIQUETAS = ["halloween", "john-carpenter", "slasher", "terror-clasico", "1978"]
TIPO_GANCHO = "secreto"; GANCHO = "El villano más famoso del terror nació de una máscara de dos dólares"
META = {"linea": "terror", "categoria": "terror-clasico", "personajes": ["Halloween", "John Carpenter"], "formato": "resena", "gancho": {"texto": "UNA MÁSCARA DE 2 DÓLARES", "formula": "secreto"}, "titulos": {"yt": "Halloween (1978): la película de 300 mil dólares que creó un ícono", "fb": "Halloween: el secreto de la máscara de 2 dólares", "tt": "La máscara de 2 dólares de Halloween"}}
   # 2 s de plano general quieto al inicio del YouTube
SLUG, TITULO = "halloween", "Halloween (1978)"
PELICULA = True
COLORES = ((255, 140, 40), (190, 120, 255))        # naranja calabaza + morado
PRON = None
def largo():
    sys.modules.pop("r05_halloween", None); import r05_halloween as L
    globals()["PRON"] = L.PRON; return L.esc, [2, 4 + len(L.H), 6 + len(L.H) + len(L.D)]
def corto(red):
    saved = sys.argv[:]; sys.argv = ["cortos", "halloween", red]
    try:
        sys.modules.pop("cortos", None); import cortos as C
    finally: sys.argv = saved
    globals()["PRON"] = C.L.PRON; return C.esc, C.g
