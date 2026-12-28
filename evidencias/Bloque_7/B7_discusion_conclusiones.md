# B7. Discusión, conclusiones y trabajo futuro

## Discusión

Las tres arquitecturas clasificaron las hojas de prueba casi sin errores. No se detectaron diferencias de F1 macro entre ellas (p = 0,179). Este resultado coincide con Alkhammash (2026), quien tampoco halló diferencias significativas al comparar tres tallas de YOLOv8 en hojas de papa. Una explicación posible es que la tarea resulta sencilla para todos los modelos, de modo que casi no queda margen para que uno supere a otro. Esto no demuestra que las arquitecturas sean equivalentes porque el experimento contó con pocas repeticiones.

El desempeño obtenido se acerca al 99,35 % que Mohanty et al. (2016) lograron con PlantVillage. También supera el 90 % de Lozada-Portilla et al. (2021), aunque ellos emplearon otra red con una partición distinta. La situación cambia cuando las imágenes provienen del campo. Cairampoma et al. (2026) alcanzaron 73,5 % con fotografías de dron tomadas en los Andes peruanos. Esa distancia parece deberse más al tipo de imagen que al modelo. Shabrina et al. (2024) lo muestran con claridad, pues una misma red pasó de 98,15 % en laboratorio a 73,63 % en campo. Por eso los valores de este trabajo deben leerse como un límite favorable que difícilmente se repetiría en una parcela de Puno.

La diferencia más clara apareció en la velocidad. YOLOv8 tardó 1,65 ms menos por imagen que YOLO11 (IC 95 %: 1,49 a 1,82). Frente a YOLO26 la ventaja fue de 1,52 ms (IC 95 %: 1,34 a 1,70). Una versión más reciente no resultó más rápida en esta tarea. En la práctica la ventaja es pequeña porque todas procesan más de cien imágenes por segundo en GPU.

El estudio tiene tres limitaciones que conviene reconocer. La primera es que las fotografías son de laboratorio con fondo uniforme. No se comprobó si los modelos se apoyan en ese fondo para decidir. La segunda es el número reducido de semillas, al que se suma un entrenamiento de YOLO26 que quedó incompleto. Se excluyó del análisis principal con una regla definida después de conocer los resultados, aunque la conclusión se mantuvo al incluirlo. La tercera es que la latencia se midió en una sola sesión con el mismo orden de modelos. Tampoco se probó en un teléfono.

## Conclusiones

1. **OE1. Desempeño de clasificación.** Las tres arquitecturas reconocen las hojas de papa sanas o afectadas por alguno de los dos tizones casi sin equivocarse cuando las fotografías se toman en laboratorio. El experimento no ofrece evidencia para señalar a una de ellas como la mejor clasificadora. Esto indica que usar una versión más reciente de YOLO no garantiza una mejora en una tarea que las versiones anteriores ya resuelven bien. La ausencia de diferencias debe tomarse con prudencia porque el número de repeticiones fue pequeño.

2. **OE2. Eficiencia computacional.** YOLOv8 fue la arquitectura más rápida además de la más liviana en el equipo evaluado. Como su desempeño es similar al de las otras dos, resulta la opción más conveniente para continuar el trabajo. Su ventaja en velocidad se distingue del azar, pero es pequeña en términos prácticos. Todavía falta comprobar si se conserva en un teléfono, que sería el paso necesario antes de pensar en una aplicación para el campo.

3. **OE3. Reconocimiento del tizón tardío.** Las tres arquitecturas superan con holgura el nivel mínimo que se fijó para reconocer el tizón tardío en condiciones controladas. YOLOv8 alcanza su mejor desempeño en menos épocas, por lo que necesita un entrenamiento más corto. Estos resultados respaldan el uso de los modelos como punto de partida para una futura herramienta de apoyo. No reemplazan el diagnóstico de un especialista ni permiten asegurar el mismo comportamiento en las parcelas de Puno.

## Trabajo futuro

1. **Evaluar los modelos con fotografías de campo de Puno.** Un especialista tendría que etiquetar las imágenes para contar con una referencia confiable. También conviene comprobar si el fondo influye en la predicción. Esta línea responde a la primera limitación.

2. **Repetir el experimento con más semillas e incluir pruebas en un teléfono.** El orden de los modelos debería alternarse al medir la latencia para descartar que influya en el resultado. Esta línea responde a la segunda limitación junto con la tercera.
