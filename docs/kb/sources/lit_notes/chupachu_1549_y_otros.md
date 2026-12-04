# Notas crudas: visita Chupaychu 1549 y otras fuentes

## Lista de servicios (Murra 1982 vía World History Commons)
URL: https://worldhistorycommons.org/report-general-inspection-chupaychu
Fuente citada: Murra, J. V. 1982. "The Mit'a Obligations of Ethnic Groups to the Inka State", en Collier, Rosaldo & Wirth (eds.), The Inca and Aztec States 1400-1800, pp. 240-243. Academic Press.
El informe 1549 se basa en la lectura de un quipu por un andino; la página numera las entradas como "cuerdas" 1-26 (numeración de la edición, no necesariamente del quipu).

| # | servicio | valor |
|---|---|---|
|1|muros en Cusco (permanentes, reemplazo si muere)|400|
|2|sembrar en Cusco|400|
|3|servicio personal de Huayna Capac|150|
|4|guarda del cuerpo de Topa Inca|150|
|5|guarda de sus armas|10|
|6|guarnición Chachapoya|200|
|7|guarnición Quito|200|
|8|guarda del cuerpo de Huayna Capac|20|
|9|plumas|120|
|10|miel|60|
|11|tejer ropa fina (cumbi)|400|
|12|tintes/colores|40|
|13|pastores (ganado)|240|
|14|guardar chacras en el valle (maíz a Cusco/depósitos)|40|
|15|ají para Cusco|40|
|16|sal|60 (a veces 45)|
|17|coca (Cusco y depósitos de Huánuco)|60|
|18|cacerías de venados con el Inca|40|
|19|ojotas (suelas)|40|
|20|carpinteros (platos, escudillas)|40|
|21|olleros (a Huánuco Pampa)|40|
|22|guarda del tambo de Huánuco|68|
|23|cargadores entre tambos (Pumpu, etc.)|80|
|24|guarda de mujeres del Inca|40|
|25|ir a la guerra con el Inca / cargar andas|500|
|26|sembrar y otros trabajos sin salir de su tierra|500|

Suma (con sal=60): 3.938; con sal=45: 3.923. La anotación dice 4.000 casas (4 waranqa).
Orden observado: Cusco/imperial -> realeza/momias -> guarniciones lejanas -> artesanías/producción -> servicios regionales (tambo Huánuco, cargadores) -> guerra -> trabajo local "sin salir de su tierra" al final.
Nota: la lista del modelo del hackatón (400,400,150,150,200,200,120,60,400,40,240,40...,68,80,40,500,500) omite los ítems 10 y 20 (armas, cuerpo de Huayna Capac) -> verificar con la reconstrucción de Alejo Rojas.

## Julien
- Julien 1988 "How Inca Decimal Administration Worked", Ethnohistory 35(3) (páginas en conflicto entre fuentes: 257-279 vs 357-379, no verificado). Según secundarias: analiza la transcripción del quipu tributario chupacho; el total real 4.108 personas, pero la base tributaria = 4 waranqa (4.000) / 40 pachaka (secundaria, no verificado en original).
- Julien 1982 (Lake Titicaca), Tabla 5.6 = "comprehensive labor assignment for Huánuco province" (citado en Julien, Indiana, textiles; leído texto completo `../pdfs/indiana_1849.txt`). En esa asignación no aparece producción de awasqa, sí especialistas qompi.
- Julien (Indiana, "Spanish Use of Inca Textile Standards"): en Huánuco, grupos de especialistas cubrían la demanda española y quedaban exentos de otras cargas (Ortiz de Zúñiga 1967: 37-38, 59, 61, 64).

## Medrano & Khosla 2024 (abstract + referencias, landing page Cambridge)
- 650 khipus; fórmulas Ascher caracterizan ≥74% (76%: 482/636 con nudos, según snippet del PDF); top cords: 28% (107/376) de top cords son suma; <1% de las relaciones de suma; top cords = marcadores de khipus "de trabajo" de bajo nivel; cuerdas blancas como límites de clusters de suma; reunión de 2 fragmentos por aritmética.

## Ascher databook (Cornell)
- indivis.htm: AS10-AS215 (PDF por khipu), asteriscos = fotos.
- intro-2.pdf (Databook II): sistema de etiquetas; AS1-9 (1972), Databook I (1978) -> 262 khipus publicados; Databook II -> 277; AS201+ en Databook II; AS87/N3 = Nordenskiöld 3.
- AS10 (Hannover nº 6271): descripción posicional en cm del cordón principal: "group of 6 pendant cords (1-6), then space of 0.5 cm"... top cords T1, T2; tabla por cuerda: nudos (nº, tipo s/L/E, posición cm), largo, color (W, LB:W, RG:W...), valor, subsidiarias. CUERDAS SIN NUDOS se tabulan con valor "0" (cuerdas 16,17,18,22: nudos "--", valor 0). => en Ascher, "0" puede significar "sin nudos".

## Otros
- Urton & Brezine 2005 (Science 309:1065-67): 21 khipus Puruchuco; 7 relacionados; sumas de cuerdas del mismo color en un khipu ≈ cuerdas correspondientes de otro, y éste de un tercero; no exacto (redondeo/promedio según Urton); 3 nudos en ocho al inicio en los 21 = posible identificador de lugar (vía secundarias: Nature news, NBC, Eurekalert).
- Urton & Chu 2015 (LAA 26(4):512-529): Inkawasi, 34 khipus, pares atados con registros muy similares; checks-and-balances; unidades estandarizadas (rejillas en el piso).
- Urton & Chu 2019 (LAA 30(1):1-16, DOI 10.1017/laq.2018.64): fórmula total = número fijo + otros; número fijo (10 o 15) = deducción/impuesto; alternativa semillas.
- Hyland 2016 (J. Material Culture 21:490-509): Anchucaya, quipus de trabajo comunal hasta 1940s; bandas = datos individuales, seriación = agregados; etnocategorías andinas.
- Hyland 2017 (Current Anthropology 58(3)): Collata, 95 signos, fibra/color, logosilábico; Urton escéptico respecto a Inca.
- Brezine et al. 2024 (LAA, DOI 10.1017/laq.2023.71): KH0001-KH0630; campo okr_num; duplicados eliminados.
- Contreras 2026 (arXiv 2607.00185): OKR 619 khipus; clusters UMAP+HDBSCAN dominados por sesgo de colección (twist no registrado); Inka LH: 85,3% torsión S.
- Pärssinen & Kiviharju 2004 Textos Andinos I: 22 textos basados en quipus + 8 similares (reseña Garrido 2006, leída). Tomo II 2010.
- Medrano 2021 Ethnohistory 68(2):311-341: tipología de transcripciones (tesis 2019: cronología y moneda son categorías más distinguibles) — sólo abstract de la tesis vía snippet.
