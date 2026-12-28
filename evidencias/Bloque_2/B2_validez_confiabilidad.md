# B2. Validez, confiabilidad y control experimental

El trabajo evalúa un artefacto: un notebook que entrena y mide tres clasificadores. El instrumento de medición es ese notebook y su conjunto de prueba.

## Qué mide

| Constructo | Indicador | Cómo se obtiene |
|---|---|---|
| Desempeño de clasificación | F1 macro, exactitud, recall por clase | 323 imágenes de prueba que no se usaron para entrenar ni para elegir el modelo |
| Eficiencia | Latencia en GPU y CPU, parámetros, tamaño | Mediana de 100 imágenes en GPU y 50 en CPU, de una en una, tras 5 de calentamiento |
| Cumplimiento del criterio | Recall de tizón tardío de 0,85 o más | 150 imágenes de tizón tardío, con intervalo exacto de Clopper-Pearson |

## Evidencia de validez

- **De contenido.** Se cubren las tres clases de papa de PlantVillage. El F1 macro da el mismo peso a cada clase, porque las hojas sanas son solo 152 de 2152.
- **Independencia de la prueba.** No hay archivos repetidos (MD5) y ninguna imagen de prueba tiene una casi gemela en entrenamiento (dHash, 4 bits o menos). En validación hay una. Evidencia: `B5_bitacora.csv`, pasos 3 y 5.
- **Cálculo correcto.** El F1 macro recalculado coincide con el exportado por el notebook (`B5_bitacora.csv`, paso 7). El notebook no exportó todas las predicciones, solo los errores; las demás se reconstruyen como aciertos a partir de `particion.csv` y `errores_prueba.csv`.

## Evidencia de confiabilidad

- **Repetición del experimento.** Se ejecutó el 21-12 y el 28-12-2026, con versiones distintas de Ultralytics (8.4.251 y 8.4.264). Ocho de los nueve modelos dieron el mismo F1 macro a cuatro decimales.
- **La excepción.** YOLO26 semilla 2 pasó de 1,0000 a 0,9956 porque su segundo entrenamiento quedó incompleto: 13 épocas de 19 y un archivo de 14,9 MiB en vez de 3,0.
- **Latencia.** Varía más entre sesiones, pero conserva el orden: YOLOv8 dio 6,67 y 6,78 ms; YOLO11, 8,08 y 8,44 ms; YOLO26, 8,07 y 8,32 ms (medias de tres semillas).

## Qué controla el protocolo

| Se mantiene igual | Valor |
|---|---|
| Imágenes y partición | 70/15/15 estratificada, semilla 42 |
| Preprocesamiento | 224 x 224 px y el aumento de datos por defecto de Ultralytics |
| Entrenamiento | Pesos de ImageNet, máximo 30 épocas, paciencia 10, lote de 64, modo determinista |
| Equipo | Kaggle, GPU Tesla T4 |
| Lo único que cambia | Arquitectura (3) y semilla (0, 1 y 2) |

## Qué falta

1. **Repetir YOLO26 semilla 2** hasta completar su entrenamiento.
2. **Revisión de etiquetas por un fitopatólogo.** Se aceptan las de PlantVillage sin comprobarlas.
3. **Validez externa.** No hay prueba con fotografías de campo de Puno.
4. **Sesgo de fondo.** No se midió si los modelos se apoyan en el fondo uniforme de las imágenes.
