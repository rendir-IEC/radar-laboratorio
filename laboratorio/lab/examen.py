"""Examen de entrada de la zona de prácticas del servidor.

Cada idea con la que puede nacer un alumno (la gramática de prAzar y prMuta del servidor: señal, plazos, forma,
modo, lado, filtro y reajuste) se repasa en los últimos 2 años con las mismas reglas que el servidor (escala por
volatilidad, banda sin operar, funding) y el coste prudente del laboratorio (comisión + deslizamiento), en las 20
monedas cripto del servidor. Con cada riesgo (×1, ×2, ×3, ×5, ×10) aprueba si en esos 2 años no pierde dinero y
nunca se queda con menos de la mitad (que en la zona de prácticas es quiebra).

El servidor lo lee y, desde la v2.10.0, solo deja nacer alumnos que aprueban con su riesgo. Desde la v2.10.1 los
concentrados (todo en 1 o 3 monedas, como prConcentra del servidor: las de señal más fuerte, sin ajustar por
volatilidad) tienen su propio examen (clave ident_c1 o ident_c3).

Además estudia a fondo la línea «contra el funding» (1 día y 1 semana): repartida, en 3 monedas y en 1, con ×1, ×3,
×5 y ×10, en los 2 años y en toda la historia del laboratorio (resultado, caída, si habría quebrado, peor semana y
año a año).

Desde el 29-11-2026 (comité de investigación):
- Probabilidad de sobreajuste (PBO, Bailey, Borwein, López de Prado y Zhu, 2017) por validación cruzada combinatoria
  (CSCV): la ventana se parte en 16 bloques; en cada una de las 12.870 formas de elegir 8 para «mirar» se toma la mejor
  idea con ese riesgo y se mira en qué puesto queda en los otros 8. PBO = parte de las veces que queda por debajo de la
  mediana. Las ideas ambiciosas y la línea contra el funding solo se sugieren si la PBO de su selección es menor del 50 %.
- Propuestas del comité de investigación (investigacion/propuestas.json): ideas registradas antes de probarlas, con su
  fuente. Se examinan igual y, si aprueban con su riesgo, van las primeras en «sugeridas» (origen «investigacion»; con
  ×1–×3, al grupo normal).

Desde el 28-12-2026 (propuestas del comité de investigación del 13-12 y del 6-12, aprobadas por la dirección el 28-12;
registro en el documento claude/comite-investigacion.md del proyecto Finanzas):
- Hora del reajuste: las ideas con reajuste diario (siempre a las 00:00 UTC) se examinan también reajustando a las 06:00,
  a las 12:00 y a las 18:00 UTC. Si menos del 95 % de las que aprueban a las 00:00 (repartidas y concentradas, contando
  cada riesgo) aprueba a las 4 horas, una idea con reajuste diario solo aprueba si aprueba a las 4 (bloque «reajuste_hora», con la
  peor hora de cada una).
- Mínimo y máximo de cada hora: cada hora se valora la cartera dos veces más, con todas las monedas en su mínimo de la
  hora y con todas en su máximo; si en el peor de los dos casos se queda con la mitad o menos, quiebra en esa hora. Se
  mide en los ×5 y los ×10 repartidos y en los concentrados. Si alguna idea ×5 o ×10 (repartida o concentrada) pasa de
  aprobar a suspender, el examen lo aplica a esos (bloque «extremos_hora»).
- ¿Elige algo la ronda? (propuesta 2 del 6-12-2026, aprobada el 28-12): con las series diarias de 2 años de las ideas que
  aprueban con ×1 y con ×10, en 100 fechas al azar, correlación de rangos (Spearman) entre lo ganado en los 3, 6 y 9 días
  anteriores y en los 90 siguientes. Si la media a 3 días es menor de 0,05, la ronda es ruido (bloque «ronda»). No cambia
  la tabla: lo que se haga si es ruido es un cambio del servidor.
Las dos reglas las decide la primera tabla que las mide; las siguientes heredan la decisión de la tabla anterior publicada
(«desde entonces»), salvo que se fijen a mano en REGLA_HORAS y REGLA_EXTREMOS.

Uso: python -m lab.examen --panel datos/panel.npz --salida /tmp/res/examen.json [--dias 730] [--propuestas ../investigacion/propuestas.json]
     [--anterior ../resultados/examen.json]
"""
import argparse
import datetime as dt
import itertools
import json
import math
import os
import time

import numpy as np

from .comun import BANDA, COMISION, DESLIZAMIENTO, H, MONEDAS_SERVIDOR, SPANS
from .datos import cargar_panel
from .senales import bruto, memoria, objetivo
from .simular import correr, extremos, preparar, simular, simular_extremos

RIESGOS = [1, 2, 3, 5, 10]
QUIEBRA = math.log(0.5)
BLOQUES = 16          # CSCV: la ventana en 16 bloques; se miran 8 y se comprueba en los otros 8
PBO_MAX = 0.5         # una selección con PBO de 0,5 o más se considera sobreajustada
CLON_CORR = 0.95      # comité de investigación (propuesta 2 del 29-11-2026): dos ideas cuya serie de la ventana tiene una
                      # correlación de más de 0,95 son la misma apuesta («familia de serie»)
HORAS_REAJUSTE = (0, 6, 12, 18)  # propuesta 1 del 13-12-2026: horas UTC a las que se prueba el reajuste diario
UMBRAL_HORAS = 0.95              # con menos de un 95 % de aprobadas a las 4 horas, solo aprueba la que aprueba a las 4
RIESGOS_EXTREMOS = (5, 10)       # propuesta 1 del 6-12-2026: mínimo y máximo de la hora en los ×5 y ×10 (y los concentrados)
COBERTURA_MIN = 0.95             # sin máximo y mínimo en el 95 % de las horas con precio, la prueba de los extremos no decide
COBERTURA_MONEDA_MIN = 0.90      # ni si a alguna moneda del examen (con al menos 30 días con precio) le faltan en más del 10 %
# «desde entonces» (registro del comité): la primera tabla que mide cada regla la decide; las siguientes heredan esa decisión
# de la tabla anterior publicada (--anterior). Aquí se puede fijar a mano: None = como se acaba de decir; True o False = fija.
REGLA_HORAS = None
REGLA_EXTREMOS = None
REGLA_RONDA = None               # lo mismo para la prueba de la ronda (True = es ruido)
RONDA_RIESGOS = (1, 10)          # propuesta 2 del 6-12-2026: ¿lo ganado en pocos días dice algo de los 90 siguientes?
RONDA_DIAS = (3, 6, 9)
RONDA_ADELANTE = 90
RONDA_FECHAS = 100
RONDA_UMBRAL = 0.05              # si la media a 3 días es menor, la ronda es ruido
RONDA_SEMILLA = 20261206         # fechas al azar, siempre las mismas (el día del registro)


def bajo_umbral(ok, total, umbral=UMBRAL_HORAS):
    """¿Aprueba a las 4 horas menos del umbral de las que aprueban a las 00:00? Con enteros, sin redondear."""
    return total > 0 and ok < umbral * total


def leer_decisiones(ruta):
    """Lo que ya decidió una tabla anterior publicada: {'hora': (aplicada, desde) o None, 'extremos': ..., 'ronda': (ruido,
    desde) o None}. Una tabla que no se puede leer o que no lo decidió no cuenta (entonces decide esta)."""
    out = {'hora': None, 'extremos': None, 'ronda': None}
    if not ruta or not os.path.exists(ruta):
        return out
    try:
        with open(ruta) as f:
            j = json.load(f)
    except (OSError, ValueError):
        return out
    if not isinstance(j, dict):
        return out
    for clave, bloque, campo in (('hora', 'reajuste_hora', 'aplicada'), ('extremos', 'extremos_hora', 'aplicada'), ('ronda', 'ronda', 'ruido')):
        b = j.get(bloque)
        d = b.get('decision') if isinstance(b, dict) else None
        if isinstance(d, dict) and d.get('origen') in ('medicion', 'anterior', 'fija') and isinstance(b.get(campo), bool):
            out[clave] = (b[campo], str(d.get('desde') or '')[:40])
    return out


def diaria(r):
    """Rendimiento de cada día (24 h) de r (horarios con ×1), en float32: para comparar series entre ideas."""
    r = np.asarray(r, dtype=np.float64)
    n = len(r) // 24 * 24
    return r[len(r) - n:].reshape(-1, 24).sum(axis=1).astype(np.float32) if n else np.zeros(0, np.float32)


def familias_de_serie(series, umbral=CLON_CORR):
    """series: lista de (ident, rendimientos diarios). Agrupa por líder: cada idea, en orden, va con el primer líder
    cuya correlación con ella pasa del umbral; si ninguno, es líder de una familia nueva. Devuelve {ident: id} con ids
    desde 1; una serie plana (nunca opera) queda en None. Como es por líder, dos ideas de una misma familia tienen una
    correlación de más de 0,80 entre sí, y dos de familias distintas pueden pasar de 0,95 si están en el borde."""
    out, lideres, n = {}, None, 0
    for k, v in series:
        v = np.asarray(v, dtype=np.float64)
        v = v - v.mean() if len(v) else v
        nv = float(np.linalg.norm(v)) if len(v) else 0.0
        if not len(v) or nv <= 1e-12:
            out[k] = None
            continue
        z = (v / nv).astype(np.float32)
        if lideres is None:
            lideres = np.zeros((256, len(z)), np.float32)
        if lideres.shape[1] != len(z):
            out[k] = None
            continue
        if n:
            c = lideres[:n] @ z
            j = int(np.argmax(c))
            if float(c[j]) > umbral:
                out[k] = j + 1
                continue
        if n == lideres.shape[0]:
            lideres = np.vstack([lideres, np.zeros_like(lideres)])
        lideres[n] = z
        n += 1
        out[k] = n
    return out


def bloques(r, R, S=BLOQUES):
    """Crecimiento logarítmico de r (rendimientos horarios con ×1) con riesgo R en cada uno de S bloques iguales."""
    lg = np.log(np.maximum(1 + R * np.asarray(r, dtype=float), 1e-12))
    n = len(lg) // S * S
    if n == 0:
        return np.zeros(S)
    return lg[len(lg) - n:].reshape(S, -1).sum(axis=1)


def pbo(B, S=BLOQUES, trozo=2000):
    """Probabilidad de sobreajuste por CSCV. B: (N ideas, S bloques) con el crecimiento log de cada idea en cada bloque.
    En cada combinación de S/2 bloques se elige la idea con más crecimiento en ellos y se mide su puesto relativo en los
    demás (0 = la peor, 1 = la mejor). Devuelve {'pbo', 'combinaciones', 'ideas', 'puesto_medio'}."""
    B = np.asarray(B, dtype=float)
    N = B.shape[0]
    if N < 2:
        return {'pbo': None, 'combinaciones': 0, 'ideas': int(N), 'puesto_medio': None, 'pierde_fuera': None}
    combos = np.array([[1.0 if j in c else 0.0 for j in range(S)] for c in itertools.combinations(range(S), S // 2)])
    bajo, pierde, puestos = 0, 0, []
    for k in range(0, len(combos), trozo):
        Cc = combos[k:k + trozo]
        dentro, fuera = Cc @ B.T, (1 - Cc) @ B.T
        mejor = dentro.argmax(axis=1)
        v = fuera[np.arange(len(Cc)), mejor]
        menos = (fuera < v[:, None]).sum(axis=1)
        igual = (fuera == v[:, None]).sum(axis=1) - 1
        w = (menos + 0.5 * igual + 0.5) / N  # puesto relativo en (0, 1)
        bajo += int((w <= 0.5).sum())
        pierde += int((v < 0).sum())
        puestos.append(w)
    w = np.concatenate(puestos)
    return {'pbo': round(bajo / len(combos), 3), 'combinaciones': int(len(combos)), 'ideas': int(N), 'puesto_medio': round(float(w.mean()), 3),
            'pierde_fuera': round(pierde / len(combos), 3)}


def leer_propuestas(ruta):
    """Propuestas del comité de investigación. Formato: {"version": 1, "propuestas": [{"id", "spec", "riesgos", "fuente",
    "motivo", "semana"}]}. Las que no tienen forma válida se ignoran."""
    if not ruta or not os.path.exists(ruta):
        return []
    try:  # un archivo mal escrito no puede parar el laboratorio: se ignora entero
        with open(ruta) as f:
            j = json.load(f)
    except (OSError, ValueError) as err:
        print('propuestas: no se pueden leer (%s)' % err)
        return []
    if not isinstance(j, dict) or j.get('version') != 1 or not isinstance(j.get('propuestas'), list):
        return []
    validas = {ident(e): e for e in gramatica()}
    out = []
    for p in j['propuestas']:
        try:
            if not isinstance(p, dict) or not isinstance(p.get('spec'), dict):
                continue
            sp = dict(p['spec'])
            if sp.get('forma') == 'continua' and 'k' in sp:
                sp['k'] = float(sp['k']) if float(sp['k']) != int(float(sp['k'])) else int(float(sp['k']))
            e = validas.get(ident(sp))
            rs = p.get('riesgos')
            riesgos = list(dict.fromkeys(r for r in rs if isinstance(r, int) and not isinstance(r, bool) and r in RIESGOS)) if isinstance(rs, list) else []
        except (KeyError, TypeError, ValueError, OverflowError):
            continue
        if e is None or not riesgos:
            continue
        out.append({'id': str(p.get('id', ''))[:60], 'spec': e, 'riesgos': riesgos, 'fuente': str(p.get('fuente', ''))[:300],
                    'motivo': str(p.get('motivo', ''))[:300], 'semana': str(p.get('semana', ''))[:10]})
    return out


def investigacion(props, tabla, Mu, Ru, Fu, hora, i_btc, coste, t, ini, ini_todo, fin):
    """Las propuestas del comité que aprueban el examen con su riesgo, listas para «sugeridas» (las primeras)."""
    out = []
    for p in props:
        e = p['spec']
        v = tabla.get(ident(e))
        if not v:
            continue
        r = None
        for R in p['riesgos']:
            i = RIESGOS.index(R)
            if not (v[0] >> i) & 1:
                continue
            if r is None:
                r, _, _ = correr(e, Mu, Ru, Fu, hora, i_btc, coste)
            out.append({'ident': ident(e), 'spec': {k: e[k] for k in ('senal', 'a', 'b', 'forma', 'k', 'modo', 'lado', 'filtro', 'cada') if k in e},
                        'riesgo': R, 'conc': None, 'origen': 'investigacion', 'grupo': 'normal' if R <= 3 else 'arriesgado',
                        'dos_anos': ficha(r, t, ini, fin, R), 'toda_la_historia': ficha(r, t, ini_todo, fin, R),
                        'motivo': ('Comité de investigación (%s): %s. Fuente: %s' % (p['semana'], p['motivo'], p['fuente']))[:400]})
    return out


def gramatica():
    """Todas las ideas que pueden nacer en la zona de prácticas (servidor: prAzar, prMuta y prLimpia)."""
    bases = [{'senal': 'cruce', 'a': a, 'b': b} for a, b in itertools.combinations(SPANS, 2)]
    bases += [{'senal': 'impulso', 'a': a} for a in SPANS] + [{'senal': 'rebote', 'a': a} for a in SPANS]
    bases += [{'senal': s, 'a': a} for s in ('funding_contra', 'funding_sigue') for a in (24, 168)]
    bases.append({'senal': 'tendencia_mixta', 'a': 12, 'b': 720})
    formas = [{'forma': 'signo'}] + [{'forma': 'continua', 'k': k} for k in (0.5, 1, 2)]
    out = []
    for b in bases:
        for fo in formas:
            for modo in ('serie', 'seccion'):
                for lado in ('ambos', 'largos', 'cortos'):
                    for filtro in ('ninguno', 'btc_alcista', 'btc_bajista'):
                        for cada in (1, 24):
                            out.append(dict(b, **fo, modo=modo, lado=lado, filtro=filtro, cada=cada))
    return out


def ident(e):
    """Igual que apLabIdent del servidor (k como String() de JavaScript: 0.5, 1, 2)."""
    p = [e['senal'], str(e['a'])]
    if 'b' in e:
        p.append(str(e['b']))
    p.append('s' if e['forma'] == 'signo' else 'c%g' % e['k'])
    p += [e['modo'][:3], e['lado'][:3], {'ninguno': 'nf', 'btc_alcista': 'ba', 'btc_bajista': 'bb'}[e['filtro']], 'h%d' % e['cada']]
    return '_'.join(p)


def nota(r):
    """r: rendimientos horarios netos con riesgo ×1. Devuelve (máscara de riesgos aprobados, resultado % por riesgo)."""
    mascara, rents = 0, []
    for i, R in enumerate(RIESGOS):
        lg = np.cumsum(np.log(np.maximum(1 + R * r, 1e-12)))
        final = float(lg[-1]) if len(lg) else 0.0
        aprueba = len(lg) > 0 and final >= 0 and float(lg.min()) > QUIEBRA
        if aprueba:
            mascara |= 1 << i
        rents.append(round(math.expm1(final) * 100, 1))
    return mascara, rents


def quiebra_dentro(r, rlo, rhi, riesgos=RIESGOS):
    """Máscara de los riesgos con los que la idea quiebra dentro de alguna hora (propuesta 1 del comité, 6-12-2026): con lo
    que tenía al empezar la hora, la cartera valorada con todas las monedas en su mínimo de la hora (rlo) y con todas en
    su máximo (rhi); si en el peor de los dos casos se queda con la mitad o menos, quiebra. r, rlo, rhi: horarios con ×1."""
    r, rlo, rhi = (np.asarray(x, dtype=np.float64) for x in (r, rlo, rhi))
    mascara = 0
    if not len(r):
        return mascara
    for i, R in enumerate(RIESGOS):
        if R not in riesgos:
            continue
        lg = np.cumsum(np.log(np.maximum(1 + R * r, 1e-12)))
        antes = np.concatenate([[0.0], lg[:-1]])
        peor = np.minimum(np.log(np.maximum(1 + R * rlo, 1e-12)), np.log(np.maximum(1 + R * rhi, 1e-12)))
        if float((antes + peor).min()) <= QUIEBRA:
            mascara |= 1 << i
    return mascara


def crecimiento_diario(r, R):
    """Crecimiento logarítmico de cada día (24 h, desde el final) de r (horarios con ×1) con riesgo R, en float32."""
    lg = np.log(np.maximum(1 + R * np.asarray(r, dtype=np.float64), 1e-12))
    n = len(lg) // 24 * 24
    return lg[len(lg) - n:].reshape(-1, 24).sum(axis=1).astype(np.float32) if n else np.zeros(0, np.float32)


def spearman(a, b):
    """Correlación de rangos (con empates, el rango medio). None si alguno de los dos no varía."""
    from scipy.stats import rankdata
    ra, rb = rankdata(a), rankdata(b)
    if len(ra) < 3 or ra.std() == 0 or rb.std() == 0:
        return None
    return float(np.corrcoef(ra, rb)[0, 1])


def fechas_ronda(n_dias, n=RONDA_FECHAS, semilla=RONDA_SEMILLA, atras=max(RONDA_DIAS), adelante=RONDA_ADELANTE):
    """n días al azar (siempre los mismos con la misma semilla) con `atras` días antes y `adelante` días después."""
    validas = np.arange(atras, n_dias - adelante + 1)
    if not len(validas):
        return []
    return sorted(int(x) for x in np.random.default_rng(semilla).choice(validas, size=min(n, len(validas)), replace=False))


def ronda_elige(X, fechas, dias=RONDA_DIAS, adelante=RONDA_ADELANTE):
    """Propuesta 2 del comité (6-12-2026). X: (ideas, días), crecimiento log diario con su riesgo. En cada fecha d, la
    correlación de rangos entre lo ganado en los k días anteriores (d−k a d−1) y en los `adelante` siguientes (d a
    d+adelante−1). Devuelve {k: [correlaciones]} (sin las fechas en que no se puede calcular)."""
    X = np.asarray(X, dtype=np.float64)
    out = {k: [] for k in dias}
    if X.ndim != 2 or X.shape[0] < 3:
        return out
    for d in fechas:
        fwd = X[:, d:d + adelante].sum(axis=1)
        for k in dias:
            rho = spearman(X[:, d - k:d].sum(axis=1), fwd)
            if rho is not None:
                out[k].append(rho)
    return out


def objetivo_concentrado(e, Mu, i_btc, conc, nombres=None):
    """prConcentra del servidor, normalizado a riesgo 1: de las monedas en las que la idea tiene posición, las `conc`
    de señal bruta más fuerte (en «sección», respecto a la media de esas), cada una con 1/conc del dinero y el signo de
    la idea. Sin ajuste por volatilidad."""
    base = objetivo(e, Mu, i_btc)
    x = bruto(e, Mu)
    mask = (base != 0) & np.isfinite(x)
    xx = np.where(mask, x, np.nan)
    if e['modo'] == 'seccion':
        with np.errstate(invalid='ignore'):
            media = np.nanmean(np.where(mask.any(axis=1)[:, None], xx, 0.0), axis=1)
        xx = xx - media[:, None]
    # como el servidor (v2.10.1): de más fuerte a más débil con la fuerza redondeada a 1e-10, y a igualdad, por nombre
    N = base.shape[1]
    nombres = nombres or [str(j) for j in range(N)]
    rango = np.argsort(np.argsort(np.array(nombres, dtype=object)))
    fuerza = np.where(mask, np.round(np.abs(np.nan_to_num(xx, nan=0.0)) * 1e10), -1.0)
    orden = np.lexsort((np.broadcast_to(rango, base.shape), -fuerza), axis=1)
    n = np.minimum(mask.sum(axis=1), conc)
    pos = np.zeros_like(base)
    filas = np.arange(base.shape[0])
    for k in range(conc):
        j = orden[:, k]
        ok = k < n
        pos[filas[ok], j[ok]] = np.sign(base[filas[ok], j[ok]]) / np.maximum(n[ok], 1)
    return pos


def ficha(r, t, ini, fin, R):
    """Resultado con riesgo R entre ini y fin: total, anual, caída máxima, si habría quebrado, peor semana, semanas
    positivas y año a año."""
    rr = np.log(np.maximum(1 + R * r[ini:fin], 1e-12))
    lg = np.cumsum(rr)
    if not len(lg):
        return {}
    pico = np.maximum.accumulate(np.concatenate([[0.0], lg]))[1:]
    sem = rr[: len(rr) // 168 * 168].reshape(-1, 168).sum(axis=1)
    anos = {}
    for k in range(ini, fin):
        a = dt.datetime.fromtimestamp(int(t[k]) / 1000, dt.timezone.utc).year
        anos[a] = anos.get(a, 0.0) + rr[k - ini]
    horas = fin - ini
    return {'rent_pct': round(math.expm1(lg[-1]) * 100, 1), 'rent_anual_pct': round(math.expm1(lg[-1] * 8760 / horas) * 100, 1),
            'caida_max_pct': round(float(1 - np.exp((lg - pico).min())) * 100, 1), 'quiebra': bool(lg.min() <= QUIEBRA),
            'minimo_pct': round(float(np.expm1(lg.min())) * 100, 1),
            'peor_semana_pct': round(float(np.expm1(sem.min())) * 100, 1) if len(sem) else None,
            'semanas_positivas_pct': round(float((sem > 0).mean()) * 100, 1) if len(sem) else None,
            'por_ano_pct': {str(a): round(math.expm1(v) * 100, 1) for a, v in sorted(anos.items())}}


def linea_contra_funding(Mu, Ru, Fu, hora, i_btc, coste, t, ini2, ini_todo, fin, nombres):
    """La línea del alumno «Contra el funding (1 día), todo en 1 moneda ×5» y sus vecinas."""
    filas = []
    for a in (24, 168):
        e = {'senal': 'funding_contra', 'a': a, 'forma': 'signo', 'modo': 'serie', 'lado': 'ambos', 'filtro': 'ninguno', 'cada': 1}
        for conc in (None, 3, 1):
            obj = objetivo(e, Mu, i_btc) if conc is None else objetivo_concentrado(e, Mu, i_btc, conc, nombres)
            r, g = simular(obj, Ru, Fu, hora, 1, coste, BANDA)
            for R in ((1, 3) if conc is None else (1, 3, 5, 10)):
                filas.append({'idea': 'Contra el funding (%s)' % ('1 día' if a == 24 else '1 semana'), 'concentracion': conc or 'repartida', 'riesgo': R,
                              'dos_anos': ficha(r, t, ini2, fin, R), 'toda_la_historia': ficha(r, t, ini_todo, fin, R),
                              'giro_anual': round(float(g[ini2:fin].sum()) * 8760 / max(fin - ini2, 1), 1)})
    return filas


def sugeridas(specs, tabla, Mu, Ru, Fu, hora, i_btc, coste, t, ini, ini_todo, fin, n=3, riesgo=5, pbos=None):
    """Las mejores variantes de la línea «contra el funding» que aprueban con ×5: para que la zona de prácticas las pruebe
    en vivo en el grupo arriesgado. Primero las que tampoco habrían quebrado en toda la historia; sin repetir la misma
    combinación de plazo, modo, lado, filtro y reajuste (la forma casi no cambia nada en esta señal)."""
    if pbos is not None and (pbos.get('contra_funding_x%d' % riesgo) or {}).get('pbo') is not None and pbos['contra_funding_x%d' % riesgo]['pbo'] >= PBO_MAX:
        return []  # la selección dentro de la línea está sobreajustada: no se sugiere
    i = RIESGOS.index(riesgo)
    cands = []
    for e in specs:
        if e['senal'] != 'funding_contra':
            continue
        v = tabla.get(ident(e))
        if v and (v[0] >> i) & 1:
            cands.append((v[1 + i], e))
    cands.sort(key=lambda x: -x[0])
    vistas, out = set(), []
    for _, e in cands:
        clave = (e['a'], e['modo'], e['lado'], e['filtro'], e['cada'])
        if clave in vistas:
            continue
        vistas.add(clave)
        r, _, _ = correr(e, Mu, Ru, Fu, hora, i_btc, coste)
        dos, todo = ficha(r, t, ini, fin, riesgo), ficha(r, t, ini_todo, fin, riesgo)
        out.append({'ident': ident(e), 'spec': {k: e[k] for k in ('senal', 'a', 'b', 'forma', 'k', 'modo', 'lado', 'filtro', 'cada') if k in e},
                    'riesgo': riesgo, 'conc': None, 'dos_anos': dos, 'toda_la_historia': todo,
                    'motivo': 'Línea contra el funding (la pidió Catalina): variante repartida que aprueba con ×%d' % riesgo})
        if len(out) >= 3 * n:
            break
    out.sort(key=lambda x: (x['toda_la_historia'].get('quiebra', True), -x['dos_anos'].get('rent_pct', -100)))
    return out[:n]


def ambiciosas(specs, tabla, Mu, Ru, Fu, hora, i_btc, coste, t, ini, ini_todo, fin, cuantas=((10, 3), (5, 2)), pbos=None):
    """Las ideas más ambiciosas que aprueban: las de mejor resultado en los 2 años con ×10 y con ×5 (repartidas), cada
    una de una familia distinta (señal, plazos y modo). Elegidas mirando atrás entre todas: en vivo rendirán menos. Con
    su ficha (caída, peor semana, año a año) para saber lo que habría costado aguantarlas."""
    familias, out = set(), []
    for riesgo, n in cuantas:
        if pbos is not None and (pbos.get('x%d' % riesgo) or {}).get('pbo') is not None and pbos['x%d' % riesgo]['pbo'] >= PBO_MAX:
            continue  # elegir la mejor con este riesgo está sobreajustado: no se sugiere ninguna
        i = RIESGOS.index(riesgo)
        cands = []
        for e in specs:
            v = tabla.get(ident(e))
            if v and (v[0] >> i) & 1:
                cands.append((v[1 + i], e))
        cands.sort(key=lambda x: -x[0])
        hechas = 0
        for _, e in cands:
            fam = (e['senal'], e.get('a'), e.get('b'), e['modo'])
            if fam in familias:
                continue
            familias.add(fam)
            r, _, _ = correr(e, Mu, Ru, Fu, hora, i_btc, coste)
            out.append({'ident': ident(e), 'spec': {k: e[k] for k in ('senal', 'a', 'b', 'forma', 'k', 'modo', 'lado', 'filtro', 'cada') if k in e},
                        'riesgo': riesgo, 'conc': None, 'dos_anos': ficha(r, t, ini, fin, riesgo), 'toda_la_historia': ficha(r, t, ini_todo, fin, riesgo),
                        'motivo': 'De las más ambiciosas que aprueban con ×%d (elegida mirando atrás entre todas; la pidió Catalina)' % riesgo})
            hechas += 1
            if hechas >= n:
                break
    return out


def examinar(panel, dias=730, limite=0, con_concentrados=True, propuestas=None, anterior=None):
    generado = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    M = memoria(panel)
    R, Fsig, hora = preparar(panel)
    Rlo_t, Rhi_t, hay_t = extremos(panel, R)
    monedas = panel['monedas']
    cols = [monedas.index(m) for m in MONEDAS_SERVIDOR if m in monedas]
    if 'BTC' not in [monedas[c] for c in cols]:
        raise SystemExit('Falta BTC en el panel')
    Mu = {'lp': M['lp'][:, cols], 'ema': {s: v[:, cols] for s, v in M['ema'].items()}, 'sig': M['sig'][:, cols],
          'fe24': M['fe24'][:, cols], 'fe168': M['fe168'][:, cols], 'lista': M['lista'][:, cols]}
    Ru, Fu = R[:, cols], Fsig[:, cols]
    Rlo, Rhi = Rlo_t[:, cols], Rhi_t[:, cols]
    nombres = [monedas[c] for c in cols]
    i_btc = nombres.index('BTC')
    t = panel['t']
    fin = len(t) - 1  # la última hora no tiene la siguiente
    ini = int(np.searchsorted(t, t[fin] - dias * 24 * H))
    coste = COMISION + DESLIZAMIENTO
    # cobertura del máximo y el mínimo: parte de las horas de la ventana con precio (al empezar y al acabar) que los tienen
    Pw = np.asarray(panel['P'], dtype=np.float64)[:, cols]
    con_precio = np.isfinite(Pw[ini:fin]) & np.isfinite(Pw[ini + 1:fin + 1])
    hay_w = hay_t[ini:fin][:, cols]
    cobertura = float(hay_w[con_precio].mean()) if con_precio.any() else 0.0
    cobertura_moneda = {nm: round(float(hay_w[con_precio[:, jj], jj].mean()), 4) for jj, nm in enumerate(nombres) if con_precio[:, jj].sum() >= 24 * 30}
    horas_h = {h: ((hora - h) % 24).astype(np.int64) for h in HORAS_REAJUSTE}  # con la hora desplazada, «cada 24» cae a las h UTC
    specs = gramatica()
    if limite:
        specs = specs[:limite]

    def pasar(obj, cada, riesgos_ext):
        """Nota a cada hora de reajuste (solo las 00:00 si reajusta cada hora): {h: (máscara, resultados, quiebra dentro)}."""
        out, r0 = {}, None
        for h in (HORAS_REAJUSTE if cada == 24 else (0,)):
            r, rlo, rhi, _ = simular_extremos(obj, Ru, Rlo, Rhi, Fu, horas_h[h], cada, coste, BANDA)
            m, rents = nota(r[ini:fin])
            out[h] = (m, rents, quiebra_dentro(r[ini:fin], rlo[ini:fin], rhi[ini:fin], riesgos_ext))
            if h == 0:
                r0 = r
        return r0, out

    info = {}                            # ident: {'cada', 'conc', 'h': {hora: (máscara, resultados %, quiebra dentro)}}
    blq = {rg: [] for rg in RIESGOS}     # crecimiento por bloques de cada idea repartida, para la PBO
    elig = {rg: [] for rg in RIESGOS}    # si aprueba con ese riesgo (la PBO se mide entre las que se pueden elegir)
    es_cf = []                           # si es de la línea contra el funding
    series = []                          # (ident, rendimientos diarios con ×1) para las familias de serie
    dlog = {R: {} for R in RONDA_RIESGOS}  # crecimiento diario de cada idea repartida con ×1 y ×10, para la prueba de la ronda
    for e in specs:
        k, cada = ident(e), int(e['cada'])
        r, info_h = pasar(objetivo(e, Mu, i_btc), cada, RIESGOS_EXTREMOS)
        info[k] = {'cada': cada, 'conc': False, 'h': info_h}
        series.append((k, diaria(r[ini:fin])))
        for R in RONDA_RIESGOS:
            dlog[R][k] = crecimiento_diario(r[ini:fin], R)
        for rg in RIESGOS:
            blq[rg].append(bloques(r[ini:fin], rg))
        es_cf.append(e['senal'] == 'funding_contra')
        if con_concentrados:
            for conc in (1, 3):
                rc, info_c = pasar(objetivo_concentrado(e, Mu, i_btc, conc, nombres), cada, RIESGOS)
                info[k + '_c%d' % conc] = {'cada': cada, 'conc': True, 'h': info_c}
                series.append((k + '_c%d' % conc, diaria(rc[ini:fin])))

    # hora del reajuste (propuesta 1 del 13-12-2026): de las que aprueban a las 00:00, cuántas aprueban a las 4 horas
    def medir_horas(conc):
        tot, ok = [0] * len(RIESGOS), [0] * len(RIESGOS)
        for v in info.values():
            if v['conc'] != conc or v['cada'] != 24:
                continue
            for i in range(len(RIESGOS)):
                if (v['h'][0][0] >> i) & 1:
                    tot[i] += 1
                    ok[i] += int(all((v['h'][h][0] >> i) & 1 for h in HORAS_REAJUSTE))
        parte = lambda a, b: round(a / b, 4) if b else None
        return {'aprobadas': sum(tot), 'aprueban_las_4': sum(ok), 'parte': parte(sum(ok), sum(tot)),
                'por_riesgo': {'x%d' % R: {'aprobadas': tot[i], 'aprueban_las_4': ok[i], 'parte': parte(ok[i], tot[i])} for i, R in enumerate(RIESGOS)}}
    ant = leer_decisiones(anterior)
    # solo decide una tabla con la ventana entera y con la historia de Binance (sin ella, el panel es de ~208 días de
    # Hyperliquid y su decisión se heredaría para siempre)
    reg = panel.get('registro') or {}
    completa = (fin - ini) >= dias * 24 * 0.99 and not reg.get('binance_bloqueado')
    incompleta = 'no decide: tabla incompleta (%d horas de %d en la ventana%s)' % (fin - ini, dias * 24, '; Binance bloqueado' if reg.get('binance_bloqueado') else '')

    def decidir(fija, previa, medible, valor, por_que_no):
        """«Desde entonces»: fija a mano > la decisión de una tabla anterior > la medición de esta tabla > sin decidir."""
        if fija is not None:
            return bool(fija), {'origen': 'fija', 'desde': previa[1] if previa else None}, 'fija a mano en lab/examen.py'
        if previa is not None:
            return previa[0], {'origen': 'anterior', 'desde': previa[1]}, 'decidida en la tabla del %s (primera medición); esta la hereda' % previa[1]
        if medible:
            return bool(valor), {'origen': 'medicion', 'desde': generado}, 'esta tabla (primera medición)'
        return False, {'origen': 'sin_decidir', 'desde': None}, por_que_no

    # decide la suma de repartidas y concentradas («todas las ideas con reajuste diario que hoy aprueban, con cada riesgo»)
    med_h, med_hc = medir_horas(False), medir_horas(True)
    tot_h, ok_h = med_h['aprobadas'] + med_hc['aprobadas'], med_h['aprueban_las_4'] + med_hc['aprueban_las_4']
    med_ht = {'aprobadas': tot_h, 'aprueban_las_4': ok_h, 'parte': round(ok_h / tot_h, 4) if tot_h else None}
    aplicar_h, decision_h, decide_h = decidir(REGLA_HORAS, ant['hora'], completa and tot_h > 0, bajo_umbral(ok_h, tot_h),
                                              incompleta if not completa else 'no decide: no hay ideas con reajuste diario que aprueben')

    # mínimo y máximo de cada hora (propuesta 1 del 6-12-2026): de las que aprueban, cuántas quiebran dentro de alguna hora
    def medir_extremos(conc, riesgos):
        out = {}
        for i, R in enumerate(RIESGOS):
            if R not in riesgos:
                continue
            apr = caen = 0
            for v in info.values():
                if v['conc'] == conc and (v['h'][0][0] >> i) & 1:
                    apr += 1
                    caen += (v['h'][0][2] >> i) & 1
            out['x%d' % R] = {'aprobadas': apr, 'pasan_a_suspender': caen}
        return out
    med_e, med_ec = medir_extremos(False, RIESGOS_EXTREMOS), medir_extremos(True, RIESGOS)
    # «ninguna idea ×5 o ×10»: repartidas y concentradas con ×5 y ×10
    caen_5_10 = sum(v['pasan_a_suspender'] for v in med_e.values()) + sum(med_ec['x%d' % R]['pasan_a_suspender'] for R in RIESGOS_EXTREMOS)
    cob_min = min(cobertura_moneda.values()) if cobertura_moneda else 0.0
    datos_ok = cobertura >= COBERTURA_MIN and cob_min >= COBERTURA_MONEDA_MIN
    aplicar_e, decision_e, decide_e = decidir(REGLA_EXTREMOS, ant['extremos'], completa and datos_ok, caen_5_10 >= 1,
                                              incompleta if not completa else 'no decide: hay máximo y mínimo en el %.1f %% de las horas (hace falta el %d %%) y en el %.1f %% de la moneda que menos (hace falta el %d %%)' % (
                                                  cobertura * 100, COBERTURA_MIN * 100, cob_min * 100, COBERTURA_MONEDA_MIN * 100))

    def final(v):
        """Máscara con las reglas que se aplican: con la de la hora, tiene que aprobar a las 4; con la de los extremos (×5,
        ×10 y concentrados), además sin quebrar dentro de ninguna hora, a ninguna de esas horas."""
        horas = list(v['h']) if aplicar_h else [0]
        m = 0
        for i, R in enumerate(RIESGOS):
            ok = all((v['h'][h][0] >> i) & 1 for h in horas)
            if ok and aplicar_e and (v['conc'] or R in RIESGOS_EXTREMOS):
                ok = not any((v['h'][h][2] >> i) & 1 for h in horas)
            if ok:
                m |= 1 << i
        return m

    tabla = {}
    aprueban, aprueban_c = [0] * len(RIESGOS), [0] * len(RIESGOS)
    antes, antes_c = [0] * len(RIESGOS), [0] * len(RIESGOS)   # sin las dos reglas (como hasta el 28-12-2026)
    elig0 = {rg: [] for rg in RIESGOS}                        # lo mismo que elig, sin las reglas
    for k, v in info.items():
        mask, m0 = final(v), v['h'][0][0]
        tabla[k] = [mask] + list(v['h'][0][1])
        for i, rg in enumerate(RIESGOS):
            if v['conc']:
                aprueban_c[i] += (mask >> i) & 1
                antes_c[i] += (m0 >> i) & 1
            else:
                aprueban[i] += (mask >> i) & 1
                antes[i] += (m0 >> i) & 1
                elig[rg].append(bool((mask >> i) & 1))
                elig0[rg].append(bool((m0 >> i) & 1))
    # peor hora de cada idea con reajuste diario que aprueba a las 00:00 con algún riesgo, con cada riesgo (a igualdad, la primera)
    peor = {}
    for k, v in info.items():
        if v['cada'] == 24 and v['h'][0][0]:
            hs = [min(HORAS_REAJUSTE, key=lambda x: (v['h'][x][1][i], x)) for i in range(len(RIESGOS))]
            peor[k] = hs + [v['h'][h][1][i] for i, h in enumerate(hs)]
    # ¿elige algo la ronda? (propuesta 2 del 6-12-2026): entre las repartidas que aprueban (con las reglas de esta tabla)
    n_dias = min((len(v) for d_ in dlog.values() for v in d_.values()), default=0)
    fechas = fechas_ronda(n_dias)
    med_r, todas3 = {}, []
    for R in RONDA_RIESGOS:
        i = RIESGOS.index(R)
        ids = [k for k, v in info.items() if not v['conc'] and (tabla[k][0] >> i) & 1]
        cor = ronda_elige(np.array([dlog[R][k][-n_dias:] for k in ids]) if ids else np.zeros((0, n_dias)), fechas)
        todas3 += cor[RONDA_DIAS[0]]
        med_r['x%d' % R] = {'ideas': len(ids), **{'dias_%d' % kd: {'media': round(float(np.mean(c)), 4) if c else None, 'desviacion': round(float(np.std(c)), 4) if c else None,
                                                                     'positivas_pct': round(100 * float(np.mean(np.array(c) > 0)), 1) if c else None, 'fechas': len(c)}
                                                    for kd, c in cor.items()}}
    media3 = float(np.mean(todas3)) if todas3 else None
    ruido, decision_r, decide_r = decidir(REGLA_RONDA, ant['ronda'], completa and media3 is not None, media3 is not None and media3 < RONDA_UMBRAL,
                                          incompleta if not completa else 'no decide: no hay fechas o ideas con que medir')
    if decision_r['origen'] == 'sin_decidir':
        ruido = None   # sin decidir no es «no es ruido»: el servidor tiene que mirar decision.origen
    del dlog
    # familia de serie de cada idea (riesgo aparte: con ×2 la serie es la de ×1 multiplicada), al final de su fila
    fams = familias_de_serie(series)
    for k in tabla:
        tabla[k].append(fams.get(k))
    n_fams = len({v for v in fams.values() if v is not None})
    lista = Mu['lista'].sum(axis=1)
    ini_todo = int(np.argmax(lista >= 5))
    linea = linea_contra_funding(Mu, Ru, Fu, hora, i_btc, coste, t, ini, ini_todo, fin, nombres)
    # PBO entre las ideas que se pueden elegir con cada riesgo (las que aprueban): elegir «la mejor» de esas tiene que
    # superar a la mediana de esas, no a la de todas (con mucho riesgo, la mayoría pierde y la mediana es fácil de batir)
    def pbos_de(el):
        out = {}
        for rg in RIESGOS:
            B, ok = np.array(blq[rg]), np.array(el[rg], dtype=bool)
            out['x%d' % rg] = pbo(B[ok]) if ok.any() else pbo(B[:0])
        for rg in (5,):
            B, ok = np.array(blq[rg]), np.array(el[rg], dtype=bool) & np.array(es_cf, dtype=bool)
            out['contra_funding_x%d' % rg] = pbo(B[ok]) if ok.any() else pbo(B[:0])
        return out

    def elegir(tab, pb):
        return (investigacion(props, tab, Mu, Ru, Fu, hora, i_btc, coste, t, ini, ini_todo, fin)
                + ambiciosas(specs, tab, Mu, Ru, Fu, hora, i_btc, coste, t, ini, ini_todo, fin, pbos=pb)
                + sugeridas(specs, tab, Mu, Ru, Fu, hora, i_btc, coste, t, ini, ini_todo, fin, pbos=pb))

    def por_hora(x):
        v = info.get(x['ident'])
        return {str(h): v['h'][h][1][RIESGOS.index(x['riesgo'])] for h in HORAS_REAJUSTE} if v and v['cada'] == 24 else None

    pbos = pbos_de(elig)
    props = leer_propuestas(propuestas)
    sug = elegir(tabla, pbos)
    # resultado de 2 años a cada hora de reajuste: de las sugeridas (con su riesgo) y de las propuestas del comité
    for x in sug:
        ph = por_hora(x)
        if ph:
            x['por_hora'] = ph
    # y de las que habría sugerido la tabla sin las reglas (las que las reglas quitan no salen en «sugeridas»)
    sug_sin = None
    if aplicar_h or aplicar_e:
        tabla0 = {k: [v['h'][0][0]] + list(v['h'][0][1]) for k, v in info.items()}
        quedan = {(x['ident'], x['riesgo']) for x in sug}
        sug_sin = [{'ident': x['ident'], 'riesgo': x['riesgo'], 'origen': x.get('origen', 'laboratorio'), 'dos_anos_pct': (x.get('dos_anos') or {}).get('rent_pct'),
                    'por_hora': por_hora(x), 'sigue_sugerida': (x['ident'], x['riesgo']) in quedan} for x in elegir(tabla0, pbos_de(elig0))]
    props_h = []
    for p in props:
        k = ident(p['spec'])
        v = info.get(k)
        if v:
            props_h.append({'id': p['id'], 'ident': k,
                            'resultado_pct': {str(h): {'x%d' % R: v['h'][h][1][RIESGOS.index(R)] for R in p['riesgos']} for h in v['h']},
                            'aprueba_a_las': {'x%d' % R: [h for h in v['h'] if (v['h'][h][0] >> RIESGOS.index(R)) & 1] for R in p['riesgos']}})
    regla = 'Aprueba con un riesgo si en la ventana no pierde dinero y nunca baja de la mitad (quiebra).'
    if aplicar_h:
        regla += ' Con reajuste diario, tiene que aprobar reajustando a las 00:00, 06:00, 12:00 y 18:00 UTC.'
    if aplicar_e:
        regla += ' Con ×5, ×10 o concentrada, tampoco puede quedarse con la mitad dentro de ninguna hora (todas las monedas en su mínimo o en su máximo de la hora).'
    cuenta = lambda xs: {('x%d' % R): n for R, n in zip(RIESGOS, xs)}
    f = lambda ms: dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime('%Y-%m-%d')
    return {
        'generado': generado, 'version': 1,
        'aviso': 'Investigación en papel: resultados pasados con costes estimados; aprobar no garantiza nada.',
        'regla': regla,
        'ventana': {'desde': f(int(t[ini])), 'hasta': f(int(t[fin])), 'dias': dias, 'horas': int(fin - ini)},
        'universo': [monedas[c] for c in cols], 'coste_por_giro_pct': round(coste * 100, 4), 'riesgos': RIESGOS,
        'formato': 'ident: [máscara de riesgos aprobados (bit i = riesgos[i]), resultado % con ×1, ×2, ×3, ×5, ×10, familia de serie]',
        'familias_de_serie': {'umbral_correlacion': CLON_CORR, 'familias': n_fams, 'ideas': len(fams), 'planas': sum(1 for v in fams.values() if v is None),
                              'explicacion': 'Dos ideas con una correlación de más de %.2f en sus rendimientos diarios de la ventana son la misma apuesta (propuesta 2 del comité de investigación, 29-11-2026): en la zona de prácticas no nace un alumno de una familia que ya tiene un vivo en su grupo, y los de una misma familia reparten un solo voto en el equipo. Agrupación por líder; las variantes de riesgo de una idea son de su misma familia.' % CLON_CORR},
        'resumen': {'ideas': len(tabla), 'aprueban': {('x%d' % R): n for R, n in zip(RIESGOS, aprueban)},
                    'aprueban_concentradas': {('x%d' % R): n for R, n in zip(RIESGOS, aprueban_c)},
                    'pbo': pbos, 'pbo_max': PBO_MAX, 'propuestas_investigacion': len(props),
                    'reglas': {'hora_reajuste': aplicar_h, 'extremos_hora': aplicar_e}},
        'reajuste_hora': {
            'registro': 'Comité de investigación, propuesta 1 del 13-12-2026, aprobada por la dirección el 28-12-2026 (un intento, sin variantes).',
            'horas_utc': list(HORAS_REAJUSTE), 'umbral': UMBRAL_HORAS,
            'medicion_total': med_ht, 'medicion': med_h, 'medicion_concentradas': med_hc if con_concentrados else None,
            'aplicada': aplicar_h, 'decision': decision_h, 'decidida': decide_h, 'sugeridas_sin_reglas': sug_sin,
            'aprueban_sin_reglas': cuenta(antes), 'aprueban_concentradas_sin_reglas': cuenta(antes_c),
            'explicacion': 'Las ideas con reajuste diario se reajustan siempre a las 00:00 UTC. Aquí se repite su examen de 2 años reajustando a las 06:00, a las 12:00 y a las 18:00 UTC. medicion_total: de todas las ideas con reajuste diario que aprueban a las 00:00 (repartidas y concentradas, contando cada riesgo), cuántas aprueban a las 4 horas; es la que decide (medicion y medicion_concentradas, por separado). Si es menor que el umbral, desde entonces una idea con reajuste diario solo aprueba si aprueba a las 4. La decisión la toma la primera tabla que lo mide y las siguientes la heredan (decision.desde). Las filas de «ideas» siguen dando el resultado reajustando a las 00:00; la peor hora va en peor_hora. sugeridas_sin_reglas: las que habría sugerido la tabla sin las reglas, con su resultado a cada hora (sigue_sugerida: si sigue en «sugeridas»).',
            'peor_hora_formato': 'ident: [hora UTC del peor resultado con ×1, ×2, ×3, ×5, ×10 (a igualdad, la primera), resultado % a esa hora con ×1, ×2, ×3, ×5, ×10]; solo las ideas con reajuste diario que aprueban a las 00:00 con algún riesgo',
            'peor_hora': peor, 'propuestas': props_h},
        'extremos_hora': {
            'registro': 'Comité de investigación, propuesta 1 del 6-12-2026, aprobada por la dirección el 28-12-2026 (un intento, sin variantes).',
            'cobertura': round(cobertura, 4), 'cobertura_min': COBERTURA_MIN, 'cobertura_por_moneda': cobertura_moneda, 'cobertura_moneda_min': COBERTURA_MONEDA_MIN,
            'medicion': med_e, 'medicion_concentradas': med_ec if con_concentrados else None,
            'pasan_a_suspender_x5_x10': caen_5_10, 'aplicada': aplicar_e, 'decision': decision_e, 'decidida': decide_e,
            'explicacion': 'Cada hora, la cartera de esa hora se valora dos veces más: con todas las monedas en su mínimo de la hora y con todas en su máximo (velas de 1 h; con el coste del reajuste y sin el funding, que se paga al final). Si en el peor de los dos casos se queda con la mitad o menos, quiebra en esa hora. medicion: de las que aprueban con el cierre de la hora, cuántas pasan a suspender (repartidas con ×5 y ×10; concentradas con todos los riesgos). Si alguna idea ×5 o ×10 (repartida o concentrada: pasan_a_suspender_x5_x10) pasa de aprobar a suspender, el examen lo aplica desde entonces a los ×5, los ×10 y los concentrados. La decisión la toma la primera tabla que lo mide con datos suficientes y las siguientes la heredan (decision.desde). cobertura: parte de las horas de la ventana con precio que tienen máximo y mínimo, en total y por moneda (donde faltan, se usa el cierre); por debajo de los mínimos, no decide.'},
        'ronda': {
            'registro': 'Comité de investigación, propuesta 2 del 6-12-2026, aprobada por la dirección el 28-12-2026 (un intento, sin variantes).',
            'riesgos': list(RONDA_RIESGOS), 'dias_atras': list(RONDA_DIAS), 'dias_adelante': RONDA_ADELANTE, 'fechas': len(fechas), 'semilla': RONDA_SEMILLA,
            'umbral': RONDA_UMBRAL, 'medicion': med_r, 'media_3_dias': round(media3, 4) if media3 is not None else None,
            'ruido': ruido, 'decision': decision_r, 'decidida': decide_r,
            'si_es_ruido': 'Cambio del servidor (pasa por el auditor): (a) las ideas con origen «investigación» solo salen por quiebra o por su propia regla registrada, no por la ronda; (b) para la puerta y la graduación, los intentos se cuentan por apuestas distintas que han existido (familias de serie), no por nacimientos. La ronda sigue rotando plazas para explorar, pero se presenta como rotación, no como selección. Si no es ruido, todo sigue como está.',
            'explicacion': 'Con las series diarias de los 2 años del examen de las ideas repartidas que aprueban con ×1 y con ×10 (con las reglas de esta tabla), en fechas al azar con al menos 9 días antes y 90 después: en cada fecha, la correlación de rangos (Spearman) entre lo ganado en los 3, 6 y 9 días anteriores y lo ganado en los 90 siguientes. media_3_dias: la media de las correlaciones a 3 días de ×1 y ×10 juntas; si es menor que el umbral, la ronda (que retira a los peores tras 72 h) no elige nada: es ruido. Lo decide la primera tabla completa que lo mide; las siguientes lo heredan (decision.desde). Sin decidir, ruido es null. No cambia las máscaras de la tabla. Ojo: como «aprobar» se mira con toda la ventana, que incluye los 90 días siguientes de cada fecha, la cifra sale un poco más baja de lo que sería (en ideas sin ventaja, unos 0,015 menos; más prudente, como la PBO).'},
        'pbo_explicacion': 'Probabilidad de sobreajuste (CSCV con %d bloques), entre las ideas que aprueban con cada riesgo: de cada 100 veces que se elige la mejor mirando la mitad de la ventana, cuántas queda por debajo de la mediana de esas en la otra mitad. Con 0,5 o más, elegir «la mejor» es casi azar y no se sugiere. Ojo: como «aprobar» se mira con toda la ventana, la cifra sale algo más alta de lo que sería (más prudente). pierde_fuera: cuántas veces la elegida pierde dinero en la otra mitad.' % BLOQUES,
        'linea_contra_funding': {'toda_la_historia_desde': f(int(t[ini_todo])), 'filas': linea,
                                 'explicacion': 'Contra el funding: vende donde los compradores pagan mucho y compra donde pagan los vendedores (media de 1 día o de 1 semana). Concentrada: todo en las 1 o 3 monedas con el funding más extremo, sin ajustar por volatilidad, como los alumnos arriesgados.'},
        'sugeridas': sug,
        'ideas': tabla,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--panel', default='datos/panel.npz')
    ap.add_argument('--salida', default='/tmp/res/examen.json')
    ap.add_argument('--dias', type=int, default=730)
    ap.add_argument('--limite', type=int, default=0)
    ap.add_argument('--propuestas', default=os.path.join('..', 'investigacion', 'propuestas.json'))
    ap.add_argument('--anterior', default=os.path.join('..', 'resultados', 'examen.json'), help='la última tabla publicada: de ella se heredan las reglas ya decididas')
    a = ap.parse_args()
    t0 = time.time()
    r = examinar(cargar_panel(a.panel), a.dias, a.limite, propuestas=a.propuestas, anterior=a.anterior)
    os.makedirs(os.path.dirname(a.salida) or '.', exist_ok=True)
    with open(a.salida, 'w') as f:
        json.dump(r, f, ensure_ascii=False, separators=(',', ':'))
    print(json.dumps({'ventana': r['ventana'], 'resumen': r['resumen'], 'segundos': round(time.time() - t0, 1)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
