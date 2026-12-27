# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1397 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 13.3 % al año, Sharpe 0.52, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.8 % | -1.49 | -0.68 | 89.9 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -11.2 % | 0.15 | 0.56 | 77.7 % | 1.06 | +7 % | +56 % | -15 % | -56 % |
| largo corto k5 | -34.9 % | -1.65 | -0.72 | 81.8 % | 0.88 | -17 % | -47 % | -25 % | -42 % |
| solo compras k5 | -10.2 % | 0.15 | 0.50 | 77.6 % | 0.87 | +32 % | +50 % | -32 % | -51 % |
| lenta largo corto k5 | -21.9 % | -0.95 | -0.83 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -2.6 % | 0.26 | 0.30 | 73.5 % | 0.10 | +19 % | +120 % | -34 % | -48 % |
| lenta largo corto k5 un dia tarde | -22.8 % | -1.01 | -0.89 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -0.9 % | 0.29 | 0.33 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -49 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1397 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.069** (t = 11.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.051 (t = 8.7). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -6.0 % al año, Sharpe 0.27, caída máxima 80.0 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -17.7 % | -0.24 | 0.49 | 71.6 % | 1.22 | -1 % | +25 % | +17 % | -67 % |
| solo compras k3 | 43.9 % | 0.86 | 1.29 | 65.6 % | 1.17 | +29 % | +417 % | +24 % | -51 % |
| largo corto k5 | -16.6 % | -0.41 | 0.47 | 53.7 % | 1.09 | -18 % | -20 % | +53 % | -50 % |
| solo compras k5 | 2.2 % | 0.35 | 0.77 | 71.2 % | 1.05 | +21 % | +138 % | -33 % | -44 % |
| lenta largo corto k5 | -18.4 % | -0.44 | -0.13 | 67.5 % | 0.41 | -13 % | +29 % | -4 % | -57 % |
| lenta solo compras k5 | 15.7 % | 0.54 | 0.71 | 67.8 % | 0.41 | +16 % | +228 % | -10 % | -49 % |
| lenta largo corto k5 un dia tarde | -34.6 % | -1.11 | -0.80 | 83.4 % | 0.41 | -21 % | -14 % | -47 % | -46 % |
| lenta solo compras k5 un dia tarde | -22.9 % | -0.15 | 0.03 | 83.3 % | 0.41 | +12 % | +58 % | -56 % | -53 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
