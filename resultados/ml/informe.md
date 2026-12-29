# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1399 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.052** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.9 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.1 % | -1.51 | -0.69 | 89.9 % | 1.07 | -19 % | -59 % | -28 % | -52 % |
| solo compras k3 | -12.0 % | 0.13 | 0.55 | 77.2 % | 1.06 | +7 % | +56 % | -15 % | -57 % |
| largo corto k5 | -35.7 % | -1.70 | -0.77 | 82.6 % | 0.88 | -17 % | -47 % | -25 % | -44 % |
| solo compras k5 | -11.7 % | 0.12 | 0.47 | 77.2 % | 0.88 | +32 % | +50 % | -32 % | -54 % |
| lenta largo corto k5 | -22.2 % | -0.97 | -0.85 | 62.2 % | 0.11 | -28 % | -14 % | +7 % | -42 % |
| lenta solo compras k5 | -4.3 % | 0.23 | 0.27 | 73.6 % | 0.10 | +19 % | +120 % | -34 % | -52 % |
| lenta largo corto k5 un dia tarde | -23.2 % | -1.04 | -0.92 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -41 % |
| lenta solo compras k5 un dia tarde | -2.4 % | 0.27 | 0.31 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -52 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1399 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.064** (t = 11.0); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.044 (t = 7.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -0.2 % al año, Sharpe 0.35, caída máxima 74.8 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -11.4 % | -0.08 | 0.70 | 61.2 % | 1.27 | -21 % | -25 % | +58 % | -32 % |
| solo compras k3 | 51.0 % | 0.94 | 1.40 | 45.1 % | 1.23 | +50 % | +133 % | +51 % | -8 % |
| largo corto k5 | -12.9 % | -0.29 | 0.64 | 58.0 % | 1.12 | -20 % | -23 % | +22 % | -22 % |
| solo compras k5 | 16.4 % | 0.56 | 0.98 | 60.6 % | 1.07 | +35 % | +117 % | -0 % | -39 % |
| lenta largo corto k5 | -2.6 % | 0.07 | 0.44 | 52.9 % | 0.45 | -13 % | -10 % | +52 % | -24 % |
| lenta solo compras k5 | 28.1 % | 0.71 | 0.89 | 52.4 % | 0.43 | +37 % | +156 % | +9 % | -32 % |
| lenta largo corto k5 un dia tarde | -27.5 % | -0.85 | -0.49 | 73.3 % | 0.45 | -28 % | -37 % | -4 % | -32 % |
| lenta solo compras k5 un dia tarde | 11.5 % | 0.48 | 0.66 | 58.0 % | 0.43 | +36 % | +102 % | -22 % | -29 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
