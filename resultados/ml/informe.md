# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1370 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.049 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 15.5 % al año, Sharpe 0.55, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.4 % | -1.47 | -0.66 | 88.9 % | 1.07 | -19 % | -59 % | -28 % | -47 % |
| solo compras k3 | -7.9 % | 0.20 | 0.61 | 72.3 % | 1.06 | +7 % | +56 % | -15 % | -48 % |
| largo corto k5 | -33.9 % | -1.59 | -0.66 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -36 % |
| solo compras k5 | -7.3 % | 0.20 | 0.55 | 72.1 % | 0.87 | +32 % | +50 % | -32 % | -44 % |
| lenta largo corto k5 | -21.1 % | -0.91 | -0.79 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -37 % |
| lenta solo compras k5 | 1.2 % | 0.32 | 0.37 | 67.0 % | 0.10 | +19 % | +120 % | -34 % | -40 % |
| lenta largo corto k5 un dia tarde | -21.0 % | -0.91 | -0.79 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -33 % |
| lenta solo compras k5 un dia tarde | 4.4 % | 0.37 | 0.42 | 70.0 % | 0.10 | +24 % | +144 % | -37 % | -38 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1370 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.064** (t = 10.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.044 (t = 7.2). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 5.0 % al año, Sharpe 0.42, caída máxima 72.8 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -10.4 % | -0.06 | 0.72 | 60.7 % | 1.26 | -28 % | -4 % | +42 % | -33 % |
| solo compras k3 | 35.3 % | 0.79 | 1.26 | 53.5 % | 1.23 | +15 % | +240 % | +33 % | -40 % |
| largo corto k5 | -6.6 % | -0.05 | 0.84 | 49.5 % | 1.11 | -24 % | +4 % | +37 % | -29 % |
| solo compras k5 | 16.9 % | 0.56 | 1.00 | 53.0 % | 1.09 | +3 % | +157 % | +5 % | -35 % |
| lenta largo corto k5 | 1.2 % | 0.20 | 0.53 | 50.1 % | 0.41 | -11 % | -2 % | +78 % | -32 % |
| lenta solo compras k5 | 49.6 % | 0.96 | 1.12 | 43.8 % | 0.39 | +59 % | +210 % | +15 % | -20 % |
| lenta largo corto k5 un dia tarde | -23.3 % | -0.69 | -0.35 | 67.8 % | 0.41 | -17 % | -14 % | -17 % | -38 % |
| lenta solo compras k5 un dia tarde | 8.2 % | 0.43 | 0.59 | 70.3 % | 0.39 | +56 % | +123 % | -35 % | -41 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
