# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1375 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 9.1 % al año, Sharpe 0.47, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.4 % | -1.46 | -0.65 | 89.1 % | 1.07 | -19 % | -59 % | -28 % | -48 % |
| solo compras k3 | -12.3 % | 0.13 | 0.54 | 76.6 % | 1.06 | +7 % | +56 % | -15 % | -57 % |
| largo corto k5 | -34.3 % | -1.61 | -0.68 | 80.5 % | 0.88 | -17 % | -47 % | -25 % | -38 % |
| solo compras k5 | -12.0 % | 0.12 | 0.47 | 76.5 % | 0.87 | +32 % | +50 % | -32 % | -54 % |
| lenta largo corto k5 | -23.1 % | -1.01 | -0.89 | 63.2 % | 0.11 | -28 % | -14 % | +7 % | -43 % |
| lenta solo compras k5 | -6.0 % | 0.20 | 0.25 | 73.9 % | 0.10 | +19 % | +120 % | -34 % | -54 % |
| lenta largo corto k5 un dia tarde | -23.1 % | -1.02 | -0.90 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | -3.2 % | 0.25 | 0.29 | 74.6 % | 0.10 | +24 % | +144 % | -37 % | -53 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1375 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.067** (t = 11.4); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 8.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -6.0 % al año, Sharpe 0.26, caída máxima 77.0 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -8.0 % | -0.00 | 0.78 | 57.5 % | 1.24 | -7 % | +17 % | -29 % | -5 % |
| solo compras k3 | 48.0 % | 0.91 | 1.35 | 43.5 % | 1.20 | +22 % | +275 % | +3 % | -8 % |
| largo corto k5 | 1.7 % | 0.21 | 1.12 | 38.0 % | 1.12 | -10 % | -7 % | +6 % | +20 % |
| solo compras k5 | 47.6 % | 0.93 | 1.35 | 41.4 % | 1.08 | +29 % | +232 % | +14 % | -11 % |
| lenta largo corto k5 | -6.7 % | -0.06 | 0.30 | 50.1 % | 0.44 | -8 % | -8 % | +10 % | -18 % |
| lenta solo compras k5 | 31.1 % | 0.75 | 0.92 | 52.1 % | 0.42 | +45 % | +165 % | +7 % | -33 % |
| lenta largo corto k5 un dia tarde | -22.4 % | -0.66 | -0.29 | 67.1 % | 0.44 | -14 % | -31 % | -6 % | -31 % |
| lenta solo compras k5 un dia tarde | 6.5 % | 0.41 | 0.58 | 64.3 % | 0.42 | +41 % | +72 % | +17 % | -56 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
