# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1392 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.3 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.4 % | -1.47 | -0.65 | 89.7 % | 1.07 | -19 % | -59 % | -28 % | -49 % |
| solo compras k3 | -7.7 % | 0.21 | 0.62 | 77.3 % | 1.06 | +7 % | +56 % | -15 % | -48 % |
| largo corto k5 | -34.6 % | -1.62 | -0.69 | 81.6 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -8.9 % | 0.17 | 0.52 | 77.3 % | 0.87 | +32 % | +50 % | -32 % | -48 % |
| lenta largo corto k5 | -21.9 % | -0.95 | -0.83 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -3.1 % | 0.26 | 0.30 | 72.9 % | 0.10 | +19 % | +120 % | -34 % | -49 % |
| lenta largo corto k5 un dia tarde | -23.1 % | -1.03 | -0.91 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -1.5 % | 0.28 | 0.32 | 75.0 % | 0.10 | +24 % | +144 % | -37 % | -50 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1392 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.065** (t = 11.3); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 8.1). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 0.9 % al año, Sharpe 0.36, caída máxima 75.1 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -14.7 % | -0.15 | 0.59 | 67.0 % | 1.24 | -1 % | -28 % | -9 % | -16 % |
| solo compras k3 | 14.4 % | 0.53 | 1.00 | 58.0 % | 1.21 | +35 % | +113 % | -22 % | -25 % |
| largo corto k5 | -19.7 % | -0.51 | 0.35 | 65.2 % | 1.09 | -2 % | -32 % | -11 % | -28 % |
| solo compras k5 | 7.7 % | 0.43 | 0.87 | 65.7 % | 1.07 | +32 % | +104 % | -32 % | -27 % |
| lenta largo corto k5 | -7.8 % | -0.07 | 0.25 | 47.8 % | 0.42 | -24 % | +15 % | +11 % | -24 % |
| lenta solo compras k5 | 35.4 % | 0.80 | 0.97 | 53.6 % | 0.41 | +28 % | +213 % | -4 % | -18 % |
| lenta largo corto k5 un dia tarde | -19.1 % | -0.49 | -0.16 | 58.3 % | 0.42 | -36 % | -3 % | +2 % | -30 % |
| lenta solo compras k5 un dia tarde | 12.8 % | 0.51 | 0.67 | 65.1 % | 0.41 | +11 % | +168 % | -1 % | -46 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
