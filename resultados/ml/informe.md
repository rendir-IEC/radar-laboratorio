# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1396 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 13.0 % al año, Sharpe 0.52, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.8 % | -1.49 | -0.68 | 89.9 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -10.8 % | 0.16 | 0.57 | 77.7 % | 1.06 | +7 % | +56 % | -15 % | -55 % |
| largo corto k5 | -34.9 % | -1.65 | -0.72 | 81.8 % | 0.88 | -17 % | -47 % | -25 % | -42 % |
| solo compras k5 | -10.3 % | 0.15 | 0.50 | 77.3 % | 0.88 | +32 % | +50 % | -32 % | -51 % |
| lenta largo corto k5 | -22.5 % | -0.98 | -0.86 | 62.4 % | 0.11 | -28 % | -14 % | +7 % | -42 % |
| lenta solo compras k5 | -3.0 % | 0.26 | 0.30 | 73.3 % | 0.10 | +19 % | +120 % | -34 % | -49 % |
| lenta largo corto k5 un dia tarde | -23.4 % | -1.04 | -0.92 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -41 % |
| lenta solo compras k5 un dia tarde | -1.5 % | 0.28 | 0.32 | 75.4 % | 0.10 | +24 % | +144 % | -37 % | -50 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1396 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.066** (t = 10.6); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.053 (t = 8.8). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -4.4 % al año, Sharpe 0.30, caída máxima 79.7 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -26.0 % | -0.54 | 0.22 | 72.2 % | 1.20 | -32 % | -52 % | +76 % | -45 % |
| solo compras k3 | -0.9 % | 0.30 | 0.76 | 63.6 % | 1.14 | -11 % | +66 % | +12 % | -41 % |
| largo corto k5 | -20.2 % | -0.53 | 0.32 | 64.4 % | 1.08 | -35 % | -28 % | +68 % | -46 % |
| solo compras k5 | 9.7 % | 0.46 | 0.89 | 61.4 % | 1.04 | -1 % | +155 % | +0 % | -44 % |
| lenta largo corto k5 | -10.8 % | -0.19 | 0.12 | 58.9 % | 0.40 | -15 % | +5 % | +50 % | -52 % |
| lenta solo compras k5 | 17.0 % | 0.56 | 0.73 | 60.8 % | 0.40 | +15 % | +121 % | +36 % | -48 % |
| lenta largo corto k5 un dia tarde | -19.5 % | -0.53 | -0.20 | 64.4 % | 0.40 | -9 % | +7 % | -1 % | -55 % |
| lenta solo compras k5 un dia tarde | -5.2 % | 0.21 | 0.38 | 82.6 % | 0.40 | +35 % | +146 % | -21 % | -69 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
