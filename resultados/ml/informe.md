# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1398 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.052** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.5 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.1 % | -1.51 | -0.69 | 89.9 % | 1.07 | -19 % | -59 % | -28 % | -52 % |
| solo compras k3 | -12.1 % | 0.13 | 0.55 | 77.9 % | 1.06 | +7 % | +56 % | -15 % | -57 % |
| largo corto k5 | -35.4 % | -1.68 | -0.75 | 82.2 % | 0.88 | -17 % | -47 % | -25 % | -43 % |
| solo compras k5 | -11.4 % | 0.13 | 0.48 | 77.7 % | 0.87 | +32 % | +50 % | -32 % | -53 % |
| lenta largo corto k5 | -21.9 % | -0.96 | -0.84 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -2.8 % | 0.26 | 0.30 | 73.3 % | 0.10 | +19 % | +120 % | -34 % | -48 % |
| lenta largo corto k5 un dia tarde | -22.9 % | -1.02 | -0.90 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -1.1 % | 0.29 | 0.33 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -49 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1398 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.064** (t = 10.7); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.046 (t = 7.8). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -3.9 % al año, Sharpe 0.30, caída máxima 77.0 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -24.3 % | -0.44 | 0.31 | 71.1 % | 1.24 | -25 % | -25 % | +14 % | -46 % |
| solo compras k3 | 9.0 % | 0.45 | 0.92 | 62.9 % | 1.20 | -3 % | +152 % | -7 % | -39 % |
| largo corto k5 | -10.5 % | -0.17 | 0.69 | 52.5 % | 1.10 | -10 % | -14 % | +26 % | -33 % |
| solo compras k5 | 5.7 % | 0.40 | 0.83 | 61.3 % | 1.06 | +11 % | +93 % | -8 % | -37 % |
| lenta largo corto k5 | -8.5 % | -0.11 | 0.22 | 49.5 % | 0.42 | -18 % | -0 % | +50 % | -42 % |
| lenta solo compras k5 | 26.0 % | 0.69 | 0.86 | 54.7 % | 0.41 | +51 % | +108 % | +10 % | -30 % |
| lenta largo corto k5 un dia tarde | -33.0 % | -1.01 | -0.69 | 81.4 % | 0.42 | -24 % | -26 % | -10 % | -57 % |
| lenta solo compras k5 un dia tarde | -12.9 % | 0.07 | 0.24 | 79.3 % | 0.41 | +39 % | +69 % | -32 % | -63 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
