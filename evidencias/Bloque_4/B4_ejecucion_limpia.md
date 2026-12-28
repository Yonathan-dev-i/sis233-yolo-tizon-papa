# B4. Ejecución en entorno limpio

**Fecha:** 28-12-2026. **Equipo:** Windows 10, Python 3.12.3, sin GPU.

## 1. Análisis completo en un clon nuevo

La prueba se hizo con el repositorio local, que incluía las imágenes. En la versión pública hay que agregarlas antes de ejecutar (README, paso 2).

```powershell
git clone <repositorio> clon
cd clon
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python reproducir.py
```

| Aspecto | Resultado |
|---|---|
| Entorno | Nuevo y vacío; versiones fijadas en `requirements.txt` |
| Semillas | Fijadas en los scripts; partición con semilla 42 |
| Ejecución | Terminó sin errores en 3 min 13 s, con otras descargas en curso |
| Comparación | Las 11 salidas (hashes, tablas, datos procesados y figuras) resultaron **idénticas byte a byte** a las del repositorio |

## 2. Notebook de entrenamiento

El notebook incluye un modo de demostración que usa imágenes sintéticas. Sirve para comprobar que el código funciona; **sus métricas no son resultados** y no se entregan.

| Aspecto | Resultado |
|---|---|
| Configuración | 3 arquitecturas, 2 semillas, 1 época, en CPU |
| Entorno | Limpio, según `codigo/requirements_entrenamiento.txt`: Ultralytics 8.4.264 (la misma versión que en Kaggle) y PyTorch 2.11.0 para CPU |
| Ejecución | Las 15 celdas de código terminaron sin errores en 147 s; se entrenaron los seis modelos y se exportaron las tablas |

**No se repitió el entrenamiento real en este equipo**, porque requiere GPU. La evidencia de su ejecución son los archivos de Kaggle del 21-12 y del 28-12-2026 en `datos/crudos/`.

## 3. Qué falló y cómo se resolvió

| Problema | Solución |
|---|---|
| `pip` 24.0 del entorno nuevo no validó los certificados: `CERTIFICATE_VERIFY_FAILED` | Se instaló con un `pip` más reciente (25.2) y la opción `--python`. En otro equipo puede no ocurrir |
| Primer intento del notebook: `No module named 'matplotlib'`. Se había instalado a mano y Ultralytics 8.4.264 no lo trae | Se instaló desde `codigo/requirements_entrenamiento.txt`, que sí lo incluye, y se repitió completo |
| Cortes de red durante la instalación | `pip` reintentó y completó la instalación |
| YOLO26 semilla 2 quedó incompleto en Kaggle: 13 épocas de 19 | **Sin resolver.** Se marcó y se excluyó del análisis principal. Hay que borrar `runs/YOLO26_s2` en Kaggle y volver a ejecutar |

## 4. Límites de la trazabilidad

- El repositorio se creó después de la ejecución en Kaggle. El commit de `B4_resultados_brutos.csv` identifica la versión que **guarda** el notebook y sus resultados, no la que existía al ejecutarlos.
- El ZIP del 28-12 no incluye el notebook ejecutado. Se conserva el del 21-12, y no se pudo confirmar que el código sea el mismo.
