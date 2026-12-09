# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1378 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.5 % al año, Sharpe 0.50, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.7 % | -1.48 | -0.67 | 89.4 % | 1.07 | -19 % | -59 % | -28 % | -49 % |
| solo compras k3 | -12.5 % | 0.13 | 0.54 | 77.5 % | 1.06 | +7 % | +56 % | -15 % | -58 % |
| largo corto k5 | -34.7 % | -1.62 | -0.70 | 81.3 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -11.5 % | 0.12 | 0.48 | 77.0 % | 0.87 | +32 % | +50 % | -32 % | -53 % |
| lenta largo corto k5 | -23.5 % | -1.04 | -0.92 | 63.9 % | 0.11 | -28 % | -14 % | +7 % | -44 % |
| lenta solo compras k5 | -3.4 % | 0.25 | 0.29 | 72.8 % | 0.10 | +19 % | +120 % | -34 % | -50 % |
| lenta largo corto k5 un dia tarde | -23.6 % | -1.05 | -0.93 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -41 % |
| lenta solo compras k5 un dia tarde | -1.1 % | 0.29 | 0.33 | 74.2 % | 0.10 | +24 % | +144 % | -37 % | -49 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1378 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.067** (t = 11.4); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 8.1). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -2.1 % al año, Sharpe 0.32, caída máxima 74.9 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -0.2 % | 0.20 | 0.97 | 44.8 % | 1.24 | -7 % | -1 % | +19 % | -10 % |
| solo compras k3 | 53.0 % | 0.98 | 1.47 | 45.3 % | 1.21 | +50 % | +176 % | -6 % | +29 % |
| largo corto k5 | -5.1 % | -0.01 | 0.89 | 51.4 % | 1.11 | +11 % | -18 % | +4 % | -13 % |
| solo compras k5 | 16.6 % | 0.56 | 1.01 | 51.2 % | 1.09 | +42 % | +74 % | -20 % | -10 % |
| lenta largo corto k5 | -9.4 % | -0.16 | 0.20 | 50.6 % | 0.44 | +4 % | +6 % | -17 % | -24 % |
| lenta solo compras k5 | 24.8 % | 0.67 | 0.85 | 56.0 % | 0.42 | +68 % | +113 % | -13 % | -26 % |
| lenta largo corto k5 un dia tarde | -30.6 % | -1.03 | -0.67 | 79.2 % | 0.44 | -7 % | -34 % | -25 % | -45 % |
| lenta solo compras k5 un dia tarde | 1.8 % | 0.33 | 0.51 | 71.0 % | 0.42 | +65 % | +76 % | -9 % | -60 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
