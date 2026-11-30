import { cuenta, veces, montecarlo, estudiar } from './dos_anos.mjs';
let f = 0; const check = (ok, m) => { console.log((ok ? 'OK    ' : 'FALLO ') + m); if (!ok) f++; };
check(veces(0.79) === 2 && veces(0.8) === 1.5 && veces(1.2) === 1 && veces(2.0) === 0.5 && veces(3) === 0, 'tramos del plan');
// precio constante 100: cada semana compra 80,17 € (fijo) con 0,4 % de coste
const c = new Array(200 + 104 * 7 + 1).fill(100);
const a = cuenta(c, 200, 104, 'fijo');
check(Math.abs(a.invertido - 104 * 962 / 12) < 1e-6 && Math.abs(a.veces - 0.996) < 1e-9, 'precio quieto: recupera lo puesto menos el 0,4 % (' + a.veces + ')');
const b = cuenta(c, 200, 104, 'plan');
check(Math.abs(b.invertido - 104 * 962 / 12) < 1e-6, 'precio igual a su media (múltiplo 1): ×1');
// precio a la mitad de su media: ×2
const c2 = new Array(199).fill(200).concat(new Array(104 * 7 + 2).fill(100)); // el domingo cierra a 100 y la media de 200 días es ~199,5
const b2 = cuenta(c2, 200, 1, 'plan');
check(Math.abs(b2.invertido - 2 * 962 / 12) < 1e-6, 'precio a la mitad de su media: ×2 la primera semana (' + b2.invertido.toFixed(2) + ' €)');
// Monte Carlo sin tendencia con rendimientos 0: valor = invertido × 0,996
const mc = montecarlo(c, new Array(500).fill(0), { caminos: 50, centrar: true });
check(Math.abs(mc.final.veces.mediana - 1) < 0.01 && mc.bandas.length === 105, 'Monte Carlo con precio quieto: ×1 y 105 semanas');
// datos sintéticos con fechas: estudiar() sin red
const rows = []; let px = 300; let t = Date.UTC(2015, 0, 1);
let sem = 1; for (let i = 0; i < 4300; i++) { sem = (sem * 1103515245 + 12345) % 2147483648; px *= Math.exp(0.001 + 0.03 * (sem / 2147483648 - 0.5)); rows.push({ fecha: new Date(t + i * 864e5).toISOString().slice(0, 10), c: px }); }
const r = await estudiar(rows);
check(r.historia.plan.dosAnos.casos > 400 && r.mismoMomentoDelCiclo.length === 3 && r.montecarlo.desde2018.plan.bandas.length === 105 && !JSON.stringify(r).includes('NaN'), 'estudio completo sin NaN (' + r.historia.plan.dosAnos.casos + ' comienzos)');
console.log(f ? f + ' FALLOS' : 'todo OK'); process.exit(f ? 1 : 0);
