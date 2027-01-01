# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1401 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.052** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.7 % al año, Sharpe 0.52, caída máxima 65.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.9 % | -1.50 | -0.68 | 89.8 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -9.5 % | 0.18 | 0.59 | 77.2 % | 1.06 | +7 % | +56 % | -15 % | -52 % |
| largo corto k5 | -35.3 % | -1.67 | -0.74 | 82.4 % | 0.88 | -17 % | -47 % | -25 % | -43 % |
| solo compras k5 | -11.1 % | 0.13 | 0.48 | 77.7 % | 0.87 | +32 % | +50 % | -32 % | -53 % |
| lenta largo corto k5 | -23.0 % | -1.02 | -0.90 | 63.7 % | 0.11 | -28 % | -14 % | +7 % | -44 % |
| lenta solo compras k5 | -3.2 % | 0.25 | 0.29 | 73.8 % | 0.10 | +19 % | +120 % | -34 % | -49 % |
| lenta largo corto k5 un dia tarde | -23.9 % | -1.07 | -0.95 | 65.1 % | 0.11 | -30 % | -17 % | +5 % | -43 % |
| lenta solo compras k5 un dia tarde | -1.9 % | 0.28 | 0.32 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -51 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1401 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.069** (t = 11.9); positivo el 63 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 8.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -3.1 % al año, Sharpe 0.31, caída máxima 75.0 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -20.4 % | -0.32 | 0.41 | 70.3 % | 1.22 | -10 % | +43 % | -13 % | -63 % |
| solo compras k3 | 49.2 % | 0.92 | 1.37 | 63.5 % | 1.21 | +39 % | +474 % | +18 % | -50 % |
| largo corto k5 | -15.0 % | -0.33 | 0.53 | 64.2 % | 1.10 | -1 % | +36 % | -17 % | -52 % |
| solo compras k5 | 27.4 % | 0.69 | 1.11 | 60.6 % | 1.09 | +31 % | +295 % | -4 % | -49 % |
| lenta largo corto k5 | -15.3 % | -0.34 | -0.01 | 64.1 % | 0.43 | -8 % | +23 % | +5 % | -56 % |
| lenta solo compras k5 | 21.0 % | 0.61 | 0.78 | 56.2 % | 0.41 | +19 % | +172 % | +11 % | -42 % |
| lenta largo corto k5 un dia tarde | -31.9 % | -1.07 | -0.72 | 79.2 % | 0.43 | -17 % | -30 % | -23 % | -49 % |
| lenta solo compras k5 un dia tarde | -9.0 % | 0.16 | 0.33 | 66.9 % | 0.41 | +9 % | +52 % | -28 % | -42 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
