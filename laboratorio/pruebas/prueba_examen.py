"""Pruebas sin red del examen de entrada (lab/examen.py): la gramática es la del servidor (mismos identificadores,
y todo lo que puede nacer está en la tabla), la nota (no perder y no quebrar con cada riesgo) y el examen completo
sobre un panel sintético."""
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from lab import examen as ex  # noqa: E402
from lab.comun import MONEDAS_SERVIDOR  # noqa: E402
from lab.sintetico import panel_sintetico  # noqa: E402

fallos = 0


def check(ok, msg):
    global fallos
    print(('OK    ' if ok else 'FALLO ') + msg)
    if not ok:
        fallos += 1


G = ex.gramatica()
ids = [ex.ident(e) for e in G]
check(len(G) == 4608 and len(set(ids)) == len(G), 'la gramática de los alumnos: %d ideas distintas' % len(G))
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
    json.dump(G, f)
    ruta = f.name
r = subprocess.run(['node', os.path.join(os.path.dirname(__file__), 'gramatica_servidor.mjs'), ruta], capture_output=True, text=True)
os.unlink(ruta)
check(r.returncode == 0, 'el servidor lee las ideas' + ('' if r.returncode == 0 else ': ' + r.stderr[-400:]))
S = json.loads(r.stdout) if r.returncode == 0 else {'idents': [], 'validas': [], 'nacidas': []}
check(S['idents'] == ids, 'los mismos identificadores que el servidor (apLabIdent) en las %d' % len(ids))
check(all(S['validas']), 'el servidor las da todas por válidas')
fuera = set(S['nacidas']) - set(ids)
check(len(S['nacidas']) > 10000 and not fuera, 'todo lo que nace en el servidor tiene examen: %d nacidas, %d distintas, %d sin examen %s' % (
    len(S['nacidas']), len(set(S['nacidas'])), len(fuera), sorted(fuera)[:3]))

# la nota
m, rents = ex.nota(np.full(1000, 0.0001))
check(m == 0b11111 and rents[0] > 0, 'gana un poco cada hora: aprueba con todos los riesgos')
r = np.concatenate([np.full(10, -0.007), np.full(500, 0.0003)])  # cae un 7 % y se recupera de sobra
m, rents = ex.nota(r)
check(m & 1 and m & 2 and m & 4 and not (m >> 4) & 1, 'cae un 7 %% y se recupera: aprueba con ×1, ×2 y ×3; con ×10 quiebra (máscara %s, ×10 %s %%)' % (bin(m), rents[4]))
m, _ = ex.nota(np.full(500, -0.00001))
check(m == 0, 'pierde poco pero pierde: suspende con todos')
m, _ = ex.nota(np.array([]))
check(m == 0, 'sin horas no aprueba')

# examen completo en un panel sintético con algunas ideas
panel = panel_sintetico(MONEDAS_SERVIDOR[:8], horas=24 * 400, mundo='ruido', semilla=3)
res = ex.examinar(panel, dias=200, limite=40, con_concentrados=False)
check(len(res['ideas']) == 40 and all(len(v) == 7 for v in res['ideas'].values()), 'examen: 40 ideas con máscara, 5 resultados y su familia de serie')
fam = [v[6] for v in res['ideas'].values()]
check(all(x is None or (isinstance(x, int) and x >= 1) for x in fam) and res['familias_de_serie']['ideas'] == 40 and 1 <= res['familias_de_serie']['familias'] <= 40,
      'familias de serie: ids enteros desde 1 (o None si la serie es plana): %d familias para 40 ideas' % res['familias_de_serie']['familias'])
# familias por correlación: una serie y su doble son la misma; una independiente, otra; una plana, ninguna
rng_ = np.random.default_rng(3)
a_, b_ = rng_.normal(0, 1, 300), rng_.normal(0, 1, 300)
casi = a_ + rng_.normal(0, 0.1, 300)   # correlación ~0,995
medio = a_ + rng_.normal(0, 1.0, 300)  # correlación ~0,7
F = ex.familias_de_serie([('A', a_), ('A2', 2 * a_), ('B', b_), ('C', casi), ('D', medio), ('P', np.zeros(300)), ('V', np.zeros(0))])
check(F['A'] == F['A2'] == F['C'] and F['B'] != F['A'] and F['D'] not in (F['A'], F['B']) and F['P'] is None and F['V'] is None and sorted({F['A'], F['B'], F['D']}) == [1, 2, 3],
      'familias de serie: ×2 y casi iguales con la misma, independientes y medio parecidas aparte, planas sin familia')
check(len(ex.diaria(np.ones(50))) == 2 and float(ex.diaria(np.ones(50))[0]) == 24.0 and len(ex.diaria([])) == 0, 'rendimientos diarios: suma de 24 h, desde el final')
G_ = ex.familias_de_serie([('k%d' % i, rng_.normal(0, 1, 50)) for i in range(600)])
check(len(set(G_.values())) == 600, 'más de 256 líderes: la matriz crece sin errores')
check(res['ventana']['dias'] == 200 and 4700 <= res['ventana']['horas'] <= 4801, 'ventana de los últimos 200 días: %d horas' % res['ventana']['horas'])
check(set(res['ideas']) <= set(ids) and res['riesgos'] == [1, 2, 3, 5, 10], 'claves = identificadores del servidor')
check('NaN' not in json.dumps(res), 'sin NaN')
a1 = res['resumen']['aprueban']
check(a1['x1'] >= a1['x10'], 'aprueban más con ×1 (%d) que con ×10 (%d)' % (a1['x1'], a1['x10']))

# concentrados: el laboratorio mantiene hora a hora la misma cartera que un alumno concentrado del servidor
from lab.comun import BANDA, H  # noqa: E402
from lab.senales import memoria  # noqa: E402
from lab.simular import camino  # noqa: E402
T = 1300
tt = (1_700_000_000_000 // H + 3) * H + H * np.arange(T)
hora = ((tt // H) % 24).astype(np.int64)
monedas = ['BTC', 'ETH', 'SOL', 'XRP', 'DOGE', 'BNB']
rng = np.random.default_rng(5)
P = np.exp(np.cumsum(rng.normal(0, 0.01, (T, len(monedas))), axis=0)) * 50
F = rng.normal(1e-5, 4e-5, (T, len(monedas)))
P[1000:1003, 2] = np.nan
F[1000:1003, 2] = np.nan
P[:250, 5] = np.nan
F[:250, 5] = np.nan
casos = [(e, c) for e in [g for g in G if g['senal'] == 'funding_contra'][::7] + [G[i] for i in rng.choice(len(G), 12, replace=False)] for c in (1, 3)]
casos.append(({'senal': 'funding_contra', 'a': 24, 'forma': 'signo', 'modo': 'serie', 'lado': 'ambos', 'filtro': 'ninguno', 'cada': 1}, 1))
lista = lambda a: [None if not np.isfinite(x) else float(x) for x in a]
ent = {'t': tt.tolist(), 'P': {m: lista(P[:, j]) for j, m in enumerate(monedas)}, 'F': {m: lista(F[:, j]) for j, m in enumerate(monedas)}, 'casos': casos}
r = subprocess.run(['node', os.path.join(os.path.dirname(__file__), 'concentrado_servidor.mjs')], input=json.dumps(ent), capture_output=True, text=True)
check(r.returncode == 0, 'el servidor corre los alumnos concentrados' + ('' if r.returncode == 0 else ': ' + r.stderr[-400:]))
cam = json.loads(r.stdout) if r.returncode == 0 else []
M = memoria({'t': tt, 'P': P, 'Finfo': F})
peor, activas = 0.0, 0
for (e, c), cs in zip(casos, cam):
    lab = camino(ex.objetivo_concentrado(e, M, 0, c, monedas), hora, int(e['cada']), BANDA)
    srv = np.array([[(x or {}).get(m, 0.0) for m in monedas] for x in cs])
    d = np.abs(lab - srv).max(axis=1)
    if d.max() > 1e-9 and peor <= 1e-9:
        k = int(np.argmax(d > 1e-9))
        print('     primera diferencia:', ex.ident(e), 'c', c, 'hora', k, 'lab', np.round(lab[k], 4).tolist(), 'srv', np.round(srv[k], 4).tolist())
    peor = max(peor, float(np.abs(lab - srv).max()))
    activas += int((np.abs(lab).sum(axis=1) > 0).sum())
check(len(cam) == len(casos) and peor < 1e-9 and activas > 1000, 'concentrados: la misma cartera hora a hora que el servidor en %d casos (diferencia máxima %.1e; %d horas con posición)' % (len(casos), peor, activas))

# la línea contra el funding y los concentrados en el examen
res = ex.examinar(panel, dias=200, limite=12)
check(any(k.endswith('_c1') for k in res['ideas']) and len(res['ideas']) == 36, 'examen con concentrados: 12 ideas × (repartida, 3 monedas, 1 moneda)')
L = res['linea_contra_funding']['filas']
check(len(L) == 2 * (2 + 4 + 4) and all('dos_anos' in x and 'toda_la_historia' in x for x in L), 'la línea contra el funding: %d variantes con 2 años y toda la historia' % len(L))
x5 = [x for x in L if x['concentracion'] == 1 and x['riesgo'] == 5 and '1 día' in x['idea']][0]
check({'rent_pct', 'caida_max_pct', 'quiebra', 'peor_semana_pct', 'por_ano_pct'} <= set(x5['dos_anos']), 'la del alumno (1 día, 1 moneda, ×5): ' + json.dumps(x5['dos_anos'], ensure_ascii=False)[:160])
check('NaN' not in json.dumps(res), 'sin NaN (con concentrados)')
res2 = ex.examinar(panel, dias=200, limite=0, con_concentrados=False)
A = [x for x in res2['sugeridas'] if 'ambiciosas' in x['motivo']]
S = [x for x in res2['sugeridas'] if x['spec']['senal'] == 'funding_contra' and 'ambiciosas' not in x['motivo']]
check(len(S) <= 3 and all(x['riesgo'] == 5 and (res2['ideas'][x['ident']][0] >> 3) & 1 for x in S), 'sugeridas: hasta 3 variantes contra el funding que aprueban con ×5 (%d: %s)' % (len(S), ', '.join(x['ident'] for x in S)))
check(len({(x['spec']['a'], x['spec']['modo'], x['spec']['lado'], x['spec']['filtro'], x['spec']['cada']) for x in S}) == len(S), 'sin repetir la misma combinación')
i10, i5 = ex.RIESGOS.index(10), ex.RIESGOS.index(5)
a10 = [x for x in A if x['riesgo'] == 10]
ok10 = all((res2['ideas'][x['ident']][0] >> i10) & 1 for x in a10)
mejor10 = max((v[1 + i10] for v in res2['ideas'].values() if (v[0] >> i10) & 1), default=None)
check(len(A) <= 5 and ok10 and (not a10 or a10[0]['dos_anos']['rent_pct'] == round(mejor10, 1) or abs(res2['ideas'][a10[0]['ident']][1 + i10] - mejor10) < 1e-9), 'ambiciosas: %d, la primera es la mejor con ×10 (%s %%)' % (len(A), a10[0]['dos_anos']['rent_pct'] if a10 else '—'))
check(len({(x['spec']['senal'], x['spec'].get('a'), x['spec'].get('b'), x['spec']['modo']) for x in A}) == len(A) and all({'caida_max_pct', 'peor_semana_pct'} <= set(x['dos_anos']) for x in A), 'cada una de una familia distinta y con su caída y su peor semana')
check(res2['sugeridas'][:len(A)] == A, 'las ambiciosas van primero')

# --- probabilidad de sobreajuste (CSCV) y propuestas del comité de investigación (29-11-2026) ---
rng = np.random.default_rng(7)
ruido = rng.normal(0, 1, size=(60, 16))
p0 = ex.pbo(ruido)
check(p0['combinaciones'] == 12870 and 0.3 <= p0['pbo'] <= 0.7, 'PBO de 60 ideas al azar: %s (cerca de 0,5: elegir la mejor es azar)' % p0['pbo'])
buena = ruido.copy()
buena[0] += 3.0
p1 = ex.pbo(buena)
check(p1['pbo'] <= 0.02 and p1['puesto_medio'] > 0.9, 'PBO con una idea de verdad mejor: %s (puesto medio fuera de muestra %s)' % (p1['pbo'], p1['puesto_medio']))
check(ex.pbo(ruido[:1])['pbo'] is None, 'con una sola idea no hay selección que medir')
rr = rng.normal(0.0001, 0.01, 5000)
check(abs(ex.bloques(rr, 3).sum() - np.log(1 + 3 * rr[5000 - 5000 // 16 * 16:]).sum()) < 1e-9 and ex.bloques(rr, 3).shape == (16,), 'los 16 bloques suman el crecimiento total')
real = os.path.join(os.path.dirname(__file__), '..', '..', 'investigacion', 'propuestas.json')
P = ex.leer_propuestas(real)
check(len(P) == 1 and ex.ident(P[0]['spec']) == 'impulso_720_s_ser_lar_nf_h24' and P[0]['riesgos'] == [1, 2], 'lee la propuesta real del comité: %s' % [ex.ident(x['spec']) for x in P])
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
    json.dump({'version': 1, 'propuestas': [
        {'id': 'a', 'spec': {'senal': 'impulso', 'a': 720, 'forma': 'signo', 'modo': 'serie', 'lado': 'largos', 'filtro': 'ninguno', 'cada': 24}, 'riesgos': [1, 2, 7], 'fuente': 'x', 'motivo': 'y'},
        {'id': 'b', 'spec': {'senal': 'inventada', 'a': 5}, 'riesgos': [1]},
        {'id': 'c', 'spec': {'senal': 'cruce', 'a': 24, 'b': 168, 'forma': 'continua', 'k': 1.0, 'modo': 'seccion', 'lado': 'ambos', 'filtro': 'ninguno', 'cada': 24}, 'riesgos': [2]},
        {'id': 'd', 'spec': {'senal': 'impulso', 'a': 720, 'forma': 'signo', 'modo': 'serie', 'lado': 'largos', 'filtro': 'ninguno', 'cada': 24}, 'riesgos': [4]}]}, f)
    rprop = f.name
P2 = ex.leer_propuestas(rprop)
check([x['id'] for x in P2] == ['a', 'c'] and P2[0]['riesgos'] == [1, 2] and ex.ident(P2[1]['spec']) == 'cruce_24_168_c1_sec_amb_nf_h24', 'ignora ideas que no existen y riesgos que no están en el examen; k=1.0 vale como 1')
check(ex.leer_propuestas('/no/existe.json') == [] and ex.leer_propuestas(None) == [], 'sin archivo, sin propuestas')
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
    f.write('{"version": 1, "propuestas": [ {mal escrito')
    rmal = f.name
check(ex.leer_propuestas(rmal) == [], 'un archivo mal escrito se ignora sin parar el laboratorio')
os.unlink(rmal)
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
    tm = {'senal': 'impulso', 'a': 720, 'forma': 'signo', 'modo': 'serie', 'lado': 'largos', 'filtro': 'ninguno', 'cada': 24}
    json.dump({'version': 1, 'propuestas': [{'id': 'x', 'spec': tm, 'riesgos': [True, 1, 1, 2, '3', 2.0]}, {'id': 'y', 'spec': tm, 'riesgos': 5},
                                            {'id': 'z', 'spec': dict(tm, forma='continua', k=None), 'riesgos': [1]}, {'id': 'w', 'spec': dict(tm, forma='continua', k='abc'), 'riesgos': [1]}]}, f)
    rraro = f.name
PR_ = ex.leer_propuestas(rraro)
os.unlink(rraro)
check([x['id'] for x in PR_] == ['x'] and PR_[0]['riesgos'] == [1, 2], 'riesgos raros (true, repetidos, texto) y k vacía o mal escrita se descartan sin romper nada')
res3 = ex.examinar(panel, dias=200, limite=0, con_concentrados=False, propuestas=rprop)
os.unlink(rprop)
pb = res3['resumen']['pbo']
eleg10 = sum(1 for v in res3['ideas'].values() if (v[0] >> ex.RIESGOS.index(10)) & 1) - sum(1 for k, v in res3['ideas'].items() if k.endswith(('_c1', '_c3')) and (v[0] >> ex.RIESGOS.index(10)) & 1)
check(pb['x10']['ideas'] == eleg10 and all('pierde_fuera' in v for v in pb.values()), 'la PBO se mide entre las que aprueban con cada riesgo (×10: %d) y dice cuántas veces la elegida pierde fuera (%s)' % (eleg10, pb['x10']['pierde_fuera']))
check(set(pb) == {'x1', 'x2', 'x3', 'x5', 'x10', 'contra_funding_x5'} and all(v['pbo'] is None or 0 <= v['pbo'] <= 1 for v in pb.values()), 'el examen publica la PBO por riesgo: ' + ', '.join('%s %s' % (k, v['pbo']) for k, v in pb.items()))
inv = [x for x in res3['sugeridas'] if x.get('origen') == 'investigacion']
pasan = [(ex.ident(e['spec']), R) for e in P2 for R in e['riesgos'] if (res3['ideas'][ex.ident(e['spec'])][0] >> ex.RIESGOS.index(R)) & 1]
check([(x['ident'], x['riesgo']) for x in inv] == pasan and res3['sugeridas'][:len(inv)] == inv, 'las propuestas del comité que aprueban van primero (%d de 3 posibles: %s)' % (len(inv), pasan))
check(all(x['grupo'] == ('normal' if x['riesgo'] <= 3 else 'arriesgado') and 'Comité de investigación' in x['motivo'] for x in inv), 'con ×1–×3 van al grupo normal, y dicen de dónde vienen')
amb = [x for x in res3['sugeridas'] if 'ambiciosas' in x['motivo']]
check(all(pb['x%d' % x['riesgo']]['pbo'] is None or pb['x%d' % x['riesgo']]['pbo'] < ex.PBO_MAX for x in amb), 'no se sugiere ninguna ambiciosa de un riesgo sobreajustado (%d sugeridas)' % len(amb))
cfs = [x for x in res3['sugeridas'] if x.get('origen') != 'investigacion' and 'ambiciosas' not in x['motivo']]
check(not cfs or pb['contra_funding_x5']['pbo'] < ex.PBO_MAX, 'ni de la línea contra el funding si está sobreajustada')

# --- hora del reajuste (13-12-2026) y mínimo y máximo de cada hora (6-12-2026), aprobadas el 28-12-2026 ---
from lab.simular import extremos, preparar, simular, simular_extremos  # noqa: E402
rng = np.random.default_rng(11)
T2, N2 = 3000, 5
R2 = rng.normal(0, 0.01, (T2, N2))
Rlo2, Rhi2 = R2 - np.abs(rng.normal(0, 0.01, (T2, N2))), R2 + np.abs(rng.normal(0, 0.01, (T2, N2)))
F2 = rng.normal(1e-5, 1e-5, (T2, N2))
obj2 = np.clip(rng.normal(0, 0.15, (T2, N2)), -0.2, 0.2)
hora2 = (np.arange(T2) % 24).astype(np.int64)
for cada in (1, 24):
    a_, ga = simular(obj2, R2, F2, hora2, cada, 0.0007, 0.25)
    b_, blo, bhi, gb = simular_extremos(obj2, R2, Rlo2, Rhi2, F2, hora2, cada, 0.0007, 0.25)
    check(np.array_equal(a_, b_) and np.array_equal(ga, gb), 'simular_extremos da el mismo rendimiento que simular, bit a bit (reajuste cada %d h)' % cada)
_, _, _, g6 = simular_extremos(obj2, R2, Rlo2, Rhi2, F2, ((hora2 - 6) % 24).astype(np.int64), 24, 0.0007, 0.25)
check(set(np.unique(hora2[g6 > 0])) == {6}, 'con la hora desplazada, el reajuste diario cae a las 06:00 UTC (horas con giro: %s)' % sorted(set(np.unique(hora2[g6 > 0]).tolist())))
r_ = np.full(100, 0.0002)
lo_ = r_.copy()
lo_[50] = -0.08    # dentro de la hora 50, un 8 % en contra; al cierre, nada
q = ex.quiebra_dentro(r_, lo_, r_)
check(q == 1 << ex.RIESGOS.index(10), 'un 8 %% en contra dentro de una hora: quiebra con ×10 y no con ×5 ni menos (máscara %s)' % bin(q))
check(ex.quiebra_dentro(r_, r_, lo_) == q, 'da igual que el peor caso sea el mínimo o el máximo')
check(ex.quiebra_dentro(r_, lo_, r_, riesgos=(5,)) == 0 and ex.quiebra_dentro([], [], []) == 0, 'solo mira los riesgos que se le piden; sin horas, nada')
r2_ = np.concatenate([np.full(10, -0.012), np.zeros(5)])   # con ×5 ya ha perdido casi la mitad al cierre (−46 %)
lo2_ = r2_.copy()
lo2_[12] = -0.03
check((ex.quiebra_dentro(r2_, lo2_, r2_) >> ex.RIESGOS.index(5)) & 1 and float(np.cumsum(np.log(1 + 5 * r2_)).min()) > ex.QUIEBRA and not (ex.quiebra_dentro(r2_[10:], lo2_[10:], r2_[10:]) >> ex.RIESGOS.index(5)) & 1,
      'cuenta lo que ya se había perdido antes de la hora: al cierre nunca baja de la mitad, dentro de la hora sí (sin las pérdidas de antes, no)')
pp = {'P': np.array([[100.0], [101.0], [99.0], [np.nan], [100.0]]), 'Hi': np.array([[100.5], [103.0], [101.0], [np.nan], [100.0]]),
      'Lo': np.array([[99.5], [97.0], [98.0], [np.nan], [99.0]])}
Rp = np.zeros((5, 1))
Rp[:2, 0] = [0.01, 99 / 101 - 1]
lo_p, hi_p, hay_p = extremos(pp, Rp)
check(abs(lo_p[0, 0] - (97 / 100 - 1)) < 1e-12 and abs(hi_p[0, 0] - 0.03) < 1e-12 and hay_p[0, 0] and hay_p[1, 0] and not hay_p[2, 0] and not hay_p[3, 0] and not hay_p[4, 0],
      'extremos: de un cierre al mínimo y al máximo de la vela siguiente; sin precio o sin vela, el cierre')
check(bool((lo_p <= Rp + 1e-15).all() and (hi_p >= Rp - 1e-15).all()), 'el mínimo nunca rinde más que el cierre, ni el máximo menos')
lo_n, hi_n, hay_n = extremos({'P': pp['P']}, Rp)
check(np.array_equal(lo_n, Rp) and np.array_equal(hi_n, Rp) and not hay_n.any(), 'un panel sin máximo ni mínimo: como hasta ahora (el cierre)')

panel4 = panel_sintetico(MONEDAS_SERVIDOR[:8], horas=24 * 400, mundo='ruido', semilla=3)
RH0, RE0 = ex.REGLA_HORAS, ex.REGLA_EXTREMOS
try:
    ex.REGLA_HORAS, ex.REGLA_EXTREMOS = False, False
    off = ex.examinar(panel4, dias=200, limite=60)
    ex.REGLA_HORAS, ex.REGLA_EXTREMOS = True, True
    on = ex.examinar(panel4, dias=200, limite=60)
finally:
    ex.REGLA_HORAS, ex.REGLA_EXTREMOS = RH0, RE0
auto = ex.examinar(panel4, dias=200, limite=60)
from lab.senales import memoria as _mem  # noqa: E402
cols4 = [panel4['monedas'].index(m) for m in MONEDAS_SERVIDOR if m in panel4['monedas']]
R4, F4, h4 = preparar(panel4)
M4 = _mem(panel4)
Mu4 = {'lp': M4['lp'][:, cols4], 'ema': {s: v[:, cols4] for s, v in M4['ema'].items()}, 'sig': M4['sig'][:, cols4], 'fe24': M4['fe24'][:, cols4],
       'fe168': M4['fe168'][:, cols4], 'lista': M4['lista'][:, cols4]}
t4 = panel4['t']
fin4 = len(t4) - 1
ini4 = int(np.searchsorted(t4, t4[fin4] - 200 * 24 * ex.H))
iguales = True
for e in G[:60:7]:
    r, _, _ = ex.correr(e, Mu4, R4[:, cols4], F4[:, cols4], h4, 0, ex.COMISION + ex.DESLIZAMIENTO)
    iguales &= off['ideas'][ex.ident(e)][0] == ex.nota(r[ini4:fin4])[0]
check(iguales, 'sin las dos reglas, la nota es la de siempre (cierre de la hora y reajuste a las 00:00)')
check(all(len(v) == 7 for v in on['ideas'].values()) and all(on['ideas'][k][1:] == off['ideas'][k][1:] for k in off['ideas']),
      'con las reglas, las filas tienen el mismo formato y los mismos resultados (cambia solo la máscara)')
check(all((on['ideas'][k][0] & ~off['ideas'][k][0]) == 0 for k in off['ideas']), 'las reglas solo quitan aprobados, nunca los ponen')
quita = sum(1 for k in off['ideas'] if on['ideas'][k][0] != off['ideas'][k][0])
mh = on['reajuste_hora']['medicion']
check(mh['aprobadas'] == sum(bin(off['ideas'][k][0]).count('1') for k in off['ideas'] if k.endswith('_h24')) and 0 <= mh['aprueban_las_4'] <= mh['aprobadas'],
      'la medición de la hora cuenta las repartidas con reajuste diario que aprueban, con cada riesgo (%d; a las 4 horas, %d)' % (mh['aprobadas'], mh['aprueban_las_4']))
ok_h = True
for k, v in on['reajuste_hora']['peor_hora'].items():
    ok_h &= re.sub(r'_c[13]$', '', k).endswith('_h24') and len(v) == 10 and all(h in ex.HORAS_REAJUSTE for h in v[:5])
check(ok_h and len(on['reajuste_hora']['peor_hora']) > 0, 'la tabla enseña la peor hora de las de reajuste diario (%d ideas) y de ninguna otra' % len(on['reajuste_hora']['peor_hora']))
check(on['resumen']['reglas'] == {'hora_reajuste': True, 'extremos_hora': True} and 'fija' in on['reajuste_hora']['decidida'] and on['extremos_hora']['cobertura'] == 1.0,
      'con las reglas fijadas, la tabla lo dice; cobertura del máximo y el mínimo: %s' % on['extremos_hora']['cobertura'])
mt = auto['reajuste_hora']['medicion_total']
check(mt['aprobadas'] == auto['reajuste_hora']['medicion']['aprobadas'] + auto['reajuste_hora']['medicion_concentradas']['aprobadas'] and auto['reajuste_hora']['decision']['origen'] == 'medicion'
      and auto['reajuste_hora']['aplicada'] == ex.bajo_umbral(mt['aprueban_las_4'], mt['aprobadas'])
      and auto['extremos_hora']['aplicada'] == (auto['extremos_hora']['pasan_a_suspender_x5_x10'] >= 1),
      'sin fijar, las decide esta tabla con su umbral, la hora con repartidas y concentradas juntas (hora: %s con %s; extremos: %s con %d que pasan a suspender)' % (
          auto['reajuste_hora']['aplicada'], mt['parte'], auto['extremos_hora']['aplicada'], auto['extremos_hora']['pasan_a_suspender_x5_x10']))
check(quita > 0 and 'NaN' not in json.dumps(on) and 'NaN' not in json.dumps(auto), 'con las reglas, %d de %d filas pierden algún aprobado; sin NaN' % (quita, len(off['ideas'])))
check(ex.bajo_umbral(4749, 4999) and not ex.bajo_umbral(95, 100) and not ex.bajo_umbral(0, 0), 'el umbral del 95 % se compara con enteros, sin redondear (4.749 de 4.999 queda por debajo)')
check(off['reajuste_hora']['sugeridas_sin_reglas'] is None and isinstance(on['reajuste_hora']['sugeridas_sin_reglas'], list)
      and all({'ident', 'riesgo', 'por_hora', 'sigue_sugerida'} <= set(x) for x in on['reajuste_hora']['sugeridas_sin_reglas']),
      'con reglas, también el resultado a cada hora de las que habría sugerido la tabla sin ellas (%d)' % len(on['reajuste_hora']['sugeridas_sin_reglas']))
# «desde entonces»: una tabla hereda las reglas que decidió la anterior publicada; si la anterior no decidió, mide
with tempfile.TemporaryDirectory() as d_:
    prev = dict(on)
    prev['reajuste_hora'] = dict(on['reajuste_hora'], aplicada=True, decision={'origen': 'medicion', 'desde': '2026-12-28T12:00:00Z'})
    prev['extremos_hora'] = dict(on['extremos_hora'], aplicada=False, decision={'origen': 'sin_decidir', 'desde': None})
    ruta_ = os.path.join(d_, 'examen.json')
    with open(ruta_, 'w') as f:
        json.dump(prev, f)
    ld_ = ex.leer_decisiones(ruta_)
    check(ld_['hora'] == (True, '2026-12-28T12:00:00Z') and ld_['extremos'] is None, 'lee la decisión de la tabla anterior (y no la que no decidió)')
    her = ex.examinar(panel4, dias=200, limite=24, con_concentrados=False, anterior=ruta_)
    check(her['reajuste_hora']['aplicada'] is True and her['reajuste_hora']['decision'] == {'origen': 'anterior', 'desde': '2026-12-28T12:00:00Z'}
          and her['extremos_hora']['decision']['origen'] == 'medicion',
          'la tabla siguiente hereda la regla de la hora tal cual (aunque su medición diga otra cosa) y mide la que no estaba decidida')
    ruta2_ = os.path.join(d_, 'examen2.json')
    with open(ruta2_, 'w') as f:
        json.dump(her, f)
    her2 = ex.examinar(panel4, dias=200, limite=24, con_concentrados=False, anterior=ruta2_)
    check(her2['reajuste_hora']['decision'] == {'origen': 'anterior', 'desde': '2026-12-28T12:00:00Z'} and her2['extremos_hora']['decision'] == {'origen': 'anterior', 'desde': her['generado']},
          'y la de después sigue con la fecha de la primera decisión de cada regla')
    with open(ruta_, 'w') as f:
        f.write('{roto')
    nada_ = {'hora': None, 'extremos': None, 'ronda': None}
    check(ex.leer_decisiones(ruta_) == nada_ and ex.leer_decisiones(None) == nada_, 'una tabla anterior rota o que no existe no hereda nada')
bloq = dict(panel4, registro={'binance_bloqueado': 403})
nb = ex.examinar(bloq, dias=200, limite=24, con_concentrados=False)
corta = ex.examinar(panel4, dias=500, limite=24, con_concentrados=False)   # el panel tiene 400 días
check(all(x[b]['decision']['origen'] == 'sin_decidir' and not x[b]['aplicada'] and 'incompleta' in x[b]['decidida'] for x in (nb, corta) for b in ('reajuste_hora', 'extremos_hora')),
      'con Binance bloqueado o la ventana sin completar, la tabla no decide ninguna de las dos reglas (no se heredaría una decisión con datos incompletos)')
sin_hl = dict(panel4)
sin_hl.pop('Hi')
sin_hl.pop('Lo')
nohl = ex.examinar(sin_hl, dias=200, limite=24, con_concentrados=False)
check(nohl['extremos_hora']['cobertura'] == 0.0 and not nohl['extremos_hora']['aplicada'] and 'no decide' in nohl['extremos_hora']['decidida'] and nohl['extremos_hora']['pasan_a_suspender_x5_x10'] == 0,
      'sin máximo ni mínimo en el panel, la prueba de los extremos no decide nada (no se abandona por falta de datos)')
ph = res3['reajuste_hora']['propuestas']
check([x['id'] for x in ph] == ['a', 'c'] and all(set(x['resultado_pct']) == {'0', '6', '12', '18'} for x in ph), 'el resultado de las propuestas del comité a cada hora de reajuste')
sh = [x for x in res3['sugeridas'] if x['spec']['cada'] == 24]
check(all(set(x.get('por_hora', {})) == {'0', '6', '12', '18'} for x in sh) and all('por_hora' not in x for x in res3['sugeridas'] if x['spec']['cada'] == 1),
      'y el de las sugeridas con reajuste diario (%d)' % len(sh))

# --- ¿elige algo la ronda? (propuesta 2 del 6-12-2026, aprobada el 28-12-2026) ---
rng = np.random.default_rng(21)
F_ = ex.fechas_ronda(730)
check(len(F_) == 100 and F_ == ex.fechas_ronda(730) and min(F_) >= 9 and max(F_) <= 640 and len(set(F_)) == 100,
      'ronda: 100 fechas al azar, siempre las mismas, con 9 días antes y 90 después (de %d a %d)' % (min(F_), max(F_)))
check(ex.fechas_ronda(98) == [] and len(ex.fechas_ronda(150)) == 52, 'sin sitio para 9 + 90 días no hay fechas; con poco sitio, las que quepan')
ruido_ = rng.normal(0, 0.02, (400, 730))
c0 = ex.ronda_elige(ruido_, F_)
check(set(c0) == {3, 6, 9} and all(len(v) == 100 for v in c0.values()) and abs(np.mean(c0[3])) < 0.03, 'ideas sin ventaja: la correlación a 3 días sale cerca de 0 (%.3f)' % np.mean(c0[3]))
deriva = rng.normal(0, 0.004, (400, 1))
c1 = ex.ronda_elige(ruido_ + deriva, F_)
check(np.mean(c1[9]) > np.mean(c1[3]) > 0.1, 'ideas con ventajas distintas que duran: la correlación sale positiva y crece con los días mirados (3 días %.2f, 9 días %.2f)' % (np.mean(c1[3]), np.mean(c1[9])))
x_ = np.zeros((5, 200))
x_[:, 100] = [1, 2, 3, 4, 5]
d_ = ex.ronda_elige(x_, [103])
check(d_[3] == [] and ex.ronda_elige(x_, [100])[3] == [] and ex.ronda_elige(np.zeros((2, 200)), [50]) == {3: [], 6: [], 9: []},
      'si lo ganado no varía entre ideas (o hay menos de 3), esa fecha no cuenta')
y_ = rng.normal(0, 0.01, (30, 200))
y_[:, 100:103] += np.arange(30)[:, None] * 0.01
y_[:, 103:193] += np.arange(30)[:, None] * 0.01
check(ex.ronda_elige(y_, [103])[3][0] > 0.9 and abs(ex.ronda_elige(y_, [103])[3][0] - ex.spearman(y_[:, 100:103].sum(1), y_[:, 103:193].sum(1))) < 1e-12,
      'la fecha d compara los días d−3 a d−1 con los días d a d+89')
check(abs(float(ex.crecimiento_diario(np.full(48, 0.001), 10)[0]) - 24 * np.log(1.01)) < 1e-5 and len(ex.crecimiento_diario(np.ones(50) * 0.0, 1)) == 2,
      'crecimiento diario con su riesgo: suma de 24 h de log(1 + R·r), desde el final')
rd = on['ronda']
check(set(rd['medicion']) == {'x1', 'x10'} and rd['fechas'] == 100 and all(set(v) == {'ideas', 'dias_3', 'dias_6', 'dias_9'} for v in rd['medicion'].values()),
      'la tabla publica la prueba de la ronda: ×1 y ×10, a 3, 6 y 9 días, en 100 fechas')
check(rd['medicion']['x1']['ideas'] == sum(1 for k, v in on['ideas'].items() if not re.search(r'_c[13]$', k) and v[0] & 1)
      and rd['medicion']['x10']['ideas'] == sum(1 for k, v in on['ideas'].items() if not re.search(r'_c[13]$', k) and (v[0] >> 4) & 1),
      'entre las repartidas que aprueban con las reglas de la tabla (×1: %d, ×10: %d)' % (rd['medicion']['x1']['ideas'], rd['medicion']['x10']['ideas']))
check(auto['ronda']['decision']['origen'] == 'medicion' and auto['ronda']['ruido'] == (auto['ronda']['media_3_dias'] < 0.05) and 'NaN' not in json.dumps(auto['ronda']),
      'decide esta tabla: ruido si la media a 3 días (×1 y ×10 juntas) es menor de 0,05 (media %s, ruido %s)' % (auto['ronda']['media_3_dias'], auto['ronda']['ruido']))
with tempfile.TemporaryDirectory() as d_:
    prev = dict(auto, ronda=dict(auto['ronda'], ruido=not auto['ronda']['ruido'], decision={'origen': 'medicion', 'desde': '2026-12-28T15:00:00Z'}))
    with open(os.path.join(d_, 'e.json'), 'w') as f:
        json.dump(prev, f)
    hr = ex.examinar(panel4, dias=200, limite=24, con_concentrados=False, anterior=os.path.join(d_, 'e.json'))
    check(hr['ronda']['ruido'] == prev['ronda']['ruido'] and hr['ronda']['decision'] == {'origen': 'anterior', 'desde': '2026-12-28T15:00:00Z'},
          'la tabla siguiente hereda la decisión de la ronda (aunque su medición diga otra cosa)')
check(all(x['ronda']['decision']['origen'] == 'sin_decidir' and x['ronda']['ruido'] is None for x in (nb, corta)), 'y con la tabla incompleta no la decide (ruido: null)')

print(('%d FALLOS' % fallos) if fallos else 'todo OK')
sys.exit(1 if fallos else 0)
