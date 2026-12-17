# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1387 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.8 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.0 % | -1.45 | -0.63 | 89.0 % | 1.08 | -19 % | -59 % | -28 % | -47 % |
| solo compras k3 | -9.3 % | 0.18 | 0.60 | 76.5 % | 1.07 | +7 % | +56 % | -15 % | -52 % |
| largo corto k5 | -34.2 % | -1.60 | -0.67 | 80.7 % | 0.88 | -17 % | -47 % | -25 % | -38 % |
| solo compras k5 | -9.3 % | 0.16 | 0.52 | 76.0 % | 0.87 | +32 % | +50 % | -32 % | -49 % |
| lenta largo corto k5 | -21.9 % | -0.95 | -0.83 | 62.6 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -4.0 % | 0.24 | 0.28 | 75.0 % | 0.10 | +19 % | +120 % | -34 % | -51 % |
| lenta largo corto k5 un dia tarde | -22.7 % | -1.00 | -0.88 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | -2.9 % | 0.26 | 0.30 | 76.7 % | 0.10 | +24 % | +144 % | -37 % | -53 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1387 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.065** (t = 11.0); positivo el 60 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 8.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -2.2 % al año, Sharpe 0.33, caída máxima 76.1 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -15.9 % | -0.20 | 0.56 | 56.6 % | 1.25 | -21 % | -6 % | +22 % | -43 % |
| solo compras k3 | 68.8 % | 1.11 | 1.58 | 52.9 % | 1.21 | +37 % | +340 % | +14 % | +7 % |
| largo corto k5 | -13.5 % | -0.28 | 0.58 | 48.9 % | 1.11 | -13 % | -6 % | +13 % | -38 % |
| solo compras k5 | 35.0 % | 0.79 | 1.21 | 54.4 % | 1.06 | +50 % | +175 % | +14 % | -34 % |
| lenta largo corto k5 | -14.0 % | -0.29 | 0.03 | 59.6 % | 0.42 | -21 % | -14 % | +30 % | -36 % |
| lenta solo compras k5 | 22.1 % | 0.63 | 0.79 | 55.1 % | 0.40 | +22 % | +140 % | +12 % | -35 % |
| lenta largo corto k5 un dia tarde | -26.5 % | -0.79 | -0.46 | 72.0 % | 0.42 | -26 % | -18 % | -11 % | -43 % |
| lenta solo compras k5 un dia tarde | 2.4 % | 0.35 | 0.51 | 67.5 % | 0.40 | +14 % | +110 % | -14 % | -47 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
