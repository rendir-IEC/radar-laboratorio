# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1376 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.2 % al año, Sharpe 0.50, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.6 % | -1.52 | -0.71 | 89.9 % | 1.07 | -19 % | -59 % | -28 % | -52 % |
| solo compras k3 | -12.2 % | 0.13 | 0.54 | 77.1 % | 1.06 | +7 % | +56 % | -15 % | -57 % |
| largo corto k5 | -34.8 % | -1.64 | -0.71 | 81.1 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -11.9 % | 0.12 | 0.47 | 77.1 % | 0.87 | +32 % | +50 % | -32 % | -54 % |
| lenta largo corto k5 | -22.5 % | -0.97 | -0.86 | 62.2 % | 0.11 | -28 % | -14 % | +7 % | -42 % |
| lenta solo compras k5 | -5.1 % | 0.22 | 0.27 | 74.6 % | 0.10 | +19 % | +120 % | -34 % | -53 % |
| lenta largo corto k5 un dia tarde | -23.6 % | -1.04 | -0.92 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -41 % |
| lenta solo compras k5 un dia tarde | -3.6 % | 0.25 | 0.29 | 76.7 % | 0.10 | +24 % | +144 % | -37 % | -54 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1376 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.059** (t = 10.5); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.046 (t = 7.9). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -1.0 % al año, Sharpe 0.33, caída máxima 75.1 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -16.5 % | -0.25 | 0.54 | 60.0 % | 1.23 | -19 % | -2 % | -19 % | -20 % |
| solo compras k3 | 6.9 % | 0.43 | 0.88 | 62.1 % | 1.17 | -2 % | +190 % | -48 % | -14 % |
| largo corto k5 | -13.8 % | -0.33 | 0.59 | 53.9 % | 1.10 | -11 % | +14 % | -20 % | -30 % |
| solo compras k5 | 0.5 % | 0.33 | 0.75 | 67.1 % | 1.04 | +24 % | +101 % | -50 % | -18 % |
| lenta largo corto k5 | -5.3 % | -0.03 | 0.33 | 39.5 % | 0.42 | +2 % | -12 % | +1 % | -11 % |
| lenta solo compras k5 | 13.8 % | 0.52 | 0.68 | 52.8 % | 0.40 | +49 % | +72 % | -22 % | -19 % |
| lenta largo corto k5 un dia tarde | -18.9 % | -0.57 | -0.20 | 62.7 % | 0.42 | -7 % | -24 % | -16 % | -24 % |
| lenta solo compras k5 un dia tarde | -1.5 % | 0.27 | 0.44 | 71.9 % | 0.40 | +50 % | +72 % | -31 % | -47 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
