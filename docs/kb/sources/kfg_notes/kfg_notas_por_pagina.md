# Notas crudas por página — Khipu Field Guide (KFG)

Descargado el 2026-11-29 con curl y WebFetch. Las páginas de "Notebook" son notebooks Jupyter exportados (de 3 a 5 MB, con plotly embebido), así que WebFetch las truncaba. Se bajaron con curl y se extrajo el texto en local. Las cifras son de KFG y la base varía entre páginas (592, 647, 650, 654, 668, 703 o 711 khipus) según la versión de cada notebook.

## khipu_fieldmarks.html (resumen de fieldmarks)
- Hay tres familias. **Statistical** se lee directamente: nº de cuerdas, grupos, colores, nudos S/Z, recto/verso. **Relational** son las "Ascher sums", relaciones aritméticas entre cuerdas. **Analytical** compara khipus enteros: Benford, Zipf, clustering.
- Cada fieldmark se informa con dos cifras: "Matching" (presente) y "Significant" (umbral). Base: 647 khipus.
- Prevalencias (matching / significant): Pendant-Pendant Sum 427 (66 %) / 158 (24 %). Color Sum 261 (40 %) / 49 (7 %). Indexed Pendant Sum 228 (35 %) / 79 (12 %). Subsidiary Pendant Sum 117 (18 %) / 45 (7 %). Group Sum Bands 87 (13 %). Group Sum Pairs (Urton) 111 (17 %). Decreasing Group 90 (14 %) / 25 (4 %). Pendant-Subsidiary Difference 145 (22 %) / 77 (12 %). Indexed Subsidiary Sum 41 (6 %) / 22 (4 %). Top Cord Sum (Locke) 29 (4 %). Double Top Sum 10 (2 %). Benford match 639 (98 %) / 447 (69 %). Color bands (≥4) 427 (66 %) / 258 (40 %). Top cords 47 (7 %). Recto 325 (50 %). Verso 291 (45 %). Z cords 80 (12 %). S knots 310 (48 %) / 254 (39 %). Z knots 387 (60 %) / 314 (48 %). Deepest branch ≥1: 382 (59 %).
- Regla de significancia estadística: por defecto, estar por encima o por debajo de la media. Si la distribución es sesgada, "muy por encima". Si el rasgo es raro, basta con que esté presente.

## ascher_sums_overview.html
- "~71 % de los khipus KFG exhiben algún tipo de relación de suma Ascher" (464/654). La búsqueda se limita a rangos contiguos para que sea tratable.
- Lateralidad (handedness): una suma diestra tiene los sumandos a la derecha de la cuerda suma y una zurda, a la izquierda. El reparto ronda 55-60 % frente a 40-45 % en todos los tipos.
- Pendant-Subsidiary Difference: KFG la considera casi con seguridad azar ("statistical fluke").
- Sobre las sumas por color: "Color does not appear to play a role in summation patterns, although location does."

## pendant_pendant_sum.html
- Definición: una pendiente cuyo valor es la suma de ≥2 pendientes contiguas, sin importar el grupo ni el color.
- Restricciones de búsqueda: suma ≥ 11. Sumandos contiguos, al menos 3 cuerdas, sin contar los 0 intermedios. Ventana móvil máxima de 250 cuerdas. Coincidencia exacta, sin admitir errores de un dígito ("off-by-one"); esto reduce un 15 % las sumas encontradas.
- Resultados: 8088 sumas, 54 % diestras y 46 % zurdas. Las diestras se concentran a la izquierda del khipu y las zurdas a la derecha. El 50 % de las cuerdas suma se agrupan en "sum groups". El 81 % de los sum groups tiene grupos no nulos a ambos lados. En khipus muy bandeados, los sum groups están flanqueados por grupos de valor 0.
- El blanco abre grupo en el 29 % de los casos, lo que puede indicar un sum group. Las cuerdas suma suelen ir al inicio del grupo.
- Sumas compuestas: el 68 % de los khipus con sumas las tiene, con profundidad media 3.4 y máxima 9. Solo hay un ciclo (KH0434).
- Alrededor del 70 % de las pendientes no nulas de un khipu participan como suma o sumando, con R² = 0.46.
- Sumandos: diestras de 2 a 281 (media 6), zurdas de 2 a 232 (media 7).
- KH0082: sumas en lugares "incorrectos", probablemente por un empalme erróneo. KH0468 se sospechaba que eran dos khipus, pero sus sumas cruzadas indican que es uno solo.
- Color: las sumas grandes son mayoritariamente de esquema seriado (apoya a Clindaniel). El blanco no es marcador gramatical de suma, pero sí de sum groups.

## pendant_pendants_color_sum.html / ascher_color_white.html
- La frecuencia de colores en las cuerdas suma coincide casi exactamente con la de todas las pendientes: el ángulo coseno es de 4.35° a 4.91°. Conclusión de KFG: "color does not play a grammatical role in summation patterns."
- Las cuerdas grandes que actúan como sumas tienden a ser barberpole o jaspeadas (mottled), no sólidas (Clindaniel).
- El blanco tiene una pequeña tendencia a abrir o cerrar grupos cortos, sobre todo en grupos de 6, 7 (1 blanco + 6), 9 y 10 cuerdas ("números mágicos de ayllu"). Rango de valores de las cuerdas blancas: de 0 a 320 535, con media 440.
- En las sumas cruzadas (por color o por índice) "el marcador gramatical es la posición, no el color".

## indexed_pendant_sum.html
- Fórmula de Ascher: P_{2,i} = P_{4,i} + P_{5,i} + P_{6,i} para i = 1..12.
- Filtros: suma ≥ 5. Se descartan múltiplos de 10 si el total es < 100 y múltiplos de 100 si es < 1000. Sin off-by-one. Solo grupos contiguos.
- Significativo: más ocurrencias que la media (7). Resultado: 4686 sumas, 57 % diestras y 43 % zurdas.

## subsidiary_pendant_sum.html
- Una subsidiaria con valor ≥ 5 que suma pendientes contiguas, incluida su propia posición. Si hay varias soluciones se elige la más corta. Se descartan las subsidiarias < 100 que sean múltiplo de 10. Resultado: 873 sumas, 58/42.

## group_group_sum.html (Urton)
- Definición: la suma total de un grupo, subsidiarias incluidas, es igual a la de otro grupo. Ejemplo de Urton: KH0263, donde un grupo suma 102 igual que otro.
- Filtros: suma ≥ 21. No divisible por 10, salvo que sea ≥ 100. Sin top cords.
- Tras quitar los pares de distinta longitud quedan 66 relaciones en 33 khipus. Las sumas van de 100 a 6000 y el grupo derecho está a unas 4-5 posiciones del izquierdo. "Aparece mayormente en khipus bandeados."

## group_sum_bands.html
- Grupo cuya mitad izquierda suma igual que la derecha, con corte en cualquier índice. Se descartan los grupos con suma < 5, los de un solo valor repetido y los lados de una sola cuerda.
- 114 grupos en 64 khipus. El corte cae sobre todo en 0.5, y también en 1/3, 2/5 y 3/5.
- Ratio seriado:bandeado de 2:1 frente al 4:3 base. "No hay un significante evidente, salvo hacer la aritmética."

## ascher_decreasing_group.html
- Ajuste lineal por mínimos cuadrados: pendiente negativa y residuos dentro de tolerancia. Se recortan las pendientes cercanas a 0° y a 90°.
- 67/592 khipus (14 %) tienen al menos uno; 18/592 (3 %) tienen dos o más. Ratio seriado:bandeado 4:1. El blanco predomina como primera cuerda. Sin orden de color asociado. Benford medio de 0.707, es decir, contable. Tienden a estar a la derecha del khipu.

## sum_top_cords.html / top_cords.html
- Locke (1923/1926), KH0405: la top cord es igual a la suma del grupo adyacente, lo que confirmó la base 10. Aquí sí se acepta off-by-one en un dígito (468 en vez de 469 o 569) y la coincidencia aproximada se marca "~Σ".
- 86 top cords suma en 22-29 khipus (3-4 %). El 47 % tiene 6 sumandos, el 15 % tiene 8 y el 70 % se asocia a grupos de 6. Casi todas valen < 1000 (escala waranqa).
- Las top cords aparecen en el 7 % de los khipus. Más del 95 % están en khipus o grupos bandeados (hipótesis de Medrano). La mayoría de khipus con top cords están dañados.
- Heurística KFG de "grupo bandeado": todas las cuerdas del grupo tienen un único color. En caso contrario el grupo es seriado.

## color_bands.html
- Banda: serie de cuerdas consecutivas del mismo color Ascher, sin importar el grupo. Longitud mínima 4.
- Significativo: ≥2 bandas de ≥4 cuerdas. Khipus significativos según la longitud mínima: 2 → 344, 3 → 242, 4 → 191, 5 → 161, 6 → 138.
- Santa Valley: KH0323–KH0328 = UR087–UR092. Son bandas de 6 cuerdas por tributario según Medrano (2018). El primer cordel de cada banda va en recto o verso (binario, posible pachaca o mitad). KFG reproduce los conteos de Medrano con pequeñas discrepancias por adjuntos desconocidos.
- Lectura de KFG: el color de la banda podría corresponder al nombre o la identidad (colores como "nombres").

## ascher_color_count.html
- 651 colores; los 200 primeros cubren el 98 % de las cuerdas. Blanco ≈ 30 %. Los barberpole son < 0.32 %.
- Distribución tipo ley de potencias, pero no zipfiana natural.
- Las bandas de 6 y 10 cuerdas, y sus mitades de 3 y 5, son las más frecuentes; KFG las propone como FIELDMARK. GG (gris verdoso) está casi ausente en grupos bandeados.
- Secuencias seriadas: empiezan o terminan con blanco y tienen longitudes de ayllu (3, 5, 6, o 7 = 1 + 6). Hay 5628 grupos con 2354 secuencias únicas.
- En la exploración por grupos aparece el "twinning", vecinos de color similar, también en grupos seriados.

## figure_eight_knots.html (Khosla y Da Fieno Delucchi, sep. 2026)
- Convención de Locke para las unidades: E = 1, L = 2-9 (nº de vueltas), sin nudo = 0. Las decenas y superiores van con nudos simples S.
- El 12.5 % de las pendientes lleva E (tasa base). Las cuerdas con un "8" solo son el 10 % de todas las cuerdas, repartidas 52/48 entre pendientes y subsidiarias.
- Los E están sobre-representados en los bordes exactos de los rangos de sumandos (prueba binomial). Conclusión: "white cords mark where sums occur, figure-8-knots mark where summand ranges occur", como un paréntesis.

## benford_match.html
- Coseno entre el vector de primeros dígitos del khipu y la distribución de Benford.
- Por encima de ~0.6: contable. Entre 0.4 y 0.6: algo contable. Por debajo de 0.4: posiblemente narrativo. Resultado: 378 (66 %) contables y 79 (14 %) narrativos.
- Todos los khipus de Ascher con relaciones matemáticas tienen Benford > 0.4. Benford frente a fan-out: la codificación en árbol es improbable.

## hierarchical_cluster.html / analytical_overview.html / app07 (duplicados) / app13 (coseno)
- Cada khipu se convierte en un "documento" de tokens (color, nivel, ordinal, valor decimal, tipo de nudo, giro…). Se aplica TF-IDF y similitud coseno con clustering jerárquico (Ward). Los calendarios (KH0242, KH0245, KH0257) se agrupan juntos.
- Duplicados: la regla por valor y color (≥80 % de cuerdas, intersección de valores y de colores) FRACASÓ por la variación entre medidores. Medrano los encontró por número de museo. Por imagen funcionó mejor, con la relación de aspecto como rasgo.
- Lección: "Fieldmarks matter. But only if you use a bunch of them simultaneously". El nº de colores Ascher es "a terrible predictor" de duplicado (UR035 tiene 52 colores y AS070, 30).
- Pares duplicados conocidos: UR035/AS070, UR043/AS030, UR083/AS208, UR126/UR115, UR133/UR036, UR163/AS056, UR176/LL01, UR236/AS181, UR281/AS068, HP041/AS046 y HP035/AS047.
- KH0228: Urton lo leyó en sentido inverso al de Ascher. Muchos khipus están montados al revés.

## app03 Monte Carlo
- Hay tres nulos: uniforme, bootstrap de valores KFG y bootstrap con jitter.
- Con valores aleatorios salen sumas con sumandos más lejanos, un reparto 50/50 entre izquierda y derecha y, con bootstrap, más sumas pero con pocos sumandos (un número grande más uno pequeño).
- El 60/40 y la cercanía de los sumandos distinguen a los khipus reales del azar.

## app05 Rounded (DecaDecimal) khipus
- is_decadecimal(v) = v ≠ 0 y v % 10 == 0. Se calcula la proporción por khipu y su entropía.
- Hipótesis de Medrano: los khipus redondeados serían "top-down", es decir, cuotas o tributos planificados.

## app12 Replicating Puruchuco (Urton y Brezine 2005/2007)
- Jerarquía de tres niveles. Nivel I: UR063 y UR073 (par "matching"; UR073 está roto, con 69 de ~111 cuerdas). Nivel II: UR064, CM009 y UR068. Nivel III: UR066 y UR067.
- Colores de UR063 en series de 4: W, AB, GG, W:KB (a veces MB o W:GG).
- La suma de subunidades por posición de UR063 coincide aproximadamente con UR068 c34-53, alineando por color con cuerdas "nulas" de relleno.
- Hipótesis de Urton y Brezine: las instrucciones estatales serían valores decimales redondos o proporcionales y los registros locales, valores "interdecimales".
- Benford: III 0.60-0.63, II 0.66-0.80, I 0.45-0.49. KFG: "differences large enough to question the hypothesis".

## app14 Toponym search
- Tres nudos en 8 al inicio de los khipus de nivel II y III de Puruchuco son el "toponym" según Urton y Brezine. KFG busca ese patrón en todo el corpus.

## KhipuSigns / KFGExcelSpecification / ReadingKhipu
- Operadores Ascher: ":" mottled (jaspeado), "-" barberpole, "%" striped, "^" tweed, "**" Dauelsberg (solo KH0082 y KH0084, datos "suspect"). "/" separa tramos empalmados con rangos en cm, p.ej. W(0.0-25.0)/MB(25.0-41.0).
- Nudos: S simple, L largo, LL doble largo, B/BL con cinturón, SP espiral, TF con penacho, E figura 8, EE doble 8, U desconocido. Formato: "3S(4.0,Z),300;3S(11.0,Z),30;2L(19.5,Z),2".
- Adjunto: Recto, Verso, Top, U. Al leer un khipu montado al revés hay que invertir recto y verso.
- Color: subjetivo (desvaído). KFG recomienda medir con RGB y balance de blancos.

## DatabaseBuild
- KFG ≠ KDB de Harvard. Del KDB salieron ~490 khipus útiles. ~20 % estaban malformados. 703 khipus en total ("well-formed").
- 15 duplicados en el KDB, eliminados. El 80 % de los khipus tiene cuerdas rotas (20 % de todas las cuerdas). El 25 % tiene el cordel primario roto. Al 28 % le falta el giro del nudo y al 20 %, el ply.
- Non-Lockean: 12 % de las cuerdas, en el 80 % de los khipus. Nudos "nether" (bajo el primer nudo largo), según Hyland 2024: 34 % de los khipus.
- Quave: de 22 khipus, el KDB solo tiene 3 correctos y 16 vacíos o truncados.
- OKR: nombres secuenciales "decoloniales" (Brezine et al. 2024). KFG muestra ambos nombres (ver kfg_catalogo_alias_KH_UR_AS.md).

## Bibliografía (by_article_bibliography.html)
- 618 entradas. Las relevantes están en la sección 6 del documento principal.
