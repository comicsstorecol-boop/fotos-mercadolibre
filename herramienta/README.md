# Herramienta de publicación masiva (Camisetas)
1. Claude identifica el estampado de cada foto y arma `lote.json`.
2. `python3 lote.py lote.json salida.xlsx` guarda fotos en `camisetas/`, genera el Excel y avanza `contador.txt`.
3. Commit + push para que las URLs queden públicas.

## Importante: fotos vía Shopify
Mercado Libre NO aceptó URLs de raw.githubusercontent.com (fotos quedaron "verificando" para siempre).
Flujo actual: fotos a GitHub -> Shopify `fileCreate` (originalSource = URL de GitHub, filename `ml-CsXXXX-nombre.jpg`)
-> usar `https://cdn.shopify.com/s/files/1/0721/1728/9233/files/ml-CsXXXX-nombre.jpg` en la columna Fotos.
Cs0001-Cs0005 quedaron quemados en ML; siguiente consecutivo en contador.txt.

## Actualización 2026-10-04
Shopify CDN tampoco funcionó ("La foto no se cargó correctamente"). Solo sirven URLs del Gestor de fotos de ML (http2.mlstatic.com).
Flujo final: Fernando sube fotos al Gestor de fotos y pega las URLs en el mismo orden que las fotos; Claude identifica, arma el Excel con gen.js.
Cs0001-Cs0010 quedaron usados en ML.

## Buzo niño cuello redondo (tipo `buzo-nino-cuello-redondo`)
Mismo consecutivo Bz (contador-buzos.txt). Acumulado propio: `acumulado-buzo-nino-cuello-redondo-desde-BzXXXX.json`, archivos de 200 buzos (lotes de 20).
`pendiente-buzo-nino-cuello-redondo.json` = nombres identificados esperando URLs del Gestor.
- Si llegan fotos/diseños repetidos (mismo estampado idéntico), se quitan siempre sin preguntar (Bz0276 eliminado por repetido).
- Segundo archivo de 200 buzos niño cuello redondo: desde Bz0377, precio 89999 (`acumulado-buzo-nino-cuello-redondo-desde-Bz0377.json`).
- Cuarto archivo de 200 buzos niño cuello redondo: desde Bz0769 (`acumulado-buzo-nino-cuello-redondo-desde-Bz0769.json`). El tercero (desde Bz0572) cerró con 196.
- Lote Bz0769-Bz0787: Santa "Rollin Holidays" (marihuana) dejado por fuera, pendiente de decisión de Fernando. Las URLs pueden llegar en otro orden que las fotos: se emparejan mirando la foto de cada URL.

## Buzo hombre cuello redondo (tipo `buzo-adulto-cuello-redondo`)
Consecutivo Bz (contador-buzos.txt), precio 89999, 6 por talla S-XL. Archivos de 100 buzos acumulando lotes (`acumulado-buzo-adulto-cuello-redondo-desde-BzXXXX.json`).
`pendiente-buzo-adulto-cuello-redondo.json` = nombres identificados esperando URLs. Primer lote (desde Bz0825): Santa "Merry Christmas F*ckers" publicado como Bz0844 "Santa Merry Christmas" (sin la grosería, al final del lote).
- Primer archivo de buzos hombre cuello redondo (desde Bz0825) cerró con 89 buzos (Bz0825-Bz0913) por decisión de Fernando. El siguiente archivo arranca en Bz0914 con acumulado nuevo `acumulado-buzo-adulto-cuello-redondo-desde-Bz0914.json`.

## Camiseta hombre manga corta (tipo `camiseta-adulto`) — archivo desde Cs3099
Nuevo archivo de 160 camisetas en tandas de 20 (`acumulado-adulto-desde-Cs3099.json`).
`pendiente-camiseta-adulto.json` = nombres identificados esperando URLs del Gestor (tanda 1: Cs3099-Cs3118).
- OBLIGATORIO: antes de entregar cada Excel, abrir las URLs en Chrome (cuadrícula con código + nombre) y verificar que cada foto coincide con su nombre. Las URLs pueden venir corridas o repetidas.
- Tanda 2: las URLs venían corridas (Dragon Ball 1984 y Bunbury repetidas; sin URL Los Auténticos Decadentes y Si Vis Pacem). Se rehizo como Cs3119-Cs3136 antes de publicar; esas 2 quedan en pendiente-camiseta-adulto.json.
- Tanda 5: Pablo Escobar Confidential dejado por fuera (pendiente-camiseta-adulto.json, ya con URL), pendiente de decisión de Fernando.
- Archivo camisetas hombre desde Cs3099 cerró con 159 (Cs3099-Cs3257) por decisión de Fernando; Pablo Escobar descartado. Siguiente consecutivo Cs3258.

## Archivo camisetas hombre desde Cs3258
Nuevo archivo de 160 (tandas de 20): acumulado-adulto-desde-Cs3258.json. Verificar siempre fotos en Chrome antes de entregar.
- Archivo camisetas hombre desde Cs3258 cerró con 154 (Cs3258-Cs3411) por decisión de Fernando. Siguiente Cs3412.

## Archivo buzos hombre cuello redondo desde Bz0950
Nuevo archivo de 200 (tandas de 20): acumulado-buzo-adulto-cuello-redondo-desde-Bz0950.json. Tandas generadas: Bz0950-Bz1147 (198/200). Tanda 10: AHS repetido quitado; faltó URL de Optimus Prime Vegeta (en pendiente) y vino URL extra de René Magritte (publicado Bz1147). Tanda 8: Zurg repetido quitado (19 buzos). Tanda 5: URLs 7-8 y 17-18 venían cruzadas, se emparejaron por foto. Verificar fotos en Chrome antes de entregar.
- Archivo buzos hombre cuello redondo desde Bz0950 CERRADO con 198 (Bz0950-Bz1147) por decisión de Fernando; Excel completo generado. Optimus Prime Vegeta queda pendiente sin URL. Siguiente Bz1148.

## Archivo buzos hombre cuello redondo desde Bz1148
Nuevo archivo de 100 (tandas de 20): acumulado-buzo-adulto-cuello-redondo-desde-Bz1148.json. Fernando solo sube el Excel final completo. Verificar fotos en Chrome antes de entregar. Tandas: Bz1148-Bz1244 (97/100); tanda 5: Tonto y Retonto repetido de Bz0997 quitado, Yungblud publicado Bz1226. Excel COMPLETO generado con 97; tanda 4: Bond repetido de Bz0995 quitado, Yungblud sin URL (pendiente), URL extra BTS Chibi publicada Bz1215; tanda 1: René Magritte quitado por repetido (ya es Bz1147); Yakuza Bz1164 trae "Your text here" en el diseño, pendiente decisión.
- Archivo buzos hombre cuello redondo desde Bz1148 CERRADO con 97 (Bz1148-Bz1244) por decisión de Fernando; verificadas las 97 fotos vs nombres en Chrome. Siguiente Bz1245. Optimus Prime Vegeta sigue pendiente sin URL.

## Archivo buzos hombre cuello redondo desde Bz1245
Nuevo archivo de 200 (tandas de 20): acumulado-buzo-adulto-cuello-redondo-desde-Bz1245.json. Fernando solo sube el Excel final completo. Verificar fotos en Chrome y repetidos contra archivos anteriores. Tandas: Bz1245-Bz1443 (199/200); tanda 11: Monster Chef Black Lagoon sin URL (pendiente). Excel COMPLETO generado con 199; tanda 10: Street Legal (Bz1084) y Enfys Nest (Bz1253) repetidos quitados; tanda 9: Mr. Bean repetido de Bz1072 quitado; tanda 8: URLs en otro orden que las fotos, emparejadas por imagen; tanda 6: 13 de 20 eran repetidos de archivos anteriores (comparados por imagen), solo 7 nuevos; tanda 5: Korn repetido de Bz1054 y Kaiosama (URL extra) repetido de Bz1051 quitados, John Legend sin URL (pendiente); tanda 4: Majin Buu repetido de Bz1080 quitado; tanda 1: Astro Boy repetido de Bz1082 quitado.

- Archivo desde Bz1245 cerrado con 199 (Bz1245-Bz1443), Excel completo entregado.

## Archivo buzos hombre cuello redondo desde Bz1444
Nuevo archivo (tandas de 20, se asume 200): acumulado-buzo-adulto-cuello-redondo-desde-Bz1444.json. Tandas: Bz1444-Bz1522 (79); tanda 5: Rocky ya era Bz1508 (sin URL), GTA6 variante con error FANDOMVFKSE quitada; tanda 4: Resident Evil duplicado en la misma tanda quitado; tanda 2: Manson, Four Year Strong, Judas Priest, Sepultura Max repetidos quitados; tanda 1: Janis Joplin (Bz1212), Zayn Malik (Bz1196), Austin Powers (Bz1410) repetidos quitados.
- Archivo desde Bz1444 CERRADO con 79 (Bz1444-Bz1522) por decisión de Fernando. Siguiente Bz1523. Regla: avisar en una línea lo que pueda dar problema en ML pero dejarlo publicado salvo que Fernando diga quitarlo.

## Archivo camisetas hombre desde Cs3412
Archivo nuevo (tandas de 20): acumulado-adulto-desde-Cs3412.json. Tanda 1 Cs3412-Cs3431.
- Tanda 2 (Cs3432-Cs3450): link 13 era el mismo Resident Evil Mansión del link 11, quitado por repetido.

## Buzo dama cuello redondo (nuevo, 2026-11-30)
Archivo de 160 buzos dama cuello redondo (tandas de 20), consecutivo Bz (contador-buzos.txt, arranca Bz1523).
`acumulado-buzo-dama-cuello-redondo-desde-Bz1523.json` = acumulado (archivo de 160). `pendiente-buzo-dama-cuello-redondo.json` = identificados sin URL. Tipo `buzo-dama-cuello-redondo`: guía 14161088, Género Mujer, precio 89999, título "Buzo Cuello Redondo {nombre} Premium Dama {codigo}".
- Tanda 1: Bz1523-Bz1541 (19). Tanjiro Kamado sin URL (pendiente). Siguiente Bz1542.
- Tanda 2: Bz1542-Bz1561 (20). Acumulado 39.
- Tanda 3: Bz1562-Bz1574 (13). URLs 1-8 eran de la tanda 1 (re-subidas); de ellas se usó la de Tanjiro Kamado (Bz1562), las demás repetidas descartadas. 8 diseños nuevos sin URL en pendiente. Acumulado 52.
- Tanda 4: Bz1575-Bz1592 (18). URL 1 era Berserk (repetido), Resident Evil venía 2 veces (una quitada), Vegeta Saiyajin sin URL (pendiente).
- Tanda 5: Bz1593-Bz1610 (18). Beerus repetido de Bz1537 quitado; GTA 6 neón venía en 2 variantes casi idénticas, quedó una.
- Tanda 6: Bz1611-Bz1629 (19). 11 Gorillaz, GTA6 Vice City, 7 ugly sweater navideños. Acumulado 107.
- Archivo buzos dama desde Bz1523 CERRADO con 107 (Bz1523-Bz1629) por decisión de Fernando. Siguiente Bz1630. 9 pendientes sin URL en pendiente-buzo-dama-cuello-redondo.json.

## Camiseta dama (nuevo, 2026-11-30)
Archivo de 160 camisetas dama (tandas de 20), consecutivo Cs compartido (contador.txt, arranca Cs3587). `pendiente-camiseta-dama.json` = tanda 1 identificada (17; Santa Paz y Amor venía repetido, quitado) esperando URLs del Gestor. Tipo `camiseta-dama`: guía 3178853, precio 54999, Género Mujer, 6 por talla, título "Camiseta {nombre} Premium Dama {codigo}".
- Tanda 1: Cs3587-Cs3605 (19). Maná sin URL (pendiente); Santa Paz y Amor venía repetido en las fotos, quedó uno. Acumulado `acumulado-camiseta-dama-desde-Cs3587.json` = 19/160. Siguiente Cs3606.
- Tanda 2: Cs3606-Cs3625 (20). Acumulado 39/160. Merry Christmas Dedo Navideño (dedo del medio) publicado, avisado. Siguiente Cs3626.
- Tanda 3: Cs3626-Cs3644 (19). Pasteles Árbol de Navidad repetido de Cs3613 quitado. Acumulado 58/160. Siguiente Cs3645.
- Tanda 4: Cs3645-Cs3664 (20, todas Grinch). Acumulado 78/160. Siguiente Cs3665.
- Tanda 5: Cs3665-Cs3684 (20). Acumulado 98/160. Siguiente Cs3685.
- Tanda 6: Cs3685-Cs3704 (20, Grinch). Acumulado 118/160. Grinch Malone (dedos del medio) avisado. Siguiente Cs3705.
- Tanda 7: Cs3705-Cs3723 (19). Grinch cara gorro rojo venía 2 veces (foto 13 quitada). Acumulado 137/160. Siguiente Cs3724.
- Tanda 8: Cs3724-Cs3741 (18). URL 1 (Eras Tour Letras) repetida de Cs3723, quitada. Acumulado 155/160. Siguiente Cs3742.
- Archivo camisetas dama desde Cs3587 CERRADO con 155 (Cs3587-Cs3741) por decisión de Fernando; las 155 fotos verificadas vs títulos en Chrome. Maná sigue pendiente sin URL. Siguiente Cs3742.

## Archivo buzos dama cuello redondo desde Bz1630 (2026-12-01)
Archivo de 160 (tandas de 20): acumulado-buzo-dama-cuello-redondo-desde-Bz1630.json. Fernando dijo 'camisetas' pero las fotos eran buzos; confirmó buzo dama. Ojo: el nombre en el título solo admite 20 caracteres.
- Tanda 1: Bz1630-Bz1649 (20). Acumulado 20/160. Siguiente Bz1650.
- Tanda 2: Bz1650-Bz1669 (20). Acumulado 40/160. Grinch Drink Up (dedo del medio) avisado. Siguiente Bz1670.
- Tanda 3: Bz1670-Bz1689 (20). Acumulado 60/160. Siguiente Bz1690.
- Tanda 4: Bz1690-Bz1709 (20). Acumulado 80/160. Siguiente Bz1710.
- Tanda 5: Bz1710-Bz1729 (20). Acumulado 100/160. Siguiente Bz1730.
- Tanda 6: Bz1730-Bz1749 (20). Acumulado 120/160. Siguiente Bz1750.
- Tanda 7: Bz1750-Bz1769 (20). Acumulado 140/160. Siguiente Bz1770.
- Tanda 8: Bz1770-Bz1789 (20). Archivo CERRADO con 160 (Bz1630-Bz1789), Excel final entregado. Siguiente Bz1790.

## Archivo buzos dama cuello redondo desde Bz1790
Archivo nuevo (tandas de 20, se asume 160): acumulado-buzo-dama-cuello-redondo-desde-Bz1790.json.
- Tanda 1: Bz1790-Bz1809 (20). Siguiente Bz1810.
- Tanda 2: Bz1810-Bz1829 (20). Acumulado 40/160. Siguiente Bz1830.
- Tanda 3: Bz1830-Bz1844 (15 de 16 fotos). Árbol tubos Mario repetido de Bz1748 quitado. Rollin Holidays (Santa marihuana) publicado Bz1840 y avisado. Acumulado 55/160. Siguiente Bz1845.
- Fernando juntó el archivo Bz1630-Bz1789 (160) con Bz1790-Bz1844 (55) en un solo final de 215 (Bz1630-Bz1844), verificado en Chrome. Archivo desde Bz1790 CERRADO. Siguiente Bz1845.

## Buzo dama con capota (nuevo, 2026-12-01)
Tipo `buzo-dama-capota`: colores verde y rojo, misma guía que el cuello redondo dama (14161088), Género Mujer, precio 94999, 6 por talla S-XL, título "Buzo Capota {nombre} Premium Dama {codigo}", descripción de hoodie (la de buzo-adulto). Consecutivo Bz (contador-buzos.txt, arranca Bz1845). Archivo de 80 buzos (tandas de 20): acumulado-buzo-dama-capota-desde-Bz1845.json.
- Tanda 1 identificada (20) en pendiente-buzo-dama-capota.json, esperando URLs del Gestor. Grinch Gorro Santa va en verde y en rojo (mismo estampado, distinto color de buzo).
- Tanda 1: Bz1845-Bz1864 (20), fotos verificadas en Chrome. Acumulado 20/80. Siguiente Bz1865.
- Colores: lote.json acepta "color" por buzo (llena "Varía por: Nombre comercial del color"; la plantilla trae Negro). Tanda 1: fotos 1-8 Verde, 9-20 Rojo.
- Tanda 2: Bz1865-Bz1877 (13, todos Rojo). URL 1 era el Grinch gorro Santa rojo (ya Bz1864), quitada. Diseños que ya salieron en verde llevan "Rojo" en el título. Acumulado 33/80. Siguiente Bz1878.
- Archivo buzos capota dama desde Bz1845 CERRADO con 33 (Bz1845-Bz1877) por decisión de Fernando; las 33 fotos verificadas vs títulos y color en Chrome. Excel final: Publicar-buzos-capota-dama-FINAL-Bz1845-Bz1877.xlsx. Siguiente Bz1878.

## Archivo buzos capota dama NEGRO desde Bz1878 (2026-12-01)
Mismo tipo `buzo-dama-capota` (guía 14161088, Mujer, 94999, 6 por talla), color "Negro" en todos. Archivo de 160 (tandas de 20): acumulado-buzo-dama-capota-negro-desde-Bz1878.json. Fernando solo sube el Excel final completo.
- Tanda 1: Bz1878-Bz1897 (20). URL 18 Bon Jovi no venía en fotos (extra), publicado Bz1895. Acumulado 20/160. Siguiente Bz1898.
- Tanda 2: Bz1898-Bz1917 (20). Acumulado 40/160. Siguiente Bz1918.
- Tanda 3: Bz1918-Bz1937 (20). Acumulado 60/160. Siguiente Bz1938.
- Tanda 4: Bz1938-Bz1957 (20). Acumulado 80/160. Siguiente Bz1958.
- Tanda 5: Bz1958-Bz1977 (20). Grinch repetidos de la versión verde/rojo llevan 'Negro' en el título. Acumulado 100/160. Siguiente Bz1978.
- Tanda 6: Bz1978-Bz1995 (18). Bichota rosa (=Bz1889) y Karol G Mañana rosa (=Bz1914) repetidos quitados. Acumulado 118/160. Siguiente Bz1996.
- Tanda 7: Bz1996-Bz2015 (20). Acumulado 138/160. Siguiente Bz2016.
- Tanda 8: Bz2016-Bz2034 (19). Pink Floyd círculo (=Bz1916) repetido quitado. Acumulado 157/160. Siguiente Bz2035.
- Tanda 9: 20 fotos; Bz2035-Bz2037 completaron el archivo. Archivo capota dama negro desde Bz1878 CERRADO con 160 (Bz1878-Bz2037), todas las fotos verificadas en Chrome.

## Archivo buzos capota dama NEGRO desde Bz2038
Archivo nuevo (se asume 160). acumulado-buzo-dama-capota-negro-desde-Bz2038.json.
- Tanda 1: Bz2038-Bz2054 (17, resto de la tanda 9 anterior). Siguiente Bz2055.
- Fernando juntó todo en un solo final de 177 (Bz1878-Bz2054), verificadas las 177 fotos vs títulos en Chrome. Archivo desde Bz2038 eliminado (fusionado). Archivo capota dama negro CERRADO. Siguiente Bz2055.
