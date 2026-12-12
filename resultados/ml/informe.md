# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1381 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 10.6 % al año, Sharpe 0.49, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.8 % | -1.54 | -0.72 | 90.2 % | 1.07 | -19 % | -59 % | -28 % | -53 % |
| solo compras k3 | -12.2 % | 0.13 | 0.54 | 76.7 % | 1.06 | +7 % | +56 % | -15 % | -57 % |
| largo corto k5 | -33.9 % | -1.58 | -0.65 | 80.2 % | 0.88 | -17 % | -47 % | -25 % | -37 % |
| solo compras k5 | -10.2 % | 0.15 | 0.50 | 75.5 % | 0.87 | +32 % | +50 % | -32 % | -50 % |
| lenta largo corto k5 | -21.9 % | -0.95 | -0.83 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -5.5 % | 0.21 | 0.26 | 74.0 % | 0.10 | +19 % | +120 % | -34 % | -54 % |
| lenta largo corto k5 un dia tarde | -22.7 % | -1.00 | -0.88 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -38 % |
| lenta solo compras k5 un dia tarde | -3.3 % | 0.25 | 0.29 | 75.6 % | 0.10 | +24 % | +144 % | -37 % | -53 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1381 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.072** (t = 12.5); positivo el 63 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 8.1). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -6.5 % al año, Sharpe 0.26, caída máxima 77.8 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -15.0 % | -0.18 | 0.57 | 61.3 % | 1.22 | -28 % | -7 % | -6 % | -14 % |
| solo compras k3 | 14.2 % | 0.53 | 1.00 | 59.8 % | 1.21 | +22 % | +111 % | -0 % | -36 % |
| largo corto k5 | -16.2 % | -0.39 | 0.49 | 56.5 % | 1.10 | -23 % | -10 % | -16 % | -12 % |
| solo compras k5 | 6.6 % | 0.41 | 0.86 | 58.9 % | 1.09 | +11 % | +128 % | -24 % | -34 % |
| lenta largo corto k5 | -11.0 % | -0.22 | 0.12 | 55.9 % | 0.41 | -31 % | -18 % | +8 % | +4 % |
| lenta solo compras k5 | 11.7 % | 0.48 | 0.66 | 49.2 % | 0.40 | +8 % | +94 % | +7 % | -32 % |
| lenta largo corto k5 un dia tarde | -22.9 % | -0.74 | -0.38 | 70.7 % | 0.41 | -41 % | -24 % | -23 % | +9 % |
| lenta solo compras k5 un dia tarde | 1.1 % | 0.32 | 0.49 | 61.1 % | 0.40 | -9 % | +92 % | -11 % | -32 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
