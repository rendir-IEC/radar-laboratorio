# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1397 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.6 % al año, Sharpe 0.52, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.1 % | -1.46 | -0.64 | 89.5 % | 1.07 | -19 % | -59 % | -28 % | -48 % |
| solo compras k3 | -9.9 % | 0.17 | 0.58 | 78.0 % | 1.06 | +7 % | +56 % | -15 % | -53 % |
| largo corto k5 | -34.5 % | -1.62 | -0.69 | 81.7 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -8.8 % | 0.17 | 0.53 | 77.5 % | 0.88 | +32 % | +50 % | -32 % | -48 % |
| lenta largo corto k5 | -21.7 % | -0.94 | -0.82 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -3.2 % | 0.25 | 0.29 | 73.5 % | 0.10 | +19 % | +120 % | -34 % | -49 % |
| lenta largo corto k5 un dia tarde | -23.2 % | -1.03 | -0.92 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -41 % |
| lenta solo compras k5 un dia tarde | -1.7 % | 0.28 | 0.32 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -50 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1397 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.065** (t = 11.0); positivo el 60 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 8.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -1.5 % al año, Sharpe 0.33, caída máxima 76.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -31.8 % | -0.69 | 0.06 | 83.1 % | 1.24 | -14 % | -36 % | -24 % | -45 % |
| solo compras k3 | -2.7 % | 0.28 | 0.76 | 62.8 % | 1.21 | -9 % | +90 % | -28 % | -27 % |
| largo corto k5 | -20.7 % | -0.55 | 0.33 | 65.1 % | 1.11 | -22 % | -16 % | +14 % | -45 % |
| solo compras k5 | 16.1 % | 0.55 | 1.00 | 65.9 % | 1.09 | +16 % | +202 % | -10 % | -44 % |
| lenta largo corto k5 | -15.5 % | -0.36 | -0.02 | 63.4 % | 0.43 | -4 % | +8 % | -4 % | -48 % |
| lenta solo compras k5 | 22.1 % | 0.63 | 0.81 | 63.6 % | 0.42 | +87 % | +123 % | -8 % | -44 % |
| lenta largo corto k5 un dia tarde | -28.5 % | -0.88 | -0.54 | 79.0 % | 0.43 | -18 % | -15 % | -23 % | -48 % |
| lenta solo compras k5 un dia tarde | 5.5 % | 0.39 | 0.57 | 73.0 % | 0.42 | +71 % | +94 % | -35 % | -43 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
