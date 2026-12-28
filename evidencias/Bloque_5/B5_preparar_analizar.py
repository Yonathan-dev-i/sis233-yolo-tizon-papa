"""Bloque 5. Preparación y análisis (SIS233).

Lee SOLO de datos/crudos/ (nunca escribe allí), ordena los datos en formato tidy,
marca las anomalías sin borrar filas, analiza y escribe:
  datos/procesados/imagenes.csv, metricas_modelo.csv, B5_datos_procesados.csv, intervalos.csv
  evidencias/Bloque_5/B5_datos_procesados.csv, B5_bitacora.csv, B5_resultados.csv, B5_sensibilidad.csv
  evidencias/Bloque_3/B3_hashes_crudos.txt

Uso, desde la raíz del repositorio:  python evidencias/Bloque_5/B5_preparar_analizar.py
"""
import hashlib
import itertools
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from PIL import Image
from scipy import stats
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.stats.proportion import proportion_confint

sys.stdout.reconfigure(encoding='utf-8')
RAIZ = Path(__file__).resolve().parents[2]
CRUDOS, PROC = RAIZ / 'datos' / 'crudos', RAIZ / 'datos' / 'procesados'
EV3, EV5 = RAIZ / 'evidencias' / 'Bloque_3', RAIZ / 'evidencias' / 'Bloque_5'
K28 = CRUDOS / 'kaggle_2026-12-28'
NB21 = CRUDOS / 'kaggle_2026-12-21' / 'notebook_ejecutado.ipynb'
for d in (PROC, EV3, EV5):
    d.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- reglas fijas
SEMILLA, B, ALFA = 2027, 2000, 0.05
CLASES = ['sana', 'tizon_tardio', 'tizon_temprano']
CARPETA = {'Potato___Early_blight': 'tizon_temprano', 'Potato___Late_blight': 'tizon_tardio', 'Potato___healthy': 'sana'}
ARQ = ['YOLOv8', 'YOLO11', 'YOLO26']
PARES = [('YOLOv8', 'YOLO11'), ('YOLOv8', 'YOLO26'), ('YOLO26', 'YOLO11')]
EPOCAS_MAX, PACIENCIA = 30, 10      # protocolo de entrenamiento (celda 2 del notebook)
MIB_MAX = 5.0                       # un modelo nano finalizado pesa ~3 MiB; sin finalizar conserva el optimizador
UMBRAL_HAMMING = 4                  # bits de 64 para considerar dos imágenes casi idénticas
CRITERIO_RECALL = 0.85

BITACORA = []


def anotar(regla, antes, despues, marcadas, decision, motivo):
    BITACORA.append({'paso': len(BITACORA) + 1, 'regla': regla, 'filas_antes': antes, 'filas_despues': despues,
                     'filas_marcadas': marcadas, 'decision': decision, 'justificacion': motivo})


def guardar(df, *rutas):
    for r in rutas:
        df.to_csv(r, index=False, encoding='utf-8', lineterminator='\n')


# ---------------------------------------------------------------- 1. imágenes crudas
def dhash(im, n=8):
    a = np.asarray(im.convert('L').resize((n + 1, n), Image.BILINEAR), dtype=np.int16)
    return (a[:, 1:] > a[:, :-1]).ravel()


def preparar_imagenes():
    hashes, filas, bits = [], [], {}
    for f in sorted(p for p in CRUDOS.rglob('*') if p.is_file()):
        datos = f.read_bytes()
        rel = f.relative_to(RAIZ).as_posix()
        hashes.append(f'{hashlib.sha256(datos).hexdigest()}  {rel}')
        if f.parent.name not in CARPETA:
            continue
        fila = {'archivo': f.name, 'clase': CARPETA[f.parent.name], 'md5_local': hashlib.md5(datos).hexdigest()}
        try:
            with Image.open(f) as im:
                fila['ancho'], fila['alto'] = im.size
                bits[f.name] = dhash(im)
            fila['marca_ilegible'] = False
        except Exception:
            fila['marca_ilegible'] = True
        filas.append(fila)
    (EV3 / 'B3_hashes_crudos.txt').write_text('\n'.join(hashes) + '\n', encoding='utf-8', newline='\n')

    im = pd.DataFrame(filas)
    part = pd.read_csv(K28 / 'particion.csv')
    part['archivo'] = part['ruta'].str.rsplit('/', n=1).str[-1]
    im = part[['archivo', 'conjunto', 'md5']].merge(im, on='archivo', how='outer', validate='one_to_one', indicator=True)
    assert (im['_merge'] == 'both').all(), 'Las imágenes locales no coinciden con la partición de Kaggle'
    im['marca_md5_distinto'] = im['md5'] != im['md5_local']
    im['marca_duplicada'] = im['md5_local'].duplicated(keep=False)
    im['marca_tamano_distinto'] = (im['ancho'] != 256) | (im['alto'] != 256)
    # distancia de Hamming de cada imagen de validación/prueba a la más parecida de entrenamiento
    H = np.array([bits[a] for a in im['archivo']])
    tr = np.where(im['conjunto'] == 'train')[0]
    im['hamming_min_train'] = np.nan
    for k in np.where(im['conjunto'] != 'train')[0]:
        im.loc[k, 'hamming_min_train'] = (H[tr] != H[k]).sum(1).min()
    im['marca_casi_duplicada'] = im['hamming_min_train'] <= UMBRAL_HAMMING
    n = len(im)
    anotar('Archivo ilegible', n, n, int(im.marca_ilegible.sum()), 'marcar', 'Una imagen que no abre no puede clasificarse.')
    anotar('MD5 local distinto del registrado en Kaggle', n, n, int(im.marca_md5_distinto.sum()), 'marcar',
           'Comprueba que las imágenes del repositorio son las que usó el experimento.')
    anotar('MD5 repetido', n, n, int(im.marca_duplicada.sum()), 'marcar', 'Una imagen repetida contaría dos veces.')
    anotar('Tamaño distinto de 256 x 256 px', n, n, int(im.marca_tamano_distinto.sum()), 'marcar',
           'El conjunto original declara un tamaño único.')
    anotar(f'dHash a {UMBRAL_HAMMING} bits o menos de una imagen de entrenamiento (validación y prueba)', n, n,
           int(im.marca_casi_duplicada.sum()), 'marcar', 'Una casi gemela en entrenamiento sería fuga de datos. En prueba: '
           + str(int((im.marca_casi_duplicada & (im.conjunto == 'test')).sum())) + '.')
    im = im.drop(columns=['_merge', 'md5']).rename(columns={'md5_local': 'md5'})
    guardar(im.sort_values(['conjunto', 'clase', 'archivo']), PROC / 'imagenes.csv')
    return im, len(hashes)


# ---------------------------------------------------------------- 2. modelos y predicciones
def preparar_modelos():
    m = pd.read_csv(K28 / 'metricas_por_modelo.csv')
    m['epocas_esperadas'] = np.minimum(EPOCAS_MAX, m['mejor_epoca'] + PACIENCIA)
    m['marca_epocas_incompletas'] = m['epocas_ejecutadas'] < m['epocas_esperadas']
    m['marca_archivo_sin_finalizar'] = m['tamano_MB'] > MIB_MAX
    m['marca_modelo_incompleto'] = m['marca_epocas_incompletas'] | m['marca_archivo_sin_finalizar']
    n = len(m)
    malos = ', '.join(f'{r.arquitectura} semilla {r.semilla} ({r.epocas_ejecutadas} de {r.epocas_esperadas} épocas; '
                      f'{r.tamano_MB:.1f} MiB)' for r in m[m.marca_modelo_incompleto].itertuples())
    anotar('Entrenamiento incompleto: épocas ejecutadas < mín(30, primera época óptima + 10) o archivo > 5 MiB', n, n,
           int(m.marca_modelo_incompleto.sum()), 'marcar; fuera del análisis principal, dentro del de sensibilidad',
           'La regla usa solo el protocolo (épocas y tamaño), no las métricas de prueba. Se definió con los resultados ya '
           f'disponibles, no antes; por eso se informa también el análisis con los nueve modelos. Afecta a: {malos or "ninguno"}.')
    return m


def preparar_predicciones(im, m):
    """Una fila por imagen de prueba y modelo. Kaggle exportó solo los errores: el resto son aciertos."""
    te = im[im.conjunto == 'test'][['archivo', 'clase', 'marca_casi_duplicada']].rename(columns={'clase': 'clase_real'})
    err = pd.read_csv(K28 / 'errores_prueba.csv')
    p = te.merge(m[['arquitectura', 'semilla', 'marca_modelo_incompleto']], how='cross')
    p = p.merge(err[['arquitectura', 'semilla', 'archivo', 'predicha']], on=['arquitectura', 'semilla', 'archivo'],
                how='left', validate='one_to_one')
    assert p['predicha'].notna().sum() == len(err), 'Hay errores exportados que no corresponden a imágenes de prueba'
    p['clase_predicha'] = p['predicha'].fillna(p['clase_real'])
    p['acierto'] = (p['clase_predicha'] == p['clase_real']).astype(int)
    p = p[['archivo', 'clase_real', 'arquitectura', 'semilla', 'clase_predicha', 'acierto', 'marca_casi_duplicada',
           'marca_modelo_incompleto']].sort_values(['arquitectura', 'semilla', 'clase_real', 'archivo'])
    # control: las métricas recalculadas deben coincidir con las que exportó el artefacto
    dif = max(abs(f1_macro(g.clase_real.to_numpy(), g.clase_predicha.to_numpy())
                  - m[(m.arquitectura == a) & (m.semilla == s)]['F1_macro'].iloc[0]) for (a, s), g in p.groupby(['arquitectura', 'semilla']))
    assert dif < 1e-9, f'El F1 macro recalculado difiere del exportado ({dif})'
    anotar('Paso a formato tidy: una fila por imagen de prueba y modelo', len(te), len(p), 0, 'transformar',
           f'323 imágenes x 9 modelos. El F1 macro recalculado coincide con el exportado (diferencia máxima {dif:.1e}).')
    guardar(p, PROC / 'B5_datos_procesados.csv', EV5 / 'B5_datos_procesados.csv')
    return p


def f1_macro(y, yp):
    f = []
    for c in CLASES:
        vp = np.sum((y == c) & (yp == c)); d = np.sum(y == c) + np.sum(yp == c)
        f.append(2 * vp / d if d else 0.0)
    return float(np.mean(f))


# ---------------------------------------------------------------- 3. análisis
def f1_por_remuestreo(p, modelos):
    """F1 macro de cada modelo en B remuestreos de las MISMAS imágenes (comparación pareada)."""
    rng = np.random.default_rng(SEMILLA)
    cod = {c: i for i, c in enumerate(CLASES)}
    ancho = p.pivot(index=['archivo', 'clase_real'], columns=['arquitectura', 'semilla'], values='clase_predicha')
    y = np.array([cod[c] for c in ancho.index.get_level_values('clase_real')])
    n = len(y)
    W = np.stack([np.bincount(rng.integers(0, n, n), minlength=n) for _ in range(B)])      # pesos por remuestreo
    out = {}
    for k in modelos:
        yp = ancho[k].map(cod).to_numpy()
        f = [2 * W @ ((y == c) & (yp == c)) / (W @ ((y == c).astype(int) + (yp == c).astype(int))) for c in range(3)]
        out[k] = np.mean(f, axis=0)
    return out


def permutacion_exacta(x, g):
    """Valor p exacto del estadístico F: enumera todas las asignaciones de modelos a arquitecturas."""
    x, g = np.asarray(x, float), np.asarray(g)
    tam = [int((g == a).sum()) for a in ARQ]
    idx = set(range(len(x)))
    sce = lambda gr: sum(len(i) * x[list(i)].mean() ** 2 for i in gr)
    obs = sce([np.where(g == a)[0] for a in ARQ])
    tot = ext = 0
    for i in itertools.combinations(sorted(idx), tam[0]):
        resto = sorted(idx - set(i))
        for j in itertools.combinations(resto, tam[1]):
            k = tuple(sorted(set(resto) - set(j)))
            tot += 1; ext += sce([i, j, k]) >= obs - 1e-12
    return ext / tot, tot


def comparar(m, var):
    mod = smf.ols(f'{var} ~ C(arquitectura)', data=m).fit(); t = anova_lm(mod, typ=2)
    scb, sce = t['sum_sq']; glb, gle = t['df']; cme = sce / gle
    grupos = [m.loc[m.arquitectura == a, var].to_numpy(float) for a in ARQ]
    perm, tot = permutacion_exacta(m[var], m['arquitectura'])
    tk = pairwise_tukeyhsd(m[var], m['arquitectura'], alpha=ALFA)
    tuk = {}
    for (i, j), d, ic, pv in zip(itertools.combinations(tk.groupsunique, 2), tk.meandiffs, tk.confint, tk.pvalues):
        tuk[(j, i)] = (d, ic[0], ic[1], pv); tuk[(i, j)] = (-d, -ic[1], -ic[0], pv)
    return {'F': t['F'].iloc[0], 'gl': f'{int(glb)}; {int(gle)}', 'p': t['PR(>F)'].iloc[0], 'eta2': scb / (scb + sce),
            'omega2': (scb - glb * cme) / (scb + sce + cme), 'shapiro': stats.shapiro(mod.resid).pvalue,
            'levene': stats.levene(*grupos, center='mean').pvalue, 'kw': stats.kruskal(*grupos).pvalue,
            'perm': perm, 'perm_n': tot, 'tukey': tuk, 'dt': float(np.sqrt(cme))}


def analizar(p, m, boot):
    """Devuelve la tabla de resultados del conjunto de modelos recibido."""
    filas, val = [], list(zip(m.arquitectura, m.semilla))
    def fila(obj, medida, contraste, est, li, ls, metodo, efecto, valor, prueba, pv, nota=''):
        filas.append({'objetivo': obj, 'medida': medida, 'contraste': contraste, 'estimacion': est, 'ic95_inf': li, 'ic95_sup': ls,
                      'metodo_ic': metodo, 'tamano_efecto': efecto, 'valor_efecto': valor, 'prueba': prueba, 'valor_p': pv, 'nota': nota})
    media = lambda a: np.mean([boot[k] for k in val if k[0] == a], axis=0)
    ic = lambda v: np.percentile(v, [2.5, 97.5])
    q = m.set_index(['arquitectura', 'semilla'])
    r = {v: comparar(m, v) for v in ('F1_macro', 'latencia_ms', 'latencia_cpu_ms')}

    # OE1. desempeño
    for a in ARQ:
        v = m[m.arquitectura == a]['F1_macro']
        fila('OE1', 'F1 macro', f'{a} (media, n={len(v)} semillas)', v.mean(), *ic(media(a)), f'bootstrap de imágenes, B={B}',
             'desviación estándar', v.std(ddof=1), '', np.nan)
    c = r['F1_macro']
    sup = f"Shapiro p={c['shapiro']:.3f}; Levene p={c['levene']:.3f}; Kruskal-Wallis p={c['kw']:.3f}"
    fila('OE1', 'F1 macro', 'Tres arquitecturas', np.nan, np.nan, np.nan, '', 'omega2 (eta2=%.3f)' % c['eta2'], c['omega2'],
         f"ANOVA F({c['gl']})={c['F']:.2f}", c['p'], sup)
    fila('OE1', 'F1 macro', 'Tres arquitecturas', np.nan, np.nan, np.nan, '', '', np.nan,
         f"Permutación exacta ({c['perm_n']} asignaciones)", c['perm'], 'No supone normalidad ni varianzas iguales')
    for a, b in PARES:
        d, li, ls, pv = c['tukey'][(a, b)]
        fila('OE1', 'F1 macro', f'{a} - {b}', d, li, ls, 'Tukey HSD entre semillas', 'd (diferencia / DE residual)', d / c['dt'],
             'Tukey HSD', pv)
        dif = media(a) - media(b)
        fila('OE1', 'F1 macro', f'{a} - {b}', d, *ic(dif), f'bootstrap pareado de imágenes, B={B}', '', np.nan, '', np.nan,
             'Condicionado a los modelos ya entrenados')
    # OE2. eficiencia
    for var, nom in (('latencia_ms', 'Latencia GPU (ms/imagen)'), ('latencia_cpu_ms', 'Latencia CPU (ms/imagen)')):
        c = r[var]
        for a in ARQ:
            v = m[m.arquitectura == a][var]; e = v.std(ddof=1) / np.sqrt(len(v)); t = stats.t.ppf(.975, len(v) - 1)
            fila('OE2', nom, f'{a} (media, n={len(v)} semillas)', v.mean(), v.mean() - t * e, v.mean() + t * e, 't de Student entre semillas',
                 'desviación estándar', v.std(ddof=1), '', np.nan)
        fila('OE2', nom, 'Tres arquitecturas', np.nan, np.nan, np.nan, '', 'omega2 (eta2=%.3f)' % c['eta2'], c['omega2'],
             f"ANOVA F({c['gl']})={c['F']:.2f}", c['p'],
             f"Shapiro p={c['shapiro']:.3f}; Levene p={c['levene']:.3f}; Kruskal-Wallis p={c['kw']:.3f}")
        fila('OE2', nom, 'Tres arquitecturas', np.nan, np.nan, np.nan, '', '', np.nan,
             f"Permutación exacta ({c['perm_n']} asignaciones)", c['perm'], 'No supone normalidad ni varianzas iguales')
        for a, b in PARES:
            d, li, ls, pv = c['tukey'][(a, b)]
            fila('OE2', nom, f'{a} - {b}', d, li, ls, 'Tukey HSD entre semillas', 'd (diferencia / DE residual)', d / c['dt'], 'Tukey HSD', pv)
    for a in ARQ:
        v = m[m.arquitectura == a]
        fila('OE2', 'Parámetros (millones)', a, v['parametros_M'].mean(), np.nan, np.nan, 'valor fijo', '', np.nan, '', np.nan)
        fila('OE2', 'Tamaño del archivo (MiB)', a, v['tamano_MB'].mean(), np.nan, np.nan, 'valor fijo', '', np.nan, '', np.nan)
    # OE3. criterio de recall y convergencia
    pp = p.set_index(['arquitectura', 'semilla']).loc[val].reset_index()
    tt = pp[pp.clase_real == 'tizon_tardio']
    for (a, s), g in tt.groupby(['arquitectura', 'semilla'], sort=False):
        k, n = int(g.acierto.sum()), len(g); li, ls = proportion_confint(k, n, ALFA, method='beta')
        fila('OE3', 'Recall de tizón tardío', f'{a} semilla {s} ({k}/{n})', k / n, li, ls, 'Clopper-Pearson exacto',
             'diferencia con el criterio 0,85', k / n - CRITERIO_RECALL, 'Binomial exacta, H1: recall > 0,85',
             stats.binomtest(k, n, CRITERIO_RECALL, alternative='greater').pvalue)
    for a in ARQ:
        v = m[m.arquitectura == a]['mejor_epoca']; e = v.std(ddof=1) / np.sqrt(len(v)); t = stats.t.ppf(.975, len(v) - 1)
        fila('OE3', 'Primera época con exactitud de validación máxima', f'{a} (media, n={len(v)} semillas)', v.mean(), v.mean() - t * e,
             v.mean() + t * e, 't de Student entre semillas', 'desviación estándar', v.std(ddof=1), '', np.nan)
    return pd.DataFrame(filas), r


# ---------------------------------------------------------------- 4. sensibilidad
def f1_del_21():
    """F1 macro por modelo impreso en el notebook ejecutado el 21-12-2026 (4 decimales)."""
    txt = ''.join(''.join(o.get('text', [])) for c in json.loads(NB21.read_text(encoding='utf-8'))['cells'] for o in c.get('outputs', []))
    f = re.findall(r'(YOLOv8|YOLO11|YOLO26)\s+s(\d): exactitud = [\d.]+ \| F1 macro = ([\d.]+)', txt)
    assert len(f) == 9, 'No se encontraron los nueve modelos en el notebook del 21-12-2026'
    return pd.DataFrame([{'arquitectura': a, 'semilla': int(s), 'F1_macro': float(v)} for a, s, v in f])


def sensibilidad(m):
    val = m[~m.marca_modelo_incompleto]
    k21 = f1_del_21()
    rep = m[['arquitectura', 'semilla', 'F1_macro', 'marca_modelo_incompleto']].merge(k21, on=['arquitectura', 'semilla'], suffixes=('', '_21'))
    rep['F1_macro'] = np.where(rep.marca_modelo_incompleto, rep['F1_macro_21'], rep['F1_macro'])
    esc = [('Principal: sin el entrenamiento incompleto', val, True), ('Alternativa 1: los nueve modelos, incluido el incompleto', m, True),
           ('Alternativa 2: el modelo incompleto se sustituye por su repetición completa del 21-12-2026', rep, False),
           ('Alternativa 3: solo la ejecución completa del 21-12-2026', k21, False)]
    filas = []
    for nombre, d, lat in esc:
        for var, et in (('F1_macro', 'F1 macro'), ('latencia_ms', 'Latencia GPU (ms/imagen)'), ('latencia_cpu_ms', 'Latencia CPU (ms/imagen)')):
            if var != 'F1_macro' and not lat:
                continue
            c = comparar(d, var); md = d.groupby('arquitectura')[var].mean()
            t11, t26 = c['tukey'][('YOLOv8', 'YOLO11')], c['tukey'][('YOLOv8', 'YOLO26')]
            filas.append({'escenario': nombre, 'medida': et, 'n_modelos': len(d), **{f'media_{a}': md[a] for a in ARQ},
                          'F': c['F'], 'p_anova': c['p'], 'p_permutacion': c['perm'], 'p_kruskal': c['kw'], 'omega2': c['omega2'],
                          'dif_v8_menos_11': t11[0], 'ic95_v8_menos_11': f'[{t11[1]:.4f}; {t11[2]:.4f}]',
                          'dif_v8_menos_26': t26[0], 'ic95_v8_menos_26': f'[{t26[1]:.4f}; {t26[2]:.4f}]',
                          'conclusion': 'Se detectan diferencias (permutación p < 0,05)' if c['perm'] < ALFA
                          else 'No se detectan diferencias (permutación p >= 0,05)'})
    s = pd.DataFrame(filas)
    base = s[s.escenario.str.startswith('Principal')].set_index('medida')['conclusion']
    s['cambia_la_conclusion'] = ['No' if r.conclusion == base[r.medida] else 'Sí' for r in s.itertuples()]
    return s


def main():
    im, n_hash = preparar_imagenes()
    m = preparar_modelos()
    p = preparar_predicciones(im, m)
    guardar(m, PROC / 'metricas_modelo.csv')
    boot = f1_por_remuestreo(p, list(zip(m.arquitectura, m.semilla)))
    val = m[~m.marca_modelo_incompleto]
    anotar('Análisis principal: solo modelos con entrenamiento completo', len(m), len(val), int(len(m) - len(val)),
           'filtrar en memoria (el archivo procesado conserva las nueve corridas)', 'Aplica la marca del paso de entrenamiento incompleto.')
    res, _ = analizar(p, val, boot)
    sen = sensibilidad(m)
    guardar(res.round(6), EV5 / 'B5_resultados.csv')
    guardar(sen.round(6), EV5 / 'B5_sensibilidad.csv')
    guardar(pd.DataFrame(BITACORA), EV5 / 'B5_bitacora.csv')
    print(f'{n_hash} archivos crudos con SHA-256 | {len(im)} imágenes | {len(p)} predicciones | '
          f'{int(m.marca_modelo_incompleto.sum())} entrenamiento incompleto marcado')
    with pd.option_context('display.width', 250, 'display.max_columns', 20, 'display.max_rows', 99, 'display.max_colwidth', 48):
        print(res[['objetivo', 'medida', 'contraste', 'estimacion', 'ic95_inf', 'ic95_sup', 'valor_efecto', 'prueba', 'valor_p']].round(4).to_string())
        print(sen[['escenario', 'medida', 'n_modelos', 'p_anova', 'p_permutacion', 'p_kruskal', 'omega2', 'cambia_la_conclusion']].round(4).to_string())


if __name__ == '__main__':
    main()
