# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1387 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.0 % al año, Sharpe 0.49, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.7 % | -1.48 | -0.67 | 89.5 % | 1.07 | -19 % | -59 % | -28 % | -50 % |
| solo compras k3 | -8.2 % | 0.20 | 0.61 | 74.2 % | 1.06 | +7 % | +56 % | -15 % | -49 % |
| largo corto k5 | -33.9 % | -1.59 | -0.66 | 80.6 % | 0.88 | -17 % | -47 % | -25 % | -37 % |
| solo compras k5 | -8.8 % | 0.17 | 0.53 | 74.9 % | 0.88 | +32 % | +50 % | -32 % | -48 % |
| lenta largo corto k5 | -22.6 % | -0.99 | -0.87 | 62.5 % | 0.11 | -28 % | -14 % | +7 % | -42 % |
| lenta solo compras k5 | -4.6 % | 0.23 | 0.27 | 74.1 % | 0.10 | +19 % | +120 % | -34 % | -52 % |
| lenta largo corto k5 un dia tarde | -23.0 % | -1.02 | -0.90 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -1.4 % | 0.28 | 0.33 | 74.6 % | 0.10 | +24 % | +144 % | -37 % | -50 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1387 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.069** (t = 11.8); positivo el 60 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.051 (t = 8.7). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -2.6 % al año, Sharpe 0.32, caída máxima 76.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -13.1 % | -0.13 | 0.63 | 61.6 % | 1.23 | +6 % | -34 % | -16 % | -1 % |
| solo compras k3 | 10.9 % | 0.49 | 0.94 | 56.3 % | 1.20 | +25 % | +86 % | -27 % | -13 % |
| largo corto k5 | -12.5 % | -0.25 | 0.62 | 53.4 % | 1.10 | +6 % | -3 % | -8 % | -37 % |
| solo compras k5 | 14.3 % | 0.53 | 0.96 | 55.7 % | 1.08 | +46 % | +92 % | -19 % | -27 % |
| lenta largo corto k5 | -5.3 % | -0.01 | 0.35 | 36.7 % | 0.45 | +3 % | -2 % | -3 % | -17 % |
| lenta solo compras k5 | 15.9 % | 0.55 | 0.72 | 59.1 % | 0.44 | +24 % | +142 % | -25 % | -23 % |
| lenta largo corto k5 un dia tarde | -26.8 % | -0.83 | -0.47 | 74.3 % | 0.45 | -5 % | -17 % | -30 % | -45 % |
| lenta solo compras k5 un dia tarde | -4.0 % | 0.26 | 0.43 | 77.3 % | 0.44 | +30 % | +113 % | -38 % | -51 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
