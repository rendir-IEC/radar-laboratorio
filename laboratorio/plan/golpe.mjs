// Comprar de golpe frente al plan semanal, con el mismo dinero (encargo de Catalina, 30-11-2026). Solo publica resultados.
//
// Presupuesto P (7.700 €, lo que el plan invertiría hasta el halving). Dos formas:
//   golpe: todo P el primer lunes, con el cierre del domingo;
//   plan:  cada lunes la base × el tramo del múltiplo de Mayer (la regla de dos_anos.mjs) hasta agotar P; lo que no se ha
//          invertido se queda en efectivo al 0 % (en Kraken los euros no rinden si no se activan las recompensas).
// Coste de cada compra: 0,40 % (orden limitada en Kraken Pro). En dólares (sin el cambio euro/dólar).
// Se compara el patrimonio (bitcoin + efectivo) dividido entre P, al halving (72 semanas) y a 2 años (104).
//
// Miradas, ninguna es una predicción:
//   1) historia: cada lunes desde 2015 como si se empezara ese día; y solo los lunes con el múltiplo de Mayer parecido al de
//      hoy (0,75–0,95);
//   2) el mismo momento del ciclo (los días que han pasado desde el halving, en los ciclos anteriores);
//   3) caminos inventados (Monte Carlo) con trozos de 30 días desde 2018, con y sin tendencia; las dos formas sobre los
//      mismos caminos, para contar en cuántos gana cada una.
// Uso: node laboratorio/plan/golpe.mjs /tmp/plan [--sin-red archivo.json]
import fs from 'node:fs';
import { veces, bitstamp } from './dos_anos.mjs';

const SALIDA = process.argv[2] || '/tmp/plan';
export const PRESUPUESTO = 7700;
const BASE = 962 / 12;
const COSTE = 0.004;
const MEDIA = 200;
const SEMANAS = 104, HALVING_SEM = 72;
const HALVINGS = ['2012-11-28', '2016-07-09', '2020-05-11', '2024-04-20'];
const MAYER_HOY = [0.75, 0.95];
const D = 864e5;

// Las dos cuentas sobre los mismos cierres c[] (al menos MEDIA días antes de `ini`). Devuelve, por forma, la serie semanal
// del patrimonio / P, el final, el peor momento y el múltiplo de Mayer del primer lunes.
export function golpeYPlan(c, ini, semanas, P = PRESUPUESTO) {
  let suma = 0;
  for (let k = ini - MEDIA; k < ini; k++) suma += c[k];
  let j = ini;
  const px0 = c[ini - 1];
  const btcG = (P * (1 - COSTE)) / px0;
  let btcP = 0, inv = 0, m0 = null;
  const g = [], p = [], invertido = [];
  for (let s = 0; s <= semanas; s++) {
    const dia = ini + s * 7;
    while (j < dia) { suma += c[j] - c[j - MEDIA]; j++; }
    const px = c[dia - 1];
    const m = px / (suma / MEDIA);
    if (s === 0) m0 = m;
    // el golpe se hizo el primer lunes; el plan compra cada lunes y el patrimonio se anota después de la compra
    if (s < semanas) {
      const eur = Math.min(BASE * veces(m), P - inv);
      if (eur > 0) { btcP += (eur * (1 - COSTE)) / px; inv += eur; }
    }
    g.push((btcG * px) / P);
    p.push((btcP * px + (P - inv)) / P);
    invertido.push(inv);
  }
  const peor = (v) => Math.min(...v);
  return { golpe: { serie: g, fin: g[g.length - 1], peor: peor(g) }, plan: { serie: p, fin: p[p.length - 1], peor: peor(p), invertido: inv }, invertidoSerie: invertido, mayer: m0 };
}

const pct = (xs, q) => { const v = xs.slice().sort((a, b) => a - b); if (!v.length) return null; const i = (v.length - 1) * q, a = Math.floor(i), b = Math.ceil(i); return v[a] + (v[b] - v[a]) * (i - a); };
const r2 = (x) => (x == null || !Number.isFinite(x) ? null : Math.round(x * 100) / 100);
const r1 = (x) => Math.round(x * 10) / 10;

// res: lista de {g, p, pPeor, gPeor, inv} al horizonte. Resumen de cada forma y de la comparación por pares.
function resumen(res) {
  const una = (fin, peor) => ({
    ganaPct: r1((fin.filter((x) => x > 1).length / fin.length) * 100),
    veces: { p10: r2(pct(fin, 0.1)), p25: r2(pct(fin, 0.25)), mediana: r2(pct(fin, 0.5)), p75: r2(pct(fin, 0.75)), p90: r2(pct(fin, 0.9)), peor: r2(Math.min(...fin)), mejor: r2(Math.max(...fin)) },
    peorMomento: { mediana: r2(pct(peor, 0.5)), p10: r2(pct(peor, 0.1)), peor: r2(Math.min(...peor)) },
  });
  const n = res.length;
  const difs = res.map((r) => r.g - r.p);
  return {
    casos: n,
    golpe: una(res.map((r) => r.g), res.map((r) => r.gPeor)),
    plan: { ...una(res.map((r) => r.p), res.map((r) => r.pPeor)), invertidoMedianaEur: Math.round(pct(res.map((r) => r.inv), 0.5)), agotaPresupuestoPct: r1((res.filter((r) => r.inv >= PRESUPUESTO - 1e-6).length / n) * 100) },
    golpeGanaAlPlanPct: r1((difs.filter((d) => d > 0).length / n) * 100),
    diferenciaEurMediana: Math.round(pct(difs, 0.5) * PRESUPUESTO),
    diferenciaEur: { p10: Math.round(pct(difs, 0.1) * PRESUPUESTO), p90: Math.round(pct(difs, 0.9) * PRESUPUESTO) },
  };
}

function alHorizonte(x, sem) {
  const peorHasta = (v) => Math.min(...v.slice(0, sem + 1));
  return { g: x.golpe.serie[sem], p: x.plan.serie[sem], gPeor: peorHasta(x.golpe.serie), pPeor: peorHasta(x.plan.serie), inv: x.invertidoSerie[sem] };
}

export function montecarlo(cReal, lr, { caminos = 5000, semanas = SEMANAS, B = 30, centrar = false, semilla = 11 } = {}) {
  let s = semilla >>> 0;
  const rnd = () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const mu = centrar ? lr.reduce((a, b) => a + b, 0) / lr.length : 0;
  const dias = semanas * 7 + 1;
  const semilla0 = cReal.slice(-MEDIA);
  const alH = [], dos = [];
  for (let k = 0; k < caminos; k++) {
    const c = semilla0.slice();
    let px = c[c.length - 1];
    while (c.length < MEDIA + dias) {
      const i0 = Math.floor(rnd() * (lr.length - B));
      for (let i = 0; i < B && c.length < MEDIA + dias; i++) { px *= Math.exp(lr[i0 + i] - mu); c.push(px); }
    }
    const x = golpeYPlan(c, MEDIA, semanas);
    alH.push(alHorizonte(x, HALVING_SEM));
    dos.push(alHorizonte(x, semanas));
  }
  return { alHalving: resumen(alH), dosAnos: resumen(dos) };
}

export async function estudiar(rows) {
  const c = rows.map((r) => r.c), f = rows.map((r) => r.fecha);
  const idx = (fecha) => { const t = Date.parse(fecha); const i = f.findIndex((x) => Date.parse(x) >= t); return i < 0 ? -1 : i; };
  // 1) historia
  const historia = {};
  for (const [nombre, sem] of [['alHalving', HALVING_SEM], ['dosAnos', SEMANAS]]) {
    const todos = [], comoHoy = [];
    for (let i = MEDIA; i + sem * 7 <= c.length; i++) {
      if (new Date(Date.parse(f[i])).getUTCDay() !== 1) continue;
      const x = golpeYPlan(c, i, sem);
      const h = alHorizonte(x, sem);
      todos.push(h);
      if (x.mayer >= MAYER_HOY[0] && x.mayer <= MAYER_HOY[1]) comoHoy.push(h);
    }
    historia[nombre] = { todos: resumen(todos), conMayerComoHoy: comoHoy.length ? resumen(comoHoy) : null };
  }
  // 2) el mismo momento del ciclo
  const diasDesde = Math.round((Date.parse(f[f.length - 1]) + D - Date.parse(HALVINGS[HALVINGS.length - 1])) / D);
  const analogos = [];
  for (const h of HALVINGS.slice(0, -1)) {
    const fecha = new Date(Date.parse(h) + diasDesde * D).toISOString().slice(0, 10);
    const i = idx(fecha);
    if (i < MEDIA) { analogos.push({ halving: h, empezaria: fecha, nota: 'sin datos suficientes (los cierres empiezan el ' + f[0] + ')' }); continue; }
    const sem = Math.min(SEMANAS, Math.floor((c.length - i - 1) / 7));
    const x = golpeYPlan(c, i, sem);
    const a = alHorizonte(x, Math.min(HALVING_SEM, sem)), b = alHorizonte(x, sem);
    analogos.push({ halving: h, empezaria: f[i], mayer: r2(x.mayer),
      alHalving: { golpe: r2(a.g), plan: r2(a.p), planInvertidoEur: Math.round(a.inv) },
      dosAnos: { golpe: r2(b.g), plan: r2(b.p), planInvertidoEur: Math.round(b.inv) },
      peorMomento: { golpe: r2(b.gPeor), plan: r2(b.pPeor) } });
  }
  // 3) Monte Carlo
  const lr = [];
  const i18 = idx('2018-01-01');
  for (let i = Math.max(1, i18); i < c.length; i++) lr.push(Math.log(c[i] / c[i - 1]));
  // el múltiplo de Mayer de hoy (último cierre / media de 200)
  const mHoy = c[c.length - 1] / (c.slice(-MEDIA).reduce((a, b) => a + b, 0) / MEDIA);
  return {
    generado: new Date().toISOString(),
    datos: { fuente: 'Bitstamp BTC/USD diario', desde: f[0], hasta: f[f.length - 1], dias: c.length, ultimoCierre: c[c.length - 1], mayerHoy: r2(mHoy) },
    reglas: { presupuestoEur: PRESUPUESTO, baseEurSemana: r2(BASE), coste: COSTE, efectivoRinde: 0, semanas: SEMANAS, semanasHastaHalving: HALVING_SEM, mayerComoHoy: MAYER_HOY, diasDesdeElHalving: diasDesde },
    aviso: 'Simulación en papel con datos pasados; no es una predicción ni una recomendación. En dólares: no incluye el cambio euro/dólar. Patrimonio = bitcoin + efectivo sin invertir, dividido entre el presupuesto.',
    historia, mismoMomentoDelCiclo: analogos,
    montecarlo: { desde2018: montecarlo(c, lr), sinTendencia: montecarlo(c, lr, { centrar: true }) },
  };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const i = process.argv.indexOf('--sin-red');
  const rows = i > 0 ? JSON.parse(fs.readFileSync(process.argv[i + 1], 'utf8')) : await bitstamp();
  const r = await estudiar(rows);
  fs.mkdirSync(SALIDA, { recursive: true });
  fs.writeFileSync(SALIDA + '/golpe.json', JSON.stringify(r, null, 1));
  console.log(JSON.stringify({ datos: r.datos, historia: r.historia, analogos: r.mismoMomentoDelCiclo, mc: r.montecarlo }, null, 1));
}
