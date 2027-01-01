# Fábrica de videos (rama `video-guerra-de-peludos`)

Objetivo: Fernando da un TEMA → salen 3 videos listos para publicar:
- **YouTube**: 5–10 min, horizontal 1920x1080 nativo (`FORMATO=horizontal`)
- **Facebook/Instagram**: ~2 min, vertical
- **TikTok**: 60–90 s, vertical

## Estructura
| Carpeta | Qué hay |
|---|---|
| `fabrica.py` | Orquestador: `python3 fabrica.py temas/<slug>.py` genera las 3 versiones en `/home/claude/salidas/<slug>/` y anota en `catalogo.json` |
| `temas/` | Un archivo por video: textos, pronunciación, colores del tema y versiones cortas |
| `biblioteca/fondos/h` y `/v` | Fondos generados por Fernando (ChatGPT), horizontales y verticales (ver `biblioteca/README.md`) |
| `marcas/<pagina>/` | Logo, colores, narrador y presentador (`marcas/comics-store/intros/`) |
| `explicativo/` | Motor: `motor.py` (voz, música, karaoke, render), `compositor.py` (escenas), `resena.py` (plantilla de reseñas, presentador animado, versiones cortas) |
| `voz_fernando.enc` | Voz de Fernando cifrada (se descifra con setup.sh) |
| `generador.py` | Videos estilo plantilla (datos/tops/pronósticos) |

## Reglas fijas
- Reseña: intro presentador → portada → spoilers → Cap. 1 Historia → Cap. 2 Detrás de cámaras → Cap. 3 Opinión → calificación → cierre. Ganchos en 4 puntos.
- Cortas: gancho en 2–3 s, sin capítulos, cierre "reseña completa en nuestro YouTube".
- Colores de subtítulos según el tema (`COLORES` en el archivo del tema).
- Nunca dibujar personajes con derechos; nada de imágenes de películas.
- Nombres en inglés → `PRON` con fonemas en inglés.
- Renders largos: lanzar con nohup y vigilar con sleep (solo avanzan mientras hay herramientas corriendo).

## Reglas de calidad (aprobadas 17-nov-2026)
- Sobre fondos de foto NO se dibujan objetos ni siluetas de código (se ignoran solos). Las personas salen en las escenas clave que genera Fernando (Pnn por película).
- Datos y cifras van como etiqueta (`tag`), no como dibujo.
- El primer plano del presentador también mueve la boca con la voz (`boca=(x, labio, ancho/2, mentón, apertura)`).

## Línea gamer (videojuegos, cartoons, superhéroes, productos gamer) — nov 2026
- Narrador: el mismo encapuchado, en set neón: marcas/comics-store/intros/gamer_narrador_h.png y _v.png (ya mejorados x2).
- Las figuras del fondo son mercancía real de Fernando, solo decoración: no animarlas, no nombrarlas, no ponerlas al frente en miniaturas.
- Falta: coordenadas de cabeza/boca para animarlo (como Anfitrion de terror) y sus escenarios.
- GTA VI y demás juegos: sin capturas, logos ni personajes; escenas originales con la ambientación.

## Guía de regalos (Navidad) — nov 2026
- `explicativo/regalos.py` + `explicativo/regalos/rgNN_<tema>.py` → `python3 ... fb|tt salida.mp4`. Fernando escoge los 5 productos y manda las fotos (las de la web, con marco neón y REC); van en `productos/<tema>/p1..p5.jpg` (no se suben al repo).
- Narrador = CLIPS REALES de Higgsfield (Kling, 10 s, sin voz) en `marcas/comics-store/intros/clips/` (navidad_hablando_v1/v2 = 9:16, h/h2 = 16:9 para YouTube); se alternan tomas en bucle de ida y vuelta. Ya no se anima la boca de la foto (se veía mal).
- Pedestal: `biblioteca/fondos/v/navidad_pedestal.png`. No renderizar dos videos a la vez (se queda sin memoria).
- Productos SIN fondo (rembg isnet) con borde neón VERDE del logo, apoyados en el centro del pedestal; los anchos crecen hasta 1,45x. Recortes en `productos/<tema>/cN.png`.
- Pedestal: `navidad_pedestal_limpio.png` + letrero de Fernando `biblioteca/efectos/letrero_paraiso.png` (tubos verde/rosado parpadeando por separado). "REGALO #n" va en el borde del pedestal, encima del nombre.
- Overlays en video de Fernando (`biblioteca/efectos/video/`): neon_parpadeo, neon_escenario, bokeh_navidad, destello (al aparecer cada producto), light_leak (transiciones). Mezcla "screen".

## Teorías con figuras de la tienda (Strange/Doom) — nov 2026
- `explicativo/teoria_figuras.py` + `explicativo/t01_strange_doom.py tt|fb|yt|final salida.mp4` (yt y final con FORMATO=horizontal; el segmento `final` es la pantalla final de YouTube: se le agregan 7 s congelados y se pega al final).
- Figuras = FOTOS DE FERNANDO (sus productos de ML/web), recortadas con rembg isnet + limpieza de restos blancos; contorno neón por personaje (Doom verde, Strange naranja, Thanos morado; `COLOR_FIG`). Recortes en FIG_DIR (no se suben).
- Narrador = clips reales de Higgsfield del set gamer: `intros/clips/gamer_hablando_v1..v6` (9:16) y `gamer_hablando_h1..h2` (16:9). `gamer_otroset_h1` es de otro set: no mezclar. Cada escena de narrador usa otra toma: solo los tramos donde está hablando (detección de movimiento en la cara), arranca ya hablando y el clip avanza al ritmo de la voz (casi quieto en los silencios). Los clips con corte de cámara se parten solos en tomas separadas. Imagen del set 16:9: `intros/gamer_narrador_h2.png`.
- Animaciones en código: hilos del tiempo, mandalas, contador, ajedrez, dominós, planeta de parches, cómic inventado, línea de tiempo, estrellas, caja de comentario + barra de suscribirse. Subtítulos neón verde/naranja.
## Narrador en video real (24-nov-2026)
- Clips del narrador que genera Fernando (Higgsfield) en biblioteca/narrador/terror/{h,v}/*.mp4; boca medida con herramientas/medir_boca.py (insightface, modelos buffalo_s de GitHub) → boca.json.
- explicativo/narrador_video.py arma para cada escena una edición de los clips que sigue la voz (trozos de 0,3 s, velocidad 0,8–1,2x, fundidos cortos). Correlación boca–voz medida ≈0,5 sin desfase.
- Activo por defecto en YouTube horizontal (NARRADOR_VIDEO=0 para volver al narrador animado). Para agregar clips: copiar mp4 y volver a correr medir_boca.py.
- Narrador SINCRONIZADO (nov-24): los clips traen audio; se mide cuándo habla el narrador y cada aparición arranca justo donde él empieza a hablar (menos el lead), así entra hablando a la vez que la voz; luego velocidad normal, sin congelar. `motor.render` deja la actividad de la voz en `fn.voz`/`fn.lead`.
- Subtítulos de la guía de regalos en y_sub=195 (encima del letrero neón, que debe verse).
- `t02_si_dejaste_marvel.py` ("Si dejaste Marvel después de Endgame"): mismas reglas. Figuras disponibles (fotos de Fernando, en FIG_DIR): doom_*, strange_*, thanos_*, iron_*, cap_*, loki_*, thor_*, wolverine_*, magneto_*, xavier_silla, reed_estira, cosa_pie, cuatro_grupo, hulk_*, wanda_*. Los bustos (cap_saludo, thor_cerca, magneto_cerca, loki_cubo, wanda_cerca) van solos, no en parejas. `h_fit` evita que las poses abiertas se salgan del cuadro. Duraciones: revisar la suma del log antes de renderizar todo (TikTok ≥60 s, FB ~2 min, YouTube ≥5 min).
- Narrador GAMER sincronizado por BOCA (nov-24): clips partidos en cada corte de cámara en `biblioteca/narrador/gamer/{v,h}/*.mp4` + `boca.json` (medir_boca.py). `teoria_figuras.narrador_escena` normaliza la boca con todas las tomas juntas (una toma quieta no se infla) y edita trozos de 0,4 s que siguen la voz desde el primer cuadro; saltos caros y, entre tomas distintas, corte limpio (sin fundido doble). Para nuevos clips: partir en cortes, extraer cuadros a /tmp/narrador_frames/gamer/<ori>/<nombre>/ y correr medir_boca.py.

- ENTRADAS por línea (nov-24, guardadas en biblioteca/entradas/entradas.json como "entrada_gamer" y "entrada_terror"): TERROR = presentador encapuchado con "Hay historias que deberían permanecer enterradas…". LÍNEA GAMER (superhéroes, videojuegos, reseñas, teorías) = `INTRO_GAMER` en teoria_figuras.py: "Bienvenido a Comics Store. Aquí hablamos de héroes, villanos y videojuegos como nadie te los ha contado. Empecemos." Nunca mezclar. Cierre gamer: "¡Nos vemos en el próximo video!".
- Guía de regalos por PERSONAJE (nov-24): rg03 Spider-Man (hecho), rg04 Hulk, rg05 Capitán América (guiones listos). Orden: Marvel → DC → anime. TikTok debe durar ≥60 s (agregar 2 frases del narrador con mini-producto).
- Fotos: Chrome (extensión) arma una tira de 1200px por producto y la descarga a Descargas; `explicativo/regalos/recortar.py tira.jpg productos/<tema> solido|figura ...` recorta. Chrome debe permitir descargas múltiples para comics-store.com.co.
- `motor.render` guarda un segmento por escena (`<salida>.seg/`): si el entorno se reinicia, retoma. `herramientas_cola.sh` + cola.txt renderiza en fila.
- "Así nació Doom" (nov-25, `t03_asi_nacio_doom.py`): YouTube 10-20 min + 4 shorts verticales sacados del mismo guion (`s1..s4`, tramos por texto con `_tramo`). Mezcla figuras con IMÁGENES HD de Fernando (ChatGPT, sin personajes con derechos) en `biblioteca/fondos/doom/01..14.png` con `e_foto` (movimiento de cámara). AUDIO: `sonido.py` = música épica y ambientes generados por código (viento, fogata, chimenea, infierno, máquina, explosión, trueno, magia, campanas, forja, cosmos, noche, impacto); `motor.render(musica="epica")` y cada escena puede llevar `fn.amb = "viento+magia"`. SEMILLA por tema para que el narrador abra con otras tomas. Parte 2 ("Así termina Doom en Doomsday") después del 18-dic.
- Reed Richards: usar SIEMPRE figuras de pie (reed_pie, reed_legends, reed_pie2, reed_herbie) rotando; NO usar reed_estira (pose acostada, se ve de otra escala junto a Doom). Figuras nuevas en FIG_DIR: antorcha_mcu, sue_mcu, cosa_mcu, yelena_pie, cap_sigilo, iron_cromo, magneto_mckellen, thor_iw, gambit_pie, ciclope_pie, doom_pie4.
- PROPORCIÓN: figuras que comparten escena usan la MISMA altura (la menor que quepa) — e_dos/e_grupo. Nunca escalar cada figura por separado.
- CLIMA VISUAL (explicativo/clima.py): lluvia, relámpagos, nieve, viento, parpadeo de noche, brasas/fuego, destello de explosión. Por escena con fn.clima (mapa FOTO_CLIMA por imagen + CLAVE_CLIMA por palabra) y `esc = clima.envolver(esc)`.
- SERIE "CAMINO A DOOMSDAY" (10 caps, plan en el proyecto: claude/Serie_Camino_a_Doomsday.md). Cap 3 = explicativo/t04_illuminati.py (importa t03 y cambia IMG_DIR/SEMILLA). Fondos en biblioteca/fondos/illuminati. Figuras nuevas: blackbolt_mano/pie, bestia_mcu/clasico/ruge/estatua.
- Cap 4 Incursiones = explicativo/t05_incursiones.py (fondos biblioteca/fondos/incursiones; figura nueva molecula_pie). Escenas nuevas: e_reloj (cuenta regresiva), e_dilema, e_revela (silueta que se revela), e_moleculas.
- Cap 5 4 Fantásticos = explicativo/t06_cuatro_fantasticos.py (fondos biblioteca/fondos/cuatro). Figuras nuevas: annihilus_pie/alas, topo_pie/grupo/moloides, franklin_pie, futuro_pareja/trio.
- NARRADOR v2 (desde Cap. 6): _planificar_v2 en teoria_figuras. Tomas de 1,2 s mínimo, boca nunca quieta con voz (penaliza x3), historial global que prohíbe repetir el mismo tramo/gesto, al cortar cambia de toma y alterna plano general (h*) / primer plano (cv*). Los primeros planos horizontales cv*.mp4 salen de los clips verticales (recorte 1080x608 alrededor de la cara, escalado a 1920x1080). Para más variedad: pedir a Fernando más clips HORIZONTALES 16:9 de Higgsfield (10-15 s, distintos gestos).
- NARRADOR 30 fps: después de setup.sh correr `python3 herramientas/narrador_30fps.py` (convierte clips a 30 fps interpolados + primeros planos cv* con cas, y reescala boca.json). El editor v2 reproduce SIEMPRE a 1x (sin cambios de velocidad: se veían raros).

## Recortador de shorts + guías de animación (28-nov-2026)
- `recortador/` (adaptado de claude-shorts, MIT): saca shorts verticales de un video largo. Transcribe por palabra (Parakeet vía sherpa-onnx en la nube, faster-whisper en el PC), Claude elige tramos con `RUBRICA_claude-shorts.md`, cortes ajustados a frases y silencios, karaoke neón con colores de `marca.json`, gancho arriba y cierre "VIDEO COMPLETO EN NUESTRO CANAL" + sitio. Con `--guion` los subtítulos salen exactos. Preparar con `RECORTADOR=1 ./setup.sh`. Ver `recortador/README.md`.
- `referencias/motion/` (iart-ai, MIT): reglas de gráficas animadas, carrera de barras, tipografía cinética, subtítulos y cuenta regresiva. `herramientas/hoja_contacto.sh` para revisar inicio|mitad|final.
- Revisados y NO integrados: ffmpeg-skill (repite lo que ya hace el kit), ghost-editor (es para videos grabados hablando a cámara), HyperFrames/MotionClone/Three.js (otra tecnología, no aportan a los formatos aprobados), yt-dlp (solo para contenido propio).

## VOZ FIJA (29-nov-2026, la definitiva)
- Fernando fijó para TODOS los videos la voz "B": Alex + su voz, con acento latino. `VOZ_MODO=clonada`, `VOZ_ACENTO=es-419`, `VOZ_BLEND=0.42,0.56,0.6,0.33`. Es la predeterminada en generador.py, vc.py y motor.py (no hace falta pasar variables). Necesita VOZ_KEY en setup.sh.
- CANDADO (29-nov-2026): generador.py se NIEGA a renderizar si falta la voz de Fernando (voz_fernando/*.wav), si el acento no es es-419 o si Kokoro no carga. Ya no cambia en silencio a Piper. Si sale "❌ VOZ B NO DISPONIBLE", correr ./setup.sh con VOZ_KEY. Cada render imprime "🎙️ Voz: ..." para comprobarlo.
- `VOZ_MODO=alex` (Alex directa) o `VOZ_ACENTO=es` (acento de España) solo si Fernando lo pide para un video puntual.
- Nombres en inglés vía PRON_BASE (incluye "mouse pad"); los guiones no deben redefinirlos en español.
- NARRADOR LIPSYNC (lo definitivo): cada frase del narrador se guarda como audio fijo en biblioteca/narrador/gamer/lipsync/<clave>.wav (+ .txt). Fernando lo sube a Higgsfield → Lipsync Studio con la imagen del narrador (gamer_narrador_h/_v.png) y devuelve el video; se guarda como <clave>_h.mp4 o <clave>_v.mp4 y la escena lo reproduce tal cual (boca real, sin cortes). Sin video lipsync, cae al editor v2. La ENTRADA es siempre la misma frase: clave 9220b8e1f0.
- PRON: desde el 28-nov PRON_BASE pone en inglés los nombres de cómics; en guiones nuevos NO redefinir esas palabras en PRON (se sobreescriben con la versión en español).

## Entrada y narrador (aprobado por Fernando, 28-nov-2026, desde Cap. 6 Camino a Doomsday)
- El video de YouTube empieza con 2 s de plano general quieto y sin sonido: `biblioteca/narrador/gamer/plano_general_2s.mp4` (se pega al inicio al hacer el concat, igual que la pantalla final).
- Luego la intro del narrador con primeros planos y cortes (1.ª escena del narrador, sin restricción).
- Desde la 2.ª aparición del narrador: solo plano abierto (h1_0, h2_0), sin primeros planos ni acercamientos (`NARR_PLANO=abierto`, por defecto).
- Voz "B": VOZ_MODO=clonada, VOZ_ACENTO=es-419, VOZ_BLEND=0.42,0.56,0.6,0.33 (mitad Fernando, mitad Alex). El caché de frases del narrador incluye modo/acento/mezcla en la clave.
- "X-Men" se pronuncia en inglés: PRON {"x-men": ("en", "X-Men")}.

## Máscara LED del narrador y efectos variados (aprobado por Fernando, 28-nov-2026 — tema cerrado)
- El narrador lleva SIEMPRE una máscara negra (desde debajo de la nariz) con luces LED que cambian entre 6 colores neón y se abren con la voz: `herramientas/mascara.py` (insightface buffalo_s en /home/claude/modelos; puntos de cara por clip en `<clip>.cara.json`, se generan solos). Desactivar solo con NARR_MASCARA=0.
- Con la boca tapada: UNA toma larga por aparición, a 1x, sin cortes (va y vuelve si la escena es más larga que el clip), cada aparición con otra toma (`_plan_toma_larga`).
- El plano general de 2 s del inicio también lleva la máscara (`plano_general_2s.mp4`).
- Sonido: `explicativo/efectos.py` — 10 transiciones distintas sin repetir las 3 últimas + acentos (golpe, braam, riser, tensión, terror, latido, trueno, brillo, explosión) por tipo de escena y palabras clave, mínimo 9 s entre acentos y ninguno en la bienvenida.
- Voz B en t05/t06/t07; "X-Men" en inglés en PRON_BASE.
- Presentador encapuchado de terror/reseñas (`Anfitrion` en resena.py, plano normal y primer plano): también lleva la máscara, pero SOLO luz roja neón; sigue la rotación de la cabeza. Puntos de cara en `<imagen>.cara.json`.
- La voz B es la predeterminada en motor.py para todos los videos del narrador (VOZ_MODO/ACENTO/BLEND con setdefault).

## Reseñas de terror con máscara LED roja (28-nov-2026)
- narrador_video.py: con NARR_MASCARA=1 (por defecto) el narrador de terror lleva la máscara LED de herramientas/mascara.py en ROJO (solo rojo; la gamer usa varios colores), una toma larga por aparición a velocidad real, plano abierto (sin primeros planos ni zoom). Usa fn.voz/fn.lead del motor.
- Prioridad: si hay clips en biblioteca/narrador/terror (y NARRADOR_VIDEO≠0) se usa el narrador en VIDEO con máscara roja; si no, el Anfitrion de imagen con máscara roja.
- Entrada terror: biblioteca/narrador/terror/plano_general_2s.mp4 (2 s quieto, sin sonido, con máscara) se pega al inicio del YouTube si el tema tiene ENTRADA_2S = True (fabrica.py). Frase: "Hay historias que deberían permanecer enterradas…" (entrada_terror).
- Temas psicosis/resplandor: voz B (clonada es-419, blend 0.42,0.56,0.6,0.33). Efectos variados y acentos los pone motor.render (efectos.py).

## VOZ FIJA (29-nov-2026, Fernando)
- Todos los videos: voz B = mitad Alex, mitad Fernando, acento LATINO: VOZ_MODO=clonada, VOZ_ACENTO=es-419, VOZ_BLEND=0.42,0.56,0.6,0.33 (ya es el valor por defecto en motor.py). No usar Alex sola ni acento "es".

## Guía de regalos: máscara LED del narrador (3-dic-2026)
- El encapuchado de los videos de regalos (clips Higgsfield navidad_* en marcas/comics-store/intros/clips/) también lleva la máscara negra con luces LED de colores neón que se encienden con la voz (herramientas/mascara.py, igual que el narrador gamer). La pone regalos.PresentadorVideo._mascara; los puntos de cara quedan en <clip>.cara.json. Desactivar solo con NARR_MASCARA=0.
- Los clips del narrador de Navidad ya están en el repo (antes solo existían en la sesión).

## Mejoras de calidad (13-dic-2026) — ideas de GSAP, Motion Skills y "Gemini revisa tu video", hechas en Python
- `explicativo/movimiento.py`: curvas de movimiento (frenan, aceleran, rebotan): `back_out`, `bounce_out`, `elastic_out`, `p3_out`… + `entrada(t, inicio, "sube|zoom|golpe|rebote|giro|izq|der|fundido")`, `pop()` y `camara()` con curva. Usarlas en escenas nuevas en vez de movimientos lineales.
- Subtítulos neón animados (`lib.SUB_ANIM = True`, por defecto): la línea entra subiendo y frena; la palabra que se dice "salta" con rebote (más fuerte en palabras clave); más aire entre palabras. `lib.SUB_ANIM = False` vuelve al estilo anterior.
- `revisor.py`: fabrica.py revisa SOLO cada video al terminar (formato y duración por red, volumen -14 LUFS, silencios largos, pantallazos negros, imagen congelada >3 s, voz vs guion con transcribir.py) → `<video>_revision.txt` + `<video>_hoja.jpg`. Si sale ❌ o ⚠️, corregir antes de entregar a Fernando. Saltarlo: `SIN_REVISOR=1`.

## Los Simpson — edición de lujo (13-dic-2026)
- `explicativo/s01_simpsons.py yt|fb|tt salida.mp4` (yt con FORMATO=horizontal; SOLO=<bloque> para probar un capítulo). 14 capítulos, ~21 min.
- Figuras de Fernando recortadas en /home/claude/simpsons/fig (no se suben; manifest + rembg isnet). Fondos 01..30 en /home/claude/simpsons/img (lista en el docstring).
- FONDOS VIVOS (`fondo_vivo`): cámara con curva, profundidad (fondo desenfocado detrás de figuras) + paralaje, rayos de luz, polvo, luces que parpadean, humo, lluvia, flashes, hojas — tabla FX por fondo. Ambiente sonoro por fondo (AMB).
- MÚSICA `musica="sitcom"` (sonido_sitcom.py, composición original): ánimo por escena con fn.mood: alegre (swing), misterio, tension, epico, top (redoble + platillo). Ambientes nuevos: bar, tv, pajaros, aula, lluvia, flashes, multitud, monitor, tienda, fabrica, vitrina, redoble.
- Narrador gamer: los clips no están en el kit → se usa `e_host()` (logo Comics Store que late con la voz). Si vuelven los clips, cambiar NARR() a e_narrador().
- Voz: ~171 palabras/min con pausas → 20 min ≈ 3.400 palabras.
- (13-dic) Narrador geek con tapabocas LED en s01: `e_geek()` usa biblioteca/narrador/gamer/h/h1_0r y h2_0r (ida y vuelta) + herramientas/mascara.py (puntos .cara.json con insightface buffalo_s en /home/claude/modelos). En vertical recorta el centro.
- (13-dic) motor.render: CACHÉ DE VOZ en /home/claude/tts_cache (TTS_CACHE). Renders largos en 2 fases: `PREVIEW=1` (genera toda la voz) y luego el render normal en otro proceso, que no carga los modelos → no se queda sin memoria (un render de 20 min murió por OOM con los modelos de voz cargados).
- Recortes: tras rembg rellenar huecos pequeños cerrados (ojos, dientes) — ver /home/claude/simpsons/repulir.py (UMBRAL por figura; Lisa necesitó .1).
- (14-dic) `explicativo/paneles.py`: estilo viral RAYOS X / CORTE — panel(), rayos_x(foto), corte_capas(), callout(). Demo: `explicativo/demo_paneles.py` (Bart). El personaje que se mueve en esos videos sale de un generador de video IA (Kling/Veo/Higgsfield); Claude pone guion, prompts, paneles, voz y edición.
- (14-dic) `explicativo/efectos_vector.py`: estilo explicador vectorial (video del reactor): rayos_electricos, ondas, anillo_carga, calentar(figura), vapor, contador_chip (número grande con unidad), icono_microondas, mosaico (1 objeto -> pared de miles). Demo: `demo_vector.py` (Homero en la planta).

### Short "explicador vectorial" (s02_donas.py, 14-dic-2026)
Fórmula: pregunta gancho → dato real con contador → objeto cotidiano (dona 190 cal) → regla de conversión → mosaico de miles → "peligro" (calentar+vapor+anillo) → CTA a YouTube. Icono nuevo `EV.icono_dona()`; `calentar()` ahora colorea al rojo vivo (sin gris). Render: `FORMATO=vertical python3 explicativo/s02_donas.py out.mp4` (HOJA=1 para hoja).

## Doomsday explicado (20-dic-2026) — biblioteca Marvel y poderes
- `explicativo/t12_doomsday_explicado.py yt salida.mp4` (FORMATO=horizontal): video largo 40+ min (post-créditos, cómics, errores, teorías, taquilla, top 10).
- BIBLIOTECA PERMANENTE: `biblioteca/figuras/marvel/` (84 figuras recortadas, nombre = personaje_pose, ver README) y `biblioteca/fondos/doomsday/dd_*.jpg` (32 fondos). Usar FIG_DIR=biblioteca/figuras/marvel en todos los videos Marvel.
- `explicativo/poderes.py`: `poderes.activar()` le pone a cada figura su efecto según el personaje (Thor rayos, Doom humo verde, Doom blanco humo blanco, Wanda humo rojo, Antorcha fuego, Cíclope/Capitana Marvel energía, Sue burbuja, Strange/Gambito chispas…). También `explosion()` (mundos chocando) y `nave_cayendo()` (nave genérica sin logos). El halo `_glow_sprite` corregido (ya no se ve cuadrado).
- `fondo_vivo` en t12: cámara con curva, desenfoque detrás de la figura, rayos de luz, polvo; explosión automática en fondos de Tierras chocando; humo en fondos de cápsula/cañón.

## Biblioteca de figuras y fondos (actualizada 28-dic-2026)
Todas las figuras son fotos de la tienda de Fernando, recortadas y con nombre de personaje; los fondos los genera él en ChatGPT.
- `biblioteca/figuras/marvel/` (126): ver README.md (Doom, Thor, Iron Man, Cap, Hulks, 4F, X-Men, Spider-Man/Miles/Gwen, Venom, Thanos, Ultron, Apocalipsis, Sinister, Cráneo Rojo, Black Panther, She-Hulk, Black Bolt, Khonshu, Hyperion, Hombre Molécula, Capitán Britania, zombis, Knowhere…). Efectos por prefijo en `explicativo/poderes.py`.
- `biblioteca/figuras/harrypotter/` (29) · `biblioteca/fondos/harrypotter/` (17)
- `biblioteca/fondos/doomsday/` (32 dd_*) · `biblioteca/fondos/battleworld/` (23 bw_*)
- `biblioteca/fuentes/UnifrakturMaguntia.ttf` (letra gótica, OFL) para mapas y títulos medievales.
Regla: cada figura o fondo nuevo que mande Fernando se guarda aquí con su nombre y se sube a la rama video-guerra-de-peludos.

## VOZ FINAL (31-dic-2026) — cerrada por Fernando, no cambiar
- Sigue siendo Alex + Fernando en acento latino, ahora 2/3 Fernando y 1/3 Alex: `VOZ_BLEND=0.42,0.56,0.6,0.33`, entonación más abierta `VOZ_EXPR=1.35`, audios limpios nuevos con prioridad `VOZ_SESGO=0.04` (fernando_5). Todo ya es el valor por defecto.
- Referencias usadas: fernando_2, fernando_4 y fernando_5 (menos memoria; no correr la voz a la vez que otros procesos pesados).
- `vc.pulir` devuelve brillo y cuerpo a la voz.

## ESTILO VIVO (aprobado 31-dic-2026)
- Carpeta `vivo/`: motor 2.5D (fondos con profundidad, fuego y humo que fluyen, figuras con luz y capa al viento, palabras que explotan, transiciones). Ejemplo completo: `vivo/doom.py` + `vivo/audio.py`. Sin Higgsfield por ahora.
- Antes de animar, mostrarle a Fernando la tabla de escenas (voz | pantalla).
- Carpeta `mundo3d/`: motor 3D real (mar con olas, Luna, rayos, letras de piedra, figuras como foto plana). Leer `mundo3d/LEEME.md`. Usarlo en las tomas fuertes; `vivo/` para el resto.

## CADA FIGURA CON SU PODER ATADO (pedido de Fernando, 31-dic-2026) — USAR SIEMPRE
`vivo/poder_fig.py`: `f=poder(f,'thor_grito',t,alto,x,y)` pone la figura (foto plana, cara intacta) con SU efecto, su color y los puntos exactos (manos, ojos, pecho, pies, arma, varita, escudo).
- 419 figuras atadas: Marvel, DC, Harry Potter, Doom, Dragon Ball, Naruto, One Piece, Demon Slayer, Jujutsu Kaisen y Los Simpson. Catálogo visual: `biblioteca/figuras/_poderes/hoja_1..8.jpg`.
- `nivel='corto'` (completo), `'largo'` (medido) o `'calma'` (apenas); `k` sube o baja; `solo=`/`sin=` eligen efectos. Vertical y horizontal.
- En cortos: entrar con poca fuerza y crecer (`k` de 0 a 1 en 0,4 s) cuando la voz dice el nombre o el poder. En largos: `calma` mientras se narra y `corto` solo en el momento FUERTE del capítulo.
- 29 efectos: luz, neon, props, aros, brillo, burbuja, cartas, cinta (agua/fuego/energía), comic, emoji, garras, haz (ojos), humo, llama (aura), manos, metal, ojos, ondas, orbe, part (chispa, estrella, hoja, pétalo, burbuja, brasa), propulsor, rayos, reactor, red, sentido, sombra, suelo, tamano, velocidad.
- Recetas en `vivo/poderes_fig.json` (primero `personaje_pose`, luego `personaje`). Puntos en `vivo/puntos_fig.json`.
- FIGURA NUEVA (cada vez que Fernando mande una): recortar, guardar en biblioteca, `python3 vivo/atar_figura.py serie/nombre_pose [orbe=x,y]`, agregar receta si el personaje es nuevo y mirar la prueba.
- Reemplaza a `explicativo/poderes.py` en videos nuevos. El fuego, la magia y los golpes son luz y partículas: no se dibuja ningún personaje.
- Recortes flojos (borde dentado o restos de fondo; pedir foto mejor): sue_campo (usar sue_pie o sue_escudo), grupo_amigos, playset_casa; reed_salta viene cortada abajo (usarla con el pie fuera del cuadro). DC: 18 (Batman, Superman, Supergirl, Mujer Maravilla, Flash, Linterna Verde); faltan villanos (Joker, Harley, Lex, Darkseid) y Aquaman, Cyborg.
- LOS SIMPSON (corrección de Fernando, 31-dic-2026: el estallido plano quedaba por debajo de los demás). NO usar `comic`. Ahora: `luz` (contraluz con rayos volumétricos y piso iluminado) + `props` (objetos con volumen y desenfoque) + su escenario real (`vivo/escenario_fig.json`: Moe en la taberna, Burns en la planta…). Color de luz que contraste con el amarillo (azul, morado, rosado, verde), nunca amarillo ni naranja. Opciones listas también: `neon` (aro) y `humo`+`luz`. Pendiente que Fernando elija A, B o C; por ahora va la A.
- `frink` no es foto de figura sino un modelo digital: NO usar en videos hasta que Fernando lo apruebe o mande una foto.
- Ejemplo: `ejemplos/efectos_por_tema/muestra_poderes.py`.
- VOZ AL ARRANCAR CUALQUIER VIDEO: la primera palabra va sin efectos ni música encima; el golpe de entrada termina antes. Si la primera letra sale comida, grabar con una palabra antes y cortar (`ejemplos/versus/ini2.py`).
- FORMATO DE DUELOS APROBADO. (31-dic-2026, "está a otro nivel"). Siempre: entrada de 0,75 s con el logo + letrero de neón "Comics-Store" verde y fucsia con parpadeo, segundos 12-18 abajo y 32-38 arriba de todo, nunca en el centro (contra robo de contenido). Ver `ejemplos/versus/LEEME.md`.
- CIERRE FIJO DE COMICS STORE en la serie de duelos: síguenos + únete a la familia + la vitrina de Fernando con sus productos en caja + Comics-Store.com.co escrito a máquina de escribir, el paraíso del coleccionista (ver `ejemplos/versus/LEEME.md`).
- SERIE "¿QUIÉN GANA?" Marvel contra DC: `ejemplos/versus/LEEME.md` (estructura, reglas, duelos). 23 figuras nuevas (31-dic-2026): Zod, Doomsday, Peacemaker, Aquaman, Cyborg, Green Arrow, Catwoman, Hawkeye, Black Widow, Visión, Quicksilver. De DC ya solo faltan Joker, Harley, Lex y Darkseid.

## TEMAS: los efectos son los mismos para todo (31-dic-2026)
`vivo/efectos_fig.py` tiene los efectos del short de Iron Man hechos generales: `figura`, `chorro`, `luzp`, `rayo`, `choque`, `arco`, `llamas` (`TINTE_FUEGO` cambia el color), `explosion`, `pinta_holo`, `extra` (elenco 3D), `lugar` (cualquier fondo), `barra`. Probado con Harry Potter en vertical. Por tema solo cambian color, fondo, figura, sonido y para qué se usa:
| Tema | Colores | Cómo se adaptan |
|---|---|---|
| Marvel | rojo/dorado o el del personaje | propulsores, rayos, repulsor, armadura escaneada |
| DC | azul/rojo; negro/amarillo; verde | ciudad de noche con lluvia, `arco` de velocidad, luz verde (`TINTE_FUEGO`), silueta en el techo |
| Harry Potter | dorado/verde/morado | `rayo` de varita contra varita, `llamas` verdes, `pinta_holo` dorado como hechizo que se deshace, `barra` MAGIA |
| Anime | naranja/azul eléctrico | aura con `llamas`, `choque`, `explosion`, estelas de velocidad |
| Los Simpson | azul, morado, rosado o verde que contraste con el amarillo | su escenario + `luz` + `props`; sin estallido plano |
| Terror | rojo/negro, azul frío | niebla, silencio, `vaho`, luz que parpadea; pocos golpes |
| Videojuegos / GTA | rosado/cian neón | `ciudad`, persecución, `barra` VIDAS, `estado` |
| Cómics en general | según la editorial | tinta y papel (`accion.js`), viñetas, `nota` |
Personajes con derechos: siempre con las fotos de las figuras de Fernando; sin foto, silueta genérica. Biblioteca hoy (figuras): Marvel 155, Simpson 111, Harry Potter 29, Doom 10, anime 73, DC 18.

## RITMO: CORTOS vs LARGOS (orden de Fernando, 31-dic-2026)
APROBADO por Fernando: el estilo, los efectos y los cambios del short de Iron Man (Armor Wars) y de COMANDOS_PRO quedan en firme para TODOS los próximos cortos.
- CORTOS: energía completa. Plantilla `ejemplos/iron_armor_wars/`, 3 ganchos, un cambio visual por frase.
- LARGOS (30-40 min): se usan los MISMOS efectos, pero más medidos y combinados con imágenes, figuras, fondos, narrador gamer y los efectos que ya teníamos. Que no quede explosivo: hay que manejar los tiempos.

Guía de dosis para largos (cifras propuestas por Claude, se ajustan con lo que diga Fernando y con la retención real):
| Nivel | Parte del video | Qué lleva | Duración de cada toma |
|---|---|---|---|
| CALMA | ~77 % | narrador gamer, figuras y fondos con cámara lenta, niebla, polvo de luz, subtítulos | 6-12 s |
| APOYO | ~20 % | `lista`, `contador`, `etiqueta`, `nota`, `tachado`, `ranuras`, `barra` por capítulo, comparaciones, cambio de foco | 4-8 s |
| FUERTE | ~3 % | 3D, choque, explosión, fuego, tiempo detenido, holograma, pantalla partida | 4-8 s |
1. Un momento FUERTE por capítulo (cada 3-4 min), más la apertura y el clímax: 10 a 12 en 40 min. Va en la frase que más importa del capítulo.
2. Nunca dos FUERTES con menos de 90 s entre ellos. Después de uno, 20-30 s de calma.
3. Curva: apertura fuerte (30 s) -> calma -> sube al final de cada capítulo -> el clímax es el mayor -> cierre tranquilo.
4. Re-gancho cada ~4 min con la fórmula 2 (anunciar y demorar), con recurso de APOYO y no con explosión.
5. Máximo 2 tipos de transición por capítulo; el resto, corte simple o fundido suave. Temblor de cámara solo en FUERTE.
6. No repetir el mismo efecto fuerte en dos capítulos seguidos.
7. Sonido: camas suaves y pocos golpes en calma; diseño completo solo en FUERTE. La voz siempre manda.
8. En la tabla de escenas del largo, agregar la columna NIVEL (calma/apoyo/fuerte) y contar los fuertes ANTES de renderizar.
9. Tiempo de máquina: 1 min de 3D son ~1 hora de render. Por eso el 3D total de un largo no pasa de 1-1,5 min.
10. Horizontal 1920x1080: rehacer el encuadre de cada efecto a lo ancho, no recortar el vertical. Probar en fotos primero (los efectos nuevos solo se han usado en vertical).

## COMANDOS PRO (31-dic-2026) — LEER SIEMPRE antes de un short
- `COMANDOS_PRO.md`: catálogo de todos los efectos (Stark, Doom, Thor, persecución, marinero) y tabla "si la frase dice X, usar Y". Orden de Fernando: aplicarlos a los próximos cortos según lo necesite cada escena, con el acabado más profesional posible.
- `vivo/pro.py`: contador vivo, comentario, tachado, pasos, llamado, vaho, color, desenfoque, piso mojado, contacto, cortina.
- `mundo3d/personaje.js` + `calle.js`: narrador 3D articulado en calle con lluvia.
- `mundo3d/mundos.js`: paisaje, ciudad y espacio (tabla por ambiente en COMANDOS_PRO.md).
- Todo short usa las 3 fórmulas de gancho de COMANDOS_PRO.md (arranque, mitad, "mándaselo a…").
- Las figuras de Fernando van como foto plana, sin relieve (corrección del 31-dic-2026).

## NARRADOR GAMER INTOCABLE + SETUPS POR TEMA (orden de Fernando, 31-dic-2026)
- El narrador encapuchado en su setup gamer va SIEMPRE tal cual (clips reales + máscara LED). NUNCA reemplazarlo por el narrador 3D.
- Fernando hará varios setups según el tema (los manda él). Guardarlos en `biblioteca/narrador/<tema>/` y usar el que corresponda.
- El motor 3D (`mundo3d/personaje.js`) está APROBADO para crear OTROS personajes 3D originales de las historias. No modelar personajes con derechos.

## SONIDO PRO (orden de Fernando, 31-dic-2026)
- Sonidos REALES de `sonido_pro/` puestos en el cuadro exacto con `mezcla.py`, y revisión con `oido.py` antes de entregar. Instalar: `sonido_pro/instalar.sh`. Reglas en `sonido_pro/LEEME.md`.

## PRONUNCIACIÓN (31-dic-2026)
- `pronunciacion.json` guarda las correcciones de Fernando y manda sobre `PRON_BASE`. Tipos: `en`, `es`, `ipa` (fonemas exactos). Se carga sola en todos los videos. `_en_prueba_B`: opciones latinas que él aún debe aprobar.
- ESTADO (31-dic-2026): los 13 dudosos quedaron en versión latina (opción B) y Iron Man, Black Panther y Winter Soldier corregidos por Fernando. El motor quita la "s" fantasma del final de frases cortas (`sin_ese` en generador.py). Nombre nuevo: agregarlo a `pronunciacion.json` y transcribirlo con parakeet antes de usarlo.
- `mundo3d/maniqui.js` + `accion.js`: elenco genérico sin rostro, estilo cómic y control del tiempo.

- Iron Man: "Man" con "a" clara (`mˈan`), nunca "men" (corrección de Fernando, 31-dic-2026). Con `æ` la voz suena a "e".
- Tony: en español, "Toni" (`tˈoni`), nunca "touny" (corrección de Fernando, 31-dic-2026).
