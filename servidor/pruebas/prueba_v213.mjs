// Pruebas de la v2.13.0: dirección del sistema. La dirección retira a 2 cazadores sin cubrir que pierden; el comité de
// riesgos retira solo a quien suspende la prueba con la historia y además pierde en directo (o llega al límite de caída);
// el retirado cierra y paga su salida y deja de contar en el equipo; la prueba con la historia se lee del laboratorio y se
// guarda con json_set; vistas comite y puerta (la puerta del dinero real).
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';

let fallos = 0;
const check = (ok, msg) => { console.log((ok ? 'OK    ' : 'FALLO ') + msg); if (!ok) fallos++; };
const fuente = fs.readFileSync(new URL('../worker.js', import.meta.url), 'utf8') +
  '\nexport { aprendizaje, czNuevo, czMigra, czDireccion, czDictamen, czComite, czHistLimpia, czHistActualizar, czMercados, czPaso, czPesos, prNuevo, CZ, CZ_CAZADORES, COMITE, PUERTA, AP, H1, VERSION, CZ_HIST_URL };\n';
const tmp = path.join(os.tmpdir(), 'worker_v213_' + process.pid + '.mjs');
fs.writeFileSync(tmp, fuente);
const W = await import(tmp);
fs.unlinkSync(tmp);
const { H1, AP, COMITE } = W;
const anual = (x) => x / 8760;
const hora = (filas) => {
  const nombres = Object.keys(filas);
  return W.czMercados({ universe: nombres.map((n) => ({ name: n })) }, nombres.map((n) => ({ markPx: String(filas[n][0]), funding: String(anual(filas[n][1])), dayNtlVlm: String(filas[n][2]) })));
};
const base = { A: [10, 1.5, 3e6], B: [20, 0.6, 2e6], C: [5, 0.25, 8e6], D: [8, -0.8, 2e6], E: [1, 0, 9e6] };

check(/^2\.(1[3-9]|[2-9]\d)\.\d+/.test(W.VERSION) || /^[3-9]\./.test(W.VERSION), 'versión ' + W.VERSION);
check(W.CZ_CAZADORES.filter((c) => c.direccion).map((c) => c.id).sort().join(',') === 'cz_contra_ambos,cz_contra_venta', 'la dirección retira justo a contra la venta y contra ambos');
check(COMITE.HORAS_MIN === 24 && COMITE.PIERDE === 0.1 && COMITE.CAIDA === 0.2 && COMITE.LIMITE === 0.5, 'reglas del comité: 24 h, −10 %, caída del 20 %, límite del 50 %');

// 1) la decisión de la dirección: una vez, quedan apuntados, cierran pagando su salida y dejan de contar
const T0 = Date.UTC(2026, 10, 26, 22);
const C = W.czNuevo(T0);
let t = T0;
for (let i = 0; i < 5; i++) W.czPaso(C, hora(base), (t += H1));
check(Object.keys(C.cz.cz_contra_venta.pos).length && Object.keys(C.cz.cz_contra_ambos.pos).length, 'antes: los 2 tienen posiciones');
const nVenta = C.cz.cz_contra_venta.st.n, logVenta = C.cz.cz_contra_venta.st.log;
t += H1;
W.czDireccion(C, t);
check(C.cz.cz_contra_venta.retirado && C.cz.cz_contra_venta.retirado.regla === 'direccion' && C.cz.cz_contra_venta.retirado.t === t && /dirección/.test(C.cz.cz_contra_venta.retirado.motivo), 'quedan retirados por la dirección, con su motivo');
check(C.cambios.length === 1 && /2\.13\.0/.test(C.cambios[0].nota) && /2 cazadores/.test(C.cambios[0].nota), 'queda apuntado el cambio: ' + C.cambios[0].nota);
W.czDireccion(C, t + 1);
check(C.cambios.length === 1 && C.cz.cz_contra_venta.retirado.t === t, 'aplicarlo dos veces no hace nada');
const z = W.czPaso(C, hora(base), t);
check(z.retirados.length === 2 && z.retirados.every((x) => /dirección/.test(x.motivo)) && z.activos === 6, 'la hora lo cuenta para avisar: ' + z.retirados.map((x) => x.id).join(', '));
check(C.cz.cz_contra_venta.st.n === nVenta + 1 && C.cz.cz_contra_venta.st.log !== logVenta, 'la última hora con posiciones se cobra normal');
check(!Object.keys(C.cz.cz_contra_venta.pos).length && C.cz.cz_contra_venta.coste > 0 && C.cz.cz_contra_venta.tUlt === t, 'cierra sus posiciones y le queda por pagar la salida');
const wAntes = W.czPesos(C);
check(Object.keys(wAntes).length === 8, 'mientras paga la salida sigue en el equipo (8 pesos)');
const logV = C.cz.cz_contra_venta.st.log, costeV = C.cz.cz_contra_venta.coste;
W.czPaso(C, hora(base), (t += H1));
check(Math.abs(Math.exp(C.cz.cz_contra_venta.st.log - logV) - 1 + costeV) < 1e-12 && C.cz.cz_contra_venta.tUlt == null, 'paga la comisión de salida (' + (costeV * 100).toFixed(3) + ' %) y deja de operar');
const w = W.czPesos(C), sw = Object.values(w).reduce((a, b) => a + b, 0);
check(Object.keys(w).length === 6 && !w.cz_contra_venta && !w.cz_contra_ambos && Math.abs(sw - 1) < 1e-9, 'el equipo reparte el peso entre los 6 que quedan');
const nV = C.cz.cz_contra_venta.st.n;
for (let i = 0; i < 3; i++) W.czPaso(C, hora({ ...base, D: [8, -3, 2e6] }), (t += H1));
check(C.cz.cz_contra_venta.st.n === nV && !Object.keys(C.cz.cz_contra_venta.pos).length && !Object.keys(C.cz.cz_contra_ambos.pos).length, 'un retirado no vuelve a entrar aunque aparezca su ocasión');
check(Object.keys(C.px).every((m) => Object.values(C.cz).some((X) => X.pos[m])), 'los precios guardados son solo de lo que tienen los activos');

// 2) el comité: dictámenes
const st = (n, rent, dd) => ({ st: { n, log: Math.log(1 + rent), dd } });
const hMal = { rentAnualPct: -60, t: -2, horas: 5000 }, hBien = { rentAnualPct: 40, t: 1, horas: 5000 };
let d = W.czDictamen(st(46, -0.12, 0.21), hMal);
check(d.retira && d.regla === 'comite' && /suspende la prueba con la historia/.test(d.motivo) && /pierde un 12,0 %/.test(d.motivo), 'suspende la historia y pierde un 12 % en 46 h: se retira. ' + d.motivo);
d = W.czDictamen(st(46, -0.05, 0.22), hMal);
check(d.retira && /cae un 22,0 %/.test(d.motivo), 'suspende la historia y cae un 22 %: se retira');
d = W.czDictamen(st(20, -0.3, 0.3), hMal);
check(!d.retira && d.suspende && /desde las 24 h/.test(d.motivo), 'con menos de 24 h no se juzga (salvo el límite): ' + d.motivo);
d = W.czDictamen(st(46, -0.05, 0.1), hMal);
check(!d.retira && d.suspende && /Vigilado/.test(d.motivo), 'suspende la historia pero aún no pierde tanto: vigilado');
d = W.czDictamen(st(500, -0.3, 0.45), hBien);
check(!d.retira && d.suspende === false, 'aprueba la historia: una mala racha del 45 % no lo retira');
d = W.czDictamen(st(500, -0.4, 0.5), hBien);
check(d.retira && d.regla === 'limite' && /límite de caída del 50 %/.test(d.motivo), 'caída del 50 %: se retira siempre');
d = W.czDictamen(st(500, -0.3, 0.45), null);
check(!d.retira && d.suspende === null && /Sin prueba con la historia/.test(d.motivo), 'sin prueba con la historia solo cuenta el límite');

// 3) el comité en la hora en vivo: contra la compra suspende (historia inventada) y A sube sin parar → se retira solo
const K = W.czNuevo(T0);
let tk = T0;
K.historia = { generado: 'x', leida: T0, cazadores: { cz_contra_compra: { periodo: 'precio', horas: 5000, rentAnualPct: -50, t: -1.5, caidaMaxPct: 60 }, cz_cob_20: { periodo: 'funding', horas: 8760, rentAnualPct: 14, t: 39, caidaMaxPct: 0.2 } } };
let pa = 10, salio = null, horaSalida = 0;
for (let i = 0; i < 60 && !salio; i++) {
  pa *= 1.012;
  const r = W.czPaso(K, hora({ ...base, A: [pa, 1.5, 3e6] }), (tk += H1));
  if (r.retirados.length) { salio = r.retirados; horaSalida = i + 1; }
}
const RK = K.cz.cz_contra_compra.retirado;
check(salio && salio.length === 1 && salio[0].id === 'cz_contra_compra' && RK.regla === 'comite', 'el comité retira solo a contra la compra cuando cumple las dos condiciones (hora ' + horaSalida + '): ' + (RK && RK.motivo));
check(RK && RK.horas >= COMITE.HORAS_MIN && (RK.rentPct <= -10 || RK.caidaMaxPct >= 20), 'en el momento del retiro: ' + (RK ? RK.horas + ' h, ' + RK.rentPct.toFixed(1) + ' %, caída ' + RK.caidaMaxPct.toFixed(1) + ' %' : ''));
check(!K.cz.cz_contra_venta.retirado && !K.cz.cz_cob_20.retirado, 'sin la decisión de la dirección, nadie más se retira en esta prueba');

// 4) la prueba con la historia: limpieza y lectura del laboratorio
const real = JSON.parse(fs.readFileSync(new URL('../../resultados/cazadores/cazadores.json', import.meta.url), 'utf8'));
// (desde la v2.14.0 el laboratorio publica también la prueba solo con contado; aquí se prueba el caso sin ella)
delete real.periodos.funding_contado; delete real.contado;
const h = W.czHistLimpia(real, 123);
check(h && Object.keys(h.cazadores).length === 8 && h.leida === 123, 'lee la prueba real del laboratorio: 8 cazadores (' + (h && h.generado) + ')');
check(h.cazadores.cz_cob_20.periodo === 'funding' && h.cazadores.cz_cob_20.horas >= 8000 && h.cazadores.cz_contra_venta.periodo === 'precio' && h.cazadores.cz_contra_venta.rentAnualPct < -90, 'por cazador, el periodo con más horas: cubiertos con el año de funding; contra la venta ' + h.cazadores.cz_contra_venta.rentAnualPct + ' % al año');
check(!h.cazadores.cz_entre_20, 'los de entre exchanges (no instalados) no cuentan');
const conFundingSolo = JSON.parse(JSON.stringify(real));
conFundingSolo.periodos.funding.cazadores.push({ id: 'cz_contra_venta', modo: 'contra', horas: 8760, rent_anual_pct: 40, t: 3, caida_max_pct: 1 });
check(W.czHistLimpia(conFundingSolo, 1).cazadores.cz_contra_venta.periodo === 'precio', 'un sin cubrir solo se juzga con precios, aunque haya un periodo de solo funding más largo');
check(W.czHistLimpia({ ...real, version: 2 }, 1) === null && W.czHistLimpia(null, 1) === null && W.czHistLimpia({ version: 1, periodos: { p: { cazadores: [{ id: 'cz_cob_20', rent_anual_pct: 'x' }] } } }, 1) === null, 'rechaza un archivo raro');
check(W.czDictamen({ st: { n: 46, log: Math.log(0.88), dd: 0.21 } }, h.cazadores.cz_contra_venta).retira, 'con la historia real, contra la venta de hoy (−12 % en 46 h) lo retiraría el comité');
check(!W.czDictamen({ st: { n: 46, log: Math.log(1.023), dd: 0.035 } }, h.cazadores.cz_contra_compra).retira && !W.czDictamen({ st: { n: 46, log: Math.log(1.023), dd: 0.035 } }, h.cazadores.cz_contra_compra).suspende, 'contra la compra aprueba la historia (+' + h.cazadores.cz_contra_compra.rentAnualPct + ' % al año): sigue');

const db = new DatabaseSync(':memory:');
const stmt = (sql, args = []) => ({ bind: (...a) => stmt(sql, a), first: async () => db.prepare(sql).get(...args) ?? null, all: async () => ({ results: db.prepare(sql).all(...args) }), run: async () => { db.prepare(sql).run(...args); return { success: true }; }, _run: () => db.prepare(sql).run(...args) });
const ENV = { DB: { prepare: (sql) => stmt(sql), batch: async (ops) => { for (const o of ops) o._run(); return []; } } };
db.exec('CREATE TABLE IF NOT EXISTS ap_estado (id TEXT PRIMARY KEY, json TEXT NOT NULL, t INTEGER)');
let pedidas = 0, responde = () => new Response(JSON.stringify(real), { status: 200 });
globalThis.fetch = async (url) => { if (String(url) !== W.CZ_HIST_URL) throw new Error('no simulada ' + url); pedidas++; return responde(); };
const ahora = Date.UTC(2026, 10, 28, 20, 37);
check(await W.czHistActualizar(ENV, ahora) === false && pedidas === 0, 'sin cazadores todavía, no pide nada');
db.prepare("INSERT INTO ap_estado (id, json, t) VALUES ('cazadores', ?, ?)").run(JSON.stringify(C), C.t);
check(await W.czHistActualizar(ENV, ahora) === true && pedidas === 1, 'con cazadores, la pide y la guarda');
let G = JSON.parse(db.prepare("SELECT json FROM ap_estado WHERE id = 'cazadores'").get().json);
check(G.historia && G.historia.cazadores.cz_contra_venta.rentAnualPct < -90 && G.historiaIntento === ahora && G.t === C.t && JSON.stringify(G.cz) === JSON.stringify(C.cz), 'se guarda dentro del estado sin tocar lo demás');
check(await W.czHistActualizar(ENV, ahora + 5 * 3600e3) === false && pedidas === 1, 'no la vuelve a pedir hasta pasadas 6 h');
responde = () => new Response('no', { status: 404 });
check(await W.czHistActualizar(ENV, ahora + 6 * 3600e3) === false && pedidas === 2, 'pasadas 6 h la vuelve a pedir; si falla…');
G = JSON.parse(db.prepare("SELECT json FROM ap_estado WHERE id = 'cazadores'").get().json);
check(G.historia && G.historia.leida === ahora && G.historiaIntento === ahora + 6 * 3600e3, '…conserva la que tenía y apunta el intento');
responde = () => { throw new Error('red caída'); };
check(await W.czHistActualizar(ENV, ahora + 13 * 3600e3) === false && pedidas === 3, 'una red caída no rompe nada');
responde = () => new Response(JSON.stringify({ ...real, relleno: 'x'.repeat(70000) }), { status: 200 });
check(await W.czHistActualizar(ENV, ahora + 20 * 3600e3) === false && pedidas === 4 && JSON.parse(db.prepare("SELECT json FROM ap_estado WHERE id = 'cazadores'").get().json).historia.leida === ahora, 'un archivo de más de 64 KB no se lee');

// 5) vistas: cazadores, comite y puerta
let v = await W.aprendizaje({ vista: 'cazadores' }, ENV);
check(v.rows.length === 8 && v.activos === 6 && v.rows.slice(-2).every((x) => x.estado === 'retirado' && x.pesoEquipoPct === 0 && /dirección/.test(x.motivoRetiro) && /T/.test(x.retiradoFecha)), 'vista cazadores: los 2 retirados al final, sin peso y con su motivo');
check(Math.abs(v.rows.reduce((a, x) => a + x.pesoEquipoPct, 0) - 100) < 1e-6 && v.rows.find((x) => x.id === 'cz_contra_venta').historiaAnualPct < -90, 'pesos del equipo al 100 % entre los activos; enseña la historia de cada uno');
const vc = await W.aprendizaje({ vista: 'comite' }, ENV);
check(vc.rows.length === 8 && vc.rows.every((x) => /^cz_/.test(x.id)) && vc.rows.filter((x) => x.estado === 'retirado').length === 2 && vc.rows.every((x) => typeof x.dictamen === 'string' && x.dictamen.length > 10), 'vista comite: dictamen de cada cazador (' + vc.rows.map((x) => x.estado).join(', ') + ')');
check(vc.decisiones.length === 2 && vc.decisiones.every((x) => x.tipo === 'cazador' && x.regla === 'direccion') && vc.reglas.length >= 6 && vc.cuenta.cazadoresActivos === 6 && vc.historia && /T/.test(vc.historia.leida), 'vista comite: decisiones, reglas y prueba con la historia leída el ' + vc.historia.leida);
db.prepare("INSERT INTO ap_estado (id, json, t) VALUES ('practicas', ?, ?)").run(JSON.stringify(W.prNuevo(T0)), T0);
const vp = await W.aprendizaje({ vista: 'puerta' }, ENV);
check(vp.rows.length === 6 && vp.rows.every((x) => x.puerta === 'cerrada' && /días en papel/.test(x.falta) && /auditoría pendiente/.test(x.falta) === (W.PUERTA.AUDITADA !== W.VERSION)) && vp.abiertas === 0, 'vista puerta: 6 cazadores activos, todas cerradas (faltan días; auditoría según la versión): ' + vp.rows[0].falta);
const cob = vp.rows.find((x) => /las 5 que más pagan/.test(x.candidato));
check(cob && cob.examen === false && /examen incompleto/.test(cob.falta) && /falta comprobarlo/.test(cob.examenTexto) && /T/.test(cob.diasMinimosHasta), 'el cubierto de 20 % gana en la historia pero su examen queda incompleto hasta comprobar el contado (' + cob.examenTexto + '); días mínimos el ' + cob.diasMinimosHasta);
check(vp.rows.some((x) => /sin resultado todavía/.test(x.falta)) && !vp.rows.some((x) => x.rentPct === 0 && /pierde en papel/.test(x.falta)), 'quien aún no ha operado sale «sin resultado todavía», no «pierde»');
const compra = vp.rows.find((x) => /compradores pagan/.test(x.candidato));
check(compra && compra.examen === false && /suspende el examen/.test(compra.falta), 'contra la compra: +69 % al año pero con t 0,8: no aprueba el examen de la puerta');
check(vp.condiciones.length === 5 && vp.condiciones.some((x) => /Auditoría independiente del servidor al día \(última auditada: v/.test(x)), 'la puerta explica sus 5 condiciones (desde la v2.15.0, el listón de los cubiertos)');
// a mitad de hora: la historia nueva ya dice que se retira, pero aún no ha pasado la hora en vivo
const G2 = JSON.parse(db.prepare("SELECT json FROM ap_estado WHERE id = 'cazadores'").get().json);
G2.cz.cz_contra_compra.st = { ...G2.cz.cz_contra_compra.st, n: 50, log: Math.log(0.85), dd: 0.15 };
G2.historia.cazadores.cz_contra_compra = { ...G2.historia.cazadores.cz_contra_compra, rentAnualPct: -30 };
db.prepare("UPDATE ap_estado SET json = ? WHERE id = 'cazadores'").run(JSON.stringify(G2));
const vc2 = await W.aprendizaje({ vista: 'comite' }, ENV), fila = vc2.rows.find((x) => x.id === 'cz_contra_compra');
check(fila.estado === 'vigilado' && /^Se retira en la próxima hora en vivo\. Motivo: suspende/.test(fila.dictamen), 'a mitad de hora: ' + fila.dictamen);
{ const hc = h.cazadores.cz_contra_compra, dc = vc.rows.find((x) => x.id === 'cz_contra_compra').dictamen;
  check(dc.startsWith('No pierde en la prueba con la historia (+' + Math.round(hc.rentAnualPct) + ' % al año, t ' + hc.t.toFixed(1).replace('.', ',') + ')') === (hc.rentAnualPct > 0) || hc.rentAnualPct <= 0, 'el comité dice lo mismo que la puerta sobre contra la compra: ' + dc); }
check(!JSON.stringify([v, vc, vp]).includes('NaN') && !JSON.stringify([v, vc, vp]).includes('undefined'), 'sin NaN');

console.log(fallos ? fallos + ' FALLOS' : 'todo OK');
process.exit(fallos ? 1 : 0);
