# 05 · Catálogo sintetizado de patrones: modelo Huánuco ↔ corpus

> **Documento rector** para las sesiones de análisis. Une y contrasta los cuatro informes de base:
> [01 datos](01_datos_corpus.md) · [02 modelo](02_modelo_huanuco.md) · [03 KFG](03_khipufieldguide_patrones.md) · [04 literatura](04_literatura_academica.md).
>
> **Convención de citas.** Fuentes: `D-xx` (datos, en 01), `M-xx` (modelo y testimonio, en 02), `K-xx` (Khipu Field Guide, en 03), `L-xx` (literatura, en 04).
> Patrones de origen: `R#` (rasgos del modelo, 02 §7), `K-P#` (03 §2), `L-P#` (04 §2), `F#` (features KFG, 03 §5), `T#` (tolerancias del testimonio, 02 §6), `Pitfall #` (01 §5).
> Los IDs de este documento son **P#** (señal), **N#** (ruido), **C#** (contexto o filtro) y **V#** (validación).
>
> Pregunta del equipo: **Nivel 1**. ¿Qué quipus del corpus presentan patrones estructurales, numéricos y cromáticos compatibles con el modelo etnohistórico?

---

## Decisiones del equipo (2026-11-29): tienen prioridad sobre el resto del documento

| # | Decisión | Efecto |
|---|---|---|
| E1 | **Modelo oficial = `data/processed/model_qu1001_cords.csv`**: QU1001 con las subsidiarias reasignadas **según la diapositiva** (20 bajo c3 Huayna Cápac, 10 bajo c4 Tupac Inca Yupanqui). El crudo `data/raw/cords.csv` sólo queda para trazabilidad. | Todo se calcula contra ese CSV (en adelante, **V-CSV**). V-Murra queda sólo como prueba de robustez opcional (V6), no como segundo modelo. Ver 02 D-02. |
| E2 | **Foco: variables explicables, no sólo un score.** El ranking existe, pero el producto principal es: (a) un **vector de variables** por ficha, (b) una **similitud por variable** contra el modelo y (c) la **contribución** de cada variable a la similitud total. Así se alimenta un **buscador visual** donde se cambian pesos y variables y se ve cómo cambian los candidatos. | §2.1 y §9 reescritos. |
| E3 | **Las categorías se tratan como bloques.** Los bloques de referencia son los 3 sub-bloques estatales, las 6 categorías locales, "otros" y el par final (§1.2). | P05 usa el vector de 12 bloques como referencia principal. |
| E4 | **No existe el "algoritmo de 10 pasos"** en las fuentes. Se trabaja sólo con las fuentes descritas en 01–04. | La reconstrucción hipotética de 02 §5 no se usa como regla. |

## 0. Principios que ordenan todo el catálogo

| # | Principio | Base |
|---|---|---|
| 0.1 | **Lo estándar es lo que se compara entre quipus**: notación de nudos (decimal posicional), orden de los servicios y categorías de servicio. **El color es local.** | Experta del evento [M-15]; KFG: "color does not appear to play a role… although location does" [K-03][K-05]; Locke y Ascher [L-P01]; AS194/195 tienen valores casi iguales y colores distintos [L-01] |
| 0.2 | **Se esperan proporciones y el mismo orden; los colores no coincidirán** en casi ningún caso. | Charlas del evento [M-15] |
| 0.3 | **Similitud multirrasgo y tolerante.** Ningún rasgo aislado basta. KFG falló al emparejar por valor o color incluso entre dos mediciones del mismo khipu. | [K-39][K-40], K-P31/K-P32; Urton 2005 encuentra coincidencias parciales y desplazadas [L-01], L-P06/L-P07 |
| 0.4 | **Vacío ≠ 0.** Un bloque con NULL está *incompleto*: se reporta como "≥ x (n de m)". No hay ningún `total_value = 0` en el corpus. | Organizadores; Pitfall 6 [D-09]; L-P02 |
| 0.5 | **El modelo es una reconstrucción, no un dato.** Hay tres versiones con diferencias (ver §1). Un candidato robusto debe funcionar con más de una. | 02 §2.1 (discrepancias D-01…D-15), [M-05][M-06][M-03] |
| 0.6 | **Toda coincidencia se contrasta con un nulo** (permutación dentro de la ficha que conserve las tuplas de cada cuerda), con corrección por búsqueda múltiple. | Organizadores; 04 §4.3; F21 |
| 0.7 | **Explicabilidad.** Cada rasgo usado en el puntaje debe tener respaldo histórico (columna "Fuentes"). Un rasgo que sólo sale de la estadística se reporta como exploratorio. | Petición del equipo |

---

## 1. El modelo: tres versiones y qué es firme

| Versión | Contenido | Suma de colgantes | Fuente |
|---|---|---|---|
| **V-CSV** (QU1001 corregido, `data/processed/model_qu1001_cords.csv`; **el modelo del equipo**, E1) | 26 colgantes y 2 subsidiarias (20 bajo c3, 10 bajo c4, según la diapositiva). Incluye mineros de oro y plata (120 y 60) en c7–8; cargadores = 40; sal = 40 | 4028 (4058 con subsidiarias) | [M-03], 02 §2 |
| **V-Murra** (testimonio de 1549 numerado por Murra) | 26 cuerdas: 10 (armas) y 20 (cuerpo de Huayna Cápac) como colgantes propios; sin mineros; cargadores = 80; sal 60 (o 45) | 3938 (3923) | [M-05] p. 79–82, [M-06], [L-05] |
| **V-Diapositiva** | 23 cuerdas en la lista de la p. 3–4; tabla "Protocolo" de la p. 5 con Estatal 2000 / Local 2000 / 4000 | — | [M-01][M-02] |

**Firme (explícito en el testimonio)** [M-05][M-06]:
- Orden: Cuzco y realeza → guarniciones lejanas → extracción, tejido, pastoreo, productos, caza, artesanía → servicios regionales en Huánuco (tambo) → par final de guerra / sembrar sin salir.
- Magnitudes de cientos, con predominio de múltiplos de 40.
- Pares adyacentes iguales (400/400, 150/150, 200/200, 500/500).
- Total nominal de 4000 casas.

**Decisión de reconstrucción (confianza media):**
- La partición Estatal/Local 2000/2000. En V-CSV sale 2000/1880, y la página del evento lo reconoce [M-04].
- Las subsidiarias 10 y 20, la posición de los mineros y los grupos.

**Débil o ilustrativo:**
- Los códigos de color: en c7–21, W y AB están intercambiados entre el CSV y el diagrama.
- `group_spacing_cm`: `spacing_source = illustrative` [M-03][D-07].
- La "serie de tres", cuya mejor candidata es la alternancia AB/W en 3 pares de las categorías locales (02 §4.2).

**Advertencia de la fuente:** Murra dice que "estas cifras no son comparables" (p. 82) [M-05]. Sumar servicios heterogéneos es una hipótesis del modelo, no un hecho del testimonio.

> **Regla operativa (E1):** todo se puntúa contra **V-CSV corregido**. V-Murra se usa sólo en la prueba de robustez V6: si un candidato pierde mucho con V-Murra, se anota "dependiente de la reconstrucción", sin descartarlo.

### 1.1 Árbol de sumas de referencia (V-CSV, 02 §3)

```
Total 4028 (nominal 4000)
├─ Estatal 2000 = [c1–6: 1500 = 800 (400,400) + 300 (150,150) + 400 (200,200)] + c25 500
├─ Local 1880   = [c7–21: 1380 = 800 (360 extractores + 440 tejedores) + 580 (240 + 180 + 40 + 120)] + c26 500
└─ "otros" 148  = c22–24 (68, 40, 40)
Grupos del modelo: [800, 700, 800, 580, 148, 500, 500]  →  proporciones [.20, .175, .20, .145, .037, .125, .125]
```

### 1.2 Bloques de referencia por categoría (E3)

| Bloque | Cuerdas | Valores | Suma | Proporción /4028 | Macro |
|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | c1–2 | 400, 400 | 800 | 0,199 | Estatal |
| B02 Yanaconas y guarda de reyes | c3–4 (sub 20, 10) | 150, 150 | 300 | 0,074 | Estatal |
| B03 Guarniciones Chachapoyas y Quito | c5–6 | 200, 200 | 400 | 0,099 | Estatal |
| B04 Cat. 1 Extractores | c7–10 | 120, 60, 120, 60 | 360 | 0,089 | Local |
| B05 Cat. 2 Tejedores | c11–12 | 400, 40 | 440 | 0,109 | Local |
| B06 Cat. 3 Pastores | c13 | 240 | 240 | 0,060 | Local |
| B07 Cat. 4 Productores | c14–17 | 40, 40, 40, 60 | 180 | 0,045 | Local |
| B08 Cat. 5 Cazadores | c18 | 40 | 40 | 0,010 | Local |
| B09 Cat. 6 Artesanos | c19–21 | 40, 40, 40 | 120 | 0,030 | Local |
| B10 Local (otros): tambo, cargas, mujeres | c22–24 | 68, 40, 40 | 148 | 0,037 | otros |
| B11 Guerra y hamacas | c25 | 500 | 500 | 0,124 | Estatal |
| B12 Sembrar sin salir | c26 | 500 | 500 | 0,124 | Local |

Niveles de agregación para comparar:
- **macro (5)**: [B01–B03 = 1500, B04–B09 = 1380, B10 = 148, B11 = 500, B12 = 500];
- **grupos del modelo (7)**: [800, 700, 800, 580, 148, 500, 500];
- **categorías (12)**: la tabla de arriba.

Los tamaños de bloque en cuerdas son [2, 2, 2, 4, 2, 1, 4, 1, 3, 3, 1, 1]. Fuentes: tabla Protocolo [M-01 p. 5], 02 §3.

Ninguna partición *contigua* da 50/50. Las mejores lecturas de "dos bloques ~mitad" son (c1–6 | c7–21) = 1500 : 1380 y el par (c25 | c26) = 500 : 500 (02 §3).

---

## 2. Patrones de SEÑAL: entran al puntaje de compatibilidad

Fuerza: **A** = núcleo del puntaje, **B** = estructura de apoyo, **Cr** = color relativo (sólo desempate o evidencia independiente).

| ID | Patrón | Definición operativa (sobre los colgantes de nivel 1 ordenados) | Valor en el modelo | Fuerza | Fuentes / patrones de origen |
|---|---|---|---|---|---|
| **P01** | Secuencia de valores en orden, con alineamiento local | Smith-Waterman (o DTW con huecos) sobre `log10(v)` o sobre clases de magnitud. Coincidencia con tolerancia relativa (±25 %, T9). Huecos baratos (T15). Probar el **orden invertido** (F23). Reportar el tramo alineado y su cobertura. | 26 valores (V-CSV) | **A** | R6, R7, R16, R17; L-P06, L-P07 (Urton 2005: tramos desplazados como AS159 P1–7 = AS173 P2–8) [L-01]; K-P32 [K-39]; T9, T15 [M-05] |
| **P02** | Perfil de magnitud "en U" | Valores altos en el bloque inicial (media ~250), bajos en el centro (~85) y un par alto al final (~500). Se mide con la correlación del perfil suavizado normalizado, o con 3 segmentos óptimos comparados con el patrón alto-bajo-alto. | 250 / 85 / 500 | **A** | R17, R8, R9 [M-05]; L-P13 (orden jerárquico) [L-05] |
| **P03** | Pares adyacentes iguales | `n_pairs = #{i : v[i]=v[i+1]}`. Sus posiciones (al inicio y al final) y sus magnitudes (grandes). Se compara contra el nulo de permutación (los 40 repetidos inflan el conteo). | 400/400, 150/150, 200/200, 500/500, más la racha de 40 | **A** | R6, R7, R8; F15; K-P13 (Group Sum Pairs) [K-11]; K-P33 |
| **P04** | Bloques contiguos comparables / bipartición | `best_half_split = min_k |Σv[:k] − Σv[k:]| / Σv`. También a dos niveles: el bloque inicial frente al central, más el par final. Tolerancia de ±5–10 %. | (c1–6 \| c7–21) = 1,09; 500 \| 500 | **A** | R10, R11; K-P14 (Group Sum Bands) [K-12]; F10; pista de los organizadores |
| **P05** | Vector de proporciones de bloques **por categoría** (E3) | Segmentar el candidato en bloques contiguos (programación dinámica contra los 12 bloques de §1.2, con el orden fijo; también a 5 y a 7 bloques; o por alineamiento con el modelo, o por `okr_group_id`). Calcular la distancia L1 o Jensen-Shannon entre proporciones, **por bloque**, para poder explicar qué categoría encaja y cuál no. Incluye la subdivisión 8:3:4 del bloque estatal y la de las 6 categorías locales. | 12 bloques (§1.2); macro [.372, .343, .037, .124, .124] | **A** | R12, R13, R14; F11; pista de los organizadores ("compara sus proporciones con el total") |
| **P06** | Valores "redondos" y unidad modal | `decadecimal_prop = mean(v % 10 == 0)`; % de múltiplos de 20, 40 y 100; valor modal. | 96 % / 88 % / 69 % / 27 %; moda 40 (×10) | **A** | R4, R5 [M-05 p. 81–82]; K-P10 (F05) [K-37]; L-P08 (cuotas redondas frente a conteos) [L-01]. *Caveat*: KFG pone en duda "redondo = estatal" con Benford [K-40] |
| **P07** | Total decimal redondo | Cercanía de Σv a k×1000 o a k×100 (huarangas o pachakas), con tolerancia de ±5 %. Reportar el total con y sin cuerdas candidatas a "etiqueta" (L-P09). | 4028 ≈ 4000 | **B** | R23; L-P08 (UR6 ≈ 3 guarangas: 2962 o 2114) [L-01]; [M-05 p. 79] |
| **P08** | Cardinalidad | `n_pendants` en el rango 20–35 (±3 sobre ~24–26 ya es fuerte). | 26 | **B** (filtro blando) | R1; L-P14 (Santa: 133 grupos frente a 132 tributarios) [L-02] |
| **P09** | Escala de magnitud | Mediana de los valores y rango `log10`: el modelo está en cientos (40–500). Penalizar khipus de unidades (censos de individuos) o de miles (resúmenes ejecutivos). | Mediana 60, máximo 500 | **B** | R3; K-P09 (F06) [K-05][K-23] |
| **P10** | Relaciones aritméticas internas | Sumas colgante-colgante, sumas indexadas entre grupos, top cords que suman. **No son requisito**: el modelo casi no las tiene (G1 = G3 = 800; c25 + c26 = 1000). Sirven para tipificar el khipu como contable. | Pocas | **B** (tipológico) | K-P12, K-P13, K-P15, K-P16 (F08, F09, F12, F14) [K-06][K-09]; L-P04, L-P05 [L-07] |
| **P11** | Número y tamaño de grupos | `n_groups` (5–8) y perfil de tamaños [2, 4, 6, 9, 3, 1, 1]. El agrupamiento del modelo es ilustrativo: **peso bajo**. Exigir robustez con al menos dos segmentaciones (espaciado, color y aritmética). | 7 grupos | **B** (bajo) | K-P01, K-P02 (F01); L-P03; 04 §3 "¿qué es un grupo?"; Pitfall 10, 16 |
| **P12** | Cambios de color alineados con límites de bloque | Recodificar los colores por orden de aparición, *dentro* del khipu. Medir el % de cambios de color que caen en los límites de bloque (definidos por valores o por grupos) contra el nulo. | 11 de 13 cambios en límites | **Cr** | R19; L-P12; K-P08, K-P25 (primer cordel marcador) |
| **P13** | Seriado frente a bandeado | `frac_seriated_groups`. El modelo es seriado: es un agregado estatal. Las bandas monocromas largas (≥ 4) sugieren padrones de individuos. | Seriado | **Cr** | K-P05, K-P22 (F02, F04) [K-15][K-16]; L-P10 (Hyland, Clindaniel) |
| **P14** | Ciclos de color ("series de tres") | Periodo `p` que maximiza `mean(c[i] = c[i+p])` sobre los colores recodificados, y su estabilidad entre bloques. Alternancia de dos colores en tres pares dentro del bloque local. | Alternancia AB/W en 3 pares (c7–12 y siguientes) | **Cr** | R20; K-P23 (F03); pista de los organizadores; Puruchuco UR063 repite W-AB-GG-W:KB [K-40] |
| **P15** | Cuerdas "bandera" de igual color en posiciones homólogas | Color(c2) = color(c26) ≠ resto (las dos de "sembrar"). Medir la recurrencia de color en posiciones alineadas por P01, no el código literal. | W:KB en c2 y c26 | **Cr** (débil) | R21 [M-03] |

### 2.1 Cómo combinar: similitud explicable (E2)

El resultado **no** es un solo número, sino una tabla por ficha con tres capas:

1. **Variables intrínsecas** `X_f` (sólo de la ficha, sin el modelo): las de §9.A. Sirven para filtrar y explorar en el buscador.
2. **Similitudes por variable** `s_{f,j}` en [0, 1] contra el modelo, una por patrón P01–P15 (§9.B), cada una con su **evidencia** (qué cuerdas o bloques la producen).
3. **Contribuciones** `w_j * s_{f,j} / sum_j w_j` a la similitud total `S_f`. Los pesos `w_j` los ajusta el usuario en el buscador.

Valores por defecto de los pesos: grupo A = 1, grupo B = 0,5, color (Cr) = 0,25 (coherente con 0.1–0.2).

Para cada candidato deben salir:
- el gráfico de contribuciones (qué variables explican la similitud);
- las variables que **restan**;
- el z-score de cada `s_j` frente a su nulo de permutación (V1), para separar lo que es coincidencia esperable.

Las puertas C1–C4 no puntúan: marcan "no evaluable" o "advertencia".

**Ranking** = orden por `S_f` con los pesos por defecto. Se publica con la sensibilidad: el top 10 bajo pesos alternativos.

**Etiqueta de compatibilidad (Nivel 1):**
- "compatible-fuerte": `S_f` significativo tras la corrección (V2) y al menos dos variables del grupo A significativas por separado;
- "compatible-parcial": un tramo alineado con cobertura ≥ 50 %, o una sola variable A significativa;
- "no evaluable": según C1;
- "no compatible": el resto.

---

## 3. RUIDO: no debe entrar al puntaje

| ID | Atributo | Por qué es ruido | Fuentes |
|---|---|---|---|
| **N1** | Identidad absoluta del color (W = W, KB = KB entre khipus) | Es local a cada localidad o quipucamayoc. Es subjetiva y se desvanece. KFG dice que buscar por color exacto es "muy poco fiable". | [M-15]; [K-27][K-38][K-39]; L-P11 [L-01][L-10] |
| **N2** | Número de colores distintos como medida de similitud | "A terrible predictor" de duplicados. | [K-39] (K-P24) |
| **N3** | Reglas color → valor (blanco = suma, claro = oscuro + jaspeado) | Refutadas salvo en casos aislados. | [K-07][K-08][K-36] |
| **N4** | Torsión S/Z, recto/verso | Están confundidas con la colección o el registrador (hay colecciones enteras sin torsión registrada). Sólo pueden servir de contexto estratificado. | L-P15, L-P19 [L-17]; K-P06, K-P07 |
| **N5** | `group_spacing_cm` del modelo como valor métrico | Es ilustrativo. Sólo vale el orden relativo de los huecos (si acaso). | [M-03][D-07] |
| **N6** | `okr_knot_cluster.TOTAL_VALUE` | Vale siempre 0. | Pitfall 12 [D-09] |
| **N7** | El "0" de Ascher en las cuerdas sin nudos | El Databook escribe 0, pero el OKR usa NULL. No se debe imputar 0. | L-P02 [L-03]; Pitfall 6 |
| **N8** | Diferencia colgante − subsidiaria = vecino | "Statistical fluke" según KFG. | K-P21 [K-05] |
| **N9** | El código literal `W:KB` (jaspeado en el OKR, rayado en el diagrama) | Lo que hace mezcla en el modelo es el *concepto*, no el código. | 02 §2.1; [M-13] |

---

## 4. CONTEXTO y FILTROS (describen o restringen, no puntúan)

| ID | Uso | Regla | Fuentes |
|---|---|---|---|
| **C1** | Calidad y cobertura | `pct_values_available` ≥ 50 % para evaluar, y ≥ 80 % para "fuerte". Reportar siempre la cobertura. Los bloques con NULL son incompletos. **Listar los no evaluables** (lo piden los organizadores). | Pitfall 6, 9, 15; 01 §3 |
| **C2** | Piezas problemáticas | Duplicado QU0137/QU0468 (contar uno). QU0265 "prob. made up". QU0105, QU0566, QU0569 y QU0570 sin llave decimal. QU0484 con fragmento invertido. QU0080 con espaciado no interpretable. KH0082 y KH0084 con datos sospechosos según KFG. 80 % de los khipus tienen cuerdas rotas. | Pitfall 13 [D-11][D-12]; [K-28] |
| **C3** | Tipo de khipu (contable frente a narrativo o calendárico) | Benford (`benford_cos` ≥ 0,6 indica contable), presencia de sumas (P10), pocos valores con mucha diversidad de color o fibra (probablemente no comparable). | K-P11 [K-19]; L-P17; 04 §3 (Collata) |
| **C4** | Procedencia y época | Ninguna ficha viene de Huánuco ni de la sierra central; el 36 % no tiene procedencia. Contexto inca explícito: Incahuasi (29), Puruchuco/Huaquerones, Dallas "Inka, Late Horizon". **No filtrar por procedencia**: sólo describir. | 01 §4 [D-09]; L-P18 |
| **C5** | Top cords | Sólo el 28 % de los top cords son sumas. No exigirlos: su presencia es un bonus menor. | L-P05 [L-07]; K-P04, K-P15 |
| **C6** | Fórmulas de almacén (Inkawasi: total = fijo + resto) | Tipología distinta (almacén, no mit'a). Útil como control negativo o tipológico. | L-P16 [L-11][L-12] |
| **C7** | Unidad y filtrado de cuerdas | Ficha = (`quipu_id`, `record_index`). Colgantes = `okr_level = 1` y clasificación ∉ {T, TPA, M, K, X}. Usar **medium**, no small. | Pitfall 1–5 [D-03][D-09] |

---

## 5. VALIDACIÓN (pregunta 3 de los organizadores, también obligatoria para el Nivel 1)

| ID | Prueba | Detalle | Fuentes |
|---|---|---|---|
| **V1** | Nulo por permutación dentro de la ficha | Barajar el orden de las cuerdas de cada ficha, conservando juntos el valor, el color y las subsidiarias de cada cuerda (la tupla). **Repetir toda la búsqueda** (alineamiento y segmentación óptima) en cada permutación. B ≥ 1000. | Organizadores; 04 §4.3; F21 |
| **V2** | Corrección por búsqueda múltiple | Hay ~588 fichas × variantes del modelo × direcciones × segmentaciones. Usar max-T (Westfall-Young) o FDR (Benjamini-Hochberg). | 04 §4.3 [L-02] (FitzPatrick no corrige) |
| **V3** | Nulo de valores | Remuestrear valores del corpus, estratificados por fuente o colección, para controlar que los khipus con muchos 40 o 400 coincidan por azar. | 04 §4.3; L-P19 |
| **V4** | Controles positivos | Puruchuco: jerarquía UR063 / UR073 → UR064 / UR068 → UR066 / UR067 (KH0300–KH0305, KH0310). Pares de duplicados de Urton 2005. Santa KH0323–KH0328. UR6 ≈ 3000. El método debe detectarlos. | K-P33 [K-40]; L-P06 [L-01]; 04 §4.1 |
| **V5** | Controles negativos | Collata (narrativos), calendáricos, Inkawasi (almacén) y khipus generados al azar. | 04 §5 |
| **V6** | Robustez | Modelo oficial (V-CSV corregido) frente a V-Murra, sólo para marcar "dependiente de la reconstrucción"; orden directo e invertido; dos o más segmentaciones; quitar una cuerda del modelo cada vez (leave-one-out). | 0.5; F23; 04 §3 |
| **V7** | Autoprueba del modelo | QU1001 contra sí mismo y QU1001 barajado: el puntaje debe ser máximo y caer bajo permutación. Sirve de sanidad del pipeline. | — |
| **V8** | Lateralidad 60/40 (opcional) | En las sumas encontradas, el reparto diestro/zurdo debe ser ~60/40, frente al 50/50 del azar. Es un sello anti-espurio de KFG. | K-P29 [K-06] |

---

## 6. Contradicciones entre fuentes y decisión adoptada

| Tema | Conflicto | Decisión |
|---|---|---|
| Total y mitades | Diapositiva: 2000 / 2000 / 4000. V-CSV: 2000 / 1880 / 4028. V-Murra: suma 3938. La página del evento admite 1880. | Usar proporciones con tolerancia (±5–10 %), no totales exactos. Reportar ambas lecturas [M-01][M-04][M-05]. |
| Cuerdas 10 y 20 | Colgantes en Murra; subsidiarias cruzadas en el CSV crudo. | **Resuelto (E1):** subsidiarias según la diapositiva (20 bajo c3, 10 bajo c4). Pesan poco (R2 es débil). V-Murra sólo en V6. |
| Mineros | No están en Murra ni en la traducción inglesa; están en V-CSV (c7–8) y en la diapositiva. | Son "dependientes de la reconstrucción". El alineamiento local (P01) absorbe la inserción. |
| ¿Qué es un grupo? | Espaciado (Ascher), bandas de color (Santa), delimitadores blancos (Medrano y Khosla). | Robustez con al menos dos segmentaciones [04 §3]. |
| Redondo = estatal | Medrano y Urton/Brezine a favor; KFG lo duda (Benford). | P06 se usa como similitud con el modelo, sin afirmar que implique "estatal" [K-37][K-40]. |
| Semántica de `:` | OKR y KFG: jaspeado (mottled). El diagrama del modelo lo dibuja rayado. | Irrelevante bajo N1/N9. |
| Comparabilidad de las sumas | Murra: "las cifras no son comparables" (p. 82). | Las sumas de bloque se presentan como hipótesis del modelo de Rojas; el orden y los valores individuales tienen más peso [M-05]. |
| Santa como prueba | Urton y Medrano: hay correspondencia. Hyland: las fechas C14 la contradicen. | Usar Santa como analogía de método, no como prueba [04 §3]. |

---

## 7. Puntos abiertos: resueltos por el equipo (2026-11-29)

1. ~~¿Modelo oficial: CSV o testimonio?~~ → **CSV corregido según la diapositiva** (E1).
2. ~~¿Ranking o etiqueta?~~ → **Variables + similitud por variable + contribuciones** para el buscador visual, con ranking y etiquetas como derivados (E2).
3. ~~¿Las 6 categorías como bloques?~~ → **Sí** (E3, §1.2).
4. ~~¿Algoritmo de 10 pasos?~~ → **No está en las fuentes**; no se usa (E4).

Aún abierto, a decidir con datos en las sesiones:
- los umbrales de cobertura de C1;
- la tolerancia de las proporciones (±5 o ±10 %);
- los pesos por defecto definitivos.

---

## 8. Mapa de trazabilidad rápida (patrón → documento y sección)

| Necesito… | Ir a |
|---|---|
| SQL verificado para extraer una ficha | 01 §1.4 |
| Reglas de manejo de datos | 01 §5 (Pitfalls 1–16) |
| Concordancia cuerda a cuerda del modelo y sus discrepancias | 02 §2, §2.1 |
| Árbol de sumas y proporciones | 02 §3 |
| Color y espaciado del modelo | 02 §4 |
| Testimonio original y páginas | `sources/mita_transcripcion.md`, 02 §6 |
| Fórmulas KFG implementables (F01–F23) | 03 §5 |
| Convenciones de nudos y calidad OKR | 03 §3 |
| Alias KH ↔ UR ↔ AS | `sources/kfg_notes/kfg_catalogo_alias_KH_UR_AS.md` |
| Analogías de método (Santa, Puruchuco) | 04 §4 |
| Otras correspondencias khipu–texto | 04 §5 |
| Tabla resumen por ficha (588 + QU1001) | `sources/corpus_ficha_summary.csv` |
| Modelo oficial corregido | `data/processed/model_qu1001_cords.csv` (script `src/kb_tools/fix_model_subsidiaries.py`) |

---

## 9. Especificación del vector de variables (para el buscador visual, E2)

### 9.A Variables intrínsecas por ficha (no dependen del modelo; filtrables y deslizables en el buscador)

| Variable | Definición | Patrón | Valor en el modelo |
|---|---|---|---|
| `n_pendants`, `n_subs`, `n_top` | conteos (C7) | P08 | 26, 2, 0 |
| `pct_values` | % de colgantes con valor | C1 | 100 |
| `total_sum` | suma de v (sólo con valor) y cobertura | P07 | 4028 |
| `dist_round_1000` | min_k abs(suma − k·1000) / suma | P07 | 0,007 |
| `median_v`, `log_range` | magnitud | P09 | 60; log10(500/40) = 1,10 |
| `pct_mult10/20/40/100`, `mode_v`, `mode_count` | redondez | P06 | 96/88/69/27; 40 (×10) |
| `n_equal_adjacent`, `pos_equal_adjacent` | pares iguales | P03 | 4 pares grandes más rachas de 40 |
| `u_profile` | media de los tercios / media global, o los 3 segmentos óptimos | P02 | alto, bajo, alto |
| `best_half_split` | desequilibrio mínimo de la bipartición contigua | P04 | 02 §3 |
| `n_groups`, `group_sizes` | grupos OKR | P11 | 7 |
| `n_pp_sums` | sumas colgante-colgante | P10 | pocas |
| `n_colors_rel`, `color_change_rate`, `frac_seriated`, `cycle_period` | color relativo (recodificado) | P12–P14 | 02 §4 |
| `benford_cos` | tipo contable | C3 | — |
| `flags` | duplicado, sospechoso, fragmento invertido… | C2 | — |

### 9.B Similitudes contra el modelo (cada una en [0, 1], con evidencia adjunta)

| Similitud | Cálculo | Evidencia que se guarda (para explicar) |
|---|---|---|
| `s_align` (P01) | puntaje Smith-Waterman normalizado por el máximo (modelo contra sí mismo); mejor de directo e inverso | pares (cuerda del candidato ↔ cuerda del modelo), tramo y cobertura |
| `s_blocks12`, `s_blocks5`, `s_blocks7` (P05) | 1 − L1/2 entre vectores de proporciones tras la segmentación óptima | límites de cada bloque, suma por bloque, diferencia por bloque (B01…B12) |
| `s_profile` (P02) | correlación del perfil de magnitud alineado | — |
| `s_pairs` (P03) | coincidencia de pares iguales en posiciones homólogas | qué pares |
| `s_halves` (P04) | 1 − abs(ratio_cand − ratio_modelo) | punto de corte |
| `s_round` (P06) | 1 − distancia entre los vectores de redondez | — |
| `s_total`, `s_card`, `s_scale` (P07–P09) | cercanía relativa | — |
| `s_color_bound`, `s_seriation`, `s_cycle` (P12–P14) | similitud de la estructura de color *relativa* | cambios de color en los límites de bloque |

**Contribución de una variable** = `w_j * s_j / sum(w)`. El buscador muestra las contribuciones apiladas por ficha, la tabla de evidencia y el z-score frente al nulo (V1).
