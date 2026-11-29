# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1369 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 14.3 % al año, Sharpe 0.54, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.1 % | -1.46 | -0.64 | 88.9 % | 1.07 | -19 % | -59 % | -28 % | -46 % |
| solo compras k3 | -8.0 % | 0.20 | 0.61 | 72.1 % | 1.06 | +7 % | +56 % | -15 % | -49 % |
| largo corto k5 | -33.5 % | -1.56 | -0.63 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -34 % |
| solo compras k5 | -7.4 % | 0.19 | 0.55 | 71.6 % | 0.87 | +32 % | +50 % | -32 % | -44 % |
| lenta largo corto k5 | -21.2 % | -0.91 | -0.79 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -38 % |
| lenta solo compras k5 | -1.3 % | 0.28 | 0.33 | 68.6 % | 0.10 | +19 % | +120 % | -34 % | -45 % |
| lenta largo corto k5 un dia tarde | -21.6 % | -0.93 | -0.81 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -34 % |
| lenta solo compras k5 un dia tarde | 1.1 % | 0.32 | 0.36 | 70.0 % | 0.10 | +24 % | +144 % | -37 % | -45 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1369 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.068** (t = 11.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 1.6 % al año, Sharpe 0.37, caída máxima 73.8 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -23.2 % | -0.41 | 0.34 | 79.3 % | 1.25 | -28 % | -57 % | +37 % | -13 % |
| solo compras k3 | 16.8 % | 0.56 | 1.02 | 58.9 % | 1.22 | +24 % | +87 % | -17 % | -7 % |
| largo corto k5 | -16.7 % | -0.41 | 0.48 | 65.0 % | 1.11 | -23 % | -40 % | +14 % | -4 % |
| solo compras k5 | 23.2 % | 0.64 | 1.08 | 53.2 % | 1.09 | +29 % | +90 % | -15 % | +5 % |
| lenta largo corto k5 | 4.1 % | 0.28 | 0.64 | 61.9 % | 0.45 | -12 % | -30 % | +25 % | +50 % |
| lenta solo compras k5 | 26.3 % | 0.69 | 0.86 | 49.9 % | 0.43 | +38 % | +110 % | -25 % | +10 % |
| lenta largo corto k5 un dia tarde | -16.4 % | -0.42 | -0.06 | 66.1 % | 0.45 | -17 % | -33 % | -26 % | +24 % |
| lenta solo compras k5 un dia tarde | -6.4 % | 0.21 | 0.39 | 77.2 % | 0.43 | +22 % | +120 % | -61 % | -25 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
