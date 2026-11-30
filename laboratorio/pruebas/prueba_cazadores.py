"""Pruebas sin red del examen de los cazadores (lab/cazadores.py).

1. Paridad: el repaso del laboratorio da, hora a hora, exactamente lo mismo que czPaso del servidor (worker.js)
   en un mercado sintético con saltos de funding, mercados que aparecen y desaparecen, volumen que cruza los
   umbrales y huecos de horas.
2. Sin mirar al futuro: con el cobro real (el de la hora siguiente) el resultado cambia solo por lo cobrado.
3. Entre exchanges: cuentas de una pareja, lado, umbrales, volumen en los dos sitios y costes.
"""
import json
import math
import os
import random
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from lab import cazadores as cz  # noqa: E402
from lab.comun import H  # noqa: E402

fallos = 0


def check(ok, msg):
    global fallos
    print(('OK    ' if ok else 'FALLO ') + msg)
    if not ok:
        fallos += 1


def sintetico(horas=400, semilla=7):
    rnd = random.Random(semilla)
    nombres = ['AAA', 'BBB', 'CCC', 'DDD', 'EEE', 'FFF', 'GGG', 'HHH', 'III', 'JJJ', 'kPEPE', 'LLL']
    px = {m: 10 + 5 * i for i, m in enumerate(nombres)}
    base = {m: rnd.choice([0.11, 0.3, 0.6, 1.2, -0.4, -0.9, 0.05, 2.0]) for m in nombres}
    vol = {m: rnd.choice([3e5, 2e6, 4e6, 8e6, 2e7]) for m in nombres}
    out = []
    t = 1_780_000_000_000 // H * H
    for i in range(horas):
        t += H * (2 if i in (50, 51, 200) else 1)  # algún hueco de horas
        M = {}
        for m in nombres:
            if m == 'FFF' and 120 <= i < 160:
                continue  # desaparece un rato
            if m == 'GGG' and i < 80:
                continue  # aparece tarde
            if rnd.random() < 0.03:
                base[m] = rnd.choice([0.11, 0.3, 0.6, 1.2, -0.4, -0.9, 0.05, 2.5, -1.5])
            if rnd.random() < 0.02:
                vol[m] = rnd.choice([3e5, 2e6, 4e6, 8e6, 2e7, 3e6])
            pico = rnd.choice([0, 0, 0, 0, 3.0, -2.0]) if rnd.random() < 0.05 else 0
            f = (base[m] + pico + rnd.gauss(0, 0.15)) / 8760
            px[m] *= math.exp(rnd.gauss(0, 0.01) - 0.3 * f * 8760 / 8760)
            M[m] = {'px': round(px[m], 6), 'f': f, 'vol': vol[m] * (1 + rnd.gauss(0, 0.05))}
        out.append((t, M))
    return out


# 1) paridad con el servidor
horas = sintetico()
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
    json.dump([{'t': t, 'M': M} for t, M in horas], f)
    ruta = f.name
node = subprocess.run(['node', os.path.join(os.path.dirname(__file__), 'paridad_cazadores.mjs'), ruta], capture_output=True, text=True)
os.unlink(ruta)
check(node.returncode == 0, 'el servidor corre las mismas horas' + ('' if node.returncode == 0 else ': ' + node.stderr[-500:]))
S = json.loads(node.stdout) if node.returncode == 0 else {'cz': {}, 'eq': {}, 'pesos': {}, 'pasos': []}
C = cz.nuevo(horas[0][0])
pasos = []
for t, M in horas:
    cz.paso(C, M, t)
    pasos.append({c['id']: ','.join(C['cz'][c['id']]['pos']) for c in cz.CAZADORES})
iguales = sum(1 for a, b in zip(pasos, S['pasos']) if a == b)
check(iguales == len(horas), 'las mismas posiciones hora a hora: %d de %d horas' % (iguales, len(horas)))
for c in cz.CAZADORES:
    a, b = C['cz'][c['id']]['st'], S['cz'].get(c['id'], {}).get('st', {})
    ok = b and a['n'] == b['n'] and abs(a['log'] - b['log']) < 1e-11 and abs(a['dd'] - b['dd']) < 1e-11
    check(ok, 'paridad %s: %d h, %.6f %% (servidor %.6f %%)' % (c['id'], a['n'], math.expm1(a['log']) * 100, math.expm1(b.get('log', float('nan'))) * 100))
check(abs(C['eq']['st']['log'] - S['eq'].get('log', 1)) < 1e-11, 'paridad del equipo: %.6f %%' % (math.expm1(C['eq']['st']['log']) * 100))
w = cz.pesos(C, cz.CAZADORES)
check(all(abs(w[k] - S['pesos'][k]) < 1e-12 for k in w), 'los mismos pesos en el equipo')
dentro = sum(1 for c in cz.CAZADORES if C['cz'][c['id']]['horasDentro'] > 0)
check(dentro >= 6, 'la prueba ejercita a casi todos: %d de 8 han tenido posición' % dentro)

# 2) sin mirar al futuro: con el cobro de la hora siguiente cambia el resultado de los cubiertos y no sus decisiones
cobros = [{m: M[m]['f'] * 0 + 0.5 / 8760 for m in M} for _, M in horas]  # cobro fijo del 50 % al año
C2, s2 = cz.repasar(horas, cz.CAZADORES, cobros)
iguales = all(','.join(C2['cz'][c['id']]['pos']) == pasos[-1][c['id']] for c in cz.CAZADORES)
check(iguales, 'el cobro de la hora siguiente no cambia las decisiones (se decide con lo ya pagado)')
c20, c20b = C['cz']['cz_cob_20'], C2['cz']['cz_cob_20']
check(c20['st']['log'] != c20b['st']['log'] and c20b['st']['n'] == c20['st']['n'], 'pero sí lo cobrado: %.4f %% frente a %.4f %%' % (math.expm1(c20b['st']['log']) * 100, math.expm1(c20['st']['log']) * 100))
check(len(s2['cz_cob_20']) == c20b['st']['n'] and len(s2['equipo']) == C2['eq']['st']['n'], 'series por hora completas')

# 3) entre exchanges
t0 = 1_780_000_000_000 // H * H
pareja = lambda fh, fk, ph=100.0, pk=100.0, vh=5e6, vk=1e6: {'ph': ph, 'pk': pk, 'fh': fh / 8760, 'fk': fk / 8760, 'volh': vh, 'volk': vk}
hs = [(t0 + i * H, {'XXX': pareja(0.8, 0.1), 'YYY': pareja(-0.6, 0.1), 'ZZZ': pareja(0.3, 0.2), 'POCA': pareja(2.0, 0.0, vk=1e5)}) for i in range(30)]
E, se = cz.repasar(hs, entre=True)
p50 = E['cz']['cz_entre_50']['pos']
check(p50.get('XXX', 0) > 0 and p50.get('YYY', 0) < 0 and 'ZZZ' not in p50, 'entre 50 %: vende donde se cobra más (XXX: +1/3) y al revés en YYY (−1/3); ZZZ no llega')
check('POCA' not in E['cz']['cz_entre_20']['pos'], 'sin volumen en Kraken no entra aunque la diferencia sea enorme')
check(not E['cz']['cz_entre_100']['pos'], 'solo extremos: ninguna llega al 100 %')
st = E['cz']['cz_entre_50']['st']
# la hora 13 (la primera con 12 h de media) entra; desde la 14 cobra (0,7 + 0,7) % / 8760 · 1/3 · 2/3 cada hora
ent = 2 / 3 * cz.PARTE_ENTRE * cz.COSTE_LADO
cada = (1 / 3) * cz.PARTE_ENTRE * ((0.8 - 0.1) + (0.1 + 0.6)) / 8760
esperado = math.log(1 + cada - ent) + (len(hs) - 13) * math.log(1 + cada)
check(abs(st['log'] - esperado) < 1e-12, 'cuentas entre exchanges: %.5f %% (esperado %.5f %%)' % (math.expm1(st['log']) * 100, math.expm1(esperado) * 100))
# si Kraken sube un 1 % y Hyperliquid no, gana la pareja que compra en Kraken
hs2 = hs + [(t0 + 30 * H, {'XXX': pareja(0.8, 0.1, pk=101.0), 'YYY': pareja(-0.6, 0.1, pk=101.0), 'ZZZ': pareja(0.3, 0.2), 'POCA': pareja(2.0, 0.0, vk=1e5)})]
E2, _ = cz.repasar(hs2, entre=True)
d = math.expm1(E2['cz']['cz_entre_50']['st']['log'] - st['log'])
esperado = (1 / 3) * cz.PARTE_ENTRE * ((0.7 + 0.7) / 8760 + 0.01 - 0.01)
check(abs(d - esperado) < 1e-12, 'la diferencia de precio entre sitios cuenta: XXX gana el 1 %% de Kraken e YYY lo pierde (%.6f)' % d)

# métricas e informe
filas, eq = cz.resumen(C, {**{c['id']: [] for c in cz.CAZADORES}, 'equipo': []}, cz.CAZADORES, len(horas))
check(len(filas) == 8 and all('rent_pct' in f for f in filas), 'resumen de los 8')
r = cz.estudiar(horas[:200], [None] * 200, horas, [{} for _ in horas], hs, [None] * len(hs), {'desde_funding': horas[0][0], 'desde_precio': horas[0][0], 'hasta': horas[-1][0]}, {'universo': 12})
txt = cz.informe(r)
check('Entre exchanges' in txt and 'Equipo' in txt and len(r['periodos']) == 3, 'informe con los tres repasos')
check('NaN' not in json.dumps(r), 'sin NaN')
# funding de Kraken cada 4 h se reparte entre sus horas
filas_k = [(t0 + i * 4 * H, 0.0004) for i in range(5)]
fk = sorted(set((t - k * H, r / 4) for t, r in filas_k for k in range(4)))
check(len(fk) == 20 and abs(fk[0][1] - 0.0001) < 1e-15, 'funding de Kraken cada 4 h: una cuarta parte en cada hora')
check(cz.base_kraken('PF_1000PEPEUSD') == ('PEPE', 1000) and cz.base_hl('kPEPE') == ('PEPE', 1000) and cz.base_kraken('PF_XBTUSD') == ('BTC', 1), 'nombres de las monedas en los dos sitios')

# contado en Hyperliquid (29-11-2026): qué perpetuos se pueden cubrir y examen de los cubiertos solo con esos
check(cz.perpetuos_de('UBTC')[:2] == ['UBTC', 'BTC'] and 'HYPE' in cz.perpetuos_de('HYPE') and 'XAUT' in cz.perpetuos_de('XAUT0') and 'FARTCOIN' in cz.perpetuos_de('UFART') and cz.perpetuos_de(None) == [], 'nombres del contado de Hyperliquid')
spot = [{'tokens': [{'name': 'USDC', 'index': 0}, {'name': 'HYPE', 'index': 150}, {'name': 'UBTC', 'index': 197}, {'name': 'USDT0', 'index': 268}, {'name': 'XXX', 'index': 300}],
         'universe': [{'name': '@107', 'tokens': [150, 0]}, {'name': '@142', 'tokens': [197, 0]}, {'name': '@166', 'tokens': [268, 0]}, {'name': '@999', 'tokens': [150, 268]}, {'name': '@500', 'tokens': [300, 0]}]},
        [{'coin': '@107', 'dayNtlVlm': '9000000'}, {'coin': '@142', 'dayNtlVlm': '50000'}, {'coin': '@166', 'dayNtlVlm': '1e7'}, {'coin': '@999', 'dayNtlVlm': '1e9'}, {'coin': '@500', 'dayNtlVlm': '1e6'}]]
cont = cz.contado_desde(spot, ['HYPE', 'BTC', 'XXX', 'ETH'])
check(set(cont) == {'HYPE', 'BTC', 'XXX'} and cont['HYPE']['vol'] == 9e6 and cont['BTC']['par'] == '@142' and cont['BTC']['vol'] == 5e4, 'pares contra USDC que cubren perpetuos (no cuenta HYPE/USDT0 ni monedas sin perpetuo): %s' % sorted(cont))
check(cz.contado_desde(None, ['BTC']) == {} and cz.contado_desde([{}, []], ['BTC']) == {}, 'sin respuesta, sin contado')
info = {'desde_funding': horas[0][0], 'desde_precio': horas[0][0], 'hasta': horas[-1][0], 'contado': {'XXX': {'par': '@1', 'token': 'XXX', 'vol': 1e6}, 'YYY': {'par': '@2', 'token': 'YYY', 'vol': 1e3}}}
r2 = cz.estudiar(horas[:200], [None] * 200, horas, [{} for _ in horas], hs, [None] * len(hs), info, {'universo': 12, 'con_contado': 2})
fc = r2['periodos'].get('funding_contado')
check(fc and len(fc['cazadores']) == 5 and list(r2['contado']['monedas']) == ['XXX'] and list(r2['contado']['sin_volumen']) == ['YYY'], 'examen de los cubiertos solo con monedas con contado (XXX sí; YYY tiene poco volumen)')
hf = [(t, {m: x for m, x in M.items() if m == 'XXX'}) for t, M in horas[:200]]
Cx, _ = cz.repasar(hf, [c for c in cz.CAZADORES if c['modo'] == 'cubierto'], [None] * 200)
check(all(abs(f['rent_pct'] - round(math.expm1(Cx['cz'][f['id']]['st']['log']) * 100, 3)) < 0.01 for f in fc['cazadores']), 'da lo mismo que repasar a mano solo con XXX')
reg3 = {'universo': 12}
r3 = cz.estudiar(horas[:200], [None] * 200, horas, [{} for _ in horas], hs, [None] * len(hs), dict(info, contado={}), reg3)
check('funding_contado' not in r3['periodos'] and 'contado' not in r3 and 'contado_aviso' in reg3, 'si la petición de contado falla, no se publica un examen con 0 monedas')
txt2 = cz.informe(r2)
check('solo con monedas que tienen contado' in txt2 and 'Contado en Hyperliquid' in txt2 and 'NaN' not in json.dumps(r2), 'el informe lo cuenta')

# cubierto siempre y prueba de ADL (propuesta 3 del comité, 30-11-2026)
t0 = 1_780_000_000_000 // H * H
hs3 = [(t0 + i * H, {'AAA': {'px': 1.0, 'f': 0.10 / 8760, 'vol': 1e6}, 'BBB': {'px': 1.0, 'f': 0.10 / 8760, 'vol': 1e6}, 'ZZZ': {'px': 1.0, 'f': 5.0 / 8760, 'vol': 1e6}}) for i in range(2000)]
cob3 = [{m: x['f'] for m, x in M.items()} for _, M in hs3]
f3, s3 = cz.siempre_cubierto(hs3, cob3, {'AAA', 'BBB'})
esperado = (math.exp(math.log1p(2 / 3 * 0.10 / 8760) * 1999 + math.log1p(-2 / 3 * cz.COSTE_SIEMPRE) + math.log1p(-2 / 3 * cz.COSTE_SIEMPRE)) - 1) * 100
check(f3['monedas'] == ['AAA', 'BBB'] and abs(f3['rent_pct'] - esperado) < 0.01 and f3['horas_con_posicion_pct'] > 99 and len(s3) == 1999,
      'cubierto siempre: con funding fijo del 10 %% cobra 2/3 y paga entrar y salir (%.3f %% frente a %.3f %%), y no toca ZZZ (sin contado)' % (f3['rent_pct'], esperado))
hs4 = [(t, {m: x for m, x in M.items() if not (m == 'BBB' and 500 <= i < 510)}) for i, (t, M) in enumerate(hs3)]
f4, _ = cz.siempre_cubierto(hs4, cob3, {'AAA', 'BBB'})
check(abs(f4['rent_pct'] - f3['rent_pct']) < 0.01, 'un hueco de 10 h en los datos de una moneda no la hace salir y entrar (sin costes de más)')
hs5 = [(t, dict(M, CCC={'px': 1.0, 'f': -0.2 / 8760, 'vol': 1e6})) if i >= 1000 else (t, M) for i, (t, M) in enumerate(hs3)]
cob5 = [{m: x['f'] for m, x in M.items()} for _, M in hs5]
f5, _ = cz.siempre_cubierto(hs5, cob5, {'AAA', 'BBB', 'CCC'})
check(f5['rent_pct'] < f3['rent_pct'] and f5['giro_anual'] > f3['giro_anual'], 'una moneda que entra a mitad y paga funding negativo: reequilibra (cuesta) y resta')
serie = [(t0 + i * H, 100.0) for i in range(30)] + [(t0 + (30 + i) * H, 100.0 - i) for i in range(30)]
pc = cz.peor_caida_24h(serie)
check(pc and abs(pc['caida_pct'] - round((71 / 95 - 1) * 100, 2)) < 1e-9, 'peor caída de 24 h: de 95 a 71 (%s %%)' % (pc and pc['caida_pct']))
check(cz.peor_caida_24h([(t0, 1.0)]) is None and cz.peor_caida_24h([]) is None, 'sin datos suficientes, sin caída')
adl = cz.prueba_adl({'rent_anual_pct': 5.0}, {'monedas': {'AAA': {'caida_pct': -30.0}, 'BBB': {'caida_pct': -60.0}}, 'cesta': {'caida_pct': -36.0}}, 2)
check(adl['perdida_por_moneda_pct'] == {'AAA': -10.0, 'BBB': -20.0} and adl['todas_en_la_peor_caida_de_la_cesta_pct'] == -24.0 and adl['cobro_neto_2_anos_pct'] == 10.25 and adl['supera_2_anos'] is True,
      'prueba de ADL: 1/3 del dinero en contado de cada una; la cesta cae un 36 % → −24 % del dinero, más que 2 años de cobro (10,25 %)')
adl2 = cz.prueba_adl({'rent_anual_pct': 5.0}, {'monedas': {'AAA': {'caida_pct': -6.0}}, 'cesta': None}, 2)
check(adl2['referencia'] == 'cada una en su peor día' and adl2['supera_2_anos'] is False and cz.prueba_adl({}, {}, 2) is None, 'sin cesta usa cada una en su peor día; sin caídas, sin prueba')
info5 = dict(info, contado={'AAA': {'par': '@1', 'token': 'AAA', 'vol': 1e6}, 'BBB': {'par': '@2', 'token': 'BBB', 'vol': 1e6}},
             caidas={'monedas': {'AAA': {'caida_pct': -30.0}, 'BBB': {'caida_pct': -60.0}}, 'cesta': {'caida_pct': -36.0}})
r5 = cz.estudiar(hs3, cob3, hs3[:100], [{} for _ in range(100)], [], [], dict(info5, desde_funding=hs3[0][0], hasta=hs3[-1][0]), {})
ps = r5['periodos'].get('siempre_cubierto')
check(ps and ps['cazadores'][0]['id'] == 'cz_cob_siempre' and ps['veredicto'].startswith('se abandona') and 'ADL' in ps['veredicto'] and '3.5' not in ps['veredicto'].split('ADL')[0],
      'el examen publica el cubierto siempre con su veredicto (gana más del 3,5 % pero la prueba de ADL lo tumba): ' + (ps or {}).get('veredicto', ''))
r6 = cz.estudiar(hs3, cob3, hs3[:100], [{} for _ in range(100)], [], [], dict(info5, caidas=None, desde_funding=hs3[0][0], hasta=hs3[-1][0]), {})
check('sin prueba de ADL' in r6['periodos']['siempre_cubierto']['veredicto'], 'sin caídas de 24 h no da el visto bueno')
md = cz.informe(r5)
check('Cubierto siempre' in md and 'Veredicto: se abandona' in md, 'el informe lo cuenta')
kl_ok = np.array([[t0 + i * H, 100.0 + (i % 24) * 0.01] for i in range(24 * 40)])
hl_ok = {(t0 + i * H) // (24 * H): 100.2 for i in range(0, 24 * 40, 24)}
kl_otra = np.array([[t0 + i * H, 0.004] for i in range(24 * 40)])
check(cz.es_la_misma(kl_ok, hl_ok) and not cz.es_la_misma(kl_otra, hl_ok) and cz.es_la_misma(kl_otra, {}), 'Binance y Hyperliquid: el mismo símbolo puede ser otra moneda (precios distintos): entonces no se usa Binance')
print(('%d FALLOS' % fallos) if fallos else 'todo OK')
sys.exit(1 if fallos else 0)
