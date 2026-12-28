# B3. Ficha de recolección

**Cómo se recolectó (tres líneas)**

1. Imágenes: publicadas por Hughes y Salathé (2015) y copiadas en Kaggle por arjun tejaswi; el archivo descargado tiene fecha 18-11-2026 y de él se usan las tres carpetas de papa (2152 imágenes).
2. Resultados: los generó el estudiante con su notebook en Kaggle (GPU Tesla T4) el 21-12-2026 y el 28-12-2026.
3. Versión: PlantVillage no se registró con número de versión, así que la identifican los hashes; el análisis usa la ejecución del 28-12-2026.

**Integridad**

- `B3_hashes_crudos.txt` contiene el SHA-256 de los 2199 archivos de `datos/crudos/`. Lo regenera el script del bloque 5.
- El MD5 de las 2152 imágenes locales coincide con el que registró Kaggle en `particion.csv`: son las mismas del experimento.
- Los scripts leen `datos/crudos/`, pero nunca escriben allí.

**Contenido de `datos/crudos/`**

| Carpeta | Contenido |
|---|---|
| `imagenes/` | Tizón temprano (1000), tizón tardío (1000) y hoja sana (152) |
| `kaggle_2026-12-21/` | Notebook con las salidas de la primera ejecución |
| `kaggle_2026-12-28/` | Los 46 archivos de `resultados_piloto.zip`, sin cambios |
