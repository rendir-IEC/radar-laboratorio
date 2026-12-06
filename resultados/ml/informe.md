# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1376 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.2 % al año, Sharpe 0.50, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.4 % | -1.47 | -0.65 | 89.1 % | 1.07 | -19 % | -59 % | -28 % | -48 % |
| solo compras k3 | -8.9 % | 0.19 | 0.60 | 73.8 % | 1.06 | +7 % | +56 % | -15 % | -51 % |
| largo corto k5 | -34.7 % | -1.63 | -0.70 | 81.0 % | 0.88 | -17 % | -47 % | -25 % | -39 % |
| solo compras k5 | -11.1 % | 0.13 | 0.48 | 76.5 % | 0.87 | +32 % | +50 % | -32 % | -52 % |
| lenta largo corto k5 | -23.7 % | -1.05 | -0.93 | 64.1 % | 0.11 | -28 % | -14 % | +7 % | -45 % |
| lenta solo compras k5 | -6.1 % | 0.20 | 0.25 | 75.4 % | 0.10 | +19 % | +120 % | -34 % | -55 % |
| lenta largo corto k5 un dia tarde | -24.0 % | -1.07 | -0.95 | 64.9 % | 0.11 | -30 % | -17 % | +5 % | -42 % |
| lenta solo compras k5 un dia tarde | -3.5 % | 0.25 | 0.29 | 76.7 % | 0.10 | +24 % | +144 % | -37 % | -54 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1376 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.067** (t = 11.6); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.051 (t = 8.8). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -5.7 % al año, Sharpe 0.27, caída máxima 77.7 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 4.2 % | 0.30 | 1.10 | 64.6 % | 1.24 | -7 % | +72 % | -6 % | -22 % |
| solo compras k3 | 45.7 % | 0.89 | 1.33 | 47.0 % | 1.19 | +22 % | +230 % | +38 % | -26 % |
| largo corto k5 | 3.8 % | 0.27 | 1.21 | 34.4 % | 1.11 | -10 % | +14 % | +4 % | +7 % |
| solo compras k5 | 24.8 % | 0.67 | 1.09 | 50.3 % | 1.07 | +29 % | +141 % | -4 % | -23 % |
| lenta largo corto k5 | -8.0 % | -0.11 | 0.26 | 52.1 % | 0.44 | -8 % | +14 % | +11 % | -38 % |
| lenta solo compras k5 | 29.2 % | 0.72 | 0.90 | 56.4 % | 0.41 | +45 % | +188 % | +14 % | -45 % |
| lenta largo corto k5 un dia tarde | -22.4 % | -0.65 | -0.29 | 68.1 % | 0.44 | -14 % | -29 % | +2 % | -38 % |
| lenta solo compras k5 un dia tarde | 4.5 % | 0.38 | 0.55 | 70.0 % | 0.41 | +41 % | +101 % | +4 % | -60 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
