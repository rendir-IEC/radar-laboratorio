# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1400 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.052** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.9 % al año, Sharpe 0.52, caída máxima 65.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.2 % | -1.51 | -0.70 | 90.0 % | 1.07 | -19 % | -59 % | -28 % | -52 % |
| solo compras k3 | -10.7 % | 0.16 | 0.57 | 77.3 % | 1.06 | +7 % | +56 % | -15 % | -55 % |
| largo corto k5 | -35.1 % | -1.65 | -0.73 | 81.9 % | 0.88 | -17 % | -47 % | -25 % | -42 % |
| solo compras k5 | -9.9 % | 0.15 | 0.51 | 77.5 % | 0.87 | +32 % | +50 % | -32 % | -50 % |
| lenta largo corto k5 | -22.9 % | -1.01 | -0.89 | 63.4 % | 0.11 | -28 % | -14 % | +7 % | -44 % |
| lenta solo compras k5 | -3.6 % | 0.25 | 0.29 | 73.8 % | 0.10 | +19 % | +120 % | -34 % | -50 % |
| lenta largo corto k5 un dia tarde | -23.5 % | -1.05 | -0.93 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -42 % |
| lenta solo compras k5 un dia tarde | -1.6 % | 0.28 | 0.32 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -50 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1400 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.070** (t = 12.0); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 8.1). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -0.6 % al año, Sharpe 0.34, caída máxima 73.9 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -27.7 % | -0.55 | 0.19 | 77.6 % | 1.23 | -14 % | +13 % | -29 % | -58 % |
| solo compras k3 | 36.8 % | 0.81 | 1.29 | 49.9 % | 1.20 | +9 % | +189 % | +48 % | -29 % |
| largo corto k5 | -20.0 % | -0.53 | 0.34 | 63.6 % | 1.10 | -14 % | +18 % | -28 % | -42 % |
| solo compras k5 | 14.1 % | 0.52 | 0.96 | 57.3 % | 1.06 | +30 % | +127 % | -17 % | -32 % |
| lenta largo corto k5 | -20.6 % | -0.56 | -0.21 | 65.9 % | 0.43 | -7 % | -21 % | -13 % | -36 % |
| lenta solo compras k5 | 28.4 % | 0.71 | 0.89 | 53.7 % | 0.41 | +39 % | +177 % | +12 % | -40 % |
| lenta largo corto k5 un dia tarde | -36.1 % | -1.26 | -0.91 | 84.1 % | 0.43 | -20 % | -37 % | -29 % | -50 % |
| lenta solo compras k5 un dia tarde | 1.5 % | 0.33 | 0.50 | 76.3 % | 0.41 | +29 % | +136 % | -17 % | -58 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
