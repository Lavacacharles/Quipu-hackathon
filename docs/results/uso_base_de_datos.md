# ¿Cómo usamos la base de datos de quipus?

1. **Fuente.** Usamos la edición *medium* de Open Quipu (`dataset/raw/open-quipu/medium/quipus.sqlite`), abierta sólo en lectura. Unimos las tablas `quipu` y `cord`. No usamos *small* porque no permite filtrar los colgantes.
2. **Unidad de análisis.** La unidad es la **ficha** (`quipu_id` + `record_index`), porque un mismo QU puede tener varios registros. En total son 588 fichas.
3. **Colgantes.** Nos quedamos con las cuerdas de `okr_level = 1` y quitamos las clasificadas como superiores, marcadores o rotas (T, TPA, M, K, X). Las ordenamos por `recorded_order` y `cord_id`. Las subsidiarias se agregan aparte y nunca se suman al valor del colgante.
4. **Vacío ≠ 0.** Una cuerda sin nudos queda como NULL, no como 0. Un bloque con NULL se reporta como "≥ x (n de m)".
5. **Color relativo.** Normalizamos `color_pattern` y lo recodificamos por orden de aparición dentro de cada ficha (A, B, C…). Nunca comparamos códigos de color absolutos entre quipus.
6. **Calidad.** Una ficha es evaluable si tiene ≥ 50 % de valores (fuerte si tiene ≥ 80 %). Marcamos los duplicados (QU0468 = QU0137), las piezas sospechosas y los huecos de orden: quedan **500 evaluables y 88 no evaluables**.
7. **Modelo de referencia.** El quipu de Huánuco (QU1001, 26 colgantes, total 4028) con las subsidiarias corregidas según la diapositiva, dividido en 12 bloques de servicios (B01–B12).
8. **Variables por ficha.** Calculamos 41 variables intrínsecas: conteos, total, escala, redondez (múltiplos de 10/20/40/100), pares iguales, perfil en U, bipartición, sumas internas, color relativo y Benford.
9. **Similitud por variable con el modelo.** Calculamos 15 similitudes en [0, 1], cada una con su evidencia. Las principales son:
   - un alineamiento tolerante de la secuencia de valores (±25 %, en ambas direcciones);
   - la segmentación óptima en los 12 bloques del modelo;
   - el perfil, los pares, la redondez, el total, el número de cuerdas, la escala y el color relativo.
10. **Puntaje explicable.** `S_f` es la media ponderada de las 15 similitudes (núcleo = 1, apoyo = 0,5, color = 0,25), con la contribución de cada variable. Los pesos se pueden ajustar.
11. **Validación.** Comprobamos que el método se comporta como debe:
    - el modelo contra sí mismo da 1;
    - si se baraja su orden, caen las variables de orden;
    - la versión de Murra del modelo da 0,92;
    - el método detecta 6 de 8 pares de quipus relacionados conocidos (Puruchuco, el duplicado QU0137/QU0468 y los pares de Urton 2005).
12. **Visor.** Con las mismas variables comparamos cada grupo de cuerdas con los grupos del mismo tamaño de otros quipus. Así generamos los vecinos "Overall" (`combined_neighbors`) de `group-patterns.json` para el visor 3D.

## Resultado

- Hay un ranking de las 500 fichas evaluables según su compatibilidad con el modelo de Huánuco, y cada puesto se explica variable por variable.
- **Primer lugar: QU0150 (UR1138/AS138, Ica)**, con S = 0,65. Sigue el orden del modelo desde las guarniciones hasta los servicios del tambo, con 13 de 18 cuerdas alineadas dentro de ±25 % (200/200 ↔ 160/160, 400 ↔ 450, 240 ↔ 220, 40-40-60-40 ↔ 50-50-60-40).
- Ninguna ficha se acerca al modelo completo (el máximo del corpus es 0,65, frente a 1,0 del modelo). La compatibilidad es **parcial y por tramos**.
- El visor muestra para 5 086 grupos sus vecinos más parecidos según estas variables, con el puntaje frente a Huánuco del quipu de cada vecino.
