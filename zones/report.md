# Zonas de Mi Mesa · reporte del agente

Generado 2026-12-20T02:33:53Z · pesos `v1` · en prueba `s1`

42 dias · 15731 zonas · 1933 armadas (1496 resueltas, 437 abiertas) · 2000 trades de Mi Mesa.

`·` = muestra menor a 20: no sacar conclusiones. Acierto con intervalo 95% (Wilson). E[R] = R promedio por setup.

## Setups armados (gatillo de 5 min)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| Todos | 1496 | 67% (64%–69%) | 0.698 | 3.09 |
| Ultimos dias (desde 2026-12-06) | 619 | 67% (63%–70%) | 0.716 | 3.16 |
| Tocadas que NUNCA se armaron | 1473 | 63% (61%–66%) | 0.551 | 2.49 |

### Por grado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A | 824 | 66% (62%–69%) | 0.653 | 2.89 |
| A+ | 155 | 63% (55%–70%) | 0.616 | 2.68 |
| B | 517 | 69% (65%–73%) | 0.795 | 3.59 |

### Por mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BTCUSDT | 230 | 66% (60%–72%) | 0.696 | 3.05 |
| CL | 101 | 76% (67%–84%) | 0.941 | 4.96 |
| ES | 200 | 72% (65%–78%) | 0.82 | 3.93 |
| ETHUSDT | 381 | 61% (56%–66%) | 0.557 | 2.44 |
| GC | 156 | 70% (62%–76%) | 0.761 | 3.53 |
| NQ | 306 | 63% (57%–68%) | 0.596 | 2.6 |
| YM | 122 | 72% (64%–79%) | 0.924 | 4.32 |

### Por lado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| long | 600 | 65% (61%–69%) | 0.666 | 2.92 |
| short | 896 | 67% (64%–70%) | 0.72 | 3.21 |

### Por direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| a favor | 771 | 65% (61%–68%) | 0.641 | 2.81 |
| contra | 84 | 75% (65%–83%) | 0.955 | 4.82 |
| neutral | 641 | 68% (64%–71%) | 0.733 | 3.28 |

### Por regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| CHOP | 6 · | 50% (19%–81%) | 0.215 | 1.43 |
| sin dato | 1485 | 67% (64%–69%) | 0.699 | 3.09 |

### Por regimen grafico

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 373 | 64% (59%–69%) | 0.621 | 2.74 |
| BULL | 364 | 68% (63%–72%) | 0.796 | 3.48 |
| CHOP | 117 | 74% (66%–81%) | 0.908 | 4.54 |
| MIXED | 192 | 66% (59%–72%) | 0.676 | 3.0 |
| sin dato | 450 | 66% (61%–70%) | 0.639 | 2.86 |

### Por sesion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| asia | 592 | 65% (62%–69%) | 0.673 | 2.94 |
| london | 418 | 68% (63%–72%) | 0.743 | 3.3 |
| ny | 419 | 69% (65%–73%) | 0.747 | 3.43 |
| off | 67 | 54% (42%–65%) | 0.338 | 1.73 |

### Por grado x regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| A · CHOP | 4 · | 25% (5%–70%) | -0.495 | 0.34 |
| A · sin dato | 815 | 66% (62%–69%) | 0.656 | 2.91 |
| A+ · sin dato | 155 | 63% (55%–70%) | 0.616 | 2.68 |
| B · CHOP | 2 · | 100% (34%–100%) | 1.635 | 99.0 |
| B · sin dato | 515 | 69% (65%–73%) | 0.792 | 3.57 |

### Por grado x direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · a favor | 502 | 66% (62%–70%) | 0.658 | 2.92 |
| A · neutral | 322 | 65% (60%–70%) | 0.644 | 2.85 |
| A+ · a favor | 153 | 63% (56%–71%) | 0.611 | 2.67 |
| A+ · neutral | 2 · | 50% (10%–90%) | 1.0 | 3.0 |
| B · a favor | 116 | 61% (52%–70%) | 0.607 | 2.56 |
| B · contra | 84 | 75% (65%–83%) | 0.955 | 4.82 |
| B · neutral | 317 | 71% (65%–75%) | 0.822 | 3.8 |

### Por grado x mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BTCUSDT | 122 | 64% (55%–72%) | 0.629 | 2.74 |
| A · CL | 62 | 73% (60%–82%) | 0.758 | 3.77 |
| A · ES | 102 | 72% (63%–80%) | 0.828 | 4.02 |
| A · ETHUSDT | 219 | 65% (58%–71%) | 0.627 | 2.78 |
| A · GC | 91 | 67% (57%–76%) | 0.677 | 3.05 |
| A · NQ | 162 | 56% (48%–64%) | 0.394 | 1.9 |
| A · YM | 66 | 74% (63%–83%) | 1.014 | 4.94 |
| A+ · BTCUSDT | 23 | 61% (41%–78%) | 0.507 | 2.29 |
| A+ · CL | 14 · | 86% (60%–96%) | 1.497 | 11.48 |
| A+ · ES | 23 | 65% (45%–81%) | 0.526 | 2.51 |
| A+ · ETHUSDT | 29 | 45% (28%–62%) | 0.173 | 1.31 |
| A+ · GC | 16 · | 50% (28%–72%) | 0.358 | 1.72 |
| A+ · NQ | 38 | 74% (58%–85%) | 0.828 | 4.15 |
| A+ · YM | 12 · | 67% (39%–86%) | 0.719 | 3.16 |
| B · BTCUSDT | 85 | 71% (60%–79%) | 0.842 | 3.86 |
| B · CL | 25 | 80% (61%–91%) | 1.082 | 6.41 |
| B · ES | 75 | 73% (62%–82%) | 0.898 | 4.37 |
| B · ETHUSDT | 133 | 59% (51%–67%) | 0.524 | 2.29 |
| B · GC | 49 | 82% (69%–90%) | 1.049 | 6.71 |
| B · NQ | 106 | 69% (60%–77%) | 0.821 | 3.64 |
| B · YM | 44 | 70% (56%–82%) | 0.845 | 3.86 |

### Por chop

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 50-61.8 | 506 | 66% (62%–70%) | 0.65 | 2.9 |
| <50 tendencia | 821 | 66% (63%–69%) | 0.703 | 3.07 |
| >=61.8 lateral | 169 | 72% (64%–78%) | 0.82 | 3.89 |

### Por estirado (ATR del VWAP)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1-2 | 326 | 67% (61%–72%) | 0.616 | 2.84 |
| <1 | 401 | 66% (61%–70%) | 0.596 | 2.73 |
| >=2 | 769 | 67% (64%–70%) | 0.786 | 3.39 |

### Por R hasta TP1

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1.5-2.5R | 557 | 65% (61%–69%) | 0.865 | 3.48 |
| <1.5R | 808 | 68% (65%–72%) | 0.479 | 2.52 |
| >=2.5R | 131 | 61% (52%–69%) | 1.341 | 4.44 |

### Por distancia al crearse (ATR)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 2-6 | 17 · | 71% (47%–87%) | 0.635 | 3.16 |
| <2 | 1475 | 66% (64%–69%) | 0.696 | 3.08 |
| >=6 | 4 · | 75% (30%–95%) | 1.815 | 8.26 |

## Confluencias: acierto con y sin cada nivel

| nivel | n con | acierto con | acierto sin | diferencia |
|---|---|---|---|---|
| val | 182 | 79% | 65% | +14 pts |
| pml | 31 | 77% | 66% | +11 pts |
| pdMid | 154 | 76% | 66% | +10 pts |
| mOpen | 57 | 74% | 66% | +7 pts |
| f4h | 211 | 72% | 66% | +6 pts |
| loL | 218 | 71% | 66% | +5 pts |
| sh5 | 433 | 70% | 65% | +4 pts |
| f15m | 726 | 68% | 65% | +4 pts |
| pdc | 265 | 69% | 66% | +3 pts |
| tdo | 285 | 69% | 66% | +3 pts |
| pwh | 52 | 69% | 66% | +3 pts |
| sh1h | 129 | 69% | 66% | +3 pts |
| ibh | 179 | 69% | 66% | +2 pts |
| wo | 96 | 69% | 66% | +2 pts |
| onh | 267 | 68% | 66% | +2 pts |
| ema50h | 171 | 68% | 66% | +1 pts |
| poc | 189 | 67% | 66% | +1 pts |
| vwap | 348 | 67% | 66% | +0 pts |
| gz | 72 | 67% | 67% | +0 pts |
| asH | 262 | 66% | 67% | 0 pts |
| do | 255 | 66% | 67% | 0 pts |
| loH | 228 | 66% | 67% | 0 pts |
| dvah | 368 | 66% | 67% | -1 pts |
| f5m | 782 | 66% | 67% | -1 pts |
| vah | 161 | 65% | 67% | -2 pts |
| ibl | 184 | 65% | 67% | -2 pts |
| sl5 | 351 | 65% | 67% | -2 pts |
| vwapUp | 360 | 65% | 67% | -2 pts |
| f1h | 429 | 65% | 67% | -2 pts |
| ema200 | 280 | 64% | 67% | -3 pts |
| dval | 305 | 63% | 67% | -4 pts |
| vwapDn | 322 | 63% | 68% | -4 pts |
| pdh | 130 | 62% | 67% | -5 pts |
| asL | 187 | 62% | 67% | -5 pts |
| onl | 179 | 62% | 67% | -5 pts |
| pdl | 139 | 61% | 67% | -6 pts |
| dpoc | 451 | 62% | 69% | -7 pts |
| sl4h | 96 | 59% | 67% | -8 pts |
| sl1h | 130 | 59% | 67% | -8 pts |
| sh4h | 67 | 58% | 67% | -9 pts |
| pwl | 66 | 56% | 67% | -11 pts |

## Excursion

Perdedoras: se movieron a favor 0.72R en promedio; 148 de 500 llegaron a +1R antes del stop. Ganadoras: en contra 0.26R en promedio (n 996).

## Pesos activos vs en prueba (politica: tomar desde la calificacion)

| desde | activos n | activos acierto | activos E[R] | prueba n | prueba acierto | prueba E[R] |
|---|---|---|---|---|---|---|
| A+ | 155 | 63% | 0.616 | 152 | 62% | 0.668 |
| A | 979 | 65% | 0.647 | 922 | 65% | 0.653 |
| B | 1496 | 67% | 0.698 | 1446 | 66% | 0.701 |

## Experimentos

- **z-2026-11-16-rrmin** (shadow): Las zonas con R a TP1 corto (<1.5R) friegan el E[R] aunque ganan casi igual de seguido que las de R medio (67% vs 68% en vivo, n 75/62): 1.5-2.5R deja +0.88R y <1.5R solo +0.45R. Subir rrMin filtra esos setups chicos antes de calificar. · veredicto: igual

## Tus trades contra las zonas

| | n | acierto | E[R] | R total | PF |
|---|---|---|---|---|---|
| todos | 1001 | 18% | -1.048 | -1049.15 | 0.14 |
| en zona | 256 | 12% | -0.958 | -245.12 | 0.1 |
| fuera de zona | 745 | 20% | -1.079 | -804.03 | 0.15 |
| en zona con ficha | 0 | – | – | 0 | – |
| en zona sin ficha (por precio) | 143 | 18% | -0.763 | -109.09 | 0.16 |
| antes del gatillo | 1 | 100% | 1.07 | 1.07 | – |
| despues del gatillo | 23 | 9% | -0.972 | -22.36 | 0.08 |
| zona que nunca se armo | 232 | 12% | -0.965 | -223.83 | 0.09 |

| zona del trade | n | acierto | E[R] |
|---|---|---|---|
| A+ | 96 | 16% | -0.773 |
| A | 110 | 12% | -0.851 |
| B | 50 | 6% | -1.546 |

Ejecucion (64 trades con zona resuelta): la zona gano y tu perdiste 24 veces; la zona perdio y tu ganaste 7. Tu R menos el R de la zona, en promedio: -0.84.

## Vivo: entrada ejecutable (orden limite)

Las zonas del vivo repasadas sobre las velas de 5 min del bus (2225 tocadas y resueltas medidas, sin medir: sin velas en el bus 744). Limite en la entrada de la zona, puesta desde la vela del toque hasta la que resuelve la zona; sale en TP1 o al cierre que invalida (regla `rl` del historico). 'atraviesa' = el precio paso mas alla de la entrada; 'toca' = llego a ella. 'bracket' = stop y TP1 como ordenes reales (mecha al stop = -1R, stop y TP1 en la misma vela = stop). '+ BE a +1R' = el mismo bracket con el stop a la entrada en cuanto el precio toca +1R (desde la vela siguiente al llenado). 'parcial 1/2 en +1R + BE' = el plan de salida de Jesus (trader-profile.exitPlan): cobra la mitad en +1R si llega antes que TP1 y el resto va a BE hasta TP1. Llenado = de las zonas elegibles, en cuantas se lleno la orden; acierto y E[R] solo de las llenadas.

| | elegibles | llenado | n | acierto | E[R] | PF |
|---|---|---|---|---|---|---|
| limite, armadas (atraviesa) | 1111 | 74% | 819 | 61% (57%–64%) | 0.313 | 1.55 |
| limite, armadas (toca, regla del historico) | 1111 | 75% | 829 | 61% (58%–64%) | 0.326 | 1.58 |
| limite, armadas, bracket stop/TP1 | 1111 | 74% | 819 | 54% (51%–57%) | 0.334 | 1.76 |
| limite, armadas, bracket + BE a +1R | 1111 | 74% | 819 | 48% (45%–52%) | 0.314 | 1.88 |
| limite, armadas, parcial 1/2 en +1R + BE | 1111 | 74% | 819 | 63% (59%–66%) | 0.306 | 1.86 |
| limite, todas las tocadas (atraviesa) | 2225 | 74% | 1639 | 57% (55%–59%) | 0.2 | 1.33 |
| gatillo (cierre de la vela de 5 min) | 1111 | 97% | 1081 | 65% (62%–68%) | -0.002 | 0.99 |

| grado | elegibles | limite llenado | limite n | limite acierto (IC 95%) | limite E[R] | bracket E[R] | gatillo n | gatillo E[R] | historico limite E[R] (armadas) |
|---|---|---|---|---|---|---|---|---|---|
| A+ | 111 | 76% | 84 | 57% (46%–67%) | 0.131 | 0.322 | 107 | -0.125 | 0.141 (n 507) |
| A | 628 | 73% | 456 | 59% (54%–63%) | 0.249 | 0.292 | 609 | -0.049 | 0.254 (n 1767) |
| B | 372 | 75% | 279 | 65% (60%–71%) | 0.472 | 0.407 | 365 | 0.111 | 0.224 (n 1100) |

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
