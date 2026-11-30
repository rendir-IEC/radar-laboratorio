// Simulación de 2 años de compras semanales de bitcoin (encargo de Catalina, 30-11-2026). Solo publica resultados.
//
// Dos formas de comprar cada lunes, con el cierre del domingo:
//   fijo: siempre la base (962 € / 12 = 80,17 €);
//   plan: la base × el tramo del múltiplo de Mayer (precio / media de 200 días), la regla del plan de Bitcoin.
// Coste de cada compra: 0,40 % (Kraken Pro con orden limitada, nivel de entrada). En dólares (sin el cambio euro/dólar).
//
// Tres miradas, ninguna es una predicción:
//   1) historia: cada lunes desde 2015 como si se empezara ese día, 72 semanas (hasta el halving de abril de 2028) y 104;
//   2) el mismo momento del ciclo: empezar ~954 días después de cada halving anterior (hoy: 954 días desde el de 2024);
//   3) caminos inventados (Monte Carlo) con trozos de 30 días de la historia: desde 2018 y sin tendencia (la subida media
//      quitada: solo el riesgo).
// Uso: node laboratorio/plan/dos_anos.mjs /tmp/plan [--sin-red archivo.json]
import fs from 'node:fs';

const SALIDA = process.argv[2] || '/tmp/plan';
const BASE = 962 / 12;
const COSTE = 0.004;
const MEDIA = 200;
const TRAMOS = [[0.8, 2], [1.0, 1.5], [1.5, 1], [2.4, 0.5], [Infinity, 0]];
const SEMANAS = 104, HALVING_SEM = 72;
const HALVINGS = ['2012-11-28', '2016-07-09', '2020-05-11', '2024-04-20'];
const D = 864e5;

export function veces(m) { for (const [h, x] of TRAMOS) if (m < h) return x; return 0; }

// Una cuenta de compras semanales sobre cierres diarios c[] (con al menos MEDIA días antes de `ini`). Cada 7 días desde
// `ini` compra con el cierre del día anterior (el «domingo»). Devuelve la serie semanal {invertido, valor} y el final.
export function cuenta(c, ini, semanas, forma) {
  let btc = 0, inv = 0;
  const serie = [];
  let suma = 0;
  for (let k = ini - MEDIA; k < ini; k++) suma += c[k];
  // suma = media de 200 cierres que acaban en ini-1
  let j = ini; // día en curso
  for (let s = 0; s <= semanas; s++) {
    const dia = ini + s * 7;
    while (j < dia) { suma += c[j] - c[j - MEDIA]; j++; } // la media que acaba en dia-1
    const px = c[dia - 1];
    const valor = btc * px;
    serie.push({ invertido: inv, valor });
    if (s === semanas) break;
    const m = px / (suma / MEDIA);
    const eur = forma === 'plan' ? BASE * veces(m) : BASE;
    if (eur > 0) { btc += (eur * (1 - COSTE)) / px; inv += eur; }
  }
  const fin = serie[serie.length - 1];
  let peor = Infinity;
  for (const x of serie) if (x.invertido >= 4 * BASE) peor = Math.min(peor, x.valor / x.invertido);
  return { serie, invertido: fin.invertido, valor: fin.valor, veces: fin.invertido > 0 ? fin.valor / fin.invertido : null, peorMomento: Number.isFinite(peor) ? peor : null };
}

const pct = (xs, p) => { const v = xs.slice().sort((a, b) => a - b); if (!v.length) return null; const i = (v.length - 1) * p, a = Math.floor(i), b = Math.ceil(i); return v[a] + (v[b] - v[a]) * (i - a); };
const r2 = (x) => (x == null ? null : Math.round(x * 100) / 100);
function resumen(res) {
  const vx = res.map((r) => r.veces).filter((x) => x != null), pm = res.map((r) => r.peorMomento).filter((x) => x != null);
  return { casos: vx.length, ganaPct: Math.round((vx.filter((x) => x > 1).length / vx.length) * 1000) / 10,
    veces: { p10: r2(pct(vx, 0.1)), p25: r2(pct(vx, 0.25)), mediana: r2(pct(vx, 0.5)), p75: r2(pct(vx, 0.75)), p90: r2(pct(vx, 0.9)), peor: r2(Math.min(...vx)), mejor: r2(Math.max(...vx)) },
    invertidoMedianaEur: Math.round(pct(res.map((r) => r.invertido), 0.5)),
    peorMomento: { mediana: r2(pct(pm, 0.5)), p10: r2(pct(pm, 0.1)), peor: r2(Math.min(...pm)) } };
}

// Monte Carlo con trozos de B días de los rendimientos log de lr[] (si `centrar`, sin tendencia), sembrado con los últimos
// MEDIA cierres reales. Devuelve percentiles por semana del valor y lo invertido, y el resumen final.
export function montecarlo(cReal, lr, { caminos = 5000, semanas = SEMANAS, B = 30, centrar = false, semilla = 7, forma = 'plan' } = {}) {
  let s = semilla >>> 0;
  const rnd = () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const mu = centrar ? lr.reduce((a, b) => a + b, 0) / lr.length : 0;
  const dias = semanas * 7 + 1;
  const sem = Array.from({ length: semanas + 1 }, () => []), inv = Array.from({ length: semanas + 1 }, () => []);
  const finales = [];
  const semilla0 = cReal.slice(-MEDIA);
  for (let p = 0; p < caminos; p++) {
    const c = semilla0.slice();
    let px = c[c.length - 1];
    while (c.length < MEDIA + dias) {
      const k = Math.floor(rnd() * (lr.length - B));
      for (let i = 0; i < B && c.length < MEDIA + dias; i++) { px *= Math.exp(lr[k + i] - mu); c.push(px); }
    }
    const r = cuenta(c, MEDIA, semanas, forma);
    r.serie.forEach((x, i) => { sem[i].push(x.valor); inv[i].push(x.invertido); });
    finales.push(r);
  }
  const bandas = sem.map((v, i) => ({ semana: i, invertido: Math.round(pct(inv[i], 0.5)), p10: Math.round(pct(v, 0.1)), p25: Math.round(pct(v, 0.25)), mediana: Math.round(pct(v, 0.5)), p75: Math.round(pct(v, 0.75)), p90: Math.round(pct(v, 0.9)) }));
  return { bandas, final: resumen(finales), alHalving: resumen(finales.map((r) => { const x = r.serie[HALVING_SEM]; return { invertido: x.invertido, valor: x.valor, veces: x.invertido ? x.valor / x.invertido : null, peorMomento: r.peorMomento }; })) };
}

export async function bitstamp() {
  const filas = [];
  let desde = Math.floor(Date.UTC(2015, 0, 1) / 1000);
  for (let pag = 0; pag < 10; pag++) {
    const r = await fetch(`https://www.bitstamp.net/api/v2/ohlc/btcusd/?step=86400&limit=1000&start=${desde}`, { headers: { 'User-Agent': 'radar-laboratorio/1.0' } });
    if (!r.ok) throw new Error('Bitstamp ' + r.status);
    const j = await r.json();
    const v = (j.data && j.data.ohlc) || [];
    if (!v.length) break;
    for (const x of v) filas.push({ fecha: new Date(Number(x.timestamp) * 1000).toISOString().slice(0, 10), c: +x.close });
    const ult = Number(v[v.length - 1].timestamp);
    if (ult <= desde) break;
    desde = ult + 86400;
    if (v.length < 1000) break;
  }
  const hoy = new Date().toISOString().slice(0, 10);
  const m = new Map(filas.filter((f) => f.fecha < hoy && f.c > 0).map((f) => [f.fecha, f]));
  return [...m.values()].sort((a, b) => (a.fecha < b.fecha ? -1 : 1));
}

export async function estudiar(rows) {
  const c = rows.map((r) => r.c), f = rows.map((r) => r.fecha);
  const idx = (fecha) => { const t = Date.parse(fecha); let i = f.findIndex((x) => Date.parse(x) >= t); return i < 0 ? -1 : i; };
  // 1) historia: cada lunes con 200 días antes
  const hist = {};
  for (const forma of ['fijo', 'plan']) {
    for (const [nombre, sem] of [['alHalving', HALVING_SEM], ['dosAnos', SEMANAS]]) {
      const res = [];
      for (let i = MEDIA; i + sem * 7 <= c.length; i++) {
        if (new Date(Date.parse(f[i])).getUTCDay() !== 1) continue; // lunes
        res.push(cuenta(c, i, sem, forma));
      }
      (hist[forma] = hist[forma] || {})[nombre] = resumen(res);
    }
  }
  // 2) el mismo momento del ciclo
  const diasDesde = Math.round((Date.parse(f[f.length - 1]) + D - Date.parse(HALVINGS[HALVINGS.length - 1])) / D);
  const analogos = [];
  for (const h of HALVINGS.slice(0, -1)) {
    const fecha = new Date(Date.parse(h) + diasDesde * D).toISOString().slice(0, 10);
    const i = idx(fecha);
    if (i < MEDIA) { analogos.push({ halving: h, empezaria: fecha, nota: 'sin datos suficientes (los cierres empiezan el ' + f[0] + ')' }); continue; }
    const fila = { halving: h, empezaria: f[i] };
    for (const forma of ['fijo', 'plan']) {
      const a = cuenta(c, i, Math.min(SEMANAS, Math.floor((c.length - i - 1) / 7)), forma);
      const x = a.serie[Math.min(HALVING_SEM, a.serie.length - 1)];
      fila[forma] = { alHalving: { invertidoEur: Math.round(x.invertido), valorEur: Math.round(x.valor), veces: r2(x.valor / x.invertido) }, dosAnos: { invertidoEur: Math.round(a.invertido), valorEur: Math.round(a.valor), veces: r2(a.veces) }, peorMomento: r2(a.peorMomento) };
    }
    analogos.push(fila);
  }
  // 3) Monte Carlo
  const lr = [];
  const i18 = idx('2018-01-01');
  for (let i = Math.max(1, i18); i < c.length; i++) lr.push(Math.log(c[i] / c[i - 1]));
  const mc = {
    desde2018: { plan: montecarlo(c, lr, { forma: 'plan' }), fijo: montecarlo(c, lr, { forma: 'fijo' }) },
    sinTendencia: { plan: montecarlo(c, lr, { forma: 'plan', centrar: true }), fijo: montecarlo(c, lr, { forma: 'fijo', centrar: true }) },
  };
  const subidaMedia2018 = Math.exp((lr.reduce((a, b) => a + b, 0) / lr.length) * 365) - 1;
  return {
    generado: new Date().toISOString(), datos: { fuente: 'Bitstamp BTC/USD diario', desde: f[0], hasta: f[f.length - 1], dias: c.length, ultimoCierre: c[c.length - 1] },
    reglas: { baseEurSemana: r2(BASE), coste: COSTE, media: MEDIA, tramos: TRAMOS.map(([h, x]) => [Number.isFinite(h) ? h : null, x]), semanas: SEMANAS, semanasHastaHalving: HALVING_SEM, diasDesdeElHalving: diasDesde, subidaMediaAlAnoDesde2018Pct: r2(subidaMedia2018 * 100) },
    aviso: 'Simulación en papel con datos pasados; no es una predicción ni una recomendación. En dólares: no incluye el cambio euro/dólar.',
    historia: hist, mismoMomentoDelCiclo: analogos, montecarlo: mc,
  };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const i = process.argv.indexOf('--sin-red');
  const rows = i > 0 ? JSON.parse(fs.readFileSync(process.argv[i + 1], 'utf8')) : await bitstamp();
  const r = await estudiar(rows);
  fs.mkdirSync(SALIDA, { recursive: true });
  fs.writeFileSync(SALIDA + '/dos_anos.json', JSON.stringify(r, null, 1));
  const h = r.historia, mc = r.montecarlo;
  console.log(JSON.stringify({ datos: r.datos, reglas: r.reglas, historiaPlan: h.plan, historiaFijo: h.fijo, analogos: r.mismoMomentoDelCiclo, mc2018: mc.desde2018.plan.final, mcSin: mc.sinTendencia.plan.final }, null, 1));
}
