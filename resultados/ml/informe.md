# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1395 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 13.1 % al año, Sharpe 0.52, caída máxima 65.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.6 % | -1.48 | -0.66 | 89.7 % | 1.07 | -19 % | -59 % | -28 % | -50 % |
| solo compras k3 | -10.2 % | 0.17 | 0.58 | 77.9 % | 1.06 | +7 % | +56 % | -15 % | -54 % |
| largo corto k5 | -34.9 % | -1.65 | -0.71 | 81.8 % | 0.88 | -17 % | -47 % | -25 % | -41 % |
| solo compras k5 | -10.3 % | 0.15 | 0.50 | 77.5 % | 0.87 | +32 % | +50 % | -32 % | -51 % |
| lenta largo corto k5 | -21.3 % | -0.92 | -0.80 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -39 % |
| lenta solo compras k5 | -0.9 % | 0.29 | 0.33 | 72.5 % | 0.10 | +19 % | +120 % | -34 % | -44 % |
| lenta largo corto k5 un dia tarde | -22.3 % | -0.98 | -0.86 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -38 % |
| lenta solo compras k5 un dia tarde | 0.8 % | 0.32 | 0.36 | 74.7 % | 0.10 | +24 % | +144 % | -37 % | -45 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1395 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.066** (t = 11.2); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 7.9). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 1.6 % al año, Sharpe 0.38, caída máxima 75.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -7.8 % | 0.01 | 0.78 | 56.5 % | 1.24 | -18 % | +10 % | +58 % | -48 % |
| solo compras k3 | 34.1 % | 0.76 | 1.20 | 63.0 % | 1.21 | +12 % | +296 % | +24 % | -44 % |
| largo corto k5 | -21.4 % | -0.62 | 0.29 | 65.8 % | 1.10 | -12 % | -30 % | +50 % | -57 % |
| solo compras k5 | 10.7 % | 0.48 | 0.90 | 65.9 % | 1.07 | +19 % | +124 % | +7 % | -48 % |
| lenta largo corto k5 | -6.0 % | -0.03 | 0.30 | 51.3 % | 0.42 | -6 % | -6 % | +51 % | -41 % |
| lenta solo compras k5 | 32.2 % | 0.76 | 0.92 | 58.1 % | 0.40 | +53 % | +175 % | -3 % | -29 % |
| lenta largo corto k5 un dia tarde | -26.9 % | -0.84 | -0.49 | 74.1 % | 0.42 | -13 % | -23 % | -14 % | -47 % |
| lenta solo compras k5 un dia tarde | 0.3 % | 0.32 | 0.48 | 78.9 % | 0.40 | +52 % | +138 % | -47 % | -48 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
