# Piloto con PlantVillage (clasificación de hojas de papa) – versión 2

Entorno: Tesla T4 (2 hilos de CPU), Ultralytics 8.4.264, PyTorch 2.11.0+cu130, 2026-12-28 20:19. Modelos *nano* de clasificación preentrenados en ImageNet; 30 épocas máx. (paciencia 10), 224 px, lote 64, semillas [0, 1, 2]. Imágenes únicas: 2152 (duplicadas descartadas: 0).

## Interpretación

**Datos.** 2152 imágenes únicas; la clase sana representa 7,1 %. 0 de 323 imágenes de prueba (0,0 %) tienen una imagen casi idéntica en entrenamiento (dHash ≤ 4 bits); revisar `pares_casi_duplicados.png` antes de citarlo en la tesis.

**Entrenamiento.** YOLOv8 alcanzó antes su exactitud máxima de validación (época 2,7 en promedio). YOLOv8: 12,7 épocas, 1,42 min, 1,7 caídas de exactitud por entrenamiento. YOLO11: 22,0 épocas, 2,55 min, 2,7 caídas de exactitud por entrenamiento. YOLO26: 16,0 épocas, 1,65 min, 2,7 caídas de exactitud por entrenamiento. Como la exactitud de validación llega a su máximo muy pronto, la parada temprana se activa tras 10 épocas sin mejora; la época de `best.pt` puede ser posterior a la primera con exactitud máxima porque Ultralytics sobrescribe `best.pt` cuando la iguala.

**Desempeño.** F1 macro: YOLOv8 1,000 ± 0,000; YOLO11 0,996 ± 0,003; YOLO26 0,998 ± 0,002. ANOVA p = 0,229; Kruskal-Wallis p = 0,207. Conclusión: sin diferencias significativas (ANOVA). Sin las imágenes casi duplicadas, el F1 macro medio es YOLOv8 1,000; YOLO11 0,996; YOLO26 0,998.

**Eficiencia.** La más rápida en GPU fue YOLOv8 (6,8 ms). Latencia GPU: diferencias significativas (ANOVA); latencia CPU: sin diferencias significativas (Kruskal-Wallis). YOLOv8: 13,7 ms en CPU, 0,41 GFLOPs. YOLO11: 15,9 ms en CPU, 0,40 GFLOPs. YOLO26: 16,4 ms en CPU, 0,40 GFLOPs.

**Tizón tardío.** Los 9 modelos tienen un límite inferior unilateral del 95 % para el recall de 0,959, 0,980; todos superan el criterio de 0,85.

**Advertencia.** PlantVillage se fotografió en laboratorio (una hoja y fondo uniforme); estos valores no anticipan el desempeño en campo.

## Tablas

**Tabla P1. Imágenes por clase y conjunto (partición estratificada 70/15/15)**

| Clase | Entrenamiento | Validación | Prueba | Total |
|---|---|---|---|---|
| Sana | 106 | 23 | 23 | 152 |
| Tizón tardío | 700 | 150 | 150 | 1000 |
| Tizón temprano | 700 | 150 | 150 | 1000 |
| Total | 1506 | 323 | 323 | 2152 |

**Tabla P2. Imágenes de validación y prueba con una casi duplicada en entrenamiento**

| Conjunto | Clase | Imágenes | Casi duplicadas en entrenamiento | % | Muy parecidas (≤ 2 bits) | Distancia mediana |
|---|---|---|---|---|---|---|
| Validación | Sana | 23 | 0 | 0,0 | 0 | 10 |
| Validación | Tizón tardío | 150 | 0 | 0,0 | 0 | 11 |
| Validación | Tizón temprano | 150 | 1 | 0,7 | 0 | 12 |
| Validación | Total | 323 | 1 | 0,3 | 0 | 11 |
| Prueba | Sana | 23 | 0 | 0,0 | 0 | 11 |
| Prueba | Tizón tardío | 150 | 0 | 0,0 | 0 | 11 |
| Prueba | Tizón temprano | 150 | 0 | 0,0 | 0 | 12 |
| Prueba | Total | 323 | 0 | 0,0 | 0 | 12 |

*Nota.* Casi duplicada = distancia de Hamming del dHash ≤ 4 bits de 64.

**Tabla P3. Indicadores de entrenamiento por arquitectura**

| Indicador | YOLOv8 | YOLO11 | YOLO26 |
|---|---|---|---|
| Épocas ejecutadas | 12,7 ± 0,6 | 22,0 ± 2,6 | 16,0 ± 3,6 |
| Primera época con exactitud máx. | 2,7 ± 0,6 | 12,0 ± 2,6 | 8,0 ± 2,6 |
| Época de best.pt | 12,7 ± 0,6 | 21,7 ± 2,9 | 15,7 ± 3,8 |
| Época con exactitud ≥ 0,99 | 2,3 ± 0,6 | 4,0 ± 4,4 | 1,3 ± 0,6 |
| Exactitud de validación máx. | 1,000 ± 0,000 | 1,000 ± 0,000 | 1,000 ± 0,000 |
| Pérdida de validación mín. | 0,0021 ± 0,0000 | 0,0017 ± 0,0017 | 0,0007 ± 0,0004 |
| Brecha val − train | -0,0237 ± 0,0076 | -0,0192 ± 0,0007 | -0,0232 ± 0,0091 |
| Caídas de exactitud > 0,01 | 1,7 ± 0,6 | 2,7 ± 1,5 | 2,7 ± 1,2 |
| Tiempo de entrenamiento (min) | 1,42 ± 0,08 | 2,55 ± 0,35 | 1,65 ± 0,39 |
| Segundos por época | 6,7 ± 0,2 | 7,0 ± 0,2 | 6,2 ± 0,1 |

*Nota.* Media ± desviación estándar de las semillas.

**Tabla P4. Desempeño en el conjunto de prueba**

| Arquitectura | Exactitud | Exactitud balanceada | F1 macro [IC 95 %] | Recall sana | Recall tizón tardío | Recall tizón temprano | Recall tardío ≥ 0,85 |
|---|---|---|---|---|---|---|---|
| YOLOv8 | 1,000 ± 0,000 | 1,000 ± 0,000 | 1,000 ± 0,000 [1,000; 1,000] | 1,000 ± 0,000 | 1,000 ± 0,000 | 1,000 ± 0,000 | Sí |
| YOLO11 | 0,995 ± 0,005 | 0,996 ± 0,003 | 0,996 ± 0,003 [0,991; 1,000] | 1,000 ± 0,000 | 1,000 ± 0,000 | 0,989 ± 0,010 | Sí |
| YOLO26 | 0,997 ± 0,003 | 0,998 ± 0,002 | 0,998 ± 0,002 [0,995; 1,000] | 1,000 ± 0,000 | 0,996 ± 0,008 | 0,998 ± 0,004 | Sí |

*Nota.* Media ± desviación estándar de las semillas; IC 95 % por bootstrap de imágenes.

**Tabla P5. Precisión, recall y F1 por clase**

| Arquitectura | Clase | Precisión | Recall | F1 |
|---|---|---|---|---|
| YOLOv8 | Sana | 1,000 ± 0,000 | 1,000 ± 0,000 | 1,000 ± 0,000 |
| YOLOv8 | Tizón tardío | 1,000 ± 0,000 | 1,000 ± 0,000 | 1,000 ± 0,000 |
| YOLOv8 | Tizón temprano | 1,000 ± 0,000 | 1,000 ± 0,000 | 1,000 ± 0,000 |
| YOLO11 | Sana | 1,000 ± 0,000 | 1,000 ± 0,000 | 1,000 ± 0,000 |
| YOLO11 | Tizón tardío | 0,989 ± 0,010 | 1,000 ± 0,000 | 0,994 ± 0,005 |
| YOLO11 | Tizón temprano | 1,000 ± 0,000 | 0,989 ± 0,010 | 0,994 ± 0,005 |
| YOLO26 | Sana | 1,000 ± 0,000 | 1,000 ± 0,000 | 1,000 ± 0,000 |
| YOLO26 | Tizón tardío | 0,998 ± 0,004 | 0,996 ± 0,008 | 0,997 ± 0,003 |
| YOLO26 | Tizón temprano | 0,996 ± 0,008 | 0,998 ± 0,004 | 0,997 ± 0,003 |

**Tabla P6. Desempeño sin imágenes casi duplicadas, errores y calibración**

| Arquitectura | Exactitud (prueba completa) | Exactitud (sin casi duplicados) | F1 macro (prueba completa) | F1 macro (sin casi duplicados) | Errores por modelo | ECE |
|---|---|---|---|---|---|---|
| YOLOv8 | 1,000 ± 0,000 | 1,000 ± 0,000 | 1,000 ± 0,000 | 1,000 ± 0,000 | 0,0 ± 0,0 | 0,0028 ± 0,0015 |
| YOLO11 | 0,995 ± 0,005 | 0,995 ± 0,005 | 0,996 ± 0,003 | 0,996 ± 0,003 | 1,7 ± 1,5 | 0,0044 ± 0,0030 |
| YOLO26 | 0,997 ± 0,003 | 0,997 ± 0,003 | 0,998 ± 0,002 | 0,998 ± 0,002 | 1,0 ± 1,0 | 0,0033 ± 0,0017 |

**Tabla P7. Eficiencia computacional**

| Arquitectura | Latencia GPU (ms/imagen) | FPS GPU | Latencia CPU (ms/imagen) | FPS CPU | Imágenes/s (lote 32, GPU) | GFLOPs | Parámetros (M) | Tamaño (MiB) | Tamaño (MB) |
|---|---|---|---|---|---|---|---|---|---|
| YOLOv8 | 6,8 ± 0,0 | 147,4 ± 0,7 | 13,7 ± 0,2 | 73,2 ± 1,0 | 346 ± 2 | 0,41 | 1,44 | 2,8 | 3,0 |
| YOLO11 | 8,4 ± 0,1 | 118,5 ± 1,3 | 15,9 ± 1,1 | 63,1 ± 4,3 | 326 ± 28 | 0,40 | 1,53 | 3,0 | 3,2 |
| YOLO26 | 8,3 ± 0,0 | 120,2 ± 0,4 | 16,4 ± 0,1 | 60,9 ± 0,4 | 337 ± 10 | 0,40 | 1,53 | 7,0 | 7,3 |

*Nota.* Latencia = mediana por imagen individual, con pre y posprocesamiento. MiB = 2²⁰ bytes; MB = 10⁶ bytes.

**Tabla P8. ANOVA de un factor sobre el F1 macro**

| Fuente | SC | gl | CM | F | p | η² |
|---|---|---|---|---|---|---|
| Arquitectura | 0,000021 | 2 | 0,000010 | 1,90 | 0,229 | 0,388 |
| Error | 0,000033 | 6 | 0,000005 |  |  |  |
| Total | 0,000054 | 8 |  |  |  |  |

**Tabla P9. Tukey HSD del F1 macro**

| Comparación | Diferencia de medias | p ajustado | IC 95 % | Decisión |
|---|---|---|---|---|
| YOLO26 − YOLO11 | 0,0015 | 0,731 | [-0,0044; 0,0074] | No significativa |
| YOLOv8 − YOLO11 | 0,0037 | 0,209 | [-0,0022; 0,0096] | No significativa |
| YOLOv8 − YOLO26 | 0,0022 | 0,515 | [-0,0036; 0,0081] | No significativa |

**Tabla P10. ANOVA de un factor sobre la latencia en GPU**

| Fuente | SC | gl | CM | F | p | η² |
|---|---|---|---|---|---|---|
| Arquitectura | 5,109419 | 2 | 2,554710 | 762,36 | < 0,001 | 0,996 |
| Error | 0,020106 | 6 | 0,003351 |  |  |  |
| Total | 5,129526 | 8 |  |  |  |  |

**Tabla P11. Tukey HSD de la latencia en GPU**

| Comparación | Diferencia de medias | p ajustado | IC 95 % | Decisión |
|---|---|---|---|---|
| YOLO26 − YOLO11 | -0,1179 | 0,103 | [-0,2630; 0,0271] | No significativa |
| YOLOv8 − YOLO11 | -1,6540 | < 0,001 | [-1,7991; -1,5090] | Significativa |
| YOLOv8 − YOLO26 | -1,5361 | < 0,001 | [-1,6811; -1,3911] | Significativa |

**Tabla P12. ANOVA de un factor sobre la latencia en CPU**

| Fuente | SC | gl | CM | F | p | η² |
|---|---|---|---|---|---|---|
| Arquitectura | 13,033635 | 2 | 6,516818 | 14,99 | 0,005 | 0,833 |
| Error | 2,608452 | 6 | 0,434742 |  |  |  |
| Total | 15,642087 | 8 |  |  |  |  |

**Tabla P13. Tukey HSD de la latencia en CPU**

| Comparación | Diferencia de medias | p ajustado | IC 95 % | Decisión |
|---|---|---|---|---|
| YOLO26 − YOLO11 | 0,5190 | 0,624 | [-1,1329; 2,1708] | No significativa |
| YOLOv8 − YOLO11 | -2,2535 | 0,014 | [-3,9053; -0,6016] | Significativa |
| YOLOv8 − YOLO26 | -2,7724 | 0,005 | [-4,4242; -1,1206] | Significativa |

**Tabla P14. Resumen de pruebas estadísticas y supuestos**

| Variable | F | p ANOVA | η² | ω² | p Shapiro (residuos) | p Levene | H Kruskal-Wallis | p Kruskal-Wallis | Conclusión |
|---|---|---|---|---|---|---|---|---|---|
| F1 macro | 1,90 | 0,229 | 0,388 | 0,167 | 0,418 | 0,100 | 3,15 | 0,207 | Sin diferencias significativas (ANOVA) |
| Exactitud | 1,90 | 0,229 | 0,388 | 0,167 | 0,418 | 0,100 | 3,15 | 0,207 | Sin diferencias significativas (ANOVA) |
| Latencia GPU (ms) | 762,36 | < 0,001 | 0,996 | 0,994 | 0,564 | 0,075 | 6,49 | 0,039 | Diferencias significativas (ANOVA) |
| Latencia CPU (ms) | 14,99 | 0,005 | 0,833 | 0,757 | 0,151 | 0,030 | 5,60 | 0,061 | Sin diferencias significativas (Kruskal-Wallis) |
| Primera época con exactitud máx. | 13,77 | 0,006 | 0,821 | 0,739 | 0,992 | 0,095 | 6,94 | 0,031 | Diferencias significativas (ANOVA) |
| Tiempo de entrenamiento (min) | 11,37 | 0,009 | 0,791 | 0,697 | 0,232 | 0,090 | 5,60 | 0,061 | Diferencias significativas (ANOVA) |

*Nota.* Si Shapiro-Wilk o Levene dan p < 0,05, la conclusión se toma de Kruskal-Wallis.

**Tabla P15. Recall del tizón tardío con intervalo exacto de Clopper-Pearson**

| Arquitectura | Semilla | Aciertos | Recall | IC 95 % bilateral | Límite inferior 95 % unilateral | p (H1: recall > 0,85) | Cumple |
|---|---|---|---|---|---|---|---|
| YOLOv8 | 0 | 150/150 | 1,000 | [0,976; 1,000] | 0,980 | < 0,001 | Sí |
| YOLOv8 | 1 | 150/150 | 1,000 | [0,976; 1,000] | 0,980 | < 0,001 | Sí |
| YOLOv8 | 2 | 150/150 | 1,000 | [0,976; 1,000] | 0,980 | < 0,001 | Sí |
| YOLO11 | 0 | 150/150 | 1,000 | [0,976; 1,000] | 0,980 | < 0,001 | Sí |
| YOLO11 | 1 | 150/150 | 1,000 | [0,976; 1,000] | 0,980 | < 0,001 | Sí |
| YOLO11 | 2 | 150/150 | 1,000 | [0,976; 1,000] | 0,980 | < 0,001 | Sí |
| YOLO26 | 0 | 150/150 | 1,000 | [0,976; 1,000] | 0,980 | < 0,001 | Sí |
| YOLO26 | 1 | 150/150 | 1,000 | [0,976; 1,000] | 0,980 | < 0,001 | Sí |
| YOLO26 | 2 | 148/150 | 0,987 | [0,953; 0,998] | 0,959 | < 0,001 | Sí |

**Tabla P16. Prueba de McNemar exacta entre arquitecturas (misma semilla)**

| Comparación | Semilla | Solo acierta el primero | Solo acierta el segundo | Acuerdo | p (McNemar exacta) | Decisión |
|---|---|---|---|---|---|---|
| YOLOv8 vs YOLO11 | 0 | 0 | 0 | 1,000 | 1,000 | No significativa |
| YOLOv8 vs YOLO11 | 1 | 2 | 0 | 0,994 | 0,500 | No significativa |
| YOLOv8 vs YOLO11 | 2 | 3 | 0 | 0,991 | 0,250 | No significativa |
| YOLOv8 vs YOLO26 | 0 | 0 | 0 | 1,000 | 1,000 | No significativa |
| YOLOv8 vs YOLO26 | 1 | 1 | 0 | 0,997 | 1,000 | No significativa |
| YOLOv8 vs YOLO26 | 2 | 2 | 0 | 0,994 | 0,500 | No significativa |
| YOLO11 vs YOLO26 | 0 | 0 | 0 | 1,000 | 1,000 | No significativa |
| YOLO11 vs YOLO26 | 1 | 0 | 1 | 0,997 | 1,000 | No significativa |
| YOLO11 vs YOLO26 | 2 | 2 | 3 | 0,985 | 1,000 | No significativa |

**Tabla P17. Resultados por modelo y semilla (para el Anexo B)**

| Arquitectura | Semilla | Exactitud | F1 macro | Errores | Recall t. tardío | Épocas | Época exact. máx. | Época best.pt | Minutos | Latencia GPU (ms) | Latencia CPU (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| YOLOv8 | 0 | 1,0000 | 1,0000 | 0 | 1,0000 | 13 | 3 | 13 | 1,43 | 6,79 | 13,82 |
| YOLOv8 | 1 | 1,0000 | 1,0000 | 0 | 1,0000 | 12 | 2 | 12 | 1,34 | 6,75 | 13,44 |
| YOLOv8 | 2 | 1,0000 | 1,0000 | 0 | 1,0000 | 13 | 3 | 13 | 1,50 | 6,82 | 13,70 |
| YOLO11 | 0 | 1,0000 | 1,0000 | 0 | 1,0000 | 25 | 15 | 25 | 2,95 | 8,34 | 14,97 |
| YOLO11 | 1 | 0,9938 | 0,9956 | 2 | 1,0000 | 20 | 10 | 20 | 2,33 | 8,51 | 17,15 |
| YOLO11 | 2 | 0,9907 | 0,9933 | 3 | 1,0000 | 21 | 11 | 20 | 2,38 | 8,47 | 15,60 |
| YOLO26 | 0 | 1,0000 | 1,0000 | 0 | 1,0000 | 20 | 10 | 20 | 2,09 | 8,30 | 16,33 |
| YOLO26 | 1 | 0,9969 | 0,9978 | 1 | 1,0000 | 15 | 5 | 14 | 1,53 | 8,31 | 16,54 |
| YOLO26 | 2 | 0,9938 | 0,9956 | 2 | 0,9867 | 13 | 9 | 13 | 1,34 | 8,35 | 16,41 |

## Figuras

- `figuras/auditoria_datos.png`
- `figuras/comparacion_arquitecturas.png`
- `figuras/confianza_predicciones.png`
- `figuras/curvas_entrenamiento.png`
- `figuras/curvas_media_semillas.png`
- `figuras/curvas_por_arquitectura.png`
- `figuras/ejemplos_predicciones.png`
- `figuras/imagenes_mal_clasificadas.png`
- `figuras/matrices_confusion_por_arquitectura.png`
- `figuras/matrices_confusion_todas.png`
- `figuras/matriz_confusion.png`
- `figuras/muestra_imagenes.png`
- `figuras/pares_casi_duplicados.png`
- `figuras/tasa_aprendizaje_y_tiempo.png`
- Cada carpeta de `runs/` trae además las gráficas de Ultralytics (`results.png`, matrices de confusión).
