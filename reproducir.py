"""Regenera resultados, tablas y figuras desde datos/crudos/ con un solo comando:  python reproducir.py"""
import json
import subprocess
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent
K28 = RAIZ / 'datos' / 'crudos' / 'kaggle_2026-12-28'
B4 = RAIZ / 'evidencias' / 'Bloque_4' / 'B4_resultados_brutos.csv'


def commit_del_codigo():
    """Último commit que tocó el notebook o sus resultados crudos; sin git conserva el que ya estaba anotado."""
    r = subprocess.run(['git', 'log', '-1', '--format=%H', '--', 'codigo', 'datos/crudos/kaggle_2026-12-28'], cwd=RAIZ,
                       capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip():
        return r.stdout.strip()
    return pd.read_csv(B4)['commit'].iloc[0] if B4.exists() else 'sin commit'


def resultados_brutos():
    d = pd.read_csv(K28 / 'metricas_por_modelo.csv', dtype=str)      # como texto: los valores quedan tal como salieron
    e = json.loads((K28 / 'entorno.json').read_text(encoding='utf-8'))
    d.insert(0, 'fecha_ejecucion', e['fecha'] + ' UTC'); d.insert(1, 'commit', commit_del_codigo())
    d.insert(2, 'entorno', f"Kaggle, {e['gpu']}, Python {e['python']}, PyTorch {e['torch']}, Ultralytics {e['ultralytics']}")
    B4.parent.mkdir(parents=True, exist_ok=True)
    d.to_csv(B4, index=False, encoding='utf-8', lineterminator='\n')


if __name__ == '__main__':
    n = len(list((RAIZ / 'datos' / 'crudos' / 'imagenes').glob('Potato___*/*')))
    if n != 2152:
        sys.exit(f'Se esperaban 2152 imágenes en datos/crudos/imagenes/ y hay {n}. El README explica cómo descargarlas de Kaggle.')
    for s in ('evidencias/Bloque_5/B5_preparar_analizar.py', 'evidencias/Bloque_6/B6_generar_figuras.py'):
        print(f'--- {s}', flush=True)
        subprocess.run([sys.executable, str(RAIZ / s)], check=True, cwd=RAIZ)
    resultados_brutos()
    print('Listo. Resultados en evidencias/Bloque_4, Bloque_5 y Bloque_6')
