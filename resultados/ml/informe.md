# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1400 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.052** (t = 6.8); positivo el 57 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 13.3 % al año, Sharpe 0.52, caída máxima 65.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.8 % | -1.49 | -0.67 | 89.7 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -9.5 % | 0.18 | 0.59 | 77.6 % | 1.06 | +7 % | +56 % | -15 % | -52 % |
| largo corto k5 | -35.6 % | -1.69 | -0.76 | 82.5 % | 0.88 | -17 % | -47 % | -25 % | -44 % |
| solo compras k5 | -10.2 % | 0.15 | 0.50 | 77.7 % | 0.87 | +32 % | +50 % | -32 % | -51 % |
| lenta largo corto k5 | -22.7 % | -1.00 | -0.88 | 63.0 % | 0.11 | -28 % | -14 % | +7 % | -43 % |
| lenta solo compras k5 | -3.5 % | 0.25 | 0.29 | 73.7 % | 0.10 | +19 % | +120 % | -34 % | -50 % |
| lenta largo corto k5 un dia tarde | -23.2 % | -1.03 | -0.91 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -41 % |
| lenta solo compras k5 un dia tarde | -1.3 % | 0.28 | 0.33 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -50 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1400 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.067** (t = 11.9); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -1.4 % al año, Sharpe 0.33, caída máxima 74.6 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -31.6 % | -0.71 | 0.07 | 81.3 % | 1.27 | -18 % | -25 % | -10 % | -58 % |
| solo compras k3 | 39.0 % | 0.83 | 1.31 | 48.7 % | 1.21 | -3 % | +246 % | +2 % | +4 % |
| largo corto k5 | -21.4 % | -0.57 | 0.32 | 68.2 % | 1.14 | +6 % | -10 % | -22 % | -47 % |
| solo compras k5 | 20.2 % | 0.60 | 1.04 | 61.0 % | 1.09 | +37 % | +209 % | -37 % | -24 % |
| lenta largo corto k5 | -18.8 % | -0.50 | -0.13 | 62.9 % | 0.46 | -10 % | +9 % | -10 % | -49 % |
| lenta solo compras k5 | 34.5 % | 0.79 | 0.97 | 52.7 % | 0.44 | +33 % | +241 % | -23 % | -10 % |
| lenta largo corto k5 un dia tarde | -28.3 % | -0.88 | -0.51 | 75.7 % | 0.46 | -18 % | -25 % | -18 % | -44 % |
| lenta solo compras k5 un dia tarde | 5.7 % | 0.39 | 0.58 | 65.5 % | 0.44 | +44 % | +93 % | -25 % | -40 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
