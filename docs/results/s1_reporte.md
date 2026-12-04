# Sesión 1 · Capa de datos y variables intrínsecas por ficha

> Nivel 1. Variables de 05 §9.A calculadas para las 588 fichas del corpus (medium), para el modelo oficial (E1, V-CSV corregido) y para V-Murra (sólo V6). Todavía **no hay similitudes** (S2) ni permutaciones (S3). Todas las cifras de este reporte salen de `src/quipu/report_s1.py`.

## 1. Qué se hizo

| Pieza | Archivo | Contenido |
|---|---|---|
| Capa de datos | `src/quipu/io.py` | `load_corpus` (JOIN 01 §1.4, `ficha_id`, `okr_id`, alias, procedencia, museo); `pendants` (C7, Pitfalls 3–5, subsidiarias agregadas en `sub_n`, `sub_sum`, `desc_n`, `desc_sum`, sin mezclarlas en `total_value`); `load_model` (bloques B01–B12, macro y grupos de la vista, Pitfall 16); `load_model_murra` (concordancia 02 §2, fila por fila en el docstring); `normalize_color`; `quality_flags` (C1, C2). |
| Variables | `src/quipu/features.py` | 11 funciones puras `f_*` (P02, P03, P04, P06, P07, P08/P09, P10, P11, P12–P14, C3, C1). Sólo usan el orden de las filas, así que se pueden recalcular sobre una ficha permutada (V1). El docstring de cada una cita su patrón y sus fuentes. |
| Registro | `src/quipu/registry.py` → `data/processed/registry.json` | 41 variables con descripción, patrón, fuentes, rango, dirección y valor en el modelo, para los controles del buscador (E2). |
| Tests | `src/tests/test_s1.py` | 19 tests y todos pasan. Reproducen 4028; B01–B12; macro; grupos; 96/88/69/27 %; moda 40 (×10); subsidiarias c3 → 20 y c4 → 10; V-Murra = 3938; R19 = 11 de 13; QU0001/KH0002 = 31 cuerdas (14 / 16 / 1); colores; NULL; permutación. |
| Tabla | `data/processed/features_ficha.{parquet,csv}` | 590 filas (588 fichas, el modelo y V-Murra; columna `kind`) × 98 columnas. |

## 2. Decisiones tomadas (S1)

| Decisión | Justificación | Cita |
|---|---|---|
| **Un NULL rompe la adyacencia** en los pares, las rachas y las sumas colgante-colgante. Las banderas `pairs_null_break`, `pp_null_break` y `half_null_inside` marcan dónde pasa. | Vacío ≠ 0: no se inventan pares a través de un hueco. Decisión del equipo en S1, con una bandera para filtrar rápido. | 05 §0.4, Pitfall 6 |
| **Perfil U: dos métodos.** El principal son 3 tramos óptimos (mínima SSE de log10 v, tramos de ≥ 2 cuerdas); el secundario, tercios fijos. | La 05 P02 deja abiertos ambos métodos. Equipo, S1. | 05 P02 |
| **Token de color = patrón completo normalizado** (W:KB ≠ W), recodificado por orden de aparición dentro de la ficha. El color base y los modificadores van en columnas aparte. | Conserva la "bandera" c2/c26 y los 13 cambios de color del modelo. Nunca se comparan códigos absolutos. | N1, N2; 01 §2.3; 03 §3.4 |
| **Pares "grandes": sin umbral absoluto.** La magnitud se mide relativa a la ficha (`pair_mass_share` = peso de los pares sobre el total; `pair_rank_mean` = percentil medio del valor del par). | La unidad del número no es uniforme (personas, parejas, hogares) y puede variar por región. Por eso se comparan proporciones y no valores absolutos. La magnitud absoluta sólo entra por P09 (peso B). | 02 D-13; 05 P09 |
| **Sumas P10:** regla KFG F08 (suma ≥ 11, ≥ 3 sumandos, coincidencia exacta, ventana 250), con los sumandos **pegados** a la cuerda suma y sin saltar NULL. | Es una simplificación de F08: evita la explosión combinatoria y los falsos positivos. | 03 §5 F08, K-P12 |
| **Seriado (P13):** sólo se clasifican los grupos de ≥ 2 cuerdas. | Un grupo de 1 cuerda es trivialmente "bandeado" (KFG). | K-P05 |
| **Huecos y repeticiones de orden** se miden sobre todo el nivel 1 (incluidas T/M/K), como en 01 §3. | Un hueco indica una cuerda ausente en la fuente. Un marcador excluido no es un hueco. | Pitfall 9 |
| **Duplicado QU0137/QU0468:** se queda QU0137 como principal; QU0468 se marca "no evaluable (C2)". | Hay que contar uno solo. | C2, Pitfall 13 |
| **Subsidiarias en `total_sum_with_subs`:** sólo las descendientes (todos los niveles) de los colgantes. | No se mezclan las de las cuerdas T/M. | Pitfall 7 |

## 3. Resultados clave

**Posición del modelo en el corpus** (percentil sobre las fichas con el valor definido; tabla completa en §7):

- **Redondez (P06)**: es lo que más separa al modelo del corpus típico. Percentiles: `pct_mult10` 97,5; `pct_mult20` 99,6; `pct_mult40` 99,6; `pct_mult100` 98,4. Mediana del corpus en `pct_mult10`: 12,5 %.
- **Pares iguales (P03)**: el peso relativo de los pares, `pair_mass_share` = 0,71, está en el percentil 96,1. El conteo `n_equal_adjacent` = 10, en el 89,3. El 9,6 % de las fichas tiene un par al inicio y el 6,7 % al final; el modelo tiene ambos.
- **Perfil U (P02)**: `u_contrast` = 0,64 (percentil 85,7). El 31,4 % de las fichas tiene forma alto-bajo-alto.
- **Bipartición (P04)**: sin el par final, el modelo se parte casi exactamente en 1500 | 1528 (`best_half_split_head` = 0,009, percentil 22,8). Con todo incluido, 0,076 (percentil 67,3).
- **Total (P07)**: `dist_round_1000` = 0,007 (percentil 8,3). Total = 4028 (percentil 73,9).
- **Benford (C3)**: el modelo da 0,57 (percentil 8,3), por debajo del umbral "contable" de KFG (0,6). Es lo esperable con 26 valores redondos (K-P11 avisa de la baja potencia). **No debe usarse para descartar candidatos parecidos al modelo.**
- **Estructura** (P08, P09, P11): con 26 colgantes, mediana 64 y 7 grupos, el modelo queda en percentiles 43, 80 y 57: es "típico".
- **Color (P12–P14)**: el 46 % de los cambios de color caen en límites de grupo OKR (percentil 81,5); el 85 % si se usan los bloques B01–B12 (11 de 13, R19). `frac_seriated` = 1 (percentil 76).
- **V-Murra frente a V-CSV**: en las variables intrínsecas, los cambios más grandes están en `log_range` (1,10 → 1,70, por el 10 colgante), `pct_mult40` (69 → 62 %), `n_pp_sums` (1 → 3) y el corte U.

**Redundancias** (Spearman |ρ| ≥ 0,7 en 500 fichas evaluables; tabla en §7). Recomendación para S2: usar **una variable por grupo** al construir la similitud.

| Grupo redundante | ρ | Variable sugerida |
|---|---|---|
| `n_pp_sums` ~ `pp_sum_rate` | 0,985 | `pp_sum_rate` (normalizada) |
| `total_sum` ~ `dist_round_1000` ~ `dist_round_100` | −0,98 / −0,91 | Ver nota (*) |
| `n_equal_adjacent` ~ `equal_adjacent_rate` ~ `pair_mass_share` ~ `max_run` | 0,82–0,93 | `pair_mass_share` + `equal_pair_at_start/end` |
| `pct_mult10` ~ `pct_mult20` ~ `pct_mult40` | 0,75–0,81 | El vector completo en una sola similitud `s_round` (05 §9.B) |
| `n_pendants` ~ `n_groups` | 0,77 | `n_pendants` (P08); `n_groups` con peso bajo (P11) |
| `color_change_rate` ~ `frac_seriated` | 0,74 | Una sola variable dentro del bloque de color |
| `total_sum` ~ `log_range`, `median_v`, `mode_share` | 0,71–0,72 | Efecto de escala: P09 ya lo captura |

(*) `dist_round_1000` está definida relativa al total. Para totales menores de 500 crece mucho (el múltiplo más cercano es 1000), y por eso hereda la correlación con `total_sum`. En S2 conviene usarla sólo si total ≥ ~500, o combinarla con `dist_round_100`.

**C1 (cobertura)**:
- 588 fichas, de las que **500 son evaluables** (≥ 50 % de valores y no duplicadas) y 323 son evaluables con cobertura fuerte (≥ 80 %).
- **88 no son evaluables**: 85 por cobertura menor del 50 %, 2 por no tener colgantes y 1 por duplicado (lista en §7).
- Entre las evaluables, 117 tienen 20–35 colgantes.
- Las banderas de NULL afectan a una parte grande del corpus: `pairs_null_break` en 141 fichas evaluables y `pp_null_break` en 335. **La regla "NULL rompe" pesa y debe revisarse con la sensibilidad de S2/S3.**

## 4. Discrepancias con 01_datos_corpus.md

Comprobado ficha a ficha contra `docs/kb/sources/corpus_ficha_summary.csv` y las cifras de 01 §0–§4:

- **Coinciden exactamente**:
  - `n_pendants`, `total_sum` y `n_top` en las 588 fichas;
  - `pct_values` (diferencias < 0,06 por redondeo);
  - huecos y repeticiones de orden en las 588;
  - ≥ 50 / 80 / 90 / 100 % de valores = 501 / 324 / 211 / 113;
  - 88 fichas con 20–35 colgantes y ≥ 80 %;
  - 8 fichas con exactamente 26 colgantes;
  - 24 fichas con huecos y 6 con repeticiones.
- **Diferencias de definición o de texto**: H1–H6 en `docs/results/hallazgos_contra_kb.md`. Resumen:
  - la mediana del modelo es 64, no 60;
  - "no empieza en 1" son 2 fichas, no 3;
  - la U óptima corta en c13;
  - el modelo tiene 1 suma colgante-colgante;
  - `n_subs` y `total_sum_with_subs` excluyen las subsidiarias de T/M/X y las huérfanas (17 y 15 fichas);
  - `n_groups` difiere en QU0373, que tiene `recorded_order` repetidos que intercalan grupos: S1 cuenta los tramos contiguos y la KB, los ids distintos.

## 5. Pendiente

- **S2**: similitudes por variable (05 §9.B), P01 (alineamiento), P05 (segmentación óptima contra B01–B12, 5 y 7 bloques) y P15 (cuerdas bandera, que necesitan alineamiento).
- **S3**: nulo por permutación (V1). Las funciones ya aceptan filas permutadas: hay un test de invariancia de los marginales.
- No se implementaron F12 (sumas indexadas), F14 (top cords), F16 ni F17, ni las variables de large (espaciado real, nudos E, lateralidad recto/verso). Están fuera de 05 §9.A.
- La sensibilidad a la regla "NULL rompe" frente a "comprimir" (las banderas permiten medirla).

## 6. Cómo ejecutar

```bash
# desde la raíz del proyecto
PY=C:/Users/LENOVO/AppData/Local/Programs/Python/Python312/python
$PY -I src/quipu/build_features.py                            # -> data/processed/features_ficha.{parquet,csv}, registry.json
$PY -I src/quipu/report_s1.py > data/processed/s1_tablas.md   # tablas de la §7
PYTHONIOENCODING=utf-8 $PY -m pytest src/tests -q             # 19 tests
```

Uso en código: `from quipu import io, features as F; p = io.model_pendants(); F.ficha_features(p)`. En el corpus: `io.pendants(io.load_corpus())` y `groupby("ficha_id")`.

## 7. Tablas generadas (salida de report_s1.py)

## Distribuciones (corpus: todas las fichas con valor definido | evaluables C1)

| Variable | Patrón | n | p5 | p25 | p50 | p75 | p95 | Modelo | Pctl modelo (todas) | Pctl modelo (evaluables) | V-Murra |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `n_pendants` | P08 | 588 | 5 | 15 | 32 | 74 | 219 | 26 | 43.0 | 44.8 | 26 |
| `n_subs` | P08 | 586 | 0 | 0 | 4 | 21.75 | 124.75 | 2 | 40.7 | 39 | 0 |
| `n_top` | C5 | 588 | 0 | 0 | 0 | 0 | 2 | 0 | 46.3 | 46.3 | 0 |
| `pct_values` | C1 | 586 | 14.88 | 63.64 | 82.97 | 94.89 | 100 | 100 | 90.4 | 88.8 | 100 |
| `total_sum` | P07 | 563 | 23.10 | 167 | 717 | 4307 | 50972.40 | 4028 | 73.9 | 73.2 | 3938 |
| `dist_round_1000` | P07 | 563 | 0.00 | 0.04 | 0.39 | 4.99 | 42.30 | 0.007 | 8.3 | 8.5 | 0.016 |
| `dist_round_100` | P07 | 563 | 0.00 | 0.00 | 0.03 | 0.14 | 3.33 | 0.007 | 32.0 | 32.8 | 0.010 |
| `median_v` | P09 | 563 | 2 | 4 | 12 | 43.25 | 681.65 | 64 | 79.8 | 78.6 | 64 |
| `log_range` | P09 | 563 | 0.30 | 1.04 | 1.64 | 2.30 | 3.32 | 1.097 | 26.8 | 26.4 | 1.699 |
| `pct_mult10` | P06 | 563 | 0 | 3.32 | 12.50 | 27.35 | 73.27 | 96.154 | 97.5 | 97.2 | 96.154 |
| `pct_mult20` | P06 | 563 | 0 | 0 | 3.45 | 12.41 | 38.46 | 88.462 | 99.6 | 99.6 | 84.615 |
| `pct_mult40` | P06 | 563 | 0 | 0 | 0 | 3.87 | 17.65 | 69.231 | 99.6 | 99.6 | 61.538 |
| `pct_mult100` | P06 | 563 | 0 | 0 | 0 | 0 | 15.27 | 26.923 | 98.4 | 98.6 | 26.923 |
| `mode_share` | P06 | 563 | 0.05 | 0.12 | 0.20 | 0.33 | 0.65 | 0.385 | 80.6 | 81.6 | 0.308 |
| `n_equal_adjacent` | P03 | 586 | 0 | 0 | 1 | 4 | 18 | 10 | 89.3 | 88.7 | 9 |
| `equal_adjacent_rate` | P03 | 586 | 0 | 0 | 0.06 | 0.18 | 0.58 | 0.400 | 89.8 | 89.1 | 0.360 |
| `pair_mass_share` | P03 | 586 | 0 | 0 | 0.02 | 0.13 | 0.66 | 0.710 | 96.1 | 95.4 | 0.726 |
| `pair_rank_mean` | P03 | 380 | 0.14 | 0.29 | 0.41 | 0.51 | 0.73 | 0.456 | 62.1 | 62.0 | 0.528 |
| `equal_pair_at_start` | P03 | 586 | — | — | 9.6 % sí | — | — | sí | — | 11.0 % sí (evaluables) | sí |
| `equal_pair_at_end` | P03 | 586 | — | — | 6.7 % sí | — | — | sí | — | 7.4 % sí (evaluables) | sí |
| `max_run` | P03 | 586 | 1 | 1 | 2 | 3 | 6 | 4 | 87.6 | 86.4 | 4 |
| `pairs_null_break` | P03 / C1 | 586 | — | — | 28.5 % sí | — | — | no | — | 28.2 % sí (evaluables) | no |
| `u_contrast` | P02 | 523 | -1.61 | -0.79 | -0.31 | 0.30 | 1.10 | 0.644 | 85.7 | 85.9 | 0.476 |
| `u_shape` | P02 | 586 | — | — | 31.4 % sí | — | — | sí | — | 33.2 % sí (evaluables) | sí |
| `u_tert_contrast` | P02 | 523 | -0.91 | -0.30 | -0.10 | 0.04 | 0.39 | 0.102 | 82.4 | 82.1 | 0.105 |
| `best_half_split` | P04 | 562 | 0.00 | 0.01 | 0.04 | 0.11 | 0.48 | 0.076 | 67.3 | 69.7 | 0.072 |
| `best_half_split_head` | P04 | 553 | 0.00 | 0.01 | 0.04 | 0.12 | 0.59 | 0.009 | 22.8 | 24.7 | 0.028 |
| `tail_pair_equal` | P04 | 586 | — | — | 6.7 % sí | — | — | sí | — | 7.4 % sí (evaluables) | sí |
| `n_groups` | P11 | 586 | 1 | 2 | 6 | 11 | 31 | 7 | 57.3 | 57.9 | 7 |
| `group_size_median` | P11 | 585 | 1.50 | 3 | 5 | 9 | 18 | 3 | 20.5 | 20.4 | 3 |
| `n_pp_sums` | P10 | 586 | 0 | 0 | 0 | 0 | 2 | 1 | 86.7 | 84.8 | 3 |
| `pp_sum_rate` | P10 | 586 | 0 | 0 | 0 | 0 | 0.04 | 0.038 | 94.0 | 93 | 0.115 |
| `handedness_R` | P10 / V8 | 119 | 0 | 0 | 0.67 | 1 | 1 | 1 | 77.7 | 77.0 | 0.667 |
| `n_colors_rel` | P12–P14 | 586 | 1 | 3 | 5 | 9 | 19 | 6 | 59.2 | 59.3 | 6 |
| `color_change_rate` | P12 | 576 | 0 | 0.19 | 0.50 | 0.85 | 1 | 0.520 | 51.0 | 50.4 | 0.600 |
| `color_change_at_bound` | P12 | 518 | 0 | 0.08 | 0.20 | 0.37 | 1 | 0.462 | 81.5 | 81.5 | 0.400 |
| `frac_seriated` | P13 | 569 | 0 | 0.43 | 0.94 | 1 | 1 | 1 | 76.2 | 76.2 | 1 |
| `n_color_bands_ge4` | P13 | 586 | 0 | 0 | 1 | 3 | 14 | 2 | 66.9 | 66.7 | 1 |
| `cycle_period` | P14 | 566 | 2 | 2 | 2 | 4 | 8 | 5 | 78.4 | 77.6 | 5 |
| `cycle_lift` | P14 | 566 | -0.05 | 0.04 | 0.14 | 0.32 | 0.56 | 0.154 | 52.8 | 54.3 | 0.171 |
| `benford_cos` | C3 | 563 | 0.50 | 0.77 | 0.88 | 0.94 | 0.97 | 0.574 | 8.3 | 8.4 | 0.643 |

## Correlaciones de Spearman |ρ| ≥ 0,7 (fichas evaluables)

| Variable A | Variable B | ρ | n |
|---|---|---|---|
| `n_pp_sums` | `pp_sum_rate` | +0.985 | 500 |
| `total_sum` | `dist_round_1000` | -0.975 | 500 |
| `n_equal_adjacent` | `max_run` | +0.926 | 500 |
| `equal_adjacent_rate` | `pair_mass_share` | +0.926 | 500 |
| `total_sum` | `dist_round_100` | -0.909 | 500 |
| `equal_adjacent_rate` | `max_run` | +0.887 | 500 |
| `dist_round_1000` | `dist_round_100` | +0.887 | 500 |
| `n_equal_adjacent` | `equal_adjacent_rate` | +0.857 | 500 |
| `pair_mass_share` | `max_run` | +0.827 | 500 |
| `n_equal_adjacent` | `pair_mass_share` | +0.819 | 500 |
| `pct_mult20` | `pct_mult40` | +0.814 | 500 |
| `n_pendants` | `n_groups` | +0.774 | 500 |
| `pct_mult10` | `pct_mult20` | +0.747 | 500 |
| `color_change_rate` | `frac_seriated` | +0.740 | 494 |
| `total_sum` | `log_range` | +0.719 | 500 |
| `total_sum` | `mode_share` | -0.715 | 500 |
| `total_sum` | `median_v` | +0.707 | 500 |
| `dist_round_1000` | `log_range` | -0.706 | 500 |

## C1: cobertura

- Fichas: 588; evaluables (pct_values ≥ 50 y no duplicado): 500; con cobertura fuerte (≥ 80 %): 324; evaluables y fuertes: 323.
- No evaluables: 88

| Ficha | Alias | n colgantes | % valores | Motivo |
|---|---|---|---|---|
| QU0306#1 | UR082 | 44 | 0 | cobertura 0.0% < 50% (C1) |
| QU0294#1 | UR070 | 26 | 0 | cobertura 0.0% < 50% (C1) |
| QU0295#1 | UR071 | 26 | 0 | cobertura 0.0% < 50% (C1) |
| QU0583#1 | QU010 | 45 | 0 | cobertura 0.0% < 50% (C1) |
| QU0382#1 | UR158 | 17 | 0 | cobertura 0.0% < 50% (C1) |
| QU0402#1 | UR179 | 18 | 0 | cobertura 0.0% < 50% (C1) |
| QU0408#1 | UR185 | 4 | 0 | cobertura 0.0% < 50% (C1) |
| QU0439#1 | UR216 | 32 | 0 | cobertura 0.0% < 50% (C1) |
| QU0542#1 | PE025 | 55 | 0 | cobertura 0.0% < 50% (C1) |
| QU0543#1 | PE026 | 17 | 0 | cobertura 0.0% < 50% (C1) |
| QU0545#1 | PE028 | 10 | 0 | cobertura 0.0% < 50% (C1) |
| QU0563#1 | PE048 | 8 | 0 | cobertura 0.0% < 50% (C1) |
| QU0574#1 | QU001 | 32 | 0 | cobertura 0.0% < 50% (C1) |
| QU0578#1 | QU005 | 57 | 0 | cobertura 0.0% < 50% (C1) |
| QU0579#1 | QU006 | 18 | 0 | cobertura 0.0% < 50% (C1) |
| QU0580#1 | QU007 | 89 | 0 | cobertura 0.0% < 50% (C1) |
| QU0581#1 | QU008 | 21 | 0 | cobertura 0.0% < 50% (C1) |
| QU0582#1 | QU009 | 159 | 0 | cobertura 0.0% < 50% (C1) |
| QU0202#1 | AS190 | 101 | 0 | cobertura 0.0% < 50% (C1) |
| QU0123#1 | AS112 | 39 | 0 | cobertura 0.0% < 50% (C1) |
| QU0584#1 | QU011 | 119 | 0 | cobertura 0.0% < 50% (C1) |
| QU0025#1 | AS025 | 2 | 0 | cobertura 0.0% < 50% (C1) |
| QU0091#1 | AS081 | 5 | 0 | cobertura 0.0% < 50% (C1) |
| QU0268#1 | UR046 | 75 | 6.7 | cobertura 6.7% < 50% (C1) |
| QU0577#1 | QU004 | 58 | 6.9 | cobertura 6.9% < 50% (C1) |
| QU0132#1 | UR1121;AS121 | 280 | 7.1 | cobertura 7.1% < 50% (C1) |
| QU0081#1 | AS071 | 251 | 7.6 | cobertura 7.6% < 50% (C1) |
| QU0556#1 | PE042 | 53 | 9.4 | cobertura 9.4% < 50% (C1) |
| QU0095#1 | AS085 | 42 | 11.9 | cobertura 11.9% < 50% (C1) |
| QU0564#1 | PE049 | 7 | 14.3 | cobertura 14.3% < 50% (C1) |
| QU0403#1 | UR180 | 12 | 16.7 | cobertura 16.7% < 50% (C1) |
| QU0042#1 | AS035A | 16 | 18.8 | cobertura 18.8% < 50% (C1) |
| QU0079#1 | AS069 | 1404 | 19.2 | cobertura 19.2% < 50% (C1) |
| QU0553#1 | PE038 | 30 | 20 | cobertura 20.0% < 50% (C1) |
| QU0331#1 | UR109 | 10 | 20 | cobertura 20.0% < 50% (C1) |
| QU0363#1 | UR139 | 102 | 20.6 | cobertura 20.6% < 50% (C1) |
| QU0348#1 | UR124 | 43 | 20.9 | cobertura 20.9% < 50% (C1) |
| QU0083#1 | AS073 | 25 | 24 | cobertura 24.0% < 50% (C1) |
| QU0394#1 | UR171 | 40 | 25 | cobertura 25.0% < 50% (C1) |
| QU0301#1 | UR077 | 12 | 25 | cobertura 25.0% < 50% (C1) |
| QU0453#1 | UR231 | 864 | 26.2 | cobertura 26.2% < 50% (C1) |
| QU0214#1 | AS202 | 30 | 26.7 | cobertura 26.7% < 50% (C1) |
| QU0264#1 | UR040 | 33 | 27.3 | cobertura 27.3% < 50% (C1) |
| QU0495#1 | UR273A | 78 | 28.2 | cobertura 28.2% < 50% (C1) |
| QU0077#1 | AS067 | 140 | 28.6 | cobertura 28.6% < 50% (C1) |
| QU0282#1 | UR058B | 48 | 29.2 | cobertura 29.2% < 50% (C1) |
| QU0496#1 | UR273B | 109 | 29.4 | cobertura 29.4% < 50% (C1) |
| QU0178#1 | UR1166;AS166 | 222 | 30.2 | cobertura 30.2% < 50% (C1) |
| QU0067#1 | UR1057;AS057 | 517 | 30.8 | cobertura 30.8% < 50% (C1) |
| QU0215#1 | AS203 | 37 | 32.4 | cobertura 32.4% < 50% (C1) |
| QU0532#1 | PE015 | 9 | 33.3 | cobertura 33.3% < 50% (C1) |
| QU0034#1 | UR1033A;AS033A | 12 | 33.3 | cobertura 33.3% < 50% (C1) |
| QU0040#1 | UR1033G;AS033G | 9 | 33.3 | cobertura 33.3% < 50% (C1) |
| QU0099#1 | AS089 | 27 | 33.3 | cobertura 33.3% < 50% (C1) |
| QU0305#1 | UR081 | 6 | 33.3 | cobertura 33.3% < 50% (C1) |
| QU0012#1 | AS012 | 85 | 35.3 | cobertura 35.3% < 50% (C1) |
| QU0033#1 | UR1032;AS032 | 410 | 36.3 | cobertura 36.3% < 50% (C1) |
| QU0080#1 | AS070;UR035 | 88 | 36.4 | cobertura 36.4% < 50% (C1) |
| QU0084#1 | AS074 | 93 | 36.6 | cobertura 36.6% < 50% (C1) |
| QU0351#1 | UR128 | 41 | 36.6 | cobertura 36.6% < 50% (C1) |
| QU0433#1 | UR210 | 69 | 37.7 | cobertura 37.7% < 50% (C1) |
| QU0060#1 | AS050 | 313 | 37.7 | cobertura 37.7% < 50% (C1) |
| QU0334#1 | UR114 | 219 | 38.8 | cobertura 38.8% < 50% (C1) |
| QU0009#1 | AS009 | 28 | 39.3 | cobertura 39.3% < 50% (C1) |
| QU0335#1 | UR115;UR126 | 28 | 39.3 | cobertura 39.3% < 50% (C1) |
| QU0075#2 | AS065 | 5 | 40 | cobertura 40.0% < 50% (C1) |
| QU0460#1 | UR239 | 50 | 40 | cobertura 40.0% < 50% (C1) |
| QU0321#1 | UR098 | 5 | 40 | cobertura 40.0% < 50% (C1) |
| QU0320#1 | UR097 | 80 | 40 | cobertura 40.0% < 50% (C1) |
| QU0562#1 | PE047 | 29 | 41.4 | cobertura 41.4% < 50% (C1) |
| QU0188#1 | UR1176;AS176 | 219 | 41.6 | cobertura 41.6% < 50% (C1) |
| QU0332#1 | UR111 | 149 | 43.6 | cobertura 43.6% < 50% (C1) |
| QU0019#1 | AS019 | 9 | 44.4 | cobertura 44.4% < 50% (C1) |
| QU0013#1 | AS013 | 89 | 44.9 | cobertura 44.9% < 50% (C1) |
| QU0108#1 | UR1098;AS098 | 80 | 45 | cobertura 45.0% < 50% (C1) |
| QU0536#1 | PE019 | 22 | 45.5 | cobertura 45.5% < 50% (C1) |
| QU0559#1 | PE045 | 48 | 45.8 | cobertura 45.8% < 50% (C1) |
| QU0230#1 | UR001 | 388 | 45.9 | cobertura 45.9% < 50% (C1) |
| QU0248#1 | UR019 | 13 | 46.2 | cobertura 46.2% < 50% (C1) |
| QU0125#1 | UR1114;AS114 | 339 | 46.3 | cobertura 46.3% < 50% (C1) |
| QU0068#1 | UR1058;AS058 | 38 | 47.4 | cobertura 47.4% < 50% (C1) |
| QU0415#1 | UR192 | 57 | 47.4 | cobertura 47.4% < 50% (C1) |
| QU0140#1 | AS128 | 269 | 48.3 | cobertura 48.3% < 50% (C1) |
| QU0371#1 | UR147 | 43 | 48.8 | cobertura 48.8% < 50% (C1) |
| QU0232#1 | UR003 | 279 | 49.5 | cobertura 49.5% < 50% (C1) |
| QU0468#1 | UR247 | 15 | 100 | duplicado de QU0137#1 (C2) |
| QU0082#1 | AS072 | 0 | — | sin colgantes |
| QU0194#2 | AS182 | 0 | — | sin colgantes |

## C2: fichas con advertencia

| Ficha | Alias | Evaluable | Nota |
|---|---|---|---|
| QU0071#1 | AS061 | sí | 5 subsidiarias huérfanas [D-09] |
| QU0079#1 | AS069 | no | Datos sospechosos según KFG [K-28] |
| QU0080#1 | AS070;UR035 | no | Espaciado no interpretable: el museo movió colgantes (KH0083) [D-12]; 3 subsidiarias huérfanas [D-09] |
| QU0081#1 | AS071 | no | Datos sospechosos según KFG [K-28] |
| QU0105#1 | UR1095;AS095;N004 | sí | La llave decimal no aplica (KH0108) [D-12] |
| QU0232#1 | UR003 | no | 8 subsidiarias huérfanas [D-09] |
| QU0265#1 | UR041 | sí | Nota de la fuente: 'prob. made up' (¿falso?) [D-12] |
| QU0468#1 | UR247 | no | duplicado de QU0137#1 |
| QU0484#1 | UR263 | sí | Fragmento 1 registrado con orden invertido (KH0499) [D-12] |
| QU0566#1 | PE051A | sí | La llave decimal inca no aplica (KH0581) [D-12] |
| QU0569#1 | PE053 | sí | La llave decimal inca no aplica (KH0584) [D-12] |
| QU0570#1 | PE054 | sí | La llave decimal inca no aplica (KH0585) [D-12] |

## Banderas de NULL en secuencias (decisión S1)

- `pairs_null_break`: 167 fichas (141 evaluables).
- `pp_null_break`: 387 fichas (335 evaluables).
- `half_null_inside`: 473 fichas (388 evaluables).

- Fichas con huecos de orden: 24; con repeticiones: 6; que no empiezan en 1: 2.
