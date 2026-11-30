# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1369 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 14.7 % al año, Sharpe 0.54, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.4 % | -1.42 | -0.60 | 88.8 % | 1.07 | -19 % | -59 % | -28 % | -44 % |
| solo compras k3 | -7.7 % | 0.21 | 0.62 | 71.6 % | 1.06 | +7 % | +56 % | -15 % | -48 % |
| largo corto k5 | -33.5 % | -1.57 | -0.64 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -35 % |
| solo compras k5 | -7.5 % | 0.19 | 0.55 | 71.8 % | 0.87 | +32 % | +50 % | -32 % | -45 % |
| lenta largo corto k5 | -21.2 % | -0.91 | -0.79 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -38 % |
| lenta solo compras k5 | -1.1 % | 0.29 | 0.33 | 68.7 % | 0.10 | +19 % | +120 % | -34 % | -45 % |
| lenta largo corto k5 un dia tarde | -21.5 % | -0.93 | -0.81 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -34 % |
| lenta solo compras k5 un dia tarde | 1.8 % | 0.33 | 0.38 | 70.0 % | 0.10 | +24 % | +144 % | -37 % | -43 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1369 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.068** (t = 11.4); positivo el 63 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 7.9). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 0.8 % al año, Sharpe 0.36, caída máxima 73.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 8.7 % | 0.41 | 1.22 | 55.9 % | 1.25 | -4 % | -14 % | +13 % | +46 % |
| solo compras k3 | 36.2 % | 0.80 | 1.25 | 54.5 % | 1.21 | +54 % | +85 % | +2 % | +9 % |
| largo corto k5 | 15.2 % | 0.62 | 1.55 | 32.0 % | 1.10 | +2 % | -6 % | +29 % | +37 % |
| solo compras k5 | 26.6 % | 0.69 | 1.12 | 52.9 % | 1.07 | +33 % | +104 % | -6 % | -4 % |
| lenta largo corto k5 | 13.9 % | 0.58 | 0.93 | 35.7 % | 0.42 | -4 % | +17 % | +20 % | +21 % |
| lenta solo compras k5 | 33.9 % | 0.78 | 0.94 | 50.7 % | 0.40 | +70 % | +106 % | +5 % | -19 % |
| lenta largo corto k5 un dia tarde | -13.5 % | -0.32 | 0.03 | 49.8 % | 0.42 | -13 % | +10 % | -22 % | -22 % |
| lenta solo compras k5 un dia tarde | 11.0 % | 0.48 | 0.64 | 63.0 % | 0.40 | +70 % | +96 % | -29 % | -38 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
