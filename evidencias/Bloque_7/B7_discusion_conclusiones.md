# B7. Discusión, conclusiones y trabajo futuro

## Discusión

Las tres arquitecturas clasificaron las hojas de prueba casi sin errores, y no se detectaron diferencias de F1 macro entre ellas (p = 0,179). Este resultado coincide con Alkhammash (2026), que tampoco halló diferencias significativas entre tallas de YOLOv8 en hojas de papa. Cuando la tarea es sencilla para todos los modelos, casi no queda margen para que uno supere a otro. Los pocos errores de YOLO11 fueron todos del mismo tipo: hojas con tizón temprano clasificadas como tizón tardío. No haber detectado diferencias, sin embargo, no demuestra que las arquitecturas sean equivalentes.

El desempeño, cercano al máximo, concuerda con el 99,35 % que Mohanty et al. (2016) obtuvieron en PlantVillage y supera el 90 % de Lozada-Portilla et al. (2021), quienes emplearon otra red y otra partición. En cambio, se aleja del 73,5 % logrado por Cairampoma et al. (2026) con imágenes de dron en un valle andino. La distancia se explica mejor por las imágenes que por los modelos: Shabrina et al. (2024) aplicaron la misma red a ambos tipos de fotografía y pasaron de 98,15 % a 73,63 %. Por eso, nuestros valores describen un límite favorable, no el desempeño esperable en una parcela de Puno.

La diferencia clara apareció en la velocidad. YOLOv8 tardó 1,65 ms menos por imagen que YOLO11 (IC 95 %: 1,49 a 1,82) y 1,52 ms menos que YOLO26 (1,34 a 1,70). Una versión más reciente no resultó más rápida en esta tarea. La ventaja es pequeña en términos prácticos, porque todas procesan más de cien imágenes por segundo en GPU.

El estudio tiene tres limitaciones principales. Primero, las imágenes son de laboratorio, con fondo uniforme, y no se comprobó si los modelos se apoyan en ese fondo. Segundo, solo hubo tres semillas por arquitectura, y un entrenamiento de YOLO26 quedó incompleto; se excluyó del análisis principal con una regla definida después de conocer los resultados, aunque la conclusión se mantuvo al incluirlo. Tercero, la latencia se midió en una sola sesión, siempre en el mismo orden y sin usar un teléfono.

## Conclusiones

1. **OE1.** En imágenes de laboratorio, YOLOv8, YOLO11 y YOLO26 distinguen las hojas de papa sanas, con tizón tardío y con tizón temprano casi sin errores, y el experimento no permite señalar a una como mejor clasificadora.
2. **OE2.** YOLOv8 es la arquitectura más rápida y liviana en el equipo evaluado, por lo que es la opción más conveniente de las tres mientras el desempeño siga siendo similar.
3. **OE3.** Las tres arquitecturas superan el nivel mínimo exigido para reconocer el tizón tardío en condiciones controladas, y YOLOv8 alcanza su mejor desempeño en menos épocas.

## Trabajo futuro

1. **Validar con fotografías de campo de Puno**, etiquetadas por un especialista, y comprobar si el fondo influye en la predicción. Responde a la primera limitación.
2. **Repetir el experimento con más semillas y medir la latencia en un teléfono**, alternando el orden de los modelos. Responde a la segunda y la tercera.
