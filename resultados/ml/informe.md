# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1372 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.055** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 14.7 % al año, Sharpe 0.54, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.7 % | -1.44 | -0.62 | 88.8 % | 1.07 | -19 % | -59 % | -28 % | -45 % |
| solo compras k3 | -8.7 % | 0.19 | 0.60 | 72.8 % | 1.06 | +7 % | +56 % | -15 % | -50 % |
| largo corto k5 | -33.3 % | -1.55 | -0.62 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -34 % |
| solo compras k5 | -8.0 % | 0.18 | 0.54 | 72.1 % | 0.87 | +32 % | +50 % | -32 % | -46 % |
| lenta largo corto k5 | -22.0 % | -0.96 | -0.84 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -0.9 % | 0.29 | 0.33 | 68.4 % | 0.10 | +19 % | +120 % | -34 % | -44 % |
| lenta largo corto k5 un dia tarde | -22.3 % | -0.98 | -0.86 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -37 % |
| lenta solo compras k5 un dia tarde | 2.2 % | 0.34 | 0.38 | 70.0 % | 0.10 | +24 % | +144 % | -37 % | -43 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1372 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.068** (t = 11.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.051 (t = 8.8). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -1.2 % al año, Sharpe 0.33, caída máxima 73.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -15.3 % | -0.18 | 0.57 | 60.8 % | 1.23 | -2 % | -29 % | -21 % | -2 % |
| solo compras k3 | 27.5 % | 0.69 | 1.15 | 48.4 % | 1.19 | +31 % | +127 % | +15 % | -27 % |
| largo corto k5 | -8.8 % | -0.12 | 0.74 | 43.8 % | 1.10 | +11 % | -17 % | +5 % | -27 % |
| solo compras k5 | 26.2 % | 0.68 | 1.10 | 55.8 % | 1.06 | +22 % | +198 % | +9 % | -39 % |
| lenta largo corto k5 | -6.0 % | -0.03 | 0.31 | 51.4 % | 0.43 | -1 % | -32 % | +30 % | -9 % |
| lenta solo compras k5 | 19.2 % | 0.59 | 0.77 | 50.6 % | 0.42 | +52 % | +46 % | +10 % | -21 % |
| lenta largo corto k5 un dia tarde | -23.3 % | -0.72 | -0.35 | 66.7 % | 0.43 | -13 % | -38 % | -12 % | -22 % |
| lenta solo compras k5 un dia tarde | -4.3 % | 0.22 | 0.40 | 61.5 % | 0.42 | +43 % | +19 % | -10 % | -45 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
