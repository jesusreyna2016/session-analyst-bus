# Ventaja de las zonas cripto

Generado por `method/crypto_edge.py`. E[R] neto de comisiones (0.06 % ida y vuelta), ± 2 errores tipicos. `·` = menos de 20 resueltas: no decidir con eso.

## Plan contra control

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| plan | 410 | 45% | 140 | 64% | -0.15R ± 0.14 |
| control al azar | 410 | 52% | 105 | 68% | -0.04R ± 0.16 |

Plan menos control: -0.10R ± 0.22 · sin diferencia (ruido).

## Por grado

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| B | 300 | 49% | 93 | 67% | -0.12R ± 0.17 |
| A+ | 110 | 32% | 47 | 57% | -0.19R ± 0.28 |

## A+ con la regla del 2026-12-12 (a favor de las 24 h, sin Trend Checklist en contra, a <= 2 %)

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| no cumple | 299 | 45% | 97 | 60% | -0.23R ± 0.17 |
| cumple | 111 | 43% | 43 | 72% | +0.05R ± 0.28 |

## Por familia

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| reversion | 184 | 45% | 63 | 52% | -0.26R ± 0.24 |
| sweep | 110 | 42% | 39 | 77% | -0.05R ± 0.21 |
| continuation | 104 | 48% | 35 | 69% | -0.08R ± 0.28 |
| other | 12 | 42% | 3 | 67% | +0.21R ± 1.32 · |

## Contra el movimiento de 24 h

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| against | 198 | 37% | 65 | 55% | -0.26R ± 0.22 |
| with | 198 | 55% | 67 | 73% | -0.02R ± 0.20 |
| flat | 14 | 14% | 8 | 50% | -0.26R ± 0.73 · |

## Trend Checklist

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| sin dato | 172 | 45% | 65 | 65% | -0.12R ± 0.22 |
| favor | 121 | 49% | 42 | 67% | -0.09R ± 0.26 |
| contra | 117 | 39% | 33 | 58% | -0.27R ± 0.27 |

## 24 h + Trend Checklist

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| with · favor | 100 | 49% | 37 | 68% | -0.08R ± 0.27 |
| against · contra | 99 | 36% | 26 | 54% | -0.29R ± 0.32 |
| with · sin dato | 81 | 60% | 23 | 83% | +0.13R ± 0.33 |
| against · sin dato | 80 | 35% | 34 | 56% | -0.26R ± 0.32 |
| against · favor | 19 | 47% | 5 | 60% | -0.11R ± 0.81 · |
| with · contra | 17 | 59% | 7 | 71% | -0.18R ± 0.48 · |
| flat · sin dato | 11 | 9% | 8 | 50% | -0.26R ± 0.73 · |
| flat · favor | 2 | 50% | 0 | · | · · |
| flat · contra | 1 | 0% | 0 | · | · · |

## Distancia al precio del plan

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| < 0.5 % | 136 | 19% | 70 | 66% | -0.12R ± 0.21 |
| 1-2 % | 87 | 67% | 18 | 67% | -0.18R ± 0.33 · |
| 0.5-1 % | 81 | 41% | 26 | 58% | -0.22R ± 0.34 |
| > 3 % | 52 | 83% | 7 | 43% | -0.56R ± 0.48 · |
| 2-3 % | 32 | 72% | 7 | 57% | -0.18R ± 0.72 · |
| dentro | 22 | 0% | 12 | 75% | +0.15R ± 0.58 · |

## Corrida

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| close | 209 | 33% | 88 | 60% | -0.22R ± 0.17 |
| ny | 201 | 56% | 52 | 69% | -0.01R ± 0.25 |

## Simbolo

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| ETHUSDT | 212 | 44% | 73 | 62% | -0.23R ± 0.18 |
| BTCUSDT | 198 | 45% | 67 | 66% | -0.05R ± 0.23 |
