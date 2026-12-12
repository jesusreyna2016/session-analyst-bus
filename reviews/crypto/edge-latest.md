# Ventaja de las zonas cripto

Generado por `method/crypto_edge.py`. E[R] neto de comisiones (0.06 % ida y vuelta), ± 2 errores tipicos. `·` = menos de 20 resueltas: no decidir con eso.

## Plan contra control

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| plan | 302 | 47% | 103 | 66% | -0.16R ± 0.15 |
| control al azar | 302 | 53% | 72 | 71% | -0.01R ± 0.19 |

Plan menos control: -0.15R ± 0.24 · sin diferencia (ruido).

## Por grado

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| B | 240 | 50% | 78 | 69% | -0.13R ± 0.16 |
| A+ | 62 | 35% | 25 | 56% | -0.24R ± 0.38 |

## A+ con la regla del 2026-12-12 (a favor de las 24 h, sin Trend Checklist en contra, a <= 2 %)

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| no cumple | 231 | 45% | 78 | 62% | -0.23R ± 0.18 |
| cumple | 71 | 51% | 25 | 80% | +0.06R ± 0.26 |

## Por familia

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| reversion | 127 | 44% | 46 | 57% | -0.23R ± 0.26 |
| sweep | 98 | 44% | 36 | 78% | -0.05R ± 0.22 |
| continuation | 67 | 55% | 19 | 68% | -0.18R ± 0.31 · |
| other | 10 | 50% | 2 | 50% | -0.26R ± 1.61 · |

## Contra el movimiento de 24 h

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| against | 146 | 40% | 47 | 57% | -0.25R ± 0.25 |
| with | 142 | 57% | 48 | 77% | -0.05R ± 0.18 |
| flat | 14 | 14% | 8 | 50% | -0.26R ± 0.73 · |

## Trend Checklist

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| sin dato | 128 | 45% | 49 | 65% | -0.15R ± 0.24 |
| favor | 87 | 56% | 29 | 72% | -0.09R ± 0.24 |
| contra | 87 | 39% | 25 | 60% | -0.25R ± 0.31 |

## 24 h + Trend Checklist

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| against · contra | 74 | 38% | 19 | 58% | -0.25R ± 0.38 · |
| with · favor | 71 | 56% | 26 | 73% | -0.10R ± 0.25 |
| with · sin dato | 59 | 59% | 16 | 88% | +0.11R ± 0.28 · |
| against · sin dato | 58 | 38% | 25 | 56% | -0.28R ± 0.37 |
| against · favor | 14 | 57% | 3 | 67% | -0.08R ± 1.00 · |
| with · contra | 12 | 50% | 6 | 67% | -0.27R ± 0.53 · |
| flat · sin dato | 11 | 9% | 8 | 50% | -0.26R ± 0.73 · |
| flat · favor | 2 | 50% | 0 | · | · · |
| flat · contra | 1 | 0% | 0 | · | · · |

## Distancia al precio del plan

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| < 0.5 % | 100 | 23% | 49 | 65% | -0.21R ± 0.20 |
| 1-2 % | 61 | 69% | 14 | 71% | -0.13R ± 0.35 · |
| 0.5-1 % | 54 | 46% | 17 | 76% | +0.01R ± 0.37 · |
| > 3 % | 45 | 80% | 7 | 43% | -0.56R ± 0.48 · |
| 2-3 % | 23 | 65% | 6 | 50% | -0.26R ± 0.83 · |
| dentro | 19 | 0% | 10 | 70% | +0.12R ± 0.70 · |

## Corrida

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| close | 153 | 35% | 65 | 63% | -0.23R ± 0.18 |
| ny | 149 | 58% | 38 | 71% | -0.03R ± 0.27 |

## Simbolo

| | zonas | sin tocar | resueltas | acierto | E[R] neto |
|---|---|---|---|---|---|
| ETHUSDT | 158 | 46% | 55 | 64% | -0.21R ± 0.21 |
| BTCUSDT | 144 | 47% | 48 | 69% | -0.10R ± 0.23 |
