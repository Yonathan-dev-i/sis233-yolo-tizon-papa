# B2. Ficha FAIR del dataset

Metadatos mínimos según Wilkinson et al. (2016), https://doi.org/10.1038/sdata.2016.18

| Elemento | Imágenes (terceros) | Resultados y datos procesados (propios) |
|---|---|---|
| **Título** | Plant Village, clases de papa | Predicciones y métricas de YOLOv8, YOLO11 y YOLO26 en hojas de papa |
| **Identificador** | https://www.kaggle.com/datasets/arjuntejaswi/plant-village. No tiene DOI propio | https://github.com/Yonathan-dev-i/sis233-yolo-tizon-papa. **Pendiente:** DOI, por ejemplo en Zenodo |
| **Licencia** | **"Unknown" (desconocida)** en Kaggle, consultada el 28-12-2026 | Código: MIT. **Pendiente:** elegir la licencia de los datos |
| **Formato abierto** | JPG | CSV en UTF-8, PNG, ipynb |
| **Procedencia** | Imágenes de Hughes y Salathé (2015), arXiv:1511.08060; copia publicada en Kaggle por arjun tejaswi | Notebook ejecutado en Kaggle el 28-12-2026 y scripts de los bloques 5 y 6 |
| **Versión** | Kaggle no se registró con número de versión; la copia se identifica por el SHA-256 de cada archivo (`B3_hashes_crudos.txt`) | Ejecución del 28-12-2026 |
| **Tamaño** | 2152 imágenes de 256 x 256 px | 2907 predicciones y 9 modelos |

## Cumplimiento

| Principio | Estado | Motivo |
|---|---|---|
| Localizable | Parcial | Hay URL, pero no un DOI |
| Accesible | Parcial | Las imágenes se descargan de Kaggle; los resultados y el código están en GitHub |
| Interoperable | Sí | Formatos abiertos y diccionario de datos |
| Reutilizable | **Parcial** | La licencia de las imágenes es desconocida |

**Consecuencia práctica.** Mientras la licencia no se aclare, el repositorio público no incluye la carpeta de imágenes, sino sus hashes y el enlace a Kaggle. Algunas figuras del experimento sí muestran unas pocas imágenes a modo de ejemplo. La sección 3.9 del borrador de tesis dice que se respetó "la licencia indicada en su fuente"; debe corregirse, porque la fuente no indica ninguna.
