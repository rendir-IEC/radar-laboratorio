# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1378 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 11.5 % al año, Sharpe 0.50, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -41.6 % | -1.43 | -0.61 | 88.7 % | 1.07 | -19 % | -59 % | -28 % | -45 % |
| solo compras k3 | -10.6 % | 0.16 | 0.57 | 76.8 % | 1.06 | +7 % | +56 % | -15 % | -54 % |
| largo corto k5 | -34.1 % | -1.60 | -0.67 | 80.6 % | 0.88 | -17 % | -47 % | -25 % | -37 % |
| solo compras k5 | -11.1 % | 0.13 | 0.48 | 77.0 % | 0.87 | +32 % | +50 % | -32 % | -52 % |
| lenta largo corto k5 | -22.0 % | -0.96 | -0.84 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -2.7 % | 0.26 | 0.30 | 71.9 % | 0.10 | +19 % | +120 % | -34 % | -48 % |
| lenta largo corto k5 un dia tarde | -23.3 % | -1.03 | -0.91 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -0.6 % | 0.30 | 0.34 | 73.0 % | 0.10 | +24 % | +144 % | -37 % | -48 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1378 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.063** (t = 11.1); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.045 (t = 7.7). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -1.0 % al año, Sharpe 0.33, caída máxima 75.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -20.8 % | -0.36 | 0.40 | 61.9 % | 1.22 | -15 % | -34 % | +8 % | -32 % |
| solo compras k3 | 37.1 % | 0.80 | 1.27 | 49.4 % | 1.20 | +37 % | +92 % | +32 % | -5 % |
| largo corto k5 | -2.8 % | 0.06 | 0.96 | 49.1 % | 1.08 | +6 % | -36 % | +77 % | -25 % |
| solo compras k5 | 26.4 % | 0.68 | 1.11 | 52.5 % | 1.04 | +58 % | +53 % | +22 % | -18 % |
| lenta largo corto k5 | -10.0 % | -0.19 | 0.15 | 60.7 % | 0.41 | -17 % | -32 % | +32 % | -10 % |
| lenta solo compras k5 | 15.5 % | 0.54 | 0.70 | 45.7 % | 0.37 | +20 % | +68 % | +14 % | -25 % |
| lenta largo corto k5 un dia tarde | -38.3 % | -1.41 | -1.07 | 85.0 % | 0.41 | -27 % | -46 % | -25 % | -46 % |
| lenta solo compras k5 un dia tarde | -13.9 % | 0.05 | 0.21 | 69.9 % | 0.37 | +11 % | +42 % | -22 % | -54 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
