# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1397 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.052** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.6 % al año, Sharpe 0.52, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.8 % | -1.50 | -0.68 | 89.9 % | 1.07 | -19 % | -59 % | -28 % | -51 % |
| solo compras k3 | -11.3 % | 0.15 | 0.56 | 77.9 % | 1.06 | +7 % | +56 % | -15 % | -56 % |
| largo corto k5 | -34.5 % | -1.62 | -0.69 | 81.9 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -9.3 % | 0.17 | 0.52 | 77.4 % | 0.88 | +32 % | +50 % | -32 % | -49 % |
| lenta largo corto k5 | -21.6 % | -0.94 | -0.82 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -3.5 % | 0.25 | 0.29 | 73.5 % | 0.10 | +19 % | +120 % | -34 % | -50 % |
| lenta largo corto k5 un dia tarde | -23.2 % | -1.03 | -0.91 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -1.8 % | 0.28 | 0.32 | 75.3 % | 0.10 | +24 % | +144 % | -37 % | -51 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1397 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.066** (t = 11.3); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.052 (t = 8.9). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -0.8 % al año, Sharpe 0.34, caída máxima 75.5 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -22.4 % | -0.38 | 0.36 | 73.9 % | 1.24 | -14 % | -2 % | -8 % | -51 % |
| solo compras k3 | 10.5 % | 0.48 | 0.94 | 60.5 % | 1.19 | -9 % | +209 % | -28 % | -27 % |
| largo corto k5 | -27.9 % | -0.83 | 0.03 | 75.0 % | 1.11 | -22 % | -23 % | +16 % | -59 % |
| solo compras k5 | 5.6 % | 0.40 | 0.84 | 65.4 % | 1.09 | +16 % | +138 % | -24 % | -42 % |
| lenta largo corto k5 | -18.0 % | -0.45 | -0.12 | 68.2 % | 0.43 | -4 % | +22 % | -6 % | -58 % |
| lenta solo compras k5 | 24.0 % | 0.66 | 0.84 | 67.1 % | 0.41 | +87 % | +166 % | -14 % | -47 % |
| lenta largo corto k5 un dia tarde | -19.3 % | -0.53 | -0.18 | 66.4 % | 0.43 | -18 % | +7 % | -32 % | -26 % |
| lenta solo compras k5 un dia tarde | 10.5 % | 0.47 | 0.64 | 69.0 % | 0.41 | +71 % | +111 % | -35 % | -38 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
