# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1390 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.4). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.5 % al año, Sharpe 0.51, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.6 % | -1.48 | -0.66 | 89.4 % | 1.07 | -19 % | -59 % | -28 % | -50 % |
| solo compras k3 | -8.4 % | 0.20 | 0.61 | 76.3 % | 1.07 | +7 % | +56 % | -15 % | -50 % |
| largo corto k5 | -35.2 % | -1.66 | -0.74 | 81.9 % | 0.88 | -17 % | -47 % | -25 % | -42 % |
| solo compras k5 | -9.6 % | 0.16 | 0.51 | 76.9 % | 0.87 | +32 % | +50 % | -32 % | -49 % |
| lenta largo corto k5 | -21.8 % | -0.95 | -0.83 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -40 % |
| lenta solo compras k5 | -2.4 % | 0.27 | 0.31 | 72.8 % | 0.10 | +19 % | +120 % | -34 % | -48 % |
| lenta largo corto k5 un dia tarde | -22.9 % | -1.01 | -0.90 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | 0.0 % | 0.31 | 0.35 | 73.9 % | 0.10 | +24 % | +144 % | -37 % | -47 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1390 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.068** (t = 11.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 8.0). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 1.5 % al año, Sharpe 0.37, caída máxima 75.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -27.1 % | -0.54 | 0.21 | 76.9 % | 1.24 | -11 % | -24 % | +2 % | -56 % |
| solo compras k3 | 21.7 % | 0.62 | 1.09 | 48.3 % | 1.20 | +16 % | +100 % | -2 % | -6 % |
| largo corto k5 | -16.9 % | -0.44 | 0.47 | 62.1 % | 1.10 | +12 % | -24 % | +7 % | -46 % |
| solo compras k5 | 34.4 % | 0.78 | 1.21 | 53.2 % | 1.08 | +40 % | +138 % | +6 % | -13 % |
| lenta largo corto k5 | -8.9 % | -0.15 | 0.21 | 52.4 % | 0.43 | -4 % | -27 % | +25 % | -20 % |
| lenta solo compras k5 | 13.7 % | 0.52 | 0.69 | 50.2 % | 0.41 | +40 % | +46 % | +3 % | -22 % |
| lenta largo corto k5 un dia tarde | -31.0 % | -1.05 | -0.69 | 82.4 % | 0.43 | -6 % | -56 % | -17 % | -29 % |
| lenta solo compras k5 un dia tarde | -0.8 % | 0.29 | 0.47 | 62.7 % | 0.41 | +56 % | +28 % | -21 % | -38 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
