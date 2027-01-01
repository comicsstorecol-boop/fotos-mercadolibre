# COMANDOS PRO — catálogo de efectos y cuándo usarlos (31-dic-2026)
Orden de Fernando: todo lo aprendido de los videos de referencia (Stark, tutorial Doom, noticia, hacker GTA, "hazlo realista", vuelo, Kraken, persecución y marinero) y de nuestras pruebas (Doom, Thor, Narrador 3D) se aplica a los próximos shorts SEGÚN LO PIDA CADA ESCENA, con el acabado más profesional posible. LEER ANTES DE HACER LA TABLA DE ESCENAS.

## 1. Cómo decidir (en este orden)
1. Voz primero. Luego TABLA DE ESCENAS: frase | qué se ve | motor | comandos | transición | sonido. Un comando solo entra si ayuda a CONTAR la frase.
2. Motor: `vivo/` (2.5D: fondos + figuras de Fernando) = base. `mundo3d/` = 1 o 2 tomas fuertes por short. `vivo/pro.py` = recursos de pantalla sobre cualquiera.
3. Presupuesto por short de 30-60 s: 1 gancho visual, 1-2 tomas 3D, 1 contador vivo, 1 cambio de foco, máximo 3 tipos de transición, 1 cierre con llamado. No meter los 40 efectos juntos.
4. SIEMPRE (acabado base): sombra de contacto, luz de contorno, profundidad, partículas del ambiente, resplandor suave, mapeo tonal, gradación de color, grano y viñeta, sonido por acción.
5. Tomas largas y continuas; movimiento de cámara con motivo.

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

## 2. Elegir por lo que dice la frase
| La frase habla de… | Comandos |
|---|---|
| peligro, alguien se acerca, cuenta regresiva | `contador` con alerta, luz de contorno, haz que barre, latido |
| mito o error ("todos creen que…") | `tachado` y luego `cortina` hacia la verdad |
| antes / después, transformación | `cortina` (gris -> final), holograma -> real |
| secreto, "nadie vio…", dos personajes | cambio de foco (`foco`/`ap` en 3D, `desenfoque` en 2.5D) |
| terror, misterio | niebla volumétrica, `color` terror, `vaho`, piso mojado, silencio + pitido |
| explosión, ruptura, traición | palabra que se fragmenta, temblor, humo, silencio después |
| cifra enorme (dinero, años, universos) | contador rodillo, mosaico que se multiplica, número gigante |
| lugar o escala | toma 3D continua, neblina por distancia, mapa iluminado |
| tormenta, mar, poder de rayo | Gerstner, espuma, rayos que iluminan la escena, reflejos |
| magia, fuego, energía | fondos vivos, partículas, resplandor, luz que tiñe la figura |
| lista o top | `paso` (n/12 + título + cápsula) |
| pregunta real de un seguidor | `comentario` al abrir (solo comentarios reales; ocultar nombre y foto) |
| "en ese instante", el momento decisivo | TIEMPO DETENIDO: la acción se congela y la cámara gira (`tau` fijo) + casi silencio |
| "¿y si no hubiera…?", volver atrás | REBOBINANDO (`tau` al revés) + sonido invertido |
| origen, "cómo está hecho", el secreto por dentro | desmontar: SIN COLOR -> MALLA -> HUESOS -> MONTANDO con `onda` |
| poder que altera las leyes, magia, sueño | GRAVEDAD: 0 (`flota`) |
| "hay miles iguales", ejército, clones | multitud de maniquíes en la misma pose |
| personaje sin foto de figura (guardia, ladrón, víctima, científico) | maniquí genérico de `maniqui.js` |
| cierre | `llamado` (comenta UNA palabra) o `vaho`; final que empalma con el inicio |

## 3. Catálogo
### 3D (mundo3d/)
| Comando | Qué hace | Dónde |
|---|---|---|
| Blockout redondo | formas base con esferas y cápsulas, nunca cubos | personaje.js: funciones SDF |
| Remesh | funde todo en una sola piel | personaje.js: `malla` |
| Rigging | 15 huesos con pesos suaves | personaje.js: `pesos` |
| Ciclo de andar | pies clavados (sin patinar), peso en la cadera, brazos | personaje.js: `anda` |
| Gestos (blend shapes) | mirar, parpadear, máscara LED con la voz | `mira`, `parp`, `boca` (0-1 = volumen de la voz) |
| Pelo a pelo (groom) | 9.000 mechones con viento | personaje.js: groom |
| Tela procedural | canalé, arrugas, costuras, tela mojada | personaje.js: `tela`, `U.moja` |
| Desplazamiento | adoquines con relieve real | calle.js: `adoq` |
| Rugosidad | lo mojado brilla, lo seco no | calle.js: material del piso |
| Reflejos planares | charcos con ondas de gotas | calle.js: `ag` |
| Oclusión ambiental | oscurece rincones y contactos | calle.js: pase `ao` (`o.ao`) |
| Sombras suaves | la figura pisa el suelo | luces con `shadow.radius` |
| Luz de contorno | separa del fondo (fría + roja) | calle.js: `rim`, `rim2` |
| Luz volumétrica | conos de farol y haz que barre | calle.js: `cono`, `o.barre` |
| Profundidad de campo | cambio de foco con luces en bola | calle.js: pase `dof` (`o.foco`, `o.ap`) |
| Lluvia y salpicaduras | gotas que rebotan en el piso | calle.js: `lluvia` |
| Olas de Gerstner, dispersión interna, espuma | mar de tormenta | mundo.js: `oM` |
| Cielo, rayos, capa al viento | tormenta | mundo.js: `SK`, `rayo`, `figura` |
| Luna, Tierra, letras de piedra, polvo | espacio | mundo.js |
| Resplandor, mapeo tonal, etalonaje, grano, aberración leve | acabado de cine | `blo`, ACES, pase `col` |
| Maniquí genérico | elenco sin rostro: ropa, color, sombrero o casco, 12 poses que se mezclan, caminar y correr con pies clavados | maniqui.js: `crea`, `.pose`, `.anda` |
| Estilo cómic (tinta y pintura) | sombra por escalones + línea negra en bordes + papel | accion.js: `pin`, pase `ti` |
| Control del tiempo | parar, rebobinar, cámara lenta | accion.js: `tau` |
| Sin gravedad | todo flota y luego cae | accion.js: `flota` |
| Desmontar la escena | gris, malla, huesos | accion.js: `modo` |
| Explosión de cómic | fuego y humo por escalones, escombros, papeles | accion.js: `pu`, `es`, `ho` |
| Carro genérico | diseño propio, con llantas que giran | accion.js: `carro` |
### Mundos por ambiente (mundo3d/mundos.js, 31-dic-2026)
Todo se pide con `dibuja(escena,t,d,opciones)`; ejemplo completo en `plan_mundos.py`.
| Ambiente | Qué trae | Usar cuando la frase habla de |
|---|---|---|
| `paisaje` | montañas erosionadas por agua, nieve según la pendiente, 15.000 pinos, niebla baja, lago con reflejo y luz en el fondo, destello de lente | origen, viaje, reino, soledad, "hace miles de años" |
| `ciudad` | edificios que se arman solos, cuartos visibles tras cada ventana, carros, faroles, maniquí volador con estelas, letras gigantes hechas de edificios | persecución, vuelo, héroe, "alguien te mira", título del tema |
| `espacio` | nebulosa, estrellas, agujero negro con anillo de luz que dobla el fondo (`masa`, `disco`) | multiverso, final, poder, destrucción, misterio cósmico |
| mar | mundo.js (olas, espuma, luna) | tormenta, Thor, naufragio |
| calle | calle.js (lluvia, charcos) | terror, crimen, misterio |
Velocidad en cualquiera: `ant` + `mb` (desenfoque de movimiento), `fov` que se abre al acelerar, temblor pequeño de cámara, `est` (largo de las estelas).
Letras de edificios: `le` .215 con `lz` a 70 m de la cámara; más grande, los edificios de los lados tapan la primera letra.

### Historia con figuras (ejemplos/iron_armor_wars, 31-dic-2026)
Plantilla completa de short con fotos de figuras + fondos + 3D: `figura` plana con contraluz y reflejo, propulsores, repulsor contra escudo, holograma que se roba y se copia, elenco 3D con transparencia (`elenco.js`: ladron, trato, guardia que se apaga, rival, grupo, huye), mar para vuelo rasante (`mar.js`), fuego que sale de una silueta, explosión, escaneo de armadura vacía, barra que baja toda la historia y pantalla partida. Leer su LEEME.md.

### Pantalla (vivo/pro.py)
`contador` · `comentario` · `tachado` · `paso` · `llamado` · `vaho` · `color` (cine, terror, noche_neon, recuerdo, heroico, hielo, veneno) · `desenfoque` · `piso_mojado` (aplicar al FONDO antes de pegar la figura) · `contacto` · `cortina` · `etiqueta` · `lista` · `estado` (rec, pausa, atrás) · `barra_comentario` · `onda` · `ranuras` (casillas vacías que se llenan) · `subtitulo` (palabra actual blanca, dichas en gris, clave en cursiva dorada) · `brasa` (barra que se quema) · `nota` (papel que se escribe) · `hueco` (silueta vacía y luego cae la pieza) · `celulares` (uno le pasa el video al otro)
### 2.5D (vivo/vivo.py y vivo/doom.py)
cámara con profundidad, fuego y humo que fluyen, figura con luz y capa al viento, niebla, chispas, barrido, línea de luz, palabra que explota (`e5`), imagen dentro de las letras (`e0`), holograma -> real (`e2`), metal al rojo (`e7`), grieta (`e6`), mosaico y contador de años (`e10`), frase borrosa -> nítida (`frase`).
### Sonido (OBLIGATORIO desde el 31-dic-2026: leer sonido_pro/LEEME.md)
`sonido_pro/`: 545 sonidos reales CC0, mezclador al cuadro exacto y `oido.py`, que reconoce lo que se oye segundo a segundo. Ningún video se entrega sin pasar por `oido.py linea` y `oido.py revisa`.

### Trucos de guion y pantalla (video del monstruo y los audífonos)
- Chiste por contraste: imagen imponente + sonido u objeto ridículo (rugido -> pato), y el objeto vuelve al final como remate.
- Texto que se vuelve objeto dentro de la escena (lápida, tecla gigante, número gigante, botón) en vez de cartel plano.
- `etiqueta` (esquinas + nombre) y `lista` (filas que se marcan bien o mal) en vivo/pro.py.
- Subtítulo corto de 1-3 palabras en mayúscula, color según la emoción.

### Ganchos de retención (video de ganchos, 31-dic-2026)
1. ARRANQUE: negar lo que todos creen y dejar una pregunta abierta. "Esto no lo grabó nadie." / "A Tony no lo salvó la armadura."
2. MITAD: anunciar lo que falta y NO decirlo todavía. "¿Y el tercero?" + pausa + casi silencio + `ranuras` con una casilla vacía o `hueco`.
3. FINAL: nunca "compártelo". Nombrar a UNA persona: "Mándaselo a quien se iría contigo" + `celulares`.
Regla: la promesa SIEMPRE se cumple dentro del video y el dato es verdadero. No usar las cifras de retención de ese video: son del autor, sin verificar.

## 4. Límites honestos
- El narrador gamer NO se reemplaza por el 3D: va siempre tal cual en su setup, y Fernando mandará setups distintos por tema. El motor 3D es para OTROS personajes originales de las historias (aprobado 31-dic-2026).
- MODELO 3D COMO EXTRAS EN SOMBRA (pedido de Fernando, 31-dic-2026): el esqueleto de personaje.js sirve de base para siluetas genéricas que actúan (guardias, ladrón, científico, soldado, multitud, víctima): contraluz, niebla y sin rostro. Cambiar cuerpo, ropa y pose. NO llevan nada que identifique a un personaje con derechos (ni escudo, casco, máscara, orejas, capa o emblema reconocibles, ni una combinación que lo delate). El personaje conocido sale con la foto de la figura de Fernando; la voz lo nombra.
- El personaje 3D articulado es ORIGINAL (narrador encapuchado). Personajes con derechos: NUNCA modelarlos; van con las fotos de las figuras de Fernando, planas y sin deformar.
- Pendientes: interior tipo biblioteca con rayos de sol y polvo (aún no hecho), trazado de rayos (sin tarjeta gráfica es inviable), dispersión interna en piel 3D (el narrador no muestra piel), relleno de país en mapa, TV retro y recortes de prensa como plantilla.
- Render de calle.js: ~6 s por cuadro a 1080x1920 por proceso (2 procesos).

## 4b. Elegir el estilo visual (uno por short, no mezclar)
- REAL OSCURO (calle.js, mundo.js, mundos.js): terror, misterio, villanos, drama. - CÓMIC (accion.js): acción, superhéroes, humor, "qué pasaría si". - VIVO 2.5D: cuando mandan las fotos de las figuras de Fernando.
- Las figuras conocidas van como foto; el maniquí hace de extras. Nunca vestir al maniquí con el traje o los colores que delaten a un personaje con derechos (rojo y dorado con casco, azul con estrella, etc.).

## 5. Revisión antes de entregar
Cara ampliada · 12 cuadros alrededor de cada corte · textos que no tapen la cara ni choquen con letreros · blancos quemados · pies que no patinen · palabras bien escritas · volumen · que cada efecto cuente algo (si sobra, se quita).
