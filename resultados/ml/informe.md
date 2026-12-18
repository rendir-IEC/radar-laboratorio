# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1388 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.9 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.8 % | -1.49 | -0.67 | 89.5 % | 1.07 | -19 % | -59 % | -28 % | -50 % |
| solo compras k3 | -8.8 % | 0.19 | 0.60 | 75.9 % | 1.06 | +7 % | +56 % | -15 % | -51 % |
| largo corto k5 | -33.8 % | -1.58 | -0.65 | 80.5 % | 0.88 | -17 % | -47 % | -25 % | -37 % |
| solo compras k5 | -9.0 % | 0.17 | 0.52 | 76.0 % | 0.87 | +32 % | +50 % | -32 % | -48 % |
| lenta largo corto k5 | -21.9 % | -0.95 | -0.83 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -3.5 % | 0.25 | 0.29 | 74.0 % | 0.10 | +19 % | +120 % | -34 % | -50 % |
| lenta largo corto k5 un dia tarde | -22.6 % | -0.99 | -0.88 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -38 % |
| lenta solo compras k5 un dia tarde | -0.7 % | 0.29 | 0.34 | 74.9 % | 0.10 | +24 % | +144 % | -37 % | -48 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1388 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.066** (t = 11.5); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -2.4 % al año, Sharpe 0.32, caída máxima 77.5 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -13.5 % | -0.12 | 0.63 | 58.6 % | 1.26 | -22 % | -7 % | +5 % | -25 % |
| solo compras k3 | 26.0 % | 0.67 | 1.14 | 61.1 % | 1.25 | +3 % | +186 % | -3 % | -15 % |
| largo corto k5 | -7.6 % | -0.08 | 0.81 | 44.3 % | 1.13 | -5 % | -3 % | +11 % | -27 % |
| solo compras k5 | 26.7 % | 0.69 | 1.12 | 52.6 % | 1.11 | +12 % | +194 % | +1 % | -26 % |
| lenta largo corto k5 | -7.0 % | -0.06 | 0.29 | 50.5 % | 0.44 | -4 % | +10 % | +22 % | -42 % |
| lenta solo compras k5 | 24.0 % | 0.65 | 0.83 | 60.2 % | 0.44 | +67 % | +172 % | -14 % | -42 % |
| lenta largo corto k5 un dia tarde | -27.9 % | -0.83 | -0.48 | 76.1 % | 0.44 | -8 % | -13 % | -19 % | -56 % |
| lenta solo compras k5 un dia tarde | -4.5 % | 0.25 | 0.42 | 81.2 % | 0.44 | +56 % | +120 % | -26 % | -67 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
