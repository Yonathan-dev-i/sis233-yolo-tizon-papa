# B9. Sustentación de cinco minutos

| Tiempo | Parte | Qué decir | Apoyo |
|---|---|---|---|
| 0:00–0:50 | **Problema** | El tizón tardío y el temprano dañan la papa en Puno y suelen diagnosticarse tarde. Un clasificador de imágenes puede ayudar, pero no encontré ningún estudio que compare YOLOv8, YOLO11 y YOLO26 en papa con el mismo protocolo | `B1_estado_del_arte.md` |
| 0:50–1:50 | **Método** | 2152 imágenes de PlantVillage, tres clases y partición 70/15/15. Tres arquitecturas con tres semillas y lo demás igual. Medí F1 macro, latencia y recall de tizón tardío | `B4_diseno_experimental.md`, `B6_fig2.png` |
| 1:50–3:10 | **Resultado principal** | Las tres clasifican casi sin errores: F1 macro de 1,000, 0,996 (IC 95 %: 0,991 a 1,000) y 0,999 (0,997 a 1,000), sin diferencias detectables (p = 0,179). YOLOv8 es más rápida: 1,65 ms menos que YOLO11 (1,49 a 1,82) | `B6_fig1.png` |
| 3:10–4:10 | **Limitación principal** | Son imágenes de laboratorio. En campo el desempeño baja: con un mismo modelo, de 98 % a 74 % en Shabrina et al. (2024). Además, un entrenamiento de YOLO26 quedó incompleto; lo declaré y la conclusión no cambia al incluirlo | `B5_sensibilidad.csv` |
| 4:10–5:00 | **Siguiente paso** | Fotografiar parcelas de Puno, con etiquetas de un especialista, y medir la latencia en un teléfono | `B7_discusion_conclusiones.md` |

## Tres preguntas difíciles

**1. Un F1 de 1,000 es sospechoso. ¿No hay fuga de datos o sobreajuste?**
Lo revisé: no hay archivos repetidos y ninguna imagen de prueba es casi igual a una de entrenamiento. Lo que explica un valor tan alto es que PlantVillage es un conjunto sencillo, con fondo uniforme. No puedo descartar que haya fotos distintas de la misma hoja en ambos conjuntos ni que el modelo use el fondo, y por eso no extiendo el resultado al campo.

**2. Si no hay diferencias significativas, ¿puede decir que los tres modelos son equivalentes?**
No. Con dos o tres semillas la prueba solo detecta diferencias grandes, y no hice una prueba de equivalencia. Lo que sí muestran los datos es que la diferencia estimada entre YOLOv8 y YOLO11 es de 0,004, con un intervalo de −0,002 a 0,010.

**3. ¿Por qué excluyó un entrenamiento de YOLO26? ¿No eligió lo que le convenía?**
Corrió 13 épocas cuando el protocolo exigía 19, y su archivo pesa cinco veces más que los otros, señal de que no terminó. La regla usa esos dos datos y no las métricas, pero la definí después de conocer los resultados, y lo declaro. Repetí el análisis con los nueve modelos: la conclusión es la misma.
