# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1402 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.052** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.0 % al año, Sharpe 0.51, caída máxima 65.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 | 2027 |
|---|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.2 % | -1.51 | -0.70 | 90.0 % | 1.07 | -19 % | -59 % | -28 % | -52 % | +0 % |
| solo compras k3 | -10.6 % | 0.16 | 0.57 | 76.7 % | 1.06 | +7 % | +56 % | -15 % | -54 % | +0 % |
| largo corto k5 | -35.5 % | -1.69 | -0.76 | 82.5 % | 0.88 | -17 % | -47 % | -25 % | -44 % | +0 % |
| solo compras k5 | -10.9 % | 0.14 | 0.49 | 77.5 % | 0.87 | +32 % | +50 % | -32 % | -52 % | +0 % |
| lenta largo corto k5 | -23.0 % | -1.02 | -0.90 | 63.6 % | 0.11 | -28 % | -14 % | +7 % | -44 % | +0 % |
| lenta solo compras k5 | -4.8 % | 0.23 | 0.27 | 73.6 % | 0.10 | +19 % | +120 % | -34 % | -52 % | +0 % |
| lenta largo corto k5 un dia tarde | -24.1 % | -1.08 | -0.96 | 65.5 % | 0.11 | -30 % | -17 % | +5 % | -43 % | +0 % |
| lenta solo compras k5 un dia tarde | -2.9 % | 0.26 | 0.30 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -53 % | +0 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1402 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.070** (t = 12.0); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.052 (t = 8.7). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -3.3 % al año, Sharpe 0.30, caída máxima 74.7 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 | 2027 |
|---|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -32.3 % | -0.68 | 0.05 | 83.6 % | 1.23 | -25 % | -26 % | -54 % | -12 % | +0 % |
| solo compras k3 | 33.9 % | 0.76 | 1.21 | 50.0 % | 1.21 | +38 % | +202 % | -12 % | -16 % | +0 % |
| largo corto k5 | -16.1 % | -0.36 | 0.49 | 59.2 % | 1.11 | -10 % | +6 % | -38 % | -14 % | +0 % |
| solo compras k5 | 13.8 % | 0.52 | 0.96 | 59.7 % | 1.09 | +22 % | +170 % | -24 % | -34 % | +0 % |
| lenta largo corto k5 | -18.1 % | -0.46 | -0.12 | 61.1 % | 0.42 | -4 % | -16 % | -28 % | -20 % | +0 % |
| lenta solo compras k5 | 17.0 % | 0.56 | 0.73 | 60.8 % | 0.41 | +56 % | +152 % | -30 % | -33 % | +0 % |
| lenta largo corto k5 un dia tarde | -36.7 % | -1.29 | -0.95 | 85.4 % | 0.42 | -8 % | -40 % | -46 % | -41 % | +0 % |
| lenta solo compras k5 un dia tarde | -16.9 % | -0.01 | 0.17 | 78.2 % | 0.41 | +26 % | +46 % | -38 % | -57 % | +0 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
