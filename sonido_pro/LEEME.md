# sonido_pro — sonidos reales + oídos (31-dic-2026)
- `sonidos/` + `catalogo.json`: 545 sonidos CC0 (uso comercial, sin crédito), cada uno escuchado por el modelo antes de entrar. Fuentes: wyzowl/sfx-kit y Robj1925/free-sfx-library (Kenney, soundkit, Freesound CC0, etc.); licencia y origen de cada uno en el catálogo.
- `mezcla.py`: pone cada sonido en su cuadro (ataque, pico o fin), sin repetir toma, baja todo bajo la voz y masteriza a -14 LUFS sin aplastar. Ejemplo: `mundo3d/audio_calle.py`.
- `oido.py`: `que`, `linea`, `revisa`. `instalar.sh` baja los modelos.
Temas: lluvia, trueno, paso, paso_mojado, paso_nieve, pisada_gigante, explosion, fuego, llamarada, viento, mar, chapuzon, burbuja, vidrio, vidrio_roto, metal, metal_cae, golpe_seco, servo, propulsor, motor_nave, laser, campo_fuerza, puerta_nave, electrico, alarma, latido, rugido, tela, aire, puerta, tecleo, tecla, clic, publico, multitud_ciudad, guerra_lejana, ambiente_miedo, musica_ambiente, braam, sub, subida, barrido, falla, gota, reloj, y las 28 familias `wz_*`. Buscar: `busca('metal')`.

## Reglas
1. Usar grabaciones reales. Los sonidos hechos por código (`efectos.py`) solo si el catálogo no tiene nada parecido y `oido.py que` confirma que suena a lo que debe.
2. Cada sonido tiene una causa visible; unos 5 efectos diseñados por cada 10 s. Los cortes simples no llevan sonido.
3. Capas: ambiente del lugar (bajo) + acciones (exactas) + música. Un momento de casi silencio antes o después del golpe más fuerte.
4. Acciones repetidas (pasos, teclas): varias tomas, volumen que cambia con la distancia.
5. Impactos en el cuadro del contacto; barridos con el pico en la mitad del movimiento; subidas terminan en el golpe.
6. OBLIGATORIO antes de entregar: `oido.py linea` y `oido.py revisa mix.wav cues.json --voz`. Corregir RARO y NO SE OYE que importen. La voz siempre se entiende (transcribirla).
7. El modelo se equivoca en mezclas densas: "RARO" es una alerta para escuchar el sonido suelto (`oido.py que`), no una verdad.

- Explosión: usar `m.explosion(t)`; los archivos sueltos no suenan a explosión (comprobado con oido.py).

- Texto que se escribe: tema `maquina_escribir` (grabaciones MIT de Robert-K/typewriter-keyboard) a db=-10.5 o menos; nunca más de unas 9 por segundo.
