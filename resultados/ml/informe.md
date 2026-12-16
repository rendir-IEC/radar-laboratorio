# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1386 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 9.6 % al año, Sharpe 0.47, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.4 % | -1.47 | -0.66 | 89.2 % | 1.07 | -19 % | -59 % | -28 % | -48 % |
| solo compras k3 | -10.9 % | 0.15 | 0.57 | 75.3 % | 1.06 | +7 % | +56 % | -15 % | -55 % |
| largo corto k5 | -33.7 % | -1.57 | -0.64 | 80.2 % | 0.88 | -17 % | -47 % | -25 % | -36 % |
| solo compras k5 | -12.0 % | 0.12 | 0.47 | 76.6 % | 0.88 | +32 % | +50 % | -32 % | -54 % |
| lenta largo corto k5 | -21.0 % | -0.90 | -0.78 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -38 % |
| lenta solo compras k5 | -5.6 % | 0.21 | 0.26 | 74.1 % | 0.10 | +19 % | +120 % | -34 % | -54 % |
| lenta largo corto k5 un dia tarde | -22.2 % | -0.97 | -0.85 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -37 % |
| lenta solo compras k5 un dia tarde | -3.0 % | 0.26 | 0.30 | 75.0 % | 0.10 | +24 % | +144 % | -37 % | -53 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1386 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.070** (t = 12.3); positivo el 64 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -5.8 % al año, Sharpe 0.28, caída máxima 76.9 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -16.3 % | -0.19 | 0.53 | 62.8 % | 1.22 | +20 % | -20 % | -33 % | -21 % |
| solo compras k3 | 6.3 % | 0.42 | 0.88 | 67.2 % | 1.21 | +25 % | +131 % | -1 % | -56 % |
| largo corto k5 | -5.9 % | -0.00 | 0.82 | 52.5 % | 1.11 | +11 % | -7 % | +33 % | -42 % |
| solo compras k5 | 15.4 % | 0.54 | 0.97 | 58.8 % | 1.09 | +42 % | +108 % | +10 % | -47 % |
| lenta largo corto k5 | -17.3 % | -0.39 | -0.06 | 58.0 % | 0.44 | -15 % | -9 % | +3 % | -39 % |
| lenta solo compras k5 | -4.1 % | 0.23 | 0.41 | 63.9 % | 0.42 | +17 % | +55 % | -10 % | -48 % |
| lenta largo corto k5 un dia tarde | -32.5 % | -1.03 | -0.69 | 81.8 % | 0.44 | -15 % | -27 % | -25 % | -52 % |
| lenta solo compras k5 un dia tarde | -17.5 % | -0.02 | 0.16 | 79.0 % | 0.42 | +26 % | +51 % | -16 % | -70 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
