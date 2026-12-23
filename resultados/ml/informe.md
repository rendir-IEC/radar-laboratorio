# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1393 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.4 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.7 % | -1.48 | -0.67 | 90.1 % | 1.07 | -19 % | -59 % | -28 % | -50 % |
| solo compras k3 | -10.1 % | 0.17 | 0.58 | 77.5 % | 1.06 | +7 % | +56 % | -15 % | -53 % |
| largo corto k5 | -35.1 % | -1.65 | -0.72 | 82.3 % | 0.88 | -17 % | -47 % | -25 % | -42 % |
| solo compras k5 | -10.3 % | 0.15 | 0.50 | 77.6 % | 0.87 | +32 % | +50 % | -32 % | -51 % |
| lenta largo corto k5 | -21.6 % | -0.94 | -0.82 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -2.7 % | 0.26 | 0.30 | 72.7 % | 0.10 | +19 % | +120 % | -34 % | -48 % |
| lenta largo corto k5 un dia tarde | -23.1 % | -1.03 | -0.91 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -0.9 % | 0.29 | 0.33 | 74.6 % | 0.10 | +24 % | +144 % | -37 % | -49 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1393 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.068** (t = 12.0); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.044 (t = 7.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -1.9 % al año, Sharpe 0.32, caída máxima 74.6 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -13.4 % | -0.13 | 0.62 | 66.7 % | 1.24 | +5 % | -30 % | -29 % | +11 % |
| solo compras k3 | 30.4 % | 0.73 | 1.19 | 54.1 % | 1.22 | +17 % | +82 % | +10 % | +16 % |
| largo corto k5 | -15.5 % | -0.37 | 0.52 | 59.0 % | 1.11 | +8 % | -20 % | -23 % | -20 % |
| solo compras k5 | 6.9 % | 0.42 | 0.86 | 56.0 % | 1.09 | +40 % | +62 % | -33 % | -15 % |
| lenta largo corto k5 | -5.4 % | -0.01 | 0.33 | 40.7 % | 0.42 | -10 % | +0 % | +9 % | -17 % |
| lenta solo compras k5 | 26.5 % | 0.69 | 0.86 | 51.4 % | 0.41 | +35 % | +109 % | +16 % | -25 % |
| lenta largo corto k5 un dia tarde | -29.1 % | -0.91 | -0.57 | 75.2 % | 0.42 | -26 % | -19 % | -16 % | -47 % |
| lenta solo compras k5 un dia tarde | -1.8 % | 0.28 | 0.45 | 70.1 % | 0.41 | +18 % | +92 % | -24 % | -45 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
