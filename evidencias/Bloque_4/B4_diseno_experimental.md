# B4. Diseño experimental

**Pregunta.** ¿Qué diferencias hay entre YOLOv8, YOLO11 y YOLO26 al clasificar hojas de papa sanas, con tizón tardío y con tizón temprano de PlantVillage?

## Hipótesis

- **HE1.** El F1 macro difiere entre las tres arquitecturas.
- **HE2.** La latencia de inferencia difiere entre las tres arquitecturas.
- **HE3.** Las tres arquitecturas alcanzan un recall de tizón tardío de 0,85 o más.

## Variables y condiciones

| Tipo | Variable |
|---|---|
| Independiente | Arquitectura: YOLOv8n-cls, YOLO11n-cls y YOLO26n-cls |
| Dependientes | F1 macro, recall de tizón tardío, latencia en GPU y CPU, parámetros, tamaño, época de convergencia |
| Controladas | Imágenes, partición, tamaño de entrada, hiperparámetros, aumento de datos y equipo |

## Repeticiones

Tres semillas (0, 1 y 2) por arquitectura: nueve entrenamientos. Permiten ver cuánto cambia el resultado por azar sin exceder el tiempo de GPU gratuita. **Son pocas:** solo detectan diferencias grandes. En esta ejecución quedaron ocho entrenamientos completos, porque YOLO26 semilla 2 se cortó.

## Análisis previsto

ANOVA de un factor y Tukey, con comprobación de supuestos. Como hay dos o tres valores por grupo y YOLOv8 no varía en F1, la decisión se apoya en una prueba de permutación exacta, que no exige normalidad ni varianzas iguales.

## Amenazas a la validez

| Tipo | Amenaza | Control o declaración |
|---|---|---|
| Interna | Un entrenamiento incompleto (YOLO26 semilla 2) | Marcado con una regla del protocolo, fuera del análisis principal e incluido en el de sensibilidad. La regla se definió con los resultados ya disponibles |
| Interna | Fuga de datos entre entrenamiento y prueba | Controlada: sin duplicados por MD5 y sin casi duplicadas en prueba |
| Interna | La latencia se midió siempre en el mismo orden (YOLOv8, YOLO11, YOLO26) | Declarada: no se alternó el orden. La ejecución del 21-12 usó el mismo |
| Externa | Imágenes de laboratorio, no de campo | Declarada: los resultados no se extienden a parcelas de Puno |
| De constructo | El modelo podría reconocer el fondo y no la lesión | Declarada: no se midió |
| De constructo | La latencia en GPU no representa un celular | Parcial: también se midió en CPU; falta un teléfono |
| De conclusión | Pocas semillas y F1 cerca del máximo | Se informan intervalos y tamaño del efecto. No detectar diferencias no prueba que sean iguales |
