# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1374 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 57 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 9.8 % al año, Sharpe 0.48, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.8 % | -1.49 | -0.68 | 89.3 % | 1.07 | -19 % | -59 % | -28 % | -49 % |
| solo compras k3 | -12.2 % | 0.13 | 0.54 | 76.5 % | 1.06 | +7 % | +56 % | -15 % | -57 % |
| largo corto k5 | -34.3 % | -1.61 | -0.68 | 80.5 % | 0.88 | -17 % | -47 % | -25 % | -38 % |
| solo compras k5 | -11.9 % | 0.12 | 0.47 | 76.3 % | 0.87 | +32 % | +50 % | -32 % | -54 % |
| lenta largo corto k5 | -22.3 % | -0.97 | -0.85 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -4.6 % | 0.23 | 0.27 | 72.4 % | 0.10 | +19 % | +120 % | -34 % | -52 % |
| lenta largo corto k5 un dia tarde | -22.4 % | -0.98 | -0.86 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -37 % |
| lenta solo compras k5 un dia tarde | -2.0 % | 0.27 | 0.32 | 73.4 % | 0.10 | +24 % | +144 % | -37 % | -51 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1374 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.068** (t = 11.7); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 8.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -7.0 % al año, Sharpe 0.25, caída máxima 75.8 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 20.2 % | 0.66 | 1.44 | 53.2 % | 1.24 | -13 % | +70 % | -10 % | +51 % |
| solo compras k3 | 55.7 % | 0.99 | 1.43 | 45.5 % | 1.18 | +17 % | +346 % | +29 % | -22 % |
| largo corto k5 | 1.5 % | 0.21 | 1.09 | 41.1 % | 1.11 | +8 % | +9 % | -2 % | -8 % |
| solo compras k5 | 34.0 % | 0.78 | 1.20 | 48.9 % | 1.07 | +53 % | +204 % | +7 % | -39 % |
| lenta largo corto k5 | -2.3 % | 0.08 | 0.44 | 44.3 % | 0.43 | -21 % | +8 % | +18 % | -8 % |
| lenta solo compras k5 | 34.6 % | 0.79 | 0.96 | 50.6 % | 0.41 | +28 % | +148 % | +46 % | -34 % |
| lenta largo corto k5 un dia tarde | -24.9 % | -0.81 | -0.44 | 70.3 % | 0.43 | -18 % | -30 % | -11 % | -34 % |
| lenta solo compras k5 un dia tarde | -6.7 % | 0.20 | 0.37 | 73.5 % | 0.41 | +24 % | +83 % | -22 % | -56 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
