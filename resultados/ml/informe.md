# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1399 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.052** (t = 6.8); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.9 % al año, Sharpe 0.51, caída máxima 65.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.9 % | -1.49 | -0.68 | 90.0 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -10.3 % | 0.17 | 0.58 | 77.3 % | 1.06 | +7 % | +56 % | -15 % | -54 % |
| largo corto k5 | -35.1 % | -1.66 | -0.73 | 82.0 % | 0.88 | -17 % | -47 % | -25 % | -42 % |
| solo compras k5 | -10.6 % | 0.14 | 0.49 | 77.8 % | 0.88 | +32 % | +50 % | -32 % | -52 % |
| lenta largo corto k5 | -22.7 % | -1.00 | -0.88 | 62.9 % | 0.11 | -28 % | -14 % | +7 % | -43 % |
| lenta solo compras k5 | -4.3 % | 0.23 | 0.28 | 73.6 % | 0.10 | +19 % | +120 % | -34 % | -51 % |
| lenta largo corto k5 un dia tarde | -23.4 % | -1.04 | -0.93 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -41 % |
| lenta solo compras k5 un dia tarde | -2.4 % | 0.27 | 0.31 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -52 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1399 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.070** (t = 11.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.052 (t = 8.8). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -8.6 % al año, Sharpe 0.24, caída máxima 78.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -22.0 % | -0.38 | 0.37 | 69.3 % | 1.23 | -20 % | -43 % | +37 % | -38 % |
| solo compras k3 | -0.9 % | 0.33 | 0.78 | 69.0 % | 1.20 | -1 % | +69 % | +3 % | -44 % |
| largo corto k5 | -22.6 % | -0.62 | 0.23 | 67.2 % | 1.09 | -9 % | -43 % | +26 % | -42 % |
| solo compras k5 | -5.7 % | 0.23 | 0.65 | 69.1 % | 1.06 | +26 % | +55 % | -20 % | -49 % |
| lenta largo corto k5 | -10.5 % | -0.19 | 0.14 | 55.0 % | 0.41 | -6 % | +12 % | +22 % | -49 % |
| lenta solo compras k5 | 1.3 % | 0.34 | 0.49 | 70.4 % | 0.38 | +38 % | +66 % | -4 % | -52 % |
| lenta largo corto k5 un dia tarde | -24.1 % | -0.72 | -0.39 | 71.7 % | 0.41 | -14 % | +13 % | -32 % | -48 % |
| lenta solo compras k5 un dia tarde | -10.4 % | 0.16 | 0.31 | 78.7 % | 0.38 | +26 % | +98 % | -40 % | -56 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
