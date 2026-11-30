// Pruebas de la v2.14.0 (comité de investigación): las propuestas del comité entran las primeras en la zona de
// prácticas, cada una en el grupo de su riesgo y con su propio tope; como mucho 2 alumnos vivos por curiosidad; la
// tabla del examen guarda el origen y la probabilidad de sobreajuste (PBO); y la puerta del dinero real da por completo
// el examen de un cazador cubierto cuando el laboratorio lo repite solo con monedas que tienen contado.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';

let fallos = 0;
const check = (ok, msg) => { console.log((ok ? 'OK    ' : 'FALLO ') + msg); if (!ok) fallos++; };
const fuente = fs.readFileSync(new URL('../worker.js', import.meta.url), 'utf8') +
  '\nexport { aprendizaje, prNuevo, prRetira, prRellena, prSugeridas, prUnoNuevo, prMaestros, prGrupoDe, prClave, prLimpia, exActualizar, exPbo, czNuevo, czHistLimpia, apLabIdent, PR, H1, VERSION, EX_URL, CZ_CAZADORES };\n';
const tmp = path.join(os.tmpdir(), 'worker_v214_' + process.pid + '.mjs');
fs.writeFileSync(tmp, fuente);
const W = await import(tmp);
fs.unlinkSync(tmp);
const { PR, H1 } = W;
const RIESGOS = [1, 2, 3, 5, 10];

check(/^2\.(1[4-9]|[2-9]\d)\.\d+/.test(W.VERSION) || /^[3-9]\./.test(W.VERSION), 'versión ' + W.VERSION);
check(PR.CURIOSIDAD_MAX === 2 && PR.INVESTIGACION_MAX === 6 && PR.SUGERIDAS_MAX === 8, 'topes: curiosidad 2, investigación 6, laboratorio 8');
check(W.prGrupoDe(1, null) === 'normal' && W.prGrupoDe(2, null) === 'normal' && W.prGrupoDe(5, null) === 'arriesgado' && W.prGrupoDe(3, 1) === 'arriesgado', 'el grupo sale del riesgo: ×1–×3 sin concentrar, normal');

// tabla en la que todo aprueba
const todo = new Proxy({}, { get: (_, k) => (typeof k === 'string' ? [31, 4, 8, 12, 20, 40] : undefined) });
const tsmom = { senal: 'impulso', a: 720, forma: 'signo', modo: 'serie', lado: 'largos', filtro: 'ninguno', cada: 24 };
const amb = { senal: 'cruce', a: 24, b: 168, forma: 'signo', modo: 'seccion', lado: 'ambos', filtro: 'ninguno', cada: 24 };
const X = { generado: '2026-11-29T10:00:00Z', ventana: { desde: '2024-11-29', hasta: '2026-11-29' }, riesgos: RIESGOS, ideas: todo,
  sugeridas: [{ spec: tsmom, riesgo: 1, conc: null, origen: 'investigacion', motivo: 'Comité: TSMOM' }, { spec: tsmom, riesgo: 2, conc: null, origen: 'investigacion' },
    { spec: amb, riesgo: 10, conc: null, origen: 'laboratorio', motivo: 'ambiciosa' }] };
const T0 = Date.UTC(2026, 10, 29, 16);
const P = W.prNuevo(T0);
const total = P.alumnos.length;
// la ronda deja 3 plazas normales y 1 arriesgada
for (const A of P.alumnos.filter((A) => A.grupo === 'normal' && A.origen !== 'base').slice(0, 3)) W.prRetira(P, A, T0, 'ronda');
for (const A of P.alumnos.filter((A) => A.grupo === 'arriesgado').slice(0, 1)) W.prRetira(P, A, T0, 'ronda');
W.prRellena(P, T0, X);
const inv = P.alumnos.filter((A) => A.origen === 'investigacion');
check(inv.length === 2 && inv.every((A) => A.grupo === 'normal' && A.spec.senal === 'impulso' && A.spec.lado === 'largos' && A.spec.a === 720 && A.examenPct === 4 * A.riesgo) && inv.map((A) => A.riesgo).sort().join() === '1,2', 'las 2 propuestas del comité (impulso 1 mes solo compras ×1 y ×2) entran en el grupo normal, con su nota');
const lab = P.alumnos.filter((A) => A.origen === 'laboratorio' && A.nace === T0);
check(lab.length === 1 && lab[0].grupo === 'arriesgado' && lab[0].riesgo === 10, 'la ambiciosa va al grupo arriesgado');
check(P.alumnos.length === total && P.alumnos.filter((A) => A.grupo === 'normal').length === PR.ALUMNOS, 'todas las plazas llenas (la tercera normal, como siempre)');

// grupo lleno: una propuesta normal espera, pero la arriesgada que viene detrás sí entra (no se corta la lista)
const P2 = W.prNuevo(T0);
for (const A of P2.alumnos.filter((A) => A.grupo === 'arriesgado').slice(0, 1)) W.prRetira(P2, A, T0, 'ronda');
W.prSugeridas(P2, T0, X);
check(!P2.alumnos.some((A) => A.origen === 'investigacion') && P2.alumnos.some((A) => A.origen === 'laboratorio' && A.riesgo === 10), 'con el grupo normal lleno, la propuesta espera y la arriesgada de detrás entra igual');
W.prRetira(P2, P2.alumnos.find((A) => A.grupo === 'normal' && A.origen !== 'base'), T0 + H1, 'ronda');
W.prSugeridas(P2, T0 + H1, X);
check(P2.alumnos.filter((A) => A.origen === 'investigacion').length === 1, 'cuando se libera una plaza normal, entra la primera propuesta');

// tope de investigación
const P3 = W.prNuevo(T0);
for (const A of P3.alumnos.filter((A) => A.grupo === 'normal' && A.origen !== 'base').slice(0, 10)) W.prRetira(P3, A, T0, 'ronda');
const muchas = { ...X, sugeridas: [12, 24, 72, 168, 336, 720].flatMap((a) => [1, 2].map((r) => ({ spec: { ...tsmom, a }, riesgo: r, conc: null, origen: 'investigacion' }))) };
W.prSugeridas(P3, T0, muchas);
check(P3.alumnos.filter((A) => A.origen === 'investigacion').length === PR.INVESTIGACION_MAX, 'como mucho ' + PR.INVESTIGACION_MAX + ' propuestas del comité a la vez');

// curiosidad: como mucho 2 vivas mientras haya maestros (desde la v2.16.0, un maestro necesita 168 h y t ≥ 1)
const buenPadre = (A) => { const n = 200; Object.assign(A.st, { n, s1: n * 0.001, s2: n * (0.001 ** 2 + 0.01 ** 2), s3: 0, s4: n * 3 * 0.01 ** 4, log: n * 0.001 }); };
const P4 = W.prNuevo(T0);
for (const A of P4.alumnos.filter((A) => A.grupo === 'normal' && A.origen === 'base')) buenPadre(A);
let c0 = P4.alumnos.filter((A) => A.origen === 'curiosidad').length;
for (let h = 1; h <= 30; h++) {
  const cand = P4.alumnos.filter((A) => A.grupo === 'normal' && A.origen !== 'base');
  for (const A of cand.slice(0, 3)) W.prRetira(P4, A, T0 + h * H1, 'ronda');
  W.prRellena(P4, T0 + h * H1, { ...X, sugeridas: [] });
}
const nuevasCur = P4.alumnos.filter((A) => A.origen === 'curiosidad' && A.nace > T0).length;
check(nuevasCur === 0 && P4.alumnos.length === total, 'con ' + c0 + ' de curiosidad vivos, en 30 rellenos no nace ninguna más (nuevas: ' + nuevasCur + '; las que ya estaban siguen compitiendo) y todas las plazas llenas');
// cuando quedan menos de 2, vuelve a poder nacer alguna (no se prohíbe, se limita)
const P6 = W.prNuevo(T0);
for (const A of P6.alumnos.filter((A) => A.origen === 'curiosidad')) W.prRetira(P6, A, T0, 'ronda');
for (const A of P6.alumnos.filter((A) => A.origen !== 'base').slice(0, 6)) buenPadre(A);
let cur6 = 0;
for (let h = 1; h <= 40 && cur6 < 1; h++) {
  const A = P6.alumnos.find((A) => A.grupo === 'normal' && A.origen !== 'base' && A.st.n === 0);
  if (A) W.prRetira(P6, A, T0 + h * H1, 'ronda');
  W.prRellena(P6, T0 + h * H1, { ...X, sugeridas: [] });
  cur6 = P6.alumnos.filter((A) => A.origen === 'curiosidad').length;
}
check(cur6 >= 1 && cur6 <= PR.CURIOSIDAD_MAX, 'sin ninguna de curiosidad viva, puede volver a nacer alguna (' + cur6 + ')');
check(P4.alumnos.filter((A) => A.nace > T0).every((A) => ['hijo', 'compañero', 'curiosidad'].includes(A.origen)), 'las plazas van a hijos de los mejores o ideas de compañeros');
// sin maestros (nadie juzgado aún) sigue pudiendo nacer por curiosidad: no se quedan plazas vacías
const P5 = W.prNuevo(T0);
for (const A of P5.alumnos.filter((A) => A.grupo === 'normal' && A.origen !== 'base').slice(0, 4)) W.prRetira(P5, A, T0, 'ronda');
const nuevo = W.prUnoNuevo(P5, T0, [], 'normal', { ...X, sugeridas: [] });
check(nuevo && nuevo.origen === 'curiosidad', 'sin maestros, la plaza se llena por curiosidad igualmente');

// arreglo de la auditoría: si los hijos no aprueban, la curiosidad vuelve a estar permitida y las plazas no se quedan vacías
const soloRebote = new Proxy({}, { get: (_, k) => (typeof k === 'string' ? (k.startsWith('rebote_') ? [31, 4, 8, 12, 20, 40] : [0, -1, -2, -3, -5, -10]) : undefined) });
const P7 = W.prNuevo(T0);
const curVivos = P7.alumnos.filter((A) => A.origen === 'curiosidad').length;
const hueco = P7.alumnos.filter((A) => A.grupo === 'normal' && A.origen !== 'base' && A.spec.senal !== 'rebote').slice(0, 3);
for (const A of hueco) W.prRetira(P7, A, T0 + H1, 'ronda');
W.prRellena(P7, T0 + H1, { ...X, ideas: soloRebote, sugeridas: [] });
const nacidos7 = P7.alumnos.filter((A) => A.nace === T0 + H1);
check(curVivos >= PR.CURIOSIDAD_MAX && P7.alumnos.length === total && nacidos7.length === 3 && nacidos7.every((A) => A.spec.senal === 'rebote'), 'con ' + curVivos + ' de curiosidad vivos y hijos que suspenden, las 3 plazas se llenan igual (' + nacidos7.map((A) => A.origen).join(', ') + ')');

// tabla del examen: guarda origen y PBO; vista
const db = new DatabaseSync(':memory:');
const stmt = (sql, args = []) => ({ bind: (...a) => stmt(sql, a), first: async () => db.prepare(sql).get(...args) ?? null, all: async () => ({ results: db.prepare(sql).all(...args) }), run: async () => { db.prepare(sql).run(...args); return { success: true }; }, _run: () => db.prepare(sql).run(...args) });
const ENV = { DB: { prepare: (sql) => stmt(sql), batch: async (ops) => { for (const o of ops) o._run(); return []; } } };
db.exec('CREATE TABLE IF NOT EXISTS ap_estado (id TEXT PRIMARY KEY, json TEXT NOT NULL, t INTEGER)');
const tabla = { version: 1, generado: '2026-11-29T10:00:00Z', ventana: { desde: '2024-11-29', hasta: '2026-11-29', dias: 730 }, riesgos: RIESGOS, coste_por_giro_pct: 0.07, ideas: {},
  resumen: { ideas: 4608, aprueban: { x1: 900 }, pbo: { x1: { pbo: 0.41, combinaciones: 12870 }, x10: { pbo: 0.62 }, contra_funding_x5: { pbo: 0.3 }, raro: { pbo: 'x' }, x5: { pbo: NaN } }, pbo_max: 0.5 },
  sugeridas: [{ spec: tsmom, riesgo: 1, conc: null, origen: 'investigacion', motivo: 'Comité de investigación (2026-11-29): TSMOM', dos_anos: { rent_pct: 16.1, caida_max_pct: 20 }, toda_la_historia: { quiebra: false } },
    { spec: amb, riesgo: 10, conc: null, origen: 'otro', motivo: 'x' }] };
for (let i = 0; i < 1200; i++) tabla.ideas['idea_' + i] = [1, 1, 2, 3, 5, 10];
tabla.ideas[W.apLabIdent(tsmom)] = [7, 16.1, 22.3, 16.8, -20.5, -94.7];
globalThis.fetch = async (url) => { if (String(url) !== W.EX_URL) throw new Error('no simulada ' + url); return new Response(JSON.stringify(tabla), { status: 200 }); };
const ahora = Date.UTC(2026, 10, 29, 10, 37);
check(await W.exActualizar(ENV, ahora) === true, 'se guarda la tabla nueva');
const Xg = JSON.parse(db.prepare("SELECT json FROM ap_estado WHERE id = 'examen'").get().json);
tabla.sugeridas = [{ spec: { senal: 'nada' }, riesgo: 1 }, null, ...Array.from({ length: 12 }, (_, i) => ({ spec: { ...tsmom, a: [12, 24, 72, 168, 336, 720][i % 6], cada: i < 6 ? 24 : 1 }, riesgo: 1, conc: null, origen: 'investigacion' })), ...tabla.sugeridas];
tabla.generado = 'g2';
check(await W.exActualizar(ENV, ahora + 3 * 3600e3) === true && JSON.parse(db.prepare("SELECT json FROM ap_estado WHERE id = 'examen'").get().json).sugeridas.length === 14, 'primero se quitan las inválidas y luego se cortan (14 de 16 posibles)');
tabla.sugeridas = tabla.sugeridas.slice(14); tabla.generado = 'g3';
check(await W.exActualizar(ENV, ahora + 6 * 3600e3) === true, 'y vuelve a la tabla de antes');
const Xg2 = JSON.parse(db.prepare("SELECT json FROM ap_estado WHERE id = 'examen'").get().json);
check(Xg2.sugeridas[0].origen === 'investigacion' && Xg2.sugeridas[1].origen === 'laboratorio' && Xg2.sugeridas[0].motivo.startsWith('Comité de investigación'), 'guarda el origen de cada sugerida (lo desconocido cuenta como laboratorio)');
check(JSON.stringify(W.exPbo(Xg)) === JSON.stringify({ x1: 0.41, x10: 0.62, contra_funding_x5: 0.3 }) && W.exPbo(null) === null && W.exPbo({ resumen: {} }) === null, 'PBO: solo números válidos y claves conocidas');
const Pv = W.prNuevo(T0);
db.prepare("INSERT INTO ap_estado (id, json, t) VALUES ('practicas', ?, ?)").run(JSON.stringify(Pv), T0);
const v = await W.aprendizaje({ vista: 'practicas' }, ENV);
const sg = v.resumen.sugeridas;
check(sg[0].origen === 'investigacion' && sg[0].grupo === 'normal' && /×1$/.test(sg[0].alumno) && sg[1].grupo === 'arriesgado', 'la vista dice de dónde viene cada sugerida y a qué grupo va: ' + sg.map((x) => x.origen + '/' + x.grupo).join(', '));
check(v.resumen.examen.pbo.x10 === 0.62 && v.resumen.examen.pboMax === 0.5 && /comité de investigación/.test(v.nota) && /curiosidad/.test(v.nota), 'y la probabilidad de sobreajuste del examen');
check(!JSON.stringify(v).includes('NaN'), 'sin NaN en la vista');

// puerta: el examen del cubierto con solo monedas que tienen contado
const real = JSON.parse(fs.readFileSync(new URL('../../resultados/cazadores/cazadores.json', import.meta.url), 'utf8'));
delete real.periodos.funding_contado; delete real.contado; // el caso «sin prueba con contado»
const conContado = JSON.parse(JSON.stringify(real));
conContado.periodos.funding_contado = { horas: 8761, cazadores: [
  { id: 'cz_cob_20', rent_anual_pct: 15.5, t: 12.3, horas: 8761, caida_max_pct: 0.3, primera_mitad_pct: 7.8, segunda_mitad_pct: 7.2 },
  { id: 'cz_cob_liq', rent_anual_pct: -0.4, t: -0.8, horas: 8761, caida_max_pct: 1.2, primera_mitad_pct: -0.3, segunda_mitad_pct: -0.1 },
  { id: 'cz_contra_compra', rent_anual_pct: 50, t: 3, horas: 8761, caida_max_pct: 1 },
  { id: 'cz_cob_50', rent_anual_pct: 'x', t: 1, horas: 1, caida_max_pct: 1 }] };
conContado.contado = { umbral_volumen: 250000, monedas: { BTC: {}, ETH: {}, HYPE: {} } };
const h = W.czHistLimpia(conContado, 5);
check(h.cazadores.cz_cob_20.contado && h.cazadores.cz_cob_20.contado.rentAnualPct === 15.5 && h.cazadores.cz_cob_20.contado.monedas.join() === 'BTC,ETH,HYPE', 'lee la prueba de los cubiertos solo con contado (3 monedas)');
check(!h.cazadores.cz_contra_compra.contado && !h.cazadores.cz_cob_50.contado && h.cazadores.cz_cob_20.periodo === 'funding', 'solo para cubiertos y con números válidos; la prueba principal sigue siendo la de siempre');
check(!W.czHistLimpia(real, 5).cazadores.cz_cob_20.contado, 'sin periodo de contado, nada');
const vacio = JSON.parse(JSON.stringify(conContado)); vacio.contado.monedas = {};
check(!W.czHistLimpia(vacio, 5).cazadores.cz_cob_20.contado, 'con la lista de contado vacía (petición fallida), cuenta como sin dato');
const C = W.czNuevo(T0);
for (const c of W.CZ_CAZADORES) { C.cz[c.id].st.n = 30; C.cz[c.id].st.log = Math.log(1.001); }
C.historia = h;
db.prepare("INSERT INTO ap_estado (id, json, t) VALUES ('cazadores', ?, ?)").run(JSON.stringify(C), T0);
const vp = await W.aprendizaje({ vista: 'puerta' }, ENV);
const f20 = vp.rows.find((x) => /las 5 que más pagan/.test(x.candidato)), fl = vp.rows.find((x) => /muy líquidas/.test(x.candidato)), f50 = vp.rows.find((x) => /las 3 que más pagan/.test(x.candidato));
check(f20.examen === true && !/examen/.test(f20.falta) && /solo con las 3 monedas que tienen contado/.test(f20.examenTexto), 'cubierto 20 %: examen completo y aprobado con contado: ' + f20.examenTexto);
check(fl.examen === false && /suspende el examen/.test(fl.falta), 'cubierto muy líquidas: con contado pierde, suspende');
check(f50.examen === false && /examen incompleto/.test(f50.falta), 'sin dato de contado, sigue incompleto');
check(/solo con monedas que tienen contado/.test(vp.condiciones.join(' ')) && !JSON.stringify(vp).includes('NaN'), 'la puerta lo explica y sin NaN');

console.log(fallos ? fallos + ' FALLOS' : 'todo OK');
process.exit(fallos ? 1 : 0);
