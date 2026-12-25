# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1394 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 13.3 % al año, Sharpe 0.52, caída máxima 65.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.7 % | -1.49 | -0.67 | 89.7 % | 1.07 | -19 % | -59 % | -28 % | -50 % |
| solo compras k3 | -10.0 % | 0.17 | 0.58 | 77.7 % | 1.06 | +7 % | +56 % | -15 % | -53 % |
| largo corto k5 | -34.6 % | -1.62 | -0.69 | 81.8 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -9.4 % | 0.16 | 0.52 | 77.6 % | 0.87 | +32 % | +50 % | -32 % | -49 % |
| lenta largo corto k5 | -21.4 % | -0.93 | -0.81 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -39 % |
| lenta solo compras k5 | -1.5 % | 0.28 | 0.32 | 72.5 % | 0.10 | +19 % | +120 % | -34 % | -46 % |
| lenta largo corto k5 un dia tarde | -22.3 % | -0.98 | -0.86 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -38 % |
| lenta solo compras k5 un dia tarde | 0.1 % | 0.31 | 0.35 | 74.7 % | 0.10 | +24 % | +144 % | -37 % | -47 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1394 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.060** (t = 10.5); positivo el 60 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.044 (t = 7.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 2.0 % al año, Sharpe 0.39, caída máxima 75.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -34.1 % | -0.73 | -0.01 | 81.2 % | 1.23 | -44 % | -30 % | -17 % | -37 % |
| solo compras k3 | 16.5 % | 0.56 | 1.01 | 55.8 % | 1.19 | -33 % | +201 % | +28 % | -30 % |
| largo corto k5 | -27.4 % | -0.84 | 0.04 | 71.0 % | 1.10 | -36 % | -26 % | +14 % | -46 % |
| solo compras k5 | 8.0 % | 0.44 | 0.86 | 58.4 % | 1.06 | -17 % | +172 % | +3 % | -42 % |
| lenta largo corto k5 | -22.6 % | -0.68 | -0.32 | 65.1 % | 0.43 | -27 % | -35 % | +23 % | -35 % |
| lenta solo compras k5 | -2.5 % | 0.26 | 0.43 | 59.4 % | 0.41 | +6 % | +40 % | +8 % | -44 % |
| lenta largo corto k5 un dia tarde | -30.0 % | -1.00 | -0.64 | 78.7 % | 0.43 | -18 % | -22 % | -28 % | -44 % |
| lenta solo compras k5 un dia tarde | -8.6 % | 0.16 | 0.33 | 73.9 % | 0.41 | +17 % | +60 % | -41 % | -36 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
