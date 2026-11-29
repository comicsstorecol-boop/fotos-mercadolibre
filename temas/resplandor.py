"""Tema: El resplandor (1980) — reseña. Escenas clave resplandor_r01..r14 en biblioteca."""
import sys, os
os.environ.setdefault("VOZ_MODO", "clonada"); os.environ.setdefault("VOZ_ACENTO", "es-419"); os.environ.setdefault("VOZ_BLEND", "0.42,0.56,0.6,0.50")  # voz B aprobada (28-nov)
ENTRADA_2S = True
MARCA, LINEA, FORMATO_TIPO = "comics-store", "terror", "resena"
ETIQUETAS = ["el-resplandor", "kubrick", "stephen-king", "terror-clasico", "1980"]
TIPO_GANCHO = "contradiccion"; GANCHO = "El autor del libro odió esta película"
META = {"linea": "terror", "categoria": "terror-clasico", "personajes": ["El Resplandor", "Kubrick"], "formato": "resena", "gancho": {"texto": "EL AUTOR LA ODIÓ", "formula": "contradiccion"}, "titulos": {"yt": "El Resplandor: lo que Kubrick escondió en el Hotel Overlook", "fb": "¿Qué escondió Kubrick en El Resplandor?", "tt": "El secreto del Hotel Overlook"}}
   # 2 s de plano general quieto al inicio del YouTube
SLUG, TITULO = "resplandor", "El resplandor (1980)"
PELICULA = True
COLORES = ((255, 140, 40), (255, 255, 255))        # naranja alfombra/hotel + blanco nieve
PRON = None
def largo():
    sys.modules.pop("r03_resplandor", None); import r03_resplandor as L
    globals()["PRON"] = L.PRON; return L.esc, [2, 4 + len(L.H), 6 + len(L.H) + len(L.D)]
def corto(red):
    saved = sys.argv[:]; sys.argv = ["cortos", "resplandor", red]
    try:
        sys.modules.pop("cortos", None); import cortos as C
    finally: sys.argv = saved
    globals()["PRON"] = C.L.PRON; return C.esc, C.g
