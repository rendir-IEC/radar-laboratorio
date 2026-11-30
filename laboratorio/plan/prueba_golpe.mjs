import { golpeYPlan, montecarlo, estudiar, PRESUPUESTO } from './golpe.mjs';
let f = 0; const check = (ok, m) => { console.log((ok ? 'OK    ' : 'FALLO ') + m); if (!ok) f++; };
const n = 200 + 104 * 7 + 1;
// precio quieto: el golpe pierde el 0,4 %; el plan, el 0,4 % de lo que invierte
const c = new Array(n).fill(100);
const a = golpeYPlan(c, 200, 104);
check(Math.abs(a.golpe.fin - 0.996) < 1e-9, 'precio quieto: golpe ×0,996 (' + a.golpe.fin + ')');
check(Math.abs(a.plan.fin - (1 - (a.plan.invertido * 0.004) / PRESUPUESTO)) < 1e-9 && a.plan.invertido <= PRESUPUESTO + 1e-9, 'precio quieto: el plan pierde el 0,4 % de lo invertido y no pasa del presupuesto (' + a.plan.invertido.toFixed(2) + ' €)');
// el precio se duplica justo después de empezar: el golpe gana más
const c2 = new Array(200).fill(100).concat(new Array(n - 200).fill(200));
const b = golpeYPlan(c2, 200, 104);
check(Math.abs(b.golpe.fin - 2 * 0.996) < 1e-9 && b.plan.fin < b.golpe.fin, 'el precio se duplica al empezar: golpe ×1,99 y el plan menos (' + b.plan.fin.toFixed(3) + ')');
// el precio cae a la mitad justo después de empezar: el plan pierde menos
const c3 = new Array(200).fill(100).concat(new Array(n - 200).fill(50));
const d = golpeYPlan(c3, 200, 104);
check(Math.abs(d.golpe.fin - 0.498) < 1e-9 && d.plan.fin > d.golpe.fin && Math.abs(d.golpe.peor - 0.498) < 1e-9, 'el precio cae a la mitad: golpe ×0,50 y el plan más (' + d.plan.fin.toFixed(3) + ')');
// el plan nunca invierte más que el presupuesto aunque el precio esté muy por debajo de su media (×2 cada semana)
check(d.plan.invertido <= PRESUPUESTO + 1e-9 && d.invertidoSerie.every((x, i, v) => i === 0 || x >= v[i - 1]), 'tope del presupuesto (' + d.plan.invertido.toFixed(2) + ' €)');
// Monte Carlo con rendimientos 0
const mc = montecarlo(c, new Array(500).fill(0), { caminos: 40, centrar: true });
check(Math.abs(mc.dosAnos.golpe.veces.mediana - 1) < 0.01 && mc.dosAnos.casos === 40 && mc.alHalving.casos === 40, 'Monte Carlo con precio quieto: ×1');
// estudio sin red con datos sintéticos
const rows = []; let px = 300; const t = Date.UTC(2015, 0, 1);
let sem = 1; for (let i = 0; i < 4300; i++) { sem = (sem * 1103515245 + 12345) % 2147483648; px *= Math.exp(0.001 + 0.03 * (sem / 2147483648 - 0.5)); rows.push({ fecha: new Date(t + i * 864e5).toISOString().slice(0, 10), c: px }); }
const r = await estudiar(rows);
const txt = JSON.stringify(r);
check(r.historia.dosAnos.todos.casos > 400 && r.mismoMomentoDelCiclo.length === 3 && !txt.includes('NaN') && r.montecarlo.desde2018.alHalving.casos === 5000, 'estudio completo sin NaN (' + r.historia.dosAnos.todos.casos + ' comienzos)');
console.log(f ? f + ' FALLOS' : 'todo OK'); process.exit(f ? 1 : 0);
