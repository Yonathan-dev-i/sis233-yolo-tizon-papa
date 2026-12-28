# Comparación de YOLOv8, YOLO11 y YOLO26 para clasificar el tizón de la papa

Repositorio del examen final integrador de SIS233, Trabajo de Investigación (UNA Puno, 2026-II).
Autor: Yonathan Muriel Mayta.

## Objetivo

Comparar el desempeño y la eficiencia de tres arquitecturas YOLO al clasificar hojas de papa sanas, con tizón tardío y con tizón temprano del conjunto PlantVillage, como base para una futura aplicación en Puno.

## Resultado en una línea

Las tres clasifican casi sin errores y no se detectan diferencias de F1 macro (p = 0,179); YOLOv8 es la más rápida en GPU (6,8 ms por imagen, frente a 8,4 y 8,3).

## Cómo regenerar resultados y figuras

Requiere Python 3.12. No necesita GPU.

**1. Clone el repositorio.**

```powershell
git clone https://github.com/Yonathan-dev-i/sis233-yolo-tizon-papa.git
cd sis233-yolo-tizon-papa
```

**2. Agregue las imágenes.** No se publican aquí porque Kaggle muestra su licencia como desconocida. Descargue [Plant Village](https://www.kaggle.com/datasets/arjuntejaswi/plant-village) y copie estas tres carpetas dentro de `datos/crudos/imagenes/`:

- `Potato___Early_blight` (1000 imágenes)
- `Potato___Late_blight` (1000 imágenes)
- `Potato___healthy` (152 imágenes)

El análisis comprueba que cada imagen sea la misma del experimento, y `evidencias/Bloque_3/B3_hashes_crudos.txt` tiene el SHA-256 de todas.

**3. Instale y ejecute.**

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python reproducir.py
```

El último comando lee `datos/crudos/` y vuelve a crear los datos procesados, las tablas de los bloques 4 y 5, las figuras del bloque 6 y los hashes del bloque 3.

## Cómo repetir el entrenamiento

Abra `codigo/entrenamiento_yolo_kaggle.ipynb` en Kaggle, agregue el dataset [Plant Village](https://www.kaggle.com/datasets/arjuntejaswi/plant-village), active una GPU T4 y ejecute todas las celdas. Las dependencias están en `codigo/requirements_entrenamiento.txt`.

## Estructura

| Carpeta o archivo | Contenido |
|---|---|
| `datos/crudos/` | Resultados de Kaggle, sin modificar. Las imágenes se agregan en el paso 2 |
| `datos/procesados/` | Datos generados por los scripts |
| `codigo/` | Notebook de entrenamiento y sus dependencias |
| `evidencias/Bloque_1` a `Bloque_9` | Archivos que pide el examen |
| `reproducir.py` | Regenera resultados y figuras |
| `manifest.py` | Genera y verifica el manifiesto de entrega |

## Manifiesto

```powershell
python -I manifest.py evidencias
python -I manifest.py evidencias --verificar
```

`manifest.py` es un sustituto: el del docente no estaba entre los materiales disponibles.

## Pendientes declarados

- Repetir el entrenamiento de YOLO26 con la semilla 2, que quedó incompleto.
- Aclarar la licencia de las imágenes: Kaggle la muestra como desconocida.
- Las ecuaciones de la búsqueda original (semanas 3 y 4) no se recuperaron; la bitácora incluye una búsqueda nueva y repetible.
- Completar los campos marcados con `[COMPLETAR]`.

## Licencia

Código y textos: MIT (ver `LICENSE`). Las imágenes son de terceros y no están cubiertas por esa licencia.
