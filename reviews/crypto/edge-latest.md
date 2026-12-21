# Ventaja de las zonas cripto

Generado por `method/crypto_edge.py`. E[R] neto de comisiones (0.06 % ida y vuelta), ± 2 errores tipicos. `·` = menos de 20 resueltas: no decidir con eso.

## Plan contra control

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| plan | 354 | 46% | 120 | 66% | -0.14R ± 0.15 |
| control al azar | 354 | 54% | 88 | 72% | -0.01R ± 0.17 |

Plan menos control: -0.13R ± 0.23 · sin diferencia (ruido).

## Por grado

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| B | 268 | 50% | 85 | 67% | -0.13R ± 0.17 |
| A+ | 86 | 34% | 35 | 63% | -0.15R ± 0.31 |

## A+ con la regla del 2026-12-12 (a favor de las 24 h, sin Trend Checklist en contra, a <= 2 %)

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| no cumple | 264 | 45% | 86 | 60% | -0.24R ± 0.17 |
| cumple | 90 | 49% | 34 | 79% | +0.13R ± 0.29 |

## Por familia

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| reversion | 154 | 44% | 53 | 55% | -0.23R ± 0.26 |
| sweep | 104 | 43% | 37 | 76% | -0.08R ± 0.22 |
| continuation | 84 | 54% | 27 | 74% | -0.07R ± 0.29 |
| other | 12 | 42% | 3 | 67% | +0.21R ± 1.32 · |

## Contra el movimiento de 24 h

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| against | 172 | 37% | 55 | 56% | -0.27R ± 0.23 |
| with | 168 | 57% | 57 | 77% | +0.01R ± 0.20 |
| flat | 14 | 14% | 8 | 50% | -0.26R ± 0.73 · |

## Trend Checklist

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| sin dato | 152 | 44% | 59 | 66% | -0.11R ± 0.24 |
| favor | 101 | 55% | 33 | 73% | -0.05R ± 0.26 |
| contra | 101 | 39% | 28 | 57% | -0.30R ± 0.29 |

## 24 h + Trend Checklist

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| against · contra | 87 | 37% | 22 | 55% | -0.31R ± 0.34 |
| with · favor | 84 | 56% | 30 | 73% | -0.05R ± 0.28 |
| with · sin dato | 71 | 59% | 21 | 86% | +0.17R ± 0.34 |
| against · sin dato | 70 | 34% | 30 | 57% | -0.26R ± 0.34 |
| against · favor | 15 | 53% | 3 | 67% | -0.08R ± 1.00 · |
| with · contra | 13 | 54% | 6 | 67% | -0.27R ± 0.53 · |
| flat · sin dato | 11 | 9% | 8 | 50% | -0.26R ± 0.73 · |
| flat · favor | 2 | 50% | 0 | · | · · |
| flat · contra | 1 | 0% | 0 | · | · · |

## Distancia al precio del plan

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| < 0.5 % | 120 | 21% | 60 | 67% | -0.14R ± 0.22 |
| 1-2 % | 76 | 70% | 16 | 69% | -0.17R ± 0.33 · |
| 0.5-1 % | 62 | 42% | 20 | 70% | -0.05R ± 0.38 |
| > 3 % | 48 | 81% | 7 | 43% | -0.56R ± 0.48 · |
| 2-3 % | 27 | 70% | 6 | 50% | -0.26R ± 0.83 · |
| dentro | 21 | 0% | 11 | 73% | +0.11R ± 0.63 · |

## Corrida

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| close | 181 | 34% | 78 | 62% | -0.23R ± 0.18 |
| ny | 173 | 58% | 42 | 74% | +0.04R ± 0.27 |

## Simbolo

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| ETHUSDT | 184 | 46% | 63 | 62% | -0.25R ± 0.19 |
| BTCUSDT | 170 | 46% | 57 | 70% | -0.01R ± 0.24 |
