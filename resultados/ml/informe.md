# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1398 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.052** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.5 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.0 % | -1.50 | -0.69 | 89.9 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -11.1 % | 0.15 | 0.56 | 78.0 % | 1.06 | +7 % | +56 % | -15 % | -55 % |
| largo corto k5 | -35.6 % | -1.69 | -0.76 | 82.5 % | 0.88 | -17 % | -47 % | -25 % | -44 % |
| solo compras k5 | -10.8 % | 0.14 | 0.49 | 77.6 % | 0.87 | +32 % | +50 % | -32 % | -52 % |
| lenta largo corto k5 | -22.2 % | -0.97 | -0.85 | 62.1 % | 0.11 | -28 % | -14 % | +7 % | -42 % |
| lenta solo compras k5 | -3.1 % | 0.25 | 0.30 | 73.6 % | 0.10 | +19 % | +120 % | -34 % | -49 % |
| lenta largo corto k5 un dia tarde | -22.8 % | -1.01 | -0.89 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | -1.0 % | 0.29 | 0.33 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -49 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1398 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.063** (t = 10.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.1). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -3.0 % al año, Sharpe 0.31, caída máxima 74.7 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -26.8 % | -0.51 | 0.21 | 73.7 % | 1.22 | -20 % | -39 % | +24 % | -50 % |
| solo compras k3 | -1.0 % | 0.32 | 0.77 | 76.7 % | 1.18 | +2 % | +59 % | +33 % | -55 % |
| largo corto k5 | -24.9 % | -0.70 | 0.14 | 68.5 % | 1.08 | -15 % | -36 % | -0 % | -38 % |
| solo compras k5 | -3.4 % | 0.26 | 0.69 | 69.8 % | 1.05 | +10 % | +58 % | +2 % | -51 % |
| lenta largo corto k5 | -23.1 % | -0.62 | -0.32 | 70.1 % | 0.40 | -9 % | -15 % | -4 % | -50 % |
| lenta solo compras k5 | -0.4 % | 0.30 | 0.45 | 69.2 % | 0.37 | +29 % | +71 % | -21 % | -44 % |
| lenta largo corto k5 un dia tarde | -31.3 % | -0.95 | -0.65 | 80.2 % | 0.40 | -19 % | -6 % | -28 % | -57 % |
| lenta solo compras k5 un dia tarde | 1.2 % | 0.32 | 0.48 | 73.1 % | 0.37 | +33 % | +114 % | -34 % | -44 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
