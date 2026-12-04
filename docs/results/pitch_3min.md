# Pitch de 3 minutos · guion

Sigue la presentación actual (`hackaton-quipu-2026/presentation/pitch/pitch-body.tex`). En el formato de 3 minutos se omiten las slides 3 (corpus) y 9 (controles). Unas 400 palabras habladas más 15 s de demo.

## Estructura

| Slide | Tiempo | Mensaje central |
|---|---|---|
| 1 · Título | 0:00–0:25 | Gancho: comparar quipus a mano es inmanejable |
| 2 · El reto | 0:25–0:45 | Partimos de un quipu que sí sabemos leer: Huánuco 1549 |
| 4–5 · Modelo de prueba | 0:45–1:00 | La forma completa de Huánuco no aparece en el corpus |
| 6 · Cinco candidatos | 1:00–1:20 | Lugares donde mirar; solo KH0127 supera su control |
| 7 · Variable por variable | 1:20–2:00 | 15 preguntas simples, cada una con su evidencia |
| 8 · Visor 3D | 2:00–2:45 | El buscador visual: grupo contra grupo, a un clic (demo) |
| 11 · Equipo | 2:45–3:00 | Qué no afirmamos y cierre |

## Guion

### Slide 1 · Título (0:00–0:25)

> ¿Se han preguntado cómo podemos comparar quipus? El quipu de Huánuco tiene 26 cuerdas; uno de Ica tiene 35. Cuerda contra cuerda, eso da 910 combinaciones. Si lo comparamos con los 500 quipus que se pueden evaluar, son más de 719 mil. Y si comparamos cada grupo de cuerdas con los grupos de su mismo tamaño, casi 1,9 millones. Por eso analizamos los patrones de formación de los quipus, y encontramos una manera de hacer esa comparación simple y entendible.

### Slide 2 · El reto (0:25–0:45)

> Partimos de un quipu que sí sabemos leer. En 1549, los chupaychos de Huánuco declararon sus servicios de trabajo a partir de un quipu. La reconstrucción moderna lo lee en dos bloques: uno para el Estado, que suma 2000, y uno local, que suma 1880. Nuestra pregunta: ¿qué quipus arqueológicos conservan esa forma?

### Slides 4–5 · Modelo de prueba (0:45–1:00)

> Convertimos ese modelo en reglas verificables y las probamos contra el azar, barajando 999 veces los valores dentro de cada quipu. Primer resultado: ningún quipu del corpus reproduce la forma completa de Huánuco. No la forzamos: la reportamos.

*En pantalla, slide 5: señalar solo la última línea ("Ningún quipu tiene la plantilla completa").*

### Slide 6 · Cinco candidatos (1:00–1:20)

> Lo que sí encontramos son lugares donde mirar. Este ranking evalúa tramos de 26 cuerdas por su estructura, sus números y su color. La columna Control es la parte honesta: barajamos 50 veces los valores de cada candidato, y solo KH0127 supera a sus propias barajas.

### Slide 7 · Variable por variable (1:20–2:00)

> Además comparamos cada quipu con Huánuco, variable por variable. Son 15 preguntas simples: ¿sigue el orden de los valores? ¿Reparte el total como los 12 servicios? ¿Usa números redondos? ¿Tiene un tamaño parecido? ¿Cambia de color en los mismos lugares? Cada respuesta va de 0 a 1 y trae su evidencia, y cada barra muestra de dónde sale el puntaje. El primero, QU0150 de Ica, tiene 13 de 18 cuerdas a menos del 25 % de Huánuco y en su mismo orden: 450 frente a 400 tejedores, 220 frente a 240 pastores. Pero su puntaje es 0,65 de 1: el parecido es parcial y por tramos.

### Slide 8 · Visor 3D (2:00–2:45)

> Y aquí todo se vuelve visual. Reconstruimos los 588 registros en 3D, y cada nudo conserva su dato de origen. En el visor abrimos KH0127 y elegimos un grupo: aparecen sus ocho grupos más parecidos de otros quipus, calculados con las mismas variables (orden, pares iguales, números redondos, escala y color). Cada vecino muestra por qué se parece y qué tan cerca está su quipu de Huánuco.

*Demo en vivo, hasta 15 s: tener KH0127 abierto antes de empezar.*

### Slide 11 · Equipo (2:45–3:00)

> Dos cosas que no afirmamos: el ranking variable por variable aún no tiene prueba contra el azar, y una estructura compatible es evidencia, no una traducción. Somos Coinage, y el código está abierto.

## De dónde sale cada cifra

| Cifra | Fuente |
|---|---|
| 26 cuerdas (Huánuco), 35 (QU0150), 910 = 26 × 35 | `data/processed/features_ficha.parquet`, columna `n_pendants` |
| 719 082 comparaciones cuerda a cuerda | Suma de `n_pendants` × 26 sobre las 500 fichas evaluables (`features_ficha.parquet`) |
| ≈ 1,9 millones (1 864 008) comparaciones entre grupos | Suma de `searched_groups` de los 5 086 grupos de `data/processed/front/group-patterns.json` |
| 2000 / 1880, 1549, chupaychos | Slide 2 (`pitch-body.tex`) |
| 999 barajas; ningún quipu con la plantilla completa | Slides 4 y 5 (`generated/results.tex`) |
| Tramos de 26 cuerdas; KH0127 con control 1/50 | Slide 6; `paper.tex`, sección "Ranking five candidates" |
| 15 variables, 500 evaluables, 0,65, 13 de 18, ±25 %, 450 ↔ 400, 220 ↔ 240 | `docs/results/uso_base_de_datos.md` (§9 y "Resultado"); `generated/results.tex` (`RLevelOneTop…`) |
| 588 registros en 3D; 8 vecinos; 5 componentes | Slide 8; `src/quipu/front_export.py` (`N_NEIGHBORS`, `GROUP_WEIGHTS`) |
| "Aún sin prueba contra el azar" | Slide 7; no existe `s3_reporte.md` |
