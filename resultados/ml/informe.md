# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1395 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 13.5 % al año, Sharpe 0.53, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.8 % | -1.50 | -0.68 | 89.7 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -9.3 % | 0.18 | 0.59 | 78.0 % | 1.06 | +7 % | +56 % | -15 % | -52 % |
| largo corto k5 | -35.1 % | -1.66 | -0.73 | 81.8 % | 0.88 | -17 % | -47 % | -25 % | -42 % |
| solo compras k5 | -9.6 % | 0.16 | 0.51 | 77.6 % | 0.87 | +32 % | +50 % | -32 % | -50 % |
| lenta largo corto k5 | -22.3 % | -0.97 | -0.85 | 62.1 % | 0.11 | -28 % | -14 % | +7 % | -42 % |
| lenta solo compras k5 | -2.3 % | 0.27 | 0.31 | 73.3 % | 0.10 | +19 % | +120 % | -34 % | -48 % |
| lenta largo corto k5 un dia tarde | -23.4 % | -1.04 | -0.92 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -41 % |
| lenta solo compras k5 un dia tarde | -1.0 % | 0.29 | 0.33 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -49 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1395 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.067** (t = 12.0); positivo el 63 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -3.7 % al año, Sharpe 0.30, caída máxima 78.8 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -4.3 % | 0.10 | 0.88 | 55.4 % | 1.26 | -15 % | +1 % | +37 % | -28 % |
| solo compras k3 | 19.9 % | 0.61 | 1.05 | 61.1 % | 1.23 | +8 % | +274 % | -33 % | -26 % |
| largo corto k5 | -10.6 % | -0.20 | 0.71 | 51.0 % | 1.12 | -21 % | +9 % | +40 % | -46 % |
| solo compras k5 | 14.6 % | 0.53 | 0.96 | 67.9 % | 1.09 | +26 % | +221 % | -29 % | -41 % |
| lenta largo corto k5 | 8.2 % | 0.41 | 0.77 | 41.4 % | 0.43 | -3 % | -1 % | +48 % | -5 % |
| lenta solo compras k5 | 21.6 % | 0.62 | 0.79 | 56.3 % | 0.41 | +38 % | +144 % | -8 % | -32 % |
| lenta largo corto k5 un dia tarde | -16.0 % | -0.43 | -0.06 | 59.4 % | 0.43 | -16 % | -38 % | +1 % | -2 % |
| lenta solo compras k5 un dia tarde | -3.8 % | 0.25 | 0.42 | 64.6 % | 0.41 | +23 % | +41 % | -26 % | -33 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
