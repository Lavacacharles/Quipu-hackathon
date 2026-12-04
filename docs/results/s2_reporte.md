# Sesión 2 · Similitud explicable por variable, contribuciones, ranking y exportación al visor

> Nivel 1. Para cada ficha se calcula la similitud con el modelo oficial (V-CSV corregido, E1) **por variable** (05 §9.B), con su evidencia, y la contribución de cada variable a `S_f` (E2). El ranking es un derivado. **No se afirma significancia estadística**: eso es la sesión 3 (V1, V2). Todas las cifras salen de `src/quipu/report_s2.py` (tablas completas en §10).

## 1. Qué se hizo

| Pieza | Archivo | Contenido |
|---|---|---|
| Similitudes | `src/quipu/similarity.py` | 15 funciones `s_*` (P01–P09, P12–P14), cada una devuelve `{"s", "evidence"}`. Smith-Waterman tolerante (T9, T15) en ambas direcciones; segmentación óptima por programación dinámica en 12 / 5 / 7 bloques; `align_local` khipu contra khipu (V4). |
| Combinación | `src/quipu/scoring.py` | `combine(S, weights)` → `S_f`, contribuciones, `suman` / `restan` respecto de la mediana del corpus; pesos por defecto A = 1, B = 0,5, Cr = 0,25; 5 juegos de pesos alternativos; puertas C1–C4 como banderas. Recalcular 588 fichas con otros pesos es una operación matricial (milisegundos). |
| Cálculo | `src/quipu/build_similarity.py` | Recorre las 586 fichas con colgantes + modelo + V-Murra (≈ 10 s). |
| Exportación al visor | `src/quipu/front_export.py` | Reemplaza `combined_neighbors` en una copia de `group-patterns.json` y genera `huanuco-ranking.json` (fase 2). Verifica el contrato. |
| Reporte | `src/quipu/report_s2.py` | Tablas de §10 y `docs/results/img/s2_contribuciones_top20.svg`. |
| Tests | `src/tests/test_s2.py` | 8 tests nuevos (V7, V6, T9, DP de bloques, combinación, distancias de grupo). **27 de 27 pasan** (19 de S1 + 8). |
| Diccionario | `docs/results/diccionario_de_datos.md` | Todas las variables: usadas, filtros, evidencia y descartadas, con motivo; correspondencia con el visor. |

Salidas en `data/processed/`: `similarities.parquet` (largo, 8820 filas = 588 × 15, con evidencia JSON), `similarity_matrix.parquet` (ancho), `scores.parquet`, `s2_tablas.md`, y `front/group-patterns.json` + `front/huanuco-ranking.json`.

## 2. Decisiones tomadas (S2)

| Decisión | Justificación | Cita |
|---|---|---|
| Match del alineamiento: +1 dentro de ±25 %, lineal hasta −1 en ×2,5; gap −0,25; NULL = 0 | Tolerancia declarada a priori; huecos baratos porque la lista del escribano puede estar incompleta | T9, T15 (02 §6); 04 §4.1 |
| `s_align` en valores absolutos; `s_align_rel` (reescalado a la mediana) como variable aparte con peso B | La tolerancia T9 habla de cuotas individuales; la unidad puede variar (personas / hogares), por eso se ofrece la versión relativa como exploratoria | P01; D-13; T3 |
| Normalización de `s_align` por el autopuntaje del modelo (26) | Especificación de 05 §9.B | 05 §9.B |
| Segmentación en bloques **no vacíos que cubren toda la ficha**; NaN si hay menos cuerdas que bloques | Proporciones respecto del total (pista de los organizadores); sin inventar bloques vacíos | P05, E3 |
| Peso de P05 repartido: `s_blocks12` = 1, `s_blocks5` = `s_blocks7` = 0,5 | Es un solo patrón con tres niveles de agregación; evita contarlo tres veces | 05 §2.1, E3 |
| `s_profile` con 10 tramos de igual ancho, no con la segmentación de bloques | Que sea evidencia independiente de P05 | P02; 04 §4.1 (evidencias independientes) |
| `s_pairs` por posición relativa (±1,5 cuerdas del modelo) y F1 | "Coincidencia de pares iguales en posiciones homólogas" | P03, 05 §9.B |
| `s_total` con k·100 si Σ < 500 | Corrige el sesgo de `dist_round_1000` en totales pequeños detectado en S1 | P07; s1_reporte §3 (*) |
| `s_color_bound` con los límites de la segmentación B01–B12 del propio candidato | Los bloques son la referencia (E3); el modelo da 11 de 13 (R19) | P12, R19, N1 |
| NaN vale 0 en `S_f` y se cuenta en `n_missing` | Vacío ≠ 0, pero no se premia lo no medible | 05 §0.4 |
| En el visor sólo se reemplaza `combined_neighbors` | Es la métrica por defecto y la única que se puede llenar con variables explicables sin cambiar la semántica de las demás (L2, nudos, ramas, paleta) | contrato del front; N1, N4 |

## 3. Sanidad (V7) y robustez (V6)

- **Modelo contra sí mismo: s = 1,000 en las 15 variables** (test).
- **Barajado (media de 10):** caen todas las variables de orden — `s_align` 0,48, `s_pairs` 0,38, `s_halves` 0,32, `s_profile` 0,47, `s_blocks12` 0,86 — y **no** cambian las de distribución (`s_round`, `s_total`, `s_card`, `s_scale` = 1,000). Así se ve qué variables dependen del orden.
- **Invertido:** `s_align` = 1 (prueba ambas direcciones, F23, y elige "inverso"); caen `s_profile` 0,45, `s_pairs` 0,60, `s_halves` 0,59, `s_blocks12` 0,88.
- **Observación:** los bloques gruesos son poco sensibles al orden (`s_blocks5` 0,945 barajado, `s_blocks7` 0,925). Con 5 bloques casi cualquier orden se puede segmentar bien.
- **V-Murra contra el modelo oficial: `S_f` = 0,923**; lo que más cae es `s_scale` (0,70, por el 10 y el 20 como colgantes) y `s_align` (0,81, por los mineros).

## 4. Calibración con pares conocidos (V4)

`align_local` (el mismo Smith-Waterman tolerante, khipu contra khipu) separa las relaciones reales:

- **Detecta 6 de 8 pares** con p = 0,032 (el mínimo posible con 30 permutaciones) y percentil 92–99 frente a 300 pares al azar: Puruchuco UR066/UR067 (0,89), UR064/UR068 (0,99), UR063/UR073 (0,71); el duplicado QU0137/QU0468 (0,90); AS159/AS173 de Urton 2005 (0,72); UR6/UR9 (0,58, en orden inverso).
- **No detecta** UR064 → UR066 (0,30) ni UR6/UR21 (0,41). Es esperable para el primero: la relación jerárquica de Puruchuco es **de sumas** (Σ de un color = una cuerda del nivel superior, 04 §4.2), no de secuencia, y el alineamiento no la puede ver.
- Pares al azar: mediana 0,25, p95 0,63, pero máximo 1,0 (dos khipus cortos con valores repetidos pueden alinear por azar). Por eso la sesión 3 necesita el nulo por permutación con la búsqueda completa (V1).

## 5. Resultados

**Top 20** (tabla completa en §10). El primero es **QU0150#1 (UR1138/AS138, KH0154, Ica)**: 35 colgantes, 100 % de valores, total 4354. Su alineamiento recorre el modelo **en orden** desde B03 hasta B10: 13 de 18 pares dentro de ±25 %, con 160/160 ↔ 200/200 (guarniciones), 450 ↔ 400 (tejedores), 220 ↔ 240 (pastores), 50, 50, 60, 40 ↔ 40, 40, 60, 40 (productores y cazadores) y 84, 50, 45 ↔ 68, 40, 40 (tambo). Es el patrón de 05 §2 P01 (tramo desplazado y tolerante). Le restan el ciclo de color y el perfil.

Siguen QU0442#1 (UR219, Ica, total 4260), QU0479#1 (UR258, Incahuasi), QU0431#1 (UR208, Pachacamac) y QU0120#1 (UR1109, Ica).

- La distribución de `S_f` entre las 500 evaluables: mediana 0,46, p75 0,51, máximo 0,65. Ninguna ficha se acerca al modelo (1,0) ni a V-Murra (0,92).
- **Sensibilidad** (§10): el top 10 por defecto comparte 7/10 con "sin color" y "sólo A", 6/10 con "sólo orden", 4/10 con pesos iguales y **1/10 con "sólo bloques"**. QU0150, QU0442, QU0431, QU0451 y QU0094 se mantienen en el top 12 en "sólo orden"; QU0400 y QU0112 dependen de variables de distribución y caen.
- **Discriminación** (IQR en el corpus evaluable): las que más separan son `s_total`, `s_card`, `s_seriation`, `s_color_bound`, `s_halves` y `s_pairs`; las que menos, `s_round`, `s_blocks5`, `s_blocks7` y `s_align`. Pero el modelo está en el percentil 100 de casi todas: ninguna ficha del corpus llega a su valor en `s_pairs`, `s_profile`, `s_round` o `s_align`.
- **Redundancias:** `s_blocks12` ~ `s_blocks7` (ρ 0,94) ~ `s_blocks5` (0,87–0,91). En el buscador conviene un solo control para los niveles alternativos.

## 6. Hallazgo de método: sesgo de tamaño

`s_blocks12/5/7` (ρ ≈ 0,69 con `n_pendants`), `s_align_rel` (0,77) y `s_color_bound` (−0,85) dependen mucho del número de colgantes. La segmentación óptima tiene más libertad cuando hay muchas cuerdas, así que un khipu de 300 cuerdas consigue casi siempre proporciones parecidas a las del modelo. Por eso varias fichas largas (QU0120 con 287 colgantes, QU0094 con 318) suben en el ranking por los bloques y no por el orden. **No es una contradicción con la KB**, es una propiedad del método. Corrección propuesta para S3: comparar cada `s_j` contra el nulo por permutación **de la misma ficha** (z-score V1), que elimina el efecto del tamaño, y usar `s_card` como filtro.

## 7. Pendiente

- **S3:** nulo por permutación (V1) con la búsqueda completa (alineamiento y segmentación), z-scores por variable, max-T o FDR (V2), V3 y controles negativos (V5). `similarity.all_similarities` ya acepta filas permutadas.
- **P15** (`s_flag`: cuerdas bandera c2 = c26) no está implementada.
- V6 completo: leave-one-out del modelo y varias segmentaciones.
- Sensibilidad a la regla "NULL rompe" frente a "comprimir".
- Fase 2 del visor (§8).

## 8. Exportación al visor React (`hackaton-quipu-2026/`)

**Regla dura:** no se escribió nada dentro de `hackaton-quipu-2026/` (`git status` limpio). Los archivos quedan en `data/processed/front/`.

### 8.1 Qué se genera

| Archivo | Qué cambia | Estado |
|---|---|---|
| `data/processed/front/group-patterns.json` | `combined_neighbors` reemplazado en **5086 grupos** (todos los elegibles: ≥ 2 cuerdas, sin `issues`, mismo tamaño, distinto objeto, completo sólo con completo; 8 vecinos). Se conservan `knot_`, `branch_`, `shape_`, `color_` y `distribution_neighbors`, y el resto del esquema. `metrics_spec.combined` describe el nuevo método. | Verificado |
| `visual-search.json` | **No cambia** (no se tocan registros ni valores). `input_sha256` y `corpus_revision` son los del archivo actual del clon. | — |
| `data/processed/front/huanuco-ranking.json` | Salida nueva: ranking ficha contra el modelo, con las 15 `s_j`, contribuciones, puertas y evidencia (top 50). El visor no la lee todavía. | Fase 2 |

Distancia de `combined` (todas en [0, 1], React muestra `1 − d` como %): media ponderada de orden tolerante T9 (w 1), patrón de pares iguales (w 1), redondez (w 1), escala (w 0,5) y color relativo (w 0,25). Cada vecino trae además `order_distance`, `pairs_distance`, `round_distance`, `scale_distance`, `color_distance`, `shape_distance`, `total_ratio`, `huanuco_score` y `huanuco_rank` (detalle en el diccionario §5.2).

### 8.2 Verificación hecha

1. La comprobación del documento del front (`input_sha256` y `corpus_revision`) pasa.
2. Todos los vecinos resuelven a un grupo de `visual-search.json` y las distancias son ascendentes en [0, 1].
3. Se cargó la copia con el **código del propio servidor** (`catalog.load_similarity` y `attach_similarity`) en una carpeta temporal: KH0127 (`QU0124:1`), grupo 1, devuelve en `metrics.combined` los vecinos QU0114:1:G4 (0,091), QU0502:1:G33 (0,109), QU0492:1:G25 (0,122)…, con `href` y `preview`.

### 8.3 Cómo publicarlo (lo haces tú; requiere aprobación)

```powershell
# desde la raíz del proyecto
$PY = "C:/Users/LENOVO/AppData/Local/Programs/Python/Python312/python"
& $PY -I -X utf8 src/quipu/build_similarity.py     # si cambian las similitudes
& $PY -I -X utf8 src/quipu/front_export.py         # genera y verifica data/processed/front/
Copy-Item data/processed/front/group-patterns.json hackaton-quipu-2026/dataset/processed/group-patterns.json
cd hackaton-quipu-2026
python -B -X utf8 visualization/serve_3d.py --port 8766      # reiniciar si ya corría
# otra terminal: npm.cmd --prefix visualization/react-viewer ci ; npm.cmd --prefix visualization/react-viewer run dev
# abrir http://127.0.0.1:5173/#/QU0124_KH0127 y revisar groups[].metrics.combined en /api/QU0124_KH0127.json
```

Después: commit del `group-patterns.json` y en Render **Manual Deploy → Deploy latest commit**.

### 8.4 Fase 2 (si hay tiempo)

La página Huánuco (`/api/huanuco.json`) calcula su ranking en `visualization/quipu_renderer/huanuco.py` por grupos del mismo tamaño. Para mostrar el ranking ficha contra modelo con contribuciones habría que leer `huanuco-ranking.json` en ese endpoint y añadir en React un panel de contribuciones y controles de pesos. Eso sí requiere tocar el código del visor.

## 9. Cómo ejecutar

```bash
PY=C:/Users/LENOVO/AppData/Local/Programs/Python/Python312/python
$PY -I -X utf8 src/quipu/build_features.py                       # S1 (si hace falta)
$PY -I -X utf8 src/quipu/build_similarity.py                     # S2: similarities / scores (~10 s)
$PY -I -X utf8 src/quipu/report_s2.py > data/processed/s2_tablas.md
$PY -I -X utf8 src/quipu/front_export.py                         # visor (~5 s)
PYTHONIOENCODING=utf-8 $PY -m pytest src/tests -q                # 27 tests
```

Uso en código: `from quipu import similarity as S, scoring; S.all_similarities(pendientes_de_una_ficha)`; para cambiar pesos en vivo: `scoring.combine(pd.read_parquet("data/processed/similarity_matrix.parquet"), {"s_align": 2, ...})`.

## 10. Tablas generadas (salida de report_s2.py)

### V7 / V6: sanidad del modelo

| variable | modelo | invertido | barajado (media de 10) | V-Murra | depende_del_orden |
|---|---|---|---|---|---|
| s_align | 1.000 | 1.000 | 0.479 | 0.812 | True |
| s_align_rel | 1.000 | 1.000 | 0.479 | 0.812 | True |
| s_blocks12 | 1.000 | 0.878 | 0.856 | 0.961 | True |
| s_blocks5 | 1.000 | 0.972 | 0.945 | 0.983 | True |
| s_blocks7 | 1.000 | 0.943 | 0.925 | 0.964 | True |
| s_profile | 1.000 | 0.450 | 0.472 | 0.967 | True |
| s_pairs | 1.000 | 0.600 | 0.384 | 0.947 | True |
| s_halves | 1.000 | 0.593 | 0.318 | 0.895 | True |
| s_round | 1.000 | 1.000 | 1.000 | 0.971 | False |
| s_total | 1.000 | 1.000 | 1.000 | 1.000 | False |
| s_card | 1.000 | 1.000 | 1.000 | 1.000 | False |
| s_scale | 1.000 | 1.000 | 1.000 | 0.699 | False |
| s_color_bound | 1.000 | 0.615 | 0.622 | 0.887 | True |
| s_seriation | 1.000 | 1.000 | 0.523 | 1.000 | True |
| s_cycle | 1.000 | 1.000 | 0.810 | 0.964 | True |

### Top 20

| rank | ficha_id | alias | okr_id | provenance | n_pendants | pct_values | total_sum | S_f | n_missing | suman | restan | C1_fuerte | C3_contable | C2_advertencia |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | QU0150#1 | UR1138;AS138 | KH0154 | Ica | 35 | 100.000 | 4354.000 | 0.650 | 0 | s_pairs, s_align, s_card, s_round, s_scale | s_cycle, s_profile | True | True | — |
| 2 | QU0442#1 | UR219 | KH0457 | Ica | 65 | 89.231 | 4260.000 | 0.634 | 0 | s_round, s_align, s_profile, s_total, s_pairs | s_seriation, s_color_bound, s_cycle | True | False | — |
| 3 | QU0479#1 | UR258 | KH0494 | Incahuasi | 41 | 100.000 | 1993.000 | 0.623 | 0 | s_align, s_profile, s_total, s_card, s_scale | s_seriation | True | True | — |
| 4 | QU0431#1 | UR208 | KH0446 | Pachacamac | 148 | 68.243 | 6388.000 | 0.622 | 0 | s_pairs, s_round, s_profile, s_align, s_total | s_cycle, s_halves, s_color_bound | False | True | — |
| 5 | QU0120#1 | UR1109;AS109 | KH0123 | Ica | 287 | 78.746 | 27754.000 | 0.610 | 0 | s_round, s_pairs, s_total, s_align, s_blocks12 | s_cycle, s_color_bound | False | True | — |
| 6 | QU0451#1 | UR229 | KH0466 | Ica | 189 | 51.323 | 3123.000 | 0.609 | 0 | s_profile, s_align, s_total, s_pairs, s_align_rel | s_color_bound, s_scale, s_round | False | True | — |
| 7 | QU0400#1 | UR177 | KH0415 | Chuquitanta | 31 | 90.323 | 307.000 | 0.606 | 0 | s_card, s_profile, s_total, s_pairs, s_halves | s_round, s_align, s_cycle | True | True | — |
| 8 | QU0112#1 | AS101-PART2 | KH0115 | Pachacamac | 16 | 100.000 | 920.000 | 0.598 | 0 | s_round, s_align, s_pairs, s_card, s_scale | s_halves, s_blocks5 | True | False | — |
| 9 | QU0094#1 | UR1084;AS084 | KH0097 | — | 318 | 81.132 | 40186.000 | 0.598 | 0 | s_pairs, s_align, s_total, s_blocks12, s_round | s_color_bound, s_cycle, s_profile | True | True | — |
| 10 | QU0572#1 | PE056 | KH0587 | — | 162 | 95.679 | 3232.000 | 0.597 | 0 | s_pairs, s_profile, s_align, s_total, s_blocks12 | s_scale, s_color_bound, s_round, s_seriation | True | True | — |
| 11 | QU0416#1 | UR193 | KH0431 | Peru, Fundort: Pachacmac | 96 | 98.958 | 3040.000 | 0.596 | 0 | s_profile, s_total, s_scale, s_align_rel, s_align | s_seriation, s_color_bound, s_round | True | True | — |
| 12 | QU0552#1 | PE037 | KH0567 | Costa Central, Huacho | 26 | 100.000 | 9319.000 | 0.595 | 0 | s_card, s_total, s_round, s_align, s_pairs | s_profile, s_blocks12, s_scale | True | True | — |
| 13 | QU0399#1 | UR176 | KH0001 | Chuquitanta | 96 | 100.000 | 6628.000 | 0.594 | 0 | s_align, s_scale, s_total, s_pairs, s_blocks12 | s_seriation, s_color_bound, s_profile | True | True | — |
| 14 | QU0273#1 | UR053B | KH0284 | — | 36 | 100.000 | 1000.000 | 0.592 | 0 | s_card, s_profile, s_total, s_scale, s_align_rel | s_pairs, s_cycle, s_round | True | True | — |
| 15 | QU0087#1 | AS077 | KH0090 | — | 33 | 90.909 | 108.000 | 0.592 | 0 | s_pairs, s_card, s_total, s_halves, s_scale | s_align, s_round | True | True | — |
| 16 | QU0450#1 | UR228 | KH0465 | Pisco | 73 | 60.274 | 1673.000 | 0.591 | 0 | s_profile, s_round, s_align, s_pairs, s_scale | s_total, s_cycle, s_color_bound | False | True | — |
| 17 | QU0308#1 | UR085 | KH0321 | — | 146 | 97.945 | 51405.000 | 0.585 | 0 | s_align, s_total, s_profile, s_pairs, s_align_rel | s_color_bound | True | True | — |
| 18 | QU0187#1 | UR1175;AS175 | KH0192 | Pachacamac | 224 | 82.589 | 9685.000 | 0.585 | 0 | s_profile, s_align, s_total, s_pairs, s_blocks12 | s_cycle, s_color_bound | True | True | — |
| 19 | QU0425#1 | UR202 | KH0440 | Pachacamac | 77 | 75.325 | 4225.000 | 0.583 | 0 | s_align, s_round, s_total, s_pairs, s_profile | s_color_bound | False | True | — |
| 20 | QU0269#1 | UR047 | KH0277 | Pueblo Libre, Lima, Peru | 43 | 100.000 | 476.000 | 0.582 | 0 | s_total, s_pairs, s_card, s_round, s_halves | s_align, s_seriation, s_align_rel, s_color_bound | True | True | — |

![Contribuciones top 20](img/s2_contribuciones_top20.svg)


### s por variable del top 10

| ficha_id | s_align | s_align_rel | s_blocks12 | s_blocks5 | s_blocks7 | s_profile | s_pairs | s_halves | s_round | s_total | s_card | s_scale | s_color_bound | s_seriation | s_cycle | alias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QU0150#1 | 0.49 | 0.44 | 0.86 | 0.95 | 0.93 | 0.40 | 0.60 | 0.65 | 0.66 | 0.69 | 0.73 | 0.87 | 0.48 | 1.00 | 0.00 | UR1138;AS138 |
| QU0442#1 | 0.41 | 0.35 | 0.97 | 0.99 | 0.97 | 0.81 | 0.37 | 0.50 | 0.75 | 0.89 | 0.00 | 0.63 | 0.34 | 0.75 | 0.73 | UR219 |
| QU0479#1 | 0.41 | 0.56 | 0.91 | 1.00 | 0.97 | 0.90 | 0.31 | 0.43 | 0.38 | 1.00 | 0.50 | 0.61 | 0.85 | 0.00 | 0.88 | UR258 |
| QU0431#1 | 0.31 | 0.59 | 0.96 | 1.00 | 0.99 | 0.82 | 0.71 | 0.33 | 0.64 | 0.89 | 0.00 | 0.34 | 0.23 | 1.00 | 0.34 | UR208 |
| QU0120#1 | 0.32 | 0.45 | 0.99 | 1.00 | 0.99 | 0.58 | 0.48 | 0.46 | 0.72 | 1.00 | 0.00 | 0.55 | 0.20 | 1.00 | 0.37 | UR1109;AS109 |
| QU0451#1 | 0.46 | 0.57 | 0.96 | 0.99 | 0.98 | 0.95 | 0.33 | 0.47 | 0.33 | 1.00 | 0.00 | 0.27 | 0.23 | 1.00 | 0.87 | UR229 |
| QU0400#1 | 0.05 | 0.45 | 0.92 | 0.95 | 0.93 | 0.92 | 0.33 | 0.49 | 0.30 | 1.00 | 0.90 | 0.40 | 0.65 | 1.00 | 0.67 | UR177 |
| QU0112#1 | 0.35 | 0.37 | 0.87 | 0.92 | 0.92 | 0.59 | 0.43 | 0.28 | 0.61 | 0.63 | 0.46 | 0.74 | 0.90 | 1.00 | 0.89 | AS101-PART2 |
| QU0094#1 | 0.47 | 0.44 | 0.97 | 0.99 | 0.99 | 0.57 | 0.61 | 0.45 | 0.42 | 1.00 | 0.00 | 0.36 | 0.19 | 1.00 | 0.63 | UR1084;AS084 |
| QU0572#1 | 0.38 | 0.50 | 0.98 | 0.99 | 0.99 | 0.90 | 0.58 | 0.46 | 0.31 | 0.78 | 0.00 | 0.10 | 0.22 | 0.94 | 0.90 | PE056 |

### Top 10: alineamiento y bloques


#### QU0150#1 (UR1138;AS138, KH0154) · S_f = 0.650

**Alineamiento P01 (s_align):** dirección directo, tramo candidato [6, 33], tramo modelo [5, 24], 13 de 18 pares dentro de ±25 %, cobertura del modelo 0.50

| cand_pos | cand_value | model_cord | model_value | block | service | match |
|---|---|---|---|---|---|---|
| 6 | 160.00 | 5 | 200.00 | B03 | Guarniciones Chachapoyas y Quito | 1.00 |
| 7 | 160.00 | 6 | 200.00 | B03 | Guarniciones Chachapoyas y Quito | 1.00 |
| 8 | 90.00 | 7 | 120.00 | B04 | Cat. 1 Extractores | 0.81 |
| 9 | 90.00 | 8 | 60.00 | B04 | Cat. 1 Extractores | 0.47 |
| 10 | 80.00 | 9 | 120.00 | B04 | Cat. 1 Extractores | 0.47 |
| 11 | 60.00 | 10 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 12 | 450.00 | 11 | 400.00 | B05 | Cat. 2 Tejedores | 1.00 |
| 13 | 220.00 | 13 | 240.00 | B06 | Cat. 3 Pastores | 1.00 |
| 15 | 50.00 | 15 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 16 | 50.00 | 16 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 17 | 60.00 | 17 | 60.00 | B07 | Cat. 4 Productores | 1.00 |
| 18 | 40.00 | 18 | 40.00 | B08 | Cat. 5 Cazadores | 1.00 |
| 24 | 40.00 | 19 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 25 | 30.00 | 20 | 40.00 | B09 | Cat. 6 Artesanos | 0.81 |
| 26 | 25.00 | 21 | 40.00 | B09 | Cat. 6 Artesanos | 0.29 |
| 31 | 84.00 | 22 | 68.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |
| 32 | 50.00 | 23 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |
| 33 | 45.00 | 24 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |

**Bloques B01–B12 (s_blocks12):** L1 = 0.2744, bloques incompletos (NULL) = 0

| block | cand_cords | n_cords | sum_text | prop | prop_model | diff | incomplete |
|---|---|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | 1–11 | 11 | 893 | 0.205 | 0.199 | 0.006 | False |
| B02 Yanaconas y guarda de reyes | 12–12 | 1 | 450 | 0.103 | 0.074 | 0.029 | False |
| B03 Guarniciones Chachapoyas y Quito | 13–14 | 2 | 440 | 0.101 | 0.099 | 0.002 | False |
| B04 Cat. 1 Extractores | 15–19 | 5 | 420 | 0.097 | 0.089 | 0.007 | False |
| B05 Cat. 2 Tejedores | 20–22 | 3 | 690 | 0.159 | 0.109 | 0.049 | False |
| B06 Cat. 3 Pastores | 23–23 | 1 | 450 | 0.103 | 0.060 | 0.044 | False |
| B07 Cat. 4 Productores | 24–24 | 1 | 40 | 0.009 | 0.045 | -0.035 | False |
| B08 Cat. 5 Cazadores | 25–25 | 1 | 30 | 0.007 | 0.010 | -0.003 | False |
| B09 Cat. 6 Artesanos | 26–26 | 1 | 25 | 0.006 | 0.030 | -0.024 | False |
| B10 Local (otros): tambo, cargas, mujeres | 27–27 | 1 | 110 | 0.025 | 0.037 | -0.011 | False |
| B11 Guerra y hamacas | 28–31 | 4 | 345 | 0.079 | 0.124 | -0.045 | False |
| B12 Sembrar sin salir | 32–35 | 4 | 461 | 0.106 | 0.124 | -0.018 | False |

#### QU0442#1 (UR219, KH0457) · S_f = 0.634

**Alineamiento P01 (s_align):** dirección directo, tramo candidato [43, 61], tramo modelo [8, 24], 11 de 14 pares dentro de ±25 %, cobertura del modelo 0.42

| cand_pos | cand_value | model_cord | model_value | block | service | match |
|---|---|---|---|---|---|---|
| 43 | 60.00 | 8 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 44 | 60.00 | 10 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 45 | 60.00 | 12 | 40.00 | B05 | Cat. 2 Tejedores | 0.47 |
| 46 | 60.00 | 14 | 40.00 | B07 | Cat. 4 Productores | 0.47 |
| 49 | 50.00 | 15 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 50 | 50.00 | 16 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 51 | 50.00 | 17 | 60.00 | B07 | Cat. 4 Productores | 1.00 |
| 52 | 50.00 | 18 | 40.00 | B08 | Cat. 5 Cazadores | 1.00 |
| 53 | 50.00 | 19 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 57 | 50.00 | 20 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 58 | 50.00 | 21 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 59 | 50.00 | 22 | 68.00 | B10 | Local (otros): tambo, cargas, mujeres | 0.76 |
| 60 | 50.00 | 23 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |
| 61 | 50.00 | 24 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |

**Bloques B01–B12 (s_blocks12):** L1 = 0.0626, bloques incompletos (NULL) = 1

| block | cand_cords | n_cords | sum_text | prop | prop_model | diff | incomplete |
|---|---|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | 1–2 | 2 | 930 | 0.218 | 0.199 | 0.020 | False |
| B02 Yanaconas y guarda de reyes | 3–7 | 5 | 260 | 0.061 | 0.074 | -0.013 | False |
| B03 Guarniciones Chachapoyas y Quito | 8–12 | 5 | 420 | 0.099 | 0.099 | -0.001 | False |
| B04 Cat. 1 Extractores | 13–18 | 6 | 400 | 0.094 | 0.089 | 0.004 | False |
| B05 Cat. 2 Tejedores | 19–25 | 7 | 460 | 0.108 | 0.109 | -0.001 | False |
| B06 Cat. 3 Pastores | 26–29 | 4 | 240 | 0.056 | 0.060 | -0.003 | False |
| B07 Cat. 4 Productores | 30–32 | 3 | 180 | 0.042 | 0.045 | -0.002 | False |
| B08 Cat. 5 Cazadores | 33–33 | 1 | 60 | 0.014 | 0.010 | 0.004 | False |
| B09 Cat. 6 Artesanos | 34–35 | 2 | 120 | 0.028 | 0.030 | -0.002 | False |
| B10 Local (otros): tambo, cargas, mujeres | 36–37 | 2 | 120 | 0.028 | 0.037 | -0.009 | False |
| B11 Guerra y hamacas | 38–46 | 9 | 540 | 0.127 | 0.124 | 0.003 | False |
| B12 Sembrar sin salir | 47–65 | 19 | ≥ 530 (12 de 19) | 0.124 | 0.124 | 0.000 | True |

#### QU0479#1 (UR258, KH0494) · S_f = 0.623

**Alineamiento P01 (s_align):** dirección inverso, tramo candidato [1, 23], tramo modelo [8, 26], 10 de 16 pares dentro de ±25 %, cobertura del modelo 0.38

| cand_pos | cand_value | model_cord | model_value | block | service | match |
|---|---|---|---|---|---|---|
| 23 | 76.00 | 8 | 60.00 | B04 | Cat. 1 Extractores | 0.96 |
| 22 | 37.00 | 10 | 60.00 | B04 | Cat. 1 Extractores | 0.25 |
| 21 | 37.00 | 12 | 40.00 | B05 | Cat. 2 Tejedores | 1.00 |
| 20 | 34.00 | 14 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 19 | 38.00 | 15 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 18 | 49.00 | 16 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 17 | 51.00 | 17 | 60.00 | B07 | Cat. 4 Productores | 1.00 |
| 16 | 36.00 | 18 | 40.00 | B08 | Cat. 5 Cazadores | 1.00 |
| 15 | 39.00 | 19 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 8 | 40.00 | 20 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 7 | 35.00 | 21 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 6 | 40.00 | 22 | 68.00 | B10 | Local (otros): tambo, cargas, mujeres | 0.11 |
| 4 | 30.00 | 23 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 0.81 |
| 3 | 34.00 | 24 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |
| 2 | 332.00 | 25 | 500.00 | B11 | Guerra y hamacas | 0.46 |
| 1 | 347.00 | 26 | 500.00 | B12 | Sembrar sin salir | 0.59 |

**Bloques B01–B12 (s_blocks12):** L1 = 0.1897, bloques incompletos (NULL) = 0

| block | cand_cords | n_cords | sum_text | prop | prop_model | diff | incomplete |
|---|---|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | 1–1 | 1 | 347 | 0.174 | 0.199 | -0.025 | False |
| B02 Yanaconas y guarda de reyes | 2–2 | 1 | 332 | 0.167 | 0.074 | 0.092 | False |
| B03 Guarniciones Chachapoyas y Quito | 3–7 | 5 | 166 | 0.083 | 0.099 | -0.016 | False |
| B04 Cat. 1 Extractores | 8–14 | 7 | 181 | 0.091 | 0.089 | 0.001 | False |
| B05 Cat. 2 Tejedores | 15–19 | 5 | 213 | 0.107 | 0.109 | -0.002 | False |
| B06 Cat. 3 Pastores | 20–22 | 3 | 108 | 0.054 | 0.060 | -0.005 | False |
| B07 Cat. 4 Productores | 23–23 | 1 | 76 | 0.038 | 0.045 | -0.007 | False |
| B08 Cat. 5 Cazadores | 24–24 | 1 | 11 | 0.005 | 0.010 | -0.004 | False |
| B09 Cat. 6 Artesanos | 25–25 | 1 | 19 | 0.009 | 0.030 | -0.020 | False |
| B10 Local (otros): tambo, cargas, mujeres | 26–28 | 3 | 49 | 0.025 | 0.037 | -0.012 | False |
| B11 Guerra y hamacas | 29–40 | 12 | 241 | 0.121 | 0.124 | -0.003 | False |
| B12 Sembrar sin salir | 41–41 | 1 | 250 | 0.125 | 0.124 | 0.001 | False |

#### QU0431#1 (UR208, KH0446) · S_f = 0.622

**Alineamiento P01 (s_align):** dirección inverso, tramo candidato [91, 117], tramo modelo [8, 24], 7 de 16 pares dentro de ±25 %, cobertura del modelo 0.27

| cand_pos | cand_value | model_cord | model_value | block | service | match |
|---|---|---|---|---|---|---|
| 117 | 80.00 | 8 | 60.00 | B04 | Cat. 1 Extractores | 0.81 |
| 114 | 100.00 | 9 | 120.00 | B04 | Cat. 1 Extractores | 1.00 |
| 113 | 64.00 | 10 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 112 | 30.00 | 12 | 40.00 | B05 | Cat. 2 Tejedores | 0.81 |
| 109 | — | 13 | 240.00 | B06 | Cat. 3 Pastores | 0.00 |
| 107 | 25.00 | 14 | 40.00 | B07 | Cat. 4 Productores | 0.29 |
| 105 | 50.00 | 15 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 104 | 50.00 | 16 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 103 | 74.00 | 17 | 60.00 | B07 | Cat. 4 Productores | 1.00 |
| 102 | 38.00 | 18 | 40.00 | B08 | Cat. 5 Cazadores | 1.00 |
| 100 | 40.00 | 19 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 97 | 26.00 | 20 | 40.00 | B09 | Cat. 6 Artesanos | 0.40 |
| 95 | — | 21 | 40.00 | B09 | Cat. 6 Artesanos | 0.00 |
| 94 | — | 22 | 68.00 | B10 | Local (otros): tambo, cargas, mujeres | 0.00 |
| 93 | 30.00 | 23 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 0.81 |
| 91 | 30.00 | 24 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 0.81 |

**Bloques B01–B12 (s_blocks12):** L1 = 0.0853, bloques incompletos (NULL) = 10

| block | cand_cords | n_cords | sum_text | prop | prop_model | diff | incomplete |
|---|---|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | 1–5 | 5 | ≥ 1389 (4 de 5) | 0.217 | 0.199 | 0.019 | True |
| B02 Yanaconas y guarda de reyes | 6–16 | 11 | ≥ 433 (6 de 11) | 0.068 | 0.074 | -0.007 | True |
| B03 Guarniciones Chachapoyas y Quito | 17–28 | 12 | 640 | 0.100 | 0.099 | 0.001 | False |
| B04 Cat. 1 Extractores | 29–46 | 18 | ≥ 586 (16 de 18) | 0.092 | 0.089 | 0.002 | True |
| B05 Cat. 2 Tejedores | 47–48 | 2 | 700 | 0.110 | 0.109 | 0.000 | False |
| B06 Cat. 3 Pastores | 49–50 | 2 | ≥ 510 (1 de 2) | 0.080 | 0.060 | 0.020 | True |
| B07 Cat. 4 Productores | 51–57 | 7 | ≥ 252 (6 de 7) | 0.039 | 0.045 | -0.005 | True |
| B08 Cat. 5 Cazadores | 58–60 | 3 | ≥ 50 (1 de 3) | 0.008 | 0.010 | -0.002 | True |
| B09 Cat. 6 Artesanos | 61–69 | 9 | ≥ 170 (4 de 9) | 0.027 | 0.030 | -0.003 | True |
| B10 Local (otros): tambo, cargas, mujeres | 70–76 | 7 | ≥ 144 (4 de 7) | 0.022 | 0.037 | -0.014 | True |
| B11 Guerra y hamacas | 77–113 | 37 | ≥ 776 (28 de 37) | 0.121 | 0.124 | -0.003 | True |
| B12 Sembrar sin salir | 114–148 | 35 | ≥ 738 (17 de 35) | 0.116 | 0.124 | -0.009 | True |

#### QU0120#1 (UR1109;AS109, KH0123) · S_f = 0.610

**Alineamiento P01 (s_align):** dirección inverso, tramo candidato [207, 223], tramo modelo [3, 14], 7 de 11 pares dentro de ±25 %, cobertura del modelo 0.27

| cand_pos | cand_value | model_cord | model_value | block | service | match |
|---|---|---|---|---|---|---|
| 223 | 120.00 | 3 | 150.00 | B02 | Yanaconas y guarda de reyes | 1.00 |
| 222 | 120.00 | 4 | 150.00 | B02 | Yanaconas y guarda de reyes | 1.00 |
| 221 | 160.00 | 5 | 200.00 | B03 | Guarniciones Chachapoyas y Quito | 1.00 |
| 219 | 140.00 | 6 | 200.00 | B03 | Guarniciones Chachapoyas y Quito | 0.61 |
| 218 | 120.00 | 7 | 120.00 | B04 | Cat. 1 Extractores | 1.00 |
| 217 | 150.00 | 9 | 120.00 | B04 | Cat. 1 Extractores | 1.00 |
| 216 | 62.00 | 10 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 213 | 300.00 | 11 | 400.00 | B05 | Cat. 2 Tejedores | 0.81 |
| 210 | 31.00 | 12 | 40.00 | B05 | Cat. 2 Tejedores | 0.91 |
| 209 | 210.00 | 13 | 240.00 | B06 | Cat. 3 Pastores | 1.00 |
| 207 | 53.00 | 14 | 40.00 | B07 | Cat. 4 Productores | 0.83 |

**Bloques B01–B12 (s_blocks12):** L1 = 0.0174, bloques incompletos (NULL) = 10

| block | cand_cords | n_cords | sum_text | prop | prop_model | diff | incomplete |
|---|---|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | 1–55 | 55 | ≥ 5615 (43 de 55) | 0.202 | 0.199 | 0.004 | True |
| B02 Yanaconas y guarda de reyes | 56–75 | 20 | ≥ 2091 (14 de 20) | 0.075 | 0.074 | 0.001 | True |
| B03 Guarniciones Chachapoyas y Quito | 76–108 | 33 | ≥ 2801 (22 de 33) | 0.101 | 0.099 | 0.002 | True |
| B04 Cat. 1 Extractores | 109–137 | 29 | ≥ 2505 (28 de 29) | 0.090 | 0.089 | 0.001 | True |
| B05 Cat. 2 Tejedores | 138–170 | 33 | ≥ 3051 (26 de 33) | 0.110 | 0.109 | 0.001 | True |
| B06 Cat. 3 Pastores | 171–183 | 13 | ≥ 1606 (12 de 13) | 0.058 | 0.060 | -0.002 | True |
| B07 Cat. 4 Productores | 184–199 | 16 | ≥ 1185 (13 de 16) | 0.043 | 0.045 | -0.002 | True |
| B08 Cat. 5 Cazadores | 200–203 | 4 | ≥ 301 (3 de 4) | 0.011 | 0.010 | 0.001 | True |
| B09 Cat. 6 Artesanos | 204–211 | 8 | 815 | 0.029 | 0.030 | -0.000 | False |
| B10 Local (otros): tambo, cargas, mujeres | 212–218 | 7 | ≥ 983 (6 de 7) | 0.035 | 0.037 | -0.001 | True |
| B11 Guerra y hamacas | 219–246 | 28 | 3374 | 0.122 | 0.124 | -0.003 | False |
| B12 Sembrar sin salir | 247–287 | 41 | ≥ 3427 (23 de 41) | 0.123 | 0.124 | -0.001 | True |

#### QU0451#1 (UR229, KH0466) · S_f = 0.609

**Alineamiento P01 (s_align):** dirección directo, tramo candidato [6, 31], tramo modelo [8, 24], 12 de 16 pares dentro de ±25 %, cobertura del modelo 0.46

| cand_pos | cand_value | model_cord | model_value | block | service | match |
|---|---|---|---|---|---|---|
| 6 | 52.00 | 8 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 7 | 82.00 | 9 | 120.00 | B04 | Cat. 1 Extractores | 0.55 |
| 8 | 61.00 | 10 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 9 | 41.00 | 12 | 40.00 | B05 | Cat. 2 Tejedores | 1.00 |
| 12 | 153.00 | 13 | 240.00 | B06 | Cat. 3 Pastores | 0.34 |
| 14 | 37.00 | 14 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 16 | 51.00 | 15 | 40.00 | B07 | Cat. 4 Productores | 0.94 |
| 17 | 54.00 | 16 | 40.00 | B07 | Cat. 4 Productores | 0.78 |
| 19 | 63.00 | 17 | 60.00 | B07 | Cat. 4 Productores | 1.00 |
| 20 | 34.00 | 18 | 40.00 | B08 | Cat. 5 Cazadores | 1.00 |
| 25 | 40.00 | 19 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 27 | 33.00 | 20 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 28 | 43.00 | 21 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 29 | 56.00 | 22 | 68.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |
| 30 | 43.00 | 23 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |
| 31 | 43.00 | 24 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |

**Bloques B01–B12 (s_blocks12):** L1 = 0.0735, bloques incompletos (NULL) = 1

| block | cand_cords | n_cords | sum_text | prop | prop_model | diff | incomplete |
|---|---|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | 1–11 | 11 | 571 | 0.183 | 0.199 | -0.016 | False |
| B02 Yanaconas y guarda de reyes | 12–16 | 5 | 265 | 0.085 | 0.074 | 0.010 | False |
| B03 Guarniciones Chachapoyas y Quito | 17–22 | 6 | 300 | 0.096 | 0.099 | -0.003 | False |
| B04 Cat. 1 Extractores | 23–28 | 6 | 288 | 0.092 | 0.089 | 0.003 | False |
| B05 Cat. 2 Tejedores | 29–38 | 10 | 360 | 0.115 | 0.109 | 0.006 | False |
| B06 Cat. 3 Pastores | 39–45 | 7 | 199 | 0.064 | 0.060 | 0.004 | False |
| B07 Cat. 4 Productores | 46–51 | 6 | 98 | 0.031 | 0.045 | -0.013 | False |
| B08 Cat. 5 Cazadores | 52–55 | 4 | 31 | 0.010 | 0.010 | -0.000 | False |
| B09 Cat. 6 Artesanos | 56–56 | 1 | 98 | 0.031 | 0.030 | 0.002 | False |
| B10 Local (otros): tambo, cargas, mujeres | 57–62 | 6 | 101 | 0.032 | 0.037 | -0.004 | False |
| B11 Guerra y hamacas | 63–76 | 14 | 390 | 0.125 | 0.124 | 0.001 | False |
| B12 Sembrar sin salir | 77–189 | 113 | ≥ 422 (21 de 113) | 0.135 | 0.124 | 0.011 | True |

#### QU0400#1 (UR177, KH0415) · S_f = 0.606

**Alineamiento P01 (s_align):** dirección directo, tramo candidato [3, 6], tramo modelo [14, 16], 1 de 3 pares dentro de ±25 %, cobertura del modelo 0.04

| cand_pos | cand_value | model_cord | model_value | block | service | match |
|---|---|---|---|---|---|---|
| 3 | 35.00 | 14 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 5 | 24.00 | 15 | 40.00 | B07 | Cat. 4 Productores | 0.17 |
| 6 | 25.00 | 16 | 40.00 | B07 | Cat. 4 Productores | 0.29 |

**Bloques B01–B12 (s_blocks12):** L1 = 0.1551, bloques incompletos (NULL) = 3

| block | cand_cords | n_cords | sum_text | prop | prop_model | diff | incomplete |
|---|---|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | 1–4 | 4 | 68 | 0.222 | 0.199 | 0.023 | False |
| B02 Yanaconas y guarda de reyes | 5–5 | 1 | 24 | 0.078 | 0.074 | 0.004 | False |
| B03 Guarniciones Chachapoyas y Quito | 6–7 | 2 | 28 | 0.091 | 0.099 | -0.008 | False |
| B04 Cat. 1 Extractores | 8–10 | 3 | ≥ 32 (2 de 3) | 0.104 | 0.089 | 0.015 | True |
| B05 Cat. 2 Tejedores | 11–14 | 4 | ≥ 35 (3 de 4) | 0.114 | 0.109 | 0.005 | True |
| B06 Cat. 3 Pastores | 15–17 | 3 | 18 | 0.059 | 0.060 | -0.001 | False |
| B07 Cat. 4 Productores | 18–21 | 4 | 12 | 0.039 | 0.045 | -0.006 | False |
| B08 Cat. 5 Cazadores | 22–22 | 1 | 2 | 0.006 | 0.010 | -0.003 | False |
| B09 Cat. 6 Artesanos | 23–23 | 1 | 5 | 0.016 | 0.030 | -0.013 | False |
| B10 Local (otros): tambo, cargas, mujeres | 24–24 | 1 | 16 | 0.052 | 0.037 | 0.015 | False |
| B11 Guerra y hamacas | 25–27 | 3 | 43 | 0.140 | 0.124 | 0.016 | False |
| B12 Sembrar sin salir | 28–31 | 4 | ≥ 24 (3 de 4) | 0.078 | 0.124 | -0.046 | True |

#### QU0112#1 (AS101-PART2, KH0115) · S_f = 0.598

**Alineamiento P01 (s_align):** dirección inverso, tramo candidato [1, 16], tramo modelo [8, 24], 5 de 14 pares dentro de ±25 %, cobertura del modelo 0.19

| cand_pos | cand_value | model_cord | model_value | block | service | match |
|---|---|---|---|---|---|---|
| 16 | 60.00 | 8 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 15 | 120.00 | 9 | 120.00 | B04 | Cat. 1 Extractores | 1.00 |
| 14 | 60.00 | 10 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 13 | 60.00 | 12 | 40.00 | B05 | Cat. 2 Tejedores | 0.47 |
| 12 | 30.00 | 14 | 40.00 | B07 | Cat. 4 Productores | 0.81 |
| 10 | 30.00 | 15 | 40.00 | B07 | Cat. 4 Productores | 0.81 |
| 9 | 30.00 | 16 | 40.00 | B07 | Cat. 4 Productores | 0.81 |
| 8 | 70.00 | 17 | 60.00 | B07 | Cat. 4 Productores | 1.00 |
| 6 | 70.00 | 19 | 40.00 | B09 | Cat. 6 Artesanos | 0.03 |
| 5 | 70.00 | 20 | 40.00 | B09 | Cat. 6 Artesanos | 0.03 |
| 4 | 30.00 | 21 | 40.00 | B09 | Cat. 6 Artesanos | 0.81 |
| 3 | 70.00 | 22 | 68.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |
| 2 | 30.00 | 23 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 0.81 |
| 1 | 30.00 | 24 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 0.81 |

**Bloques B01–B12 (s_blocks12):** L1 = 0.2687, bloques incompletos (NULL) = 0

| block | cand_cords | n_cords | sum_text | prop | prop_model | diff | incomplete |
|---|---|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | 1–4 | 4 | 160 | 0.174 | 0.199 | -0.025 | False |
| B02 Yanaconas y guarda de reyes | 5–5 | 1 | 70 | 0.076 | 0.074 | 0.002 | False |
| B03 Guarniciones Chachapoyas y Quito | 6–6 | 1 | 70 | 0.076 | 0.099 | -0.023 | False |
| B04 Cat. 1 Extractores | 7–7 | 1 | 90 | 0.098 | 0.089 | 0.009 | False |
| B05 Cat. 2 Tejedores | 8–9 | 2 | 100 | 0.109 | 0.109 | -0.001 | False |
| B06 Cat. 3 Pastores | 10–10 | 1 | 30 | 0.033 | 0.060 | -0.027 | False |
| B07 Cat. 4 Productores | 11–11 | 1 | 70 | 0.076 | 0.045 | 0.031 | False |
| B08 Cat. 5 Cazadores | 12–12 | 1 | 30 | 0.033 | 0.010 | 0.023 | False |
| B09 Cat. 6 Artesanos | 13–13 | 1 | 60 | 0.065 | 0.030 | 0.035 | False |
| B10 Local (otros): tambo, cargas, mujeres | 14–14 | 1 | 60 | 0.065 | 0.037 | 0.029 | False |
| B11 Guerra y hamacas | 15–15 | 1 | 120 | 0.130 | 0.124 | 0.006 | False |
| B12 Sembrar sin salir | 16–16 | 1 | 60 | 0.065 | 0.124 | -0.059 | False |

#### QU0094#1 (UR1084;AS084, KH0097) · S_f = 0.598

**Alineamiento P01 (s_align):** dirección inverso, tramo candidato [79, 104], tramo modelo [6, 24], 15 de 16 pares dentro de ±25 %, cobertura del modelo 0.58

| cand_pos | cand_value | model_cord | model_value | block | service | match |
|---|---|---|---|---|---|---|
| 104 | 222.00 | 6 | 200.00 | B03 | Guarniciones Chachapoyas y Quito | 1.00 |
| 103 | 40.00 | 8 | 60.00 | B04 | Cat. 1 Extractores | 0.47 |
| 102 | 100.00 | 9 | 120.00 | B04 | Cat. 1 Extractores | 1.00 |
| 99 | 400.00 | 11 | 400.00 | B05 | Cat. 2 Tejedores | 1.00 |
| 98 | 42.00 | 12 | 40.00 | B05 | Cat. 2 Tejedores | 1.00 |
| 97 | 33.00 | 14 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 96 | 32.00 | 15 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 94 | 32.00 | 16 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 91 | 50.00 | 17 | 60.00 | B07 | Cat. 4 Productores | 1.00 |
| 87 | 40.00 | 18 | 40.00 | B08 | Cat. 5 Cazadores | 1.00 |
| 86 | 43.00 | 19 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 85 | 33.00 | 20 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 84 | 32.00 | 21 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 83 | 66.00 | 22 | 68.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |
| 82 | 33.00 | 23 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |
| 79 | 50.00 | 24 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |

**Bloques B01–B12 (s_blocks12):** L1 = 0.0646, bloques incompletos (NULL) = 10

| block | cand_cords | n_cords | sum_text | prop | prop_model | diff | incomplete |
|---|---|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | 1–59 | 59 | ≥ 7414 (49 de 59) | 0.184 | 0.199 | -0.014 | True |
| B02 Yanaconas y guarda de reyes | 60–76 | 17 | ≥ 2975 (15 de 17) | 0.074 | 0.074 | -0.000 | True |
| B03 Guarniciones Chachapoyas y Quito | 77–104 | 28 | ≥ 3983 (27 de 28) | 0.099 | 0.099 | -0.000 | True |
| B04 Cat. 1 Extractores | 105–123 | 19 | 3469 | 0.086 | 0.089 | -0.003 | False |
| B05 Cat. 2 Tejedores | 124–159 | 36 | ≥ 4177 (27 de 36) | 0.104 | 0.109 | -0.005 | True |
| B06 Cat. 3 Pastores | 160–186 | 27 | ≥ 2058 (18 de 27) | 0.051 | 0.060 | -0.008 | True |
| B07 Cat. 4 Productores | 187–199 | 13 | ≥ 1762 (10 de 13) | 0.044 | 0.045 | -0.001 | True |
| B08 Cat. 5 Cazadores | 200–200 | 1 | 800 | 0.020 | 0.010 | 0.010 | False |
| B09 Cat. 6 Artesanos | 201–204 | 4 | ≥ 1376 (3 de 4) | 0.034 | 0.030 | 0.004 | True |
| B10 Local (otros): tambo, cargas, mujeres | 205–218 | 14 | ≥ 1565 (11 de 14) | 0.039 | 0.037 | 0.002 | True |
| B11 Guerra y hamacas | 219–263 | 45 | ≥ 4989 (38 de 45) | 0.124 | 0.124 | 0.000 | True |
| B12 Sembrar sin salir | 264–318 | 55 | ≥ 5618 (40 de 55) | 0.140 | 0.124 | 0.016 | True |

#### QU0572#1 (PE056, KH0587) · S_f = 0.597

**Alineamiento P01 (s_align):** dirección inverso, tramo candidato [146, 162], tramo modelo [6, 23], 10 de 14 pares dentro de ±25 %, cobertura del modelo 0.38

| cand_pos | cand_value | model_cord | model_value | block | service | match |
|---|---|---|---|---|---|---|
| 162 | 231.00 | 6 | 200.00 | B03 | Guarniciones Chachapoyas y Quito | 1.00 |
| 160 | 68.00 | 8 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 159 | 51.00 | 10 | 60.00 | B04 | Cat. 1 Extractores | 1.00 |
| 158 | 39.00 | 12 | 40.00 | B05 | Cat. 2 Tejedores | 1.00 |
| 157 | 46.00 | 14 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 155 | 48.00 | 15 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 154 | 36.00 | 16 | 40.00 | B07 | Cat. 4 Productores | 1.00 |
| 152 | 60.00 | 17 | 60.00 | B07 | Cat. 4 Productores | 1.00 |
| 151 | 56.00 | 18 | 40.00 | B08 | Cat. 5 Cazadores | 0.67 |
| 150 | 68.00 | 19 | 40.00 | B09 | Cat. 6 Artesanos | 0.11 |
| 149 | 35.00 | 20 | 40.00 | B09 | Cat. 6 Artesanos | 1.00 |
| 148 | 25.00 | 21 | 40.00 | B09 | Cat. 6 Artesanos | 0.29 |
| 147 | 57.00 | 22 | 68.00 | B10 | Local (otros): tambo, cargas, mujeres | 1.00 |
| 146 | 56.00 | 23 | 40.00 | B10 | Local (otros): tambo, cargas, mujeres | 0.67 |

**Bloques B01–B12 (s_blocks12):** L1 = 0.042, bloques incompletos (NULL) = 5

| block | cand_cords | n_cords | sum_text | prop | prop_model | diff | incomplete |
|---|---|---|---|---|---|---|---|
| B01 Albañiles + agricultores (Cuzco) | 1–15 | 15 | 657 | 0.203 | 0.199 | 0.005 | False |
| B02 Yanaconas y guarda de reyes | 16–18 | 3 | 252 | 0.078 | 0.074 | 0.004 | False |
| B03 Guarniciones Chachapoyas y Quito | 19–54 | 36 | ≥ 317 (35 de 36) | 0.098 | 0.099 | -0.001 | True |
| B04 Cat. 1 Extractores | 55–73 | 19 | ≥ 289 (18 de 19) | 0.089 | 0.089 | 0.000 | True |
| B05 Cat. 2 Tejedores | 74–99 | 26 | ≥ 348 (25 de 26) | 0.108 | 0.109 | -0.002 | True |
| B06 Cat. 3 Pastores | 100–129 | 30 | ≥ 193 (27 de 30) | 0.060 | 0.060 | 0.000 | True |
| B07 Cat. 4 Productores | 130–146 | 17 | ≥ 143 (16 de 17) | 0.044 | 0.045 | -0.000 | True |
| B08 Cat. 5 Cazadores | 147–147 | 1 | 57 | 0.018 | 0.010 | 0.008 | False |
| B09 Cat. 6 Artesanos | 148–149 | 2 | 60 | 0.019 | 0.030 | -0.011 | False |
| B10 Local (otros): tambo, cargas, mujeres | 150–151 | 2 | 124 | 0.038 | 0.037 | 0.002 | False |
| B11 Guerra y hamacas | 152–157 | 6 | 380 | 0.118 | 0.124 | -0.007 | False |
| B12 Sembrar sin salir | 158–162 | 5 | 412 | 0.128 | 0.124 | 0.003 | False |

### Sensibilidad del top 10 (rango bajo pesos alternativos)

| ficha (top 10 por defecto) | alias | por_defecto | solo_orden | solo_bloques | sin_color | iguales | solo_A |
|---|---|---|---|---|---|---|---|
| QU0150#1 | UR1138;AS138 | 1 | 12 | 181 | 1 | 5 | 6 |
| QU0442#1 | UR219 | 2 | 8 | 48 | 2 | 11 | 2 |
| QU0479#1 | UR258 | 3 | 9 | 102 | 4 | 7 | 11 |
| QU0431#1 | UR208 | 4 | 3 | 38 | 3 | 28 | 3 |
| QU0120#1 | UR1109;AS109 | 5 | 21 | 3 | 5 | 29 | 5 |
| QU0451#1 | UR229 | 6 | 2 | 54 | 7 | 12 | 8 |
| QU0400#1 | UR177 | 7 | 59 | 149 | 13 | 1 | 78 |
| QU0112#1 | AS101-PART2 | 8 | 111 | 205 | 23 | 2 | 67 |
| QU0094#1 | UR1084;AS084 | 9 | 5 | 40 | 9 | 32 | 9 |
| QU0572#1 | PE056 | 10 | 1 | 16 | 15 | 38 | 4 |

Solapamiento del top 10 con el top 10 por defecto: por_defecto 10/10, solo_orden 6/10, solo_bloques 1/10, sin_color 7/10, iguales 4/10, solo_A 7/10

### Discriminación y redundancia

| variable | patrón | peso | n_eval | % NaN | p10 | mediana | p90 | IQR | sd | pctl_modelo(=1) |
|---|---|---|---|---|---|---|---|---|---|---|
| s_total | P07 | 0.500 | 500 | 0.000 | 0.000 | 0.482 | 1.000 | 1.000 | 0.450 | 66.600 |
| s_card | P08 | 0.500 | 500 | 0.000 | 0.000 | 0.000 | 0.951 | 0.688 | 0.384 | 92.400 |
| s_seriation | P13 | 0.250 | 494 | 1.200 | 0.000 | 0.941 | 1.000 | 0.597 | 0.383 | 52.429 |
| s_color_bound | P12 | 0.250 | 380 | 24.000 | 0.205 | 0.404 | 0.846 | 0.394 | 0.237 | 99.737 |
| s_halves | P04 | 1.000 | 489 | 2.200 | 0.000 | 0.376 | 0.491 | 0.391 | 0.202 | 100.000 |
| s_pairs | P03 | 1.000 | 500 | 0.000 | 0.000 | 0.182 | 0.556 | 0.375 | 0.214 | 100.000 |
| s_profile | P02 | 1.000 | 474 | 5.200 | 0.256 | 0.577 | 0.837 | 0.343 | 0.212 | 100.000 |
| s_scale | P09 | 0.500 | 500 | 0.000 | 0.000 | 0.318 | 0.614 | 0.327 | 0.224 | 100.000 |
| s_cycle | P14 | 0.250 | 490 | 2.000 | 0.296 | 0.743 | 0.940 | 0.298 | 0.248 | 100.000 |
| s_align_rel | P01 | 0.500 | 500 | 0.000 | 0.117 | 0.307 | 0.511 | 0.226 | 0.145 | 100.000 |
| s_blocks12 | P05 | 1.000 | 405 | 19.000 | 0.584 | 0.851 | 0.970 | 0.207 | 0.159 | 100.000 |
| s_align | P01 | 1.000 | 500 | 0.000 | 0.000 | 0.089 | 0.326 | 0.173 | 0.133 | 100.000 |
| s_blocks7 | P05 | 0.500 | 458 | 8.400 | 0.673 | 0.907 | 0.983 | 0.145 | 0.145 | 100.000 |
| s_blocks5 | P05 | 0.500 | 479 | 4.200 | 0.747 | 0.936 | 0.988 | 0.110 | 0.132 | 100.000 |
| s_round | P06 | 1.000 | 500 | 0.000 | 0.298 | 0.344 | 0.541 | 0.110 | 0.107 | 100.000 |

**Redundancias (Spearman |ρ| ≥ 0,6, evaluables):**

| A | B | rho |
|---|---|---|
| s_blocks12 | s_blocks7 | 0.940 |
| s_blocks5 | s_blocks7 | 0.907 |
| s_blocks12 | s_blocks5 | 0.869 |
| s_card | s_color_bound | 0.677 |
| s_align_rel | s_blocks5 | 0.649 |
| s_align_rel | s_blocks7 | 0.633 |

**Dependencia del tamaño (ρ de Spearman con n_pendants):**

| variable | rho_con_n_pendants |
|---|---|
| s_color_bound | -0.846 |
| s_align_rel | 0.769 |
| s_blocks12 | 0.687 |
| s_blocks5 | 0.685 |
| s_blocks7 | 0.670 |
| s_halves | 0.494 |
| s_align | 0.471 |
| s_pairs | 0.376 |
| s_total | 0.330 |
| s_scale | -0.250 |
| s_card | -0.194 |
| s_round | 0.110 |
| s_profile | 0.052 |
| s_seriation | 0.011 |
| s_cycle | -0.001 |

### V4: calibración con pares conocidos (align_local)

| par | nota | fichas | n | s_align_local | dirección | pctl_vs_azar | p_barajado (30) |
|---|---|---|---|---|---|---|---|
| UR066 / UR067 | Puruchuco nivel 3 (K-P33) | QU0290#1 / QU0291#1 | 32 / 32 | 0.889 | directo | 98.333 | 0.032 |
| UR064 / UR068 | Puruchuco nivel 2 | QU0288#1 / QU0292#1 | 71 / 73 | 0.989 | directo | 99.333 | 0.032 |
| UR063 / UR073 | Puruchuco nivel 1 | QU0287#1 / QU0297#1 | 111 / 69 | 0.707 | directo | 96.667 | 0.032 |
| UR064 / UR066 | Puruchuco 2 → 3 | QU0288#1 / QU0290#1 | 71 / 32 | 0.304 | directo | 60.667 | 0.548 |
| AS125 / UR247 | Duplicado QU0137/QU0468 (C2) | QU0137#1 / QU0468#1 | 16 / 15 | 0.900 | directo | 98.333 | 0.032 |
| AS159 / AS173 | Urton 2005 (L-P06) | QU0171#1 / QU0185#1 | 35 / 13 | 0.716 | directo | 97.000 | 0.032 |
| UR006 / UR009 | Urton 2005 UR6/UR9 | QU0235#1 / QU0238#1 | 561 / 143 | 0.580 | inverso | 92.000 | 0.032 |
| UR006 / UR021 | Urton 2005 UR6/UR21 | QU0235#1 / QU0250#1 | 561 / 134 | 0.409 | directo | 77.000 | 0.484 |

Pares al azar (300, fichas evaluables de distinto quipu, ≤ 120 cuerdas): mediana 0.250, p95 0.629, máx 1.000.
