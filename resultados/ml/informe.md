# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1368 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.055** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 14.4 % al año, Sharpe 0.54, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.3 % | -1.42 | -0.60 | 88.8 % | 1.07 | -19 % | -59 % | -28 % | -43 % |
| solo compras k3 | -6.7 % | 0.22 | 0.64 | 70.8 % | 1.06 | +7 % | +56 % | -15 % | -46 % |
| largo corto k5 | -33.4 % | -1.56 | -0.63 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -34 % |
| solo compras k5 | -7.3 % | 0.20 | 0.55 | 71.4 % | 0.87 | +32 % | +50 % | -32 % | -44 % |
| lenta largo corto k5 | -20.9 % | -0.89 | -0.77 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -36 % |
| lenta solo compras k5 | 0.1 % | 0.30 | 0.35 | 67.0 % | 0.10 | +19 % | +120 % | -34 % | -42 % |
| lenta largo corto k5 un dia tarde | -21.6 % | -0.94 | -0.82 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -34 % |
| lenta solo compras k5 un dia tarde | 1.5 % | 0.33 | 0.37 | 70.0 % | 0.10 | +24 % | +144 % | -37 % | -44 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1368 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.073** (t = 12.4); positivo el 63 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.051 (t = 8.8). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -6.9 % al año, Sharpe 0.25, caída máxima 76.0 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 14.8 % | 0.55 | 1.35 | 56.5 % | 1.22 | -3 % | -13 % | +52 % | +31 % |
| solo compras k3 | 32.3 % | 0.75 | 1.21 | 42.8 % | 1.20 | +27 % | +67 % | +20 % | +12 % |
| largo corto k5 | 14.9 % | 0.61 | 1.54 | 44.5 % | 1.10 | +4 % | +4 % | +4 % | +49 % |
| solo compras k5 | 33.2 % | 0.77 | 1.19 | 44.3 % | 1.07 | +45 % | +130 % | -20 % | +9 % |
| lenta largo corto k5 | 22.7 % | 0.82 | 1.17 | 35.8 % | 0.43 | +16 % | +47 % | +7 % | +19 % |
| lenta solo compras k5 | 36.9 % | 0.81 | 0.98 | 49.4 % | 0.42 | +72 % | +148 % | -4 % | -21 % |
| lenta largo corto k5 un dia tarde | -8.8 % | -0.14 | 0.21 | 57.4 % | 0.43 | +2 % | +8 % | -33 % | -4 % |
| lenta solo compras k5 un dia tarde | 5.1 % | 0.39 | 0.56 | 72.8 % | 0.41 | +84 % | +110 % | -45 % | -43 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
