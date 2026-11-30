// Revisión de la v2.16.0: «no nace nadie cuya idea es la misma apuesta que la de un vivo de su grupo», con la tabla real
// del laboratorio (dfc01a8). Cada comprobación dice lo que DEBERÍA pasar.
// Uso: WORKER=/ruta/worker.js TABLA=/ruta/examen.json node prueba_auditoria_v216.mjs
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';

const WORKER = process.env.WORKER || new URL('../worker.js', import.meta.url).pathname;
const REPO = process.env.REPO || new URL('../..', import.meta.url).pathname.replace(/\/$/, '');
const TABLA = process.env.TABLA || REPO + '/resultados/examen.json';
let fallos = 0;
const check = (ok, msg) => { console.log((ok ? 'OK    ' : 'FALLO ') + msg); if (!ok) fallos++; };
const tmp = path.join(os.tmpdir(), 'aud_v216_' + process.pid + '.mjs');
fs.writeFileSync(tmp, fs.readFileSync(WORKER, 'utf8') + '\nexport { prNuevo, prRellena, prSeries, prSerieDe, apLabIdent, exActualizar, avisosHora, AP, PR, H1 };\n');
const W = await import(tmp);
fs.unlinkSync(tmp);
const crudo = fs.readFileSync(TABLA, 'utf8');
const J = JSON.parse(crudo), K = 1 + J.riesgos.length;
// la tabla tal como la guarda el servidor (exActualizar)
const guardada = async (txt) => {
  const db = new DatabaseSync(':memory:'); db.exec('CREATE TABLE ap_estado (id TEXT PRIMARY KEY, json TEXT NOT NULL, t INTEGER)');
  const stmt = (sql, a = []) => ({ bind: (...b) => stmt(sql, b), first: async () => db.prepare(sql).get(...a) ?? null, run: async () => { db.prepare(sql).run(...a); return {}; } });
  globalThis.fetch = async () => new Response(txt, { status: 200 });
  await W.exActualizar({ DB: { prepare: (s) => stmt(s) } }, 1e12);
  return JSON.parse(db.prepare("SELECT json FROM ap_estado WHERE id = 'examen'").get().json);
};
// todas las ideas «repartidas» de la gramática, con su fila en la tabla
const specs = [];
for (const senal of ['cruce', 'impulso', 'rebote']) for (const a of W.AP.SPANS) for (const b of senal === 'cruce' ? W.AP.SPANS.filter((x) => x > a) : [null])
  for (const [forma, k] of [['signo', null], ['continua', 0.5], ['continua', 1], ['continua', 2]]) for (const modo of ['serie', 'seccion']) for (const lado of ['ambos', 'largos', 'cortos'])
    for (const filtro of ['ninguno', 'btc_alcista', 'btc_bajista']) for (const cada of [1, 24]) {
      const sp = { senal, a, forma, modo, lado, filtro, cada }; if (b != null) sp.b = b; if (k != null) sp.k = k;
      const v = J.ideas[W.apLabIdent(sp)]; if (v) specs.push({ sp, v });
    }
const aprueba1 = (v) => (v[0] & 1) === 1;
const porFam = {};
for (const x of specs) (porFam[x.v[K]] = porFam[x.v[K]] || []).push(x);
const T0 = Date.UTC(2026, 11, 1, 10);

// 1) dos ideas de la misma familia que aprueban con ×1; el laboratorio publica otra tabla con las familias numeradas de otra forma
{
  const fam = Object.values(porFam).find((xs) => xs.filter((x) => aprueba1(x.v)).length >= 2);
  const [a, b] = fam.filter((x) => aprueba1(x.v));
  const X1 = await guardada(crudo);
  const J2 = JSON.parse(crudo); for (const v of Object.values(J2.ideas)) v[K] += 5000; J2.generado = 'renumerada';
  const X2 = await guardada(JSON.stringify(J2));
  const P = W.prNuevo(T0);
  const A = P.alumnos.find((x) => x.grupo === 'normal' && x.origen === 'base');
  Object.assign(A, { spec: a.sp, riesgo: 1, conc: null }); delete A.serie;
  W.prSeries(P, X1);
  P.alumnos.splice(P.alumnos.findIndex((x) => x.grupo === 'normal' && x !== A), 1); // una plaza libre en el grupo normal
  X2.sugeridas = [{ spec: b.sp, riesgo: 1, conc: null, origen: 'laboratorio', motivo: 'x' }];
  W.prRellena(P, T0 + W.H1, X2);
  const nace = P.alumnos.some((x) => x !== A && W.apLabIdent(x.spec) === W.apLabIdent(b.sp) && x.grupo === 'normal');
  check(!nace, 'misma partición en las familias, otra numeración: la sugerida «' + W.apLabIdent(b.sp) + '» es la misma apuesta que el vivo «' + W.apLabIdent(a.sp) + '» y no debe nacer (nace: ' + nace + ')');
}

// 2) un vivo cuya idea ya no aprueba (p. ej. una de las bases) y una sugerida de su misma familia que sí aprueba
{
  const fam = Object.values(porFam).find((xs) => xs.some((x) => !(x.v[0])) && xs.some((x) => aprueba1(x.v)));
  const n = fam.find((x) => !(x.v[0])), b = fam.find((x) => aprueba1(x.v));
  const X = await guardada(crudo);
  const P = W.prNuevo(T0);
  const A = P.alumnos.find((x) => x.grupo === 'normal' && x.origen === 'base');
  Object.assign(A, { spec: n.sp, riesgo: 1, conc: null }); delete A.serie;
  P.alumnos.splice(P.alumnos.findIndex((x) => x.grupo === 'normal' && x !== A), 1);
  X.sugeridas = [{ spec: b.sp, riesgo: 1, conc: null, origen: 'laboratorio', motivo: 'x' }];
  W.prRellena(P, T0 + W.H1, X);
  const nace = P.alumnos.some((x) => x !== A && W.apLabIdent(x.spec) === W.apLabIdent(b.sp) && x.grupo === 'normal');
  check(A.serie != null && !nace, 'un vivo con una idea que ya no aprueba conserva su familia (' + A.serie + ') y la sugerida de su misma apuesta no nace (nace: ' + nace + ')');
}

// 3) avisos: con 10 pendientes y ntfy rechazando, ¿cuántas peticiones salen en el minuto :47 del lunes del plan?
{
  const db = new DatabaseSync(':memory:'); db.exec('CREATE TABLE ap_estado (id TEXT PRIMARY KEY, json TEXT NOT NULL, t INTEGER)');
  const stmt = (sql, a = []) => ({ bind: (...b) => stmt(sql, b), first: async () => db.prepare(sql).get(...a) ?? null, run: async () => { db.prepare(sql).run(...a); return {}; } });
  const ENV = { DB: { prepare: (s) => stmt(s), batch: async () => [] } };
  const lunes = Date.UTC(2026, 11, 7, 8, 47, 10); // lunes 7-12, 9:47 en Madrid
  const pend = Array.from({ length: 10 }, (_, i) => ({ titulo: 'pendiente ' + i, texto: 'x', prioridad: 3, etiquetas: [], t: new Date(lunes - 3600e3).toISOString(), intentos: 1 }));
  db.prepare("INSERT INTO ap_estado (id, json, t) VALUES ('avisos', ?, 0)").run(JSON.stringify({ canal: 'radar-prueba', enviados: [], reintentar: pend, fuertes: [], semanaGenerado: 'viejo' }));
  const rk = JSON.parse(fs.readFileSync(REPO + '/resultados/semana/ranking.json', 'utf8'));
  let n = 0, ntfy = 0;
  globalThis.fetch = async (url) => { n++; const u = new URL(url); if (u.host === 'ntfy.sh') { ntfy++; return new Response('lento', { status: 429 }); } if (u.host === 'raw.githubusercontent.com') return new Response(JSON.stringify(rk), { status: 200 }); return new Response('caído', { status: 503 }); };
  const realNow = Date.now; Date.now = () => lunes;
  await W.avisosHora(ENV, lunes);
  Date.now = realNow;
  check(n + 20 <= 50, ':47 del lunes del plan con 10 avisos pendientes, ntfy rechazando y Bitstamp, Kraken e Hyperliquid caídos: ' + n + ' peticiones (' + ntfy + ' a ntfy) + 20 del libro de órdenes = ' + (n + 20) + ' (límite 50)');
}

console.log(fallos ? fallos + ' FALLOS' : 'todo OK');
process.exit(fallos ? 1 : 0);
