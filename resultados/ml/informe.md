# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1388 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.2 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.9 % | -1.49 | -0.68 | 89.6 % | 1.07 | -19 % | -59 % | -28 % | -50 % |
| solo compras k3 | -9.7 % | 0.17 | 0.59 | 76.7 % | 1.06 | +7 % | +56 % | -15 % | -52 % |
| largo corto k5 | -33.7 % | -1.57 | -0.64 | 80.3 % | 0.88 | -17 % | -47 % | -25 % | -36 % |
| solo compras k5 | -8.3 % | 0.18 | 0.54 | 75.4 % | 0.88 | +32 % | +50 % | -32 % | -46 % |
| lenta largo corto k5 | -21.6 % | -0.94 | -0.81 | 62.2 % | 0.11 | -28 % | -14 % | +7 % | -39 % |
| lenta solo compras k5 | -3.8 % | 0.24 | 0.28 | 74.4 % | 0.10 | +19 % | +120 % | -34 % | -50 % |
| lenta largo corto k5 un dia tarde | -22.7 % | -1.00 | -0.88 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | -1.9 % | 0.27 | 0.32 | 75.8 % | 0.10 | +24 % | +144 % | -37 % | -51 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1388 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.066** (t = 11.3); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 8.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -1.6 % al año, Sharpe 0.33, caída máxima 76.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -14.6 % | -0.16 | 0.59 | 61.4 % | 1.24 | -13 % | -30 % | +43 % | -37 % |
| solo compras k3 | 10.3 % | 0.48 | 0.94 | 64.0 % | 1.21 | +0 % | +51 % | +68 % | -43 % |
| largo corto k5 | -11.5 % | -0.24 | 0.68 | 57.8 % | 1.11 | -8 % | -33 % | +51 % | -33 % |
| solo compras k5 | 1.6 % | 0.34 | 0.78 | 64.1 % | 1.08 | +14 % | +47 % | +26 % | -50 % |
| lenta largo corto k5 | 5.1 % | 0.32 | 0.66 | 38.5 % | 0.43 | +1 % | +9 % | +11 % | -1 % |
| lenta solo compras k5 | 36.9 % | 0.81 | 0.97 | 54.7 % | 0.41 | +44 % | +239 % | -7 % | -27 % |
| lenta largo corto k5 un dia tarde | -24.0 % | -0.68 | -0.34 | 69.1 % | 0.43 | -7 % | -34 % | -28 % | -20 % |
| lenta solo compras k5 un dia tarde | 4.0 % | 0.38 | 0.54 | 73.8 % | 0.41 | +54 % | +116 % | -44 % | -38 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
