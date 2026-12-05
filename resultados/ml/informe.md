# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1374 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 9.7 % al año, Sharpe 0.48, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.1 % | -1.46 | -0.64 | 89.0 % | 1.07 | -19 % | -59 % | -28 % | -47 % |
| solo compras k3 | -10.9 % | 0.15 | 0.57 | 75.1 % | 1.06 | +7 % | +56 % | -15 % | -55 % |
| largo corto k5 | -33.6 % | -1.57 | -0.64 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -35 % |
| solo compras k5 | -11.2 % | 0.13 | 0.48 | 75.6 % | 0.87 | +32 % | +50 % | -32 % | -52 % |
| lenta largo corto k5 | -22.2 % | -0.96 | -0.84 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -5.6 % | 0.21 | 0.25 | 73.5 % | 0.10 | +19 % | +120 % | -34 % | -54 % |
| lenta largo corto k5 un dia tarde | -22.9 % | -1.00 | -0.89 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | -2.7 % | 0.26 | 0.30 | 74.1 % | 0.10 | +24 % | +144 % | -37 % | -52 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1374 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.068** (t = 11.6); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -3.7 % al año, Sharpe 0.29, caída máxima 74.7 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 1.1 % | 0.23 | 1.03 | 50.8 % | 1.25 | +16 % | +4 % | -33 % | +28 % |
| solo compras k3 | 38.8 % | 0.82 | 1.29 | 53.2 % | 1.21 | +72 % | +102 % | -14 % | +15 % |
| largo corto k5 | -1.9 % | 0.10 | 1.00 | 38.4 % | 1.11 | -9 % | +30 % | -17 % | -5 % |
| solo compras k5 | 22.1 % | 0.63 | 1.07 | 51.8 % | 1.08 | +37 % | +141 % | -8 % | -30 % |
| lenta largo corto k5 | 11.9 % | 0.52 | 0.87 | 35.8 % | 0.43 | -14 % | +60 % | +0 % | +10 % |
| lenta solo compras k5 | 36.4 % | 0.81 | 0.98 | 46.3 % | 0.41 | +20 % | +208 % | -6 % | -7 % |
| lenta largo corto k5 un dia tarde | -15.4 % | -0.42 | -0.04 | 62.8 % | 0.43 | -17 % | +18 % | -27 % | -26 % |
| lenta solo compras k5 un dia tarde | -0.6 % | 0.29 | 0.46 | 74.8 % | 0.41 | +33 % | +123 % | -43 % | -42 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
