# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1373 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 14.4 % al año, Sharpe 0.54, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.5 % | -1.47 | -0.66 | 89.1 % | 1.07 | -19 % | -59 % | -28 % | -48 % |
| solo compras k3 | -9.8 % | 0.17 | 0.58 | 73.9 % | 1.06 | +7 % | +56 % | -15 % | -52 % |
| largo corto k5 | -33.9 % | -1.58 | -0.65 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -36 % |
| solo compras k5 | -8.6 % | 0.17 | 0.53 | 72.8 % | 0.87 | +32 % | +50 % | -32 % | -47 % |
| lenta largo corto k5 | -22.1 % | -0.96 | -0.84 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -0.9 % | 0.29 | 0.33 | 68.1 % | 0.10 | +19 % | +120 % | -34 % | -44 % |
| lenta largo corto k5 un dia tarde | -23.1 % | -1.02 | -0.90 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | 0.7 % | 0.31 | 0.36 | 70.5 % | 0.10 | +24 % | +144 % | -37 % | -46 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1373 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.070** (t = 12.4); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 8.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -4.4 % al año, Sharpe 0.28, caída máxima 73.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -5.5 % | 0.07 | 0.84 | 67.7 % | 1.25 | +14 % | +48 % | -22 % | -39 % |
| solo compras k3 | 31.5 % | 0.74 | 1.19 | 53.3 % | 1.22 | +2 % | +179 % | -2 % | +0 % |
| largo corto k5 | 4.5 % | 0.30 | 1.21 | 37.5 % | 1.12 | +38 % | +8 % | -3 % | -19 % |
| solo compras k5 | 28.1 % | 0.70 | 1.13 | 47.9 % | 1.08 | +40 % | +132 % | -4 % | -19 % |
| lenta largo corto k5 | 7.0 % | 0.37 | 0.73 | 45.3 % | 0.44 | +11 % | +30 % | +9 % | -18 % |
| lenta solo compras k5 | 32.4 % | 0.76 | 0.94 | 45.1 % | 0.42 | +44 % | +126 % | +4 % | -15 % |
| lenta largo corto k5 un dia tarde | -23.1 % | -0.68 | -0.32 | 69.3 % | 0.44 | +7 % | -14 % | -23 % | -47 % |
| lenta solo compras k5 un dia tarde | 6.9 % | 0.41 | 0.59 | 65.4 % | 0.42 | +54 % | +100 % | -28 % | -42 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
