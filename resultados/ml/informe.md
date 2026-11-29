# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1368 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 14.6 % al año, Sharpe 0.54, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.6 % | -1.43 | -0.61 | 88.8 % | 1.07 | -19 % | -59 % | -28 % | -44 % |
| solo compras k3 | -7.3 % | 0.21 | 0.62 | 71.1 % | 1.06 | +7 % | +56 % | -15 % | -47 % |
| largo corto k5 | -33.4 % | -1.56 | -0.63 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -34 % |
| solo compras k5 | -7.2 % | 0.20 | 0.55 | 71.2 % | 0.87 | +32 % | +50 % | -32 % | -44 % |
| lenta largo corto k5 | -20.6 % | -0.88 | -0.76 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -36 % |
| lenta solo compras k5 | 1.1 % | 0.32 | 0.36 | 67.0 % | 0.10 | +19 % | +120 % | -34 % | -40 % |
| lenta largo corto k5 un dia tarde | -20.9 % | -0.90 | -0.78 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -32 % |
| lenta solo compras k5 un dia tarde | 3.5 % | 0.36 | 0.40 | 70.0 % | 0.10 | +24 % | +144 % | -37 % | -40 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1368 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.070** (t = 11.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -5.4 % al año, Sharpe 0.28, caída máxima 76.6 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 2.9 % | 0.28 | 1.05 | 69.5 % | 1.25 | -10 % | -48 % | +4 % | +127 % |
| solo compras k3 | 14.4 % | 0.53 | 0.99 | 62.0 % | 1.20 | +22 % | +17 % | -18 % | +41 % |
| largo corto k5 | 0.6 % | 0.17 | 1.09 | 61.1 % | 1.10 | -11 % | -40 % | +19 % | +62 % |
| solo compras k5 | 3.4 % | 0.38 | 0.79 | 55.9 % | 1.06 | +19 % | +28 % | -26 % | +1 % |
| lenta largo corto k5 | 13.4 % | 0.55 | 0.89 | 58.2 % | 0.43 | +1 % | -16 % | +30 % | +46 % |
| lenta solo compras k5 | 34.2 % | 0.78 | 0.94 | 44.4 % | 0.39 | +40 % | +135 % | -7 % | -2 % |
| lenta largo corto k5 un dia tarde | -11.9 % | -0.24 | 0.10 | 62.9 % | 0.43 | -2 % | -26 % | -31 % | +24 % |
| lenta solo compras k5 un dia tarde | 1.3 % | 0.33 | 0.49 | 70.5 % | 0.39 | +39 % | +103 % | -37 % | -41 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
