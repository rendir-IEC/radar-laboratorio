# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1382 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 10.5 % al año, Sharpe 0.49, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.4 % | -1.42 | -0.60 | 88.7 % | 1.07 | -19 % | -59 % | -28 % | -44 % |
| solo compras k3 | -9.8 % | 0.17 | 0.58 | 74.4 % | 1.06 | +7 % | +56 % | -15 % | -53 % |
| largo corto k5 | -34.2 % | -1.60 | -0.67 | 80.8 % | 0.88 | -17 % | -47 % | -25 % | -38 % |
| solo compras k5 | -10.9 % | 0.14 | 0.49 | 76.0 % | 0.87 | +32 % | +50 % | -32 % | -52 % |
| lenta largo corto k5 | -21.3 % | -0.92 | -0.80 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -38 % |
| lenta solo compras k5 | -5.7 % | 0.21 | 0.25 | 74.4 % | 0.10 | +19 % | +120 % | -34 % | -54 % |
| lenta largo corto k5 un dia tarde | -22.5 % | -0.99 | -0.87 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -38 % |
| lenta solo compras k5 un dia tarde | -3.3 % | 0.25 | 0.29 | 75.5 % | 0.10 | +24 % | +144 % | -37 % | -53 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1382 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.066** (t = 11.3); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.051 (t = 8.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -6.6 % al año, Sharpe 0.26, caída máxima 77.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -9.1 % | -0.03 | 0.73 | 63.4 % | 1.22 | -8 % | -29 % | +18 % | -9 % |
| solo compras k3 | 32.8 % | 0.75 | 1.20 | 58.0 % | 1.18 | +49 % | +61 % | -13 % | +39 % |
| largo corto k5 | -26.4 % | -0.73 | 0.09 | 71.2 % | 1.08 | -14 % | -30 % | -30 % | -26 % |
| solo compras k5 | 14.5 % | 0.53 | 0.95 | 55.3 % | 1.05 | +42 % | +89 % | -26 % | -16 % |
| lenta largo corto k5 | -25.7 % | -0.77 | -0.44 | 73.0 % | 0.41 | -31 % | -49 % | -6 % | -3 % |
| lenta solo compras k5 | 9.7 % | 0.46 | 0.62 | 53.3 % | 0.40 | +27 % | +71 % | -24 % | -15 % |
| lenta largo corto k5 un dia tarde | -32.5 % | -1.08 | -0.74 | 80.8 % | 0.41 | -37 % | -41 % | -12 % | -32 % |
| lenta solo compras k5 un dia tarde | -1.0 % | 0.29 | 0.46 | 65.1 % | 0.40 | +6 % | +86 % | -4 % | -49 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
