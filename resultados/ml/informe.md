# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1392 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.8 % al año, Sharpe 0.52, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.1 % | -1.45 | -0.63 | 89.7 % | 1.07 | -19 % | -59 % | -28 % | -48 % |
| solo compras k3 | -7.8 % | 0.21 | 0.62 | 77.6 % | 1.06 | +7 % | +56 % | -15 % | -48 % |
| largo corto k5 | -34.6 % | -1.62 | -0.69 | 81.8 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -9.1 % | 0.17 | 0.52 | 77.6 % | 0.87 | +32 % | +50 % | -32 % | -48 % |
| lenta largo corto k5 | -21.2 % | -0.92 | -0.80 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -38 % |
| lenta solo compras k5 | -2.0 % | 0.27 | 0.32 | 72.7 % | 0.10 | +19 % | +120 % | -34 % | -47 % |
| lenta largo corto k5 un dia tarde | -22.9 % | -1.01 | -0.89 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | -0.3 % | 0.30 | 0.34 | 74.6 % | 0.10 | +24 % | +144 % | -37 % | -48 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1392 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.066** (t = 11.4); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.044 (t = 7.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -2.7 % al año, Sharpe 0.32, caída máxima 75.1 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -3.3 % | 0.14 | 0.87 | 62.6 % | 1.23 | -2 % | -27 % | -14 % | +43 % |
| solo compras k3 | 31.0 % | 0.73 | 1.20 | 58.9 % | 1.20 | +18 % | +101 % | -2 % | +21 % |
| largo corto k5 | 3.8 % | 0.28 | 1.14 | 45.7 % | 1.09 | -3 % | -10 % | -7 % | +43 % |
| solo compras k5 | 32.6 % | 0.76 | 1.19 | 53.2 % | 1.07 | +9 % | +153 % | -4 % | +10 % |
| lenta largo corto k5 | -12.6 % | -0.25 | 0.08 | 56.0 % | 0.42 | -17 % | -20 % | -3 % | -7 % |
| lenta solo compras k5 | 24.1 % | 0.66 | 0.83 | 49.5 % | 0.41 | +24 % | +105 % | -3 % | -8 % |
| lenta largo corto k5 un dia tarde | -28.8 % | -0.92 | -0.58 | 75.3 % | 0.42 | -17 % | -31 % | -21 % | -39 % |
| lenta solo compras k5 un dia tarde | -4.2 % | 0.23 | 0.41 | 65.3 % | 0.41 | +19 % | +49 % | -17 % | -42 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
