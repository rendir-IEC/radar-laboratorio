// Pruebas de la v2.15.0 (Catalina: «súbelo, sé estricto» y «necesito más, sube la exigencia»): un cazador cubierto solo
// pasa la puerta del dinero real si gana claramente más que el dinero sin riesgo: el listón (sin riesgo + 8 puntos al año)
// en la prueba solo con monedas que tienen contado (8.000 h, t ≥ 3, la mitad en cada medio año) y en papel (180 días,
// t ≥ 3, a ese ritmo, sin caer más del 2 % y solo con monedas con contado). Con el listón sin revisar, examen incompleto.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';

let fallos = 0;
const check = (ok, msg) => { console.log((ok ? 'OK    ' : 'FALLO ') + msg); if (!ok) fallos++; };
const fuente = fs.readFileSync(new URL('../worker.js', import.meta.url), 'utf8') +
  '\nexport { aprendizaje, czNuevo, czHistLimpia, pcExamen, pcListon, pcCaducado, comiteReglas, PUERTA, PUERTA_CUBIERTO, CZ_CAZADORES, H1, VERSION };\n';
const tmp = path.join(os.tmpdir(), 'worker_v215_' + process.pid + '.mjs');
fs.writeFileSync(tmp, fuente);
const W = await import(tmp);
fs.unlinkSync(tmp);
const { H1, PUERTA_CUBIERTO: PC } = W;

check(/^2\.(1[5-9]|[2-9]\d)\.\d+/.test(W.VERSION) || /^[3-9]\./.test(W.VERSION), 'versión ' + W.VERSION);
const L = W.pcListon();
check(L === 12.55 && PC.PRIMA === 8 && PC.T === 3 && PC.DIAS === 180 && PC.CAIDA_MAX === 2 && PC.HORAS_MIN === 8000 && PC.PAPEL_SOLO_CONTADO === false, 'listón = sin riesgo ' + PC.SIN_RIESGO_PCT + ' % + ' + PC.PRIMA + ' puntos = ' + L + ' % (redondeado); t 3, 180 días, caída 2 %, 8.000 h');

const hoy = Date.parse(PC.SIN_RIESGO_FECHA + 'T00:00:00Z') + 13 * 864e5; // 13 días después de la subasta (hoy, el 20-12-2026), dentro del plazo
check(!W.pcCaducado(hoy) && W.pcCaducado(hoy + 40 * 864e5) && !W.pcCaducado(Date.parse(PC.SIN_RIESGO_FECHA + 'T00:00:00Z') + PC.SIN_RIESGO_DIAS * 864e5), 'el listón caduca a los ' + PC.SIN_RIESGO_DIAS + ' días sin revisar');

const con = (rent, t, mitades, extra = {}) => ({ rentAnualPct: 14.6, t: 39, contado: { rentAnualPct: rent, t, horas: 8760, caidaMaxPct: 0.1, monedas: ['BTC', 'ETH'], nMonedas: 6, mitades }, ...extra });
let e = W.pcExamen(con(15, 5, [7, 6.3]), hoy);
check(e.ex === true && /Aprueba/.test(e.txt) && /al menos la mitad en cada medio año/.test(e.txt) && /solo con las 6 monedas/.test(e.txt), 'gana 15 % con t 5 y los dos medios años por encima de la mitad: aprueba');
e = W.pcExamen(con(12, 5, [6, 6]), hoy);
check(e.ex === false, 'un 12 % ya no basta (antes, con 5 puntos, sí)');
e = W.pcExamen(con(L - 0.01, 30, [5, 5]), hoy);
check(e.ex === false && /menos que el listón/.test(e.txt), 'justo por debajo del listón: suspende (' + e.txt.split('Suspende: ')[1] + ')');
e = W.pcExamen(con(L, 30, [L / 2, L / 2]), hoy);
check(e.ex === true, 'justo en el listón y en la mitad en cada medio año: aprueba');
e = W.pcExamen(con(15, 30, [14, 1]), hoy);
check(e.ex === false && /medio año/.test(e.txt) && /hace falta \+6,3 % en cada uno/.test(e.txt) && !/menos que el listón/.test(e.txt), 'un medio año flojo basta para suspender aunque el año gane, y dice cuánto hace falta');
e = W.pcExamen(con(15, 2.5, [8, 7]), hoy);
check(e.ex === false && /t por debajo de 3/.test(e.txt), 'con t 2,5 (por debajo de 3), suspende');
e = W.pcExamen({ ...con(15, 9, [8, 8]), contado: { ...con(15, 9, [8, 8]).contado, horas: 300 } }, hoy);
check(e.ex === false && /solo 300 horas/.test(e.txt), 'una prueba de solo 300 horas suspende');
let roto1 = null; try { roto1 = W.pcExamen({ rentAnualPct: 15, t: 20, contado: { rentAnualPct: 15, t: null, horas: 8760, mitades: [8, 8] } }, hoy); } catch (err) { roto1 = err; }
check(roto1 && roto1.ex === false && !(roto1 instanceof Error) && /t \?/.test(roto1.txt), 'sin monedas ni t en la prueba con contado: suspende sin romperse');
let roto2 = null; try { roto2 = W.pcExamen({ rentAnualPct: 15, t: null }, hoy); } catch (err) { roto2 = err; }
check(roto2 && !(roto2 instanceof Error), 'con t nula en la prueba de siempre, tampoco se rompe');
e = W.pcExamen(con(15, 30, null), hoy);
check(e.ex === 'incompleto' && /medio año/.test(e.txt), 'sin el resultado de cada medio año: incompleto');
e = W.pcExamen(con(15, 30, [8, 8]), hoy + 40 * 864e5);
check(e.ex === 'incompleto' && /sin revisar \(desde el 0?7-12-2026\)/.test(e.txt), 'con el listón sin revisar: incompleto, aunque ganara (fecha en castellano)');
e = W.pcExamen({ rentAnualPct: 14.6, t: 39 }, hoy);
check(e.ex === 'incompleto' && /falta comprobarlo/.test(e.txt), 'sin prueba con contado y ganando con todas: incompleto, como antes');
e = W.pcExamen({ rentAnualPct: -2, t: -1 }, hoy);
check(e.ex === false, 'sin prueba con contado y perdiendo con todas: suspende');
e = W.pcExamen(null, hoy);
check(e.ex === null && /Sin prueba/.test(e.txt), 'sin prueba con la historia: sin examen');
e = W.pcExamen(con(NaN, NaN, [NaN, NaN]), hoy);
check(e.ex === false, 'con números rotos no aprueba nunca');

// la historia guarda los dos medios años de la prueba con contado (y nada si faltan o no son números)
const real = JSON.parse(fs.readFileSync(new URL('../../resultados/cazadores/cazadores.json', import.meta.url), 'utf8'));
const tiene = !!(real.periodos && real.periodos.funding_contado);
const hr = W.czHistLimpia(real, 7);
if (tiene) {
  const c = hr.cazadores.cz_cob_20.contado;
  check(c && Array.isArray(c.mitades) && c.mitades.length === 2 && c.mitades.every(Number.isFinite), 'con el resultado real del laboratorio guarda los dos medios años: ' + (c && c.mitades));
}
const roto = JSON.parse(JSON.stringify(real));
if (roto.periodos.funding_contado) roto.periodos.funding_contado.cazadores.forEach((x) => { delete x.primera_mitad_pct; x.segunda_mitad_pct = 'x'; });
const hroto = W.czHistLimpia(roto, 7);
check(!tiene || (hroto.cazadores.cz_cob_20.contado && hroto.cazadores.cz_cob_20.contado.mitades === null), 'sin medios años válidos, mitades null (examen incompleto)');

// vista puerta con los datos reales de hoy y los cazadores en papel
const db = new DatabaseSync(':memory:');
const stmt = (sql, args = []) => ({ bind: (...a) => stmt(sql, a), first: async () => db.prepare(sql).get(...args) ?? null, all: async () => ({ results: db.prepare(sql).all(...args) }), run: async () => { db.prepare(sql).run(...args); return { success: true }; }, _run: () => db.prepare(sql).run(...args) });
const ENV = { DB: { prepare: (sql) => stmt(sql), batch: async (ops) => { for (const o of ops) o._run(); return []; } } };
db.exec('CREATE TABLE IF NOT EXISTS ap_estado (id TEXT PRIMARY KEY, json TEXT NOT NULL, t INTEGER)');
const T0 = Date.UTC(2026, 10, 29, 20);
const C = W.czNuevo(T0);
const cub = W.CZ_CAZADORES.filter((c) => c.modo === 'cubierto'), sin = W.CZ_CAZADORES.filter((c) => c.modo !== 'cubierto');
// en papel: el primero 100 días y +1 % (ritmo ~3,7 % al año, t alta); el segundo 200 días y +8 % (ritmo ~15 %); el tercero
// 200 días y +8 % pero con una caída del 3 %
const papel = (Z, total, n, dd = 0) => { Z.st.n = n; Z.st.log = Math.log(1 + total); Z.st.s1 = Z.st.log; Z.st.s2 = (Z.st.log * Z.st.log) / n + 1e-14; Z.st.dd = dd; };
papel(C.cz[cub[0].id], 0.01, 2400); papel(C.cz[cub[1].id], 0.08, 4800); papel(C.cz[cub[2].id], 0.08, 4800, 0.03);
papel(C.cz[sin[0].id], 0.01, 2400);
const hist = JSON.parse(JSON.stringify(hr));
// el segundo cubierto, con una prueba con contado que aprueba
hist.cazadores[cub[1].id] = { ...(hist.cazadores[cub[1].id] || { rentAnualPct: 15, t: 20, horas: 8760, caidaMaxPct: 0.2, periodo: 'funding' }), contado: { rentAnualPct: 15, t: 9, horas: 8760, caidaMaxPct: 0.1, monedas: ['BTC'], nMonedas: 6, mitades: [7, 7] } };
C.historia = hist;
db.prepare("INSERT INTO ap_estado (id, json, t) VALUES ('cazadores', ?, ?)").run(JSON.stringify(C), T0);
const ahoraReal = Date.now;
Date.now = () => hoy;
const vp = await W.aprendizaje({ vista: 'puerta' }, ENV);
Date.now = ahoraReal;
const fila = (c) => vp.rows.find((x) => x.candidato === 'Cazador: ' + c.nombre);
const f0 = fila(cub[0]), f1 = fila(cub[1]), f2 = fila(cub[2]), fs0 = fila(sin[0]);
if (tiene) check(f0.examen === false && /Suspende/.test(f0.examenTexto) && /listón/.test(f0.examenTexto), 'con los datos de hoy, el cubierto de las 5 que más pagan suspende: ' + f0.examenTexto);
check(f0.ganando === false && /a un ritmo de \+3,7 % al año \(hace falta \+12,6 %\)/.test(f0.falta) && /le faltan 80 días/.test(f0.falta) && f0.listonAnualPct === 12.55 && f0.ritmoAnualPct > 3.6 && f0.ritmoAnualPct < 3.8, 'en papel gana con t alta pero a un ritmo de 3,7 % al año: no basta, y le faltan días hasta 180 (' + f0.falta + ')');
check(f1.examen === true && f1.ganando === false && f1.falta.startsWith('en papel también usa monedas sin contado: falta su cuenta en papel solo con monedas que tienen contado') && f1.ritmoAnualPct > 15 && f1.ritmoAnualPct < 15.3 && f1.papelSoloContado === false, 'aprueba, 200 días y ~15 % al año, pero su papel incluye monedas sin contado: no cuenta (' + f1.falta + ')');
check(/ha caído un 3,0 % en papel \(como mucho 2 %\)/.test(f2.falta), 'una caída del 3 % en papel no se permite: ' + f2.falta);
check(fs0 && fs0.ganando === true && fs0.listonAnualPct === undefined, 'el listón es solo para los cubiertos: el sin cubrir gana con t ≥ 2 como antes');
if (tiene) {
  const susp = cub.filter((c) => !C.cz[c.id].retirado && c.id !== cub[1].id).map(fila).filter(Boolean);
  check(susp.length >= 3 && susp.every((x) => x.examen === false), 'con los datos de hoy suspenden todos los cubiertos (' + susp.length + ')');
}
check(vp.listonCubiertos && Math.abs(vp.listonCubiertos.anualPct - L) < 1e-9 && vp.listonCubiertos.caducado === false && /Letras/.test(vp.listonCubiertos.fuente), 'la vista dice el listón, de dónde sale y si está al día');
check(vp.condiciones.length === 5 && /\+12,6 % al año/.test(vp.condiciones.join(' ')) && /8000 horas/.test(vp.condiciones.join(' ')) && /180 días/.test(vp.condiciones.join(' ')), 'y lo explica en sus condiciones');
check(/\+12,6 %/.test(W.comiteReglas().join(' ')), 'las reglas del comité de riesgos también');
check(!JSON.stringify(vp).includes('NaN') && !JSON.stringify(vp).includes('Infinity'), 'sin NaN ni Infinity en la vista');
// con 1 hora en papel, el ritmo al año no se publica (sería enorme), y la puerta sigue cerrada por los días
const C2 = W.czNuevo(T0); C2.historia = hist; papel(C2.cz[cub[1].id], 0.002, 1);
db.prepare("UPDATE ap_estado SET json = ? WHERE id = 'cazadores'").run(JSON.stringify(C2));
Date.now = () => hoy;
const vp2 = await W.aprendizaje({ vista: 'puerta' }, ENV);
Date.now = ahoraReal;
const g1 = vp2.rows.find((x) => x.candidato === 'Cazador: ' + cub[1].nombre);
check(g1.ritmoAnualPct === null && g1.puerta === 'cerrada' && /le faltan 180 días/.test(g1.falta) && !JSON.stringify(vp2).includes('NaN') && !JSON.stringify(vp2).includes('Infinity'), 'con 1 hora en papel, sin ritmo publicado y la puerta cerrada');

console.log(fallos ? fallos + ' FALLOS' : 'todo OK');
process.exit(fallos ? 1 : 0);
