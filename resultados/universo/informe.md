# Aprendizaje automático sobre el universo de cada momento (sin sesgo de supervivencia)

> Un modelo LightGBM aprende a ordenar las monedas por lo que subirán mañana, con 101 indicadores inspirados en Alpha158 de Qlib (Microsoft Research Asia, MIT) más funding, compras agresivas y relación con BTC. Se reentrena cada 30 días solo con el pasado. Coste por cada 100 % de giro: 0.100 %. Investigación en papel.

## Universo: cada momento, las 20 de más volumen (20 monedas), desde 2022-03-01 (1755 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.108** (t = 15.3); positivo el 64 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.075 (t = 10.8). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -35.6 % al año, Sharpe -0.16, caída máxima 91.0 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | -5.1 % | 0.21 | 0.90 | 87.9 % | 1.02 | +106 % | +17 % | +42 % | -26 % | -69 % |
| solo compras k3 | -26.9 % | -0.07 | 0.41 | 84.4 % | 0.96 | -70 % | +184 % | +9 % | -0 % | -76 % |
| largo corto k5 | 3.4 % | 0.29 | 1.05 | 63.8 % | 0.83 | +84 % | -2 % | +45 % | -7 % | -51 % |
| solo compras k5 | -29.1 % | -0.13 | 0.28 | 84.6 % | 0.79 | -67 % | +95 % | +30 % | -26 % | -69 % |
| lenta largo corto k5 | 8.0 % | 0.40 | 0.52 | 59.7 % | 0.10 | +51 % | -7 % | +28 % | +69 % | -52 % |
| lenta solo compras k5 | -3.4 % | 0.28 | 0.32 | 70.0 % | 0.08 | -65 % | +116 % | +70 % | +2 % | -34 % |
| lenta largo corto k5 un dia tarde | 8.7 % | 0.42 | 0.53 | 55.3 % | 0.10 | +33 % | -10 % | +35 % | +59 % | -42 % |
| lenta solo compras k5 un dia tarde | -3.4 % | 0.28 | 0.32 | 70.4 % | 0.08 | -66 % | +117 % | +102 % | -3 % | -41 % |

## Universo: cada momento, las 60 de más volumen (60 monedas), desde 2022-03-01 (1755 días fuera de muestra)

- Acierto en el orden (IC medio, correlación de rangos entre lo previsto y lo que pasó): **0.107** (t = 22.6); positivo el 71 % de los días. 0 = no sabe nada.
- Entrando un día más tarde: IC 0.075 (t = 15.6). Si se mantiene, la ventaja no depende del precio exacto de cierre.
- Referencia (todas comprado a partes iguales): -37.5 % al año, Sharpe -0.21, caída máxima 93.1 %.

| Cartera | Rent. anual | Sharpe | Sharpe sin costes | Caída máx. | Giro diario | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|
| largo corto k3 | 52.1 % | 1.01 | 1.77 | 80.2 % | 1.27 | +78 % | -4 % | +205 % | +224 % | -55 % |
| solo compras k3 | -8.9 % | 0.21 | 0.82 | 76.0 % | 1.15 | -58 % | +92 % | +111 % | -10 % | -59 % |
| largo corto k5 | 27.5 % | 0.75 | 1.58 | 76.8 % | 1.15 | +29 % | +16 % | +172 % | +121 % | -64 % |
| solo compras k5 | -19.3 % | 0.02 | 0.60 | 80.2 % | 1.06 | -68 % | +117 % | +78 % | -15 % | -66 % |
| lenta largo corto k5 | 30.8 % | 0.79 | 1.13 | 70.1 % | 0.48 | +85 % | -12 % | +120 % | +89 % | -46 % |
| lenta solo compras k5 | 5.7 % | 0.42 | 0.67 | 68.8 % | 0.46 | -55 % | +123 % | +80 % | -2 % | -26 % |
| lenta largo corto k5 un dia tarde | -8.1 % | 0.13 | 0.46 | 79.1 % | 0.48 | +25 % | -17 % | +24 % | -8 % | -44 % |
| lenta solo compras k5 un dia tarde | -14.7 % | 0.09 | 0.34 | 74.2 % | 0.46 | -59 % | +130 % | +47 % | -29 % | -53 % |

«Lenta»: una moneda se mantiene mientras siga entre las 15 mejores (o peores), así se opera mucho menos. «Un día tarde»: la misma cartera lenta, pero entrando al cierre del día siguiente.

Universo de cada momento: cada mes, los perpetuos USDT-M de Binance con más volumen el mes anterior, incluidos los que después se retiraron (su último día cuenta como cierre al último precio), sin oro, petróleo ni acciones. El rendimiento incluye el funding (el comprado paga si es positivo; el vendido cobra). Coste prudente de 0,10 %% por cada 100 %% de giro (lo que cuestan las monedas medianas en Kraken Futuros). Velas diarias de Binance. 8 variantes de cartera fijadas de antemano.

## Universos

Símbolos USDT-M con datos (incluidos los retirados): 736. Fuera por no ser cripto (oro, petróleo, acciones, fondos): 189 (AAOI, AAPL, ACN, ADBE, AGPU, ALAB, AMAT, AMC, AMD, AMZN, ANET, APLD, APP, ARM, ASML, ASTS, AVGO, AXTI, BABA, BBX, BE, BITO, BOT, BSP, BTCST, BWET, BX, BYD, BZ, CAT, CBRS, CIEN, CL, COHR, COIN, COPPER, COST, CRCL, CRDO, CRML).
- Las 20 de más volumen cada mes: pasan 227 símbolos distintos; 200 ya no cotizan (p. ej. 1000BONKUSDT, 1000FLOKIUSDT, 1000LUNCUSDT, 1000RATSUSDT, 1000SATSUSDT, 1000SHIBUSDT, 1MBABYDOGEUSDT, ACEUSDT, ACTUSDT, AGIXUSDT).
- Las 60 de más volumen cada mes: pasan 494 símbolos distintos; 464 ya no cotizan (p. ej. 0GUSDT, 1000BONKUSDT, 1000FLOKIUSDT, 1000LUNCUSDT, 1000RATSUSDT, 1000SATSUSDT, 1000SHIBUSDT, 1000XECUSDT, 1000XUSDT, 1INCHUSDT).
