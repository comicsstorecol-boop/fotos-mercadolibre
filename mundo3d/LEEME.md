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

## Narrador 3D en la calle mojada (31-dic-2026, demo de 12 s)
`personaje.js` (narrador encapuchado original, articulado) + `calle.js` (mundo) + `plan_calle.py` (cámara, gestos y foco por cuadro; escribe A.json y B.json) + `audio_calle.py` + `montaje_calle.py`.
En una carpeta con node_modules, anton.ttf, index.html apuntando a /calle.js y carpetas fr/ y q/: `python3 plan.py`, `node render.mjs A.json 8151 1080 1920` y B en paralelo (~13 min), `python3 audio.py`, `python3 montaje.py salida.mp4` (nombres sin `_calle`). `render.mjs` sirve la carpeta actual (o la de la variable RAIZ).
Para que hable: `boca` = volumen de la voz 0-1 por cuadro. Otro mundo: importar `narrador` y agregarlo a la escena.

## Acción estilo cómic (31-dic-2026, demo de 13 s)
`maniqui.js` + `accion.js` + `plan_accion.py` + `audio_accion.py` + `montaje_accion.py`. Igual que la calle: index.html apuntando a /accion.js, `node render.mjs A.json 8171 1080 1920` y B (~8 min en 2 procesos). Toda la acción es función de `tau`; `flota` 0-1 quita la gravedad; `modo` normal|gris|malla|huesos.
Poses: quieto, te, alto, empuja, vuela, cae, cubre, lleva, trato, heroe, derrota (mezclables: `pose([['alto',.4],['empuja',.6]])`).

## Mundos por ambiente (31-dic-2026, demo de 18,6 s)
`mundos.js` + `plan_mundos.py` + `audio_mundos.py` + `montaje_mundos.py`. index.html apuntando a /mundos.js, además de maniqui.js, anton.ttf y node_modules. Copiar los .py sin `_mundos`. `node render.mjs A.json 8191 864 1536` y B en paralelo (~17 min para 446 cuadros); el montaje lo sube a 1080x1920. Primero SIEMPRE fotos a 540x960 de cada toma.
La mezcla: los efectos bajo la voz necesitan unos 6 dB más de lo que parece; revisar con `oido.py revisa mix.wav cues.json --voz`.
