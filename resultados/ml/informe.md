# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1386 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 57 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 9.7 % al año, Sharpe 0.48, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.0 % | -1.51 | -0.69 | 89.7 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -13.2 % | 0.12 | 0.53 | 77.6 % | 1.06 | +7 % | +56 % | -15 % | -59 % |
| largo corto k5 | -34.0 % | -1.59 | -0.66 | 80.5 % | 0.88 | -17 % | -47 % | -25 % | -38 % |
| solo compras k5 | -12.4 % | 0.11 | 0.46 | 76.9 % | 0.87 | +32 % | +50 % | -32 % | -55 % |
| lenta largo corto k5 | -22.4 % | -0.98 | -0.86 | 62.3 % | 0.11 | -28 % | -14 % | +7 % | -42 % |
| lenta solo compras k5 | -5.7 % | 0.21 | 0.25 | 73.9 % | 0.10 | +19 % | +120 % | -34 % | -54 % |
| lenta largo corto k5 un dia tarde | -22.7 % | -1.00 | -0.88 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | -2.5 % | 0.26 | 0.31 | 74.1 % | 0.10 | +24 % | +144 % | -37 % | -52 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1386 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.063** (t = 11.0); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -1.4 % al año, Sharpe 0.33, caída máxima 75.0 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -18.6 % | -0.30 | 0.48 | 78.0 % | 1.25 | -23 % | -45 % | +25 % | -13 % |
| solo compras k3 | 21.7 % | 0.62 | 1.11 | 56.0 % | 1.23 | -9 % | +121 % | +14 % | -8 % |
| largo corto k5 | -15.9 % | -0.38 | 0.52 | 73.6 % | 1.12 | -20 % | -50 % | +37 % | -6 % |
| solo compras k5 | 11.4 % | 0.49 | 0.93 | 55.9 % | 1.10 | +14 % | +40 % | +9 % | -13 % |
| lenta largo corto k5 | -10.6 % | -0.18 | 0.17 | 56.9 % | 0.45 | -18 % | -19 % | +6 % | -8 % |
| lenta solo compras k5 | 20.1 % | 0.60 | 0.78 | 44.2 % | 0.43 | +22 % | +115 % | -20 % | -5 % |
| lenta largo corto k5 un dia tarde | -30.9 % | -1.07 | -0.69 | 78.7 % | 0.45 | -20 % | -23 % | -18 % | -52 % |
| lenta solo compras k5 un dia tarde | -14.3 % | 0.05 | 0.23 | 78.8 % | 0.43 | +17 % | +72 % | -25 % | -63 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
