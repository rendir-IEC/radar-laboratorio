# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1388 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.2 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.3 % | -1.42 | -0.60 | 88.7 % | 1.07 | -19 % | -59 % | -28 % | -45 % |
| solo compras k3 | -8.2 % | 0.20 | 0.61 | 75.5 % | 1.06 | +7 % | +56 % | -15 % | -49 % |
| largo corto k5 | -34.6 % | -1.62 | -0.69 | 81.1 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -9.6 % | 0.16 | 0.51 | 76.7 % | 0.87 | +32 % | +50 % | -32 % | -49 % |
| lenta largo corto k5 | -22.3 % | -0.97 | -0.85 | 62.7 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -3.5 % | 0.25 | 0.29 | 74.2 % | 0.10 | +19 % | +120 % | -34 % | -50 % |
| lenta largo corto k5 un dia tarde | -23.0 % | -1.02 | -0.90 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -2.2 % | 0.27 | 0.31 | 75.6 % | 0.10 | +24 % | +144 % | -37 % | -51 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1388 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.060** (t = 10.3); positivo el 60 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 7.8). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -1.5 % al año, Sharpe 0.33, caída máxima 75.6 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -19.2 % | -0.30 | 0.47 | 70.4 % | 1.26 | -46 % | -26 % | +69 % | -34 % |
| solo compras k3 | 17.9 % | 0.58 | 1.02 | 64.4 % | 1.21 | -40 % | +128 % | +72 % | -21 % |
| largo corto k5 | -7.7 % | -0.09 | 0.79 | 58.4 % | 1.10 | -20 % | -19 % | +55 % | -26 % |
| solo compras k5 | 15.2 % | 0.54 | 0.96 | 54.8 % | 1.08 | -11 % | +111 % | +13 % | -20 % |
| lenta largo corto k5 | -11.9 % | -0.24 | 0.10 | 54.4 % | 0.42 | -10 % | -29 % | +59 % | -39 % |
| lenta solo compras k5 | 4.5 % | 0.37 | 0.54 | 61.6 % | 0.40 | +24 % | +64 % | +5 % | -44 % |
| lenta largo corto k5 un dia tarde | -24.3 % | -0.73 | -0.39 | 68.7 % | 0.42 | -20 % | -36 % | +36 % | -51 % |
| lenta solo compras k5 un dia tarde | -8.3 % | 0.16 | 0.33 | 73.3 % | 0.40 | +30 % | +49 % | -16 % | -56 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
