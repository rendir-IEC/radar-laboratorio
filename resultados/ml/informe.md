# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1394 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 7.0); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.047 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 12.8 % al año, Sharpe 0.52, caída máxima 65.3 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.8 % | -1.49 | -0.68 | 89.8 % | 1.07 | -19 % | -59 % | -28 % | -50 % |
| solo compras k3 | -10.2 % | 0.17 | 0.58 | 77.4 % | 1.06 | +7 % | +56 % | -15 % | -54 % |
| largo corto k5 | -34.6 % | -1.63 | -0.70 | 81.7 % | 0.88 | -17 % | -47 % | -25 % | -40 % |
| solo compras k5 | -9.8 % | 0.16 | 0.51 | 77.4 % | 0.87 | +32 % | +50 % | -32 % | -50 % |
| lenta largo corto k5 | -21.5 % | -0.93 | -0.81 | 62.0 % | 0.11 | -28 % | -14 % | +7 % | -39 % |
| lenta solo compras k5 | -1.8 % | 0.28 | 0.32 | 72.5 % | 0.10 | +19 % | +120 % | -34 % | -46 % |
| lenta largo corto k5 un dia tarde | -22.7 % | -1.01 | -0.89 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -39 % |
| lenta solo compras k5 un dia tarde | -0.6 % | 0.29 | 0.34 | 74.7 % | 0.10 | +24 % | +144 % | -37 % | -48 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1394 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.064** (t = 10.8); positivo el 62 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 7.9). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 3.9 % al año, Sharpe 0.41, caída máxima 73.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 16.4 % | 0.58 | 1.36 | 49.7 % | 1.24 | -8 % | +3 % | +167 % | -30 % |
| solo compras k3 | 54.9 % | 0.98 | 1.44 | 63.2 % | 1.22 | +36 % | +350 % | +21 % | -28 % |
| largo corto k5 | -7.7 % | -0.09 | 0.79 | 53.3 % | 1.09 | -8 % | -29 % | +44 % | -22 % |
| solo compras k5 | 39.2 % | 0.84 | 1.27 | 54.4 % | 1.06 | +28 % | +237 % | -12 % | -7 % |
| lenta largo corto k5 | -7.4 % | -0.08 | 0.25 | 54.4 % | 0.42 | -16 % | -12 % | +61 % | -38 % |
| lenta solo compras k5 | 22.9 % | 0.64 | 0.81 | 64.0 % | 0.40 | +30 % | +175 % | +2 % | -40 % |
| lenta largo corto k5 un dia tarde | -23.9 % | -0.66 | -0.34 | 70.3 % | 0.42 | -16 % | -24 % | -8 % | -40 % |
| lenta solo compras k5 un dia tarde | 14.2 % | 0.52 | 0.69 | 63.1 % | 0.40 | +33 % | +138 % | -26 % | -29 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
