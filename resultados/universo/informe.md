# Aprendizaje automático sobre el universo de cada momento (sin sesgo de supervivencia)

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.100 %. Investigación en papel.

## Universo: cada momento, las 20 de más volumen (20 monedas), desde 2022-03-01 (1740 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.109** (t = 15.3); positivo el 64 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.077 (t = 11.0). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -38.2 % al año, Sharpe -0.21, caída máxima 90.7 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -2.4 % | 0.26 | 0.96 | 87.9 % | 1.02 | +106 % | +17 % | +42 % | -26 % | -65 % |
| solo compras k3 | -27.8 % | -0.09 | 0.39 | 83.8 % | 0.96 | -70 % | +184 % | +9 % | -0 % | -77 % |
| largo corto k5 | 5.4 % | 0.34 | 1.10 | 63.8 % | 0.83 | +84 % | -2 % | +45 % | -7 % | -47 % |
| solo compras k5 | -30.0 % | -0.14 | 0.26 | 83.9 % | 0.79 | -67 % | +95 % | +30 % | -26 % | -71 % |
| lenta largo corto k5 | 11.6 % | 0.50 | 0.62 | 59.7 % | 0.10 | +51 % | -7 % | +28 % | +69 % | -45 % |
| lenta solo compras k5 | -4.8 % | 0.25 | 0.30 | 70.0 % | 0.08 | -65 % | +116 % | +70 % | +2 % | -39 % |
| lenta largo corto k5 un dia tarde | 12.5 % | 0.53 | 0.65 | 55.3 % | 0.10 | +33 % | -10 % | +35 % | +59 % | -32 % |
| lenta solo compras k5 un dia tarde | -4.9 % | 0.26 | 0.30 | 70.4 % | 0.08 | -66 % | +117 % | +102 % | -3 % | -45 % |

## Universo: cada momento, las 60 de más volumen (60 monedas), desde 2022-03-01 (1740 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.108** (t = 22.7); positivo el 71 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.075 (t = 15.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -40.1 % al año, Sharpe -0.27, caída máxima 93.1 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 51.7 % | 1.01 | 1.77 | 80.2 % | 1.27 | +78 % | -4 % | +205 % | +224 % | -57 % |
| solo compras k3 | -11.1 % | 0.17 | 0.78 | 73.5 % | 1.15 | -58 % | +92 % | +111 % | -10 % | -63 % |
| largo corto k5 | 28.8 % | 0.77 | 1.60 | 76.8 % | 1.15 | +29 % | +16 % | +172 % | +121 % | -63 % |
| solo compras k5 | -20.6 % | -0.01 | 0.57 | 78.1 % | 1.06 | -68 % | +117 % | +78 % | -15 % | -68 % |
| lenta largo corto k5 | 33.8 % | 0.83 | 1.17 | 70.1 % | 0.48 | +85 % | -12 % | +120 % | +89 % | -40 % |
| lenta solo compras k5 | 1.9 % | 0.36 | 0.62 | 68.8 % | 0.47 | -55 % | +123 % | +80 % | -2 % | -38 % |
| lenta largo corto k5 un dia tarde | -5.6 % | 0.18 | 0.51 | 79.1 % | 0.48 | +25 % | -17 % | +24 % | -8 % | -36 % |
| lenta solo compras k5 un dia tarde | -16.4 % | 0.06 | 0.32 | 73.4 % | 0.46 | -59 % | +130 % | +47 % | -29 % | -57 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Universo de cada momento: cada mes, los perpetuos USDT-M de Binance con más volumen el mes anterior, incluidos los que después se retiraron (su último día cuenta como cierre al último precio), sin oro, petróleo ni acciones. El rendimiento incluye el funding (el comprado paga si es positivo; el vendido cobra). Coste prudente de 0,10 %% por cada 100 %% de giro (lo que cuestan las monedas medianas en Kraken Futuros). Velas diarias de Binance. 8 variantes de cartera fijadas de antemano.

## Universos

Símbolos USDT-M con datos (incluidos los retirados): 736. Fuera por no ser cripto (oro, petróleo, acciones, fondos): 189 (AAOI, AAPL, ACN, ADBE, AGPU, ALAB, AMAT, AMC, AMD, AMZN, ANET, APLD, APP, ARM, ASML, ASTS, AVGO, AXTI, BABA, BBX, BE, BITO, BOT, BSP, BTCST, BWET, BX, BYD, BZ, CAT, CBRS, CIEN, CL, COHR, COIN, COPPER, COST, CRCL, CRDO, CRML).
- Las 20 de más volumen cada mes: pasan 227 símbolos distintos; 9 ya no cotizan (p. ej. EOSUSDT, GALUSDT, LENDUSDT, LUNAUSDT, MATICUSDT, RNDRUSDT, SXPUSDT, TOMOUSDT, YFIIUSDT).
- Las 60 de más volumen cada mes: pasan 494 símbolos distintos; 19 ya no cotizan (p. ej. AERGOUSDT, AUDIOUSDT, BTTUSDT, BZRXUSDT, COCOSUSDT, DODOUSDT, EOSUSDT, FRONTUSDT, GALUSDT, HNTUSDT).
