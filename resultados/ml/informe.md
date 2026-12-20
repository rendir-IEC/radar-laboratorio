# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1390 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.8 % al año, Sharpe 0.52, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.3 % | -1.42 | -0.60 | 88.7 % | 1.08 | -19 % | -59 % | -28 % | -45 % |
| solo compras k3 | -8.4 % | 0.20 | 0.61 | 76.4 % | 1.07 | +7 % | +56 % | -15 % | -50 % |
| largo corto k5 | -33.9 % | -1.58 | -0.65 | 80.5 % | 0.88 | -17 % | -47 % | -25 % | -37 % |
| solo compras k5 | -9.2 % | 0.17 | 0.52 | 76.9 % | 0.88 | +32 % | +50 % | -32 % | -49 % |
| lenta largo corto k5 | -22.0 % | -0.95 | -0.83 | 62.2 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -2.1 % | 0.27 | 0.31 | 72.9 % | 0.10 | +19 % | +120 % | -34 % | -47 % |
| lenta largo corto k5 un dia tarde | -22.6 % | -0.99 | -0.87 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -38 % |
| lenta solo compras k5 un dia tarde | 0.5 % | 0.31 | 0.36 | 73.8 % | 0.10 | +24 % | +144 % | -37 % | -46 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1390 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.061** (t = 10.5); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.045 (t = 7.7). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 1.9 % al año, Sharpe 0.38, caída máxima 74.8 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -27.6 % | -0.57 | 0.18 | 83.0 % | 1.22 | -19 % | -40 % | -51 % | +21 % |
| solo compras k3 | 30.6 % | 0.73 | 1.21 | 45.8 % | 1.20 | +5 % | +91 % | +31 % | +6 % |
| largo corto k5 | -21.1 % | -0.57 | 0.29 | 63.9 % | 1.09 | -7 % | -26 % | -23 % | -23 % |
| solo compras k5 | 19.3 % | 0.59 | 1.03 | 53.6 % | 1.07 | +22 % | +90 % | -11 % | -5 % |
| lenta largo corto k5 | -25.5 % | -0.76 | -0.42 | 69.5 % | 0.43 | -28 % | -30 % | -21 % | -18 % |
| lenta solo compras k5 | 9.3 % | 0.45 | 0.62 | 51.0 % | 0.41 | +9 % | +92 % | -12 % | -23 % |
| lenta largo corto k5 un dia tarde | -37.2 % | -1.28 | -0.94 | 84.1 % | 0.43 | -33 % | -23 % | -42 % | -43 % |
| lenta solo compras k5 un dia tarde | -6.0 % | 0.20 | 0.37 | 77.0 % | 0.41 | +33 % | +82 % | -28 % | -55 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
