# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1381 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 10.3 % al año, Sharpe 0.48, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.4 % | -1.47 | -0.65 | 89.2 % | 1.07 | -19 % | -59 % | -28 % | -48 % |
| solo compras k3 | -13.0 % | 0.12 | 0.53 | 77.7 % | 1.06 | +7 % | +56 % | -15 % | -59 % |
| largo corto k5 | -34.5 % | -1.62 | -0.69 | 81.1 % | 0.88 | -17 % | -47 % | -25 % | -39 % |
| solo compras k5 | -10.9 % | 0.13 | 0.49 | 75.9 % | 0.87 | +32 % | +50 % | -32 % | -52 % |
| lenta largo corto k5 | -21.9 % | -0.95 | -0.83 | 62.4 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -5.4 % | 0.21 | 0.26 | 74.2 % | 0.10 | +19 % | +120 % | -34 % | -53 % |
| lenta largo corto k5 un dia tarde | -22.8 % | -1.00 | -0.88 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | -3.8 % | 0.24 | 0.29 | 75.5 % | 0.10 | +24 % | +144 % | -37 % | -54 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1381 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.072** (t = 12.6); positivo el 61 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 8.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -7.6 % al año, Sharpe 0.24, caída máxima 78.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -10.9 % | -0.06 | 0.68 | 58.7 % | 1.23 | -29 % | -4 % | +22 % | -23 % |
| solo compras k3 | 8.4 % | 0.45 | 0.90 | 53.5 % | 1.20 | -0 % | +70 % | +11 % | -28 % |
| largo corto k5 | -6.8 % | -0.08 | 0.84 | 52.5 % | 1.10 | -15 % | -17 % | +15 % | -5 % |
| solo compras k5 | 11.8 % | 0.49 | 0.92 | 55.8 % | 1.08 | +35 % | +100 % | -23 % | -26 % |
| lenta largo corto k5 | 6.6 % | 0.36 | 0.72 | 46.7 % | 0.43 | -9 % | +2 % | +20 % | +15 % |
| lenta solo compras k5 | 25.3 % | 0.68 | 0.86 | 45.0 % | 0.44 | +49 % | +64 % | +10 % | -12 % |
| lenta largo corto k5 un dia tarde | -7.0 % | -0.10 | 0.27 | 37.5 % | 0.43 | -6 % | -12 % | +5 % | -12 % |
| lenta solo compras k5 un dia tarde | -0.7 % | 0.29 | 0.47 | 70.5 % | 0.43 | +25 % | +91 % | -16 % | -52 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
