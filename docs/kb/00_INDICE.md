# Base de conocimiento: Hackatón Global del Quipu 2026 (Nivel 1)

**Objetivo.** Identificar los quipus del corpus Open Quipu compatibles, en estructura, números y color, con el modelo etnohistórico del quipu de Huánuco (Chupaychu, 1549), con criterios trazables a fuentes históricas.

**Generada:** 2026-11-29. Se hizo con cuatro agentes de revisión y una síntesis. No toca `hackaton-quipu-2026/`.

## Decisiones del equipo (2026-11-29)

- **E1 Modelo oficial:** `data/processed/model_qu1001_cords.csv`, QU1001 con las subsidiarias según la diapositiva (20 bajo c3, 10 bajo c4). Se genera con `src/kb_tools/fix_model_subsidiaries.py`.
- **E2 Foco:** variables explicables, su similitud por variable y las contribuciones, para un **buscador visual** con pesos ajustables. El ranking es un derivado.
- **E3:** las categorías del Protocolo se tratan como **bloques** (12 bloques, 05 §1.2).
- **E4:** no hay "algoritmo de 10 pasos"; se trabaja sólo con las fuentes descritas.

Detalle en 05 (sección "Decisiones del equipo") y §9.

## Archivos

| Archivo | Contenido | Prefijo de citas |
|---|---|---|
| [05_catalogo_patrones.md](05_catalogo_patrones.md) | **EMPEZAR AQUÍ.** Síntesis: patrones de señal (P), ruido (N), contexto (C), validación (V), contradicciones y puntos abiertos | P, N, C, V |
| [01_datos_corpus.md](01_datos_corpus.md) | Ediciones small/medium/large, SQL verificado, diccionario de campos, calidad de datos, perfil del corpus frente a QU1001 y **Pitfalls 1–16** | D-xx |
| [02_modelo_huanuco.md](02_modelo_huanuco.md) | Contexto histórico, concordancia cuerda a cuerda (CSV / diapositiva / Murra), discrepancias, árbol de sumas, color, rasgos R1–R24 y tolerancias T# | M-xx |
| [03_khipufieldguide_patrones.md](03_khipufieldguide_patrones.md) | 36 fieldmarks de KFG (K-P01…K-P36), convenciones de nudos, calidad OKR y 23 features implementables (F01–F23) | K-xx |
| [04_literatura_academica.md](04_literatura_academica.md) | 35 fuentes anotadas (nivel de lectura honesto), 20 patrones L-P, desacuerdos entre autores, analogías de método (Santa, Puruchuco) y controles | L-xx |

## Fuentes primarias y derivadas (`sources/`)

- `mita_transcripcion.md`: transcripción de Murra 1983 (*Chungará* 10), el PDF escaneado.
- `presentacion_transcripcion.md`: diapositivas de Rojas (tabla "Protocolo", p. 5).
- `img/`: páginas renderizadas (presentación, guía y La mit'a).
- `corpus_ficha_summary.csv`: una fila por ficha (588 más QU1001) con descriptores.
- `profile_corpus_output.txt`: salida completa de `src/kb_tools/profile_corpus.py`.
- `kfg_notes/`: notas por página de KFG y catálogo de alias KH ↔ UR ↔ AS (711 khipus).
- `lit_notes/`, `pdfs/`: notas y PDFs abiertos (Urton 2005, FitzPatrick 2024, Ascher Databook, Julien…).

## Scripts (`src/kb_tools/`)

- `profile_corpus.py`: perfil del corpus y tabla por ficha. Se corre con `PYTHONIOENCODING=utf-8 python -I src/kb_tools/profile_corpus.py --csv`.
- `model_arithmetic.py`: verificación del árbol de sumas del modelo.
- `render_pdfs.py`: renderiza los PDFs a PNG.
- `fix_model_subsidiaries.py`: genera el modelo oficial corregido (E1).

## Prompts de las siguientes sesiones

Ver [../prompts/README.md](../prompts/README.md).

## Hallazgos clave en una pantalla

1. **El modelo no cuadra exacto.** El modelo oficial (V-CSV corregido) suma 4028, con Estatal 2000 / Local 1880. El testimonio (Murra) suma 3938. Hay que comparar **proporciones con tolerancia**, no totales exactos (05 §1).
2. **Estándar = números, orden y categorías. Local = color.** La experta, KFG y la literatura coinciden (05 §0).
3. **La señal núcleo es la secuencia de valores en orden, con alineamiento local tolerante** (pares iguales, perfil en U, bipartición, proporciones de bloque y valores redondos) (P01–P06).
4. **El color sólo cuenta en forma relativa:** cambios en los límites de bloque, seriado frente a bandeado y ciclos (P12–P14).
5. **Datos:**
   - Usar medium y la unidad ficha (QU + record_index).
   - Excluir las cuerdas T/M/K.
   - NULL ≠ 0: el 34 % de los colgantes no tiene valor.
   - Marcar duplicados y falsos (05 C2).
6. **Validación:** permutación dentro de la ficha que repita la búsqueda completa, corrección max-T o FDR, controles positivos (Puruchuco, Santa, duplicados de Urton) y negativos.
7. **Candidatos estructurales previos:**
   - 88 fichas con 20–35 colgantes y ≥ 80 % de valores.
   - 8 fichas con exactamente 26 colgantes.
   - Para mirar primero: Puruchuco UR066/UR067 (32 colgantes, totales ~3300–3500), UR064/UR068 (~3500) y Incahuasi QU0481/QU0493 (100 % de valores). Es *contexto*, no un resultado.
