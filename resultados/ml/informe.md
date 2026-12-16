# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1385 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 9.4 % al año, Sharpe 0.47, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.1 % | -1.50 | -0.69 | 89.7 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -12.9 % | 0.12 | 0.53 | 77.5 % | 1.06 | +7 % | +56 % | -15 % | -58 % |
| largo corto k5 | -34.5 % | -1.62 | -0.69 | 81.2 % | 0.88 | -17 % | -47 % | -25 % | -39 % |
| solo compras k5 | -11.6 % | 0.12 | 0.48 | 76.3 % | 0.88 | +32 % | +50 % | -32 % | -53 % |
| lenta largo corto k5 | -21.1 % | -0.91 | -0.79 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -38 % |
| lenta solo compras k5 | -5.3 % | 0.22 | 0.26 | 73.2 % | 0.10 | +19 % | +120 % | -34 % | -53 % |
| lenta largo corto k5 un dia tarde | -22.2 % | -0.97 | -0.85 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -37 % |
| lenta solo compras k5 un dia tarde | -3.0 % | 0.26 | 0.30 | 74.4 % | 0.10 | +24 % | +144 % | -37 % | -53 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1385 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.067** (t = 12.0); positivo el 63 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -8.1 % al año, Sharpe 0.24, caída máxima 77.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 1.9 % | 0.26 | 1.00 | 59.3 % | 1.22 | +13 % | +15 % | -29 % | +17 % |
| solo compras k3 | 36.7 % | 0.80 | 1.26 | 60.8 % | 1.19 | +23 % | +212 % | -18 % | +3 % |
| largo corto k5 | -8.6 % | -0.13 | 0.77 | 52.9 % | 1.10 | -12 % | -7 % | -6 % | -8 % |
| solo compras k5 | 10.5 % | 0.47 | 0.91 | 65.2 % | 1.09 | +24 % | +137 % | -29 % | -30 % |
| lenta largo corto k5 | 16.3 % | 0.63 | 0.97 | 45.6 % | 0.44 | +5 % | +17 % | +13 % | +28 % |
| lenta solo compras k5 | 43.8 % | 0.89 | 1.07 | 49.7 % | 0.43 | +50 % | +227 % | -0 % | -19 % |
| lenta largo corto k5 un dia tarde | -23.5 % | -0.66 | -0.31 | 72.1 % | 0.44 | -3 % | -12 % | -37 % | -33 % |
| lenta solo compras k5 un dia tarde | -2.7 % | 0.27 | 0.44 | 79.4 % | 0.43 | +30 % | +178 % | -35 % | -62 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
