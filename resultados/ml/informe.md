# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1369 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 14.7 % al año, Sharpe 0.54, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.5 % | -1.48 | -0.66 | 89.1 % | 1.07 | -19 % | -59 % | -28 % | -48 % |
| solo compras k3 | -8.9 % | 0.19 | 0.60 | 72.9 % | 1.06 | +7 % | +56 % | -15 % | -50 % |
| largo corto k5 | -33.4 % | -1.56 | -0.63 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -34 % |
| solo compras k5 | -6.7 % | 0.21 | 0.56 | 70.9 % | 0.87 | +32 % | +50 % | -32 % | -43 % |
| lenta largo corto k5 | -21.3 % | -0.92 | -0.80 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -38 % |
| lenta solo compras k5 | 0.1 % | 0.30 | 0.35 | 67.0 % | 0.10 | +19 % | +120 % | -34 % | -42 % |
| lenta largo corto k5 un dia tarde | -21.8 % | -0.95 | -0.83 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -35 % |
| lenta solo compras k5 un dia tarde | 3.2 % | 0.35 | 0.40 | 70.0 % | 0.10 | +24 % | +144 % | -37 % | -40 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1369 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.067** (t = 11.4); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 8.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 0.7 % al año, Sharpe 0.36, caída máxima 73.8 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 6.2 % | 0.35 | 1.17 | 44.8 % | 1.26 | -6 % | -10 % | +50 % | -0 % |
| solo compras k3 | 29.8 % | 0.71 | 1.18 | 48.0 % | 1.22 | +36 % | +118 % | +31 % | -32 % |
| largo corto k5 | -10.8 % | -0.21 | 0.71 | 45.8 % | 1.12 | -7 % | -14 % | +36 % | -40 % |
| solo compras k5 | 13.7 % | 0.52 | 0.96 | 52.3 % | 1.09 | +34 % | +90 % | -3 % | -34 % |
| lenta largo corto k5 | -1.4 % | 0.10 | 0.47 | 40.0 % | 0.44 | -14 % | -2 % | +13 % | -1 % |
| lenta solo compras k5 | 19.5 % | 0.60 | 0.78 | 43.9 % | 0.42 | +30 % | +73 % | +12 % | -22 % |
| lenta largo corto k5 un dia tarde | -30.1 % | -1.04 | -0.67 | 76.1 % | 0.44 | -28 % | -30 % | -28 % | -28 % |
| lenta solo compras k5 un dia tarde | -4.3 % | 0.21 | 0.40 | 67.4 % | 0.42 | +25 % | +71 % | -31 % | -42 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
