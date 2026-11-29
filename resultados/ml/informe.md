# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1368 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 14.6 % al año, Sharpe 0.54, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.8 % | -1.45 | -0.63 | 88.8 % | 1.07 | -19 % | -59 % | -28 % | -45 % |
| solo compras k3 | -7.7 % | 0.20 | 0.62 | 71.6 % | 1.06 | +7 % | +56 % | -15 % | -48 % |
| largo corto k5 | -33.3 % | -1.55 | -0.62 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -34 % |
| solo compras k5 | -7.4 % | 0.19 | 0.55 | 71.5 % | 0.87 | +32 % | +50 % | -32 % | -44 % |
| lenta largo corto k5 | -20.7 % | -0.88 | -0.77 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -36 % |
| lenta solo compras k5 | 0.1 % | 0.31 | 0.35 | 67.1 % | 0.10 | +19 % | +120 % | -34 % | -42 % |
| lenta largo corto k5 un dia tarde | -21.1 % | -0.91 | -0.79 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -33 % |
| lenta solo compras k5 un dia tarde | 2.3 % | 0.34 | 0.39 | 70.0 % | 0.10 | +24 % | +144 % | -37 % | -42 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1368 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.067** (t = 11.4); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.051 (t = 8.7). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -5.0 % al año, Sharpe 0.28, caída máxima 76.8 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -24.7 % | -0.45 | 0.29 | 79.9 % | 1.24 | -26 % | -61 % | +28 % | -7 % |
| solo compras k3 | 20.4 % | 0.61 | 1.04 | 45.7 % | 1.19 | +4 % | +154 % | +12 % | -33 % |
| largo corto k5 | -15.5 % | -0.38 | 0.52 | 64.3 % | 1.11 | -16 % | -39 % | +20 % | -13 % |
| solo compras k5 | 16.5 % | 0.56 | 0.98 | 47.0 % | 1.08 | +34 % | +118 % | -15 % | -29 % |
| lenta largo corto k5 | 1.4 % | 0.20 | 0.56 | 63.8 % | 0.43 | -27 % | -32 % | +61 % | +34 % |
| lenta solo compras k5 | 9.0 % | 0.45 | 0.62 | 54.7 % | 0.42 | +10 % | +106 % | -19 % | -24 % |
| lenta largo corto k5 un dia tarde | -12.6 % | -0.28 | 0.08 | 60.3 % | 0.43 | -28 % | -34 % | +17 % | +8 % |
| lenta solo compras k5 un dia tarde | -5.8 % | 0.20 | 0.38 | 68.6 % | 0.42 | +16 % | +63 % | -20 % | -47 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
