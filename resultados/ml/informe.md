# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1401 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.052** (t = 6.9); positivo el 57 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.046 (t = 6.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.7 % al año, Sharpe 0.52, caída máxima 65.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -44.0 % | -1.56 | -0.74 | 90.5 % | 1.07 | -19 % | -59 % | -28 % | -55 % |
| solo compras k3 | -10.8 % | 0.15 | 0.57 | 77.4 % | 1.06 | +7 % | +56 % | -15 % | -55 % |
| largo corto k5 | -35.3 % | -1.68 | -0.74 | 82.2 % | 0.88 | -17 % | -47 % | -25 % | -43 % |
| solo compras k5 | -10.9 % | 0.14 | 0.49 | 77.5 % | 0.87 | +32 % | +50 % | -32 % | -52 % |
| lenta largo corto k5 | -23.1 % | -1.02 | -0.90 | 63.8 % | 0.11 | -28 % | -14 % | +7 % | -44 % |
| lenta solo compras k5 | -3.9 % | 0.24 | 0.28 | 73.6 % | 0.10 | +19 % | +120 % | -34 % | -51 % |
| lenta largo corto k5 un dia tarde | -23.6 % | -1.05 | -0.93 | 64.6 % | 0.11 | -30 % | -17 % | +5 % | -42 % |
| lenta solo compras k5 un dia tarde | -1.8 % | 0.28 | 0.32 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -51 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1401 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.067** (t = 11.4); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 8.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -1.9 % al año, Sharpe 0.32, caída máxima 74.5 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -23.6 % | -0.47 | 0.31 | 71.0 % | 1.23 | -7 % | -15 % | -46 % | -16 % |
| solo compras k3 | 16.4 % | 0.56 | 1.04 | 52.6 % | 1.21 | +19 % | +87 % | +25 % | -36 % |
| largo corto k5 | -10.8 % | -0.20 | 0.68 | 55.7 % | 1.10 | -22 % | +2 % | -22 % | +3 % |
| solo compras k5 | 5.9 % | 0.41 | 0.84 | 62.1 % | 1.08 | +20 % | +103 % | -23 % | -33 % |
| lenta largo corto k5 | -21.7 % | -0.61 | -0.27 | 63.4 % | 0.43 | -23 % | -27 % | +7 % | -35 % |
| lenta solo compras k5 | 8.4 % | 0.44 | 0.60 | 58.8 % | 0.40 | +22 % | +64 % | +14 % | -40 % |
| lenta largo corto k5 un dia tarde | -41.3 % | -1.49 | -1.15 | 87.3 % | 0.43 | -33 % | -41 % | -26 % | -56 % |
| lenta solo compras k5 un dia tarde | -21.1 % | -0.08 | 0.09 | 79.3 % | 0.40 | +1 % | +51 % | -24 % | -65 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
