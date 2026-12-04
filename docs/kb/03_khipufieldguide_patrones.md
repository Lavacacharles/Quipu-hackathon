# 03 · Khipu Field Guide (KFG): catálogo de patrones ("fieldmarks") para comparar khipus con el modelo de Huánuco

> Base de conocimiento, Hackatón Global del Quipu 2026. Fecha de minado: 2026-11-29.
> Todas las afirmaciones llevan su cita [K-xx] (sección 6). Las notas crudas por página están en `docs/kb/sources/kfg_notes/`.
> El catálogo de alias KH↔UR/AS/HP está en `docs/kb/sources/kfg_notes/kfg_catalogo_alias_KH_UR_AS.md`.
> Las cifras son de KFG. La base de khipus cambia entre páginas (592–711) según la versión de cada notebook [K-01][K-03][K-28].

---

## 1. Qué es KFG y cuál es su enfoque

- **Autor y alcance.** El sitio es de Ashok Khosla, con colaboración de Manuel Medrano, Karen Thompson y otros. Describe la "base de datos de khipus bien formados más grande del mundo", con 703 khipus dibujados y analizados, unas 60 000 cuerdas y unos 120 000 nudos [K-25][K-28]. KFG **no es una copia** del Harvard KDB ni del OKR. Toma parte de sus datos, que "vetted, cleansed and normalized", y los completa con los databooks de Ascher, los Excel de Clindaniel, Quave, Medrano, Hyland y otros [K-28].
- **Metáfora central.** El khipu como "hoja de cálculo": cada cuerda es una celda y cada grupo, una fila o columna. "Calcula (lo esperado) y comunica (lo inesperado)" [K-25].
- **Método.** KFG define "fieldmarks", rasgos diagnósticos como los de una guía de aves, en tres familias [K-01]:
  1. **Statistical**: se leen directamente (nº de cuerdas, grupos, colores, nudos S/Z, recto/verso, top cords…) [K-02].
  2. **Relational**: relaciones aritméticas entre cuerdas ("Ascher sums") [K-03].
  3. **Analytical**: comparan khipus enteros (Benford, Zipf, clustering) [K-04].
  Cada fieldmark se informa con dos cifras: *Matching* (presente) y *Significant* (supera un umbral). Por defecto, significativo es estar por encima o por debajo de la media. En rasgos sesgados es "muy por encima de la media" y en rasgos raros basta la presencia [K-01][K-02].
- **Tesis general.** Entre el 66 % y el 80 % de los khipus contienen sumas. Alrededor de 5/6 tienen firma contable según Benford y solo 1/6 sería "posiblemente narrativo". KFG cree improbable que la mayoría sean lenguaje natural [K-05][K-26].
- **Herramientas.** Python con clases Khipu/Cord/Knot en pickles, notebooks Jupyter, Plotly, R para NLP y Quarto [K-31]. El "Fieldmark Browser" y el "Ascher Sum Browser" ordenan los khipus por vector de fieldmarks y muestran grafos de sumas ("X-rays"). Son páginas JS interactivas cuyo texto no se pudo extraer [K-45].

---

## 2. Catálogo de patrones

Convenciones del catálogo:
- `P` = lista ordenada de pendientes (nivel 1) por posición. `v(c)` = valor (`total_value`), que puede ser `None`. `g(c)` = grupo. `col(c)` = color Ascher.
- **Señal** = KFG o la literatura esperan que se comparta entre khipus relacionados (estructura o aritmética). **Ruido** = local, idiosincrático o dependiente del medidor. **Contexto** = sirve para filtrar o describir, no para emparejar.
- **Relevancia Huánuco**: ALTA, MEDIA o BAJA, con su mapeo al modelo de 26 pendientes, 4000 unidades domésticas, mitad Estatal y mitad Local, 7 grupos y series de 3 colores.

### 2.A Estructurales

#### K-P01 · Number of Cord Groups (nº de grupos o clusters)
- **Definición.** Número de grupos sobre el cordel primario. KFG lo usa como estimación del tamaño del khipu [K-24].
- **Algoritmo.** `n_groups = P.groupby(okr_group_id).ngroups`. Las top cords suelen llevar su propio grupo, así que conviene excluirlas o contarlas aparte [K-29].
- **Interpretación.** Tamaño o organización. Las agrupaciones por espaciado son la primera "puntuación" a gran escala [K-27].
- **Prevalencia.** Todos los khipus tienen grupos; 67 (10 %) son "significativos" (por encima de la media) [K-01].
- **Huánuco: ALTA.** Los 7 grupos espaciados del modelo se comparan con `n_groups` directamente o con tolerancia ±1–2, porque hay roturas: el 25 % de los primarios están rotos [K-28].
- **Tipo:** señal estructural débil (por sí sola es inespecífica).

#### K-P02 · Mean / modal number of cords per group (cuerdas por grupo)
- **Definición.** Media de cuerdas por grupo. KFG sugiere usar también la **moda**, porque la media suaviza demasiado [K-24].
- **Algoritmo.** `sizes = P.groupby(group).size(); mean(sizes), mode(sizes)`.
- **Interpretación.** Los grupos o bandas de **6** (y de 3, 5, 7 = 1+6, 9 y 10) se asocian a ayllus o tributarios. KFG los llama "números mágicos de ayllu inka" [K-08][K-17]. Los grupos bandeados promedian unas 6 cuerdas [K-27].
- **Prevalencia.** 115–121 khipus (18–19 %) significativos [K-01][K-02].
- **Huánuco: ALTA.** 26 pendientes en 7 grupos dan unos 3.7 por grupo. Hay que comparar el **perfil de tamaños** (vector ordenado de tamaños), no solo la media.
- **Tipo:** señal (el tamaño de grupo es una convención administrativa).

#### K-P03 · Deepest Branch Level (profundidad de subsidiarias)
- **Definición.** Nivel máximo de subsidiarias. 1 significa que hay al menos una subsidiaria [K-01].
- **Algoritmo.** `max(okr_level) - 1`, o la profundidad máxima del árbol por `parent_cord_id`.
- **Prevalencia.** 382 (59 %) tienen al menos un nivel; 255 (39 %) son significativos [K-01].
- **Interpretación.** El análisis Benford frente a fan-out sugiere que "la codificación en árbol" de tipo lingüístico es improbable [K-19].
- **Huánuco: MEDIA.** Las subcategorías del modelo (Estatal/Local con subservicios) podrían ir en subsidiarias. Sirve como filtro de forma.
- **Tipo:** contexto o estructura.

#### K-P04 · Number of Top Cords (presencia de top cords)
- **Definición.** Nº de top cords, incluidas sus subsidiarias [K-15].
- **Prevalencia.** 47 khipus (7 %). Es raro, y su presencia ya es significativa [K-01][K-15].
- **Interpretación.** Más del 95 % se asocian a **grupos bandeados** (hipótesis de Medrano, que KFG confirma) y el 70 % a grupos de 6 cuerdas [K-05][K-14][K-15]. La mayoría de los khipus con top cords están dañados [K-15]. Las top cords hacen de sumas, de dobles sumas o de conteos entre marcadores [K-15].
- **Huánuco: MEDIA.** El modelo no tiene top cord explícita. Una top cord igual a 4000, o a 2000 por mitad, sería una pista fuerte.
- **Tipo:** señal cuando suma (K-P14); contexto cuando no.

#### K-P05 · Banded vs Seriated (bandeado frente a seriado, a nivel de grupo)
- **Definición KFG (heurística).** Un grupo es **bandeado** si todas sus cuerdas tienen *un único color*. Si no, es **seriado** [K-15]. En general, un grupo bandeado reúne cuerdas de color similar y uno seriado, cuerdas de colores distintos en secuencia [K-27].
- **Algoritmo.** `banded(g) = len(set(main_color(c) for c in g)) == 1`. Proporción base en KFG: 4 seriados por cada 3 bandeados (1.33:1) [K-12][K-13].
- **Interpretación.**
  - Bandeado: mayormente censos, con bandas que representan ayllus o tributarios (Hyland, Medrano). Valores bajos, hasta unos 600 [K-05][K-26].
  - Seriado: medias de valor más altas, lo que apunta a contabilidad estatal y no aldeana (Clindaniel) [K-05][K-26]. Brezine estudió los seriados en la jerarquía de Puruchuco [K-27].
  - "Resumen" (summary): las medias más altas y pocas relaciones [K-05].
- **Huánuco: ALTA.** El modelo (series de tres colores que se repiten, W/KB/AB/BL/GG) es claramente **seriado**. Hay que filtrar candidatos con predominio de grupos seriados y ciclos de color.
- **Tipo:** contexto o señal tipológica. La forma "seriado con ciclo" es estructural; los colores concretos no lo son.

#### K-P06 · Recto/Verso ratio (lado de adjunto)
- **Definición.** `recto / total` (o `1 - verso/total`) [K-21].
- **Prevalencia.** 325 khipus (50 %) tienen recto y 291 (45 %) verso [K-01].
- **Interpretación.** Dualidad binaria, posiblemente de mitad (hanan/hurin) [K-27]. En los khipus de Santa, el adjunto R/V del **primer cordel** de cada grupo de 6 divide a los tributarios en dos conjuntos (Medrano y Urton 2018) [K-16][K-21]. En khipus mayormente verso, las cuerdas recto anómalas abren (14 %) o cierran (15 %) grupos [K-21].
- **Huánuco: MEDIA.** Una partición binaria Estatal/Local podría marcarse por adjunto. Solo es posible en la Large edition y si hay dato: el 0.6 % de los khipus no tiene ningún adjunto conocido, pero muchos Ascher anteriores a los años 70 carecen de él [K-27][K-28].
- **Tipo:** señal (binaria, estándar) cuando existe el dato.

#### K-P07 · S/Z knots y Z-cords (direccionalidad)
- **Definición.** % de nudos S frente a Z; nº de cuerdas con ply Z [K-22].
- **Prevalencia.** Nudos S: 310 (48 %). Nudos Z: 387 (60 %). Cuerdas Z: 80 (12 %) [K-01].
- **Interpretación.** Marcado binario equivalente a recto/verso. En khipus "astronómicos" (KH0063, KH0097, KH0118, KH0349) forman bloques espaciales tipo tocapu [K-22]. Urton (1994) estudió la direccionalidad de nudos [K-44].
- **Huánuco: BAJA.** El modelo etnohistórico no informa direccionalidad. Sirve para descartar calendarios.
- **Tipo:** contexto, o señal binaria local.

#### K-P08 · Primer cordel del grupo como marcador ("header cord")
- **Definición.** Atributos especiales del primer (o último) cordel del grupo: blanco, recto en un khipu verso, top cord, figura-8… [K-21][K-27].
- **Interpretación.** "El cordel inicial de un grupo a menudo tiene significado especial, sobre todo si es blanco" (Medrano y Khosla) [K-27]. El blanco abre grupo en el 29 % de los casos [K-06]. Los grupos de 7 se leen como 1 blanco más 6 cuerdas de ayllu [K-08].
- **Algoritmo.** Para cada grupo `g`: `first_is_W = col(g[0])=='W'`, `first_attach != modal_attach`, `first_is_sum`.
- **Huánuco: MEDIA.** Si en un candidato cada uno de los 7 grupos abre con un "título", eso apoya la segmentación en servicios.
- **Tipo:** señal posicional (la *posición* del marcador es estándar; *qué* color concreto se usa puede ser local).

### 2.B Numéricos

#### K-P09 · Mean Cord Value y tipología working / summary
- **Definición.** Media de los valores de todas las cuerdas [K-23].
- **Prevalencia.** 623 (96 %) tienen valores; 24 (4 %) son significativos [K-01].
- **Interpretación.** Los khipus de valores muy grandes (KH0426, KH0159, KH0118, KH0133, KH0134…) son **"executive summary"**: tienen muy pocas sumas y no son khipus de trabajo [K-02][K-05][K-23]. Los khipus "de trabajo" (con nudos desatados) tienen valores bajos (hipótesis de Medrano) [K-02][K-46]. Las distribuciones muestran picos en 10, 20… y en 100, 200… [K-23].
- **Huánuco: ALTA (contexto).** El modelo tiene media 4000/26 ≈ 154 y valores de 60 a 500, propios de un khipu de cuotas o resumen regional y no de un censo de ayllu (que rara vez pasa de unos 600 [K-26]). Hay que filtrar candidatos por rango de magnitud.
- **Tipo:** contexto.

#### K-P10 · DecaDecimal proportion (proporción de valores "redondos")
- **Definición.** Fracción de cuerdas con `v ≠ 0 y v % 10 == 0`. KFG también calcula la entropía de los valores [K-37].
- **Algoritmo.** `dd = mean([(v!=0) and (v%10==0) for v in vals if v is not None])`.
- **Interpretación.** Hipótesis de Medrano: los khipus redondeados serían **planificados "de arriba abajo"**, es decir, esquemas de tributo [K-37]. Urton y Brezine (Puruchuco) proponen que las **instrucciones estatales** tienden a valores decimales redondos o proporcionales y los **registros locales**, a valores "interdecimales" (41, 89, 53) [K-40]. KFG pone en duda esta hipótesis al comparar Benford por niveles: III 0.60–0.63, II 0.66–0.80, I 0.45–0.49 [K-40].
- **Huánuco: ALTA.** Todos los valores del modelo son múltiplos de 10 (400, 150, 200, 120, 60, 500…), así que dd ≈ 1. Es un rasgo central, histórico y explicable: cuotas de mit'a asignadas por el Estado.
- **Tipo:** señal (convención decimal administrativa estándar).

#### K-P11 · Benford Match (firma contable frente a narrativa)
- **Definición.** Similitud coseno entre el vector de frecuencias del primer dígito del khipu y la ley de Benford [K-19].
- **Algoritmo.** `f = counts(first_digit(v) for v>0)` sobre los dígitos 1..9; `cos(f/|f|, B/|B|)` con `B_d = log10(1+1/d)`.
- **Umbrales KFG.** Más de ~0.6: contable. Entre 0.4 y 0.6: algo contable. Menos de 0.4: posible narrativo. Resultado: 378 (66 %) contables y 79 (14 %) narrativos [K-19]. Todos los khipus de Ascher con relaciones matemáticas tienen más de 0.4 [K-19]. Separa "accounting" de "narrative" [K-01].
- **Huánuco: MEDIA (contexto).** Con 26 valores redondos el test es poco potente: el modelo da primeros dígitos 4,4,1,1,2,2,1,6…,5,5. Sirve para descartar candidatos "narrativos", no para emparejar.
- **Tipo:** contexto.

#### K-P12 · Pendant-Pendant Sum (suma de pendientes contiguas)
- **Definición.** Una pendiente cuyo valor es la suma de ≥2 pendientes **contiguas**, con independencia del grupo y del color. Es la relación de Ascher más básica y la más estudiada [K-06].
- **Algoritmo KFG.**
  - Suma ≥ 11. Sumandos contiguos de al menos 3 cuerdas, sin contar los 0 intermedios. Ventana máxima de 250 cuerdas.
  - **Coincidencia exacta**, sin off-by-one; aceptarlo sumaría un 15 % de casos [K-06].
  - Lateralidad: **diestra** si los sumandos están a la derecha de la cuerda suma y **zurda** si están a la izquierda [K-18].
  - Implementación: para cada `i` con `v_i ≥ 11`, buscar `j<k` contiguos a la derecha (o a la izquierda) con `Σ v[j..k] == v_i`, `k-j+1 ≥ 2–3` y los 0 saltados.
- **Prevalencia.** 427 khipus (66 %) la tienen y 158 (24 %) son significativos. 8088 sumas en total, 54 % diestras y 46 % zurdas [K-01][K-03][K-06].
- **Patrones asociados.**
  - Las diestras se concentran a la izquierda del khipu y las zurdas a la derecha. El 50 % de las cuerdas suma se agrupan en "sum groups" [K-06].
  - El 68 % tiene sumas compuestas, con profundidad media 3.4 y máxima 9 [K-06].
  - Alrededor del 70 % de las pendientes no nulas participan [K-06].
- **Interpretación.** Estructura contable de hoja de cálculo. El 60/40 podría reflejar un sistema dual tipo debe/haber [K-05]. Los nulos Monte Carlo (uniforme, bootstrap y jitter) dan lateralidad 50/50, sumandos más lejanos y sumas de "número grande más pequeño", lo que **distingue lo real del azar** [K-35].
- **Huánuco: ALTA.** Es la manera de detectar **totales y subtotales** (2000 Estatal, 2000 Local, 4000 total) codificados como cuerdas suma. Se puede comprobar si un candidato tiene cuerdas iguales a la suma de bloques contiguos.
- **Tipo:** señal (la aritmética es estándar inka).

#### K-P13 · Group Sum Pairs (Urton): grupo = grupo
- **Definición.** La suma total de un grupo, subsidiarias incluidas, es igual a la de otro grupo del khipu [K-11].
- **Algoritmo KFG.** `S_g = Σ v` del grupo con subsidiarias y sin top cords. Se buscan pares `S_a == S_b` con `S ≥ 21`, descartando múltiplos de 10 salvo que `S ≥ 100`. En el análisis refinado se eliminan los pares de distinta longitud, que probablemente son sumas compuestas [K-11].
- **Prevalencia.** 111 khipus (17 %) según la tabla resumen. Ya filtrado: 66 relaciones en 33 khipus, con sumas de 100 a 6000 y el grupo derecho a unas 4–5 posiciones del izquierdo [K-01][K-11]. "Aparece mayormente en khipus bandeados" [K-11].
- **Interpretación.** Urton la describe en los censos KH0293, KH0259, KH0260, KH0264, KH0263 y KH0262, atados como un solo khipu; en KH0263 un grupo suma 102, igual que otro [K-11].
- **Huánuco: ALTA.** La mitad Estatal (2000) es igual a la mitad Local (2000), y los pares de valores repetidos (400/400, 150/150, 200/200, 500/500) se comparan con grupos o bloques de suma igual.
- **Tipo:** señal.

#### K-P14 · Group Sum Bands (mitad izquierda = mitad derecha)
- **Definición.** Grupos en los que existe un índice de corte tal que la suma de la izquierda es igual a la de la derecha, con coincidencia "loose", off-by-one permitido [K-01][K-12].
- **Algoritmo.** Para `g` con `Σ ≥ 5`, buscar `k` tal que `Σ v[0..k] == Σ v[k+1..]`. Se descartan los grupos de un solo valor repetido y los lados de una sola cuerda [K-12].
- **Prevalencia.** 87 khipus (13–14 %). 114 grupos en 64 khipus en el análisis detallado. El corte cae sobre todo en 0.5, también en 1/3 y 2/3, y menos en 2/5 y 3/5 [K-01][K-12]. Ratio seriado:bandeado de 2:1 frente al 1.33:1 base [K-12]. Ascher lo describe en KH0079, donde cada mitad es igual a la mitad de una top cord [K-12].
- **Interpretación.** "Una forma conveniente de pre-organizar algo." No tiene un significante visible: "solo haciendo la aritmética" [K-12].
- **Huánuco: ALTA.** Es exactamente la partición **2000 Estatal | 2000 Local**. Se puede generalizar a **nivel khipu**: buscar un corte `k` de las pendientes ordenadas con `Σizq ≈ Σder` y comparar también las proporciones de los subbloques.
- **Tipo:** señal.

#### K-P15 · Sum Top Cords (Locke) y Double Sum Top Cords
- **Definición.** La top cord es igual a la suma de todas las cuerdas de un grupo adyacente; en la variante doble, es el doble de esa suma [K-14].
- **Algoritmo.** Comparar `v(top)` con `Σ v(grupo_izq)` y con `Σ v(grupo_der)`. Aquí KFG **sí acepta un error de un dígito** en cualquier posición (468 por 469 o 569) y lo marca "~Σ" [K-14][K-27].
- **Prevalencia.** 29 khipus (4 %); 86 top cords suma en 22 khipus. El 47 % tiene 6 sumandos y el 15 %, 8. Casi todas valen < 1000 ("escala waranqa"). Dobles: 10 khipus (2 %), todos con top sums normales [K-01][K-14].
- **Interpretación.** Locke (1912/1923, KH0405) descubrió con ellas la base 10 y el cero (ausencia de nudo) [K-14][K-25].
- **Huánuco: MEDIA.** Si un candidato tiene una cuerda con valor 4000, 2000 o el total de un bloque, es un checksum explícito.
- **Tipo:** señal (rara pero inequívoca).

#### K-P16 · Indexed Pendant Sum (suma por índice entre grupos)
- **Definición.** Una pendiente es igual a la suma de las cuerdas con el **mismo índice dentro de su grupo** en grupos contiguos. Fórmula de Ascher: `P_{2,i} = P_{4,i} + P_{5,i} + P_{6,i}` para `i = 1..12` [K-09].
- **Algoritmo.**
  - Indexar las pendientes como `(grupo, posición_en_grupo)` y probar combinaciones contiguas de grupos.
  - Filtros: suma ≥ 5; descartar múltiplos de 10 si el total es < 100 y múltiplos de 100 si es < 1000; sin off-by-one [K-09].
  - Significativo: más ocurrencias que la media (7) [K-09].
- **Prevalencia.** 228 khipus (35 %) y 79 (12 %) significativos; 4686 sumas, 57/43 [K-01][K-09]. Sin KH0082, las diestras quedan a 1–40 cuerdas y las zurdas a 1–2 [K-09].
- **Interpretación.** Tabla de doble entrada: los grupos son categorías y el índice, la subcategoría. La jerarquía de Puruchuco se construye así [K-18][K-40].
- **Huánuco: ALTA.** Si las 7 secciones repiten la misma serie de colores o servicios, la suma por índice entre secciones daría los **totales por tipo de servicio** de una tabla servicio × sección.
- **Tipo:** señal.

#### K-P17 · Colored Pendant Sum (suma de pendientes del mismo color)
- **Definición.** Una pendiente es igual a la suma de pendientes **del mismo color** que son contiguas en la subsecuencia de ese color, ignorando los límites de grupo [K-03][K-07].
- **Prevalencia.** 261 khipus (40 %) y 49 (7 %) significativos; 3023 sumas [K-01][K-03]. R² = 0.70 con las pendant-pendant sums [K-03].
- **Interpretación.** KFG: "Color does not appear to play a role in summation patterns, although location does" [K-03]. En las sumas cruzadas, "el marcador gramatical es la posición, no el color" [K-08].
- **Huánuco: MEDIA.** El color funciona como **índice local** de categoría dentro de un khipu: sirve si un candidato agrega por color, pero sin exigir que el color sea el mismo que en Huánuco.
- **Tipo:** señal intra-khipu (la relación color→categoría es local).

#### K-P18 · Subsidiary Pendant Sum
- **Definición.** Una subsidiaria con valor ≥ 5 es igual a la suma de pendientes contiguas que incluyen su propia posición, hacia la izquierda o la derecha [K-10].
- **Algoritmo.** Si hay varias soluciones se elige la más corta. Se descartan las subsidiarias < 100 que sean múltiplo de 10. Coincidencia exacta [K-10].
- **Prevalencia.** 117 khipus (18 %) y 45 (7 %) significativos; 873 sumas, 58/42 [K-01][K-10].
- **Huánuco: MEDIA.** Los subtotales de categorías podrían ir en subsidiarias.
- **Tipo:** señal.

#### K-P19 · Indexed Subsidiary Sum
- **Definición.** Una subsidiaria es igual a la suma de subsidiarias con el mismo **índice de color** en grupos contiguos [K-03].
- **Prevalencia.** 41 khipus (6 %) y 22 (4 %) significativos. Es escasa y su estudio quedó aplazado; KH0049 es el "poster child" [K-01][K-03].
- **Huánuco: BAJA.**
- **Tipo:** señal rara.

#### K-P20 · Decreasing Group Cord Values (grupos decrecientes)
- **Definición.** Grupos cuyos valores decrecen de izquierda a derecha [K-13].
- **Algoritmo KFG.** Ajuste lineal por mínimos cuadrados: pendiente < 0 y residuos dentro de tolerancia, recortando las pendientes cercanas a 0° y a 90°. El método alternativo, "mayoría ordenada", da demasiada cobertura (unos 60 % de positivos) [K-13].
- **Prevalencia.** 67/592 (14 %) tienen al menos uno y 18/592 (3 %) dos o más. Ratio seriado:bandeado de 4:1. El blanco predomina como primera cuerda. Benford medio de 0.707, es decir, contable. Tienden a la derecha del khipu: un "preámbulo" a la izquierda y grupos repetidos a la derecha [K-13].
- **Huánuco: MEDIA.** El modelo repite pares (400, 400, 150, 150…). Su ordenación por bloque es una huella comparable si se calcula por bloque.
- **Tipo:** señal débil. KFG no halla orden de color asociado: "for every significant relationship there is an opposite" [K-13].

#### K-P21 · Pendant-Subsidiary Difference
- **Definición.** `v(pendiente) - v(su subsidiaria) == v(vecino)` [K-03].
- **Prevalencia.** 145 khipus (22 %) y 77 (12 %) significativos [K-01].
- **Interpretación.** KFG: "statistical fluke, masquerading as a relationship" [K-03].
- **Huánuco: BAJA.**
- **Tipo:** ruido (ejemplo de correlación espuria que conviene evitar).

### 2.C Cromáticos

#### K-P22 · Number of Color Bands (bandas de color ≥4)
- **Definición.** Una banda es una serie de cuerdas **consecutivas** del mismo color Ascher, sin importar el grupo. KFG cuenta las de longitud ≥4 [K-16].
- **Algoritmo.** `runs = split(P, where col[i]!=col[i-1]); bands = [r for r in runs if len(r)>=4]`. Significativo: ≥2 bandas de ≥4. Khipus significativos según el mínimo: 2 → 344, 3 → 242, 4 → 191, 5 → 161, 6 → 138 [K-16].
- **Prevalencia.** 427 (66 %) la tienen y 258 (40 %) son significativos [K-01][K-16].
- **Interpretación.** Bandas de 6 en los khipus de Santa (KH0323–KH0328 = UR087–UR092): cada banda es un tributario (Medrano 2018). KFG propone que el color podría representar "nombres" o categorías y sugiere buscar khipus cuyo nº de bandas coincida con el tamaño de una categoría conocida, n(S) [K-16].
- **Huánuco: MEDIA.** El modelo es seriado, no bandeado. Un número alto de bandas largas **resta** compatibilidad. Sirve sobre todo como filtro negativo.
- **Tipo:** contexto o tipología. La *longitud* de las bandas (6, 10, 3, 5) es señal; el *color* de la banda es local.

#### K-P23 · Seriated color sequences / ciclos de color (series repetidas)
- **Definición.** La secuencia de colores dentro de cada grupo (A, B, C…). KFG cuenta las secuencias más frecuentes y las transiciones de Markov entre colores vecinos [K-17].
- **Hallazgos.** Hay 5628 grupos con 2354 secuencias únicas. Las secuencias seriadas más comunes empiezan o terminan con blanco, o tienen variantes de marrón. Su longitud suele ser de ayllu (3, 5, 6) o de "blanco más ayllu" (7) [K-17]. Hay "twinning", vecinos similares, incluso en grupos seriados [K-17].
- **Caso clave, Puruchuco UR063 (KH0300).** Seis subunidades con ciclos de 4 colores que se repiten: **W, AB, GG, W:KB** (a veces MB o W:GG) [K-40].
- **Algoritmo sugerido (derivado).** Detectar el período `p` de la secuencia de colores dentro de los bloques (autocorrelación de igualdad de color con desfase `p`) y medir la estabilidad del ciclo entre grupos. Las etiquetas pueden ser abstractas: recodificar los colores por orden de aparición para que sean invariantes a la identidad absoluta.
- **Huánuco: ALTA.** El modelo usa "series de tres colores" con W, KB, AB, BL y GG. Puruchuco usa W, AB, GG y W:KB, una paleta muy próxima, en ciclos de 4. La forma "ciclo repetido por grupo" es la huella cromática que hay que comparar, **no** la coincidencia literal de colores (la regla del experto: colores locales).
- **Tipo:** señal (la estructura del ciclo). Ruido o local (qué color concreto ocupa cada lugar).

#### K-P24 · Number of Ascher Colors (diversidad de colores)
- **Definición.** Nº de "Ascher Color Operators" únicos en un khipu [K-02][K-17].
- **Prevalencia.** 647 (99 %) tienen color; 202 (31 %) son significativos [K-01].
- **Hallazgos.** 651 colores; los 200 primeros cubren el 98 % de las cuerdas. Blanco ≈ 30 % (alrededor de 1/3 de las pendientes). Barberpoles < 0.32 %. La distribución es tipo ley de potencias pero **no** zipfiana natural y carece de hapax [K-02][K-05][K-17].
- **Advertencia.** El nº de colores es "a terrible predictor" de duplicados: UR035 tiene 52 colores y AS070, 30, siendo el mismo khipu [K-39].
- **Huánuco: BAJA.**
- **Tipo:** ruido para emparejar (depende del medidor); contexto descriptivo.

#### K-P25 · White cords (blanco como marcador)
- **Hallazgos.** El blanco es el color más frecuente en las cuerdas suma (< 30 %), pero la distribución de colores en las sumas coincide con la general (ángulo de 4.35° a 4.91°), así que **no es un marcador gramatical de suma** y se refuta la hipótesis de Clindaniel de que "blanco = suma" [K-07][K-08]. Sí marca *sum groups*, el inicio o fin de grupos cortos, y los grupos de 6, 7, 9 y 10 [K-06][K-08]. La relación "claro = oscuro + jaspeado" (Clindaniel, Inkawasi) aparece en solo 3 de 187 tríos A = B + C [K-36].
- **Huánuco: MEDIA.** El W del modelo puede ser cabecera o total de serie. Hay que comprobarlo por posición, no por identidad.
- **Tipo:** señal posicional; la función aritmética del color es ruido.

#### K-P26 · GG (gris verdoso) casi ausente en bandas
- **Hallazgo.** GG, el 15.º color en frecuencia, aparece casi solo en grupos seriados: hay **una** sola pareja de GG vecinos en todo el KDB. KFG lo propone como posible fieldmark [K-17].
- **Huánuco: MEDIA.** GG está en la paleta del modelo y en Puruchuco UR063, siempre seriado. Es coherente con la lectura "seriado = administración de categorías".
- **Tipo:** señal tipológica débil.

#### K-P27 · Cuerdas no sólidas y valores
- **Hallazgos.** Las sumas de valor grande tienden a ser barberpole o jaspeadas, no sólidas (Clindaniel) [K-07]. En la jerarquía de valores, las cuerdas no sólidas tienden a valores más bajos que las sólidas; los grupos seriados, a valores más altos que los bandeados; y los grupos con sumas Ascher, a valores más altos que los seriados [K-47].
- **Huánuco: BAJA–MEDIA.** El W:KB del modelo (si existe en el corpus) es una cuerda mixta.
- **Tipo:** contexto.

### 2.D Relacionales: marcadores y gramática entre cuerdas

#### K-P28 · Figure-8 knots como marcadores de rango de sumandos
- **Definición.** El nudo en 8 (E) vale 1 en la posición de las unidades (Locke), pero además se sitúa en los **bordes exactos** de los rangos de sumandos [K-18].
- **Algoritmo KFG.** Tasa base `p_e` = 12.5 % de las pendientes con E (711 khipus, 45 200 posiciones). Para cada suma detectada, comprobar si hay E en el borde izquierdo o derecho del rango de sumandos. Prueba binomial `n·p_e` frente a lo observado. Las tasas de "algún indicador" son de ~40–50 % frente al 23 % esperado [K-18].
- **Interpretación.** "white cords mark where sums occur, figure-8-knots mark where summand ranges occur", como un paréntesis [K-18]. Urton y Brezine proponen además que tres 8 iniciales serían el **topónimo** "Puruchuco" [K-42].
- **Huánuco: MEDIA.** Requiere los nudos de la Large edition. Ayuda a segmentar bloques sin depender del espaciado.
- **Tipo:** señal (convención estándar de nudos).

#### K-P29 · Handedness (lateralidad 60/40) como sello de autenticidad
- **Definición.** Proporción de sumas diestras frente a zurdas; posición media de cada tipo en el khipu [K-06][K-09][K-10].
- **Hallazgo.** El reparto 54–58 / 42–46 es constante en las cuatro familias de sumas ("astonishing"). Las diestras van a la izquierda y las zurdas, a la derecha. Una lateralidad extrema indica khipus mal empalmados (KH0082) [K-05][K-06][K-35].
- **Huánuco: MEDIA.** Sirve como control de calidad de los candidatos y como test de permutación natural: el azar da 50/50 [K-35].
- **Tipo:** señal (o diagnóstico de calidad).

#### K-P30 · Sum groups flanqueados por grupos de cero
- **Hallazgo.** En khipus bandeados, los sum groups están rodeados de grupos de valor 0, cuerdas sin nudos [K-05][K-06].
- **Huánuco: BAJA–MEDIA.** Hay que distinguir el 0 (sin nudos) del dato ausente (null) al segmentar.
- **Tipo:** señal estructural.

### 2.E Inter-khipu: similitud, pares y jerarquías

#### K-P31 · Similitud textual TF-IDF + coseno + clustering jerárquico ("Similarity Index")
- **Definición.** Cada khipu se "auto-describe" como texto con tokens del tipo `W cord_start 1_cord_level 3_cord_ordinal 734_decimal_value single_knot U_knot_twist…`. Se construye TF-IDF, se aplica similitud coseno y clustering jerárquico (Ward) [K-20].
- **Resultados.** Agrupa los calendarios (KH0242, KH0245, KH0257) [K-04][K-20]. En la búsqueda de duplicados, el "Similarity Index" fue "el mejor predictor de cercanía", porque usa muchas dimensiones a la vez: nudos, posiciones, longitudes y cuerdas por cluster [K-39].
- **Lección de KFG.** "Fieldmarks matter. But only if you use a bunch of them simultaneously (in parallel, not series)!" [K-39].
- **Huánuco: MEDIA.** Se puede construir un "documento" del modelo (posiciones, valores y colores abstractos) y medir coseno contra el corpus. Conviene ponderar más la estructura y la aritmética que los colores literales.
- **Tipo:** herramienta inter-khipu.

#### K-P32 · Duplicados y re-mediciones (mismo khipu medido dos veces)
- **Hallazgos.**
  - Medrano encontró 15 duplicados en el KDB por número de museo, no por algoritmo [K-28][K-39].
  - El enfoque algorítmico de KFG (≥80 % de cuerdas, intersección de valores, intersección de colores) **fracasó** porque "two khipu measurers produce such different results" [K-39]. La similitud por **imagen** (RasterFairy, sobre todo la relación de aspecto) funcionó mejor [K-04].
  - Pares conocidos: UR035/AS070 (= KH0083), UR043/AS030, UR083/AS208, UR126/UR115, UR133/UR036, UR163/AS056, UR176/LL01 (= KH0001), UR236/AS181, UR281/AS068, HP041/AS046 y HP035/AS047 [K-39][K-43].
  - KH0228: Urton lo leyó en sentido inverso al de Ascher [K-04].
- **Huánuco: ALTA (metodológica).** Si dos mediciones del mismo khipu no se reconocen por valor y color, la similitud con un modelo etnohistórico debe ser **tolerante**: admitir la lectura invertida, off-by-one, cuerdas rotas o ausentes y colores aproximados.
- **Tipo:** contexto o advertencia.

#### K-P33 · Khipus "matching" y jerarquías de agregación (Puruchuco)
- **Hallazgos (Urton y Brezine 2005/2007, replicado por KFG).**
  - Nivel I: UR063 (KH0300) y UR073 (KH0310), un par "matching" por patrón de color y valores; UR073 está roto, con 69 de ~111 cuerdas.
  - Nivel II: UR064 (KH0301), CM009 y UR068 (KH0305). Nivel III: UR066 (KH0303) y UR067 (KH0304) [K-40][K-43].
  - La suma **por posición** de las 6 subunidades de UR063 coincide aproximadamente con UR068 c34–53, alineando por color con cuerdas "nulas" de relleno [K-40].
  - Los khipus de nivel alto tienen pocas sumas internas [K-40].
  - UR065 (KH0302) tiene solo 6 cuerdas [K-43].
- **Algoritmo derivado.** Para el par (A, B): alinear las subunidades de A (bloques de igual longitud y ciclo de color) y probar `Σ_bloques A[:, i] ≈ B[i]` con tolerancia.
- **Huánuco: ALTA.** El modelo de Huánuco es un khipu regional de agregados (servicios a nivel de la visita). Los candidatos naturales son de **nivel II o III**: pocos internos, valores redondos, seriados. También podría existir un khipu "hermano" de detalle.
- **Tipo:** señal (la relación entre khipus se demuestra por aritmética, no por color).

#### K-P34 · Empalme de fragmentos y búsqueda de "hermanos"
- **Hallazgos.** UR231 (KH0468) está en dos piezas en Berlín. Al empalmarlas, aparecen sumas que cruzan el corte, lo que indica que es un único khipu. Las búsquedas de hermanos por **color exacto** son "muy poco fiables". KFG filtra por rasgos estructurales: bandeado, solo verso, nudos Z y primario jaspeado de 3 colores [K-38][K-06].
- **Huánuco: MEDIA.** Es posible que el análogo de Huánuco esté fragmentado. Las sumas que cruzan fragmentos son la prueba.
- **Tipo:** señal.

#### K-P35 · Numerical connection between two khipus (Thompson)
- **Hallazgo.** Karen Thompson (2018/2024) muestra que AS070 "re-enuncia" AS069. Las sumas indexadas y por color funcionan como jerarquía [K-18][K-44]. Ojo: AS069 = KH0082 (Dauelsberg, desaparecido, "suspect") [K-27][K-43].
- **Huánuco: MEDIA.** Es el precedente de una relación numérica demostrable entre khipus distintos.
- **Tipo:** señal.

#### K-P36 · Zipf y "ubiquity/uniquity"
- **Hallazgo.** Ni los colores ni los valores ni la estructura siguen distribuciones de lenguaje natural. Los valores cumplen el patrón hapax; los colores no [K-04][K-05].
- **Huánuco: BAJA.**
- **Tipo:** contexto.

---

## 3. Convenciones de nudos y números, y calidad de datos

### 3.1 Convención decimal posicional (Locke)
- Lectura de abajo arriba: unidades en el extremo, luego decenas y centenas hacia el primario. Las posiciones están separadas por distancia al cordel primario [K-25][K-26].
- **Unidades**: figura-8 (E) = 1; nudo largo (L) = 2–9, según el nº de vueltas; ausencia de nudo = 0 [K-18][K-27].
- **Decenas y superiores**: grupos de nudos simples (S), con nº de nudos igual al dígito [K-27].
- Ejemplo: 3 simples, 5 simples y 4 vueltas largas se leen 354 [K-26]. Locke descubrió la base 10 y el cero con las top cords [K-25].
- **Tipos KFG**: S simple, L largo, LL doble largo (Dauelsberg), B/BL con cinturón (KH0083), SP espiral (valor como L), TF con penacho, E figura-8, EE doble 8, U desconocido [K-27][K-29].
- Cada nudo tiene giro (S, Z o U) y, en registros recientes, eje del nudo largo (AXD/AXU) [K-27][K-30].
- **Formato de nudos KFG**: `3S(4.0,Z),300;3S(11.0,Z),30;2L(19.5,Z),2` (tipo, posición en cm, giro, valor) [K-29].
- **Cordel "Lockeano"** (tipología normal): sin nudos (valor 0), solo simples, un solo largo, o simples con un largo al final. Las cuerdas **no lockeanas** son el 12 %, presentes en el 80 % de los khipus [K-28].
- **Nudos "nether"** (por debajo del primer largo, Hyland 2024): 2–3 % de las cuerdas, en el 34 % de los khipus [K-28]. Afectan al valor reconstruido: `total_value` puede no ser fiable en esas cuerdas.
- **Base 5** en khipus wari antiguos, no inka [K-25].

### 3.2 Off-by-one y aritmética
- Los khipukamayuq "eran frecuentemente off-by-one en sus sumas" [K-18]. Las top sums de Locke fallan a menudo en un dígito, en cualquier posición: unidades, decenas o centenas [K-14].
- Política de KFG: aceptar off-by-one en las top sums y en los group sum bands, y **exigir coincidencia exacta** en pendant-pendant, indexed y subsidiary, a costa de un 8–15 % de recall [K-06][K-10][K-12][K-14].
- **Implementación recomendada**: dos niveles, `exact` y `~` (un dígito decimal ±1), informando ambos.

### 3.3 Calidad de datos (OKR, KDB y KFG)
- **El KDB de Harvard**: unos 490 khipus utilizables. Alrededor del 20 % estaban malformados: khipus sin cuerdas o sin nudos, y cuerdas que pertenecen a otro khipu. KFG reconstruyó unos 80 con los Excel de Clindaniel y 19 a mano [K-28]. De los 22 khipus de Quave, el KDB solo tenía 3 correctos y 16 vacíos o truncados [K-28].
- **Incompletitud (668 khipus)** [K-28]:

  | Rasgo | Cuerdas afectadas | Khipus afectados |
  |---|---|---|
  | Cuerdas rotas | 20 % | 80 % |
  | Cuerdas no lockeanas | 12 % | 80 % |
  | Nether knots | 3 % | 34 % |
  | Sin giro de nudo conocido | — | 28 % |
  | Primario roto | — | 25 % |
  | Sin ply conocido | — | 20 % |
  | Duplicados eliminados | — | 15 (2.3 %) |
  | Sin nudos | — | 2.1 % |
  | Sin adjunto conocido | — | 0.6 % |
  | Sin color | — | 0.5 % |

- **Dirección de lectura**: muchos khipus están montados al revés en los museos. Hay que leer desde el extremo correcto (el kayte o el extremo doblado marcan el inicio) e invertir recto y verso [K-26][K-30]. KH0228 tiene dos lecturas en sentidos opuestos [K-04]. **Para Huánuco hay que probar siempre ambos sentidos.**
- **Datos sospechosos**: KH0082 (AS069, 8 m, Dauelsberg, desaparecido) y KH0084 son entradas "suspect". KH0082 tiene la lateralidad de sus sumas invertida, posiblemente por un empalme erróneo [K-06][K-27][K-43].
- **Color subjetivo**: los colores se desvanecen y "el beige de uno es el marrón claro de otro". KFG recomienda medir con RGB y balance de blancos [K-27][K-30]. Por eso, la coincidencia exacta de colores entre medidores no es fiable [K-38][K-39].
- **Empty ≠ zero**: en KFG, valor 0 = sin nudos (lockeano), una lectura válida [K-28]. Una cuerda rota o desconocida debe tratarse como ausente: 20 % de las cuerdas rotas [K-28]. KFG salta los 0 al exigir contigüidad de sumandos [K-06]. En nuestro dataset, `total_value` nulo debe ser NaN, nunca 0.
- **Nudos desatados** ("nudo desanudado") anotados en el KDB indican khipus "de trabajo" [K-46].
- **Nombres**: el OKR usa nombres secuenciales "decoloniales" (Brezine, Clindaniel, Ghezzi, Hyland y Medrano 2024). KFG muestra ambos [K-28][K-44]. Los prefijos de investigador son UR (Urton/Brezine), AS (Ascher), HP (Pereyra), MM (Medrano), LL (Locke), CM (Mackey), KT (Thompson)… [K-28][K-43]. Equivalencias clave:
  - Puruchuco: UR063 = KH0300, UR064 = KH0301, UR065 = KH0302, UR066 = KH0303, UR067 = KH0304, UR068 = KH0305, UR073 = KH0310, más CM009.
  - Santa: UR087–UR092 = KH0323–KH0328.
  - Inkawasi: UR255–UR264 = KH0491–KH0500, entre otros [K-43].
  - La tabla completa está en `sources/kfg_notes/kfg_catalogo_alias_KH_UR_AS.md`.

### 3.4 Notación de colores Ascher/Brezine
- Se usan unos 65 códigos de la tabla de Brezine, organizados por tono e intensidad [K-29][K-33]. Los del modelo de Huánuco: **W** = White, **KB** = Dark Brown, **AB** = Light Brown, **BL** = Pale Blue, **GG** = Grayish Green [K-33]. Otros frecuentes: MB (Moderate Brown), YB (Light Yellowish Brown), B (Moderate Yellowish Brown), LK (Black) [K-33].
- **Operadores** [K-27][K-29]:
  - `:` **jaspeado (mottled)**, hilado de varios colores. Ejemplo: `W:KB`. Ojo: no es barberpole.
  - `-` **barberpole**, dos componentes de distinto color torcidos juntos. Ejemplo: `W-KB`.
  - `%` rayado longitudinal (striped).
  - `^` tweed (KH0631).
  - `**` cuerda "Dauelsberg" (solo KH0082 y KH0084).
  - `/` **tramos empalmados** con rango en cm: `W(0.0-25.0)/MB(25.0-41.0)`.
- **Recomendación**: normalizar el color a `main_color` (KFG usa `main_color()` para las bandas) [K-16]. Guardar aparte los flags `is_mottled`, `is_barberpole` y `n_components`.

---

## 4. Conclusiones de KFG: qué es estándar y qué es local

| Dimensión | Lo que dice KFG o la literatura citada | Implicación para el modelo de Huánuco |
|---|---|---|
| **Números y nudos** | La base 10 posicional es la única decipherment "indiscutida" (Locke). La convención E = 1, L = 2–9 y S para las decenas es general [K-25][K-26][K-27]. | **Estándar.** Los valores son comparables entre regiones. |
| **Sumas y aritmética** | Entre el 66 y el 80 % de los khipus las tienen. Cuatro familias con el mismo 60/40. Compuestas hasta profundidad 9. Lo que se "lee" son las posiciones y los totales [K-03][K-05][K-06]. | **Estándar.** Las sumas por bloque y las particiones iguales son la señal principal. |
| **Orden y posición** | "Color does not appear to play a role… although location does." En las sumas cruzadas, el marcador es la posición [K-03][K-08]. El primer cordel del grupo es especial [K-27]. | **Estándar.** Hay que mantener el orden y comparar por posición. |
| **Grupos y tamaños** | Las bandas de 6 y 10 (y 3, 5, 7) se asocian a ayllus. Grupos de 6 en top sums (70 %) [K-14][K-17]. | Semi-estándar: los tamaños de grupo son convención administrativa. |
| **Color: identidad absoluta** | Color subjetivo y desvaído. El nº de colores no sirve para emparejar. Las búsquedas por color exacto son "muy poco fiables" [K-27][K-38][K-39]. En Santa, el color se relaciona con nombres o identidades locales [K-16]. | **Local o ruido.** No hay que exigir W = W ni KB = KB. |
| **Color: estructura** | Bandeado frente a seriado como tipología (censo local frente a agregado estatal) [K-05][K-26]. Ciclos seriados repetidos (Puruchuco W-AB-GG-W:KB) [K-40]. El blanco abre o cierra grupos [K-08]. | **Señal estructural.** Hay que comparar el patrón de repetición o contraste. |
| **Color como gramática de suma** | Refutado: blanco ≠ marcador de suma y claro ≠ oscuro + jaspeado salvo en casos aislados [K-07][K-08][K-36]. | Hay que evitar reglas de color a valor. |
| **Recto/verso, S/Z** | Marcas binarias (¿mitad?), patrón compartido por bandeados y seriados [K-05][K-21][K-22]. | Posible marcador de partición; secundario. |
| **Magnitud** | Valores altos: "executive summary" (pocas sumas). Valores bajos: censo o trabajo [K-05][K-23]. Valores redondos: ¿planificación estatal? (Medrano; Urton y Brezine), puesto en duda por KFG con Benford [K-37][K-40]. | Contexto para filtrar candidatos. |
| **Duplicados o relación entre khipus** | La prueba es aritmética y multidimensional (TF-IDF + coseno). Valor y color sueltos fallan [K-39][K-40]. | El emparejamiento debe ser multi-rasgo y tolerante. |

**Resumen de KFG**: "Color appears useful as a spatial marker and a signal for summation clusters, but not as a grammatical marker or language medium" [K-05].

---

## 5. Features implementables

Notación: `P` = pendientes de nivel 1 ordenadas por `recorded_order`; `G` = grupos (`okr_group_id`); `v` = `total_value`, que puede ser NaN; `c` = color normalizado.

| # | Feature | Fórmula o algoritmo (resumen) | Fuente | Relevancia para Huánuco |
|---|---|---|---|---|
| F01 | `n_groups`, `group_sizes`, `mode_size` | `G.size()`, excluyendo top cords | K-P01, K-P02 [K-24] | ALTA (7 grupos, perfil de tamaños) |
| F02 | `frac_seriated_groups` | grupo bandeado si `nunique(main_color)==1`; `1 - mean(banded)` | K-P05 [K-15] | ALTA (el modelo es seriado) |
| F03 | `color_cycle_period`, `cycle_stability` | color recodificado por orden de aparición en el bloque; periodo `p` que maximiza `mean(c[i]==c[i+p])`; estabilidad entre grupos | K-P23 (derivado de [K-17][K-40]) | ALTA (series de 3 colores) |
| F04 | `n_color_bands_ge4` | runs de igual `main_color` con longitud ≥4 | K-P22 [K-16] | MEDIA (filtro negativo) |
| F05 | `decadecimal_prop` | `mean(v!=0 & v%10==0)` sobre los v no nulos | K-P10 [K-37] | ALTA (el modelo da ~1.0) |
| F06 | `mean_value`, `log_range` | media y percentiles de v | K-P09 [K-23] | ALTA (contexto de magnitud) |
| F07 | `benford_cos` | coseno entre primeros dígitos y Benford | K-P11 [K-19] | MEDIA (contexto) |
| F08 | `n_pp_sums`, `handedness_R` | suma ≥11, sumandos contiguos ≥3 (saltando 0), ventana 250, coincidencia exacta | K-P12, K-P29 [K-06] | ALTA (totales y subtotales) |
| F09 | `n_group_pairs` | `S_g == S_h`, S≥21, no múltiplo de 10 si <100, igual longitud | K-P13 [K-11] | ALTA (2000 = 2000, pares repetidos) |
| F10 | `best_half_split` | `min_k abs(Σv[:k] - Σv[k:]) / Σv`, a nivel khipu y de grupo; off-by-one | K-P14 [K-12] | ALTA (Estatal = Local) |
| F11 | `block_proportion_dist` | proporciones `Σ_bloque / Σ_total` frente a las del modelo (L1, KL, rango) bajo la segmentación de grupos | derivado de K-P13, K-P14 y la regla de organizadores | ALTA |
| F12 | `n_indexed_sums` | `v[g,i] == Σ_{h∈H} v[h,i]` para H contiguos; filtros de redondez | K-P16 [K-09] | ALTA (tabla servicio × sección) |
| F13 | `n_color_sums` | suma de cuerdas del mismo color contiguas en su subsecuencia | K-P17 [K-07] | MEDIA |
| F14 | `top_sum_match` | `v(top) ≈ Σ(grupo adyacente)` con un dígito de tolerancia; ×2 | K-P15 [K-14] | MEDIA (checksum) |
| F15 | `pairs_equal_adjacent` | nº de pares contiguos `v[i]==v[i+1]` (400/400, 150/150…) frente al nulo por permutación dentro del registro | derivado (modelo; K-P13 y K-P33) | ALTA |
| F16 | `n_decreasing_groups` | regresión lineal por grupo: pendiente < 0 y R² alto | K-P20 [K-13] | MEDIA |
| F17 | `first_cord_marker_rate` | fracción de grupos cuyo primer cordel es W, de adjunto distinto o suma | K-P08, K-P25 [K-08][K-21] | MEDIA |
| F18 | `e8_boundary_enrichment` | tasa de E en los bordes de rango de sumandos frente a la base de 12.5 %; binomial | K-P28 [K-18] | MEDIA (solo Large) |
| F19 | `recto_ratio`, `pct_s_knots` | proporciones | K-P06, K-P07 [K-21][K-22] | BAJA–MEDIA |
| F20 | `tfidf_cosine_to_model` | documento de tokens estructurales (sin color literal) y coseno | K-P31 [K-20][K-39] | MEDIA |
| F21 | `null_model_z` | z-score de cada feature aritmética frente a permutaciones del orden dentro del registro y bootstrap con jitter | [K-35] + regla de organizadores | ALTA (anti-espurio) |
| F22 | `quality_flags` | %NaN, %rotas, nether/no lockeanas, en la lista de sospechosos (KH0082/0084), dirección dudosa | [K-28] | contexto (filtro) |
| F23 | `reverse_ok` | evaluar F08–F15 con el orden invertido | [K-04][K-30] | ALTA (robustez) |

---

## 6. Fuentes

### 6.1 Páginas de KFG (consultadas el 2026-11-29)

| ID | Página | URL |
|---|---|---|
| K-01 | Khipu Fieldmarks (resumen) | https://www.khipufieldguide.com/notebook/analyses/khipu_fieldmarks.html |
| K-02 | Statistical Fieldmarks | https://www.khipufieldguide.com/notebook/analyses/statistical_overview.html |
| K-03 | Relational Fieldmarks (Ascher Sums Overview) | https://www.khipufieldguide.com/notebook/analyses/ascher_sums_overview.html |
| K-04 | Analytical Fieldmarks | https://www.khipufieldguide.com/notebook/analyses/analytical_overview.html |
| K-05 | Current Conclusions | https://www.khipufieldguide.com/notebook/analyses/conclusions.html |
| K-06 | Pendant Pendant Sums | https://www.khipufieldguide.com/notebook/analyses/pendant_pendant_sum.html |
| K-07 | Pendant Pendant Color Sums | https://www.khipufieldguide.com/notebook/analyses/pendant_pendants_color_sum.html |
| K-08 | White Cords EDA | https://www.khipufieldguide.com/notebook/analyses/ascher_color_white.html |
| K-09 | Indexed Pendant Sums | https://www.khipufieldguide.com/notebook/analyses/indexed_pendant_sum.html |
| K-10 | Subsidiary Pendant Sums | https://www.khipufieldguide.com/notebook/analyses/subsidiary_pendant_sum.html |
| K-11 | Group-Group Sums | https://www.khipufieldguide.com/notebook/analyses/group_group_sum.html |
| K-12 | Group Sum Bands | https://www.khipufieldguide.com/notebook/analyses/group_sum_bands.html |
| K-13 | Ascher Decreasing Groups | https://www.khipufieldguide.com/notebook/analyses/ascher_decreasing_group.html |
| K-14 | Sum Top Cords | https://www.khipufieldguide.com/notebook/analyses/sum_top_cords.html |
| K-15 | Top Cords | https://www.khipufieldguide.com/notebook/analyses/top_cords.html |
| K-16 | Color Bands | https://www.khipufieldguide.com/notebook/analyses/color_bands.html |
| K-17 | Ascher Color Count | https://www.khipufieldguide.com/notebook/analyses/ascher_color_count.html |
| K-18 | Figure-8 Knots (Khosla y Da Fieno Delucchi, 2026) | https://www.khipufieldguide.com/notebook/analyses/figure_eight_knots.html |
| K-19 | Benford Match | https://www.khipufieldguide.com/notebook/analyses/benford_match.html |
| K-20 | Hierarchical Clustering | https://www.khipufieldguide.com/notebook/analyses/hierarchical_cluster.html |
| K-21 | Recto Ratio | https://www.khipufieldguide.com/notebook/analyses/recto_ratio.html |
| K-22 | Percent S Knots | https://www.khipufieldguide.com/notebook/analyses/percent_s_knots.html |
| K-23 | Mean Cord Value | https://www.khipufieldguide.com/notebook/analyses/mean_cord_value.html |
| K-24 | Cord Group Count / Mean Cords per Group | https://www.khipufieldguide.com/notebook/analyses/cord_group_count.html ; https://www.khipufieldguide.com/notebook/analyses/mean_cords_per_group.html |
| K-25 | Guidebook: Introduction | https://www.khipufieldguide.com/guidebook/Introduction.html |
| K-26 | Guidebook: Khipu Decipherment | https://www.khipufieldguide.com/guidebook/KhipuDecipherment.html |
| K-27 | Guidebook: Khipu Signs & Schematics | https://www.khipufieldguide.com/guidebook/KhipuSigns.html |
| K-28 | DataBook: The KFG Database (Database Build) | https://www.khipufieldguide.com/databook/DatabaseBuild.html |
| K-29 | DataBook: KFG Excel Specification | https://www.khipufieldguide.com/databook/KFGExcelSpecification.html |
| K-30 | DataBook: Reading a Khipu | https://www.khipufieldguide.com/databook/ReadingKhipu.html |
| K-31 | DataBook: Methods and Tools | https://www.khipufieldguide.com/databook/MethodsTools.html |
| K-32 | Directorio de Excel por khipu (KHxxxx.xlsx, CM009.xlsx…; actualizados el 2026-10-10) | https://www.khipufieldguide.com/databook/excel_khipus/ |
| K-33 | Brezine Color Chart | https://www.khipufieldguide.com/sketchbook/brezine_colors.html |
| K-34 | Appendices (índice) | https://www.khipufieldguide.com/notebook/appendix/index.html |
| K-35 | App. 03: Monte Carlo Pendant Pendant Sum | https://www.khipufieldguide.com/notebook/appendix/notebooks/03%20-%20Monte%20Carlo%20Pendant%20Pendant%20Sum%20Simulation.html |
| K-36 | App. 04: Clindaniel Inkawasi | https://www.khipufieldguide.com/notebook/appendix/notebooks/04%20-%20Clindaniel_Inkawasi.html |
| K-37 | App. 05: Rounded (DecaDecimal) Khipus | https://www.khipufieldguide.com/notebook/appendix/notebooks/05%20-%20Rounded_Khipus.html |
| K-38 | App. 06: Siblings of KH0468-UR231 | https://www.khipufieldguide.com/notebook/appendix/notebooks/06%20-%20Siblings%20of%20KH0468-UR231.html |
| K-39 | App. 07: Searching for Duplicate Khipus | https://www.khipufieldguide.com/notebook/appendix/notebooks/07%20-%20Removing%20Duplicate%20Khipus.html |
| K-40 | App. 12: Replicating Puruchuco | https://www.khipufieldguide.com/notebook/appendix/notebooks/12%20-%20Replicating%20Purucucho.html |
| K-41 | App. 13: Cosine Similarity Matrix | https://www.khipufieldguide.com/notebook/appendix/notebooks/13%20-%20Cosine%20Similarity%20Matrix.html |
| K-42 | App. 14: Toponym Search by Figure-Eight-Knots | https://www.khipufieldguide.com/notebook/appendix/notebooks/14%20-%20Toponym%20Search%20by%20Figure%20Eight%20Knots.html |
| K-43 | Sketchbook: Search Khipu by Name (catálogo con alias) | https://www.khipufieldguide.com/sketchbook/index.html |
| K-44 | Bibliography (by article) | https://www.khipufieldguide.com/guidebook/bibliography/by_article_bibliography.html |
| K-45 | Fieldmark Browser / Ascher Sum Browser (JS interactivo, texto no extraíble) | https://www.khipufieldguide.com/notebook/fieldmarks/browser/index.html ; https://www.khipufieldguide.com/notebook/fieldmarks/index.html |
| K-46 | App. 01: Untied Knots | https://www.khipufieldguide.com/notebook/appendix/notebooks/01%20-%20Untied%20Knots.html |
| K-47 | App. 11: Cord Value Hierarchy | https://www.khipufieldguide.com/notebook/appendix/notebooks/11%20-%20Cord%20Value%20Hierarchy.html |

Incidencias: WebFetch truncaba los notebooks (3–5 MB por el plotly embebido), así que se descargaron con curl y el texto se extrajo en local. Los dos browsers (K-45) son JavaScript y no aportan texto. No se consultaron "Khipu Data Visualization", "History of the KFG", el blog ni las subpáginas de lateralidad y ubicación de sumas.

### 6.2 Referencias académicas citadas por KFG que merecen seguimiento
Etiquetas de prioridad: `[SEGUIR-ALTA]` = directamente relevante para el modelo de Huánuco o para comparar con él; `[SEGUIR-MEDIA]` = método o contexto. Los datos proceden de la bibliografía de KFG [K-44].

- `[SEGUIR-ALTA]` Murra, John V. ([1973] 1975). *Las etno-categorías de un khipu estatal*. Es la lectura del khipu de la visita de Huánuco (Chupaychu); es el propio modelo de referencia.
- `[SEGUIR-ALTA]` Murra, J. V.; Barnes, M.; Phillips, R. A.; Lechtman, H. (2024). *The Ethno-Categories of a Regional Khipu*.
- `[SEGUIR-ALTA]` Murra, John V. (1982). *The Mit'a Obligations of Ethnic Groups to the Inka State*.
- `[SEGUIR-ALTA]` Urton, Gary; Brezine, Carrie J. (2005). *Khipu Accounting in Ancient Peru* (Science). Puruchuco, jerarquía de sumas.
- `[SEGUIR-ALTA]` Urton, G.; Brezine, C. J. (2007). *Information Control in the Palace of Puruchuco: An Accounting Hierarchy in a Khipu Archive from Coastal Peru*.
- `[SEGUIR-ALTA]` Urton, Gary (2005). *Khipu Archives: Duplicate Accounts and Identity Labels in the Inka Knotted String Records*. Khipus "matching".
- `[SEGUIR-ALTA]` Hyland, Sabine (2016). *How Khipus Indicated Labour Contributions in an Andean Village: An Explanation of Colour Banding, Seriation and Ethnocategories*. Servicios laborales, bandas y seriación.
- `[SEGUIR-ALTA]` Hyland, Sabine (2020). *El significado de la seriación y las bandas de color en los quipus: un desciframiento basado en los quipus de contabilidad laboral de Huarochirí*.
- `[SEGUIR-ALTA]` Medrano, Manuel; Urton, Gary (2018). *Toward the Decipherment of a Set of Mid-Colonial Khipus from the Santa Valley, Coastal Peru* (Ethnohistory 65(1)).
- `[SEGUIR-ALTA]` Medrano, Manuel (2020). *Información sobre tributos en un documento colonial y en un archivo de khipus del Valle del Santa, Perú*.
- `[SEGUIR-ALTA]` Medrano, Manuel; Khosla, Ashok (2024). *How Can Data Science Contribute to Understanding the Khipu Code?* Es el artículo base de los fieldmarks.
- `[SEGUIR-ALTA]` Thompson, Karen M. (2024). *A Numerical Connection Between Two Khipus*. Relación AS069/AS070.
- `[SEGUIR-ALTA]` Pärssinen, Martti; Kiviharju, Jukka (2004/2010). *Textos andinos: corpus de textos khipu incaicos y coloniales*. Transcripciones coloniales de khipus.
- `[SEGUIR-ALTA]` Ascher, Marcia; Ascher, Robert (1978/1988). *Code of the Quipu: Databook* (I y II). Fuente de las relaciones de suma.
- `[SEGUIR-ALTA]` Ascher, M.; Ascher, R. (1981/1997). *Code of the Quipu* / *Mathematics of the Inca*.
- `[SEGUIR-MEDIA]` Locke, L. Leland (1912; 1923). *The Ancient Quipu or Peruvian Knot Record*.
- `[SEGUIR-MEDIA]` Julien, Catherine (1982; 1988). *Inca Decimal Administration in the Lake Titicaca Region*; *How Inca Decimal Administration Worked*.
- `[SEGUIR-MEDIA]` Urton, G.; Brezine, C. J. (2011/2014). *Khipu Typologies*.
- `[SEGUIR-MEDIA]` Urton, Gary; Chu, Alejandro (2015). *Accounting in the King's Storehouse: The Inkawasi Khipu Archive*.
- `[SEGUIR-MEDIA]` Urton, G.; Chu, A. (2019). *The Invention of Taxation in the Inka Empire*.
- `[SEGUIR-MEDIA]` Clindaniel, Jon (2019). *Toward a Grammar of the Inka Khipu: Investigating the Production of Non-numerical Signs* (tesis doctoral, Harvard).
- `[SEGUIR-MEDIA]` Clindaniel, J.; Urton, G. (2017). *Quipus de Pachacamac: hacia la estandarización de las convenciones de signos en el Tawantinsuyu*. Lo estándar frente a lo local.
- `[SEGUIR-MEDIA]` Urton, Gary (2006). *Censos registrados en cordeles con "amarres"*.
- `[SEGUIR-MEDIA]` Hyland, Sabine (2024). *Knot Anomalies on Inka Khipus: Revising Locke's Knot Typology* (nether knots).
- `[SEGUIR-MEDIA]` Hyland, Sabine (2014). *Ply, Markedness, and Redundancy*; Hyland (2015). *How quipus indicate Moiety (Hanan/Urin)*.
- `[SEGUIR-MEDIA]` Brezine, C.; Clindaniel, J.; Ghezzi, I.; Hyland, S.; Medrano, M. (2024). *A New Naming Convention for Andean Khipus* (nombres OKR).
- `[SEGUIR-MEDIA]` Sáez-Rodríguez, Alberto (2012). *An Ethnomathematics Exercise for Analyzing a Khipu Sample from Pachacamac*; (2013). *Knot numbers used as labels for identifying subject matter of a khipu*.
- `[SEGUIR-MEDIA]` Loza, Carmen Beatriz (1998). *Juger les chiffres: statut des nombres et pratiques de comptage dans les dénombrements andins, 1542–1560*. Contexto de visitas.
- `[SEGUIR-MEDIA]` Medrano, Manuel (2019; 2021). *Toward a Khipu Transcription "Insistence"* / *Khipu Transcription Typologies: A Corpus-Based Study of the Textos Andinos*.
- `[SEGUIR-MEDIA]` Radicati di Primeglio, Carlos ([1964] 2006). *La "seriación" como posible clave para descifrar los quipus extranumerales*.
- `[SEGUIR-MEDIA]` Brezine, Carrie J.; Villacorta, Luis Felipe (2020). *La colección de khipus del museo de Puruchuco*.
- `[SEGUIR-MEDIA]` Salomon, Frank (2004). *The Cord Keepers*; (2013). *The Twisting Paths of Recall*.
- `[SEGUIR-MEDIA]` Milillo, L. et al. (2023). *Heritage Science Contribution to the Understanding of Meaningful Khipu Colours* (tintes; fiabilidad del color).
