"""Prueba sin red de la descarga y el montaje del panel: Binance y Hyperliquid simulados."""
import datetime as dt
import io
import json
import os
import sys
import tempfile
import time
import zipfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lab.datos as datos  # noqa: E402
from lab.comun import H  # noqa: E402

AHORA = int(time.time() * 1000) // H * H


def precio(coin, t_fin):
    base = {'BTCUSDT': 50000, 'ETHUSDT': 3000}.get(coin, 1.0)
    return base * (1 + 0.1 * np.sin(t_fin / H / 500))


def zip_csv(nombre, filas, cabecera):
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w') as z:
        z.writestr(nombre, cabecera + '\n' + '\n'.join(','.join(str(x) for x in f) for f in filas))
    return b.getvalue()


def falso_http(url, cuerpo=None, intentos=5, timeout=60):
    if cuerpo is not None:
        if cuerpo['type'] == 'candleSnapshot':
            c = cuerpo['req']['coin']
            sym = 'HYPEHL' if c == 'HYPE' else c + 'USDT'
            out = [{'t': t, 'c': str(precio(sym, t + H) * (1.01 if c != 'HYPE' else 1)), 'v': '10'}
                   for t in range(cuerpo['req']['startTime'] // H * H, cuerpo['req']['endTime'] + 1, H)]
            return 200, json.dumps(out).encode()
        if cuerpo['type'] == 'fundingHistory':
            out = [{'coin': cuerpo['coin'], 'fundingRate': '0.00002', 'time': t}
                   for t in range(cuerpo['startTime'] // H * H + H, cuerpo['endTime'] + 1, H)][:500]
            return 200, json.dumps(out).encode()
    partes = url.split('/')
    sym = partes[-3] if '/klines/' in url else partes[-2]
    if sym not in ('BTCUSDT', 'ETHUSDT'):
        return 404, b''
    archivo = partes[-1]
    if '/klines/' in url:
        fecha = archivo.split('-1h-')[1][:-4]
        if len(fecha) == 7:
            y, m = map(int, fecha.split('-'))
            d0 = dt.datetime(y, m, 1, tzinfo=dt.timezone.utc)
            d1 = dt.datetime(y + (m == 12), m % 12 + 1, 1, tzinfo=dt.timezone.utc)
        else:
            d0 = dt.datetime.fromisoformat(fecha).replace(tzinfo=dt.timezone.utc)
            d1 = d0 + dt.timedelta(days=1)
        filas = []
        t = int(d0.timestamp() * 1000)
        while t < int(d1.timestamp() * 1000) and t + H <= AHORA - 2 * 86400000:
            p = precio(sym, t + H)
            filas.append([t, p, p * 1.01, p * 0.99, p, 1, t + H - 1, 1000, 1, 0.5, 500, 0])
            t += H
        if not filas:
            return 404, b''
        return 200, zip_csv('k.csv', filas, 'open_time,open,high,low,close,volume,close_time,quote_volume,count,taker_buy_volume,taker_buy_quote_volume,ignore')
    if '/fundingRate/' in url:
        y, m = map(int, archivo.split('-fundingRate-')[1][:-4].split('-'))
        d0 = dt.datetime(y, m, 1, tzinfo=dt.timezone.utc)
        filas = [[int((d0 + dt.timedelta(hours=8 * i)).timestamp() * 1000) + 3, 8, 0.0001] for i in range(90)]
        return 200, zip_csv('f.csv', filas, 'calc_time,funding_interval_hours,last_funding_rate')
    return 404, b''


def test_panel():
    datos._http = falso_http
    datos.PRESUPUESTO_HL = 1e9
    with tempfile.TemporaryDirectory() as d:
        os.environ['LAB_DATOS'] = d
        reg = {}
        p = datos.construir_panel(['BTC', 'ETH', 'HYPE'], registro=reg)
        P, t = p['P'], p['t']
        assert reg.get('binance_descargas'), reg
        # BTC: precio de Binance al cierre de cada hora, sin saltos en el empalme con Hyperliquid
        k = len(t) // 2
        assert abs(P[k, 0] - precio('BTCUSDT', int(t[k]))) < 1e-6 * P[k, 0]
        r = np.diff(np.log(P[:, 0]))
        assert np.nanmax(np.abs(r)) < 0.01, np.nanmax(np.abs(r))
        assert np.isfinite(P[-1, 0]), 'las últimas horas las rellena Hyperliquid'
        # HYPE no está en Binance: solo las 5000 h de Hyperliquid
        assert np.isfinite(P[:, 2]).sum() in (5000, 5001), np.isfinite(P[:, 2]).sum()
        # funding: Binance paga cada 8 h la tasa entera; la información es la tasa por hora y nunca se adelanta
        i = int(np.argmax(p['Fpago'][:, 0] > 0))
        assert abs(p['Fpago'][i, 0] - 0.0001) < 1e-12
        assert np.isnan(p['Finfo'][i - 1, 0]) or abs(p['Finfo'][i - 1, 0] - 0.0001 / 8) > 0 or i == 0
        assert abs(p['Finfo'][i, 0] - 0.0001 / 8) < 1e-12
        assert abs(p['Fpago'][-1, 0] - 0.00002) < 1e-12, 'al final manda el funding horario de Hyperliquid'
        # máximo y mínimo de cada vela (28-12-2026): de Binance donde hay precio de Binance; Hyperliquid sin ellos, el cierre
        assert abs(p['Hi'][k, 0] / P[k, 0] - 1.01) < 1e-9 and abs(p['Lo'][k, 0] / P[k, 0] - 0.99) < 1e-9, (p['Hi'][k, 0], P[k, 0])
        ok2 = np.isfinite(P[:, 2])
        assert np.allclose(p['Hi'][ok2, 2], P[ok2, 2]) and np.allclose(p['Lo'][ok2, 2], P[ok2, 2]), 'Hyperliquid sin máximo ni mínimo: el cierre'
        # guardar y cargar con máximo y mínimo; un panel de antes (sin ellos) se carga con NaN
        ruta = os.path.join(d, 'panel.npz')
        datos.guardar_panel(p, ruta)
        q = datos.cargar_panel(ruta)
        assert np.array_equal(q['Hi'], p['Hi'], equal_nan=True) and np.array_equal(q['Lo'], p['Lo'], equal_nan=True)
        np.savez_compressed(ruta, t=p['t'], monedas=np.array(p['monedas']), P=P, V=p['V'], TB=p['TB'], Fpago=p['Fpago'], Finfo=p['Finfo'],
                            fuente=json.dumps(p['fuente']), registro=json.dumps({}))
        q = datos.cargar_panel(ruta)
        assert q['Hi'].shape == P.shape and np.isnan(q['Hi']).all() and np.isnan(q['Lo']).all()
        # segunda vez: todo sale de la caché
        reg2 = {}
        datos.construir_panel(['BTC', 'ETH', 'HYPE'], registro=reg2)
        assert sum(reg2.get('binance_descargas', {}).values()) <= 60, reg2
        assert 'binance_redescargas_extremos' not in reg2, reg2
        # velas en caché de antes del 28-12-2026 (4 columnas): las de la ventana del examen se vuelven a descargar, las
        # antiguas no; las monedas que no son del servidor tampoco
        carpeta = os.path.join(d, 'binance', 'BTCUSDT')
        mes_nuevo = (dt.datetime.now(dt.timezone.utc).replace(day=1) - dt.timedelta(days=40)).strftime('%Y-%m')
        for mes in (mes_nuevo, '2021-03'):
            f = os.path.join(carpeta, 'klines_%s.npy' % mes)
            np.save(f, np.load(f)[:, :4])
        reg3 = {}
        p3 = datos.construir_panel(['BTC', 'ETH', 'HYPE'], registro=reg3)
        assert reg3.get('binance_redescargas_extremos') == 1, reg3
        assert np.load(os.path.join(carpeta, 'klines_%s.npy' % mes_nuevo)).shape[1] == 6
        assert np.load(os.path.join(carpeta, 'klines_2021-03.npy')).shape[1] == 4
        viejo = (p3['t'] >= int(dt.datetime(2021, 3, 1, 1, tzinfo=dt.timezone.utc).timestamp() * 1000)) & (p3['t'] < int(dt.datetime(2021, 3, 31, tzinfo=dt.timezone.utc).timestamp() * 1000))
        assert np.isnan(p3['Hi'][viejo, 0]).all() and np.isfinite(p3['P'][viejo, 0]).all(), 'las velas viejas se cargan, sin máximo ni mínimo'
        # un archivo diario viejo (4 columnas) del mismo mes que el mensual nuevo no borra el máximo y el mínimo
        t_d = int((dt.datetime.strptime(mes_nuevo + '-02', '%Y-%m-%d').replace(tzinfo=dt.timezone.utc)).timestamp() * 1000)
        dia_k = np.load(os.path.join(carpeta, 'klines_%s.npy' % mes_nuevo))
        dia_k = dia_k[(dia_k[:, 0] >= t_d) & (dia_k[:, 0] < t_d + 86400000)][:, :4]
        np.save(os.path.join(carpeta, 'klinesd_%s-02.npy' % mes_nuevo), dia_k)
        p5 = datos.construir_panel(['BTC', 'ETH', 'HYPE'], registro={})
        en_dia = (p5['t'] > t_d) & (p5['t'] <= t_d + 86400000)
        assert en_dia.sum() == 24 and np.isfinite(p5['Hi'][en_dia, 0]).all() and np.isfinite(p5['Lo'][en_dia, 0]).all()
        reg4 = {}
        datos.descargar_binance(['BTC'], registro=reg4)   # sin pedir extremos: no se vuelve a descargar nada
        assert 'binance_redescargas_extremos' not in reg4, reg4


if __name__ == '__main__':
    test_panel()
    print('OK    test_panel')
