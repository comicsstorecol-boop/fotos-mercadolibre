# mundo3d — motor 3D real (31-dic-2026)
Three.js en Chrome sin pantalla (llvmpipe, sin tarjeta gráfica). Ejemplo: Thor, 24 s a 24 cps, unos 9 min de render a 720x1280 en 2 procesos + montaje a 1080x1920.

1. `npm i three puppeteer-core opentype.js` en una carpeta y enlazar `node_modules`. En `three/examples/jsm/loaders/TTFLoader.js` cambiar el import de jsdelivr por `import * as opentype from '/node_modules/opentype.js/dist/opentype.min.mjs'`.
2. `voz.py` (sola, sin otros procesos) -> `prep.py` (figura -> color, normales y profundidad; usa vivo/up.py y vivo/vivo.py; al martillo se le recorta la mano con alfa) -> lista JSON de cuadros [archivo, escena, t, duración, opciones] -> `node render.mjs A.json 8131 720 1280` -> `audio.py` -> `monta.py salida.mp4`. Pruebas: `monta.py foto 0.5,2,...`.
3. Rutas fijas en /home/claude/thor: ajustarlas.

Las 12 órdenes y dónde están en mundo.js: malla esculpida (roca, luna, figura), esqueleto (NO: las figuras son fotos), simulación de tela (capa), olas de Gerstner (oM), ruido procedural (GL/FB/RG), sombras suaves (fr, sol), partículas (lluvia, salpicaduras, polvo), dispersión interna (agua en crestas), reflejos (reflejo planar), niebla volumétrica (god + fog), resplandor (blo), mapeo tonal (ACES). Además: cielo procedural, mapas de normales, corrección de color. Trazado de rayos: NO (muy lento sin tarjeta gráfica).
