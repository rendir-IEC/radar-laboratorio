# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1375 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 9.4 % al año, Sharpe 0.47, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.4 % | -1.52 | -0.71 | 89.8 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -14.2 % | 0.10 | 0.51 | 78.5 % | 1.06 | +7 % | +56 % | -15 % | -61 % |
| largo corto k5 | -34.3 % | -1.60 | -0.68 | 80.5 % | 0.88 | -17 % | -47 % | -25 % | -38 % |
| solo compras k5 | -12.3 % | 0.11 | 0.46 | 76.8 % | 0.87 | +32 % | +50 % | -32 % | -55 % |
| lenta largo corto k5 | -23.4 % | -1.02 | -0.91 | 63.7 % | 0.11 | -28 % | -14 % | +7 % | -44 % |
| lenta solo compras k5 | -6.3 % | 0.20 | 0.24 | 74.2 % | 0.10 | +19 % | +120 % | -34 % | -55 % |
| lenta largo corto k5 un dia tarde | -23.9 % | -1.05 | -0.94 | 65.2 % | 0.11 | -30 % | -17 % | +5 % | -42 % |
| lenta solo compras k5 un dia tarde | -4.6 % | 0.23 | 0.27 | 76.0 % | 0.10 | +24 % | +144 % | -37 % | -56 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1375 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.071** (t = 12.3); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 8.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -2.6 % al año, Sharpe 0.31, caída máxima 74.7 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -0.0 % | 0.21 | 0.97 | 47.7 % | 1.24 | +15 % | +29 % | -24 % | -11 % |
| solo compras k3 | 40.1 % | 0.83 | 1.29 | 53.8 % | 1.19 | +71 % | +238 % | -9 % | -32 % |
| largo corto k5 | -9.7 % | -0.18 | 0.74 | 47.5 % | 1.10 | -8 % | -8 % | -0 % | -20 % |
| solo compras k5 | 17.4 % | 0.57 | 1.00 | 51.8 % | 1.07 | +37 % | +110 % | +1 % | -37 % |
| lenta largo corto k5 | 0.1 % | 0.16 | 0.51 | 41.6 % | 0.43 | -14 % | +25 % | +22 % | -24 % |
| lenta solo compras k5 | 16.0 % | 0.55 | 0.72 | 61.7 % | 0.41 | +20 % | +164 % | +14 % | -52 % |
| lenta largo corto k5 un dia tarde | -17.2 % | -0.49 | -0.12 | 60.8 % | 0.43 | -17 % | -21 % | -8 % | -19 % |
| lenta solo compras k5 un dia tarde | -0.8 % | 0.29 | 0.46 | 66.5 % | 0.41 | +32 % | +76 % | -17 % | -50 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
