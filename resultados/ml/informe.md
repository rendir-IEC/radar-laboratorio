# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1385 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 9.4 % al año, Sharpe 0.47, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.7 % | -1.49 | -0.67 | 89.4 % | 1.07 | -19 % | -59 % | -28 % | -49 % |
| solo compras k3 | -10.3 % | 0.16 | 0.58 | 74.8 % | 1.06 | +7 % | +56 % | -15 % | -54 % |
| largo corto k5 | -34.4 % | -1.62 | -0.69 | 81.0 % | 0.88 | -17 % | -47 % | -25 % | -39 % |
| solo compras k5 | -11.2 % | 0.13 | 0.48 | 75.8 % | 0.87 | +32 % | +50 % | -32 % | -53 % |
| lenta largo corto k5 | -22.2 % | -0.97 | -0.85 | 62.5 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -4.9 % | 0.22 | 0.27 | 73.5 % | 0.10 | +19 % | +120 % | -34 % | -52 % |
| lenta largo corto k5 un dia tarde | -23.4 % | -1.04 | -0.92 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -3.4 % | 0.25 | 0.29 | 75.1 % | 0.10 | +24 % | +144 % | -37 % | -54 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1385 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.067** (t = 11.3); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 8.1). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -6.9 % al año, Sharpe 0.26, caída máxima 76.7 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -3.1 % | 0.14 | 0.89 | 57.2 % | 1.24 | +8 % | +27 % | -7 % | -31 % |
| solo compras k3 | 15.6 % | 0.55 | 1.00 | 73.1 % | 1.23 | +16 % | +239 % | +5 % | -58 % |
| largo corto k5 | -12.1 % | -0.24 | 0.65 | 46.9 % | 1.11 | -6 % | -4 % | +6 % | -36 % |
| solo compras k5 | 13.5 % | 0.52 | 0.95 | 69.7 % | 1.09 | +25 % | +205 % | +0 % | -58 % |
| lenta largo corto k5 | -11.3 % | -0.18 | 0.15 | 52.7 % | 0.44 | -7 % | +17 % | -14 % | -32 % |
| lenta solo compras k5 | 5.3 % | 0.40 | 0.57 | 69.0 % | 0.43 | +14 % | +178 % | -25 % | -49 % |
| lenta largo corto k5 un dia tarde | -32.1 % | -1.00 | -0.66 | 79.0 % | 0.44 | -24 % | -11 % | -42 % | -41 % |
| lenta solo compras k5 un dia tarde | -17.1 % | 0.02 | 0.19 | 81.5 % | 0.43 | -1 % | +112 % | -40 % | -61 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
