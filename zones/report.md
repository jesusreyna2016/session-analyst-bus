# Zonas de Mi Mesa · reporte del agente

Generado 2026-12-18T02:33:39Z · pesos `v1` · en prueba `s1`

40 dias · 15101 zonas · 1868 armadas (1445 resueltas, 423 abiertas) · 2000 trades de Mi Mesa.

`·` = muestra menor a 20: no sacar conclusiones. Acierto con intervalo 95% (Wilson). E[R] = R promedio por setup.

## Setups armados (gatillo de 5 min)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| Todos | 1445 | 66% (64%–69%) | 0.695 | 3.07 |
| Ultimos dias (desde 2026-12-04) | 649 | 66% (62%–69%) | 0.68 | 2.97 |
| Tocadas que NUNCA se armaron | 1422 | 63% (60%–66%) | 0.547 | 2.48 |

### Por grado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A | 804 | 65% (62%–68%) | 0.647 | 2.86 |
| A+ | 151 | 64% (56%–71%) | 0.617 | 2.69 |
| B | 490 | 69% (65%–73%) | 0.8 | 3.58 |

### Por mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BTCUSDT | 222 | 65% (58%–71%) | 0.659 | 2.88 |
| CL | 93 | 75% (66%–83%) | 0.925 | 4.74 |
| ES | 197 | 72% (65%–78%) | 0.827 | 3.96 |
| ETHUSDT | 363 | 62% (57%–67%) | 0.577 | 2.52 |
| GC | 156 | 70% (62%–76%) | 0.761 | 3.53 |
| NQ | 296 | 62% (57%–68%) | 0.596 | 2.59 |
| YM | 118 | 71% (62%–79%) | 0.89 | 4.09 |

### Por lado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| long | 566 | 66% (62%–69%) | 0.678 | 2.97 |
| short | 879 | 67% (64%–70%) | 0.707 | 3.13 |

### Por direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| a favor | 757 | 64% (61%–68%) | 0.64 | 2.8 |
| contra | 82 | 74% (64%–83%) | 0.95 | 4.71 |
| neutral | 606 | 68% (64%–71%) | 0.731 | 3.26 |

### Por regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| CHOP | 6 · | 50% (19%–81%) | 0.215 | 1.43 |
| sin dato | 1434 | 66% (64%–69%) | 0.696 | 3.07 |

### Por regimen grafico

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 368 | 64% (59%–69%) | 0.614 | 2.71 |
| BULL | 331 | 68% (62%–72%) | 0.809 | 3.5 |
| CHOP | 112 | 74% (65%–81%) | 0.904 | 4.49 |
| MIXED | 184 | 66% (59%–72%) | 0.666 | 2.94 |
| sin dato | 450 | 66% (61%–70%) | 0.639 | 2.86 |

### Por sesion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| asia | 573 | 66% (62%–69%) | 0.685 | 2.99 |
| london | 400 | 67% (62%–72%) | 0.735 | 3.24 |
| ny | 406 | 68% (64%–73%) | 0.727 | 3.31 |
| off | 66 | 55% (43%–66%) | 0.358 | 1.79 |

### Por grado x regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| A · CHOP | 4 · | 25% (5%–70%) | -0.495 | 0.34 |
| A · sin dato | 795 | 65% (62%–69%) | 0.65 | 2.88 |
| A+ · sin dato | 151 | 64% (56%–71%) | 0.617 | 2.69 |
| B · CHOP | 2 · | 100% (34%–100%) | 1.635 | 99.0 |
| B · sin dato | 488 | 69% (65%–73%) | 0.796 | 3.56 |

### Por grado x direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · a favor | 496 | 66% (61%–70%) | 0.652 | 2.89 |
| A · neutral | 308 | 65% (60%–70%) | 0.637 | 2.82 |
| A+ · a favor | 150 | 64% (56%–71%) | 0.628 | 2.74 |
| A+ · neutral | 1 · | 0% (0%–79%) | -1.0 | – |
| B · a favor | 111 | 60% (51%–69%) | 0.599 | 2.51 |
| B · contra | 82 | 74% (64%–83%) | 0.95 | 4.71 |
| B · neutral | 297 | 71% (65%–76%) | 0.833 | 3.84 |

### Por grado x mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BTCUSDT | 118 | 63% (54%–71%) | 0.587 | 2.57 |
| A · CL | 57 | 72% (59%–82%) | 0.747 | 3.66 |
| A · ES | 100 | 73% (64%–81%) | 0.844 | 4.12 |
| A · ETHUSDT | 215 | 65% (58%–71%) | 0.633 | 2.81 |
| A · GC | 91 | 67% (57%–76%) | 0.677 | 3.05 |
| A · NQ | 159 | 56% (48%–64%) | 0.391 | 1.89 |
| A · YM | 64 | 73% (62%–83%) | 0.998 | 4.76 |
| A+ · BTCUSDT | 23 | 61% (41%–78%) | 0.507 | 2.29 |
| A+ · CL | 14 · | 86% (60%–96%) | 1.497 | 11.48 |
| A+ · ES | 23 | 65% (45%–81%) | 0.526 | 2.51 |
| A+ · ETHUSDT | 29 | 45% (28%–62%) | 0.173 | 1.31 |
| A+ · GC | 16 · | 50% (28%–72%) | 0.358 | 1.72 |
| A+ · NQ | 34 | 76% (60%–88%) | 0.857 | 4.64 |
| A+ · YM | 12 · | 67% (39%–86%) | 0.719 | 3.16 |
| B · BTCUSDT | 81 | 69% (58%–78%) | 0.809 | 3.62 |
| B · CL | 22 | 77% (57%–90%) | 1.023 | 5.5 |
| B · ES | 74 | 73% (62%–82%) | 0.897 | 4.32 |
| B · ETHUSDT | 119 | 60% (52%–69%) | 0.574 | 2.45 |
| B · GC | 49 | 82% (69%–90%) | 1.049 | 6.71 |
| B · NQ | 103 | 68% (58%–76%) | 0.827 | 3.58 |
| B · YM | 42 | 69% (54%–81%) | 0.775 | 3.51 |

### Por chop

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 50-61.8 | 484 | 66% (61%–70%) | 0.655 | 2.91 |
| <50 tendencia | 797 | 66% (62%–69%) | 0.696 | 3.03 |
| >=61.8 lateral | 164 | 71% (64%–78%) | 0.815 | 3.84 |

### Por estirado (ATR del VWAP)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1-2 | 313 | 66% (61%–72%) | 0.612 | 2.82 |
| <1 | 391 | 66% (61%–70%) | 0.608 | 2.79 |
| >=2 | 741 | 66% (63%–70%) | 0.777 | 3.32 |

### Por R hasta TP1

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1.5-2.5R | 545 | 65% (61%–69%) | 0.861 | 3.46 |
| <1.5R | 772 | 68% (65%–72%) | 0.477 | 2.51 |
| >=2.5R | 128 | 60% (52%–68%) | 1.307 | 4.28 |

### Por distancia al crearse (ATR)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 2-6 | 16 · | 69% (44%–86%) | 0.593 | 2.9 |
| <2 | 1425 | 66% (64%–69%) | 0.693 | 3.06 |
| >=6 | 4 · | 75% (30%–95%) | 1.815 | 8.26 |

## Confluencias: acierto con y sin cada nivel

| nivel | n con | acierto con | acierto sin | diferencia |
|---|---|---|---|---|
| val | 179 | 78% | 65% | +14 pts |
| pml | 31 | 77% | 66% | +11 pts |
| pdMid | 151 | 76% | 65% | +10 pts |
| mOpen | 57 | 74% | 66% | +8 pts |
| f4h | 199 | 71% | 66% | +5 pts |
| sh5 | 422 | 70% | 65% | +5 pts |
| pwh | 45 | 71% | 66% | +5 pts |
| loL | 213 | 70% | 66% | +5 pts |
| f15m | 703 | 69% | 64% | +4 pts |
| pdc | 251 | 70% | 66% | +4 pts |
| onh | 262 | 69% | 66% | +3 pts |
| tdo | 279 | 68% | 66% | +3 pts |
| wo | 96 | 69% | 66% | +3 pts |
| sh1h | 124 | 68% | 66% | +2 pts |
| ibh | 168 | 68% | 66% | +2 pts |
| ema50h | 167 | 68% | 66% | +2 pts |
| vwap | 335 | 67% | 66% | +1 pts |
| loH | 222 | 67% | 66% | +0 pts |
| poc | 180 | 67% | 66% | +0 pts |
| gz | 72 | 67% | 66% | +0 pts |
| ibl | 177 | 66% | 66% | 0 pts |
| dvah | 360 | 66% | 66% | 0 pts |
| f5m | 759 | 66% | 67% | -1 pts |
| vah | 156 | 65% | 67% | -2 pts |
| vwapUp | 350 | 65% | 67% | -2 pts |
| sl5 | 334 | 65% | 67% | -2 pts |
| f1h | 411 | 65% | 67% | -2 pts |
| ema200 | 272 | 64% | 67% | -2 pts |
| dval | 294 | 64% | 67% | -3 pts |
| vwapDn | 310 | 64% | 67% | -3 pts |
| onl | 172 | 62% | 67% | -5 pts |
| asL | 177 | 62% | 67% | -5 pts |
| pdh | 124 | 61% | 67% | -6 pts |
| pdl | 139 | 61% | 67% | -6 pts |
| dpoc | 434 | 62% | 68% | -7 pts |
| sl4h | 96 | 59% | 67% | -8 pts |
| sl1h | 126 | 59% | 67% | -8 pts |
| sh4h | 59 | 56% | 67% | -11 pts |
| pwl | 65 | 55% | 67% | -12 pts |
| asH | 256 | 66% | 66% | 0 pts |
| do | 241 | 66% | 66% | 0 pts |

## Excursion

Perdedoras: se movieron a favor 0.74R en promedio; 146 de 486 llegaron a +1R antes del stop. Ganadoras: en contra 0.26R en promedio (n 959).

## Pesos activos vs en prueba (politica: tomar desde la calificacion)

| desde | activos n | activos acierto | activos E[R] | prueba n | prueba acierto | prueba E[R] |
|---|---|---|---|---|---|---|
| A+ | 151 | 64% | 0.617 | 149 | 62% | 0.684 |
| A | 955 | 65% | 0.642 | 902 | 65% | 0.646 |
| B | 1445 | 66% | 0.695 | 1402 | 66% | 0.699 |

## Experimentos

- **z-2026-11-16-rrmin** (shadow): Las zonas con R a TP1 corto (<1.5R) friegan el E[R] aunque ganan casi igual de seguido que las de R medio (67% vs 68% en vivo, n 75/62): 1.5-2.5R deja +0.88R y <1.5R solo +0.45R. Subir rrMin filtra esos setups chicos antes de calificar. · veredicto: igual

## Tus trades contra las zonas

| | n | acierto | E[R] | R total | PF |
|---|---|---|---|---|---|
| todos | 1001 | 18% | -1.048 | -1049.15 | 0.14 |
| en zona | 255 | 12% | -0.957 | -244.07 | 0.1 |
| fuera de zona | 746 | 20% | -1.079 | -805.08 | 0.15 |
| en zona con ficha | 0 | – | – | 0 | – |
| en zona sin ficha (por precio) | 146 | 17% | -0.771 | -112.5 | 0.16 |
| antes del gatillo | 1 | 100% | 0.98 | 0.98 | – |
| despues del gatillo | 21 | 10% | -0.965 | -20.26 | 0.09 |
| zona que nunca se armo | 233 | 12% | -0.965 | -224.79 | 0.09 |

| zona del trade | n | acierto | E[R] |
|---|---|---|---|
| A+ | 94 | 13% | -0.853 |
| A | 109 | 14% | -0.789 |
| B | 52 | 8% | -1.5 |

Ejecucion (69 trades con zona resuelta): la zona gano y tu perdiste 22 veces; la zona perdio y tu ganaste 9. Tu R menos el R de la zona, en promedio: -0.62.

## Vivo: entrada ejecutable (orden limite)

Las zonas del vivo repasadas sobre las velas de 5 min del bus (2157 tocadas y resueltas medidas, sin medir: sin velas en el bus 710). Limite en la entrada de la zona, puesta desde la vela del toque hasta la que resuelve la zona; sale en TP1 o al cierre que invalida (regla `rl` del historico). 'atraviesa' = el precio paso mas alla de la entrada; 'toca' = llego a ella. 'bracket' = stop y TP1 como ordenes reales (mecha al stop = -1R, stop y TP1 en la misma vela = stop). '+ BE a +1R' = el mismo bracket con el stop a la entrada en cuanto el precio toca +1R (desde la vela siguiente al llenado). 'parcial 1/2 en +1R + BE' = el plan de salida de Jesus (trader-profile.exitPlan): cobra la mitad en +1R si llega antes que TP1 y el resto va a BE hasta TP1. Llenado = de las zonas elegibles, en cuantas se lleno la orden; acierto y E[R] solo de las llenadas.

| | elegibles | llenado | n | acierto | E[R] | PF |
|---|---|---|---|---|---|---|
| limite, armadas (atraviesa) | 1083 | 74% | 802 | 60% (57%–64%) | 0.302 | 1.53 |
| limite, armadas (toca, regla del historico) | 1083 | 75% | 811 | 61% (57%–64%) | 0.313 | 1.55 |
| limite, armadas, bracket stop/TP1 | 1083 | 74% | 802 | 54% (50%–57%) | 0.326 | 1.73 |
| limite, armadas, bracket + BE a +1R | 1083 | 74% | 802 | 48% (45%–52%) | 0.308 | 1.85 |
| limite, armadas, parcial 1/2 en +1R + BE | 1083 | 74% | 802 | 62% (59%–66%) | 0.298 | 1.83 |
| limite, todas las tocadas (atraviesa) | 2157 | 74% | 1591 | 57% (54%–59%) | 0.193 | 1.32 |
| gatillo (cierre de la vela de 5 min) | 1083 | 97% | 1052 | 64% (61%–67%) | -0.015 | 0.96 |

| grado | elegibles | limite llenado | limite n | limite acierto (IC 95%) | limite E[R] | bracket E[R] | gatillo n | gatillo E[R] | historico limite E[R] (armadas) |
|---|---|---|---|---|---|---|---|---|---|
| A+ | 110 | 76% | 83 | 57% (46%–67%) | 0.117 | 0.31 | 106 | -0.146 | 0.141 (n 507) |
| A | 613 | 73% | 446 | 58% (54%–63%) | 0.236 | 0.28 | 593 | -0.058 | 0.254 (n 1767) |
| B | 360 | 76% | 273 | 65% (59%–70%) | 0.466 | 0.405 | 353 | 0.098 | 0.224 (n 1100) |

## Historico (backtest)

El mismo motor sobre las velas de 5 min del bus, 2026-09-10 a 2026-12-13 (94 dias): 6881 zonas tocadas, 4126 armadas, 3911 resueltas. TWAP y perfil por tiempo (sin volumen), sin regimen ni VIX, grafico de 5 min con velas cerradas.
E[R] **real**: entrando al cierre de la vela del gatillo y saliendo en TP1 o al cierre que invalida. Sirve para proponer experimentos; el vivo es el que confirma.

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| Todos (R real) | 3911 | 63% (62%–64%) | -0.131 | 0.73 |
| Todos (R teorico, entrada de la zona) | 3911 | 63% (62%–64%) | 0.593 | 2.6 |
| Tocadas que NUNCA se armaron | 2639 | 49% (47%–51%) | 0.195 | 1.38 |

### Historico: como entrar (R real)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| gatillo (cierre de la vela de 5 min) | 3911 | 61% (59%–62%) | -0.131 | 0.73 |
| limite en la entrada, todas las tocadas | 5629 | 50% (49%–52%) | 0.015 | 1.02 |
| limite en la entrada, solo las que se armaron | 3374 | 57% (55%–59%) | 0.228 | 1.37 |
| limite en la entrada, las que NUNCA se armaron | 2255 | 40% (38%–42%) | -0.303 | 0.66 |
| gatillo y luego limite si regresa a la entrada | 2561 | 44% (42%–45%) | -0.174 | 0.79 |

Gatillo + regreso a la entrada: el precio volvio a la entrada en 66% de las 3911 armadas (las demas se pierden: no hay trade).

| grado | gatillo n | gatillo E[R] | limite n | limite acierto | limite E[R] |
|---|---|---|---|---|---|
| A+ | 590 | -0.153 | 782 | 46% | -0.08 |
| A | 2020 | -0.097 | 2846 | 51% | 0.032 |
| B | 1301 | -0.174 | 2001 | 51% | 0.028 |

### Historico por grado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A | 2020 | 63% (61%–65%) | -0.097 | 0.79 |
| A+ | 590 | 60% (56%–64%) | -0.153 | 0.7 |
| B | 1301 | 64% (61%–66%) | -0.174 | 0.65 |

### Historico por mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BTCUSDT | 833 | 60% (57%–64%) | -0.164 | 0.69 |
| ES | 741 | 64% (60%–67%) | -0.136 | 0.71 |
| ETHUSDT | 899 | 62% (59%–66%) | -0.128 | 0.74 |
| GC | 739 | 63% (59%–66%) | -0.147 | 0.69 |
| NQ | 699 | 66% (62%–69%) | -0.073 | 0.83 |

### Historico por lado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| long | 1800 | 60% (57%–62%) | -0.174 | 0.67 |
| short | 2111 | 66% (64%–68%) | -0.095 | 0.79 |

### Historico por direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| a favor | 2220 | 62% (60%–64%) | -0.122 | 0.75 |
| contra | 320 | 69% (64%–74%) | -0.132 | 0.66 |
| neutral | 1371 | 63% (60%–66%) | -0.145 | 0.7 |

### Historico por regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| sin dato | 3911 | 63% (62%–64%) | -0.131 | 0.73 |

### Historico por regimen grafico

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| sin dato | 3911 | 63% (62%–64%) | -0.131 | 0.73 |

### Historico por sesion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| asia | 1488 | 63% (61%–66%) | -0.126 | 0.73 |
| london | 1044 | 64% (62%–67%) | -0.119 | 0.75 |
| ny | 1211 | 62% (59%–64%) | -0.139 | 0.71 |
| off | 168 | 60% (52%–67%) | -0.199 | 0.66 |

### Historico por grado x regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · sin dato | 2020 | 63% (61%–65%) | -0.097 | 0.79 |
| A+ · sin dato | 590 | 60% (56%–64%) | -0.153 | 0.7 |
| B · sin dato | 1301 | 64% (61%–66%) | -0.174 | 0.65 |

### Historico por grado x direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · a favor | 1358 | 62% (60%–65%) | -0.106 | 0.78 |
| A · contra | 3 · | 100% (44%–100%) | 0.277 | 99.0 |
| A · neutral | 659 | 65% (61%–68%) | -0.081 | 0.82 |
| A+ · a favor | 588 | 61% (57%–65%) | -0.145 | 0.71 |
| A+ · neutral | 2 · | 0% (0%–66%) | -2.515 | – |
| B · a favor | 274 | 63% (57%–69%) | -0.155 | 0.71 |
| B · contra | 317 | 68% (63%–73%) | -0.136 | 0.65 |
| B · neutral | 710 | 62% (58%–65%) | -0.198 | 0.62 |

### Historico por grado x mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BTCUSDT | 461 | 60% (56%–65%) | -0.124 | 0.75 |
| A · ES | 340 | 64% (58%–68%) | -0.127 | 0.73 |
| A · ETHUSDT | 481 | 63% (59%–67%) | -0.079 | 0.83 |
| A · GC | 374 | 65% (60%–70%) | -0.078 | 0.83 |
| A · NQ | 364 | 65% (60%–70%) | -0.079 | 0.83 |
| A+ · BTCUSDT | 95 | 58% (48%–67%) | -0.2 | 0.65 |
| A+ · ES | 129 | 60% (52%–68%) | -0.171 | 0.64 |
| A+ · ETHUSDT | 111 | 51% (42%–60%) | -0.327 | 0.48 |
| A+ · GC | 124 | 61% (52%–69%) | -0.133 | 0.72 |
| A+ · NQ | 131 | 70% (61%–77%) | 0.028 | 1.07 |
| B · BTCUSDT | 277 | 61% (55%–67%) | -0.217 | 0.61 |
| B · ES | 272 | 66% (60%–72%) | -0.132 | 0.72 |
| B · ETHUSDT | 307 | 65% (60%–70%) | -0.133 | 0.72 |
| B · GC | 241 | 60% (54%–66%) | -0.261 | 0.49 |
| B · NQ | 204 | 65% (58%–71%) | -0.127 | 0.71 |

### Historico por chop

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 50-61.8 | 1298 | 61% (59%–64%) | -0.172 | 0.66 |
| <50 tendencia | 2282 | 63% (61%–65%) | -0.121 | 0.75 |
| >=61.8 lateral | 331 | 67% (62%–72%) | -0.041 | 0.91 |

### Historico por estirado (ATR del VWAP)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1-2 | 731 | 61% (58%–65%) | -0.196 | 0.61 |
| <1 | 1022 | 64% (60%–66%) | -0.113 | 0.76 |
| >=2 | 2158 | 63% (61%–65%) | -0.117 | 0.75 |

### Historico por R hasta TP1

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1.5-2.5R | 1450 | 61% (59%–64%) | -0.116 | 0.77 |
| <1.5R | 2158 | 65% (62%–66%) | -0.147 | 0.68 |
| >=2.5R | 303 | 60% (55%–65%) | -0.092 | 0.83 |

### Historico por distancia al crearse (ATR)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 2-6 | 64 | 61% (49%–72%) | -0.248 | 0.5 |
| <2 | 3833 | 63% (61%–64%) | -0.13 | 0.73 |
| >=6 | 14 · | 79% (52%–92%) | 0.046 | 1.16 |

### Historico: confluencias

| nivel | n con | acierto con | acierto sin | diferencia |
|---|---|---|---|---|
| mOpen | 159 | 70% | 63% | +7 pts |
| pwl | 179 | 70% | 63% | +7 pts |
| loH | 567 | 68% | 62% | +6 pts |
| pwh | 79 | 67% | 63% | +4 pts |
| pml | 98 | 66% | 63% | +3 pts |
| vah | 372 | 66% | 63% | +3 pts |
| ibl | 536 | 66% | 63% | +3 pts |
| ibh | 461 | 66% | 63% | +3 pts |
| loL | 591 | 65% | 63% | +3 pts |
| f15m | 2047 | 64% | 62% | +3 pts |
| onl | 620 | 65% | 63% | +3 pts |
| pmh | 32 | 66% | 63% | +3 pts |
| poc | 434 | 65% | 63% | +2 pts |
| val | 451 | 65% | 63% | +2 pts |
| pdMid | 393 | 65% | 63% | +2 pts |
| ema200 | 757 | 65% | 63% | +2 pts |
| sl1h | 400 | 65% | 63% | +2 pts |
| f1h | 1128 | 64% | 62% | +2 pts |
| do | 774 | 64% | 63% | +2 pts |
| vwap | 962 | 64% | 63% | +2 pts |
| dvah | 864 | 64% | 63% | +1 pts |
| asL | 643 | 64% | 63% | +1 pts |
| onh | 608 | 64% | 63% | +1 pts |
| pdc | 789 | 64% | 63% | +1 pts |
| tdo | 687 | 64% | 63% | +1 pts |
| sh5 | 1063 | 63% | 63% | +0 pts |
| vwapUp | 894 | 63% | 63% | +0 pts |
| dval | 916 | 63% | 63% | +0 pts |
| wo | 260 | 63% | 63% | 0 pts |
| asH | 625 | 62% | 63% | -1 pts |
| f5m | 2624 | 62% | 64% | -1 pts |
| sh4h | 223 | 61% | 63% | -2 pts |
| vwapDn | 919 | 61% | 64% | -2 pts |
| pdh | 380 | 61% | 63% | -2 pts |
| sh1h | 372 | 61% | 63% | -2 pts |
| ema50h | 510 | 61% | 63% | -2 pts |
| f4h | 570 | 61% | 63% | -2 pts |
| pdl | 385 | 60% | 63% | -3 pts |
| sl5 | 1009 | 61% | 64% | -3 pts |
| dpoc | 1035 | 60% | 64% | -4 pts |
| sl4h | 286 | 59% | 63% | -4 pts |
| gz | 260 | 57% | 63% | -6 pts |

Excursion historica: perdedoras a favor 1.01R en promedio, 662 de 1447 llegaron a +1R antes del stop; ganadoras en contra 0.26R (n 2464).
