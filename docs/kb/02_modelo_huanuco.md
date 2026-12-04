# 02 · El modelo de referencia: el "quipu de Huánuco" (Chupaychu, 1549)

> Documento de base de conocimiento del equipo. Hackatón Global del Quipu 2026.
> Preparado el 2026-11-29. Citas en formato [M-0x, p. N]; lista de fuentes en §8.
> Transcripciones completas: [`sources/presentacion_transcripcion.md`](sources/presentacion_transcripcion.md), [`sources/mita_transcripcion.md`](sources/mita_transcripcion.md).
> Cálculos reproducibles: `src/kb_tools/model_arithmetic.py` (aritmética, rachas, prefijos) y `src/kb_tools/render_pdfs.py` (render de PDFs).

> **DECISIÓN DEL EQUIPO (2026-11-29)**: el modelo oficial del equipo es **`data/processed/model_qu1001_cords.csv`**. Es QU1001 con las subsidiarias reasignadas **según la diapositiva** (tabla p. 5): **20 bajo la cuerda 3** (Huayna Cápac) y **10 bajo la cuerda 4** (Tupac Inca Yupanqui). El CSV crudo `data/raw/cords.csv` las tenía cruzadas y se conserva sin cambios para trazabilidad. Se genera con `src/kb_tools/fix_model_subsidiaries.py`. Ver D-02. Las 6 categorías locales se tratan como **bloques**. El "algoritmo de 10 pasos" no existe en las fuentes: se trabaja sólo con las fuentes descritas aquí.

**Resumen en 6 líneas**

1. El modelo es una **reconstrucción moderna** (Alejo Rojas) de un *khipu* que **no se conserva**. Sólo sobrevive su lectura, puesta por escrito por un escribano en la visita de 1549 a los Chupaychu de Huánuco [M-05, p. 78–79; M-07].
2. El registro QU1001 (CSV) tiene **26 colgantes + 2 subsidiarias**. Los colgantes suman **4028**, y **4058** con las subsidiarias. La diapositiva propone **4000 = 2000 Estatal + 2000 Local** [M-01, p. 7].
3. Bloque Estatal: (800 + 700) + 500 = **2000**, cuadra exacto. Bloque Local: (800 + **580**) + 500 = **1880**, no 2000. El "700" local de la diapositiva **no es una suma**: es el espejo del 700 estatal (300 + 400) [M-04].
4. Lo **fuerte** (explícito en el testimonio): el orden de los servicios, los valores redondos en múltiplos de 40 (= 1 hogar por *pachaka*), los pares de valores iguales (400/400, 150/150, 200/200, 500/500), lo estatal/lejano antes que lo local y los 4000 hogares.
5. Son **decisiones de reconstrucción**: los colores, los espaciados, las subsidiarias 10/20, la posición y los valores de los mineros, sal = 40, cargadores = 40, y la partición 2000/2000.
6. Murra advierte que **sumar a los mit'ayuq es problemático** y que lo significativo es "la secuencia y agrupación de las etnocategorías, más las proporciones" [M-05, p. 82].

---

## 1. Contexto histórico

### 1.1 Quién, cuándo, dónde, por qué

- **Qué:** la *visita general* de 1549 la ordenó el "pacificador" Pedro de La Gasca. Se nombraron **72 equipos de inspectores** "para evaluar la población que quedaba y los demás recursos". La triangulaban frailes dominicos [M-05, p. 78]. Según la literatura secundaria, la visita a los Chupaychu la hicieron **Juan de Mori (Mari) y Hernando Alonso Malpartida** [M-10; nombre no verificado en fuente primaria].
- **Dónde:** cuenca del Pillkumayu, hoy Huallaga (Huánuco, Perú). La resistencia inka retuvo la región casi diez años. León de Huánuco recién se fundó en 1542 y los sobrevivientes se repartieron entre encomenderos [M-05, p. 78]. El mapa de la presentación ubica Huánuco Pampa, Pumpu y Hatun Xauxa [M-01, p. 2].
- **Quiénes:** los **Chupaychu** ("chupachos"), principal grupo étnico del valle. El protocolo los describe como **4 *waranga* ≈ 4.000 unidades domésticas**, con **dos *waranga* a cada lado del río** [M-05, p. 79]. Diapositiva: "1549 · Provincia inca · Grupo étnico chupaycho · 4 huarangas · 'Lo que daban al inca'" [M-01, p. 2].
- **Cómo se produjo el texto:** "Los inspectores se dieron cuenta que gran parte de la información que se les pedía la podían acumular citando los *khipu*". Acudieron a los señores locales y a sus ***khipu-kamayuq***, que "habían continuado anudando los datos demográficos y otra información cuantitativa" [M-05, p. 78–79]. El escribano anotó la lectura en castellano a través de un intérprete, "Diego yndio ladino" [M-05, p. 80]. Es "a report (...) written by a European scribe, based on an Andean's reading of a khipu" [M-06].
- **Por qué:** los cuestionarios de Lima preguntaban qué "servicio hacía esta dicha provincia (...) al ynga en el Cuzco y fuera de él". Los españoles querían saber qué obligaciones había impuesto el Inca para fijar el tributo de la encomienda [M-05, p. 79; M-06]. La pregunta sobre oro y plata fue "una obsesión europea" [M-05, p. 79].
- **Transmisión del texto:** Domingo Angulo empezó a publicar la visita en 1920. **Marie Helmer** (1955) localizó y publicó el protocolo de 1549 ("La visitación de los yndios Chupachos: Inka et encomendero"), reeditado en la edición de Murra de la visita de **Iñigo Ortiz de Zúñiga (1562)** [M-05, p. 91, n. 2; p. 94; M-07; M-08]. Murra numeró las **26 cuerdas** y las categorizó: "Los números de las cuerdas y la categorización de ellas son mías". El orden es el del escribano, "sin cambio alguno" [M-05, p. 91, n. 9].

### 1.2 Administración decimal

- Jerarquía decimal inca: *pachaka* = 100 unidades domésticas; *waranga* = 1000. Las cuotas se fijaban como **proporción**. Para los artesanos, "lo que importa no es la cifra como tal, sino la proporción: **una unidad doméstica por cada *pachaka*** (...) un total de tres artesanos" [M-05, p. 81]. Con 4 *waranga* = 40 *pachaka*, **1 hogar por pachaka = 40**.
- "Los **múltiplos de cuatro** (el número de *waranga* entre los Chupaychu) que se usaron para calcular las proporciones de los *mit'ayuq* son únicos en el *corpus*" [M-05, p. 82].
- La cifra 4000 es **administrativa, no demográfica**. "para completar la cifra de 4.000, la administración cuzqueña tuvo que quitar varias centurias al grupo vecino de los Yacha (...) hubo que violentar las etnias efectivas" [M-05, p. 79; n. 7: tres *pachacas* Yacha juntadas con los Chupachos]. Hadden mostró que "las cien casas" de una *pachaka* eran de hecho cinco poblados cercanos [M-05, p. 91, n. 5; M-11].
- La división geográfica (2 + 2 *waranga* por el río) **no es** la división Estatal/Local del modelo [M-04].
- Literatura general sobre administración decimal: Julien 1988 [M-12].

### 1.3 Advertencias de la fuente sobre el uso aritmético

- "Es probable que el protocolo de 1549 no transcriba todo lo que estuvo incluido en el registro original y (...) que el escribano europeo haya apuntado algunas cifras fuera de su orden andino" [M-05, p. 79].
- "Algunos han tratado de usar las cifras de estos *mit'ayuq* aritméticamente, sumando los 'yndios' proporcionados (Helmer 1955; Mendizábal 1966). **Pero estas cifras no son comparables**" [M-05, p. 82]. El modelo de Rojas, que suma, entra en esa tradición: es una hipótesis de trabajo, no un hecho de la fuente.
- Hay omisiones conocidas: el santuario de Huanacauri, los caminos y los tubérculos [M-05, p. 82–83]. Lohmann Villena era escéptico de cifras tan altas [M-05, p. 91, n. 10].

---

## 2. Concordancia maestra (una fila por cuerda del modelo)

**Columnas:**

- **QU1001:** `recorded_order` en `cords.csv` [M-03].
- **Diap.:** número de cuerda en la lista española de la presentación (23 cuerdas) [M-01, p. 3–4].
- **Murra/EN:** número de Murra 1983 = traducción inglesa de World History Commons, ambas con 26 cuerdas [M-05; M-06].
- **Valores:** Testimonio (Murra) / Diapositiva / Tabla p. 5 / CSV.
- **Color:** código Ascher del CSV, seguido del color dibujado en el diagrama [M-01, p. 6] tras "/".
- **G (sp):** grupo del modelo y espaciado ilustrativo (cm, distancia *después* del grupo) [M-03].
- **E/L:** Estatal o Local según la tabla. **Cat.:** categoría 1–6 de la tabla [M-01, p. 5].

| QU1001 | Diap. | Murra/EN | Servicio (ES / EN) | Testim. | Diap. | Tabla p5 | CSV | Color CSV / diagrama | G (sp) | E/L | Cat. | Subsidiaria / notas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | Albañiles, "hazer paredes" en Cuzco, a la continua / masons building walls | 400 "yndios e yndias" | 400 | 400 | 400 | W / blanco | 1 (2.0) | E | — | Murra: quizá 400 = 200 parejas [M-05, p. 79] |
| 2 | 2 | 2 | Agricultores, "sembrar chácaras en el Cuzco", camarico / planting fields in Cuzco | 400 | 400 | 400 | 400 | **W:KB** / rayado blanco-marrón | 1 (2.0) | E | — | Murra: 1 y 2, una macrocategoría [n. 12] |
| 3 | 3 | 3 | Yanaconas de Guaynacava (Huayna Capac) / personal attendants of Guayna Capac | 150 | 150 | 150 | 150 | KB / marrón rojizo | 2 (4.0) | E | — | **Sub 3.1 = 20 (BL)** en el modelo corregido (crudo: 10) = Murra c.8 "guarda del cuerpo de Guanacava". Ver D-02 |
| 4 | 4 | 4 | Guarda del cuerpo de Topa Inga Yupangue después de muerto / guarding Topa Ynga Yupanqui's body | 150 | 150 | 150 ("Yanaconas de Tupac Inca Yupanqui") | 150 | KB / marrón rojizo | 2 (4.0) | E | — | **Sub 4.1 = 10 (BL)** en el modelo corregido (crudo: 20) = Murra c.5 "guarda de sus armas" (de Topa Inga). Ver D-02 |
| (sub) | — | 5 | Guarda de sus armas / guarding his weapons | 10 | — (omitida) | 10 "Yanaconas de TIY" (celeste) | 10 (4.1 corregido; crudo 3.1) | BL / azul | — | E | — | Colgante en el testimonio; subsidiaria en el modelo |
| 5 | 5 | 6 | Guarda de los Chachapoyas / guarding Chachapoyas ("Mitmas a Chachapoyas") | 200 | 200 | 200 | 200 | W / blanco | 2 (4.0) | E | — | Murra: servicio militar (c. 6, 7, 25 = guerra del norte) [p. 82] |
| 6 | 6 | 7 | Guarda de Quito / guarding Quito ("Mitmas a Quito") | 200 | 200 | 200 | 200 | W / blanco | 2 (4.0) | E | — | — |
| (sub) | — | 8 | Guarda del cuerpo de Guaynacava muerto / guarding Guayna Capac's body | 20 | — (omitida) | 20 "Yanaconas de HC" (celeste) | 20 (3.1 corregido; crudo 4.1) | BL / azul | — | E | — | Murra: "parece haber sido añadida ulteriormente o registrada fuera de orden" [p. 80] |
| 7 | 7 | — (sin número; precede a c.1) | Mineros de oro / gold miners | "de cada cient indios hechaban tres" → 3 × 40 = 120 (Murra: 3 ♀ + 3 ♂ por centuria = **240**) | 3/100 | 120 | 120 | **AB** / **blanco** | 3 (2.0) | L | 1 Extractores | ⚠ D-03, D-10 |
| 8 | 8 | — | Mineros de plata / silver miners | "sesenta yndios y sesenta yndias" (Murra: la mitad = **120**) | 60 + 60 | 60 | 60 | AB / blanco | 3 (2.0) | L | 1 | ⚠ D-03 |
| 9 | 9 | 9 | Plumas / making feathers | 120 | 120 | 120 | 120 | AB / blanco | 3 (2.0) | L | 1 | "crudos", jóvenes solteros [p. 80] |
| 10 | 10 | 10 | Miel / extracting honey | 60 | 60 | 60 | 60 | AB / blanco | 3 (2.0) | L | 1 | ídem |
| 11 | 11 | 11 | Cumbicos (tejido fino) / weaving fine cloth | 400 | 400 | 400 | 400 | W / **ocre** | 3 (2.0) | L | 2 Tejedores | Primeras cuerdas "sin salir de su valle" [p. 80] |
| 12 | 12 | 12 | Tinturas y colores / dyes | 40 | 40 | 40 | 40 | W / ocre | 3 (2.0) | L | 2 | — |
| 13 | 13 | 13 | Guardar las ovejas (camélidos) / guarding camelids | 240 | 240 | 240 | 240 | AB / blanco | 4 (3.0) | L | 3 Pastores | — |
| 14 | 14 | 14 | Guarda de chácaras (maíz) del valle / guarding fields | 40 | 40 | 40 | 40 | W / ocre | 4 (3.0) | L | 4 Productores | Murra agrupa 13–15 ("la guarda") [p. 81] |
| 15 | 15 | 15 | Sembrar ají / planting chili | 40 | 40 | 40 | 40 | W / ocre | 4 (3.0) | L | 4 | — |
| 16 | 16 | 16 | Hacer sal / making salt | **"unas veces 60 y otras 45"** (Murra) | "60 … y otras 40 e 50" | **40** | **40** | W / ocre | 4 (3.0) | L | 4 | ⚠ D-04 (EN: "60 (sometimes 45)") |
| 17 | 17 | 17 | Hacer la coca / raising coca | 60 personas (llevaban "200 costales y otras 40") | 60 | 60 | 60 | W / ocre | 4 (3.0) | L | 4 | ⚠ D-05: 200/40 son costales, no personas |
| 18 | 18 | 18 | Andar con el Inca a tomar venados / deer hunting | 40 | 40 | 40 | 40 | AB / blanco | 4 (3.0) | L | 5 Cazadores | Murra duda: ¿con los "crudos" (9–10) o con los artesanos? [p. 81] |
| 19 | 19 | 19 | Hacer suelas / sandals | 40 | 40 | 40 | 40 | W / ocre | 4 (3.0) | L | 6 Artesanos | 1 hogar por pachaka [p. 81] |
| 20 | 20 | 20 | Carpinteros, platos y escudillas / carpenters | 40 | 40 | 40 | 40 | W / ocre | 4 (3.0) | L | 6 | — |
| 21 | 21 | 21 | Olleros / potters | 40 | 40 | 40 | 40 | W / ocre | 4 (3.0) | L | 6 | — |
| 22 | — | 22 | Guarda del tambo de Guanuco / guarding the tampu | 68 | — (omitida) | 68 (azul) | 68 | BL / azul | 5 (6.0) | "Local (otros)" | otros | Murra: 22–25 = servicios en Huánuco Pampa [p. 81] |
| 23 | — | 23 | Llevar cargas de tambo (Bonbón, Sutun Cancha) / carrying loads | **80** | — | **80** (verde) | **40** | GG / verde | 5 (6.0) | otros | otros | ⚠ **D-06: el CSV pone 40** |
| 24 | — | 24 | Guarda de las indias del Inca / guarding the Inca's women | 40 | — | 40 (verde) | 40 | GG / verde | 5 (6.0) | otros | otros | Guardianes de las *aqlla* [n. 41] |
| 25 | 22 | 25 | Guerra y hamacas, "e yban a Quito" / war and litter carriers | 500 | 500 | 500 | 500 | W / **crema** | 6 (2.0) | **E** | — | Murra la agrupa con 22–24 (Huánuco Pampa) |
| 26 | 23 | 26 | Sembrar y otras cosas sin salir de sus tierras / farming at home | 500 | 500 | 500 | 500 | **W:KB** / rayado blanco-marrón | 7 (—) | **L** | — | Murra: agricultura como la 14 [p. 82] |

**Equivalencia de numeraciones:**

- Murra 1–4 → QU1001 1–4. Murra 5 → sub 4.1 (corregido; en el crudo, 3.1). Murra 6–7 → QU 5–6. Murra 8 → sub 3.1 (corregido; en el crudo, 4.1).
- Mineros (sin número en Murra) → QU 7–8.
- Murra 9–26 → QU 9–26, con el mismo número.
- Diapositiva: 1–6 = QU 1–6; 7–21 = QU 7–21; 22–23 = QU 25–26.
- QU1001 contiene **todas** las cuerdas de Murra más los dos mineros: 24 + 2 colgantes y 2 subsidiarias = 28 cuerdas.

### 2.1 Discrepancias detectadas (marcadas explícitamente)

| ID | Discrepancia | Fuentes en conflicto | Tratamiento sugerido |
|---|---|---|---|
| **D-01** | **Tres numeraciones distintas.** La diapositiva tiene 23 cuerdas y omite Murra 5, 8, 22, 23 y 24; inserta oro y plata como 7–8. Murra y la traducción inglesa tienen 26. QU1001 tiene 26 colgantes porque son los 23 de la diapositiva más Murra 22–24, y lleva Murra 5 y 8 como subsidiarias. | M-01 p. 3–4; M-05 p. 79–82; M-06; M-03 | Usar siempre `recorded_order` de QU1001 y citar el número de Murra entre paréntesis. |
| **D-02** | **Subsidiarias 10 y 20.** En el testimonio son colgantes propios (Murra 5 y 8). El modelo las cuelga de los dos 150. La asignación se **cruza** según la fuente. Tabla p. 5: 10 = "Yanaconas de **Tupac Inca Yupanqui**" (tras la fila TIY) y 20 = "Yanaconas de **Huayna Capac**" (tras Quito). CSV y diagrama: 10 cuelga de la cuerda 3 (HC) y 20 de la cuerda 4 (TIY). El testimonio dice "guarda de **sus** armas" para el 10, tras la cuerda de TIY, y "guarda del cuerpo de Guanacava" para el 20. Con la lógica "por rey", el 10 iría bajo la cuerda 4 y el 20 bajo la cuerda 3. | M-01 p. 5–6; M-03; M-05 p. 80 | **RESUELTO (decisión del equipo, 2026-11-29):** se sigue la diapositiva, con 20 bajo c3 (HC) y 10 bajo c4 (TIY), en `data/processed/model_qu1001_cords.csv`. Coincide con la lógica "por rey" del testimonio. El rasgo estable para comparar sigue siendo "dos colgantes 150/150, cada uno con **una** subsidiaria pequeña". |
| **D-03** | **Mineros.** En el testimonio responden a la *primera pregunta* (oro/plata), **antes** de la cuerda 1, y Murra no los numera: "no podemos indicar con seguridad dónde cabía la minería en el contexto del khipu original" [p. 79]. El modelo los pone en las posiciones 7–8, al inicio de "Extractores (Local)". Valores: Murra calcula 240 personas para el oro (3 ♀ + 3 ♂ por centuria) y 120 para la plata. El modelo usa 120 (3 × 40 *pachakas*) y 60 (sólo los varones del "60 + 60"). Xagua (1562) ubicaría a los mineros entre los artesanos 19–21 [p. 86]. La traducción inglesa no los lista. | M-05 p. 79, 86; M-01 p. 3, 5; M-06 | Rasgo de **confianza media/débil**. La posición 7–8 es una decisión de reconstrucción. |
| **D-04** | **Sal.** Murra transcribe "unas veces 60 yndios y otras 45". La diapositiva lee "sesenta (...) y otras quarenta e cinquenta" (40 y 50). La traducción inglesa dice "60 (sometimes 45)". La tabla y el CSV usan **40**, que no aparece en Murra. | M-05 p. 81; M-01 p. 4–5; M-06 | Tratar la sal como **valor alternativo/variable**: 40–60. |
| **D-05** | **Coca.** Son 60 personas. "200 costales y otras 40" son cargas de producto y **no** se codifican. Etiquetas: "Guardas de sal/coca/ají" en la tabla, frente a "hazer sal", "hazer la coca", "senbrar axí" en el testimonio. Sólo el maíz es "guarda". | M-01 p. 4–5; M-05 p. 81 | Las etiquetas de la tabla son interpretativas. |
| **D-06** | **Cargadores de tambo: 80** según el testimonio, la traducción inglesa y la tabla p. 5. El CSV y el diagrama ponen **40**. | M-05 p. 81; M-06; M-01 p. 5 frente a M-03, M-01 p. 6 | Error probable o decisión no documentada del modelo. Si se usa 80, el grupo 5 = 188 y el total de colgantes = 4068. |
| **D-07** | **Grupo "Local (otros)" (68, 80/40, 40).** Aparece en la tabla p. 5 sin SUMA ni TOTAL. Desaparece de la tabla p. 7 y de la lista de la diapositiva. En QU1001 está presente pero **fuera** de las sumas 2000/2000. | M-01 p. 5, 7; M-04 | Rasgo opcional: bloque pequeño (≈3,7 %) y "no decimal" (68) antes del par final. |
| **D-08** | **700 frente a 580.** Las categorías 3–6 suman 240 + 180 + 40 + 120 = **580**, pero la tabla muestra 700. Por eso Local = 800 + 580 + 500 = **1880 ≠ 2000**. La página del evento lo reconoce: "the local segment totals 580, not 700". El 700 es el **espejo** del bloque estatal 300 + 400. | M-01 p. 5, 7; M-04; script | Comparar proporciones con tolerancia. No forzar 2000/2000. |
| **D-09** | **Espaciado y grupos.** El CSV define 7 grupos (1–2 \| 3–6 \| 7–12 \| 13–21 \| 22–24 \| 25 \| 26) con espaciados "illustrative" de 2, 4, 2, 3, 6 y 2 cm. El diagrama sólo muestra 4 agrupaciones visuales ([1–6] [7–21] [22–24] [25–26]), sin huecos entre 2/3, 12/13 ni 25/26. | M-03; M-01 p. 6; M-04 | El espaciado del modelo **no es evidencia**: el testimonio no habla de espacios. |
| **D-10** | **Color W ↔ AB invertido.** En las cuerdas 7–21, cada cuerda que el CSV marca **AB** (marrón claro: 7–10, 13, 18) aparece **blanca** en el diagrama, y cada **W** del CSV (11–12, 14–17, 19–21) aparece **ocre/marrón claro**. La estructura de contraste es idéntica y las etiquetas están intercambiadas. La cuerda 25 es W en el CSV pero **crema** (distinta del blanco) en el diagrama. "W:KB" usa el operador Ascher **":" = moteado** [M-13], pero el diagrama dibuja **"barber pole"**, que en Ascher es "-". | M-03; M-01 p. 6; M-13 | El color del modelo **no** debe tomarse literalmente. Usar sólo el patrón de contraste. |
| **D-11** | **Etiquetas de servicios.** "Mitmas a Chachapoyas/Quito" en la tabla frente a "guarda de" en el testimonio (Murra: militar). "Yanaconas de TIY" frente a "guarda del cuerpo... después de muerto". "Tejedores" = *cumbicos* (tejido fino). "Agricultores" (c. 2) = sembrar en Cuzco. | M-01 p. 5; M-05 p. 80 | Usar como etiqueta descriptiva, no semántica. |
| **D-12** | **Cuerda 25 (guerra).** La tabla la clasifica Estatal, pero está al final, junto a la 26 Local, separada del bloque estatal 1–6. Murra la agrupa con 22–24 (servicios en Huánuco Pampa). | M-01 p. 5, 7; M-05 p. 81 | La mitad Estatal **no es contigua**: cuerdas 1–6 + 25. |
| **D-13** | **¿Personas, parejas u hogares?** Murra sugiere que 400 = 200 parejas (= hogares) en las cuerdas 1 y 2, y que la plata contaba "60 yndios y 60 yndias". La unidad del número no es uniforme. | M-05 p. 79 | No comparar valores absolutos. Usar proporciones. |
| **D-14** | **Foto del quipu físico** (tabla p. 5, derecha). No se puede verificar que sus colores y número de cuerdas coincidan con el CSV. Se ven colores rosado/marrón claro, azul, verde grisáceo y blanco, y una cuerda principal roja/blanca. | M-01 p. 5 | No usar como dato. |
| **D-15** | **Sumar o no sumar.** Murra rechaza sumar los *mit'ayuq* ("estas cifras no son comparables"). El modelo se basa en sumas. | M-05 p. 82 frente a M-01 p. 7 | Presentar las sumas como hipótesis del modelo. |

### 2.2 Lógica de reconstrucción inferida

Es inferencia del equipo, salvo donde se cita:

1. **Fijar el total "4 huarangas" = 4000** y dividirlo en dos mitades iguales, Estatal y Local, de 2000 [M-01, p. 2, 7].
2. **Mitad Estatal:** las cuerdas 1–7 de Murra son servicios lejos de casa en beneficio del Estado [M-05, p. 80], más la cuerda 25 (guerra). 1500 + 500 = 2000 cuadra **exactamente** si se excluyen los pequeños 10 y 20.
3. **Para no romper el 1500, los valores 10 y 20 (Murra 5 y 8) pasan a subsidiarias** de los 150. Las dos cuerdas tratan de la persona o la momia de los reyes, el mismo tema que las cuerdas 3–4, y Murra sospecha que la 8 está fuera de orden [M-05, p. 80]. Así el bloque 1–6 queda como **tres pares iguales** (400/400, 150/150, 200/200 = 800, 300, 400).
4. **Mitad Local:** la reconstrucción reproduce la misma forma (800 + 700 + 500):
   - 800 = Extractores (360) + Tejedores (440). Para que esto dé **exactamente 800**, los mineros entran con 120 + 60 = 180, igual a plumas + miel (120 + 60). El patrón queda 120, 60, 120, 60: los mineros se "clonan" sobre plumas/miel.
   - El 700 se postula por simetría con 300 + 400. Las cuerdas reales dan 580 (D-08).
   - 500 = cuerda 26, que forma un par final 500/500 con la 25.
5. **Lo que no cabe** (68, 80, 40: tambo, cargas, guardas de mujeres, que Murra ubica en Huánuco Pampa) **queda en un grupo aparte**, coloreado distinto (azul/verde), fuera de las sumas [M-01, p. 5; M-04].
6. **Sal = 40** (y no 60/45) se elige quizá para mantener la serie de cuotas "1 hogar por pachaka" (40, 40, 40, 60) en Productores. La fuente no lo explica.

---

## 3. Estructura jerárquica de sumas

Verificado con Python (`src/kb_tools/model_arithmetic.py` sobre `data/raw/cords.csv`). Las proporciones se calculan sobre **4000** (total nominal); entre paréntesis, la proporción sobre el bloque padre.

```text
TOTAL nominal 4000  (CSV: colgantes = 4028; + subsidiarias = 4058)
├── ESTATAL 2000  (0,500)                       [cuerdas 1–6 + 25; NO contiguo]
│   ├── Estatal-Cuzco/reyes 1500  (0,375 | 0,750 del Estatal)   [cuerdas 1–6]
│   │   ├── 800  Albañiles+Agricultores  (0,200 | 0,533)  → c1 400, c2 400
│   │   ├── 300  Yanaconas/guarda momias (0,075 | 0,200)  → c3 150 (+sub 10), c4 150 (+sub 20)
│   │   └── 400  Guarda Chachapoyas+Quito (0,100 | 0,267) → c5 200, c6 200
│   │        (subsidiarias 10 + 20 = 30 NO cuentan; con ellas 1530)
│   └── Guerra y hamacas 500  (0,125 | 0,250 del Estatal)        [cuerda 25]
├── LOCAL 2000 según diapositiva  /  1880 según datos  (0,470)  [cuerdas 7–21 + 26]
│   ├── Categorías 1–6: 1500 diap. / 1380 real  (0,345)          [cuerdas 7–21]
│   │   ├── 800  (0,200 | 0,580 de 1380)                         [cuerdas 7–12]
│   │   │   ├── 1 Extractores 360 (0,090 | 0,450 de 800) → 120, 60, 120, 60
│   │   │   └── 2 Tejedores   440 (0,110 | 0,550)        → 400, 40
│   │   └── "700" diap. / 580 real  (0,145 | 0,420 de 1380)      [cuerdas 13–21]
│   │       ├── 3 Pastores    240 (0,060 | 0,414 de 580) → 240
│   │       ├── 4 Productores 180 (0,045 | 0,310)        → 40, 40, 40, 60
│   │       ├── 5 Cazadores    40 (0,010 | 0,069)        → 40
│   │       └── 6 Artesanos   120 (0,030 | 0,207)        → 40, 40, 40
│   └── Sembrar sin salir 500  (0,125)                            [cuerda 26]
└── FUERA DE LAS SUMAS: "Local (otros)" 148 (0,037)  [cuerdas 22–24 → 68, 40, 40]
     (con el 80 del testimonio: 188 = 0,047)
```

**Verificaciones aritméticas (salida del script):**

| Bloque | Tabla diap. | Suma real (CSV) | ¿Coincide? |
|---|---|---|---|
| c1–2 | 800 | 800 | ✔ |
| c3–4 | 300 | 300 (330 con subs) | ✔ (sin subs) |
| c5–6 | 400 | 400 | ✔ |
| c1–6 | 1500 | 1500 | ✔ |
| Extractores c7–10 | 360 | 360 | ✔ |
| Tejedores c11–12 | 440 | 440 | ✔ |
| c7–12 | 800 | 800 | ✔ |
| Pastores / Productores / Cazadores / Artesanos | 240 / 180 / 40 / 120 | 240 / 180 / 40 / 120 | ✔ |
| **c13–21** | **700** | **580** | ✘ (−120) |
| Categorías 1–6 (c7–21) | 1500 | 1380 | ✘ |
| Estatal (1–6 + 25) | 2000 | 2000 | ✔ |
| **Local (7–21 + 26)** | **2000** | **1880** | ✘ |
| c25 + c26 | 1000 | 1000 | ✔ |
| Local (otros) c22–24 | (sin suma) | 148 (tabla p5: 188) | ✘ CSV ≠ tabla (80 → 40) |
| Total | 4000 | 4028 colgantes / 4058 todo | ✘ (+28 / +58) |

**Proporciones clave:**

- Interior del Estatal: 800 : 300 : 400 = **8 : 3 : 4**.
- Estatal-Cuzco : guerra = **3 : 1**.
- Extractores : Tejedores = **9 : 11**.
- 800 (c1–2) = 800 (c7–12): los **grupos 1 y 3 del modelo suman igual**.

**Sumas por grupo del modelo (`model_group_spacing.csv`):**

| Grupo | Cuerdas | Suma | /4000 | Espaciado después |
|---|---|---|---|---|
| G1 | 1–2 | 800 | 0,200 | 2 cm |
| G2 | 3–6 | 700 | 0,175 | 4 cm |
| G3 | 7–12 | 800 | 0,200 | 2 cm |
| G4 | 13–21 | 580 | 0,145 | 3 cm |
| G5 | 22–24 | 148 | 0,037 | 6 cm |
| G6 | 25 | 500 | 0,125 | 2 cm |
| G7 | 26 | 500 | 0,125 | — |

Patrón de grupos: **[800, 700] [800, 580] [148] [500] [500]**. Es decir, E-800, E-700, L-800, L-700(580), otros, E-500, L-500. **Mitades contiguas:** c1–6 = 1500 frente a c7–21 = 1380 (cociente 0,92), seguidas del par 500/500. Ninguna partición contigua del total da 50/50. La más cercana corta tras la cuerda 10 (1860 / 2168), y la estructura E/L está entrelazada. La pista de los organizadores ("dos bloques contiguos que sumen ~la mitad") se cumple mejor con **(c1–6) frente a (c7–21)** o con el par **(c25) frente a (c26)**.

**Cuotas expresadas en *pachakas*** (40 *pachakas* = 4000):

| Valor | Hogares por *pachaka* | Valor | Hogares por *pachaka* |
|---|---|---|---|
| 40 | 1 | 400 | 10 |
| 60 | 1,5 | 500 | 12,5 |
| 120 | 3 | 150 | 3,75 |
| 200 | 5 | 68 | 1,7 (no decimal) |
| 240 | 6 | 10 | 0,25 |
| 80 | 2 | 20 | 0,5 |

18 de 26 colgantes son múltiplos de 40, 23 de 20, 25 de 10 (todos menos el 68) y 7 de 100.

---

## 4. Estructura de color y espaciado

Códigos Ascher del OKR [M-13]:

| Código | Color | Nota |
|---|---|---|
| **W** | white | — |
| **AB** | light brown | — |
| **KB** | dark brown | — |
| **BL** | pale blue | — |
| **GG** | grayish green | — |
| **W:KB** | ":" = **mottled** (moteado) | — |

### 4.1 Secuencia (CSV)

```text
pos : 1  2    3  4  5 6 | 7  8  9  10 11 12 | 13 14 15 16 17 18 19 20 21 | 22 23 24 | 25 | 26
col : W  W:KB KB KB W W | AB AB AB AB W  W  | AB W  W  W  W  AB W  W  W  | BL GG GG | W  | W:KB
val : 400 400 150 150 200 200 | 120 60 120 60 400 40 | 240 40 40 40 60 40 40 40 40 | 68 40 40 | 500 | 500
subs:         10BL 20BL
```

- **Rachas de color:** W(1) · W:KB(2) · KB(3–4) · W(5–6) · AB(7–10, ×4) · W(11–12) · AB(13) · W(14–17, ×4) · AB(18) · W(19–21, ×3) · BL(22) · GG(23–24) · W(25) · W:KB(26).
- **Frecuencias:** W 13, AB 6, KB 2, W:KB 2, GG 2, BL 1 (más 2 BL en subsidiarias).
- **Rachas de valores iguales adyacentes:**
  - Pares: 400·400 (1–2), 150·150 (3–4), 200·200 (5–6), 500·500 (25–26), 40·40 (23–24).
  - Triple: 40·40·40 (14–16).
  - Cuádruple: 40×4 (18–21).
  - Alternancia: **120, 60, 120, 60** (7–10).

### 4.2 Lógica de color inferida

Confianza **media**: es coherente en todo el modelo, pero ninguna fuente la explica.

1. **"Bandera" de agricultura.** El bicolor W:KB marca **las dos cuerdas de sembrar**: la 2 (sembrar en Cuzco, Estatal) y la 26 (sembrar en casa, Local). Murra relaciona la 26 con la agricultura [p. 82].
2. **Marrón oscuro (KB) = las dos cuerdas de reyes/momias** (3–4). Sus subsidiarias **azules** son "guardas" (de armas y del cuerpo).
3. **Azul/verde = el bloque "otros"** de Huánuco Pampa (22–24). El azul (68 = guarda del tambo) coincide con el azul de las subsidiarias (guardas). El verde marca cargas y guardas de mujeres. La tabla p. 5 usa los mismos colores de celda: celeste (10, 20), azul (68), verde (80, 40).
4. **Alternancia por categoría en el bloque local 7–21.** Un color marca las categorías impares y otro las pares:

   | Categoría | Color CSV | Color diagrama |
   |---|---|---|
   | 1 Extractores | AB | blanco |
   | 2 Tejedores | W | ocre |
   | 3 Pastores | AB | blanco |
   | 4 Productores | W | ocre |
   | 5 Cazadores | AB | blanco |
   | 6 Artesanos | W | ocre |

   Son **tres pares de contraste** (1|2, 3|4, 5|6). Es la candidata más clara a la **"serie de tres"** de los organizadores [M-04]. Las categorías impares son productos "crudos" o vivientes: plumas, miel, ganado, venados. Murra separa justamente lo "crudo" [p. 78, 81, 90]. Los mineros van en el mismo color que los "crudos".
5. **Otras "series de tres"** posibles:
   - Los **tres pares** del bloque Estatal (400/400, 150/150, 200/200).
   - Los **tres 40** de Artesanos (19–21), "un total de tres artesanos" [M-05, p. 81].
   - El bloque de **tres** cuerdas 22–24.
   - 40·40·40 en 14–16.
6. **Qué dice la presentación sobre el color: nada.** No hay texto sobre color en las diapositivas. Sólo están los colores de las celdas (p. 5) y el diagrama (p. 6).
   - Pista de los organizadores: "repetición y contraste entre grupos (...) La reconstrucción contiene series de tres (...) sin suponer que un color siempre significa un servicio" [M-04].
   - Un experto dijo al equipo que **los colores son locales a cada localidad**, y que **el orden, la notación de nudos y los servicios son estándar**. En las charlas se dijo que se esperan **proporciones y mismo orden**; los colores no coincidirán en la mayoría de los casos [M-15].
   - Conclusión operativa: el color sólo como **patrón relativo** (cambios de color en los límites de bloque, pares contrastados). Nunca códigos absolutos.

### 4.3 Espaciado y grupos

- El CSV tiene 7 grupos con espaciado posterior de **2, 4, 2, 3, 6, 2 cm**, marcado "illustrative". La fuente "muestra separaciones pero no registra medidas" [M-03; M-04].
- Los mayores espacios son tras el bloque de reyes (G2, 4 cm) y **antes del par 500/500** (G5, 6 cm).
- El diagrama sólo separa 4 bloques: [1–6] · [7–21] · [22–24] · [25–26] [M-01, p. 6].
- Rasgo útil: un **hueco grande antes de un par final de valores iguales y altos**. Confianza débil (sólo diagrama).

---

## 5. "Algoritmo constructivo: 10 pasos" y "Algoritmo lógico: Protocolo"

**Lo que dicen literalmente las fuentes** [M-01, p. 8; M-02, p. 8]:

> **Un quipu de planificación estatal inca**
> • Algoritmo constructivo: 10 pasos
> • Algoritmo lógico: Protocolo
> • Función: Reparto de servicios laborales
> • Gestión: Planificación / ejecución
> • Quipu clave

- **Los 10 pasos no se detallan** en ninguna versión: ni en el PDF, ni en el `.pptx` (no tiene notas del orador), ni en las imágenes.
- El "Protocolo" es, con toda probabilidad, la tabla "PROTOCOLO DEL QUIPU DE HUANUCO (1549)" de la p. 5. Es decir, la regla lógica servicio → categoría → valor → suma → total. Página 9 (sólo M-01): "Actividad 2 – Modelo didáctico del quipu de Huánuco".
- **Notas del equipo de la charla** [M-15], no los 10 pasos:
  - Flujo: "Registrar quipus · Generar el algoritmo constructivo del quipu · Buscar testimonios del quipu · Generar modelo · Registrar en el estándar · Contrastar con las bases de datos".
  - "Existen dos tipos de cuerdas: estatales y locales (...) en los servicios estatales hay categorías y valores correlacionados".
  - "Quota: identificar el patrón de 6 categorías locales en los quipus".
  - "Las primeras dos cuerdas representan (...) constructores de monumentos; las segundas (...) los sirvientes".
  - "La tabla se lee por distancia entre grupos, número y ordenamiento entre cuerdas"; variables "posición, color, anclaje".

**Reconstrucción hipotética del "protocolo lógico"** (inferencia del equipo; **no** es el algoritmo de Rojas):

1. Total nominal = n.º de *waranga* × 1000.
2. Dividir en Estatal y Local, 50/50.
3. Estatal: cuotas lejanas (Cuzco, reyes, guarniciones) **en pares de igual valor**.
4. Local: 6 categorías en orden fijo: extracción/crudos, tejido, pastoreo, productos agrícolas, caza, artesanía.
5. Cuotas = k × (n.º de *pachakas*), en general k = 1, 1,5, 3, 6 o 10.
6. Servicios regionales (tambo) aparte.
7. Cerrar con el par guerra/agricultura (500/500).
8. Los valores pequeños se registran como subsidiarias.
9. El color marca los cambios de bloque o categoría.
10. El espacio separa los bloques.

---

## 6. Ideas del testimonio (Murra 1983) traducibles a patrones

Etiqueta → **patrón medible** propuesto.

| # | Idea (con cita) | Patrón medible |
|---|---|---|
| T1 | 4 *waranga* ≈ 4000 hogares; 2 *waranga* por banda del río [p. 79] | Total del quipu ≈ múltiplo de 1000 (o de 500); posible simetría 2 + 2 |
| T2 | La cuota es **proporción decimal**: "una unidad doméstica por cada *pachaka*" = 40 [p. 81]; "múltiplos de cuatro" [p. 82] | Fracción de valores múltiplos de 40 (o de 10 × n.º de waranga); MCD de los valores |
| T3 | "Lo que importa no es la cifra como tal, sino la proporción" [p. 81]; lo sugestivo es "la secuencia y agrupación de las etnocategorías, más las proporciones" [p. 82] | Comparar **vectores de proporciones por bloque**, no valores absolutos |
| T4 | Orden: primero lo **lejano/estatal** (cuerdas 1–8: Cuzco, reyes, guarniciones), luego lo recolectado (9–10) y luego lo hecho **sin salir del valle** (11–21) [p. 80] | Valores grandes al inicio; descenso de magnitud a lo largo del quipu (pendiente negativa en las primeras ⅔) |
| T5 | "La *mit'a* que producía bienes y servicios para el Cuzco se anuda consistentemente antes que la energía prestada en las instalaciones regionales" [p. 84] | Bloque de valores pequeños o irregulares (68, 80, 40) **cerca del final**, antes del cierre |
| T6 | Tejido en posición prioritaria tras los camélidos o los crudos; tejidos antes que alimentos, sandalias después del tejido y antes de los alimentos [p. 80, 83, 84, 88] | Dentro del bloque local: un valor alto aislado (400) seguido de uno bajo (40), es decir, el par tejido/tinte |
| T7 | Cuerdas 1–2 una macrocategoría; 400 = 200 **parejas** [p. 79–80, n. 12] | **Pares adyacentes de igual valor** al inicio |
| T8 | Cuerdas 3–8 una etnocategoría ("la guarda"); la 8 "añadida ulteriormente o fuera de orden" [p. 80] | Valores pequeños (10, 20) como **subsidiarias o insertos** dentro de un bloque de valores medios |
| T9 | Alternativas: sal "unas veces 60 y otras 45"; coca "200 costales y otras 40" [p. 81] | Tolerancia de ±25 % en cuotas individuales; no exigir igualdad exacta |
| T10 | Artesanos: "40 en cada caso", tres artesanos (4 con batidores) [p. 81–82] | **Racha de 3–4 valores idénticos pequeños** (40·40·40) en la segunda mitad |
| T11 | Lo "crudo" (plumas, miel, venados) es una etnocategoría aparte; "en lo no-cultivado no había proporciones ni cuotas de energía" [p. 78, 81, 90] | Categorías con valores menos "redondos"; alternancia de color entre crudos y elaborados (ver §4.2) |
| T12 | Cuerdas 22–25 = servicios en Huánuco Pampa, el centro administrativo [p. 81] | Subbloque contiguo de 3–4 cuerdas cerca del final con valores heterogéneos |
| T13 | La agricultura (26) va al final: "la tarea universal (...) mínimo de ausencia" [p. 82] | La **última cuerda** es grande (≈12,5 % del total) |
| T14 | Guerra: "cuando se moría uno, daban otro" (reposición), Lupaqa "algunas veces 100, otras 200" [p. 79, 90] | Valores en relación 1:2; cifras de reposición constante |
| T15 | La lista del escribano puede estar incompleta o desordenada [p. 79, 82] | Penalizar poco las inserciones y omisiones (alineación con huecos, tipo edit distance) |
| T16 | Otros *khipu* (Canta, Caraveli, 1571, Lupaqa) muestran el mismo orden relativo: camélidos → tejido → cultivos de yunga → sandalias → alimentos → guerra/cargadores → mujeres y guardianes **al final** [p. 83–84, 88; n. 49] | El orden relativo de las categorías es "estándar" entre etnias; los colores no |
| T17 | Uso de dos cuerdas separadas para dos clases de textiles [p. 90] | Dos cuerdas de tejido no adyacentes son posibles |
| T18 | Visita de 1571: "cada una de las nueve unidades (...) de 'cien' unidades domésticas 'daba'" [p. 87] | Los valores pueden ser **por pachaka** (pequeños: 2–26) en vez de totales; buscar ambos regímenes de magnitud |

---

## 7. Rasgos del modelo computables sobre cualquier quipu

Confianza:

- **fuerte**: explícito en el testimonio (Murra o el protocolo).
- **media**: decisión de reconstrucción coherente con las fuentes.
- **débil**: interpretación del equipo o elemento ilustrativo.

| # | Rasgo | Definición operativa | Valor en QU1001 | Soporte | Confianza |
|---|---|---|---|---|---|
| R1 | N.º de colgantes | `n_pendants` de nivel 1 | 26 (24 de Murra + 2 mineros; 23 en la diapositiva) | M-05 (26), M-03 | media (el n.º depende de la reconstrucción) |
| R2 | N.º de subsidiarias | cuerdas de nivel 2 | 2 (valores 10, 20) | M-03; testimonio: son colgantes | débil |
| R3 | Magnitud decimal | mediana y rango de valores | mediana 60; rango 40–500; centenas | M-05 p. 79–82 | fuerte |
| R4 | Valores redondos | % múltiplos de 10 / 20 / 40 / 100 | 96 % / 88 % / 69 % / 27 % | M-05 p. 81–82 (pachaka, múltiplos de 4) | fuerte |
| R5 | Valor modal = unidad (1 hogar por pachaka) | moda de los valores y nº de repeticiones | 40 (×10) | M-05 p. 81–82 | fuerte |
| R6 | Pares adyacentes iguales | n.º de i con v[i] = v[i+1] | 400/400, 150/150, 200/200, 40/40…, 500/500 | testimonio (orden del escribano) | fuerte (valores y contigüidad están en el testimonio; 23–24 = 40/40 sólo en el CSV, el testimonio da 80/40) |
| R7 | Tres pares iniciales | v1=v2, v3=v4, v5=v6 con v1 > v5 > v3 | 400, 150, 200 | testimonio, cuerdas 1–4, 6–7 | fuerte si se ignoran Murra 5 y 8; media en general |
| R8 | Par final grande e igual | v[n-1] = v[n] ≈ 12,5 % del total | 500/500 | testimonio (c. 25–26) | fuerte |
| R9 | Primer bloque ≈ 37,5 % | suma del bloque inicial de pares / total | 1500/4000 | testimonio | fuerte (valores); media (el corte) |
| R10 | Dos mitades por cociente | Estatal = c1–6 + c25 = 2000; Local = c7–21 + c26 = 1880 | 0,50 / 0,47 | M-01 p. 7; M-04 | media (partición de reconstrucción, no contigua) |
| R11 | Bloques contiguos comparables | (c1–6) : (c7–21) ≈ 1 | 1500 : 1380 = 1,09 | script | media |
| R12 | Vector de proporciones de grupos | sumas de grupos / total | [0,20, 0,175, 0,20, 0,145, 0,037, 0,125, 0,125] | M-03 | media (grupos del modelo) |
| R13 | Espejo 800 \| 800 | dos subbloques no adyacentes de igual suma (G1 = G3) | 800 = 800 | script | media |
| R14 | Subdivisión 8:3:4 del primer bloque | proporciones internas | 800 : 300 : 400 | testimonio | fuerte (valores) |
| R15 | Patrón alternante | v = a, b, a, b con a = 2b | 120, 60, 120, 60 | testimonio (plumas/miel) + reconstrucción (mineros) | media |
| R16 | Racha de valores pequeños idénticos | máx. racha del mismo valor | 40 × 4 (18–21), 40 × 3 (14–16) | testimonio (c. 18–21) | fuerte |
| R17 | Pendiente de magnitud | grandes al inicio, pequeños en el centro y la segunda mitad, gran par al final ("forma de U") | media de c1–6 = 250, c7–24 = 85, c25–26 = 500 | testimonio | fuerte |
| R18 | Bloque irregular antes del cierre | valor no múltiplo de 10 (68) en las últimas ~5 cuerdas | 68 en la posición 22 | testimonio | fuerte (valor y posición en el testimonio) |
| R19 | Cambio de color en los límites de categoría | % de cambios de color que caen en límites de bloque | 11 de 13 cambios en límites (ver §4.1) | M-03 | débil (los colores son locales; el CSV y el diagrama se contradicen) |
| R20 | Alternancia de dos colores en 6 categorías | AB/W alternando en 3 pares | sí | M-03, M-01 p. 6 | débil |
| R21 | Cuerdas "bandera" iguales en color en posiciones 2 y n | color(c2) = color(cn) ≠ resto | W:KB | M-03 | débil |
| R22 | Hueco grande antes del par final | espaciado máximo antes de las 2 últimas | 6 cm (ilustrativo) | M-03, M-01 p. 6 | débil |
| R23 | Totales | Σ colgantes ≈ 4000 (o un múltiplo de 1000) | 4028 | M-05 p. 79 | fuerte para 4000 como referencia; débil como exigencia (otras etnias tienen otros tamaños) |
| R24 | Valores vacíos ≠ 0 | bloques con valor faltante marcados como incompletos | — | M-04 | regla obligatoria |

**Prioridad recomendada para el puntaje**, coherente con el experto y las charlas [M-15]:

1. **Proporciones y orden**: R3–R9, R11–R14, R16–R18.
2. **Estructura de sumas**: R10, R23.
3. **Color y espaciado** sólo como desempate: R19–R22.

Usar tolerancias (T9) y alineación con huecos (T15).

---

## 8. Fuentes

| ID | Referencia | Uso / páginas |
|---|---|---|
| **M-01** | Rojas, Alejo (2026). *BOOTCAMP – Algoritmo* [diapositivas, 9 pp.]. Corporación Khipu / INKALAB. Archivo local `presentacion_hackathon.pdf` (sha256 `0fde1ea7…`); fuente `Algoritmo.Bootcamp (1).pptx`. | p. 2 contexto; p. 3–4 testimonio (23 cuerdas); p. 5 tabla Protocolo; p. 6 diagrama; p. 7 totales 2000/2000/4000; p. 8 algoritmo; p. 9 Actividad 2 |
| **M-02** | Rojas, Alejo (2026). *Quipu Huánuco* [diapositivas, 8 pp.]. `hackaton-quipu-2026/dataset/sources/guides/huanuco-quipu.pdf` + `images/huanuco-1..8.png` (sha256 `dd1dc5f0…`). Remoto: https://hackatonquipu.com/recursos/huanuco/presentation.pdf | Igual que M-01; la tabla p. 5 está recortada |
| **M-03** | Datos del modelo QU1001 (2026): `data/raw/cords.csv`, `model_group_spacing.csv`, `quipus.csv`, `quipus.sqlite`. Remoto: https://hackatonquipu.com/recursos/huanuco/ | Valores, colores, grupos, espaciado "illustrative" |
| **M-04** | Organizadores, Hackatón Global del Quipu 2026, página "Modelo" (https://hackatonquipu.com/bases#modelo, capturada el 2026-11-27). Traducción no oficial en `hackaton-quipu-2026/docs/reference/huanuco-model.md`. | Estatal (800 + 700) + 500 = 2000; Local (800 + 580) + 500 = 1880; pistas (orden, sumas, vacío ≠ 0, series de tres) |
| **M-05** | Murra, John V. (1983). "La mit'a al Tawantinsuyu: prestaciones de los grupos étnicos". *Chungará* 10: 77–94. Universidad de Tarapacá, Arica. https://chungara.cl/Vols/1983/Vol10/La_mit%27a_al_Tawaitinsuyu.pdf (archivo local `La_mit'a_al_Tawaitinsuyu.pdf`) | Fuente principal del testimonio y de su numeración (p. 79–82); transcripción en `sources/mita_transcripcion.md` |
| **M-06** | Murra, John V. (1982). "The Mit'a Obligations of Ethnic Groups to the Inka State". En G. A. Collier, R. I. Rosaldo y J. D. Wirth (eds.), *The Inca and Aztec States 1400–1800: Anthropology and History*, pp. 237–262 (extracto pp. 240–243). Nueva York: Academic Press. Reproducido como "Report from the General Inspection of the Chupaychu", World History Commons: https://worldhistorycommons.org/report-general-inspection-chupaychu ; módulo: https://worldhistorycommons.org/long-teaching-module-inca-society (consultado el 2026-11-29) | Traducción inglesa de 26 cuerdas (sal "60 (sometimes 45)", tambo 68, cargadores 80, guardas de mujeres 40, 500/500); sin mineros |
| **M-07** | Helmer, Marie (1955–56). "La visitación de los yndios Chupachos: Inka et encomendero, 1549". *Travaux de l'Institut Français d'Études Andines* 5: 3–50. Lima-París. Reed. en M-08, t. I: 289–310. | Edición del protocolo de 1549 (no consultado directamente; páginas según citación habitual, **no verificadas**); M-05 p. 82, n. 20 indica que Helmer sumó los "yndios" |
| **M-08** | Ortiz de Zúñiga, Iñigo (1967–1972 [1562]). *Visita de la provincia de León de Huánuco en 1562*. Ed. John V. Murra. 2 tomos. Huánuco: Universidad Nacional Hermilio Valdizán. | Texto de 1549 reeditado (M-05 cita Ortiz [1562] 1967: 307–08 para el cierre del testimonio; p. 27, 30 Xagua) |
| **M-09** | Murra, John V. (1967). "La visita de los Chupachu como fuente etnológica". En M-08, t. I, pp. 381–406. | Análisis etnológico de la visita (no consultado; páginas **no verificadas**) |
| **M-10** | Literatura secundaria sobre la tasa de 1549 a los chupachus (búsqueda web 2026-11-29; artículos PUCP/AGN). Atribuye la visita a Juan de Mori/Mari y Hernando Alonso Malpartida. | Dato de contexto, **no verificado** en fuente primaria |
| **M-11** | Hadden, Gordon J. (1967). "Un ensayo de demografía histórica y etnológica en Huánuco". En M-08, t. I, pp. 369–380 (bibliografía de M-05 p. 93). | "Pachaka" = cinco poblados (vía M-05 n. 5) |
| **M-12** | Julien, Catherine J. (1988). "How Inca Decimal Administration Worked". *Ethnohistory* 35(3): 257–279. | Marco general del sistema decimal (no consultado en detalle) |
| **M-13** | Open Khipu Repository: `dataset/raw/open-quipu/large/csv/okr_ascher_color_dc.csv` y `okr_color_operator_dc.csv`. | W = white, AB = light brown, KB = dark brown, BL = pale blue, GG = grayish green; ":" = mottled, "-" = barber pole |
| **M-14** | Murra, John V. (1975). *Formaciones económicas y políticas del mundo andino*. Lima: IEP. | Citado por M-05 (macrocategorías, cuadro IV); no consultado |
| **M-15** | Comunicaciones orales al equipo: experto ("colores locales; orden, notación y servicios estándar") y charlas del evento ("se esperan proporciones y mismo orden; los colores no coincidirán"); notas en `apuntes.txt`. | Priorización de rasgos |

**Pendientes de verificación:**

- Texto original de Helmer/Ortiz para la cuerda 16: ¿"45" o "40 e 50"?
- Páginas exactas de M-07 y M-09.
- No se halló un análisis de Urton dedicado a la estructura de este testimonio. El paralelo más cercano es el de Murra con los *khipu* de Canta, Caraveli, 1571 y Lupaqa [M-05, p. 83–90].
