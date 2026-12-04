# Diccionario de datos · variables consideradas y descartadas

> Para entender **qué mide cada variable, de dónde sale, si entra al puntaje y por qué se descartó** cuando no entra. Cubre las sesiones S1 (variables intrínsecas) y S2 (similitudes contra el modelo, scores y exportación al visor). Las citas P#/N#/C#/V# son de `docs/kb/05_catalogo_patrones.md`; R#/T# de `02_modelo_huanuco.md`; K-/L-/D- de 03/04/01.

## 0. Cómo leer este documento

Hay **tres capas** (05 §2.1, decisión E2) y una cuarta para el visor:

| Capa | Qué es | Dónde está | ¿Depende del modelo? |
|---|---|---|---|
| 1. Variables intrínsecas `X_f` | Describen una ficha sola (conteos, redondez, pares, color relativo…) | `data/processed/features_ficha.parquet` (98 columnas), metadatos en `registry.json` | No |
| 2. Similitudes `s_fj` ∈ [0, 1] | Cuánto se parece la ficha al modelo **en una sola variable**, con su evidencia | `similarities.parquet` (largo, con evidencia JSON), `similarity_matrix.parquet` (ancho) | Sí (modelo oficial V-CSV, E1) |
| 3. Score `S_f` y contribuciones | `S_f = Σ w_j·s_fj / Σ w_j`; contribución = `w_j·s_fj / Σ w_j` | `scores.parquet` | Sí |
| 4. Exportación al visor | Paquete `combined_neighbors` grupo↔grupo y ranking ficha↔modelo | `data/processed/front/` | Mixto (ver §5) |

Estados usados en las tablas:

- **PUNTAJE**: entra a `S_f` con peso por defecto > 0.
- **FILTRO**: se muestra y se puede filtrar en el buscador, pero no puntúa (puertas C1–C4 o descriptores).
- **EVIDENCIA**: se guarda para explicar una similitud; no puntúa por sí sola.
- **DESCARTADA**: no se usa; se indica el motivo (ruido N#, redundancia, baja potencia o falta de datos).

Unidad de análisis: la **ficha** = (`quipu_id`, `record_index`), escrita `QU0124#1` en este proyecto y `QU0124:1` en el visor. Colgantes = `okr_level = 1` y clasificación ∉ {T, TPA, M, K, X}, ordenados por `recorded_order, cord_id` (C7). **NULL ≠ 0** en todo el proyecto (05 §0.4).

---

## 1. Capa 1 · Variables intrínsecas por ficha (S1, 05 §9.A)

### 1.1 Cardinalidad, cobertura y calidad

| Variable | Qué mide | Patrón | Estado | Motivo / uso |
|---|---|---|---|---|
| `n_pendants` | Nº de colgantes | P08 | FILTRO (+ base de `s_card`) | Filtro blando 20–35; el modelo tiene 26 |
| `n_valued`, `pct_values` | Colgantes con valor y su % | C1 | FILTRO | ≥ 50 % evaluable; ≥ 80 % cobertura fuerte |
| `n_subs`, `desc_n`, `total_sum_with_subs` | Subsidiarias de los colgantes | P08 (R2) | DESCARTADA del puntaje | R2 es "débil": en el testimonio 10 y 20 son colgantes, no subsidiarias (02 D-02) |
| `n_top` | Cuerdas superiores | C5 | FILTRO | Sólo el 28 % de los top cords son sumas (L-P05): bonus menor, no se exige |
| `order_gaps`, `order_dups`, `order_not_from_1` | Huecos/repeticiones del orden | C1 (Pitfall 9) | FILTRO | Un hueco = cuerda ausente en la fuente |
| `n_orphans` | Subsidiarias sin padre | C2 | FILTRO | Advertencia de calidad |
| `evaluable`, `strong_coverage`, `not_evaluable_reason` | Puerta C1 | C1 | FILTRO | 500 evaluables, 88 no (lista en `s1_reporte.md` §7) |
| `is_duplicate_of`, `suspicious_note` | Puerta C2 | C2 | FILTRO | QU0468 = duplicado de QU0137; QU0265 "prob. made up", etc. |
| `provenance`, `museum`, `alias`, `okr_id` | Contexto | C4 | FILTRO | **No se filtra por procedencia**, sólo se describe (C4) |

### 1.2 Totales y magnitud

| Variable | Qué mide | Patrón | Estado | Motivo / uso |
|---|---|---|---|---|
| `total_sum` | Σ de valores (cota inferior si hay NULL) | P07 | FILTRO (+ base de `s_total`) | Modelo 4028 |
| `dist_round_1000` | Distancia relativa a k·1000 | P07 | DESCARTADA → sustituida por `s_total` | Se infla con totales < 500 (correlación −0,98 con `total_sum`, S1) |
| `dist_round_100` | Distancia relativa a k·100 | P07 | DESCARTADA → dentro de `s_total` | Redundante con la anterior (ρ 0,89) |
| `median_v` | Mediana de valores | P09 | FILTRO (+ `s_scale`) | Modelo 64 (H1: la KB dice 60) |
| `log_range` | log10(máx/mín) | P09 | EVIDENCIA (+ `s_scale`) | Modelo 1,10 |
| `mean_v`, `max_v` | Media y máximo | P09 | DESCARTADA | Redundantes con mediana y rango |

### 1.3 Redondez y unidad modal

| Variable | Qué mide | Patrón | Estado | Motivo / uso |
|---|---|---|---|---|
| `pct_mult10/20/40/100` | % de valores múltiplos de k | P06 | PUNTAJE vía `s_round` (vector completo) | Muy correlacionadas entre sí (ρ 0,75–0,81): se usan juntas en una sola similitud |
| `mode_v`, `mode_count`, `mode_share` | Moda y su peso | P06 (R5) | EVIDENCIA | El valor modal absoluto (40) no se compara entre quipus: depende de la unidad (D-13) |
| `n_distinct_values` | Nº de valores distintos | — | DESCARTADA | Sin respaldo en las fuentes |

### 1.4 Pares, perfil y bipartición (secuencia)

| Variable | Qué mide | Patrón | Estado | Motivo / uso |
|---|---|---|---|---|
| `pair_mass_share` | Peso de las cuerdas en pares iguales | P03 | FILTRO | Representante del grupo redundante de pares (S1) |
| `n_equal_adjacent`, `equal_adjacent_rate`, `max_run` | Conteos de pares / rachas | P03 | DESCARTADA del puntaje | Redundantes con `pair_mass_share` (ρ 0,82–0,93); la similitud usa posiciones (`s_pairs`) |
| `pos_equal_adjacent` | Posiciones de los pares | P03 | EVIDENCIA (de `s_pairs`) | |
| `equal_pair_at_start`, `equal_pair_at_end` | Par en c1–2 / en las dos últimas | P03 (R7, R8) | FILTRO | El par final entra en `s_halves` |
| `pair_rank_mean` | Percentil medio del valor de los pares | P03 | FILTRO | Indefinida en 206 fichas sin pares |
| `pairs_null_break` | Un NULL rompió un par | P03 / C1 | FILTRO | Decisión S1 "NULL rompe"; afecta a 141 evaluables |
| `u_contrast`, `u_shape`, `u_cuts` | Perfil U por 3 tramos óptimos | P02 | FILTRO / EVIDENCIA | La similitud usa el perfil en 10 tramos (`s_profile`), independiente de los bloques |
| `u_tert_contrast` | Perfil U por tercios fijos | P02 | DESCARTADA | Método secundario (S1) |
| `best_half_split`, `half_cut`, `half_ratio` | Bipartición contigua completa | P04 | EVIDENCIA | Poco discriminante (casi todo khipu se parte bien en dos) |
| `best_half_split_head`, `tail_pair_equal` | Bipartición sin el par final; par final igual | P04 (R8, R11) | PUNTAJE vía `s_halves` | |
| `half_null_inside` | Hay NULL en la secuencia | P04 / C1 | FILTRO | |

### 1.5 Grupos y aritmética interna

| Variable | Qué mide | Patrón | Estado | Motivo / uso |
|---|---|---|---|---|
| `n_groups`, `group_sizes`, `group_size_median` | Grupos OKR | P11 | FILTRO (no puntúa) | Los grupos del modelo son ilustrativos (N5, Pitfall 16); ρ 0,77 con `n_pendants` |
| `n_pp_sums`, `pp_sum_rate`, `pp_sums_evidence` | Sumas colgante-colgante (F08) | P10 | FILTRO (tipológico) | "No son requisito: el modelo casi no las tiene" (05 P10) |
| `handedness_R` | Lateralidad de las sumas | P10 / V8 | DESCARTADA (opcional V8) | Sólo definida en 119 fichas |
| `pp_null_break` | Un NULL rompió una suma | P10 / C1 | FILTRO | |

### 1.6 Color relativo (siempre recodificado dentro de la ficha)

| Variable | Qué mide | Patrón | Estado | Motivo / uso |
|---|---|---|---|---|
| `color_change_at_bound` | Cambios de color en límites de grupo OKR | P12 | EVIDENCIA | `s_color_bound` usa los límites de la segmentación B01–B12 |
| `frac_seriated` | Grupos seriados | P13 | PUNTAJE vía `s_seriation` | |
| `n_color_bands_ge4` | Bandas monocromas ≥ 4 | P13 | FILTRO | Sugiere padrón de individuos (K-P22) |
| `cycle_period`, `cycle_score`, `cycle_lift` | Ciclo de color | P14 | PUNTAJE vía `s_cycle` (lift) | |
| `color_change_rate` | Cambios de color entre vecinos | P12 | DESCARTADA | Redundante con `frac_seriated` (ρ 0,74) |
| `n_colors_rel` | Nº de colores distintos | — | DESCARTADA como similitud | **N2**: "a terrible predictor" (K-39). Sólo descriptivo |
| `color_coverage` | % de colgantes con color | C1 | FILTRO | |

### 1.7 Tipo de khipu

| Variable | Qué mide | Patrón | Estado | Motivo / uso |
|---|---|---|---|---|
| `benford_cos`, `benford_n` | Firma contable | C3 | FILTRO (`C3_contable` ≥ 0,6) | **No descarta**: el modelo da 0,57 (26 valores redondos; K-P11 avisa de baja potencia) |

---

## 2. Capa 2 · Similitudes contra el modelo (S2, 05 §9.B) · `src/quipu/similarity.py`

Todas en [0, 1]; 1 = igual al modelo en esa variable; **NaN = no evaluable** (vale 0 en `S_f` y se cuenta en `n_missing`). Pesos por defecto: A = 1, B = 0,5, Cr = 0,25 (05 §2.1).

| Variable | Patrón | Peso | ¿Orden? | Cálculo | Evidencia guardada | Notas S2 |
|---|---|---|---|---|---|---|
| `s_align` | P01 | 1 (A) | sí | Smith-Waterman local sobre valores absolutos; match +1 dentro de ±25 % (T9), cae a −1 en ×2,5; gap −0,25 (T15); NULL = 0 (no evaluado); directo e inverso (F23); /26 (modelo contra sí mismo) | pares cuerda↔cuerda con bloque B## y servicio, tramo, cobertura, dirección | Detecta el 6/8 de los pares conocidos (V4) |
| `s_align_rel` | P01 | 0,5 (B) | sí | Igual, con el candidato reescalado a la mediana del modelo | ídem + `scale_factor` | **Exploratorio** (D-13, T3: la unidad puede variar). ρ 0,77 con el tamaño |
| `s_blocks12` | P05 | 1 (A) | sí | Segmentación contigua óptima (programación dinámica, orden fijo) en 12 bloques B01–B12; s = 1 − L1/2 | por bloque: cuerdas, suma (`≥ x (n de m)` si hay NULL), proporción, la del modelo y la diferencia | Referencia principal (E3). **Sesgo de tamaño** (ρ 0,69 con `n_pendants`) |
| `s_blocks5` | P05 | 0,5 | sí | Ídem con 5 macrobloques | ídem | **Redundante** con `s_blocks12` (ρ 0,87) |
| `s_blocks7` | P05/P11 | 0,5 | sí | Ídem con los 7 grupos del modelo | ídem | **Redundante** (ρ 0,94 con `s_blocks12`) |
| `s_profile` | P02 | 1 (A) | sí | Pearson del perfil log10 en 10 tramos de igual ancho; s = (r + 1)/2 | perfiles candidato y modelo, r | Independiente del tamaño (ρ 0,05) |
| `s_pairs` | P03 | 1 (A) | sí | Pares iguales en posición relativa homóloga (±1,5 cuerdas del modelo), F1 | pares emparejados | |
| `s_halves` | P04 | 1 (A) | sí | Media de: balance inicial/central (±10 %) y par final igual con peso ≈ 1000/4028 | corte, ratio, peso del par final | |
| `s_round` | P06 | 1 (A) | no | 1 − media |pct_c − pct_m|/100 en múltiplos de 10/20/40/100 | vectores y diferencias, moda | Control de V7: no cae al barajar |
| `s_total` | P07 | 0,5 (B) | no | Cercanía a k·1000 (o k·100 si Σ < 500); pleno ±5 %, 0 en ±15 % | total (`≥` si hay NULL), múltiplo, distancia | Sustituye a `dist_round_*` |
| `s_card` | P08 | 0,5 (B) | no | Pleno si n ∈ [≈23, 29]; cae a 0 al doble/mitad | n | Mediana del corpus = 0 (casi nadie tiene ~26) |
| `s_scale` | P09 | 0,5 (B) | no | Media de cercanías de log10(mediana) y de `log_range` | medianas y rangos | |
| `s_color_bound` | P12 | 0,25 (Cr) | sí | 1 − |f_c − 11/13|, f = cambios de color en límites B01–B12 | nº de cambios, en límite, cuerdas | **Sesgo de tamaño** (ρ −0,85) |
| `s_seriation` | P13 | 0,25 (Cr) | sí | = `frac_seriated` (el modelo es seriado) | grupos evaluados, bandas | |
| `s_cycle` | P14 | 0,25 (Cr) | sí | 1 − |lift_c − lift_m|/0,5 | periodo y lift | |

**No implementadas todavía:** `s_flag` (P15, cuerdas "bandera" c2 = c26 en color; necesita el alineamiento y es débil, R21), y las variables de la edición *large* (espaciado real, nudos E, recto/verso).

---

## 3. Capa 3 · Score y puertas (`src/quipu/scoring.py`, `scores.parquet`)

| Campo | Qué es |
|---|---|
| `S_f` | Similitud total con los pesos por defecto (`scoring.DEFAULT_WEIGHTS`) |
| `contrib_<var>` | `w·s/Σw`; la suma de las contribuciones es `S_f` |
| `n_missing` | Nº de variables no evaluables (NaN → 0) |
| `suman` / `restan` | Hasta 5 variables por encima / por debajo de la mediana del corpus evaluable, ordenadas por `w·|s − mediana|` |
| `C1_evaluable`, `C1_fuerte` | Puerta de cobertura (≥ 50 % / ≥ 80 %) |
| `C2_advertencia` | Duplicado o pieza sospechosa |
| `C3_contable` | `benford_cos ≥ 0,6` (informativa, no descarta) |
| `C4_procedencia` | Texto de procedencia (sólo descripción) |
| `rank` | Orden por `S_f` entre las 500 fichas evaluables del corpus (derivado, E2) |
| `kind` | `corpus`, `model` (QU1001#1) o `model_murra` (QU1001#murra, sólo V6) |

Pesos alternativos para sensibilidad (`scoring.ALT_WEIGHTS`): `solo_orden`, `solo_bloques`, `sin_color`, `iguales`, `solo_A`.

---

## 4. Ruido: lo que NUNCA entra (05 §3)

| ID | Atributo descartado | Por qué |
|---|---|---|
| N1 | Código de color absoluto (W = W entre quipus) | El color es local; sólo se usa recodificado por orden de aparición |
| N2 | Nº de colores como similitud | "A terrible predictor" de duplicados (K-39) |
| N3 | Reglas color → valor | Refutadas salvo casos aislados |
| N4 | Torsión S/Z, recto/verso | Confundidas con la colección o el registrador |
| N5 | `group_spacing_cm` del modelo | Ilustrativo |
| N6 | `okr_knot_cluster.TOTAL_VALUE` | Vale siempre 0 |
| N7 | El "0" de Ascher en cuerdas sin nudos | El OKR usa NULL; no se imputa 0 |
| N8 | Diferencia colgante − subsidiaria = vecino | "Statistical fluke" (KFG) |
| N9 | El código literal `W:KB` | Lo que importa es el concepto (mezcla), no el código |

---

## 5. Variables para el buscador visual y correspondencia con el visor React

### 5.1 Recomendación para el buscador (E2)

| Control del buscador | Variables | Tipo de control |
|---|---|---|
| **Filtros** (antes de rankear) | `C1_evaluable`, `C1_fuerte`, `C2_advertencia`, `C3_contable`, `C4_procedencia`, `n_pendants`, `pct_values`, `total_sum`, `median_v` | casillas y deslizadores de rango |
| **Pesos núcleo (A)** | `s_align`, `s_blocks12`, `s_profile`, `s_pairs`, `s_halves`, `s_round` | deslizador 0–1, por defecto 1 |
| **Pesos de apoyo (B)** | `s_total`, `s_card`, `s_scale`, `s_align_rel` | por defecto 0,5 |
| **Pesos de color (Cr)** | `s_color_bound`, `s_seriation`, `s_cycle` | por defecto 0,25 |
| **Niveles de bloque** | `s_blocks5`, `s_blocks7` | un solo control "niveles alternativos" (son redundantes con `s_blocks12`) |
| **Evidencia al hacer clic** | tabla de alineamiento (`s_align`) y tabla B01–B12 (`s_blocks12`) | panel de detalle |

El recálculo es instantáneo: las `s_fj` están precalculadas en `similarity_matrix.parquet` y `scoring.combine` sólo multiplica una matriz de 588 × 15.

### 5.2 Qué consume hoy el visor (contrato `docs/kb/esquema_de_outputs_para_el_front.md`)

El visor compara **grupo contra grupo** (`<record_key>:G<n>`), no ficha contra modelo. Lee 5 métricas por grupo: `combined`, `knots`, `branch`, `shape`, `color` (6 primeros vecinos, `pct = 1 − distance`).

| Métrica del visor | ¿La generamos? | Variables nuestras que usa | Motivo |
|---|---|---|---|
| `combined_neighbors` | **Sí, reemplazada** (fase 1) | orden tolerante T9 (P01/P02, w 1), patrón de pares iguales (P03, w 1), redondez (P06, w 1), escala (P09, w 0,5), color relativo (P12/P13, w 0,25) | Es la métrica por defecto del visor y la única que podemos llenar con nuestras variables explicables |
| `shape_neighbors` | No (se conserva) | — | Ya es L2 de proporciones ordenadas; la etiqueta del visor dice "L2", no conviene cambiar su escala |
| `knot_neighbors` | No (se conserva) | — | Nudos S/L/E, posiciones en cm y torsión vienen de la edición *large*; nuestro análisis usa *medium* (C7) y N4 los marca como ruido para similitud |
| `branch_neighbors` | No (se conserva) | — | Estructura de subsidiarias: R2 es débil para el modelo |
| `color_neighbors` | No (se conserva) | — | Usa coincidencias de color exactas ("paleta local"): contradice N1 si se usara para puntuar; el visor lo muestra aparte |
| `distribution_neighbors` | No (se conserva) | — | No lo lee el servidor |

Campos de evidencia que añadimos en cada vecino de `combined_neighbors` (el servidor los pasa tal cual al React; el React actual sólo muestra `distance` y `shape_distance`):

| Campo | Qué es |
|---|---|
| `order_distance` | 1 − similitud media por posición de las proporciones (pleno dentro de ±25 %, T9) |
| `pairs_distance` | Hamming del patrón "vecino igual / distinto" (NULL = 0,5) |
| `round_distance` | L1 medio de la fracción de múltiplos de 10/20/40/100 |
| `scale_distance` | |Δlog10 mediana| / 2 |
| `color_distance` | Hamming del color recodificado por orden de aparición (nunca códigos, N1) |
| `shape_distance` | L2 de proporciones (sólo si ambos grupos están completos), misma escala que el visor |
| `total_ratio` | Total del vecino / total del grupo consultado |
| `huanuco_score`, `huanuco_rank` | `S_f` y puesto de la ficha del vecino frente al modelo (puente con la capa 3) |

### 5.3 Lo que no coincide (para la fase 2)

| Nuestro análisis tiene… | El visor no lo muestra porque… | Salida preparada |
|---|---|---|
| Ranking ficha contra modelo (`S_f`, 15 `s_j`, contribuciones, `suman`/`restan`, puertas C1–C4) | La página Huánuco calcula su propio ranking en el servidor (`visualization/quipu_renderer/huanuco.py`) por grupos del mismo tamaño | `data/processed/front/huanuco-ranking.json` (no la lee nadie todavía) |
| Bloques B01–B12 (E3) y la tabla de bloques por ficha | El visor usa los 7 grupos del modelo | Evidencia `s_blocks12` en `huanuco-ranking.json` (top 50) |
| Alineamiento cuerda a cuerda con tramo desplazado | El visor compara grupos de igual tamaño, posición a posición | Evidencia `s_align` en `huanuco-ranking.json` (top 50) |
| Pesos ajustables | El React no tiene controles de pesos | `similarity_matrix.parquet` + `scoring.combine` |

| El visor tiene… | Nuestro análisis no lo usa porque… |
|---|---|
| Nudos, torsión, posiciones en cm (*large*) | Fuera de 05 §9.A; N4 para torsión |
| Estructura de ramas | R2 débil |
| Color exacto Ascher/RGB | N1 |
| Wasserstein de distribución | No está en el catálogo de patrones (P06 cubre la distribución de forma explicable) |
