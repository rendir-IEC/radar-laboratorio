# Aprendizaje automático (estilo Qlib) — todo fuera de muestra

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.070 %. Investigación en papel.

## Universo: servidor (20 monedas), desde 2023-03-02 (1396 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.053** (t = 6.9); positivo el 58 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.048 (t = 6.3). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): 13.0 % al año, Sharpe 0.52, caída máxima 65.4 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -42.3 % | -1.46 | -0.65 | 89.8 % | 1.07 | -19 % | -59 % | -28 % | -49 % |
| solo compras k3 | -8.9 % | 0.19 | 0.60 | 77.4 % | 1.06 | +7 % | +56 % | -15 % | -51 % |
| largo corto k5 | -34.8 % | -1.64 | -0.71 | 82.0 % | 0.88 | -17 % | -47 % | -25 % | -41 % |
| solo compras k5 | -10.1 % | 0.15 | 0.50 | 77.5 % | 0.88 | +32 % | +50 % | -32 % | -51 % |
| lenta largo corto k5 | -22.1 % | -0.96 | -0.84 | 62.4 % | 0.11 | -28 % | -14 % | +7 % | -41 % |
| lenta solo compras k5 | -2.8 % | 0.26 | 0.30 | 74.3 % | 0.10 | +19 % | +120 % | -34 % | -48 % |
| lenta largo corto k5 un dia tarde | -22.9 % | -1.02 | -0.90 | 64.5 % | 0.11 | -30 % | -17 % | +5 % | -40 % |
| lenta solo compras k5 un dia tarde | -0.9 % | 0.29 | 0.33 | 76.0 % | 0.10 | +24 % | +144 % | -37 % | -49 % |

## Universo: amplio (60 monedas), desde 2023-03-02 (1396 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.069** (t = 11.9); positivo el 63 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.053 (t = 9.1). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -4.2 % al año, Sharpe 0.29, caída máxima 78.7 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 2.8 % | 0.27 | 1.05 | 61.6 % | 1.23 | -17 % | -24 % | +40 % | +26 % |
| solo compras k3 | 23.4 % | 0.64 | 1.09 | 68.6 % | 1.19 | +31 % | +184 % | -2 % | -39 % |
| largo corto k5 | -0.8 % | 0.14 | 1.01 | 52.8 % | 1.10 | -13 % | -17 % | +49 % | -10 % |
| solo compras k5 | 11.5 % | 0.48 | 0.92 | 65.3 % | 1.06 | +36 % | +122 % | -17 % | -40 % |
| lenta largo corto k5 | 11.2 % | 0.49 | 0.84 | 44.9 % | 0.42 | +2 % | -5 % | +18 % | +31 % |
| lenta solo compras k5 | 32.2 % | 0.76 | 0.93 | 54.1 % | 0.41 | +80 % | +125 % | -8 % | -22 % |
| lenta largo corto k5 un dia tarde | -17.6 % | -0.48 | -0.13 | 64.9 % | 0.42 | -8 % | -18 % | -11 % | -29 % |
| lenta solo compras k5 un dia tarde | -3.6 % | 0.24 | 0.41 | 78.6 % | 0.41 | +61 % | +83 % | -31 % | -58 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Nota: universo elegido con las monedas de hoy (sesgo de supervivencia, D-I2 de la auditoría). El universo de cada momento está en resultados/universo. 8 variantes de cartera fijadas de antemano: hay que confirmarlo en vivo.
