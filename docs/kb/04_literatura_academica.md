# 04 — Revisión de literatura académica (sin khipufieldguide.com)

Objetivo: dar criterios con base histórica para decidir qué khipus del corpus (derivado del OKR) son compatibles con el modelo etnohistórico del "quipu de Huánuco" (visita chupaychu de 1549, reconstruido por Alejo Rojas), y separar qué atributos son **señal**, **ruido** o **contexto**.

Convenciones:
- `[L-xx]` es una fuente de la bibliografía (§1) y `[L-Pxx]` un patrón del catálogo (§2).
- Junto a cada fuente se indica el **nivel de lectura**:
  - **TC**: texto completo leído.
  - **AB**: sólo el abstract o la página del editor.
  - **SEC**: resumen secundario (prensa, reseña, Wikipedia u otra fuente que cita la obra).
  - **NL**: no leído en esta sesión; se cita de conocimiento previo y está marcado "(no verificado)".
- Las notas crudas están en `docs/kb/sources/lit_notes/`; los PDF y textos extraídos, en `docs/kb/sources/pdfs/`.

---

## 1. Bibliografía anotada

### Fuentes de lectura directa (TC)

**L-01** Urton, Gary. 2005. "Khipu Archives: Duplicate Accounts and Identity Labels in the Inka Knotted String Records." *Latin American Antiquity* 16(2):147–167. DOI 10.2307/30042809. PDF abierto: https://dash.harvard.edu/server/api/core/bitstreams/7312037e-6b09-6bd4-e053-0100007fdf3b/content. **TC** (notas: `lit_notes/urton2005_khipu_archives.md`).
- Documenta khipus "coincidentes", definidos **por los números**. El color queda en segundo plano porque su significado se desconoce.
- Casos documentados:
  - AS194/AS195: valores casi idénticos con colores distintos.
  - AS159 P1–7 = AS173 P2–8: misma subsecuencia, desplazada una cuerda.
  - AS114 pend. 40–49 = AS123 pend. 41–50: subsecuencia en casi la misma posición.
  - AS114 contiene dos mitades (A y B) con los mismos colores por sección y valores cercanos. Urton lo lee como un recuento en dos momentos.
  - AS116 vs AS150: cuando los valores difieren, la diferencia va siempre en el mismo sentido (monótona).
  - Puruchuco 2/3/9: tres versiones del mismo episodio contable.
  - UR6/UR9/UR21 (Chachapoyas): un segmento de unos 4 meses de UR6 reaparece en UR9 y UR21.
- UR6 suma 2.962 en 730 colgantes, cerca de las "tres guarangas" (3.000 tributarios) de un quipu chachapoya mencionado en documentos de 1540–70. Pero si se excluyen las ternas que podrían ser etiquetas, el total cae a 2.114. Urton deja ambas lecturas como "igualmente posibles".
- Cita a Garcilaso (4 a 30 quipucamayos por pueblo "llevaban los mismos registros"), a Polo y a Matienzo (periodicidad de 4 meses), y a Cobo, a quien refuta: las coincidencias muestran convencionalidad.
- Método: consultas a la base de datos de Harvard y tablas comparativas. **No usa pruebas estadísticas.**

**L-02** FitzPatrick, Mackinley. 2024. "New Insights on Cord Attachment and Social Hierarchy in Six Khipus from the Santa Valley, Peru." *Ethnohistory* 71(4):443–469. DOI 10.1215/00141801-11266328. Preprint en OSF: https://osf.io/sr8kw. **TC** (preprint; notas: `lit_notes/santa_valley_fitzpatrick2024.md`).
- Sintetiza la correspondencia entre seis khipus del valle de Santa y la revisita de 1670 (§4.1).
- Enumera las 20 particiones posibles de 6 pachacas en dos mitades y asigna un p-valor a cada una.
- Propone que el **orden de listado del padrón es jerárquico**: alternancia de mitades y pares tipo Collana/Payan/Cayao.
- Propone que verso es la forma no marcada (hanan) y recto la marcada (hurin).
- Da la tabla de equivalencias KH↔UR↔Radicati: KH0323–KH0328 = UR087–UR092.

**L-03** Ascher, Marcia & Robert Ascher. *Code of the Quipu: Databook* (1978) y *Databook II* (1988). Versión en línea: https://courses.cit.cornell.edu/quipu/indivis.htm. **TC parcial**: leí la introducción del Databook II y la ficha de AS10.
- **Formato de cada ficha:**
  - Museo y número de inventario.
  - Color del cordón principal.
  - Recorrido en cm con grupos de colgantes delimitados por **espacios**. Ejemplo de AS10: "group of 6 pendant cords (1–6), then space of 0.5 cm", con top cords T1 y T2 intercalados.
  - Tabla por cuerda: nudos (número, tipo s/L/E, posición en cm), largo, color (W, LB, LB:W, RG:W…), valor y subsidiarias.
- **Las cuerdas sin nudos se tabulan con valor 0** (AS10, cuerdas 16–18 y 22: "--" → 0).
- Sistema de etiquetas: letra del autor más orden de publicación (AS1–9 en 1972; AS201 en adelante en el Databook II; AS87/N3 = Nordenskiöld 3).
- Corpus publicado: 262 khipus con el Databook I y 277 con el II.

**L-04** Julien, Catherine J. s/f (antes de 2014). "Spanish Use of Inca Textile Standards." *Indiana* (Ibero-Amerikanisches Institut). PDF: https://journals.iai.spk-berlin.de/index.php/indiana/article/download/1849/1487. **TC**.
- Útil por dos datos: remite a Julien 1982, **Tabla 5.6**, como "comprehensive labor assignment for Huánuco province", es decir, la lista chupaychu; y afirma que en Huánuco **grupos de especialistas** cubrían las demandas y quedaban exentos de otras cargas (Ortiz de Zúñiga 1967:37–38, 59, 61, 64).

**L-05** Murra, John V. 1982. "The Mit'a Obligations of Ethnic Groups to the Inka State." En Collier, Rosaldo & Wirth (eds.), *The Inca and Aztec States 1400–1800*, pp. 240–243. Academic Press. Leído como extracto en World History Commons: https://worldhistorycommons.org/report-general-inspection-chupaychu. **SEC** (extracto traducido completo; notas: `lit_notes/chupachu_1549_y_otros.md`).
- Contiene la **lista de 26 servicios** de la visita de 1549, que es el modelo de referencia.
- La edición numera los ítems como "cuerdas 1–26".
- La anotación dice que los incas consideraban a los chupaychu como **4.000 casas**.
- **Suma real de la lista: 3.938** (3.923 si la sal vale 45). Ver [L-P08].

**L-06** Garrido, Joaquín. 2006. Reseña de Pärssinen & Kiviharju, *Textos andinos* I. *CLAC* 25:63–64. **TC**. El tomo I publica 22 textos basados en quipus y 8 similares, más el estudio "Los textos incas y sus sistemas de escritura" (pp. 23–75).

### Fuentes de lectura parcial (AB / SEC)

**L-07** Medrano, Manuel & Ashok Khosla. 2024 [2025]. "How Can Data Science Contribute to Understanding the Khipu Code?" *Latin American Antiquity* 36(2):497–516. DOI 10.1017/laq.2024.5. **AB** más lista de referencias y fragmentos del PDF vistos en el buscador.
- Corpus de 650 khipus. Las "fórmulas de Ascher" (relaciones de suma) describen **al menos el 74%** (fragmento: 76%, 482 de 636 khipus con nudos).
- **Los top cords registran una minoría de las relaciones de suma**: sólo 28% de los top cords (107/376) son suma, y representan menos del 1% de todas las relaciones. Los autores los consideran marcadores de khipus "de trabajo" de bajo nivel.
- Hipótesis: las cuerdas **blancas** marcan los límites de los grupos de cuerdas-suma.
- Reúnen dos fragmentos de un mismo khipu por sus propiedades aritméticas.

**L-08** Medrano, Manuel & Gary Urton. 2018. "Toward the Decipherment of a Set of Mid-Colonial Khipus from the Santa Valley, Coastal Peru." *Ethnohistory* 65(1):1–23. DOI 10.1215/00141801-4260638. **SEC**, a través de [L-02], Wikipedia ("Santa Valley Quipus"), Harvard Gazette (2017) y Google Arts & Culture.
- Primera "lectura" de los nudos de amarre (recto/verso) como mitad (hanan/hurin).
- 63 grupos recto y 70 verso frente a dos tríos de pachacas que suman 59 y 71.
- Detalle del método en §4.1.

**L-09** Urton, Gary. 2017. *Inka History in Knots: Reading Khipus as Primary Sources*. University of Texas Press. Capítulo "Khipus from a Colonial 'Revisit' to the Santa Valley: The 'Rosetta Khipu'?", pp. 217–239. **SEC** (reseña de Smail en ReVista 2017 y citas en [L-02]).
- Capítulos centrales sobre khipus censales, cuentas de servicios laborales e inventarios (frijoles, ají).
- En Santa: 133 grupos de seis frente a 132 tributarios, y suma de las primeras cuerdas ≈ 367 pesos. Las discrepancias pequeñas son "on-the-ground noise".

**L-10** Urton, Gary & Carrie J. Brezine. 2005. "Khipu Accounting in Ancient Peru." *Science* 309:1065–1067. **SEC** (Nature News 2005, comunicado de Harvard en EurekAlert, NBC; resumen en [L-01]).
- 21 khipus de Puruchuco, 7 relacionados numéricamente.
- La **suma de todas las cuerdas de un mismo color** en un khipu coincide con cuerdas correspondientes de otro, y éste a su vez con un tercero.
- Las coincidencias **no son exactas** (Urton supone redondeo o promedio).
- Tres nudos en ocho al inicio de los 21 khipus: posible identificador de lugar.
- Modelo: los totales suben por la jerarquía y las asignaciones bajan dividiéndose (1.000 → 2×500).

**L-11** Urton, Gary & Alejandro Chu. 2015. "Accounting in the King's Storehouse: The Inkawasi Khipu Archive." *Latin American Antiquity* 26(4):512–529. DOI 10.7183/1045-6635.26.4.512. **AB**. 34 khipus en el depósito de Inkawasi; **dos pares de khipus atados con registros numéricos muy similares** (cuentas de control cruzado); unidades de medida estandarizadas.

**L-12** Urton, Gary & Alejandro Chu. 2019. "The Invention of Taxation in the Inka Empire." *Latin American Antiquity* 30(1):1–16. DOI 10.1017/laq.2018.64. **AB**. Fórmula local de Inkawasi: total = número fijo (10 o 15) + resto. Leen el número fijo como deducción o impuesto; la alternativa (semilla reservada) queda abierta.

**L-13** Hyland, Sabine. 2016. "How Khipus Indicated Labour Contributions in an Andean Village: An Explanation of Colour Banding, Seriation and Ethnocategories." *Journal of Material Culture* 21(4):490–509. DOI 10.1177/1359183516662677. **AB**. En Anchucaya (Huarochirí) se usaron khipus de estilo inca para el trabajo comunal hasta los años 1940. Modelo: las **bandas de color** corresponden a datos individuales y la **seriación** a datos agregados. Las categorías de trabajo y bienes son "etnocategorías" andinas.

**L-14** Hyland, Sabine. 2017. "Writing with Twisted Cords: The Inscriptive Capacity of Andean Khipus." *Current Anthropology* 58(3). DOI 10.1086/691682. **SEC**.
- Dos khipus "epístola" de Collata (siglo XVIII): 14 colores y fibras distintas, 95 signos; Hyland plantea una lectura logosilábica.
- Urton duda que el caso sirva para los khipus incas.
- Para nosotros: el color y la fibra pueden ser **locales y tardíos**.

**L-15** Clindaniel, Jon. 2019. *Toward a Grammar of the Inka Khipu: Investigating the Production of Non-numerical Signs*. Tesis doctoral, Harvard. https://dash.harvard.edu/handle/1/42029631. **SEC** (abstract en el buscador; citas en [L-02] y [L-07]).
- Los signos no numéricos funcionan en **pares binarios jerárquicos** (marcado/no marcado): S/Z de nudo, S/Z de plegado, recto/verso, y bandas frente a seriación.
- Hay una correlación fuerte, en todo el corpus, entre bandas de color y datos de nivel individual (según [L-02]).
- Un resumen de la SAA (2019) vincula los colores de los khipus con la producción textil: el color pertenece a un universo de signos más amplio que un khipu concreto.

**L-16** Brezine, C. J., J. Clindaniel, I. Ghezzi, S. Hyland & M. Medrano. 2024. "A New Naming Convention for Andean Khipus." *Latin American Antiquity*. DOI 10.1017/laq.2023.71. **SEC**. Nombres KH0001–KH0630 para el OKR (campo `okr_num`), con las grabaciones duplicadas eliminadas. Sustituye códigos de investigador como AS y UR. **No encontré la tabla AS→KH completa**: el mapeo debe salir de los metadatos del OKR.

**L-17** Contreras, María. 2026. "Structural Pattern Mining in Inka Khipus: Unsupervised Clustering, Provenance Classification, and a Computational Validation of the Santa Valley Match." arXiv 2607.00185 (página de HF Papers). **SEC** (resumen extenso). Preprint sin revisión por pares.
- 619 khipus, 54.403 cuerdas y 27 rasgos por khipu, con UMAP + HDBSCAN y XGBoost + SHAP.
- **Los grupos encontrados reflejan sobre todo el sesgo de colección** (torsión no registrada).
- Los khipus Inca del Horizonte Tardío tienen 85,3% de torsión S y menor entropía de color.
- Replica la distribución recto/verso de Santa, pero **no** el total de 367 pesos.

**L-18** Julien, Catherine J. 1988. "How Inca Decimal Administration Worked." *Ethnohistory* 35(3) (páginas en conflicto entre fuentes: 257–279 o 357–379; no verificado). **SEC**. Según las secundarias, analiza la transcripción del quipu tributario chupacho. La base tributaria sería decimal (4 waranqa = 4.000; 40 pachaka) aunque la población contada fuera de 4.108 (cifra de secundaria, no verificada en el original).

**L-19** Medrano, Manuel. 2021. "Khipu Transcription Typologies: A Corpus-Based Study of the Textos Andinos." *Ethnohistory* 68(2):311–341. **SEC**: sólo el abstract de la tesis de 2019. Análisis multivariado de las transcripciones coloniales. La **cronología** y el **registro de moneda** son las categorías tipológicas que mejor se distinguen.

**L-20** Pärssinen, Martti & Jukka Kiviharju. 2004 y 2010. *Textos andinos: corpus de textos khipu incaicos y coloniales*, tomos I y II. Instituto Iberoamericano de Finlandia y Universidad Complutense. **SEC** (vía [L-06]). Es el corpus de transcripciones coloniales de khipus; el contenido concreto (Xauxa, Sacsamarca, Lupaqa…) **no fue verificado** en esta sesión.

**L-21** Urton, Gary. 2003. *Signs of the Inka Khipu: Binary Coding in the Andean Knotted-String Records*. University of Texas Press. **SEC** (reseña de Cummins en ReVista 2003; usos en [L-02]). Cada paso de fabricación (hilado, plegado, nudo, amarre) es una elección binaria con posible significado, articulada por la teoría de la marcadez. El propio autor admite que **la hipótesis no está probada**.

**L-22** Urton, Gary. 2011. "Tying the Archive in Knots…" *Journal of the Society of Archivists* 32(1):5–20. DOI 10.1080/00379816.2011.563100. **SEC**. Primera propuesta del vínculo Santa–1670.

### Fuentes no leídas en esta sesión (NL, todo "no verificado")

**L-23** Garcilaso de la Vega, Inca. 1609. *Comentarios reales*, libro VI. **NL**, salvo la cita de los "mismos registros", que tomé de [L-01] (trad. Livermore 1966:331).
- Pasaje muy citado (texto exacto **no verificado**): las cosas sin color "iban puestas por su orden, empezando de las de más calidad"; las armas de las más nobles a las menos; los vasallos por décadas de edad.
- Si se confirma, sería la regla explícita de **orden por jerarquía o calidad**.

**L-24** Locke, L. Leland. 1912 y 1923. *The Ancient Quipu, or Peruvian Knot Record*. AMNH. **NL**. Citado por [L-01] y [L-02] como la demostración del sistema decimal posicional de nudos (s = simples, L = largos, E = en ocho).

**L-25** Ascher, Marcia & Robert Ascher. 1981 [1997]. *Code of the Quipu* / *Mathematics of the Incas*. Dover. **NL** (conocido por citas en [L-01] y [L-07]). Fundamentos: jerarquía decimal, top cords como suma de grupo, color y espaciado como agrupadores, relaciones de suma.

**L-26** Ascher, Marcia. 2005. "How Can Spin, Ply, and Knot Direction Contribute to Understanding the Quipu Code?" *Latin American Antiquity* 16:99–111. **AB indirecto** (vía [L-07]). Datos de 59 khipus sobre torsión y dirección de nudo.

**L-27** Salomon, Frank. 2004. *The Cord Keepers*. Duke University Press. **NL**. Citado por [L-02] para "banding" (p. 167) y "ghost knots" (p. 169).

**L-28** Brokaw, Galen. 2010. *A History of the Khipu*. Cambridge University Press. **NL**.

**L-29** Radicati di Primeglio, Carlos. 2006. *Estudios sobre los quipus* (UNMSM), incluido "La seriación como posible clave…" (pp. 155–264). **NL**. Es el origen de los términos "seriación" y "bandas", y del primer estudio de Santa.

**L-30** Mackey, Carol. 1970. *Knot Records in Ancient and Modern Peru*. Tesis doctoral, UC Berkeley. **NL** (vía [L-01]). Origen de los datos de Puruchuco y de la notación de color BAG2/BCG2.

**L-31** Ortiz de Zúñiga, Iñigo. 1967 [1562]. *Visita de la provincia de León de Huánuco*, ed. Murra, 2 tomos. Universidad Hermilio Valdizán. **NL**. Incluye o reproduce "La visitación de los pueblos de los chupachu, 1549" (Mori y Malpartida).

**L-32** Ordóñez, Carlo José. 2019. "Mit'a para el Inca: conexiones entre la construcción del palacio de Huánuco Pampa y la contribución de los grupos étnicos locales." *Estudios Atacameños* 62:5–41. DOI 10.22199/issn.0718-1043-2019-0001. **AB**: el acceso devolvió 403. Contexto arqueológico de los servicios chupaychu en Huánuco Pampa.

**L-33** Pärssinen, Martti. 1992 [2003]. *Tawantinsuyu: el estado inca y su organización política*. **NL**. Organización en mitades y decimal.

**L-34** Hyland, S., G. Ware & M. Clark. 2014. "Knot Direction in a Khipu/Alphabetic Text from the Central Andes." *Latin American Antiquity*. **NL** (vía [L-02]). Relación entre dirección de nudo y mitad en una tabla khipu colonial.

**L-35** Cherkinsky, A. & G. Urton. 2014. "Radiocarbon Chronology of Andean Khipus." *Open Journal of Archaeometry* 2; y Ghezzi et al. 2023. **NL** (vía [L-02]). Fechados de Santa anteriores a 1670.

---

## 2. Catálogo de patrones (operacionalizables sobre la tabla de cuerdas)

Clasificación: **señal** (atributo con apoyo histórico o estadístico para medir similitud), **ruido** (varía por razones ajenas al contenido: autor, colección, conservación o registro) o **contexto** (útil para filtrar o interpretar, no para puntuar). La relevancia (ALTA/MEDIA/BAJA) es respecto del modelo de Huánuco.

### L-P01 — Valor decimal por cuerda (nudos posicionales)
- **Definición operativa:** `valor_total` por cuerda (unidades, decenas, centenas, millares). Comparar valores exactos o con tolerancia relativa.
- **Justificación histórica:** el sistema decimal es la base de casi todos los khipus de estilo inca [L-24][L-01]. Para Huánuco la comparación debe hacerse en términos de **pachaka** (100) y **waranqa** (1.000) [L-18].
- **Contradicciones / cautelas:** algunos khipus (Collata) no son numéricos [L-14]. Los errores de lectura entre investigadores existen: Urton corrige valores de Mackey [L-01].
- **Clasificación:** SEÑAL. **Relevancia:** ALTA.

### L-P02 — Vacío ≠ cero
- **Definición operativa:** distinguir `NULL` (cuerda sin nudos) de 0. No imputar 0 a una cuerda vacía antes de sumar ni antes de alinear. Tratar la cuerda vacía como "posición presente sin dato" o como un token propio.
- **Justificación histórica:**
  - Urton tabula `<null>` aparte de los valores [L-01].
  - Los khipus de trabajo se desanudaban para reutilizarlos: hay "ghost knots" en Santa KH0323 y KH0327 y en Anchucaya [L-02][L-13][L-27]. Una cuerda vacía puede ser un dato borrado, una cuerda preparada sin usar (Radicati encontró colgantes sueltos premanufacturados [L-02]) o una pérdida.
- **Contradicciones / cautelas:** **el Databook de Ascher escribe "0" para cuerdas sin nudos** (AS10, cuerdas 16–18 y 22) [L-03]. Los registros derivados de AS pueden mostrar 0 donde en realidad hay vacío: comprobar en el OKR si 0 y NULL se distinguen según la procedencia (AS frente a UR).
- **Clasificación:** SEÑAL (como estructura) y RUIDO (como valor numérico). **Relevancia:** ALTA (consigna explícita de los organizadores).

### L-P03 — Grupos de cuerdas por espaciado
- **Definición operativa:** límites de grupo donde el espaciado entre colgantes supera un umbral (en Ascher, "then space of X cm") [L-03]. Usar `cord_group` del dataset y validarlo contra el campo de espaciado.
- **Justificación histórica:** es la unidad estructural básica de Ascher [L-03][L-25].
- **Contradicciones / cautelas:**
  - Otros autores definen el grupo **por color** (los "six-cord groups" de Santa [L-02]) o por convención aritmética (las cuerdas blancas como límites [L-07]).
  - El espaciado se altera con la conservación (cordón principal remendado, por ejemplo "mend in main cord" en AS10 [L-03]).
- **Clasificación:** SEÑAL (moderada). **Relevancia:** ALTA. Huánuco tiene bloques (Estatal/Local y subcategorías) que deberían corresponder a grupos.

### L-P04 — Relaciones de suma internas ("fórmulas de Ascher")
- **Definición operativa:** buscar cuerdas cuyo valor = Σ de un conjunto contiguo (o del mismo color) de otras cuerdas, sea dentro del grupo, entre grupos o desde una subsidiaria a su colgante.
- **Justificación histórica:** al menos 74% de los khipus las contienen [L-07]. Urton y Brezine documentan sumas entre khipus de distinto nivel [L-10].
- **Contradicciones / cautelas:**
  - Las coincidencias por azar son frecuentes con valores pequeños: se necesita un modelo nulo (§4.3).
  - Las sumas entre niveles **no son exactas**: hay redondeo [L-10].
- **Clasificación:** SEÑAL. **Relevancia:** ALTA. En Huánuco serían las sumas de bloque Estatal ≈ 2000 y Local ≈ 2000 y el total ≈ 4000.

### L-P05 — Top cord como total
- **Definición operativa:** `is_top_cord` y valor del top cord frente a la Σ de su grupo.
- **Justificación histórica:** es la interpretación clásica de Ascher [L-25]. AS10 tiene dos top cords, T1 = 33 y T2 = 21 [L-03].
- **Contradicciones / cautelas:** sólo el 28% de los top cords son sumas y representan menos del 1% de las relaciones de suma. Medrano y Khosla los asocian a khipus "de trabajo" de bajo nivel [L-07].
- **Clasificación:** CONTEXTO (indicio débil). **Relevancia:** MEDIA. No exigir un top cord de 4000. Un khipu-resumen de nivel provincial **no tendría por qué** tener top cords.

### L-P06 — Coincidencia de secuencias numéricas (cuentas duplicadas)
- **Definición operativa:** alineamiento **local** (subsecuencia contigua, con posible desfase y algún hueco) de las secuencias de valores en orden. La puntuación sube con coincidencias exactas o casi exactas y con la longitud del tramo.
- **Justificación histórica:** es el criterio principal de Urton para reconocer cuentas "iguales" [L-01]. Casos documentados [L-01]:
  - AS159/AS173: 7 cuerdas idénticas, con valores y estructura de subsidiarias, desplazadas una posición.
  - AS114/AS123: 10 cuerdas.
  - UR6/UR9/UR21.
  - Pares de Inkawasi [L-11].
- **Contradicciones / cautelas:** a menudo coincide sólo un tramo del khipu, no el khipu entero [L-01].
- **Clasificación:** SEÑAL. **Relevancia:** ALTA. Implica usar alineamiento local (tipo Smith-Waterman) y no una distancia global.

### L-P07 — Coincidencia "cercana" con diferencias sistemáticas
- **Definición operativa:** para pares alineados, el signo de (valor_A − valor_B) es constante, o la razón entre ellos es estable.
- **Justificación histórica:** AS116 < AS150 siempre que difieren, y las mitades A/B de AS114 se leen como recuentos de una misma población en dos momentos (visita/revisita) [L-01], en la línea de las readecuaciones tributarias descritas por Julien [L-18].
- **Contradicciones / cautelas:** también puede ser otro autor u otra fuente [L-01].
- **Clasificación:** SEÑAL. **Relevancia:** ALTA. Un khipu chupaychu real no tiene por qué reproducir exactamente las cifras de la transcripción de 1549: las cifras de servicio fluctuaban (la sal se da como 60 "y a veces 45" [L-05]).

### L-P08 — Totales administrativos redondos frente a conteos reales
- **Definición operativa:** comparar Σ de bloques con múltiplos de 100 y 1.000 con tolerancia (por ejemplo ±5%). Puntuar la cercanía a 4000, 2000 y 500.
- **Justificación histórica:**
  - La base tributaria chupaychu es decimal: 4 waranqa = 4.000, frente a una población real de 4.108 según secundarias [L-18][L-05].
  - UR6 suma 2.962, cerca de las "tres guarangas" [L-01].
  - **La propia lista de 1549 suma 3.938, no 4.000** [L-05].
- **Contradicciones / cautelas:** si UR6 contiene etiquetas, su suma real es 2.114 [L-01]. Una cercanía numérica puede ser coincidencia: se necesita un modelo nulo.
- **Clasificación:** SEÑAL con tolerancia. **Relevancia:** ALTA.

### L-P09 — Ternas numéricas como "etiquetas"
- **Definición operativa:** ternas de cuerdas adyacentes con patrón x–y–x o x–y–z que se repiten (con variaciones) dentro del khipu o entre khipus. Son candidatas a excluirse de las sumas.
- **Justificación histórica:** en UR6 aparecen 10 ternas (20-61-20, 11-35-20, 30-65-20/30-80-20, 10-30-10…) en las últimas tres cuerdas de los loop pendants, repetidas en UR9 y UR21 [L-01].
- **Contradicciones / cautelas:** es una hipótesis del propio Urton, no probada [L-01].
- **Clasificación:** CONTEXTO. **Relevancia:** MEDIA. Se relaciona con la pista de las "series de tres" y advierte que **no todas las cuerdas son cantidades**.

### L-P10 — Bandas de color frente a seriación
- **Definición operativa:**
  - *Bandas*: tramos contiguos de cuerdas del mismo color (por ejemplo, grupos de 6 del mismo color).
  - *Seriación*: un ciclo de colores que se repite (A, B, C, A, B, C…).
  - Calcular para cada khipu la proporción de cada patrón (longitud de tramos frente a periodicidad).
- **Justificación histórica:** bandas = datos individuales y seriación = datos agregados, según el modelo de Anchucaya [L-13], con apoyo estadístico en todo el corpus [L-15], citado en [L-02].
- **Contradicciones / cautelas:** es un modelo etnográfico tardío y local [L-13]. La estadística de Clindaniel no la leí directamente.
- **Clasificación:** SEÑAL (tipo de patrón, no colores concretos). **Relevancia:** MEDIA-ALTA. El modelo de Huánuco lista **categorías agregadas** (servicios con cientos de casas), así que es más esperable una **seriación** o una alternancia por bloques que bandas de individuos. Un khipu de grupos de 6 en bandas tipo Santa es probablemente un padrón individual y no un resumen de servicios.

### L-P11 — Color absoluto (código Ascher) como identificador del servicio
- **Definición operativa:** igualdad de códigos de color (W, AB, MB…) entre el modelo y el khipu.
- **Justificación (en contra):**
  - Khipus con valores casi idénticos tienen **colores distintos** (AS194/195) [L-01].
  - Las convenciones de color varían entre quipucamayocs incluso dentro de un mismo archivo (Puruchuco: BAG2 frente a BCG2) [L-01].
  - El color forma parte de un universo textil más amplio [L-15].
  - En Collata, color y fibra son locales y tardíos [L-14].
  - La experta del hackatón coincide: "los colores son locales".
- **Contradicciones / cautelas:** sí hay casos con patrón de color conservado entre pares (AS116/AS150, alternancia W/RB) [L-01]. Lo que se conserva es el **patrón** (repetición/contraste), no el tono.
- **Clasificación:** RUIDO como valor absoluto; SEÑAL como estructura relativa (cambios de color en los mismos límites, repeticiones). **Relevancia:** ALTA, como advertencia.

### L-P12 — Color relativo: cambios de color alineados con límites de bloque
- **Definición operativa:** recodificar el color de cada khipu como secuencia de índices de "primera aparición" (A, B, A, C…), lo que lo hace invariante a la paleta. Medir si los cambios de color coinciden con límites de grupo o de bloque del modelo.
- **Justificación histórica:** en AS114 los mismos colores marcan las mismas secciones en las dos mitades, como "identity labels" de grupos cuyas cantidades cambian [L-01]. Los grupos de seis de Santa son de color uniforme [L-02].
- **Contradicciones / cautelas:** sin modelo nulo, la coincidencia de límites puede ser trivial si el khipu tiene pocos colores.
- **Clasificación:** SEÑAL. **Relevancia:** ALTA.

### L-P13 — Orden jerárquico de las categorías
- **Definición operativa:**
  - Preservar el orden de las cuerdas y comparar el orden de los bloques.
  - Como prueba concreta: en el modelo, los servicios cusqueños/estatales van al principio y el trabajo "sin salir de su tierra" al final. Buscar en el khipu que los bloques de mayor valor estatal precedan a los locales.
  - Rasgo derivado: la posición relativa del bloque grande final (500 + 500).
- **Justificación histórica:**
  - La lista de 1549 va de Cusco y la realeza a las guarniciones, la producción, los servicios regionales (tambo de Huánuco), la guerra y, al final, el trabajo local [L-05].
  - En el padrón de 1670, las pachacas aparecen en un orden jerárquico alternante (Collana/Payan/Cayao) y el primer nombre sería el principal [L-02].
  - Garcilaso: "por su orden, empezando de las de más calidad" (no verificado) [L-23].
  - La experta: "el orden … es estándar".
- **Contradicciones / cautelas:**
  - El orden de la transcripción española pudo ser reordenado por el escribano. FitzPatrick argumenta que lo dictó un informante indígena, pero es una inferencia [L-02].
  - No encontré un testimonio explícito de la regla "primero estatal, luego local" en khipus; se infiere de la lista misma.
- **Clasificación:** SEÑAL. **Relevancia:** ALTA.

### L-P14 — Número de entidades ≈ número de cuerdas o grupos
- **Definición operativa:** |n_cuerdas_con_valor − 26| o |n_grupos − n_bloques|, con tolerancia de ±1–3.
- **Justificación histórica:** en Santa, 133 grupos frente a 132 tributarios (130 nombrados); Urton acepta discrepancias pequeñas como "noise" [L-09][L-02].
- **Contradicciones / cautelas:** un khipu resumen puede llevar cuerdas extra (totales, etiquetas [L-P09]) o haber perdido cuerdas.
- **Clasificación:** SEÑAL (filtro grueso). **Relevancia:** ALTA. El modelo tiene unas 26 entradas; la versión del hackatón tiene alrededor de 24, véase §5.

### L-P15 — Rasgos binarios direccionales (S/Z, recto/verso)
- **Definición operativa:** proporción de recto/verso en la primera cuerda de cada grupo; dirección de los nudos.
- **Justificación histórica:** codificación binaria [L-21]; recto/verso como mitad en Santa [L-08][L-02]; relación entre nudo y mitad en otra tabla colonial [L-34].
- **Contradicciones / cautelas:**
  - La torsión **no está registrada** en colecciones enteras y domina el clustering por sesgo de colección [L-17].
  - La asignación de mitades en Santa cambia según el autor [L-02 frente a L-08].
  - Probablemente no está en la edición base del dataset.
- **Clasificación:** CONTEXTO/RUIDO para nuestro objetivo. **Relevancia:** BAJA, aunque una partición en dos mitades podría reflejar Estatal/Local si los datos existen.

### L-P16 — Fórmula total = fijo + resto (Inkawasi)
- **Definición operativa:** grupos donde la primera cuerda = Σ de las siguientes y una de ellas tiene un valor constante (10 o 15) que se repite en todo el khipu.
- **Justificación histórica:** documentada en Inkawasi [L-12].
- **Contradicciones / cautelas:** es una fórmula **local** de ese archivo [L-12].
- **Clasificación:** CONTEXTO. **Relevancia:** BAJA. Sirve como control negativo: los khipus de almacén probablemente no son listas de mit'a.

### L-P17 — Estructura calendárica o periódica
- **Definición operativa:** grupos de tamaño casi constante (29–31, 12 y similares) que se repiten.
- **Justificación histórica:** UR6 tiene 24 conjuntos de 29–31 cuerdas (dos años), con periodicidad contable de 4 meses (Polo, Matienzo) [L-01].
- **Clasificación:** CONTEXTO. **Relevancia:** BAJA. Sirve como filtro negativo: un khipu calendárico no es una lista de servicios.

### L-P18 — Procedencia y archivo
- **Definición operativa:** usar `provenance` o región para priorizar o estratificar, nunca para puntuar similitud.
- **Justificación histórica:** las coincidencias documentadas aparecen dentro de un mismo archivo o procedencia: Ica-Pisco, Puruchuco, Laguna de los Cóndores, Inkawasi, Santa [L-01][L-11][L-02]. Urton propone el enfoque "archival" [L-01].
- **Contradicciones / cautelas:** las procedencias de museo son a menudo vagas ("entre Ica y Pisco"), y el corpus está sesgado hacia la costa [L-17].
- **Clasificación:** CONTEXTO. **Relevancia:** MEDIA. Hay muy pocos khipus de la sierra central (Huánuco), así que un candidato costeño **no** queda descartado, pero debe declararse.

### L-P19 — Sesgo de registro o colección
- **Definición operativa:** variables como torsión, largo o fibra cuya ausencia o valor depende del investigador o del museo (AS frente a UR, Berlín frente a Lima).
- **Justificación:** el clustering separa colecciones antes que tipos [L-17]. Ascher y Mackey usan notaciones de color distintas [L-03][L-30]. Hay discrepancias de lectura entre investigadores [L-01].
- **Clasificación:** RUIDO (hay que controlarlo). **Relevancia:** ALTA para la validación: estratificar las permutaciones o los nulos por fuente de registro.

### L-P20 — Cuerdas blancas como delimitadores de sumas
- **Definición operativa:** color W en una cuerda adyacente a un cluster de cuerdas-suma.
- **Justificación histórica:** hipótesis de Medrano y Khosla [L-07].
- **Clasificación:** CONTEXTO (hipótesis). **Relevancia:** MEDIA. Puede ayudar a segmentar bloques sin usar el color como identificador del servicio.

---

## 3. Desacuerdos entre autores y recomendación

| Tema | Posiciones | Recomendación |
|---|---|---|
| **¿Qué es un "grupo"?** | Ascher: grupo = cuerdas contiguas separadas por un espacio [L-03]. Radicati/Urton/FitzPatrick en Santa: grupo = banda de 6 cuerdas del mismo color [L-02]. Medrano y Khosla: los clusters de suma pueden estar delimitados por cuerdas blancas [L-07]. | Usar el `cord_group` del dataset (espaciado) como definición primaria. Calcular además una segmentación por cambios de color y otra aritmética, y exigir robustez: un candidato debe funcionar con al menos dos segmentaciones. |
| **Codificación del color** | Ascher: códigos (W, LB, AB, MB…) con mezclas "A:B" (torcidas) y "A-B" (cambio a lo largo de la cuerda) [L-03] (semántica de los separadores de memoria, no verificado). Mackey: cadenas tipo BAG2 [L-30][L-01]. OKR: códigos Ascher. | Normalizar al código Ascher del OKR y separar el color base de los modificadores. **No comparar colores absolutos entre khipus**, sólo patrones relativos [L-P12]. |
| **Top cord** | Clásica (Ascher): top cord = suma del grupo [L-25]. Medrano y Khosla: minoritario (28% de los top cords; menos del 1% de las sumas) y propio de khipus de trabajo [L-07]. | No exigir top cords. Si existen y suman, es un bonus menor; su ausencia no penaliza. |
| **Codificación binaria (S/Z, recto/verso)** | Urton: cada elección binaria es significativa [L-21]. Clindaniel: pares marcado/no marcado [L-15]. Medrano/Urton y FitzPatrick: recto/verso = mitad, con asignaciones distintas [L-08][L-02]. Contreras: la torsión está confundida por el registro [L-17]. | Tratarla como contexto. No usarla para puntuar salvo cobertura completa y estratificación por fuente. |
| **Santa: ¿coincidencia real?** | Urton y Medrano/Urton: sí [L-09][L-08]. Hyland 2020: no, por las fechas C14 anteriores a 1670 (citado en [L-02]). FitzPatrick: posible reuso o iteración previa [L-02]. Contreras: la suma de 367 no se replica [L-17]. | Usar Santa como **analogía metodológica**, no como prueba de que haya correspondencias documento–khipu exactas. |
| **Total de UR6** | 2.962 ≈ 3 guarangas, o 2.114 si las ternas son etiquetas; el propio Urton deja ambas [L-01]. | Lección: decidir *a priori* qué cuerdas cuentan como cantidades (excluir candidatas a etiqueta) e informar los dos totales. |
| **Legibilidad entre quipucamayocs** | Cobo: cada uno entendía sólo los suyos. Garcilaso: llevaban los mismos registros. Urton: las coincidencias refutan a Cobo [L-01]. | Asumir convenciones compartidas en lo numérico y el orden, y locales en el color (coherente con la experta). |
| **¿Fonético/narrativo o contable?** | Hyland: Collata logosilábico [L-14]. Urton: no extrapolable a los khipus incas [L-14]. | Para la pregunta de nivel 1 (contable), tratar los khipus contables. Los khipus con pocos valores y mucha diversidad de color/fibra probablemente no son comparables. |

---

## 4. Analogías metodológicas

### 4.1 Santa Valley ↔ revisita de 1670 (Urton 2011/2017; Medrano & Urton 2018; FitzPatrick 2024)

Pasos del método [L-22][L-09][L-08][L-02]:
1. **Hipótesis de archivo.** Seis khipus de una misma tumba con estructura común (bandas de seis cuerdas) [L-02]. El documento ordena expresamente "ponerlo por quipo" [L-02].
2. **Correspondencia de cardinalidades.** 133 grupos de seis frente a 132 tributarios (130 nombrados). La discrepancia se tolera como "noise" [L-09][L-02].
3. **Correspondencia de total.** Σ de la primera cuerda de cada grupo ≈ 367 pesos de tributo total [L-09], según [L-02]. *Contreras no lo replica* [L-17].
4. **Correspondencia de partición.** Las primeras cuerdas son 63 recto y 70 verso. Se buscan particiones de las 6 pachacas (tamaños 18, 23, 9, 7, 41, 32) en dos tríos cuyas sumas se aproximen a 63/70 [L-08].
5. **Control estadístico.**
   - Medrano y Urton declaran su alineamiento "estadísticamente significativo" [L-02], con p = 0,045 según FitzPatrick.
   - FitzPatrick **enumera las 20 particiones** y calcula, para cada una, el error absoluto y la probabilidad bajo un nulo de amarre recto/verso aleatorio. La mejor tiene error 3 y p ≈ 0,030 [L-02].
   - *Crítica nuestra:* elegir la mejor de 20 particiones sin corregir por comparaciones múltiples infla la significación. Sus p-valores parecen ser (error+1)/134, es decir, un nulo uniforme sobre el conteo.
6. **Coherencia externa.** El orden del padrón produce una alternancia de mitades y pares jerárquicos (Collana/Payan/Cayao), que encaja con modelos andinos [L-02].
7. **Controles físicos.** Fechados C14 [L-35] y cuerdas desanudadas (reuso) [L-02].

**Lo que trasladamos:**
- Usar varias evidencias **independientes** (cardinalidad, total, partición, orden) y no una sola.
- Tolerar ruido pequeño, pero declarar la tolerancia *a priori*.
- Enumerar exhaustivamente las hipótesis alternativas (todas las asignaciones posibles de bloques) y **corregir por comparaciones múltiples** o usar un nulo por permutación que incluya la búsqueda del mejor alineamiento.
- Usar el nivel del "primer cordón de cada grupo" como portador del dato principal es una hipótesis contrastable.

### 4.2 Puruchuco (Urton & Brezine 2005) y archivos de Urton 2005

- **Búsqueda:** consultas a una base relacional (la base de datos de Harvard, antecesora del OKR) buscando números compartidos entre khipus del **mismo archivo** [L-01][L-10].
- **Criterio jerárquico:** la Σ de las cuerdas de un mismo color en el khipu de nivel inferior es igual al valor de una cuerda en el de nivel superior, en cadena de tres niveles [L-10].
- **Tolerancia:** las coincidencias son aproximadas, por redondeo o promedio [L-10].
- **Identificador de archivo:** un motivo común al inicio (tres nudos en ocho) en los 21 khipus [L-10].
- **Criterio de duplicado** [L-01]:
  - Igualdad de valores en orden, incluida la estructura de subsidiarias.
  - Subsecuencias desplazadas.
  - Diferencias monótonas, interpretadas como recuentos sucesivos.
  - Comparación de "quién se parece más a quién" contando valores compartidos (Puruchuco 2/3/9).
- **Controles estadísticos:** **ninguno formal** en lo que pude leer [L-01]. Contreras (2026) señala la falta de modelos nulos en la literatura posterior [L-17], y Medrano y Khosla presentan su trabajo como "confirmatory study" [L-07], cuyo detalle no leí.

### 4.3 Recomendaciones de validación derivadas

1. **Nulo por permutación dentro del registro**, que es la consigna de los organizadores: barajar el orden de las cuerdas de cada khipu, conservando su multiconjunto de valores y colores, y recalcular la mejor puntuación de alineamiento con el modelo de Huánuco. Así se controla que khipus grandes o con muchos 40 y 400 coincidan por azar.
2. **Nulo de valores:** remuestrear valores de la distribución del corpus, estratificada por procedencia o fuente de registro [L-P19].
3. **Corrección por búsqueda:** con unos 600 khipus y múltiples desfases y segmentaciones, usar el máximo del nulo (estilo Westfall-Young) o una FDR.
4. **Evidencias independientes** al estilo Santa: (a) cardinalidad, (b) totales de bloque, (c) orden, (d) patrón de color relativo. Informar cada una por separado.

---

## 5. Otras correspondencias "khipu ↔ texto" utilizables como modelos de referencia o controles

| Caso | Contenido | Estado / fuente | Uso posible |
|---|---|---|---|
| **Chupaychu 1549 (Huánuco)** | 26 servicios a la mit'a. Total declarado: 4.000 casas; suma de la lista: 3.938 | Murra 1982 [L-05]; Julien 1988 [L-18]; Julien 1982, Tabla 5.6 (vía [L-04]); edición de la visita [L-31] | Modelo principal. **Comprobar la reconstrucción de Rojas**: la lista del hackatón omite al menos los ítems de 10 (armas de Topa Inca) y 20 (cuerpo de Huayna Capac) que sí están en Murra 1982 [L-05]. La división "2000 Estatal / 2000 Local" no aparece explícita en el extracto leído: es una interpretación que hay que documentar. |
| **Santa / San Pedro de Corongo 1670** | Padrón de 132 tributarios en 6 pachacas; tributo total 367 pesos | Zevallos Quiñones 1991 (vía [L-02]); [L-08][L-09] | Control positivo de método: probar nuestro algoritmo con KH0323–KH0328 y el padrón. |
| **Quipu de Guaman (Chachapoyas)** | "Tres guarangas" (3.000 tributarios) registradas en un quipu (documentos de 1540–70) | Espinoza Soriano 1967; Schjellerup 1997 (vía [L-01]) | UR6 (KH correspondiente en el OKR) es un candidato documentado de total ≈ 3.000. Sirve como **control de "total redondo"** y para calibrar la tolerancia. |
| **Puruchuco** | Cuentas jerárquicas de 3 niveles | [L-10][L-01] | Control positivo para detectar sumas entre khipus. |
| **Ica-Pisco / Berlín (AS114/123, AS159/173, AS116/150, AS194/195)** | Duplicados y recuentos | [L-01] | Controles positivos de alineamiento local con colores distintos. |
| **Inkawasi** | Depósitos de ají, maní y frijol; fórmula total = fijo + resto | [L-11][L-12] | Control negativo o tipológico: contabilidad de almacén, no mit'a. |
| **Anchucaya (Huarochirí)** | Khipus de trabajo comunal del siglo XX; bandas = individuos, seriación = agregados | [L-13] | Modelo etnográfico de categorías de trabajo. |
| **Collata** | Khipus epístola del siglo XVIII, posiblemente fonéticos | [L-14] | Control negativo: no son contables. |
| **Textos andinos** | 22 textos basados en quipus + 8 similares: cuentas de bienes entregados, genealogías, anales | [L-20][L-06][L-19] | Fuente de otras listas ordenadas: ver si el orden "estatal antes que local" o "por calidad" se repite. Se mencionan habitualmente las cuentas de los curacas de Xauxa/Jauja (Hatun Xauxa, Lurinhuanca) a los españoles (1533–48) y la de Sacsamarca. **(no verificado en esta sesión)** |
| **Lupaqa (visita de Garci Diez de San Miguel, 1567)** | Tributos textiles (qompi/awasqa) | Citado en [L-04] | Otra lista tributaria provincial para comparar categorías y orden (no consultada directamente). |

---

## 6. Resumen operativo (para el equipo)

- **Señal fuerte:**
  - Secuencia de valores en orden, comparada con alineamiento local y con tolerancia [L-P06][L-P07].
  - Totales de bloque cercanos a cifras decimales redondas (4000/2000/500), con tolerancia de unos ±5% [L-P08][L-P04].
  - Orden jerárquico de los bloques: estatal/imperial primero, local al final [L-P13].
  - Cardinalidad parecida (unas 24–26 entradas con valor) [L-P14].
  - Cambios de color alineados con límites de bloque, en forma relativa [L-P12].
  - Tipo de patrón de color: seriación o bloques antes que bandas individuales [L-P10].
- **Ruido:** el color absoluto [L-P11], la torsión y otros rasgos de registro [L-P15][L-P19], y el 0 de Ascher usado como cero [L-P02].
- **Contexto:** top cords [L-P05], procedencia [L-P18], ternas-etiqueta [L-P09], fórmulas de almacén [L-P16] y calendarios [L-P17].
- **Validación:** permutaciones dentro del registro, con corrección por búsqueda; controles positivos (Santa, Puruchuco, los duplicados Ascher de Urton 2005) y negativos (Inkawasi, Collata, calendarios).
