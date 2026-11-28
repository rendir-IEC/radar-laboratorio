# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1367 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.054** (t = 7.1); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 6.5). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 15.1 % al año, Sharpe 0.55, caída máxima 65.2 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.0 % | -1.45 | -0.64 | 88.8 % | 1.07 | -19 % | -59 % | -28 % | -46 % |
| solo compras k3 | -7.5 % | 0.21 | 0.62 | 71.4 % | 1.06 | +7 % | +56 % | -15 % | -48 % |
| largo corto k5 | -33.0 % | -1.53 | -0.60 | 80.0 % | 0.88 | -17 % | -47 % | -25 % | -32 % |
| solo compras k5 | -6.2 % | 0.21 | 0.57 | 70.9 % | 0.87 | +32 % | +50 % | -32 % | -42 % |
| lenta largo corto k5 | -20.8 % | -0.89 | -0.77 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -36 % |
| lenta solo compras k5 | 1.3 % | 0.33 | 0.37 | 67.0 % | 0.10 | +19 % | +120 % | -34 % | -40 % |
| lenta largo corto k5 un dia tarde | -21.6 % | -0.94 | -0.82 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -34 % |
| lenta solo compras k5 un dia tarde | 3.0 % | 0.35 | 0.40 | 70.0 % | 0.10 | +24 % | +144 % | -37 % | -41 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1367 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.071** (t = 11.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.050 (t = 8.1). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -0.6 % al año, Sharpe 0.34, caída máxima 74.6 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -9.1 % | -0.01 | 0.73 | 51.3 % | 1.22 | -19 % | -20 % | +35 % | -19 % |
| solo compras k3 | 21.4 % | 0.62 | 1.10 | 48.8 % | 1.19 | -6 % | +143 % | +21 % | -25 % |
| largo corto k5 | -5.2 % | -0.01 | 0.86 | 45.1 % | 1.08 | -9 % | -10 % | +13 % | -12 % |
| solo compras k5 | 24.2 % | 0.66 | 1.09 | 50.1 % | 1.04 | +29 % | +155 % | -21 % | -14 % |
| lenta largo corto k5 | -1.3 % | 0.11 | 0.46 | 41.4 % | 0.41 | -1 % | -2 % | +4 % | -6 % |
| lenta solo compras k5 | 14.0 % | 0.52 | 0.69 | 54.6 % | 0.40 | +34 % | +108 % | -20 % | -27 % |
| lenta largo corto k5 un dia tarde | -26.3 % | -0.84 | -0.50 | 70.3 % | 0.41 | -28 % | -34 % | -20 % | -17 % |
| lenta solo compras k5 un dia tarde | -9.4 % | 0.12 | 0.30 | 67.7 % | 0.40 | +37 % | +14 % | -30 % | -37 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
