# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1391 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.5 % al año, Sharpe 0.50, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -43.0 % | -1.51 | -0.69 | 89.7 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -9.3 % | 0.18 | 0.59 | 75.6 % | 1.06 | +7 % | +56 % | -15 % | -52 % |
| largo corto k5 | -35.6 % | -1.69 | -0.76 | 82.3 % | 0.88 | -17 % | -47 % | -25 % | -43 % |
| solo compras k5 | -11.5 % | 0.12 | 0.48 | 77.7 % | 0.87 | +32 % | +50 % | -32 % | -53 % |
| lenta largo corto k5 | -22.1 % | -0.96 | -0.84 | 62.2 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -4.6 % | 0.23 | 0.27 | 74.5 % | 0.10 | +19 % | +120 % | -34 % | -52 % |
| lenta largo corto k5 un dia tarde | -22.9 % | -1.02 | -0.90 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -3.1 % | 0.25 | 0.30 | 75.7 % | 0.10 | +24 % | +144 % | -37 % | -53 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1391 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.061** (t = 10.3); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.043 (t = 7.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 3.8 % al año, Sharpe 0.40, caída máxima 73.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -38.7 % | -0.92 | -0.19 | 85.5 % | 1.23 | -26 % | -44 % | -25 % | -50 % |
| solo compras k3 | 13.8 % | 0.52 | 1.01 | 57.4 % | 1.22 | +24 % | +157 % | -30 % | -26 % |
| largo corto k5 | -14.6 % | -0.34 | 0.54 | 54.7 % | 1.09 | -6 % | -30 % | +18 % | -29 % |
| solo compras k5 | 33.5 % | 0.77 | 1.21 | 48.1 % | 1.07 | +29 % | +169 % | -11 % | -2 % |
| lenta largo corto k5 | -14.7 % | -0.35 | -0.02 | 51.3 % | 0.40 | -17 % | -22 % | +38 % | -39 % |
| lenta solo compras k5 | 20.4 % | 0.61 | 0.77 | 59.5 % | 0.39 | +35 % | +96 % | +34 % | -43 % |
| lenta largo corto k5 un dia tarde | -25.8 % | -0.80 | -0.48 | 70.8 % | 0.40 | -21 % | -20 % | +18 % | -57 % |
| lenta solo compras k5 un dia tarde | -7.5 % | 0.18 | 0.34 | 73.7 % | 0.39 | +33 % | +45 % | -5 % | -60 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
