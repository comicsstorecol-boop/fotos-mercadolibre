# Motor de duelos ¿QUIÉN GANA? (31-dic-2026, formato aprobado por Fernando)
1. Ficha nueva en `fichas.py` (personajes, poses, 14 frases con *palabra clave*, rondas, ataques, título, copy).
2. `python3 d_voz.py id` graba; `python3 d_primera.py id` rehace la primera frase y comprueba que no se coma la primera letra; `d_oye.py id` transcribe.
3. `DUELO=id python3 duelo.py hoja` = hoja de revisión (q/id.jpg). `duelo.py hoja 8,9 b` solo esas escenas.
4. `./hace.sh id` = video completo en `sal/id.mp4` (unos 12 min). `cola.sh` los hace todos.
Carpetas de trabajo: /home/claude/duelos y /home/claude/vs (copiar ejemplos/versus allí). Fondos a 1620 px con `prep_d.py`.
Ataques: roca, escudo, lanza, flecha(s), puno, repulsor, haz, fotones, verde, cosmico, descarga, morado, trazos, fuego, agua, onda, pulso, tornado, latigo, garras, veloz, sombra, golpe.
