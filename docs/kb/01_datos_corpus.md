# 01 · Datos del corpus Open Quipu y del modelo Huánuco (QU1001)

> Base de conocimiento, Hackatón Global del Quipu 2026. Este documento describe **qué hay en los datos** y **cómo leerlos sin equivocarse**. No interpreta los quipus.
> Todas las cifras salen de consultas reproducibles: `python -I src/kb_tools/profile_corpus.py --csv` [D-08] (salida completa en [D-09]). Las fuentes se citan como [D-xx] (lista en §6).
> Convención: **ficha** = un registro KH dentro de un QU = par (`quipu_id`, `record_index`).

---

## 0. Resumen en 12 líneas

1. Hay tres ediciones de un mismo corpus (OKR 2.1.0, con la selección curatorial de Alejo Rojas): **small** (37.526 cuerdas de nivel 1), **medium** (600 QU, 52.706 cuerdas de todos los niveles) y **large** (medium + 37 tablas fuente) [D-01][D-09].
2. Las tablas `cord` y `quipu` de medium y large son **idénticas**, y small es exactamente el subconjunto de nivel 1 de medium (37.526 de 37.526 valores coinciden en todas las columnas) [D-09].
3. Hay 600 QU, **588 fichas con cuerdas** y 17 QU sin ninguna cuerda. Cinco QU tienen 2 KH (son 2 fichas cada uno) y 4 KH aparecen repartidos en varios QU [D-09].
4. `total_value` es un **valor derivado**: es exactamente la suma de `knot_value_type` de los nudos aceptados (`accepted_knot`). Coincide en 35.761 de 35.761 cuerdas `available` [D-09].
5. En nivel 1, el **33,9 % de las cuerdas no tiene valor** (12.628 `no_knots`, 95 `invalid_contribution`, 1 `omitted_knots`). En todo el corpus no hay **ningún** `total_value = 0`: una cuerda sin nudos queda en NULL, no en 0 [D-09].
6. El nivel 1 **no son solo colgantes**: también incluye cuerdas superiores (T), marcadores (M), nudos (K), lados de barra (A/B/C/F), etc. Small no tiene columna de clasificación, así que en small no se pueden filtrar [D-03][D-09].
7. Las cuerdas superiores tienen dos codificaciones: `okr_level = -1` (155 cuerdas) **o** nivel 1 con `okr_classification = 'T'` (116). Los niveles −2 y −3 son subsidiarias de las superiores [D-09].
8. `recorded_order` es un ordinal **dentro de la ficha** (en subsidiarias, dentro del padre). Tiene huecos en 24 fichas, repeticiones en 6 y no empieza en 1 en 3 [D-09].
9. Las posiciones físicas viven solo en large. La posición de un colgante sobre la principal **no está por cuerda** (`ATTACH_POS` > 0 en solo 3 de 36.998 cuerdas de nivel 1). Está **por grupo** (`okr_cord_cluster.START_POSITION/END_POSITION`). La de los nudos está en `okr_knot_cluster.START_POS` [D-09].
10. **Ninguna** ficha procede de Huánuco ni de la sierra central. Con referencia inca explícita hay: Incahuasi (29 fichas), "Inka, Late Horizon" (15 QU del Dallas Museum of Art, 4 de ellos sin cuerdas), Mollepampa/Playa Miller (QU0080) y Cuzco (1 por procedencia, 11 por museo). El 36 % de las fichas no tiene procedencia [D-09].
11. El modelo QU1001 tiene 26 colgantes (todos con valor), 2 subsidiarias, 6 colores, suma de colgantes = 4.028 y 7 grupos definidos solo en una vista. Por estructura es un quipu "típico" (percentil 44 en número de colgantes). Hay **131 fichas con 20–35 colgantes** y **88** de ellas tienen además ≥80 % de valores [D-07][D-09].
12. Duplicados conocidos dentro del inventario: **KH0140 (QU0137) = KH0483 (QU0468)**. Hay además fichas con advertencias ("prob. made up", "no aplica la llave decimal inca") [D-11][D-12].

---

## 1. Ediciones, tablas, claves e identificadores

### 1.1 Qué contiene cada edición

| Edición | Archivos | Tablas (filas) | Para qué |
|---|---|---|---|
| **small** [D-03] | `small/quipus.sqlite`, `cords.csv`, `quipus.csv` | `cord` (37.526), `quipu` (600, **una sola columna** `quipu_id`) | Primeras consultas. Contiene solo cuerdas de nivel 1 (con valores vacíos incluidos). |
| **medium** [D-04] | `medium/quipus.sqlite`, `cords.csv`, `quipus.csv` | `cord` (52.706, todos los niveles), `quipu` (600) | El esquema de investigación canónico. |
| **large** [D-05] | `large/quipus.sqlite` + `large/csv/*.csv` | 39 tablas: `cord` y `quipu` (idénticas a medium), 25 `okr_*` (de `khipu.db`), 7 `as1_as9_*` (de `AS1-AS9.db`), `accepted_knot` (107.862), `accepted_color` (53.697), `okr_registry` (702), `source_record` (591), `source_manifest` (3) | Medidas físicas, nudos, posiciones, notas y diccionarios. |

Comprobaciones hechas [D-09]:
- `medium.cord == large.cord` y `medium.quipu == large.quipu`: **True**.
- El conjunto de `cord_id` de small es igual al de las cuerdas de nivel 1 de medium. Las columnas `quipu_id`, `recorded_order`, `total_value`, `color_pattern`, `okr_group_id` y `group_spacing_cm` coinciden en 37.526 de 37.526 filas.
- `small.okr_id` coincide en las 37.526 filas con `okr_ids[record_index-1]` de medium.
- Los CSV usan UTF-8 con BOM. Una celda vacía puede ser NULL o una cadena vacía de la fuente: **para distinguirlas, usar SQLite** [D-01].
- En `okr_cord_classification_dc` hay **0 filas**: la tabla existe, pero el diccionario de clasificación de cuerdas está vacío. Los códigos se interpretan con `okr_grouping_class_dc` [D-10].

### 1.2 Esquemas (medium/large) [D-04]

`quipu` (PK `quipu_id`, patrón `QU####`): `alias`, `museum`, `provenance`, `okr_ids` (array JSON ordenado de KH), `image_url`.

`cord` (PK `cord_id`): `quipu_id` (FK), `record_index` (≥1, índice 1-based en `okr_ids`), `recorded_order`, `total_value`, `color_pattern`, `value_status` (CHECK: available/no_knots/omitted_knots/invalid_contribution), `color_status` (CHECK: complete/partial/absent), `okr_level` (≠0), `parent_cord_id` (FK a `cord`), `okr_classification`, `okr_group_id`, `group_spacing_cm`.

`cord` en small: `cord_id`, `quipu_id`, **`okr_id`**, `recorded_order`, `total_value`, `color_pattern`, `okr_group_id`, `group_spacing_cm`. **No tiene** `record_index`, `okr_level`, `parent_cord_id`, `value_status`, `color_status` ni `okr_classification` [D-03].

`cord_id` lleva espacio de nombres: `okr:cord:<CORD_ID>` (52.025 cuerdas) o `as1_as9:cord:<CORD_ID>` (681 cuerdas de KH0002–KH0010 = QU0001–QU0009) [D-09][D-05].

### 1.3 Relación QU ↔ KH ↔ record_index ↔ AS/UR/PE

- **QU** (`quipu.quipu_id`) es el inventario de Open Quipu (600 entradas). **KH** (`KH0002`…) es el identificador público del OKR (registro de 702 en `okr_registry`) [D-01][D-11].
- `okr_ids` tiene 1 KH en 595 QU y 2 KH en 5 QU: QU0073 (KH0074, KH0075), QU0075 (KH0077, KH0078), QU0174 (KH0178, KH0179), QU0194 (KH0199, KH0200) y QU0229 (KH0235, KH0236). Son objetos atados o fragmentos asociados que el OKR registró por separado [D-09][D-11].
- Al revés, un KH puede estar en varios QU: KH0604 (2 QU), KH0605 (3), KH0606 (3) y KH0607 (4). Son los QU0589–QU0600 (Dallas), que **no tienen cuerdas** [D-09].
- Hay 605 referencias KH (597 distintas). 105 KH del registro no están en el inventario, por ejemplo KH0608–KH0630 (Inkawasi, JC001–JC023) y KH0653–KH0657 (Huacones-Vilcahuasi) [D-09][D-11].
- **QU sin cuerdas (17)**: QU0022 y QU0585–QU0600 [D-09].
- **Alias**: el campo `alias` guarda los nombres de investigador separados por `;` (101 QU tienen varios, por ejemplo `AS070;UR035`). Prefijos: UR (Urton) 362, AS (Ascher) 155, PE 56, QU 27 [D-09]. Hay que tener cuidado con la **colisión de nombres**: el alias "QU001"…"QU019" es un código de investigador del OKR (Dallas Museum of Art) y **no** el `quipu_id` de Open Quipu. Por ejemplo, el alias QU001 corresponde a `quipu_id` QU0574 [D-09][D-12].
- `source_record` mapea (QU, record_index) → (fuente, `okr_quipu_id` numérico = `KHIPU_ID` de las tablas fuente, KH). Tiene 582 filas `okr` y 9 `as1_as9` [D-09]. En las tablas fuente de large, `quipu_id` es NULL cuando el registro no está en el inventario: 2.378 filas de `okr_cord` de 33 `KHIPU_ID` [D-09].

### 1.4 Cómo obtener las cuerdas de **una ficha** (SQL verificado)

**Medium / large** (patrón de la guía [D-06] y del README [D-01]). Devuelve 31 cuerdas para KH0002: 14 de nivel 1, 16 de nivel 2 y 1 de nivel 3 [D-09].
```sql
SELECT c.cord_id, c.parent_cord_id, c.okr_level, c.recorded_order, c.total_value,
       c.value_status, c.color_pattern, c.color_status, c.okr_classification,
       c.okr_group_id, c.group_spacing_cm
FROM quipu AS q
JOIN json_each(q.okr_ids) AS kh
JOIN cord AS c ON c.quipu_id = q.quipu_id
              AND c.record_index = CAST(kh.key AS INTEGER) + 1
WHERE q.quipu_id = 'QU0001' AND kh.value = 'KH0002'
ORDER BY c.okr_level, c.parent_cord_id, c.recorded_order, c.cord_id;
```
Si ya se conoce el `record_index`, basta con `WHERE quipu_id=? AND record_index=?`.

**Small** (peculiaridad: no hay `record_index`; la ficha se identifica con `okr_id`) [D-01][D-03]:
```sql
SELECT recorded_order, total_value, color_pattern, okr_group_id, group_spacing_cm
FROM cord
WHERE quipu_id = 'QU0291' AND okr_id = 'KH0304'
ORDER BY recorded_order, cord_id;      -- 32 cuerdas de nivel 1 (verificado)
```
- Filtrar **siempre por `quipu_id` y `okr_id`** a la vez. Si se filtra solo por QU, se mezclan las dos fichas de QU0073, QU0075, QU0174, QU0194 y QU0229 [D-01][D-09].
- En small, los 37.526 registros incluyen las cuerdas T, M, K, etc. de nivel 1, que en small no se pueden distinguir (ver §2.5). Para cualquier análisis de patrones: **usar medium**.

**Grupos de una ficha** (guía [D-06]):
```sql
SELECT okr_group_id, MIN(recorded_order) AS first_cord, MAX(recorded_order) AS last_cord, group_spacing_cm
FROM cord
WHERE quipu_id='QU0001' AND record_index=1 AND okr_level=1 AND okr_group_id > 0
GROUP BY okr_group_id, group_spacing_cm ORDER BY first_cord;
```

**Pasar de `cord` a las tablas fuente (large)**: `okr_cord.CORD_ID = CAST(substr(cord_id, 10) AS INTEGER)` para `okr:cord:` (o el prefijo `as1_as9:cord:` con `as1_as9_cord`). Cada tabla fuente también trae una columna `quipu_id`. Para los nudos: `okr_knot.CORD_ID`. Para los nudos aceptados: `accepted_knot(cord_id, okr_knot_id)` → `okr_knot.KNOT_ID` [D-05][D-09]. Con la tabla completa en pandas es mucho más rápido que un JOIN sobre cadenas en SQLite, porque large no tiene índices [D-01].

---

## 2. Diccionario de campos relevantes para el trabajo de patrones

Leyenda: **M** = medido o registrado en la fuente; **D** = derivado por la curaduría de Open Quipu; **C** = copiado de la fuente sin cambios.

### 2.1 Orden y jerarquía

| Campo | Tipo | Significado y reglas |
|---|---|---|
| `recorded_order` | C | `CORD_ORDINAL` de la fuente: igual en 52.025 de 52.025 cuerdas [D-09]. En nivel 1 es el ordinal a lo largo de la principal **dentro de la ficha**. En subsidiarias es el orden **entre hermanas del mismo padre** (empieza en 1 para 8.705 de 8.707 padres) [D-01][D-09]. No es una distancia. Nunca es NULL. |
| `okr_level` | C | `CORD_LEVEL`. 1 = colgante o cuerda sobre la principal; 2…6 = subsidiaria de nivel n; **−1 = cuerda superior (todas T); −2, −3 = subsidiarias de superiores**. Distribución: −3: 24, −2: 82, −1: 155, 1: 37.526, 2: 13.168, 3: 1.498, 4: 228, 5: 22, 6: 3 [D-09]. Los hijos siempre están un nivel por debajo del padre (2→1, 3→2…; −2→−1, −3→−2). Excepción: 28 cuerdas −2 cuelgan de padres de nivel 1 (as1_as9) [D-09]. |
| `parent_cord_id` | D | Padre resuelto. NULL en todo el nivel 1 y −1. **Huérfanas** (\|nivel\| ≥ 2 sin padre): 16 cuerdas en QU0071 (5), QU0080 (3) y QU0232 (8). Ningún `parent_cord_id` apunta a un `cord_id` inexistente [D-09]. |
| `okr_classification` | C | `CORD_CLASSIFICATION` (la cadena vacía de la fuente se convierte en NULL). Códigos según `okr_grouping_class_dc` [D-10]: **T** = cuerda superior (cuelga en sentido opuesto), **TPA** = colgante en lazo superior, **PA** = colgante en lazo (atado por ambos extremos), **M** = marcador (borlas, hilos sueltos), **K** = nudo (marcador o unión de dos quipus), **X** = extensión, **A–F** = lados de una barra de madera. **S** y **U** no están en el diccionario; probablemente significan "subsidiaria" y "desconocida/sin clasificar", pero no está verificado. Frecuencias en nivel 1: NULL 36.478, M 502, T 116, K 101, C 96, A 91, B 70, PA 32, F 15, S 13, U 7, TPA 3, X 2. En nivel −1: T 155 [D-09]. |

### 2.2 Valor numérico

| Campo | Tipo | Significado y reglas |
|---|---|---|
| `total_value` | D | Suma de `okr_knot.knot_value_type` de los nudos de la cuerda listados en `accepted_knot`. Verificado: 35.761 de 35.761 cuerdas `available` [D-09]. **No incluye** subsidiarias. Nunca vale 0. En nivel 1: mediana 14, p90 331, p99 ≈ 5.229, máximo 320.535 [D-09]. |
| `value_status` | D | **available** (35.761; hay valor), **no_knots** (16.811; la fuente no registra ningún nudo, el valor es NULL), **invalid_contribution** (133; algún nudo tiene un aporte no válido, en general `knot_value_type = 0` o un tipo vacío; el valor es NULL), **omitted_knots** (1; el valor es NULL) [D-04][D-09]. En nivel 1: 24.802 / 12.628 / 95 / 1 [D-09]. |

**Cómo se obtiene el valor a partir de los nudos (large)** [D-05][D-09][D-10]:
- `okr_knot.TYPE_CODE`: **S** (simple, 76.410), **L** (largo, 26.781), **E** (en forma de ocho, 8.471), además de EE, LL, BL (largo con vuelta extra), SP (espiral, vale como un largo), TF (penachado, vale 1) y códigos vacíos (`''`, 152 + 253) (diccionario `okr_knot_type_dc`).
- `knot_value_type` es **el aporte del nudo con su valor posicional ya aplicado**. Un S vale 10, 100, 1.000 o 10.000 según la posición decimal en que está (56.427 / 16.354 / 3.094 / 253 casos). Un L vale el número de vueltas: `knot_value_type == NUM_TURNS` en 21.942 de 22.108 L con vueltas registradas. Un E vale 1 (8.372). Es decir, el valor ya trae el sistema decimal aplicado por quien registró el quipu: **no hay que recalcularlo**.
- `okr_knot.DIRECTION` (S/Z/U), `NUM_TURNS`, `AXIS_ORIENTATION`, `KNOT_ORDINAL` y `CLUSTER_ID` son atributos medidos.
- `okr_knot_cluster`: un grupo de nudos por posición decimal. `START_POS`/`END_POS` son posiciones en cm a lo largo de la cuerda, que en la convención OKR se miden desde el punto de unión (convención no verificada en los datos; confirmar en [D-13]). `START_POS > 0` en 60.080 de 60.169. **`TOTAL_VALUE` vale 0 en las 60.169 filas: no se usa** [D-09].
- Algunas notas de la fuente avisan que **la llave decimal no se aplica**: KH0108/UR1095 (QU0105: "no conforman el sistema posicional de base diez"), KH0581, KH0584 y KH0585 (QU0566, QU0569, QU0570: "no aplica la llave usual de los quipus inca") [D-12]. En esos casos, `total_value` es una suma mecánica sin significado garantizado.

### 2.3 Color

| Campo | Tipo | Significado y reglas |
|---|---|---|
| `color_pattern` | D | Expresiones de color registradas a lo largo de la cuerda. Por cada intervalo de color hay una expresión (en `accepted_color.interval_index` 1…5). Los intervalos **distintos consecutivos** se unen con `" \| "`. Coincide exactamente con la unión de `accepted_color` en 51.094 de 51.401 cuerdas; en el resto se eliminaron los intervalos repetidos o vacíos [D-09]. |
| `color_status` | D | **complete** (51.357), **partial** (77: falta la expresión de algún intervalo; 33 de ellas tienen `color_pattern` NULL), **absent** (1.272: sin color, NULL) [D-09]. En nivel 1: 36.385 / 36 / 1.105. |

**Gramática de `color_pattern`** (códigos de Ascher; operadores de `okr_color_operator_dc`) [D-10][D-09]:
- `A:B` → **mottled** (jaspeado): hilos de más de un color hilados juntos. Aparece en 10.097 cuerdas; las combinaciones más comunes son AB:W 1.229, MB:W 859 y KB:W 787.
- `A-B` → **barber pole** (espiral): dos componentes de color distinto torcidos juntos. 2.303 cuerdas (KB-W 221, AB-W 216).
- `A*B`, `A*B*`, `**`, `*_` → operadores especiales; hay que consultar los databooks. 442 cuerdas.
- `A%B` → "con elemento" (descripciones de Hugo Pereyra). 267 cuerdas.
- `X | Y` → **cambio de color a lo largo de la cuerda** (intervalos distintos). 1.790 cuerdas. **No hay `/`** en ningún `color_pattern` (0).
- Anomalías: el código del diccionario `'DB '` tiene un espacio final, de modo que aparecen 618 patrones del tipo `DB -W` o `DB :W`, **que hay que normalizar quitando espacios**. Hay 14 patrones con componente vacío (`:W`, `:LC`). Hay códigos compuestos que no están en el diccionario (MBW 190, DBW 64, LBW 63, MBT 13, U 12, GW 14…), probablemente sin separador [D-09].
- Diccionario `okr_ascher_color_dc` (64 códigos): código → descripción ISCC-NBS, RGB, familia `COLOR` e `INTENSITY` 1–5. Los colores del modelo son: **W** = white; **KB** = dark brown; **AB** = light brown; **BL** = pale blue; **GG** = grayish green; **MB** = moderate brown; **YB** = light yellowish brown; **B** = moderate yellowish brown; **LK** = black [D-10].
- Fuente cruda: `okr_ascher_cord_color` (56.306 filas) con `COLOR_CD_1..5`, `OPERATOR_1..5`, `RANGE_BEG`/`RANGE_END` (cm del intervalo), `PCORD_FLAG` (1 = color de la principal) y `FULL_COLOR` [D-05].
- Colores más frecuentes en nivel 1: W 9.594, AB 4.767, MB 3.570, B 1.625, YB 1.335 [D-09]. **W domina el corpus**, así que una coincidencia en W aporta poca evidencia.

### 2.4 Grupos y espaciado

| Campo | Tipo | Significado y reglas |
|---|---|---|
| `okr_group_id` | C | `CLUSTER_ID` del OKR: el grupo **definido por el investigador por el espaciado** sobre la principal (o sobre el padre en las subsidiarias). Nunca es NULL. **`0` = sin grupo**: 103 cuerdas de nivel 1, 96 de ellas en QU0368 (UR144, el único quipu con canutos) y el resto en QU0559, QU0474, QU0515 y QU0563 [D-09]. En 2 grupos el `recorded_order` no es contiguo [D-09]. |
| `group_spacing_cm` | C | `SPACING` del grupo, repetido en todas sus cuerdas: **leerlo una vez por grupo**. No hay grupos con más de un valor [D-09]. En nivel 1: NULL 103 (exactamente las cuerdas del grupo 0), `0` en 7.182 cuerdas y >0 en 30.241 [D-09]. **Un 0 es un dato registrado, no un faltante** [D-01][D-06]. Semántica comprobada: en 3.584 de 5.484 pares de grupos consecutivos, `SPACING` = `START_POSITION`(siguiente) − `END_POSITION`(actual), es decir, el hueco **después** del grupo. Hay 160 grupos con SPACING = 0 aunque haya un hueco medible [D-09]. El último grupo puede tener un spacing hasta el final de la principal (KH0002: 40 cm) [D-06]. |

Grupos de colgantes por ficha: mediana 6 (p25 = 2, p75 = 11, máximo 212). 65 fichas tienen un único grupo [D-09].

### 2.5 Medidas físicas (solo large) [D-05][D-09]

| Campo (`okr_cord`) | Tipo | Notas |
|---|---|---|
| `ATTACH_POS` | M | Posición de unión en cm. **En nivel 1 casi nunca está**: >0 en solo 3 de 36.998 cuerdas. En subsidiarias sí: nivel 2 >0 en 11.015 de 13.045 (posición sobre la cuerda padre). En `as1_as9_cord` también hay 0 en nivel 1. **Un 0 en nivel 1 = no registrado**. |
| `okr_cord_cluster.START_POSITION/END_POSITION` | M | **Posición del grupo sobre la principal (cm)**. Es la medida de "distancia" disponible para los colgantes: >0 en 6.108 de 6.733 grupos de nivel 1. Con ella se calcula la distancia entre grupos; el `recorded_order` no sirve para eso. |
| `CORD_LENGTH` | M | Longitud en cm. Nivel 1: 0 en 1.778 cuerdas (no medida o rota); >0: mediana 34,5, máximo 415. |
| `ATTACHMENT_TYPE` | M | R = recto, V = verso, H = nudo simple [D-10]. **U** no está en el diccionario (probablemente "desconocido"). Nivel 1: R 13.073, V 12.314, U 10.845, '' 761. En `as1_as9_cord` es siempre NULL. |
| `TERMINATION`, `FIBER`, `THICKNESS`, `TWIST`, `CORD_NOTES` | M | Diccionarios `okr_termination_dc` (B = roto, C = cortado, K = anudado…) y `okr_fiber_dc` [D-10]. Una cuerda rota (B) puede haber perdido nudos. |
| Canutos (`okr_canuto*`) | M | Solo hay un QU con canutos asignado: **QU0368** (24 canutos). Las tablas `okr_canutito*` no tienen ninguna fila asignada a un QU [D-09]. Para el modelo Huánuco son irrelevantes. |
| `okr_primary_cord` | M | Principal: `PCORD_LENGTH` >0 en 559 de 596 filas asignadas, `STRUCTURE` (P = plegada, B = trenza, W = envuelta) [D-05][D-09]. |

### 2.6 Metadatos de la pieza

`quipu.provenance` y `museum` (texto libre normalizado por la curaduría); `okr_khipu_main` (619 filas: `PROVENANCE`, `REGION`, `EARLIEST_AGE`/`LATEST_AGE`, `DUPLICATE_FLAG`, `COMPLETE`, `ARCHIVE_NUM`, `NOTES`); `okr_regions_dc` (procedencia → macro-región: North, NorthCentral, Central, SouthCentral, South, Unknown); `okr_archive_dc` (agrupación por archivo: Leymebamba, Ica, Circum-Ica, Pachacamac, Nazca, Puruchuco) [D-05][D-10]. **Ojo**: `DUPLICATE_FLAG` y `COMPLETE` valen 0 o NULL en todas las filas, `EARLIEST_AGE`/`LATEST_AGE` valen `0000-00-00` en 502 filas, NULL en 97 y una fecha en 20 (`1600-01-01`). **No se puede usar para fechar ni para detectar duplicados** [D-09].

### 2.7 Modelo de referencia QU1001 (Huánuco) [D-07]

- Mismo esquema que medium (`quipu`, `cord`) y una vista `model_group_spacing`. `quipu_id = QU1001`, alias "Huánuco (modern reconstruction)", `okr_ids = []`, sin museo ni procedencia.
- 28 cuerdas: **26 de nivel 1** (`recorded_order` 1–26, todas `available`, `complete`) y **2 de nivel 2**. En el crudo, `huanuco:cord:3.1` (10, BL) es hija de la #3 y `4.1` (20, BL) de la #4. **Decisión del equipo:** usar `data/processed/model_qu1001_cords.csv`, donde se reasignan según la diapositiva: 3.1 = 20 y 4.1 = 10 (ver 02 D-02; script `src/kb_tools/fix_model_subsidiaries.py`). Las sumas de colgantes no cambian. Su `recorded_order = 1` es local al padre, como en el corpus.
- Valores de nivel 1: 400, 400, 150, 150, 200, 200, 120, 60, 120, 60, 400, 40, 240, 40, 40, 40, 60, 40, 40, 40, 40, 68, 40, 40, 500, 500. Suma = **4.028**; con las subsidiarias, **4.058** [D-07][D-09].
- Colores: W 13, AB 6, W:KB 2, KB 2, GG 2, BL 1 (+2 BL en subsidiarias). Con la gramática de Ascher, `W:KB` se lee como **jaspeado** blanco/marrón oscuro. Si la reconstrucción quiso decir otra cosa (por ejemplo, barber pole `W-KB`), hay que tenerlo en cuenta antes de comparar [D-07][D-10].
- **Grupos**: `okr_group_id` es NULL en todas las cuerdas. Los grupos existen solo en la vista `model_group_spacing` (y en `model_group_spacing.csv`): 7 grupos por rangos de orden, 1–2, 3–6, 7–12, 13–21, 22–24, 25 y 26, con spacing 2, 4, 2, 3, 6, 2 y NULL ("not_applicable"). `spacing_source = 'illustrative'`: **los espaciados del modelo son ilustrativos, no medidos** [D-07]. En las cuerdas, `group_spacing_cm` repite ese valor por grupo y la #26 queda en NULL.
- No tiene nudos, longitudes ni posiciones. Cualquier comparación con el modelo se limita a orden, valor, color y grupo.

---

## 3. Calidad de datos (cifras concretas)

| Aspecto | Cifra | Fuente |
|---|---|---|
| Cuerdas de nivel 1 sin valor | 12.724 de 37.526 (33,9 %): no_knots 12.628, invalid 95, omitted 1 | [D-09] |
| `total_value = 0` | **0** en todo el corpus (un "cero" de khipu, es decir, una cuerda sin nudos, aparece como NULL `no_knots`) | [D-09] |
| Cuerdas `no_knots` que sí tienen nudos en la fuente | 0 (el estado es coherente) | [D-09] |
| Color ausente o parcial | absent 1.272, partial 77 (nivel 1: 1.105 / 36) | [D-09] |
| Fichas con `recorded_order` repetido | 6: QU0002 (una T comparte el #1 con un colgante), QU0373 (#1 y #2 duplicados), QU0474, QU0515 y QU0559 (con cuerdas de grupo 0), entre otras | [D-09] |
| Fichas con huecos en `recorded_order` | 24. Ejemplos: QU0076 (23 huecos), QU0342 (21, empieza en 2), QU0054 (11), QU0211 (11). Los huecos **vienen de la fuente** (por ejemplo, el KHIPU_ID de QU0054 no tiene cuerdas fuera del inventario) | [D-09] |
| Fichas cuyo orden no empieza en 1 | 3 (por ejemplo QU0010, QU0342) | [D-09] |
| Subsidiarias sin padre | 16 (QU0071, QU0080, QU0232) | [D-09] |
| Fichas sin colgantes | 2 (QU0082/KH0085 tiene solo una jerarquía de cuerdas superiores −1/−2/−3) | [D-09] |
| QU sin cuerdas | 17 | [D-09] |
| Cuerdas sin grupo (`okr_group_id = 0`) | 103 (nivel 1) | [D-09] |
| `group_spacing_cm` = 0 vs NULL (nivel 1) | 7.182 ceros registrados vs 103 NULL | [D-09] |
| Procedencia NULL | 225 QU / 211 fichas | [D-09] |
| Duplicados en el inventario | **KH0140/AS125 (QU0137) = KH0483/UR247 (QU0468)**, ambos de Pachacamac (Berlín), 16 y 15 cuerdas. Otros duplicados del OKR (UR044 ≈ AS031; AS067/MA29; UR167 ×2; UR236 ≈ AS181) ya se resolvieron en un único KH | [D-11] |
| Autenticidad o lectura dudosa | KH0273/UR041 (QU0265): "Orig says 'early nazca' **'prob. made up'**". KH0108 (QU0105) y KH0581/84/85 (QU0566/69/70): la llave decimal no aplica. KH0083/UR035 (QU0080): el museo movió los colgantes, así que **el espaciado no tiene valor interpretativo** (el orden se conservó). KH0499/UR263 (QU0484): el fragmento 1 está registrado con orden **invertido** respecto de los fragmentos 2 y 3 | [D-12] |
| Re-introducidos o divididos | KH0023 y KH0600 re-introducidos (ambos sin cuerdas); AS063, AS065, AS162, AS182 y AS215 divididos en dos KH | [D-11] |
| Inconsistencias de tipo en la fuente | `TYPE_CODE` vacío (`''` o ""), 405 nudos; un nudo `'18'`; `DIRECTION` 'null' (texto) en 2 | [D-09] |

---

## 4. Perfil del corpus frente al modelo Huánuco

Definición operativa usada en [D-08]: **colgante** = cuerda de `okr_level = 1` cuya `okr_classification` no está en {T, TPA, M, K, X}. Incluye NULL, PA, A–F, S y U. **Superior** = `okr_level = -1` o clasificación T/TPA. **Subsidiaria** = `okr_level ≥ 2`. `pct_values_available` se calcula sobre los colgantes.

| Descriptor (588 fichas) | Corpus | QU1001 | Percentil del modelo |
|---|---|---|---|
| Nº de colgantes | mediana 32 (p25 = 15, p75 = 74, máximo 1.404) | 26 | 43,7 |
| Fichas con 0 / 1–9 / 10–19 / 20–35 / 36–50 / 51–100 / 101–200 / >200 colgantes | 2 / 91 / 94 / **131** / 57 / 114 / 63 / 36 | — | — |
| Fichas con 22–30 colgantes / exactamente 26 | 81 / 8 | 26 | — |
| Fichas con subsidiarias | 395 (67 %) | sí (2) | 42,5 (en nº de subsidiarias) |
| Fichas con cuerdas superiores | 43 | no | — |
| Fichas con marcadores (M) | 63 | no | — |
| Valores disponibles ≥50 / ≥80 / ≥90 / =100 % | 501 / 324 / 211 / 113 | 100 % | — |
| 20–35 colgantes **y** ≥80 % de valores | **88** (55 de ellas con subsidiarias) | sí | — |
| Suma de colgantes (fichas con algún valor, n = 563) | mediana 717, p75 4.307, máximo 1.017.943 | 4.028 | 73,9 |
| Fichas con suma entre 2.000 y 8.000 | 87 | 4.028 | — |
| Fichas con valor máximo ≥400 | 183 | 500 | 70,9 |
| Nº de `color_pattern` distintos entre colgantes | mediana 5 (máximo 111) | 6 | 62,4 |
| Nº de grupos (`okr_group_id > 0`) | mediana 6 | 7 (solo en la vista) | — |

La lista completa de las 88 candidatas estructurales está en [D-09], sección "Candidatas estructurales". Por ficha se puede filtrar en [D-15].

**Procedencia** (por ficha) [D-09]:
- Sin dato 211; Pachacamac 90; Ica 49; **Incahuasi 29**; Leymebamba 22; Huaquerones 19; Nazca 13; Armatambo 11; y una larga cola de valores. Por macro-región (`okr_regions_dc`): SouthCentral 180, South 53, Central 39, North 34, NorthCentral 8, Unknown 9, sin mapeo 265 [D-09][D-10].
- **Huánuco: 0 fichas** (ni en `provenance` ni en `museum`). **Sierra central: ninguna** procedencia explícita. La más cercana en términos de "sierra" es Leymebamba/Chachapoyas (norte) [D-09].
- Contexto inca explícito en los datos:
  - **Incahuasi** (complejo inca de Cañete): 29 fichas. Una nota dice que UR263 se excavó en la "Second Kallanka" [D-12]. Dos de estas fichas están entre las candidatas estructurales: QU0481/UR260 (24 colgantes, 23 subsidiarias, 100 % valores) y QU0493/UR271 (32 colgantes, 60 subsidiarias, 100 % valores) [D-09].
  - **REGION "Inka, Late Horizon"**: QU0574–QU0584 tienen cuerdas; QU0585–QU0588 y QU16–19 no tienen cuerdas o no están asignados [D-12].
  - **QU0080** (Mollepampa, "Inka, Playa Miller", 588 cuerdas; su espaciado no es interpretable) [D-12].
  - **Cuzco**: 1 ficha por procedencia y 11 por museo (colección Óscar Núñez del Prado, Cuzco) [D-09].
  - **Puruchuco**: 4 fichas por procedencia y 24 por museo [D-09].
- Las etiquetas "administrativo" o "censo" no existen como campo en los datos. La única pista está en notas libres (por ejemplo, la nota de KH0228/UR083: "probablemente tipos de bienes o tipo de persona", con grupos de 15 en un posible tambo inca) [D-12]. Cualquier lectura de un quipu como "censo" es **bibliográfica, no un dato**.

---

## 5. Pitfalls y reglas de manejo (obligatorias para las siguientes sesiones)

1. **Usar medium (o large)** para analizar patrones. Small sirve solo para echar un vistazo: no permite separar colgantes de T/M/K ni ver el estado del valor [D-03][D-09].
2. **La unidad de análisis es la ficha**: (`quipu_id`, `record_index`), o (`quipu_id`, `okr_id`) en small. **No hay que fusionar los KH de un mismo QU** (5 QU con 2 fichas) ni tratar como un solo objeto los QU que comparten un KH (QU0589–QU0600, que en todo caso no tienen cuerdas) [D-01][D-09].
3. **Ordenar siempre por `recorded_order, cord_id` dentro de la ficha y del nivel.** En subsidiarias, ordenar dentro de `parent_cord_id`. No ordenar subsidiarias globalmente: su `recorded_order` reinicia en 1 [D-01][D-06].
4. **Filtrar los colgantes**: `okr_level = 1 AND COALESCE(okr_classification,'') NOT IN ('T','TPA','M','K','X')`. Las cuerdas T pueden **compartir `recorded_order`** con un colgante (QU0002) y meter sus valores en las sumas (QU0002: la T vale 117) [D-09].
5. Las cuerdas superiores son `okr_level = -1` **y también** nivel 1 con T: hay que buscar ambas. Los niveles negativos no son "subsidiarias normales" [D-09].
6. **NULL ≠ 0.** `total_value` NULL (`no_knots`, `invalid_contribution`, `omitted_knots`) significa **valor desconocido**. Un bloque con algún NULL es un **bloque incompleto**: hay que reportar la suma como "≥ x (n de m cuerdas con valor)" y no imputar 0. Aunque en khipología una cuerda sin nudos pueda significar cero, en estos datos no se puede distinguir de una cuerda rota o perdida [D-01][D-06][D-09].
7. **Las sumas por bloque se hacen sobre los colgantes de nivel 1.** Si se incluyen subsidiarias, hay que hacerlo explícitamente y por separado (`total_sum` vs `total_sum_with_subs` en [D-15]). `total_value` de un colgante **no** incluye a sus subsidiarias [D-09].
8. **Ordinal ≠ distancia.** `recorded_order` es una posición ordinal. Las distancias reales solo existen en large: grupo sobre la principal (`okr_cord_cluster.START/END_POSITION`), subsidiaria sobre su padre (`ATTACH_POS`) y nudo sobre la cuerda (`okr_knot_cluster.START_POS`). `ATTACH_POS = 0` en nivel 1 significa "no registrado" [D-09].
9. **Antes de formar bloques, revisar saltos y repeticiones** de `recorded_order` (24 fichas con huecos, 6 con repeticiones). Un hueco puede ser una cuerda perdida, y el bloque que lo contiene queda incompleto [D-09].
10. **Usar `okr_group_id` como agrupación del investigador, no como verdad.** Leer `group_spacing_cm` una vez por grupo. Un `0` es un dato registrado y un NULL es "sin grupo" (`okr_group_id = 0`). No estimar spacings ausentes [D-01][D-06]. En QU0080, el espaciado no es interpretable [D-12].
11. **Comparar con el modelo por orden, proporciones y estructura, no por color.** Los colores son locales a cada quipu (según el experto). Los códigos se comparan **dentro** de un quipu (repeticiones, contrastes, series de 3), no entre quipus. Hay que normalizar `color_pattern`: quitar espacios (`'DB '`), separar intervalos por `" | "` y separar los componentes por `:`/`-`/`*`/`%` antes de contar colores [D-09][D-10].
12. **No reconstruir `total_value` desde `okr_knot_cluster.TOTAL_VALUE`** (siempre 0). Si hace falta, recalcular con `accepted_knot` → `knot_value_type` [D-09].
13. **Marcar las piezas problemáticas** en cualquier ranking: el par duplicado QU0137/QU0468 (contar solo uno); QU0265 (¿falso?); QU0105, QU0566, QU0569 y QU0570 (sin llave decimal); QU0484 (orden del fragmento 1 invertido); las huérfanas en QU0071, QU0080 y QU0232 [D-11][D-12][D-09].
14. **Colisión de nombres "QU"**: "QU001" (alias de investigador, Dallas) ≠ `QU0001` (inventario). Para enlazar, usar siempre `quipu_id` + `okr_ids` [D-09].
15. **Proporciones**: el modelo suma 4.028 en nivel 1. Al comparar proporciones, dividir cada bloque por el total **de las cuerdas con valor** e informar la cobertura. Una ficha con 80 % de valores puede tener proporciones sesgadas [D-07][D-09].
16. **En el modelo, los grupos y spacings son ilustrativos** (`spacing_source='illustrative'`) y `okr_group_id` es NULL. Para segmentar el modelo hay que usar la vista `model_group_spacing`, no `okr_group_id` [D-07].
17. **Modelo oficial = `data/processed/model_qu1001_cords.csv`** (subsidiarias corregidas según la diapositiva). No usar `data/raw/cords.csv` en el análisis; queda sólo como origen trazable.

---

## 6. Fuentes

| ID | Fuente | Ruta / URL |
|---|---|---|
| D-01 | README de Open Quipu (ediciones, esquema, consultas de ejemplo, NULL ≠ 0, spacing) | `hackaton-quipu-2026/dataset/raw/open-quipu/README.md` |
| D-02 | Licencias (MIT; aviso OKR) y checksums | `.../open-quipu/LICENSE`, `LICENSE-OKR.txt`, `SHA256SUMS` |
| D-03 | Edición small | `.../open-quipu/small/quipus.sqlite` (+ `cords.csv`, `quipus.csv`) |
| D-04 | Edición medium (esquema con CHECKs) | `.../open-quipu/medium/quipus.sqlite` (+ CSV) |
| D-05 | Edición large (39 tablas) | `.../open-quipu/large/quipus.sqlite` y `large/csv/*.csv` |
| D-06 | Guía de los organizadores "Cómo reconstruir un quipu" (QU0001/KH0002) | `C:/Users/LENOVO/Documents/home/Hackatones/Quipu/guia-reconstruir-un-quipu.pdf` |
| D-07 | Modelo Huánuco QU1001 | `C:/Users/LENOVO/Documents/home/Hackatones/Quipu/data/raw/quipus.sqlite`, `cords.csv`, `quipus.csv`, `model_group_spacing.csv` |
| D-08 | Script de perfilado (reproducible) | `C:/Users/LENOVO/Documents/home/Hackatones/Quipu/src/kb_tools/profile_corpus.py` |
| D-09 | Salida completa del script (todas las cifras de este documento) | `C:/Users/LENOVO/Documents/home/Hackatones/Quipu/docs/kb/sources/profile_corpus_output.txt` |
| D-10 | Diccionarios del OKR en large: `okr_ascher_color_dc`, `okr_color_operator_dc`, `okr_grouping_class_dc`, `okr_knot_type_dc`, `okr_attachment_dc`, `okr_termination_dc`, `okr_fiber_dc`, `okr_structure_dc`, `okr_regions_dc`, `okr_archive_dc` | `.../open-quipu/large/quipus.sqlite` (o `large/csv/okr_*_dc.csv`) |
| D-11 | Registro KH (`okr_registry.comments`: duplicados, divisiones, re-introducciones) | `.../open-quipu/large/csv/okr_registry.csv` |
| D-12 | Metadatos y notas del investigador (`okr_khipu_main.NOTES`, `REGION`, `PROVENANCE`) | `.../open-quipu/large/csv/okr_khipu_main.csv` |
| D-13 | Open Khipu Repository (semántica de campos OKR; **no consultado en esta sesión**, para confirmar convenciones marcadas como "no verificado") | https://github.com/khipulab/open-khipu-repository · DOI https://doi.org/10.5281/zenodo.18025748 |
| D-14 | Khipu Field Guide databook (**no consultado en esta sesión**) | https://www.khipufieldguide.com/databook/excel_khipus/ |
| D-15 | Tabla de rasgos por ficha (589 filas = 588 fichas + QU1001) | `C:/Users/LENOVO/Documents/home/Hackatones/Quipu/docs/kb/sources/corpus_ficha_summary.csv` |

### Columnas de [D-15]
`quipu_id, record_index, okr_id, alias, museum, provenance, n_cords_all, n_level1, n_pendants, n_subsidiaries, n_top, n_markers, max_level, n_values_available, pct_values_available, total_sum (colgantes con valor), total_sum_with_subs, max_value, n_groups (okr_group_id>0 entre colgantes; 0 en QU1001 porque su agrupación está en la vista), n_distinct_colors (color_pattern distintos entre colgantes, sin normalizar), pct_color_complete, order_min, order_max, order_dups, order_gaps`.
