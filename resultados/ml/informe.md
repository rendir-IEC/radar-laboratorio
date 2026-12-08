# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1377 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 10.8 % al año, Sharpe 0.49, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.7 % | -1.48 | -0.67 | 89.5 % | 1.07 | -19 % | -59 % | -28 % | -49 % |
| solo compras k3 | -13.3 % | 0.11 | 0.53 | 78.8 % | 1.06 | +7 % | +56 % | -15 % | -59 % |
| largo corto k5 | -34.6 % | -1.62 | -0.69 | 81.3 % | 0.88 | -17 % | -47 % | -25 % | -39 % |
| solo compras k5 | -11.7 % | 0.12 | 0.47 | 77.2 % | 0.87 | +32 % | +50 % | -32 % | -54 % |
| lenta largo corto k5 | -21.6 % | -0.94 | -0.82 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -39 % |
| lenta solo compras k5 | -3.4 % | 0.25 | 0.29 | 73.1 % | 0.10 | +19 % | +120 % | -34 % | -50 % |
| lenta largo corto k5 un dia tarde | -22.2 % | -0.98 | -0.86 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -37 % |
| lenta solo compras k5 un dia tarde | -0.8 % | 0.29 | 0.34 | 74.1 % | 0.10 | +24 % | +144 % | -37 % | -49 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1377 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.069** (t = 12.3); positivo el 63 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -5.1 % al año, Sharpe 0.27, caída máxima 76.0 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -21.7 % | -0.38 | 0.36 | 66.9 % | 1.21 | -10 % | -34 % | -4 % | -30 % |
| solo compras k3 | 13.5 % | 0.52 | 0.96 | 60.1 % | 1.17 | +30 % | +109 % | +8 % | -45 % |
| largo corto k5 | -10.5 % | -0.21 | 0.70 | 54.8 % | 1.08 | -3 % | -36 % | +17 % | -10 % |
| solo compras k5 | 7.9 % | 0.43 | 0.86 | 58.9 % | 1.04 | +38 % | +76 % | +3 % | -47 % |
| lenta largo corto k5 | -14.6 % | -0.35 | -0.01 | 54.1 % | 0.41 | -3 % | -29 % | +12 % | -28 % |
| lenta solo compras k5 | 14.2 % | 0.52 | 0.69 | 52.1 % | 0.39 | +35 % | +54 % | +26 % | -37 % |
| lenta largo corto k5 un dia tarde | -30.9 % | -1.08 | -0.73 | 77.9 % | 0.41 | -15 % | -48 % | -14 % | -36 % |
| lenta solo compras k5 un dia tarde | 2.4 % | 0.34 | 0.50 | 55.1 % | 0.39 | +30 % | +56 % | -3 % | -45 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
