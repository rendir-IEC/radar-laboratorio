# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1384 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 10.6 % al año, Sharpe 0.49, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.8 % | -1.49 | -0.68 | 89.5 % | 1.07 | -19 % | -59 % | -28 % | -50 % |
| solo compras k3 | -12.3 % | 0.13 | 0.54 | 77.4 % | 1.06 | +7 % | +56 % | -15 % | -57 % |
| largo corto k5 | -34.9 % | -1.65 | -0.72 | 81.4 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -12.0 % | 0.12 | 0.47 | 76.9 % | 0.87 | +32 % | +50 % | -32 % | -54 % |
| lenta largo corto k5 | -23.1 % | -1.01 | -0.90 | 63.7 % | 0.11 | -28 % | -14 % | +7 % | -44 % |
| lenta solo compras k5 | -5.6 % | 0.21 | 0.25 | 74.7 % | 0.10 | +19 % | +120 % | -34 % | -54 % |
| lenta largo corto k5 un dia tarde | -23.7 % | -1.06 | -0.94 | 65.4 % | 0.11 | -30 % | -17 % | +5 % | -41 % |
| lenta solo compras k5 un dia tarde | -3.2 % | 0.25 | 0.29 | 75.6 % | 0.10 | +24 % | +144 % | -37 % | -53 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1384 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.064** (t = 11.0); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 8.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -6.1 % al año, Sharpe 0.26, caída máxima 75.9 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -9.9 % | -0.06 | 0.72 | 48.1 % | 1.23 | +3 % | -23 % | -5 % | -10 % |
| solo compras k3 | 2.2 % | 0.35 | 0.83 | 60.6 % | 1.19 | +9 % | +79 % | -33 % | -17 % |
| largo corto k5 | -10.2 % | -0.21 | 0.73 | 46.7 % | 1.11 | +2 % | -16 % | +19 % | -35 % |
| solo compras k5 | 15.4 % | 0.54 | 0.99 | 56.8 % | 1.08 | +41 % | +114 % | -11 % | -36 % |
| lenta largo corto k5 | -10.8 % | -0.22 | 0.14 | 48.3 % | 0.43 | +3 % | -5 % | +3 % | -36 % |
| lenta solo compras k5 | 7.6 % | 0.42 | 0.60 | 66.4 % | 0.42 | +42 % | +99 % | -6 % | -50 % |
| lenta largo corto k5 un dia tarde | -10.9 % | -0.22 | 0.14 | 50.8 % | 0.43 | -5 % | -17 % | -10 % | -8 % |
| lenta solo compras k5 un dia tarde | 7.0 % | 0.41 | 0.59 | 64.0 % | 0.42 | +38 % | +54 % | -2 % | -38 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
