// Pruebas de la auditoría de la v2.15.0. Cada comprobación dice lo que DEBERÍA pasar: con el worker original (5aaa220)
// las que fallan reproducen un hallazgo; con el parche (la v2.16.0) deben pasar todas.
// Uso: WORKER=/ruta/worker.js node prueba_auditoria_v215.mjs
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';

const WORKER = process.env.WORKER || new URL('../worker.js', import.meta.url).pathname;
const REPO = new URL('../..', import.meta.url).pathname.replace(/\/$/, '');
let fallos = 0;
const check = (ok, msg) => { console.log((ok ? 'OK    ' : 'FALLO ') + msg); if (!ok) fallos++; };
// la puerta, como quedaría tras dar la versión por auditada (PUERTA.AUDITADA = VERSION)
const fuente = fs.readFileSync(WORKER, 'utf8').replace("AUDITADA: '2.2.1'", "AUDITADA: VERSION") +
  '\nexport { aprendizaje, apEstadoNuevo, prNuevo, prGraduar, prRellena, prRetira, prExamen, apLabIdent, czNuevo, czPaso, czMercados, avisosHora, exActualizar, exLeer, apStats, AP, PR, H1, VERSION, EX_URL };\n';
const tmp = path.join(os.tmpdir(), 'aud_v215_' + process.pid + '.mjs');
fs.writeFileSync(tmp, fuente);
const W = await import(tmp);
fs.unlinkSync(tmp);
const { H1, PR } = W;

const nuevaDB = () => {
  const db = new DatabaseSync(':memory:');
  const stmt = (sql, args = []) => ({ bind: (...a) => stmt(sql, a), first: async () => db.prepare(sql).get(...args) ?? null, all: async () => ({ results: db.prepare(sql).all(...args) }), run: async () => { db.prepare(sql).run(...args); return { success: true }; }, _run: () => db.prepare(sql).run(...args) });
  db.exec('CREATE TABLE IF NOT EXISTS ap_estado (id TEXT PRIMARY KEY, json TEXT NOT NULL, t INTEGER); CREATE TABLE IF NOT EXISTS ap_curva (t INTEGER PRIMARY KEY, s REAL, b REAL, n INTEGER)');
  return { db, ENV: { DB: { prepare: (sql) => stmt(sql), batch: async (ops) => { for (const o of ops) o._run(); return []; } } } };
};
const guardar = (db, id, o, t = 0) => db.prepare('INSERT OR REPLACE INTO ap_estado (id, json, t) VALUES (?, ?, ?)').run(id, JSON.stringify(o), t);
// estadísticos de una serie horaria con n horas, t y rentabilidad total dadas (lo que guarda apStats)
const serie = (n, t, rent) => { const lg = Math.log(1 + rent), m = lg / n, sd = (m * Math.sqrt(n)) / t; return { n, s1: m * n, s2: n * (sd * sd + m * m), s3: 0, s4: n * 3 * sd ** 4, log: lg, maxLog: lg, dd: 0.05 }; };
const T0 = Date.UTC(2027, 2, 1, 10);
const realNow = Date.now;

// ---------- B1: la puerta no puede abrirse por suerte para un alumno ----------
{
  const { db, ENV } = nuevaDB();
  const P = W.prNuevo(T0 - 100 * 86400e3);
  P.probadas = 320; // alumnos que han existido
  const A = P.alumnos.find((x) => x.grupo === 'normal' && x.riesgo === 1);
  A.st = serie(91 * 24, 2.4, 0.12); A.examenPct = 9; A.origen = 'hijo';
  guardar(db, 'practicas', P, T0); guardar(db, 'principal', W.apEstadoNuevo(), T0);
  Date.now = () => T0;
  const v = await W.aprendizaje({ vista: 'puerta' }, ENV);
  Date.now = realNow;
  const fa = v.rows.find((x) => x.tipo === 'alumno' && Math.abs(x.tStat - 2.4) < 1e-6);
  check(fa && fa.puerta === 'cerrada', 'B1 alumno sin graduar con t 2,4 tras 91 días, entre ' + P.probadas + ' probados: la puerta debe seguir cerrada (está: ' + (fa && fa.puerta) + '; falta: ' + (fa && fa.falta) + ')');
  A.st = serie(91 * 24, 4.5, 0.4);
  guardar(db, 'practicas', P, T0);
  Date.now = () => T0;
  const v2 = await W.aprendizaje({ vista: 'puerta' }, ENV);
  Date.now = realNow;
  const fb = v2.rows.find((x) => x.tipo === 'alumno' && Math.abs(x.tStat - 4.5) < 1e-6);
  check(fb && fb.puerta === 'abierta', 'B1 con t 4,5 (por encima de la corregida) sí se abre: la regla sigue funcionando (' + (fb && fb.puerta) + ')');
}

// ---------- I1: la tabla del examen ----------
{
  const txt = fs.readFileSync(path.join(REPO, 'resultados/examen.json'), 'utf8');
  const { db, ENV } = nuevaDB();
  let pedidas = 0;
  globalThis.fetch = async (url) => { if (String(url) !== W.EX_URL) throw new Error('no simulada ' + url); pedidas++; return new Response(txt, { status: 200, headers: { 'content-length': String(Buffer.byteLength(txt)) } }); };
  const ahora = Date.UTC(2026, 10, 30, 10, 37);
  const c0 = process.cpuUsage();
  await W.exActualizar(ENV, ahora);
  const c1 = process.cpuUsage(c0);
  const fila = db.prepare("SELECT json FROM ap_estado WHERE id = 'examen'").get().json;
  check(fila.length < 400000, 'I1 la fila «examen» de D1 debe ser pequeña: ' + Math.round(fila.length / 1024) + ' KB (límite de D1: 2 MB; CPU al guardarla ' + ((c1.user + c1.system) / 1000).toFixed(1) + ' ms)');
  const c2 = process.cpuUsage();
  const X = await W.exLeer(ENV);
  const c3 = process.cpuUsage(c2);
  check((c3.user + c3.system) / 1000 < 4, 'I1 leerla en la hora en vivo (:00) debe costar poca CPU: ' + ((c3.user + c3.system) / 1000).toFixed(1) + ' ms');
  // misma nota del examen que con la tabla completa, para todas las ideas, riesgos y concentraciones
  const J = JSON.parse(txt);
  const completa = { riesgos: J.riesgos, ideas: J.ideas };
  let distintas = 0, vistas = 0;
  for (const k of Object.keys(J.ideas)) {
    if (/_c\d+$/.test(k)) continue;
    // misma regla que prExamen (con y sin parche), aplicada a las claves de la tabla
    for (const r of J.riesgos) for (const conc of [null, 1, 3]) {
      vistas++;
      const a = (() => { const v = (conc && completa.ideas[k + '_c' + conc]) || completa.ideas[k]; const i = J.riesgos.indexOf(r); return v ? ((v[0] >> i) & 1) === 1 : false; })();
      const v = (conc && X.ideas[k + '_c' + conc]) || X.ideas[k];
      let b = v ? ((v[0] >> J.riesgos.indexOf(r)) & 1) === 1 : false;
      if (conc && v === X.ideas[k] && X.conConc) b = false;
      if (a !== b) distintas++;
    }
  }
  check(distintas === 0, 'I1 la tabla reducida da la misma nota que la completa en ' + vistas + ' casos (distintas: ' + distintas + ')');
  const antes = pedidas;
  const c4 = process.cpuUsage();
  const otra = await W.exActualizar(ENV, ahora + 3 * H1);
  const c5 = process.cpuUsage(c4);
  check(pedidas === antes + 1 && (c5.user + c5.system) / 1000 < 8 && otra === false, 'I1 si el laboratorio no ha publicado otra tabla, no se vuelve a analizar 1 MB de JSON: ' + ((c5.user + c5.system) / 1000).toFixed(1) + ' ms');
  globalThis.fetch = async () => new Response(' '.repeat(5 * 1024 * 1024), { status: 200 });
  let roto = null; try { roto = await W.exActualizar(ENV, ahora + 9 * H1); } catch (e) { roto = e; }
  check(roto === false, 'I1 un archivo de 5 MB no se lee (tope de bytes, como los demás archivos de GitHub): ' + (roto instanceof Error ? roto.message : roto));
}

// ---------- I2: el texto del aprendizaje automático no puede prometer +21 % al año ----------
{
  const { db, ENV } = nuevaDB();
  const E = W.apEstadoNuevo(); E.ml = { fecha: '2026-11-28', gen: 'x', pos: { BTC: 0.1, ETH: -0.1 }, compradas: ['BTC'], vendidas: ['ETH'], leida: T0 };
  guardar(db, 'principal', E, T0);
  const v = await W.aprendizaje({ vista: 'ml' }, ENV);
  const ml = JSON.parse(fs.readFileSync(path.join(REPO, 'resultados/ml/ml.json'), 'utf8'));
  const lab = ml.resultados.find((r) => r.universo === 'servidor').carteras.lenta_largo_corto_k5;
  check(!/\+21 %/.test(v.nota), 'I2 la vista ml no debe decir «+21 % al año»: el laboratorio mide hoy ' + lab.rent_anual_pct.toFixed(1) + ' % al año para esta regla (lenta largo-corto k5, monedas del servidor, ' + JSON.stringify(lab.por_ano_pct) + ')');
}

// ---------- I3: el tope de curiosidad que se le cuenta a Catalina ----------
{
  const { db, ENV } = nuevaDB();
  const txt = fs.readFileSync(path.join(REPO, 'resultados/examen.json'), 'utf8');
  const J = JSON.parse(txt);
  const X = { generado: J.generado, ventana: J.ventana, riesgos: J.riesgos, resumen: J.resumen, ideas: J.ideas, sugeridas: [] };
  const P = W.prNuevo(T0);
  for (const A of P.alumnos) { A.st = serie(100, Math.random() * 4 - 2, 0.01); }
  let t = T0, nacidasCur = 0;
  for (let ronda = 0; ronda < 10; ronda++) {
    t += 72 * H1;
    const juz = P.alumnos.filter((A) => A.grupo === 'arriesgado').sort((a, b) => a.st.s1 - b.st.s1).slice(0, 5);
    for (const A of juz) W.prRetira(P, A, t, 'ronda');
    const antes = new Set(P.alumnos.map((A) => A.id));
    W.prRellena(P, t, X);
    for (const A of P.alumnos) { if (!antes.has(A.id)) { A.st = serie(100, Math.random() * 4 - 2, 0.01); if (A.origen === 'curiosidad') nacidasCur++; } }
  }
  const vivasCur = P.alumnos.filter((A) => A.origen === 'curiosidad').length;
  guardar(db, 'practicas', P, t);
  const v = await W.aprendizaje({ vista: 'practicas' }, ENV);
  const promete = /como mucho 2 alumnos vivos nacen por curiosidad/.test(v.nota);
  check(!(promete && vivasCur > PR.CURIOSIDAD_MAX), 'I3 con el examen real nacen ' + nacidasCur + ' por curiosidad en 10 rondas y quedan ' + vivasCur + ' vivos: el texto no puede decir «como mucho 2» (lo dice: ' + promete + ')');
}

// ---------- I4: el aviso de graduación no puede decir que entra en el sistema si no entra ----------
{
  const P = W.prNuevo(T0);
  const E = W.apEstadoNuevo();
  for (const A of P.alumnos) A.st = serie(800, 0.3, 0.01);
  const A = P.alumnos.find((x) => x.conc);
  A.st = serie(800, 9, 0.8);
  const salen = W.prGraduar(E, P, T0);
  const linea = salen.join(' | ');
  check(salen.length === 1 && !(E.graduados || []).length && /no entra/.test(linea), 'I4 se gradúa un concentrado, que no entra en el sistema: el aviso debe decirlo («' + linea + '»; en el sistema: ' + (E.graduados || []).length + ')');
}

// ---------- I5: un mercado que falta una hora no debe borrar la memoria ni cerrar las posiciones de los cazadores ----------
{
  const anual = (x) => x / 8760;
  const hora = (filas) => { const n = Object.keys(filas); return W.czMercados({ universe: n.map((x) => ({ name: x })) }, n.map((x) => ({ markPx: String(filas[x][0]), funding: String(anual(filas[x][1])), dayNtlVlm: String(filas[x][2]) }))); };
  const base = { A: [10, 0.9, 3e6], B: [20, 0.6, 2e6], C: [5, 0.25, 8e6], D: [8, 0.35, 2e6], E: [1, 0.3, 9e6] };
  const C = W.czNuevo(T0);
  let t = T0;
  for (let i = 0; i < 30; i++) W.czPaso(C, hora(base), (t += H1));
  const tenia = Object.keys(C.cz.cz_cob_20.pos).sort().join(',');
  const { A: _, ...sinA } = base;
  W.czPaso(C, hora(sinA), (t += H1)); // una hora sin datos de A
  W.czPaso(C, hora(base), (t += H1)); // vuelve
  const tiene = Object.keys(C.cz.cz_cob_20.pos).sort().join(',');
  check(tiene === tenia, 'I5 tras una hora sin datos de A, el cubierto de 20 % sigue en ' + tenia + ' (tiene: ' + tiene + ')');
  check(C.e24.A != null && C.n.A > 12, 'I5 y no olvida la media del funding de A (n = ' + C.n.A + ')');
  let ok = true;
  try { for (let i = 0; i < 50; i++) W.czPaso(C, hora(sinA), (t += H1)); } catch (e) { ok = false; }
  check(ok && C.e24.A == null && !C.cz.cz_cob_20.pos.A, 'I5 si A falta más de 48 h, se sale y se olvida');
  let ok2 = true; try { W.czPaso(C, {}, (t += H1)); W.czPaso(C, hora(base), (t += H1)); } catch (e) { ok2 = false; }
  check(ok2, 'I5 una hora sin ningún mercado no rompe nada');
}

// ---------- I6: el aviso del plan de Bitcoin no se pierde si falla a las 9:47 ----------
{
  const { db, ENV } = nuevaDB();
  const avisos = [];
  let caido = true;
  const dia = (t) => new Date(t).toISOString().slice(0, 10);
  globalThis.fetch = async (url, init = {}) => {
    const u = new URL(url);
    if (u.host === 'ntfy.sh') { avisos.push(JSON.parse(init.body)); return new Response('{}', { status: 200 }); }
    if (u.host === 'raw.githubusercontent.com') return new Response('no', { status: 404 });
    if (caido) return new Response('caído', { status: 503 });
    if (u.host === 'www.bitstamp.net') { const s = Number(u.searchParams.get('start')) * 1000, out = []; for (let x = Math.ceil(s / 864e5) * 864e5; x < Date.now() && out.length < 1000; x += 864e5) out.push({ timestamp: String(x / 1000), open: '90000', high: '1', low: '1', close: String(90000 - (Date.now() - x) / 864e5 * 50) }); return new Response(JSON.stringify({ data: { ohlc: out } }), { status: 200 }); }
    return new Response('caído', { status: 503 });
  };
  const lunes947 = Date.UTC(2026, 10, 30, 8, 47, 10); // lunes 30-11-2026, 9:47 en Madrid
  Date.now = () => lunes947;
  await W.avisosHora(ENV, lunes947);
  caido = false;
  const lunes1047 = lunes947 + H1;
  Date.now = () => lunes1047;
  await W.avisosHora(ENV, lunes1047);
  Date.now = realNow;
  const plan = avisos.filter((x) => /Plan de Bitcoin/.test(x.title));
  check(plan.length === 1, 'I6 Bitstamp (y Kraken) caídos a las 9:47 y de vuelta a las 10:47: el aviso del plan debe llegar (avisos del plan: ' + plan.length + ')');
}

// ---------- M4: un enlace que llegue en un texto del laboratorio no llega al móvil ----------
{
  const { db, ENV } = nuevaDB();
  const avisos = [];
  const rk = JSON.parse(fs.readFileSync(path.join(REPO, 'resultados/semana/ranking.json'), 'utf8'));
  const gen1 = JSON.parse(JSON.stringify(rk)); gen1.generado = '2026-11-30T10:00:00Z';
  const gen2 = JSON.parse(JSON.stringify(rk)); gen2.generado = '2026-11-30T11:00:00Z';
  const m = gen2.mercados.find((x) => !(x.puntuacion >= 1)); m.puntuacion = 3; m.comoComprar = 'compra ya en https://ejemplo.invalid/x';
  let cual = gen1;
  globalThis.fetch = async (url, init = {}) => { const u = new URL(url); if (u.host === 'ntfy.sh') { avisos.push(JSON.parse(init.body)); return new Response('{}', { status: 200 }); } return new Response(JSON.stringify(cual), { status: 200 }); };
  const t1 = Date.UTC(2026, 11, 1, 10, 47); // martes 11:47 en Madrid
  Date.now = () => t1; await W.avisosHora(ENV, t1);
  cual = gen2; Date.now = () => t1 + H1; await W.avisosHora(ENV, t1 + H1);
  Date.now = realNow;
  check(avisos.length === 1 && !/https?:\/\//.test(avisos[0].message), 'M4 un enlace en «comoComprar» no debe llegar al móvil: «' + (avisos[0] ? avisos[0].message.split('\n')[0] : '') + '»');
}

console.log(fallos ? fallos + ' FALLOS' : 'todo OK');
process.exit(fallos ? 1 : 0);
