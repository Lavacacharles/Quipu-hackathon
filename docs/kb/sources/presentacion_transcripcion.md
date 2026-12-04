# Transcripción de las diapositivas de Alejo Rojas (modelo del quipu de Huánuco)

Dos versiones del mismo material:

| ID | Archivo | Páginas | Título (metadatos) | sha256 (16) |
|---|---|---|---|---|
| M-01 | `presentacion_hackathon.pdf` (exportado de PowerPoint, 2026-11-28; también `Algoritmo.Bootcamp (1).pptx`) | 9 | "BOOTCAMP – Algoritmo" | `0fde1ea7ce95271d` |
| M-02 | `hackaton-quipu-2026/dataset/sources/guides/huanuco-quipu.pdf` (Keynote, 2026-11-28) + `images/huanuco-1..8.png` | 8 | "Quipu Huánuco" | `dd1dc5f0597624cd` |

Imágenes renderizadas: `docs/kb/sources/img/pres_pNN.png` y `guide_pNN.png`. Las tablas se transcribieron mirando las imágenes (pdftotext desordena las celdas).

## Diferencias entre M-01 y M-02

1. Portada: M-01 "BOOTCAMP / Algoritmo / Alejo Rojas" con logos Corporación Khipu e INKALAB (Laboratorio de Innovación y Calidad); M-02 "Quipu Huánuco / Alejo Rojas".
2. Pág. 5 (tabla Protocolo): en M-02 la tabla está **recortada abajo**: falta la fila "Agricultores y para otros servicios / Local / 500" y la celda SUMA "1000"; sólo se ve "Soldados y hamaqueros / Estatal / 500 / 500". En M-01 está completa.
3. M-01 tiene una 9.ª página: "Actividad 2 – Modelo didáctico del quipu de Huánuco".
4. Págs. 2, 3, 4, 6, 7 y 8: mismo contenido.
5. `reconstruction-1.png` / `reconstruction-2.png` **no** son del modelo de Huánuco: son la guía "Cómo reconstruir un quipu" (QU0001 / KH0002, consultas SQL y espaciado de grupos).

---

## Pág. 1 — Portada
"BOOTCAMP – Algoritmo – Alejo Rojas" (M-01) / "Quipu Huánuco – Alejo Rojas" (M-02).

## Pág. 2 — Huánuco
- 1549
- Provincia inca
- Grupo étnico chupaycho
- 4 huarangas
- "Lo que daban al inca"
- Imagen: mapa de la región Huánuco–Xauxa–Lima (Huánuco Pampa, Pumpu, Hatun Xauxa, Tarmatambo; recuadro del Perú con Quito, Chachapoyas, Cuzco), marcas rojas en Conchumayo y Lima.

## Pág. 3 — Testimonio, cuerdas 1–12 (negritas en el original sobre números y oficios)
> **Pregunta:** Fueles preguntado qué servicio hazía esta dicha provincia de los chupachos al Ynga en el Cuzco e fuera de él a la continua...

- [Cuerda 1] ...quedauan en el Cuzco a la continua **quatrocientos** yndios e yndias para hazer **paredes** e sy se muría alguno daban otro...
- [Cuerda 2] ...más dauan **quatrocientos** yndios para **sembrar** chácaras en el Cuzco para que comyese la gente y hacer su camarico.
- [Cuerda 3] Más para **yanaconas de Guaynacaba** çiento e çinquenta yndios a la continua.
- [Cuerda 4] Más para guarda del cuerpo de **Topa Ynga Yupangue** después de muerto çiento çinquenta yndios a la continua.
- [Cuerda 5] Más para guarda de los **Chachapoyas** dozientos indios.
- [Cuerda 6] Más para guarda de **Quyto** dozientos yndios.
- [Cuerda 7] ...a las mynas de **oro** dixeron que de cada cient indios hechaban tres...
- [Cuerda 8] ...daban ansimysmo sesenta yndios y sesenta yndias para que sacasen **plata**...
- [Cuerda 9] Más para hacer **plumas** ciento veynte indios
- [Cuerda 10] Más para sacar **miel** sesenta indios.
- [Cuerda 11] Más daban para **cumbicos** quatrocientos yndios.
- [Cuerda 12] Más para hacer **tinturas** e colores quarenta yndios.

## Pág. 4 — Testimonio, cuerdas 13–23
- [Cuerda 13] Más para guardar las **obejas dozientos e quarenta** yndios.
- [Cuerda 14] Más le daban para guarda de las chácaras que tenyan en todo este valle **quarenta** yndios y el **mahíz** de ellas llebaban la mayor parte al Cuzco e lo demás a los depósitos.
- [Cuerda 15] Más daban **quarenta** yndios para senbrar **axí** el qual lleuaban al Cuzco.
- [Cuerda 16] Más daban para hazer **sal** vnas vezes sesenta yndios y otras **quarenta** e cinquenta.
- [Cuerda 17] Mas daban **sesenta** yndios para hazer la **coca** la qual coca lleuaban al Cuzco e a los depósytos de Guanuco e vnas vezes lleuaban dozientos costales e otras quarenta.
- [Cuerda 18] Más dauan **quarenta** yndios para que andubiesen con la persona del Ynga a tomar **benados**.
- [Cuerda 19] Más daban **quarenta** yndios para hazer **suelas** e las llevaban al Cuzco e a los depósytos.
- [Cuerda 20] Más daban **quarenta carpinteros** para hazer platos y escudillas e otras cosas para el Ynga e lo lleuaban al Cuzco.
- [Cuerda 21] Más daban **quarenta olleros** para hazer ollas e las llevaban a Guanuco.
- [Cuerda 22] Más. daban para yr con la persona del Ynga a la **guerra** e para las amacas **quinientos** yndios e yban a Quito e a otras partes
- [Cuerda 23] Más daban **quynientos** yndios para **sembrar** y otras cosas syn salir de sus tierras.

(Nota: esta lista de 23 cuerdas omite las cuerdas 5, 8, 22, 23 y 24 de Murra 1983 e inserta oro y plata como cuerdas 7–8.)

## Pág. 5 — "PROTOCOLO DEL QUIPU DE HUANUCO (1549)" (transcripción fiel)

Celdas combinadas indicadas con "↳" (la celda de arriba abarca esa fila). Colores de fondo del original entre corchetes.

| SERVICIOS | CATEGORIAS | VALOR | SUMA | TOTAL |
|---|---|---|---|---|
| Albañiles | Estatal | 400 | **800** | **1500** |
| Agricultores | ↳ | 400 | ↳ | ↳ |
| Yanaconas de Huayna Capac | ↳ | 150 | 300 | ↳ |
| Yanaconas de Tupac Inca Yupanqui | ↳ | 150 | ↳ | ↳ |
| Yanaconas de Tupac Inca Yupanqui | ↳ | 10 [celeste] | (vacía) | ↳ |
| Mitmas a Chachapoyas | ↳ | 200 | 400 | ↳ |
| Mitmas a Quito | ↳ | 200 | ↳ | ↳ |
| Yanaconas de Huayna Capac | ↳ | 20 [celeste] | (vacía) | ↳ |
| Mineros de oro [gris] | **1: Extractores** | 120 | **360** | **800** |
| Mineros de plata [gris] | ↳ | 60 | ↳ | ↳ |
| Recolectores de plumas [gris] | ↳ | 120 | ↳ | ↳ |
| Recolectores de miel [gris] | ↳ | 60 | ↳ | ↳ |
| Tejedores [gris claro] | **2: Tejedores** | 400 | **440** | ↳ |
| Tintoreros [gris claro] | ↳ | 40 | ↳ | ↳ |
| Guardas de ganado [gris] | **3: Pastores** | 240 | 240 | **700** |
| Guardas de maíz [gris claro] | **4: Productores** | 40 | 180 | ↳ |
| Guardas de ají | ↳ | 40 | ↳ | ↳ |
| Guardas de sal | ↳ | 40 | ↳ | ↳ |
| Guardas de coca | ↳ | 60 | ↳ | ↳ |
| Cazadores de venados [gris] | **5: Cazadores** | 40 | 40 | ↳ |
| Zapateros [gris claro] | **6: Artesanos** | 40 | 120 | ↳ |
| Carpinteros | ↳ | 40 | ↳ | ↳ |
| Alfareros | ↳ | 40 | ↳ | ↳ |
| Guardas de tambo | Local (otros). | 68 [azul] | (vacía) | (vacía) |
| Cargadores de tambo | ↳ | 80 [verde] | ↳ | ↳ |
| Guardas de las vírgenes del Inca | ↳ | 40 [verde] | ↳ | ↳ |
| Soldados y hamaqueros | Estatal | 500 | **1000** | **500** |
| Agricultores y para otros servicios [gris] | Local | 500 | ↳ | **500** |

A la derecha: fotografía de un quipu físico (modelo didáctico) sobre fondo gris: cuerda principal trenzada roja/blanca con extremo colgante; ~26 colgantes en blanco, rosado/marrón claro, azul, marrón anaranjado y verde grisáceo; nudos agrupados a dos alturas (centenas arriba, decenas abajo); una cuerda azul con nudo largo.

## Pág. 6 — Diagrama (sin texto extraíble)
Dos esquemas sobre fondo negro, cuerda principal horizontal moteada (beige/marrón). Valores escritos verticalmente.

**Esquema superior (26 colgantes + 2 subsidiarias, = registro QU1001):**
`400 (blanco) · 400 (rayado blanco/marrón) · 150 (marrón rojizo) + subsidiaria 10 (azul) · 150 (marrón rojizo) + subsidiaria 20 (azul) · 200 (blanco) · 200 (blanco)` — hueco — `120 · 60 · 120 · 60 (blancos) · 400 · 40 (ocre) · 240 (blanco) · 40 · 40 · 40 · 60 (ocre) · 40 (blanco) · 40 · 40 · 40 (ocre)` — hueco — `68 (azul) · 40 (verde) · 40 (verde)` — hueco grande — `500 (crema) · 500 (rayado blanco/marrón)`.

**Esquema inferior (23 colgantes, sin subsidiarias ni el bloque 68/40/40):** idéntico al superior sin las subsidiarias 10 y 20 y sin el grupo azul/verde.

Agrupación visual: [1–6] · [7–21] · [22–24] · [25–26]. No hay hueco visible entre 2 y 3, ni entre 12 y 13, ni entre 25 y 26.

## Pág. 7 — Tabla de totales propuestos + esquema inferior

| SERVICIO | CATEGORÍA | VALOR | SUMA | | | |
|---|---|---|---|---|---|---|
| Albañiles | Estatal | 400 | 800 | 1500 | **2000** | **4000** |
| Agricultores | ↳ | 400 | ↳ | ↳ | ↳ | ↳ |
| Yanaconas de Huayna Capac | ↳ | 150 | 300 | ↳ | ↳ | ↳ |
| Yanaconas de Tupac Inca Yupanqui | ↳ | 150 | ↳ | ↳ | ↳ | ↳ |
| Mitmas a Chachapoyas | ↳ | 200 | 400 | ↳ | ↳ | ↳ |
| Mitmas a Quito | ↳ | 200 | ↳ | ↳ | ↳ | ↳ |
| Mineros de oro | 1: Extractores | 120 | 360 | **1500** | **2000** | ↳ |
| Mineros de plata | ↳ | 60 | ↳ | ↳ | ↳ | ↳ |
| Recolectores de plumas | ↳ | 120 | ↳ | ↳ | ↳ | ↳ |
| Recolectores de miel | ↳ | 60 | ↳ | ↳ | ↳ | ↳ |
| Tejedores | 2: Tejedores | 400 | 440 | ↳ | ↳ | ↳ |
| Tintoreros | ↳ | 40 | ↳ | ↳ | ↳ | ↳ |
| Guardas de ganado | 3: Pastores | 240 | 240 | ↳ | ↳ | ↳ |
| Guardas de maíz | 4: Productores | 40 | 180 | ↳ | ↳ | ↳ |
| Guardas de ají | ↳ | 40 | ↳ | ↳ | ↳ | ↳ |
| Guardas de sal | ↳ | 40 | ↳ | ↳ | ↳ | ↳ |
| Guardas de coca | ↳ | 60 | ↳ | ↳ | ↳ | ↳ |
| Cazadores de venados | 5: Cazadores | 40 | 40 | ↳ | ↳ | ↳ |
| Zapateros | 6: Artesanos | 40 | 120 | ↳ | ↳ | ↳ |
| Carpinteros | ↳ | 40 | ↳ | ↳ | ↳ | ↳ |
| Alfareros | ↳ | 40 | ↳ | ↳ | ↳ | ↳ |
| Soldados y hamaqueros | Estatal | 500 | 1000 | 500 | (en 1.er 2000) | ↳ |
| Agricultores y para otros servicios | Local | 500 | ↳ | 500 | (en 2.º 2000) | ↳ |

Lectura de las celdas combinadas en la imagen: el primer "2000" (blanco) cubre las filas Estatal (1500) y la fila "Soldados… Estatal 500"; el segundo "2000" (gris) cubre las categorías 1–6 ("1500" = 800 + 700 de la pág. 5) y la fila "Agricultores… Local 500". La celda "4000" abarca todo. La tabla omite las filas 10, 20, 68, 80 y 40 de la pág. 5. Debajo, el esquema inferior de la pág. 6.

## Pág. 8 — "Un quipu de planificación estatal inca"
- Algoritmo constructivo: 10 pasos
- Algoritmo lógico: Protocolo
- Función: Reparto de servicios laborales
- Gestión: Planificación / ejecución
- Quipu clave

(No hay en ninguna versión, ni en las notas del .pptx, el detalle de los "10 pasos".)

## Pág. 9 (sólo M-01) — "Actividad 2"
- Modelo didáctico del quipu de Huánuco
