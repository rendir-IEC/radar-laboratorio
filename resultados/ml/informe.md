# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1379 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.1 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.0 % | -1.41 | -0.59 | 88.7 % | 1.07 | -19 % | -59 % | -28 % | -43 % |
| solo compras k3 | -9.8 % | 0.17 | 0.58 | 76.5 % | 1.06 | +7 % | +56 % | -15 % | -53 % |
| largo corto k5 | -33.9 % | -1.58 | -0.65 | 80.2 % | 0.88 | -17 % | -47 % | -25 % | -37 % |
| solo compras k5 | -9.8 % | 0.16 | 0.51 | 76.3 % | 0.87 | +32 % | +50 % | -32 % | -50 % |
| lenta largo corto k5 | -21.8 % | -0.94 | -0.83 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -2.7 % | 0.26 | 0.30 | 73.5 % | 0.10 | +19 % | +120 % | -34 % | -48 % |
| lenta largo corto k5 un dia tarde | -22.3 % | -0.98 | -0.86 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -37 % |
| lenta solo compras k5 un dia tarde | -0.6 % | 0.30 | 0.34 | 74.9 % | 0.10 | +24 % | +144 % | -37 % | -48 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1379 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.069** (t = 12.2); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.046 (t = 8.0). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -2.4 % al año, Sharpe 0.31, caída máxima 76.0 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -28.2 % | -0.61 | 0.18 | 74.8 % | 1.25 | -13 % | -30 % | -6 % | -51 % |
| solo compras k3 | 26.4 % | 0.68 | 1.16 | 56.4 % | 1.23 | +42 % | +136 % | -6 % | -23 % |
| largo corto k5 | -9.9 % | -0.17 | 0.74 | 43.2 % | 1.12 | -1 % | -15 % | +17 % | -31 % |
| solo compras k5 | 30.9 % | 0.74 | 1.17 | 54.3 % | 1.10 | +59 % | +141 % | -4 % | -25 % |
| lenta largo corto k5 | -19.5 % | -0.53 | -0.17 | 61.1 % | 0.45 | -4 % | -18 % | -11 % | -38 % |
| lenta solo compras k5 | 18.1 % | 0.58 | 0.75 | 56.1 % | 0.43 | +32 % | +161 % | -4 % | -43 % |
| lenta largo corto k5 un dia tarde | -36.3 % | -1.35 | -0.97 | 82.8 % | 0.45 | -18 % | -18 % | -50 % | -46 % |
| lenta solo compras k5 un dia tarde | -10.2 % | 0.13 | 0.31 | 75.3 % | 0.43 | +14 % | +88 % | -36 % | -51 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
