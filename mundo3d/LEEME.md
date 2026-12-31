# mundo3d — motor 3D real (31-dic-2026)
Three.js en Chrome sin pantalla (llvmpipe, sin tarjeta gráfica). Ejemplo: Thor, 24 s a 24 cps, render y montaje a 1080x1920 en 2 procesos.

1. `npm i three puppeteer-core opentype.js` en una carpeta y enlazar `node_modules`. En `three/examples/jsm/loaders/TTFLoader.js` cambiar el import de jsdelivr por `import * as opentype from '/node_modules/opentype.js/dist/opentype.min.mjs'`.
2. `voz.py` (sola, sin otros procesos) -> `prep.py` (figura -> foto recortada sin halo; martillo aparte, sin la mano) -> lista JSON de cuadros [archivo, escena, t, duración, opciones] -> `node render.mjs A.json 8131 1080 1920` -> `audio.py` -> `monta.py salida.mp4`. Pruebas: `monta.py foto 0.5,2,...`.
3. Rutas fijas en /home/claude/thor: ajustarlas.

Las 12 órdenes y dónde están en mundo.js: malla esculpida (roca, luna), esqueleto (NO: las figuras son fotos), simulación de tela (capa), olas de Gerstner (oM), ruido procedural (GL/FB/RG), sombras suaves (fr, sol), partículas (lluvia, salpicaduras, polvo), dispersión interna (agua en crestas), reflejos (reflejo planar), niebla volumétrica (god + fog), resplandor (blo), mapeo tonal (ACES). Además: cielo procedural, mapas de normales, corrección de color. Trazado de rayos: NO (muy lento sin tarjeta gráfica).

## Reglas (corrección de Fernando, 31-dic-2026: "la cara se ve deforme, los cortes se ven raros")
- Las figuras van como FOTO PLANA siempre de frente a la cámara: sin relieve, sin mapa de normales. Solo tinte y contraluz. El 3D es para el mundo (mar, luna, cielo, letras).
- Pocas tomas largas y continuas (5 en 24 s). Nada de saltos entre planos casi iguales.
- Sin destellos blancos en los cortes. Transiciones con motivo: rayo que barre, barrido vertical, fundido.
- Continuidad: si el objeto se perdió, no vuelve a salir en la mano salvo que sea regreso al inicio.
- Revisar SIEMPRE la cara ampliada y los 12 cuadros alrededor de cada corte antes de entregar.
