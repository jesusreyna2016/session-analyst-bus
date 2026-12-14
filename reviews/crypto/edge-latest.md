# Ventaja de las zonas cripto

Generado por `method/crypto_edge.py`. E[R] neto de comisiones (0.06 % ida y vuelta), ± 2 errores tipicos. `·` = menos de 20 resueltas: no decidir con eso.

## Plan contra control

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| plan | 326 | 47% | 110 | 66% | -0.14R ± 0.15 |
| control al azar | 326 | 54% | 77 | 73% | +0.00R ± 0.18 |

Plan menos control: -0.14R ± 0.23 · sin diferencia (ruido).

## Por grado

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| B | 254 | 50% | 81 | 68% | -0.13R ± 0.17 |
| A+ | 72 | 33% | 29 | 62% | -0.18R ± 0.33 |

## A+ con la regla del 2026-12-12 (a favor de las 24 h, sin Trend Checklist en contra, a <= 2 %)

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| no cumple | 247 | 45% | 82 | 61% | -0.24R ± 0.18 |
| cumple | 79 | 52% | 28 | 82% | +0.16R ± 0.29 |

## Por familia

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| reversion | 143 | 44% | 50 | 56% | -0.20R ± 0.27 |
| sweep | 100 | 44% | 36 | 78% | -0.05R ± 0.22 |
| continuation | 73 | 55% | 22 | 73% | -0.14R ± 0.27 |
| other | 10 | 50% | 2 | 50% | -0.26R ± 1.61 · |

## Contra el movimiento de 24 h

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| against | 158 | 38% | 51 | 57% | -0.27R ± 0.24 |
| with | 154 | 58% | 51 | 78% | +0.01R ± 0.20 |
| flat | 14 | 14% | 8 | 50% | -0.26R ± 0.73 · |

## Trend Checklist

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| sin dato | 144 | 44% | 56 | 66% | -0.11R ± 0.24 |
| favor | 91 | 58% | 29 | 72% | -0.09R ± 0.24 |
| contra | 91 | 38% | 25 | 60% | -0.25R ± 0.31 |

## 24 h + Trend Checklist

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| against · contra | 78 | 37% | 19 | 58% | -0.25R ± 0.38 · |
| with · favor | 75 | 59% | 26 | 73% | -0.10R ± 0.25 |
| with · sin dato | 67 | 60% | 19 | 89% | +0.24R ± 0.35 · |
| against · sin dato | 66 | 35% | 29 | 55% | -0.31R ± 0.34 |
| against · favor | 14 | 57% | 3 | 67% | -0.08R ± 1.00 · |
| with · contra | 12 | 50% | 6 | 67% | -0.27R ± 0.53 · |
| flat · sin dato | 11 | 9% | 8 | 50% | -0.26R ± 0.73 · |
| flat · favor | 2 | 50% | 0 | · | · · |
| flat · contra | 1 | 0% | 0 | · | · · |

## Distancia al precio del plan

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| < 0.5 % | 110 | 23% | 54 | 67% | -0.16R ± 0.22 |
| 1-2 % | 67 | 69% | 15 | 73% | -0.11R ± 0.33 · |
| 0.5-1 % | 58 | 45% | 18 | 72% | -0.06R ± 0.38 · |
| > 3 % | 47 | 81% | 7 | 43% | -0.56R ± 0.48 · |
| 2-3 % | 25 | 68% | 6 | 50% | -0.26R ± 0.83 · |
| dentro | 19 | 0% | 10 | 70% | +0.12R ± 0.70 · |

## Corrida

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| close | 165 | 36% | 69 | 62% | -0.25R ± 0.18 |
| ny | 161 | 58% | 41 | 73% | +0.04R ± 0.28 |

## Simbolo

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| ETHUSDT | 170 | 46% | 58 | 64% | -0.21R ± 0.20 |
| BTCUSDT | 156 | 47% | 52 | 69% | -0.06R ± 0.24 |
