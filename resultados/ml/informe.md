# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1393 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.4 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.2 % | -1.51 | -0.70 | 90.1 % | 1.07 | -19 % | -59 % | -28 % | -52 % |
| solo compras k3 | -11.4 % | 0.15 | 0.56 | 77.6 % | 1.07 | +7 % | +56 % | -15 % | -56 % |
| largo corto k5 | -34.6 % | -1.62 | -0.70 | 81.9 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -9.3 % | 0.17 | 0.52 | 77.4 % | 0.88 | +32 % | +50 % | -32 % | -49 % |
| lenta largo corto k5 | -22.0 % | -0.96 | -0.84 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -2.8 % | 0.26 | 0.30 | 72.7 % | 0.10 | +19 % | +120 % | -34 % | -48 % |
| lenta largo corto k5 un dia tarde | -23.0 % | -1.02 | -0.90 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -1.1 % | 0.29 | 0.33 | 74.6 % | 0.10 | +24 % | +144 % | -37 % | -49 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1393 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.063** (t = 11.0); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 8.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -2.7 % al año, Sharpe 0.32, caída máxima 76.1 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -14.4 % | -0.16 | 0.59 | 54.7 % | 1.23 | -20 % | -18 % | +0 % | -17 % |
| solo compras k3 | 11.7 % | 0.49 | 0.96 | 60.8 % | 1.20 | -3 % | +99 % | +27 % | -38 % |
| largo corto k5 | -5.8 % | -0.02 | 0.84 | 49.0 % | 1.09 | -16 % | -14 % | +3 % | +7 % |
| solo compras k5 | 19.9 % | 0.60 | 1.03 | 51.4 % | 1.07 | +14 % | +94 % | -19 % | +12 % |
| lenta largo corto k5 | 3.3 % | 0.26 | 0.60 | 41.2 % | 0.43 | -8 % | +30 % | +19 % | -21 % |
| lenta solo compras k5 | 35.1 % | 0.79 | 0.96 | 60.1 % | 0.42 | +32 % | +212 % | +19 % | -36 % |
| lenta largo corto k5 un dia tarde | -25.8 % | -0.79 | -0.45 | 72.4 % | 0.42 | -15 % | -11 % | -19 % | -48 % |
| lenta solo compras k5 un dia tarde | 0.4 % | 0.32 | 0.49 | 77.4 % | 0.42 | +34 % | +81 % | -11 % | -53 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
