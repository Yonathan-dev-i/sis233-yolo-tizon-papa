# B1. Bitácora de búsqueda

## 1. Conceptos y sinónimos

| Concepto | Español | Inglés |
|---|---|---|
| Cultivo | papa, patata | potato |
| Enfermedad | tizón tardío, tizón temprano, tizón | late blight, early blight, leaf disease |
| Técnica | redes neuronales, aprendizaje profundo | deep learning, neural networks |
| Modelos | YOLO | YOLOv8, YOLO11, YOLO26 |

## 2. Recolección original (setiembre y octubre de 2026)

Las fechas y los sitios se recuperaron de los archivos PDF del proyecto: la fecha es la del archivo y el sitio es el origen de descarga que guardó Windows.

| Fuente | Fecha del archivo | Sitio de descarga |
|---|---|---|
| Shabrina et al. (2024) | 21-09-2026 y 28-09-2026 | ResearchGate (copia del 28-09) |
| Pineda Medina et al. (2024) | 28-09-2026 | MDPI |
| Xu et al. (2026) | 28-09-2026 | MDPI |
| Ma et al. (2026) | 28-09-2026 | MDPI |
| Radočaj et al. (2025) | 28-09-2026 | MDPI |
| Zhu et al. (2025) | 28-09-2026 | MDPI |
| Li, Zhao et al. (2025) | 28-09-2026 | MDPI |
| Li, Chen et al. (2024) | 28-09-2026 | ResearchGate |
| Lozada-Portilla et al. (2021) | 28-09-2026 y 05-10-2026 | ResearchGate y Revista U.D.C.A |
| Cairampoma et al. (2026) | 05-10-2026 | Scientia Agropecuaria |
| Mohanty et al. (2016) | 05-10-2026 | Frontiers |
| Fry et al. (2015) | 05-10-2026 | APS Journals |
| Redmon et al. (2016) | 05-10-2026 | CVF Open Access |
| Otzen y Manterola (2017) | 05-10-2026 | SciELO Chile |
| Gamboa y Lindqvist-Kreuze (2021) | 05-10-2026 | CGSpace (CGIAR) |
| Galán Zapata (2021) | 05-10-2026 | Repositorio USAT |
| Alkhammash (2026); Aleinzi (2025) | 05-10-2026 | Sitio de terceros, no la editorial |

**Lo que no se recuperó.** No se encontró registro de las ecuaciones, los filtros ni el número de resultados de esas semanas. **Queda declarado como PENDIENTE** y no se reconstruye de memoria. La sección 3 aporta una búsqueda nueva, completa y repetible.

## 3. Búsqueda reproducible (28-12-2026)

La ejecutó una herramienta de IA a pedido del estudiante (ver `B8_declaracion_IA.md`), en las páginas públicas de cada base y sin sesión institucional.

| N.º | Base | Ecuación exacta | Filtros | Resultados | Revisado |
|---|---|---|---|---|---|
| 1 | **SciELO** (regional) | `(papa OR patata OR potato) AND (tizón OR blight) AND ("redes neuronales" OR "deep learning" OR "aprendizaje profundo")` | Ninguno | **3** | Los 3 |
| 2 | **PubMed** | `potato[Title/Abstract] AND leaf[Title/Abstract] AND disease[Title/Abstract] AND YOLO*[Title/Abstract]` | 2020–2026 | **9** | Los 9 |
| 3 | **PubMed** | `potato[Title/Abstract] AND "late blight"[Title/Abstract] AND "deep learning"[Title/Abstract]` | 2020–2026 | **16** | Los 16 |
| 4 | **IEEE Xplore** | `potato AND leaf AND disease AND YOLO` | 2020–2026 | **46** | Todos los títulos |
| 5 | **IEEE Xplore** | `YOLOv8 AND (YOLO11 OR YOLOv11) AND (YOLO26 OR YOLOv26) AND (potato OR leaf)` | Ninguno | **3** | Los 3 títulos |
| 6 | **ScienceDirect** | `"potato leaf" AND "late blight" AND YOLO` | 2020–2026 | **45** | Primeros 20 títulos |
| 7 | **DOAJ** | `bibjson.title:potato AND bibjson.title:leaf AND YOLO` | 2020–2026 | **2** | Los 2 |
| 8 | **DOAJ** | `YOLOv8 AND YOLO11 AND YOLO26 AND potato` | Ninguno | **0** | – |
| 9 | **DOAJ** | `"potato leaf" AND "late blight" AND PlantVillage` | 2020–2026 | **9** | Los 9 títulos |
| 10 | **ALICIA** (CONCYTEC, Perú) | `papa tizón redes neuronales` | Ninguno | **6** | Los 6 |
| 11 | **OpenAlex** | `"potato leaf" AND YOLO` | Desde 2020, título y resumen | **16** | Títulos |
| 12 | **OpenAlex** | `YOLOv8 AND YOLO11 AND YOLO26 AND potato` | Desde 2020, título y resumen | **0** | – |
| 13 | **OpenAlex** | `YOLOv8 AND YOLO11 AND YOLO26 AND leaf` | Desde 2020, título y resumen | **2** | Los 2 títulos |
| 14 | **OpenAlex** | `YOLOv8 AND YOLO11 AND YOLO26` | Desde 2020, título y resumen | **78** | Primeros 7 títulos |
| 15 | **OpenAlex** | `YOLO26 AND leaf AND disease AND classification` | Desde 2020, título y resumen | **4** | Los 4 títulos |
| 16 | **OpenAlex** | `PlantVillage AND bias AND background` | Desde 2020, título y resumen | **16** | Títulos |

**Búsqueda fallida.** `potato AND "late blight" AND "early blight" AND PlantVillage` devolvió en OpenAlex el error 429 (demasiadas solicitudes). La búsqueda 9 cubre un tema parecido.

**Consulta complementaria.** En Crossref se revisaron los cinco primeros resultados de `potato leaf disease YOLO` y `tizón tardío papa redes neuronales`. No se informa su total, porque Crossref ordena por parecido y no filtra con operadores.

## 4. Fuentes de la matriz que aparecieron

| Fuente | Búsquedas |
|---|---|
| Cairampoma et al. (2026) | 1 |
| Lozada-Portilla et al. (2021) | 1 y Crossref |
| Xu et al. (2026) | 2, 7, 11 y Crossref |
| Pineda Medina et al. (2024) | 9 |
| Hallasi Ambrocio (2024) | 10 |
| Pusdá-Chulde et al. (2026) | 15; **fuente nueva** |
| Noyan (2022) | 16 |

Muthulakshmi et al. (2024) ya estaba citado en el borrador de tesis; no se halló su PDF ni su fecha de búsqueda. Las demás fuentes proceden de la recolección original (sección 2).

## 5. Qué dice la búsqueda sobre el vacío

- Las búsquedas 8 y 12 no hallaron estudios que mencionen juntos YOLOv8, YOLO11, YOLO26 y papa.
- La búsqueda 5 halló dos comparaciones cercanas en **otros cultivos**: clasificadores YOLO en palmera datilera (https://doi.org/10.1109/icoa71047.2026.11809723) y detectores YOLO de talla nano en tomate (https://doi.org/10.1109/infinitys69204.2026.11665932). Solo se leyeron sus títulos.
- Por eso, el vacío se limita a la **papa**: comparar versiones de YOLO en hojas ya se ha hecho en otros cultivos.

## 6. Criterios de selección

- **Se incluyen** artículos revisados por pares sobre enfermedades foliares de la papa con visión por computadora, y la referencia original de clasificación con PlantVillage.
- **No cuentan para el mínimo** las tesis, los preprints, los libros ni las presentaciones. Dos quedan en la matriz con esa marca.
- **Resultado:** 11 fuentes revisadas por pares y 2 que no cuentan.
- **Por leer:** Valle-Medina et al. (2025), hallado en SciELO, clasifica los dos tizones con transformadores de visión (https://doi.org/10.37135/ns.01.15.06). Aún no está en la matriz.

## 7. Límites

- No se consultaron Scopus ni Web of Science, que requieren suscripción.
- Los totales cambian con el tiempo; corresponden al 28-12-2026.
