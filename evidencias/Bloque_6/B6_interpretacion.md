# B6. Interpretación de las figuras

## Figura 1. Comparación principal (`B6_fig1.png`)

**Observado.** El F1 macro medio fue 1,000 en YOLOv8, 0,996 en YOLO11 (IC 95 %: 0,991 a 1,000) y 0,999 en YOLO26 (0,997 a 1,000). La latencia media en GPU fue 6,8, 8,4 y 8,3 ms por imagen: los tres valores de YOLOv8 quedan por debajo de todos los demás. La cruz es YOLO26 semilla 2, cuyo entrenamiento se cortó y no entra en la media.

**Inferido.** No se detectan diferencias de desempeño (permutación exacta, p = 0,179), pero con dos o tres semillas eso no demuestra que las arquitecturas sean iguales. La ventaja de velocidad de YOLOv8 sí se distingue del azar entre semillas (p = 0,007). Vale para esta GPU y esta sesión; no se midió en un celular.

## Figura 2. Distribución de los datos (`B6_fig2.png`)

**Observado.** Hay 1000 imágenes de cada tizón y solo 152 de hoja sana; en prueba quedan 23 sanas. Las 323 imágenes de prueba están a 6 bits o más de cualquier imagen de entrenamiento, por encima del límite de 4 bits.

**Inferido.** El desbalance justifica usar el F1 macro, y con 23 hojas sanas un solo error en esa clase baja su recall en más de cuatro puntos porcentuales. No hay indicios de copias casi exactas entre entrenamiento y prueba. Esto no descarta otra fuga: dos fotos de la misma hoja tomadas de forma distinta no se detectan con este método.
