"""Manifiesto de entrega: lista cada archivo de la carpeta indicada con su tamaño y SHA-256.

ATENCIÓN: es un sustituto escrito para este repositorio. El examen nombra un manifest.py que no estaba entre
los materiales disponibles; si el docente entrega el suyo, reemplaza este archivo y vuelve a ejecutarlo.

  python -I manifest.py evidencias             genera evidencias/MANIFIESTO.csv
  python -I manifest.py evidencias --verificar comprueba que nada cambió desde entonces
"""
import csv
import hashlib
import sys
from pathlib import Path

NOMBRE = 'MANIFIESTO.csv'


def listar(carpeta):
    return [(f.relative_to(carpeta).as_posix(), f.stat().st_size, hashlib.sha256(f.read_bytes()).hexdigest())
            for f in sorted(carpeta.rglob('*')) if f.is_file() and f.name != NOMBRE and '__pycache__' not in f.parts]


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 2 or not Path(sys.argv[1]).is_dir():
        sys.exit('Uso: python -I manifest.py evidencias [--verificar]')
    carpeta = Path(sys.argv[1]); actual = listar(carpeta)
    if '--verificar' in sys.argv:
        with open(carpeta / NOMBRE, encoding='utf-8', newline='') as f:
            previo = [(r['archivo'], int(r['bytes']), r['sha256']) for r in csv.DictReader(f)]
        dif = sorted({x[0] for x in set(previo) ^ set(actual)})
        if dif:
            sys.exit('Manifiesto NO válido. Archivos distintos, nuevos o ausentes:\n  ' + '\n  '.join(dif))
        print(f'Manifiesto válido: {len(actual)} archivos'); return
    with open(carpeta / NOMBRE, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['archivo', 'bytes', 'sha256']); w.writerows(actual)
    print(f'{carpeta / NOMBRE}: {len(actual)} archivos')


if __name__ == '__main__':
    main()
