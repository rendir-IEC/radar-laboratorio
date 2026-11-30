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

Uso: python -m lab.examen --panel datos/panel.npz --salida /tmp/res/examen.json [--dias 730] [--propuestas ../investigacion/propuestas.json]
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
from .simular import correr, preparar, simular

RIESGOS = [1, 2, 3, 5, 10]
QUIEBRA = math.log(0.5)
BLOQUES = 16          # CSCV: la ventana en 16 bloques; se miran 8 y se comprueba en los otros 8
PBO_MAX = 0.5         # una selección con PBO de 0,5 o más se considera sobreajustada
CLON_CORR = 0.95      # comité de investigación (propuesta 2 del 29-11-2026): dos ideas cuya serie de la ventana tiene una
                      # correlación de más de 0,95 son la misma apuesta («familia de serie»)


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


def examinar(panel, dias=730, limite=0, con_concentrados=True, propuestas=None):
    M = memoria(panel)
    R, Fsig, hora = preparar(panel)
    monedas = panel['monedas']
    cols = [monedas.index(m) for m in MONEDAS_SERVIDOR if m in monedas]
    if 'BTC' not in [monedas[c] for c in cols]:
        raise SystemExit('Falta BTC en el panel')
    Mu = {'lp': M['lp'][:, cols], 'ema': {s: v[:, cols] for s, v in M['ema'].items()}, 'sig': M['sig'][:, cols],
          'fe24': M['fe24'][:, cols], 'fe168': M['fe168'][:, cols], 'lista': M['lista'][:, cols]}
    Ru, Fu = R[:, cols], Fsig[:, cols]
    nombres = [monedas[c] for c in cols]
    i_btc = nombres.index('BTC')
    t = panel['t']
    fin = len(t) - 1  # la última hora no tiene la siguiente
    ini = int(np.searchsorted(t, t[fin] - dias * 24 * H))
    coste = COMISION + DESLIZAMIENTO
    specs = gramatica()
    if limite:
        specs = specs[:limite]
    tabla, aprueban, aprueban_c = {}, [0] * len(RIESGOS), [0] * len(RIESGOS)
    blq = {rg: [] for rg in RIESGOS}     # crecimiento por bloques de cada idea repartida, para la PBO
    elig = {rg: [] for rg in RIESGOS}    # si aprueba con ese riesgo (la PBO se mide entre las que se pueden elegir)
    es_cf = []                           # si es de la línea contra el funding
    series = []                          # (ident, rendimientos diarios con ×1) para las familias de serie
    for e in specs:
        r, _, _ = correr(e, Mu, Ru, Fu, hora, i_btc, coste)
        series.append((ident(e), diaria(r[ini:fin])))
        for rg in RIESGOS:
            blq[rg].append(bloques(r[ini:fin], rg))
        es_cf.append(e['senal'] == 'funding_contra')
        mask, rents = nota(r[ini:fin])
        for i, rg in enumerate(RIESGOS):
            elig[rg].append(bool((mask >> i) & 1))
        tabla[ident(e)] = [mask] + rents
        for i in range(len(RIESGOS)):
            aprueban[i] += (mask >> i) & 1
        if con_concentrados:
            for conc in (1, 3):
                rc, _ = simular(objetivo_concentrado(e, Mu, i_btc, conc, nombres), Ru, Fu, hora, int(e["cada"]), coste, BANDA)
                mc, rentc = nota(rc[ini:fin])
                tabla[ident(e) + '_c%d' % conc] = [mc] + rentc
                series.append((ident(e) + '_c%d' % conc, diaria(rc[ini:fin])))
                for i in range(len(RIESGOS)):
                    aprueban_c[i] += (mc >> i) & 1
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
    pbos = {}
    for rg in RIESGOS:
        B, ok = np.array(blq[rg]), np.array(elig[rg], dtype=bool)
        pbos['x%d' % rg] = pbo(B[ok]) if ok.any() else pbo(B[:0])
    for rg in (5,):
        B, ok = np.array(blq[rg]), np.array(elig[rg], dtype=bool) & np.array(es_cf, dtype=bool)
        pbos['contra_funding_x%d' % rg] = pbo(B[ok]) if ok.any() else pbo(B[:0])
    props = leer_propuestas(propuestas)
    sug = (investigacion(props, tabla, Mu, Ru, Fu, hora, i_btc, coste, t, ini, ini_todo, fin)
           + ambiciosas(specs, tabla, Mu, Ru, Fu, hora, i_btc, coste, t, ini, ini_todo, fin, pbos=pbos)
           + sugeridas(specs, tabla, Mu, Ru, Fu, hora, i_btc, coste, t, ini, ini_todo, fin, pbos=pbos))
    f = lambda ms: dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime('%Y-%m-%d')
    return {
        'generado': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'version': 1,
        'aviso': 'Investigación en papel: resultados pasados con costes estimados; aprobar no garantiza nada.',
        'regla': 'Aprueba con un riesgo si en la ventana no pierde dinero y nunca baja de la mitad (quiebra).',
        'ventana': {'desde': f(int(t[ini])), 'hasta': f(int(t[fin])), 'dias': dias, 'horas': int(fin - ini)},
        'universo': [monedas[c] for c in cols], 'coste_por_giro_pct': round(coste * 100, 4), 'riesgos': RIESGOS,
        'formato': 'ident: [máscara de riesgos aprobados (bit i = riesgos[i]), resultado % con ×1, ×2, ×3, ×5, ×10, familia de serie]',
        'familias_de_serie': {'umbral_correlacion': CLON_CORR, 'familias': n_fams, 'ideas': len(fams), 'planas': sum(1 for v in fams.values() if v is None),
                              'explicacion': 'Dos ideas con una correlación de más de %.2f en sus rendimientos diarios de la ventana son la misma apuesta (propuesta 2 del comité de investigación, 29-11-2026): en la zona de prácticas no nace un alumno de una familia que ya tiene un vivo en su grupo, y los de una misma familia reparten un solo voto en el equipo. Agrupación por líder; las variantes de riesgo de una idea son de su misma familia.' % CLON_CORR},
        'resumen': {'ideas': len(tabla), 'aprueban': {('x%d' % R): n for R, n in zip(RIESGOS, aprueban)},
                    'aprueban_concentradas': {('x%d' % R): n for R, n in zip(RIESGOS, aprueban_c)},
                    'pbo': pbos, 'pbo_max': PBO_MAX, 'propuestas_investigacion': len(props)},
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
    a = ap.parse_args()
    t0 = time.time()
    r = examinar(cargar_panel(a.panel), a.dias, a.limite, propuestas=a.propuestas)
    os.makedirs(os.path.dirname(a.salida) or '.', exist_ok=True)
    with open(a.salida, 'w') as f:
        json.dump(r, f, ensure_ascii=False, separators=(',', ':'))
    print(json.dumps({'ventana': r['ventana'], 'resumen': r['resumen'], 'segundos': round(time.time() - t0, 1)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
