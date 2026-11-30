// Pruebas de la v2.16.0 (comité de investigación, propuesta 2 del 29-11-2026, aprobada el 30-11): padres con pruebas
// (168 h y t ≥ 1), como mucho 3 vivos por familia en cada grupo, ninguna apuesta repetida en un grupo (familia de serie
// del laboratorio), un solo voto por apuesta en el equipo y nunca una plaza vacía. Y los avisos que ntfy rechaza se
// reintentan (prueba_v252).
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';

let fallos = 0;
const check = (ok, msg) => { console.log((ok ? 'OK    ' : 'FALLO ') + msg); if (!ok) fallos++; };
const fuente = fs.readFileSync(new URL('../worker.js', import.meta.url), 'utf8') +
  '\nexport { aprendizaje, prNuevo, prNace, prRetira, prRellena, prSugeridas, prUnoNuevo, prMaestros, prPadreValido, prFamilia, prSerieDe, prSeries, prSinSerie, prClon, prEquipoVotos, prEquipoNuevo, prClave, prLimpia, prGrupo, apLabIdent, apStats, PR, H1, VERSION, PUERTA };\n';
const tmp = path.join(os.tmpdir(), 'worker_v216_' + process.pid + '.mjs');
fs.writeFileSync(tmp, fuente);
const W = await import(tmp);
fs.unlinkSync(tmp);
const { PR, H1 } = W;
const RIESGOS = [1, 2, 3, 5, 10];
const T0 = Date.UTC(2026, 11, 2, 16);

check(/^2\.(1[6-9]|[2-9]\d)\.\d+/.test(W.VERSION) || /^[3-9]\./.test(W.VERSION), 'versión ' + W.VERSION);
check(PR.PADRE_H === 168 && PR.PADRE_T === 1 && PR.FAMILIA_MAX === 3, 'reglas registradas: padres con 168 h y t ≥ 1, 3 por familia');

// estadísticas de un alumno: n horas con media m y desviación s por hora (t = m/s·√n)
const stats = (A, n, m, s) => Object.assign(A.st, { n, s1: n * m, s2: n * (m * m + s * s), s3: 0, s4: n * 3 * s ** 4, log: n * m, maxLog: Math.max(0, n * m), dd: 0 });
const tDe = (n, m, s) => (m / s) * Math.sqrt(n);

// 1) padres con pruebas
const P = W.prNuevo(T0);
const normales = P.alumnos.filter((A) => W.prGrupo(A) === 'normal');
const [a, b, c, d] = normales;
stats(a, 200, 0.001, 0.01);   // 200 h, t 1,41: válido
stats(b, 150, 0.002, 0.01);   // 150 h, t 2,45: le faltan horas
stats(c, 300, 0.0005, 0.01);  // 300 h, t 0,87: le falta t
stats(d, 168, 0.00078, 0.01); // 168 h, t 1,01: justo
const M = W.prMaestros(P, 'normal');
check(M.length === 2 && M.includes(a) && M.includes(d) && !M.includes(b) && !M.includes(c) && W.prPadreValido(a) && !W.prPadreValido(b),
  'solo tienen hijos los que llevan 168 h y van con t ≥ 1 (t ' + tDe(200, 0.001, 0.01).toFixed(2) + ' y ' + tDe(168, 0.00078, 0.01).toFixed(2) + ' sí; 150 h o t 0,87 no)');
check(W.prMaestros(W.prNuevo(T0), 'normal').length === 0, 'al principio no hay padres válidos (antes, todos los vivos)');

// 2) familia: el primero y sus descendientes
const todo = new Proxy({}, { get: (_, k) => (typeof k === 'string' ? [31, 4, 8, 12, 20, 40] : undefined) }); // todo aprueba, sin familia de serie
const Xsin = { generado: 'x', ventana: { desde: '2024-12-02', hasta: '2026-12-02' }, riesgos: RIESGOS, ideas: todo, sugeridas: [] };
const h1 = W.prNace(P, a.spec, 2, T0, a, 'hijo', 'normal', null);
const n1 = W.prNace(P, h1.spec, 3, T0, h1, 'hijo', 'normal', null);
check(h1.familia === a.id && n1.familia === a.id && W.prFamilia(n1) === a.id && W.prFamilia(a) === a.id, 'el hijo y el nieto son de la familia del primero (' + a.id + ')');
const viejo = { id: 'p999', padre: 'p3' }, raiz = { id: 'p998', padre: null };
check(W.prFamilia(viejo) === 'p3' && W.prFamilia(raiz) === 'p998', 'los alumnos de antes de la v2.16.0: la familia de su padre o la suya');
// con 3 vivos de la familia de a en el grupo normal (a, su hijo y su nieto; los «más riesgo» de a, fuera), no nace otro hijo de a
for (const A of P.alumnos.filter((A) => W.prFamilia(A) === a.id && ![a, h1, n1].includes(A))) W.prRetira(P, A, T0, 'ronda');
check(P.alumnos.filter((A) => W.prFamilia(A) === a.id).length === 3, 'la familia de ' + a.id + ' tiene 3 vivos (los «más riesgo» del principio también cuentan)');
P.cuenta.familiaLlena = 0;
const nace = [];
for (let i = 0; i < 6; i++) { const A = W.prUnoNuevo(P, T0 + H1, [a], 'normal', Xsin); if (A) { nace.push(A); W.prRetira(P, A, T0 + H1, 'ronda'); } }
check(nace.every((A) => A.origen !== 'hijo' || W.prFamilia(A) !== a.id) && P.cuenta.familiaLlena > 0, 'familia llena (3 vivos): no nace otro hijo de ella (' + P.cuenta.familiaLlena + ' intentos evitados); la plaza va a otra idea');
W.prRetira(P, n1, T0 + H1, 'ronda');
let hijoDeA = null;
for (let i = 0; i < 30 && !hijoDeA; i++) { const A = W.prUnoNuevo(P, T0 + H1, [a], 'normal', Xsin); if (A && A.origen === 'hijo') hijoDeA = A; else if (A) W.prRetira(P, A, T0 + H1, 'ronda'); }
check(hijoDeA && W.prFamilia(hijoDeA) === a.id, 'con 2 vivos de la familia vuelve a poder nacer un hijo de ella');

// 3) familia de serie: no nace una apuesta que ya tiene un vivo en su grupo
// familia de prueba: misma señal, plazos, modo y lado (las variantes de forma, filtro o reajuste son la misma apuesta)
const famClave = (k) => { const m = /^([a-z_]+?)_(\d+)(?:_(\d+))?_(?:s|c[\d.]+)_([a-z]{3})_([a-z]{3})_/.exec(k); return m ? [m[1], m[2], m[3] || '', m[4], m[5]].join('|') : k; };
const famDe = (clave) => { let h = 0; for (const ch of clave) h = (h * 31 + ch.charCodeAt(0)) >>> 0; return 1 + (h % 100003); };
const fam = (sp) => famDe(famClave(W.apLabIdent(sp)));
const conSerie = new Proxy({}, { get: (_, k) => (typeof k === 'string' ? [31, 4, 8, 12, 20, 40, famDe(famClave(k))] : undefined) });
const Xcon = { ...Xsin, ideas: conSerie };
check(W.prSerieDe(Xcon, a.spec, null) === fam(a.spec) && W.prSerieDe(Xsin, a.spec, null) === null && W.prSerieDe(null, a.spec) === null, 'familia de serie: la del final de la fila; sin ella, null');
const P2 = W.prNuevo(T0);
check(W.prSinSerie(P2), 'los alumnos sin mirar todavía piden leer la tabla una vez');
W.prSeries(P2, Xsin);
check(!W.prSinSerie(P2) && P2.alumnos.every((A) => A.serie === null), 'con una tabla sin familias quedan en null y ya no piden la tabla');
W.prSeries(P2, Xcon);
check(P2.alumnos.every((A) => A.serie === fam(A.spec)), 'con la tabla nueva se rellenan las que faltaban');
const vivo = P2.alumnos.find((A) => W.prGrupo(A) === 'normal');
check(W.prClon(P2, 'normal', vivo.serie) && !W.prClon(P2, 'normal', null), 'prClon: misma familia de serie en el grupo');
// rellenar 42 plazas desde cero con familias: ninguna apuesta repetida dentro de un grupo
const P3 = W.prNuevo(T0);
W.prSeries(P3, Xcon);
for (const A of P3.alumnos.filter((A) => A.origen !== 'base').slice()) W.prRetira(P3, A, T0, 'ronda');
W.prRellena(P3, T0 + H1, Xcon);
const porGrupo = (g) => P3.alumnos.filter((A) => W.prGrupo(A) === g);
const nuevasRepetidas = ['normal', 'arriesgado'].flatMap((g) => { const vistos = new Map(); const rep = []; for (const A of porGrupo(g)) { if (A.serie == null) continue; if (vistos.has(A.serie) && A.nace > T0) rep.push(A.id); vistos.set(A.serie, A.id); } return rep; });
check(P3.alumnos.length === PR.ALUMNOS + PR.ARRIESGADOS && nuevasRepetidas.length === 0, 'rellenar 42 plazas: todas llenas y ningún nuevo repite la apuesta de un vivo de su grupo (bloqueados: ' + (P3.cuenta.clones || 0) + ')');
const apuestas = new Set(P3.alumnos.map((A) => (A.serie != null ? 's' + A.serie : 'a' + A.id))).size;
check(apuestas >= 38, 'al menos 38 apuestas distintas en 42 plazas (hay ' + apuestas + '; las bases de antes pueden repetirse)');
check(P3.alumnos.filter((A) => A.nace > T0).every((A) => A.origen === 'curiosidad' || A.origen === 'laboratorio' || A.origen === 'investigacion'), 'sin padres válidos, las plazas van a ideas nuevas (curiosidad aunque pase su tope): nunca vacías');

// 4) sugeridas: si ya hay un vivo con su apuesta, se salta (sin gastarla) y entra cuando se va
const P4 = W.prNuevo(T0);
W.prSeries(P4, Xcon);
const tsmom = { senal: 'impulso', a: 720, forma: 'signo', modo: 'serie', lado: 'largos', filtro: 'ninguno', cada: 24 };
for (const A of P4.alumnos.filter((A) => W.prGrupo(A) === 'normal' && A.origen !== 'base').slice(0, 2)) W.prRetira(P4, A, T0, 'ronda');
const yaImpulso = P4.alumnos.find((A) => W.prGrupo(A) === 'normal' && A.spec.senal === 'impulso' && A.spec.a === 720);
check(!!yaImpulso, 'hay un vivo con impulso de 1 mes (' + (yaImpulso && yaImpulso.id) + ')');
const parecida = { ...yaImpulso.spec, cada: 24 }; // misma señal, plazo, modo y lado: la misma apuesta
const Xs = { ...Xcon, sugeridas: [{ spec: parecida, riesgo: 1, conc: null, origen: 'investigacion' }, { spec: parecida, riesgo: 2, conc: null, origen: 'investigacion' }] };
const nS = W.prSugeridas(P4, T0, Xs);
check(nS === 0 && !(P4.sugeridasProbadas || []).length && P4.cuenta.clones >= 2, 'la propuesta (misma apuesta que un vivo) no entra y no se da por probada');
W.prRetira(P4, yaImpulso, T0 + H1, 'ronda');
const nS2 = W.prSugeridas(P4, T0 + H1, Xs);
const inv = P4.alumnos.filter((A) => A.origen === 'investigacion');
check(nS2 === 1 && inv.length === 1 && inv[0].riesgo === 1 && inv[0].serie === fam(parecida), 'cuando se va, entra la ×1; la ×2 es la misma apuesta y espera');

// 5) equipo: los de una misma apuesta reparten un solo voto
const P5 = W.prNuevo(T0);
P5.equipo = W.prEquipoNuevo(T0);
const [x, y, z] = P5.alumnos;
P5.alumnos = [x, y, z];
x.serie = 7; y.serie = 7; z.serie = 8;
P5.equipo.lw = { [x.id]: 0, [y.id]: 0, [z.id]: 0 };
const v = W.prEquipoVotos(P5);
const sum = v[x.id] + v[y.id] + v[z.id];
check(Math.abs(sum - 1) < 1e-12 && Math.abs(v[z.id] - 0.5) < 1e-12 && Math.abs(v[x.id] - 0.25) < 1e-12 && Math.abs(v[y.id] - 0.25) < 1e-12, 'dos de la misma apuesta y uno distinto, con el mismo peso: 1/4, 1/4 y 1/2 (antes 1/3 cada uno)');
z.serie = null;
const v2 = W.prEquipoVotos(P5);
check(Math.abs(v2[z.id] - 0.5) < 1e-12, 'sin familia de serie cuenta como apuesta propia');

// 6) vista practicas: apuestas, familia mayor, padres válidos y bloqueados; sin NaN
const db = new DatabaseSync(':memory:');
const stmt = (sql, args = []) => ({ bind: (...a2) => stmt(sql, a2), first: async () => db.prepare(sql).get(...args) ?? null, all: async () => ({ results: db.prepare(sql).all(...args) }), run: async () => { db.prepare(sql).run(...args); return { success: true }; }, _run: () => db.prepare(sql).run(...args) });
const ENV = { DB: { prepare: (sql) => stmt(sql), batch: async (ops) => { for (const o of ops) o._run(); return []; } } };
db.exec('CREATE TABLE IF NOT EXISTS ap_estado (id TEXT PRIMARY KEY, json TEXT NOT NULL, t INTEGER)');
P3.equipo = W.prEquipoNuevo(T0);
db.prepare("INSERT INTO ap_estado (id, json, t) VALUES ('practicas', ?, ?)").run(JSON.stringify(P3), T0);
const vp = await W.aprendizaje({ vista: 'practicas' }, ENV);
const r = vp.resumen;
check(r.apuestas === apuestas && r.familiaMayor >= 1 && r.familiaMayor <= Math.max(PR.FAMILIA_MAX, 1) + 6 && r.padresValidos === 0 && r.bloqueados && typeof r.bloqueados.clones === 'number',
  'vista: ' + r.apuestas + ' apuestas, familia mayor ' + r.familiaMayor + ', padres válidos ' + r.padresValidos + ', bloqueados ' + JSON.stringify(r.bloqueados));
check(/v2\.16\.0/.test(vp.nota) && /168 h/.test(vp.nota) && !JSON.stringify(vp).includes('NaN'), 'la nota lo explica y sin NaN');
// estado guardado por la v2.15.0 (sin familia ni serie): se lee sin errores
const viejoP = JSON.parse(JSON.stringify(P3));
for (const A of viejoP.alumnos) { delete A.familia; delete A.serie; }
db.prepare("UPDATE ap_estado SET json = ? WHERE id = 'practicas'").run(JSON.stringify(viejoP));
const vp2 = await W.aprendizaje({ vista: 'practicas' }, ENV);
check(vp2.rows.length === 42 && vp2.resumen.apuestas === 42 && !JSON.stringify(vp2).includes('NaN'), 'un estado de la v2.15.0 (sin familias) se ve bien: cada alumno, su propia apuesta');

console.log(fallos ? fallos + ' FALLOS' : 'todo OK');
process.exit(fallos ? 1 : 0);
