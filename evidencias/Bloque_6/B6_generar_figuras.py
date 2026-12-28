"""Bloque 6. Genera B6_fig1.png y B6_fig2.png a partir de datos/procesados/ y B5_resultados.csv.

Uso, desde la raíz del repositorio y después del script del bloque 5:
  python evidencias/Bloque_6/B6_generar_figuras.py
"""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

RAIZ = Path(__file__).resolve().parents[2]
PROC, EV5, EV6 = RAIZ / 'datos' / 'procesados', RAIZ / 'evidencias' / 'Bloque_5', RAIZ / 'evidencias' / 'Bloque_6'
ARQ = ['YOLOv8', 'YOLO11', 'YOLO26']
COLOR = {'YOLOv8': '#257de0', 'YOLO11': '#f47230', 'YOLO26': '#00b894'}
TINTA, TINTA2, REJILLA = '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.edgecolor': '#b5b5b5', 'axes.labelcolor': TINTA,
                     'xtick.color': TINTA2, 'ytick.color': TINTA2, 'text.color': TINTA, 'axes.spines.top': False, 'axes.spines.right': False})


def coma(x, d):
    return f'{x:.{d}f}'.replace('.', ',')


def pie(fig, texto):
    fig.text(0.012, 0.012, texto, fontsize=7.5, color=TINTA2, va='bottom')


def figura1():
    r, m = pd.read_csv(EV5 / 'B5_resultados.csv'), pd.read_csv(PROC / 'metricas_modelo.csv')
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 5.4))
    for ax, medida, var, dec, titulo, eje in (
            (axs[0], 'F1 macro', 'F1_macro', 3, 'a) Desempeño: los intervalos se superponen', 'F1 macro en prueba (0 a 1, sin unidad)'),
            (axs[1], 'Latencia GPU (ms/imagen)', 'latencia_ms', 1, 'b) Velocidad: YOLOv8 es la más rápida', 'Latencia en GPU Tesla T4 (ms por imagen)')):
        ax.grid(axis='y', color=REJILLA, lw=.8); ax.set_axisbelow(True)
        for i, a in enumerate(ARQ):
            f = r[(r.medida == medida) & r.contraste.str.startswith(f'{a} (media')].iloc[0]
            ax.errorbar(i, f.estimacion, yerr=[[f.estimacion - f.ic95_inf], [f.ic95_sup - f.estimacion]], fmt='o', ms=10, lw=2, capsize=6,
                        color=COLOR[a], mec='white', mew=1.5, zorder=3)
            ax.annotate(coma(f.estimacion, dec), (i, f.estimacion), xytext=(-13, 0), textcoords='offset points', ha='right', va='center',
                        fontsize=10.5, fontweight='bold')
            for k, s in enumerate(m[m.arquitectura == a].sort_values('semilla').itertuples()):
                malo = s.marca_modelo_incompleto
                ax.plot(i + .17 + .08 * k, getattr(s, var), 'X' if malo else 'o', ms=7, mfc='white' if malo else COLOR[a],
                        mec=TINTA if malo else 'white', mew=1.2, zorder=4)
        ax.set_xticks(range(3), ARQ, fontsize=11, color=TINTA); ax.set_xlim(-.5, 2.6)
        ax.set_title(titulo, loc='left', fontsize=11, fontweight='bold'); ax.set_ylabel(eje); ax.set_xlabel('Arquitectura (talla nano, clasificación)')
        ax.yaxis.set_major_formatter(lambda v, _, d=dec: coma(v, d))
    axs[0].set_ylim(.9885, 1.0015); axs[1].set_ylim(6, 9)
    fig.legend(handles=[Line2D([], [], marker='o', color=TINTA2, ms=9, lw=2, mec='white', label='Media e IC 95 %'),
                        Line2D([], [], marker='o', color=TINTA2, ms=6, lw=0, mec='white', label='Cada semilla'),
                        Line2D([], [], marker='X', color=TINTA, mfc='white', ms=7, lw=0, label='YOLO26 semilla 2: entrenamiento incompleto, fuera de la media')],
               loc='upper left', bbox_to_anchor=(.008, .94), ncol=3, frameon=False, fontsize=9)
    fig.suptitle('Las tres arquitecturas clasifican casi igual, pero YOLOv8 tarda menos', x=.012, y=.985, ha='left', fontsize=13.5, fontweight='bold')
    pie(fig, 'IC 95 %: a) bootstrap de las 323 imágenes de prueba; b) t de Student entre semillas (n = 3, 3 y 2). Los ejes verticales no empiezan en cero.\n'
             'Fuente: evidencias/Bloque_5/B5_resultados.csv y datos/procesados/metricas_modelo.csv. Script: evidencias/Bloque_6/B6_generar_figuras.py')
    fig.tight_layout(rect=(0, .06, 1, .93)); fig.savefig(EV6 / 'B6_fig1.png', dpi=200); plt.close(fig)


def figura2():
    im = pd.read_csv(PROC / 'imagenes.csv')
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.7), gridspec_kw={'width_ratios': [1.1, 1]})
    ax = axs[0]
    clases = [('sana', 'Hoja sana'), ('tizon_temprano', 'Tizón temprano'), ('tizon_tardio', 'Tizón tardío')]
    conj = [('train', 'Entrenamiento', '#6a4ce2'), ('val', 'Validación', '#f2a600'), ('test', 'Prueba', '#ee7fac')]
    t = im.groupby(['clase', 'conjunto']).size()
    for i, (c, _) in enumerate(clases):
        x = 0
        for k, et, col in conj:
            v = t[(c, k)]; ax.barh(i, v, left=x, height=.52, color=col, ec='white', lw=2, label=et if i == 0 else None)
            if v > 100 and c != 'sana':
                ax.text(x + v / 2, i, str(v), ha='center', va='center', fontsize=9.5, color='white' if k == 'train' else TINTA)
            x += v
        nota = f'{x} ({" + ".join(str(t[(c, k)]) for k, _, _ in conj)})' if c == 'sana' else str(x)
        ax.text(x + 12, i, nota, va='center', fontsize=10, fontweight='bold')
    ax.set_yticks(range(3), [n for _, n in clases], fontsize=10.5, color=TINTA); ax.set_xlim(0, 1130)
    ax.set_xlabel('Imágenes (número)'); ax.set_ylabel('Clase'); ax.grid(axis='x', color=REJILLA, lw=.8); ax.set_axisbelow(True)
    ax.set_title('a) Imágenes por clase y conjunto', loc='left', fontsize=11, fontweight='bold', pad=26)
    ax.legend(ncol=3, frameon=False, fontsize=9, loc='lower left', bbox_to_anchor=(-.02, .985))
    ax = axs[1]
    h = im[im.conjunto == 'test']['hamming_min_train'].astype(int)
    ax.bar(*np.unique(h, return_counts=True), width=.86, color='#8a8a8a', label=f'Prueba (n = {len(h)})')
    ax.axvline(4.5, color='#d03b3b', lw=2, ls='--', label='Límite de casi duplicada')
    ax.set_xlim(0, h.max() + 1); ax.set_xticks(range(0, 20, 4)); ax.set_xlabel('Distancia mínima a entrenamiento (bits de 64)')
    ax.set_ylabel('Imágenes de prueba (número)'); ax.grid(axis='y', color=REJILLA, lw=.8); ax.set_axisbelow(True)
    ax.set_title('b) Parecido entre prueba y entrenamiento', loc='left', fontsize=11, fontweight='bold', pad=26)
    ax.legend(frameon=False, fontsize=8.5, loc='lower left', bbox_to_anchor=(-.02, .985), ncol=2, columnspacing=1, handletextpad=.5)
    fig.suptitle('Pocas hojas sanas en los datos y ninguna imagen de prueba casi repetida en entrenamiento', x=.012, y=.985, ha='left',
                 fontsize=13, fontweight='bold')
    pie(fig, 'PlantVillage (papa): 2152 imágenes, partición estratificada 70/15/15 con semilla 42. Distancia de Hamming entre huellas dHash; límite: 4 bits.\n'
             'Fuente: datos/procesados/imagenes.csv. Script: evidencias/Bloque_6/B6_generar_figuras.py')
    fig.tight_layout(rect=(0, .065, 1, .99)); fig.savefig(EV6 / 'B6_fig2.png', dpi=200); plt.close(fig)


if __name__ == '__main__':
    figura1(); figura2()
    print('Figuras escritas en', EV6.relative_to(RAIZ).as_posix())
