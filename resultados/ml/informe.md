# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1391 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.5 % al año, Sharpe 0.50, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.6 % | -1.43 | -0.62 | 88.7 % | 1.07 | -19 % | -59 % | -28 % | -46 % |
| solo compras k3 | -7.1 % | 0.22 | 0.63 | 74.5 % | 1.06 | +7 % | +56 % | -15 % | -47 % |
| largo corto k5 | -34.6 % | -1.63 | -0.70 | 81.2 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -9.8 % | 0.15 | 0.51 | 76.6 % | 0.88 | +32 % | +50 % | -32 % | -50 % |
| lenta largo corto k5 | -21.2 % | -0.92 | -0.80 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -38 % |
| lenta solo compras k5 | -3.2 % | 0.25 | 0.29 | 72.9 % | 0.10 | +19 % | +120 % | -34 % | -49 % |
| lenta largo corto k5 un dia tarde | -22.6 % | -1.00 | -0.88 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -38 % |
| lenta solo compras k5 un dia tarde | -0.7 % | 0.29 | 0.34 | 73.8 % | 0.10 | +24 % | +144 % | -37 % | -48 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1391 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.061** (t = 10.3); positivo el 60 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.046 (t = 7.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 1.9 % al año, Sharpe 0.38, caída máxima 75.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -29.6 % | -0.58 | 0.13 | 78.9 % | 1.21 | -30 % | -52 % | -13 % | -11 % |
| solo compras k3 | 28.8 % | 0.70 | 1.16 | 57.3 % | 1.20 | +21 % | +93 % | +0 % | +12 % |
| largo corto k5 | -29.6 % | -0.84 | -0.04 | 75.7 % | 1.08 | -22 % | -44 % | -12 % | -31 % |
| solo compras k5 | 19.9 % | 0.60 | 1.02 | 57.5 % | 1.06 | +31 % | +75 % | +23 % | -29 % |
| lenta largo corto k5 | -28.8 % | -0.84 | -0.53 | 77.0 % | 0.40 | -22 % | -17 % | -28 % | -42 % |
| lenta solo compras k5 | 24.7 % | 0.66 | 0.82 | 51.8 % | 0.37 | +53 % | +110 % | +1 % | -29 % |
| lenta largo corto k5 un dia tarde | -33.3 % | -1.09 | -0.77 | 81.7 % | 0.40 | -25 % | -27 % | -37 % | -38 % |
| lenta solo compras k5 un dia tarde | -0.6 % | 0.28 | 0.44 | 69.8 % | 0.37 | +36 % | +80 % | -20 % | -50 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
