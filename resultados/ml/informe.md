# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1371 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 15.3 % al año, Sharpe 0.55, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.6 % | -1.48 | -0.66 | 89.1 % | 1.07 | -19 % | -59 % | -28 % | -48 % |
| solo compras k3 | -8.2 % | 0.20 | 0.61 | 72.6 % | 1.06 | +7 % | +56 % | -15 % | -49 % |
| largo corto k5 | -33.8 % | -1.58 | -0.65 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -36 % |
| solo compras k5 | -7.5 % | 0.19 | 0.55 | 72.0 % | 0.87 | +32 % | +50 % | -32 % | -44 % |
| lenta largo corto k5 | -21.3 % | -0.91 | -0.80 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -38 % |
| lenta solo compras k5 | 0.6 % | 0.31 | 0.35 | 67.6 % | 0.10 | +19 % | +120 % | -34 % | -41 % |
| lenta largo corto k5 un dia tarde | -21.9 % | -0.96 | -0.84 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -36 % |
| lenta solo compras k5 un dia tarde | 2.7 % | 0.35 | 0.39 | 70.0 % | 0.10 | +24 % | +144 % | -37 % | -41 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1371 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.065** (t = 10.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.042 (t = 6.8). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 0.6 % al año, Sharpe 0.36, caída máxima 72.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -7.8 % | 0.01 | 0.78 | 60.9 % | 1.24 | -13 % | +11 % | -7 % | -18 % |
| solo compras k3 | 42.0 % | 0.85 | 1.29 | 46.9 % | 1.19 | +11 % | +151 % | +26 % | +6 % |
| largo corto k5 | 0.8 % | 0.18 | 1.08 | 54.3 % | 1.10 | -7 % | -6 % | +18 % | -1 % |
| solo compras k5 | 44.3 % | 0.89 | 1.32 | 46.4 % | 1.08 | +28 % | +146 % | +16 % | +9 % |
| lenta largo corto k5 | -6.9 % | -0.08 | 0.28 | 58.8 % | 0.43 | -19 % | -21 % | +32 % | -9 % |
| lenta solo compras k5 | 25.5 % | 0.68 | 0.84 | 47.5 % | 0.40 | +37 % | +87 % | +4 % | -12 % |
| lenta largo corto k5 un dia tarde | -20.5 % | -0.60 | -0.24 | 67.4 % | 0.42 | -14 % | -32 % | -7 % | -23 % |
| lenta solo compras k5 un dia tarde | -0.3 % | 0.30 | 0.47 | 66.4 % | 0.40 | +60 % | +47 % | -28 % | -42 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
