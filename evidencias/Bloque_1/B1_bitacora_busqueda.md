# B1. Bitácora de búsqueda

## 1. Búsqueda original (semanas 3 y 4)

**PENDIENTE.** La bitácora de esas semanas no se encontró entre los archivos del proyecto. Se conserva su resultado, la matriz de 19 fuentes (`matriz_antecedentes_tesis (1).xlsx`, modificada el 05-10-2026), pero no las ecuaciones, los filtros ni el número de resultados. No se reconstruyen de memoria.

| Base | Ecuación exacta | Filtros | Fecha | Resultados |
|---|---|---|---|---|
| [COMPLETAR] | [COMPLETAR] | [COMPLETAR] | [COMPLETAR] | [COMPLETAR] |

## 2. Búsqueda de actualización (28-12-2026)

Se hizo mediante las interfaces públicas de OpenAlex y Crossref, con apoyo de IA (ver `B8_declaracion_IA.md`). Filtro común: publicaciones desde el 01-01-2020. En OpenAlex se buscó en título y resumen.

| N.º | Base | Ecuación exacta | Resultados | Uso |
|---|---|---|---|---|
| 1 | OpenAlex | `"potato leaf" AND YOLO` | 16 | Confirma a Xu et al. (2026) |
| 2 | OpenAlex | `YOLOv8 AND YOLO11 AND YOLO26 AND potato` | 0 | Apoya el vacío declarado |
| 3 | OpenAlex | `YOLOv8 AND YOLO11 AND YOLO26 AND leaf` | 2 | Ninguno clasifica enfermedades de la papa (cosecha de morera y tableros industriales) |
| 4 | OpenAlex | `YOLOv8 AND YOLO11 AND YOLO26` | 78 | Las tres versiones ya se compararon en otros dominios; solo se revisaron los 7 primeros títulos |
| 5 | OpenAlex | `YOLO26 AND leaf AND disease AND classification` | 4 | **Fuente nueva:** Pusdá-Chulde et al. (2026) |
| 6 | OpenAlex | `PlantVillage AND bias AND background` | 16 | Ubica a Noyan (2022) |
| 7 | Crossref | `potato leaf disease YOLO` (solo artículos) | 914 190 | Sin operadores: ordena por parecido; se revisaron los 5 primeros |
| 8 | Crossref | `tizón tardío papa redes neuronales` (solo artículos) | 21 921 | Igual que la anterior; ubica a Lozada-Portilla et al. (2021) |

**Búsqueda fallida.** `potato AND "late blight" AND "early blight" AND PlantVillage` devolvió en OpenAlex el error 429 (demasiadas solicitudes) en todos los intentos.

## 3. Criterios de selección

- **Se incluyen** artículos revisados por pares sobre enfermedades foliares de la papa con visión por computadora, y la referencia original de clasificación con PlantVillage.
- **No cuentan para el mínimo** las tesis, los preprints, los libros ni las presentaciones. Dos quedan en la matriz con esa marca.
- **Resultado:** 11 fuentes revisadas por pares y 2 que no cuentan.

## 4. Límites de esta búsqueda

- No se consultaron Scopus, Web of Science, IEEE Xplore ni SciELO, que requieren el acceso del estudiante o quedaron fuera de esta sesión.
- Las cifras de OpenAlex y Crossref cambian con el tiempo; corresponden a la fecha indicada.
