# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1389 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 13.2 % al año, Sharpe 0.52, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.9 % | -1.45 | -0.63 | 88.9 % | 1.07 | -19 % | -59 % | -28 % | -47 % |
| solo compras k3 | -6.4 % | 0.23 | 0.64 | 74.4 % | 1.06 | +7 % | +56 % | -15 % | -45 % |
| largo corto k5 | -34.5 % | -1.62 | -0.69 | 81.0 % | 0.88 | -17 % | -47 % | -25 % | -39 % |
| solo compras k5 | -7.6 % | 0.19 | 0.55 | 75.2 % | 0.88 | +32 % | +50 % | -32 % | -45 % |
| lenta largo corto k5 | -22.6 % | -0.99 | -0.87 | 62.5 % | 0.11 | -28 % | -14 % | +7 % | -42 % |
| lenta solo compras k5 | -3.1 % | 0.25 | 0.30 | 74.1 % | 0.10 | +19 % | +120 % | -34 % | -49 % |
| lenta largo corto k5 un dia tarde | -23.6 % | -1.05 | -0.93 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -41 % |
| lenta solo compras k5 un dia tarde | -0.7 % | 0.29 | 0.34 | 75.4 % | 0.10 | +24 % | +144 % | -37 % | -48 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1389 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.061** (t = 10.4); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.045 (t = 7.7). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 2.5 % al año, Sharpe 0.39, caída máxima 74.0 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -27.1 % | -0.49 | 0.22 | 73.2 % | 1.23 | -3 % | -38 % | +1 % | -51 % |
| solo compras k3 | 49.9 % | 0.94 | 1.41 | 54.7 % | 1.20 | +42 % | +87 % | +57 % | +12 % |
| largo corto k5 | -19.6 % | -0.51 | 0.35 | 65.8 % | 1.10 | -10 % | -38 % | +10 % | -29 % |
| solo compras k5 | 23.9 % | 0.65 | 1.08 | 53.7 % | 1.06 | +18 % | +64 % | +29 % | -9 % |
| lenta largo corto k5 | -11.6 % | -0.23 | 0.10 | 54.3 % | 0.40 | -8 % | -26 % | +16 % | -22 % |
| lenta solo compras k5 | 30.0 % | 0.73 | 0.90 | 51.1 % | 0.39 | +43 % | +83 % | +16 % | -10 % |
| lenta largo corto k5 un dia tarde | -32.6 % | -1.07 | -0.75 | 80.2 % | 0.40 | -15 % | -42 % | -4 % | -54 % |
| lenta solo compras k5 un dia tarde | 4.8 % | 0.38 | 0.54 | 66.8 % | 0.39 | +57 % | +52 % | -12 % | -44 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
