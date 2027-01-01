# Motor de duelos ¿QUIÉN GANA? (31-dic-2026, formato aprobado por Fernando)
1. Ficha nueva en `fichas.py` (personajes, poses, 14 frases con *palabra clave*, rondas, ataques, título, copy).
2. `python3 d_voz.py id` graba; `python3 d_primera.py id` rehace la primera frase y comprueba que no se coma la primera letra; `d_oye.py id` transcribe.
3. `DUELO=id python3 duelo.py hoja` = hoja de revisión (q/id.jpg). `duelo.py hoja 8,9 b` solo esas escenas.
4. `./hace.sh id` = video completo en `sal/id.mp4` (unos 12 min). `cola.sh` los hace todos.
Carpetas de trabajo: /home/claude/duelos y /home/claude/vs (copiar ejemplos/versus allí). Fondos a 1620 px con `prep_d.py`.
Ataques: roca, escudo, lanza, flecha(s), puno, repulsor, haz, fotones, verde, cosmico, descarga, morado, trazos, fuego, agua, onda, pulso, tornado, latigo, garras, veloz, sombra, golpe.

## Órdenes de Fernando del 1-ene-2027
- Letrero de marca = `img/logo_neon.png` (COMICS-STORE + El paraíso del coleccionista), prende a tirones y titila por partes. Seg. 12-18 abajo (600 px) y 32-38 arriba (470 px, para no tapar los nombres).
- Cada video sale con su miniatura (`DUELO=id python3 miniatura.py`, queda en `mini/`): fondo nítido destruido, humo, escombros, luz del color de cada personaje, caras a la misma altura, grieta de energía en vez de línea, VS y textos de metal 3D en Anton, logo de neón pequeño. Todo entre y=240 y y=1680 (zona de Reel).
- Frases de portada en `FR`, colores de luz en `LZ` de miniatura.py.
- `parche.sh id` cambia solo los tramos con letrero de un video ya hecho.

- Miniaturas: no ampliar fotos de baja calidad (Fernando rechazó a thor_clasico y thanos_pie por mal cortados y cara deformada). Usar FOTO en miniatura.py: thor_grito y thanos_comic.
