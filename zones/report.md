# Zonas de Mi Mesa · reporte del agente

Generado 2026-12-04T02:33:51Z · pesos `v1` · en prueba `s1`

26 dias · 8239 zonas · 977 armadas (782 resueltas, 195 abiertas) · 1989 trades de Mi Mesa.

`·` = muestra menor a 20: no sacar conclusiones. Acierto con intervalo 95% (Wilson). E[R] = R promedio por setup.

## Setups armados (gatillo de 5 min)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| Todos | 782 | 67% (64%–70%) | 0.701 | 3.12 |
| Ultimos dias (desde 2026-11-20) | 510 | 66% (62%–70%) | 0.673 | 2.98 |
| Tocadas que NUNCA se armaron | 738 | 63% (60%–66%) | 0.528 | 2.43 |

### Por grado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A | 455 | 66% (62%–70%) | 0.649 | 2.9 |
| A+ | 72 | 62% (51%–73%) | 0.614 | 2.64 |
| B | 255 | 70% (64%–76%) | 0.818 | 3.74 |

### Por mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BTCUSDT | 136 | 62% (54%–70%) | 0.585 | 2.56 |
| CL | 30 | 63% (46%–78%) | 0.638 | 2.74 |
| ES | 135 | 68% (60%–75%) | 0.733 | 3.3 |
| ETHUSDT | 183 | 67% (60%–74%) | 0.684 | 3.09 |
| GC | 102 | 69% (59%–77%) | 0.744 | 3.37 |
| NQ | 151 | 66% (58%–73%) | 0.665 | 2.93 |
| YM | 45 | 80% (66%–89%) | 1.083 | 6.41 |

### Por lado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| long | 351 | 65% (60%–70%) | 0.67 | 2.91 |
| short | 431 | 69% (64%–73%) | 0.726 | 3.32 |

### Por direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| a favor | 368 | 66% (61%–71%) | 0.655 | 2.93 |
| contra | 38 | 76% (61%–87%) | 1.059 | 5.47 |
| neutral | 376 | 67% (62%–72%) | 0.709 | 3.15 |

### Por regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| CHOP | 6 · | 50% (19%–81%) | 0.215 | 1.43 |
| sin dato | 771 | 67% (64%–70%) | 0.702 | 3.13 |

### Por regimen grafico

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 81 | 63% (52%–73%) | 0.588 | 2.59 |
| BULL | 158 | 70% (63%–77%) | 0.824 | 3.77 |
| CHOP | 44 | 77% (63%–87%) | 1.006 | 5.43 |
| MIXED | 49 | 67% (53%–79%) | 0.784 | 3.4 |
| sin dato | 450 | 66% (61%–70%) | 0.639 | 2.86 |

### Por sesion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| asia | 293 | 67% (61%–72%) | 0.692 | 3.07 |
| london | 230 | 66% (60%–72%) | 0.703 | 3.1 |
| ny | 219 | 71% (64%–76%) | 0.777 | 3.66 |
| off | 40 | 52% (38%–67%) | 0.335 | 1.71 |

### Por grado x regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| A · CHOP | 4 · | 25% (5%–70%) | -0.495 | 0.34 |
| A · sin dato | 446 | 66% (62%–70%) | 0.654 | 2.93 |
| A+ · sin dato | 72 | 62% (51%–73%) | 0.614 | 2.64 |
| B · CHOP | 2 · | 100% (34%–100%) | 1.635 | 99.0 |
| B · sin dato | 253 | 70% (64%–75%) | 0.811 | 3.7 |

### Por grado x direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · a favor | 258 | 67% (62%–73%) | 0.674 | 3.07 |
| A · neutral | 197 | 64% (57%–70%) | 0.616 | 2.71 |
| A+ · a favor | 72 | 62% (51%–73%) | 0.614 | 2.64 |
| B · a favor | 38 | 63% (47%–77%) | 0.603 | 2.64 |
| B · contra | 38 | 76% (61%–87%) | 1.059 | 5.47 |
| B · neutral | 179 | 70% (63%–77%) | 0.812 | 3.74 |

### Por grado x mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BTCUSDT | 79 | 63% (52%–73%) | 0.609 | 2.66 |
| A · CL | 18 · | 56% (34%–75%) | 0.334 | 1.75 |
| A · ES | 69 | 68% (56%–78%) | 0.739 | 3.32 |
| A · ETHUSDT | 131 | 66% (58%–74%) | 0.613 | 2.83 |
| A · GC | 60 | 68% (56%–79%) | 0.723 | 3.28 |
| A · NQ | 72 | 58% (47%–69%) | 0.451 | 2.08 |
| A · YM | 26 | 88% (71%–96%) | 1.304 | 12.3 |
| A+ · BTCUSDT | 14 · | 50% (27%–73%) | 0.195 | 1.39 |
| A+ · CL | 6 · | 83% (44%–97%) | 1.452 | 9.71 |
| A+ · ES | 11 · | 64% (35%–85%) | 0.55 | 2.51 |
| A+ · ETHUSDT | 13 · | 69% (42%–87%) | 0.771 | 3.51 |
| A+ · GC | 12 · | 50% (25%–75%) | 0.361 | 1.72 |
| A+ · NQ | 15 · | 67% (42%–85%) | 0.641 | 2.92 |
| A+ · YM | 1 · | 100% (21%–100%) | 2.76 | 99.0 |
| B · BTCUSDT | 43 | 65% (50%–78%) | 0.669 | 2.92 |
| B · CL | 6 · | 67% (30%–90%) | 0.733 | 3.2 |
| B · ES | 55 | 69% (56%–80%) | 0.761 | 3.46 |
| B · ETHUSDT | 39 | 69% (54%–81%) | 0.894 | 3.91 |
| B · GC | 30 | 77% (59%–88%) | 0.941 | 5.03 |
| B · NQ | 64 | 73% (62%–83%) | 0.912 | 4.43 |
| B · YM | 18 · | 67% (44%–84%) | 0.67 | 3.01 |

### Por chop

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 50-61.8 | 260 | 66% (60%–72%) | 0.655 | 2.94 |
| <50 tendencia | 426 | 67% (62%–71%) | 0.707 | 3.12 |
| >=61.8 lateral | 96 | 71% (61%–79%) | 0.798 | 3.74 |

### Por estirado (ATR del VWAP)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1-2 | 183 | 67% (60%–74%) | 0.64 | 2.95 |
| <1 | 204 | 68% (61%–74%) | 0.656 | 3.03 |
| >=2 | 395 | 67% (62%–71%) | 0.752 | 3.25 |

### Por R hasta TP1

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1.5-2.5R | 296 | 65% (60%–70%) | 0.867 | 3.49 |
| <1.5R | 424 | 69% (65%–74%) | 0.499 | 2.63 |
| >=2.5R | 62 | 60% (47%–71%) | 1.287 | 4.19 |

### Por distancia al crearse (ATR)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 2-6 | 9 · | 67% (35%–88%) | 0.554 | 2.66 |
| <2 | 770 | 67% (64%–70%) | 0.699 | 3.12 |
| >=6 | 3 · | 67% (21%–94%) | 1.493 | 5.48 |

## Confluencias: acierto con y sin cada nivel

| nivel | n con | acierto con | acierto sin | diferencia |
|---|---|---|---|---|
| pml | 22 | 77% | 67% | +11 pts |
| val | 90 | 74% | 66% | +8 pts |
| sh5 | 232 | 72% | 65% | +7 pts |
| pdMid | 63 | 73% | 66% | +6 pts |
| ibl | 97 | 72% | 66% | +6 pts |
| onh | 118 | 71% | 66% | +5 pts |
| mOpen | 42 | 71% | 67% | +5 pts |
| sh1h | 86 | 71% | 66% | +4 pts |
| onl | 96 | 71% | 66% | +4 pts |
| loH | 124 | 70% | 66% | +4 pts |
| asL | 99 | 70% | 67% | +3 pts |
| f15m | 397 | 68% | 66% | +3 pts |
| wo | 63 | 70% | 67% | +3 pts |
| tdo | 150 | 69% | 66% | +3 pts |
| pdc | 142 | 69% | 67% | +2 pts |
| loL | 128 | 69% | 67% | +2 pts |
| gz | 35 | 69% | 67% | +2 pts |
| vwap | 186 | 68% | 67% | +2 pts |
| pwh | 31 | 68% | 67% | +1 pts |
| sl5 | 170 | 66% | 67% | -1 pts |
| f5m | 455 | 66% | 68% | -2 pts |
| vah | 95 | 65% | 67% | -2 pts |
| pdl | 63 | 65% | 67% | -2 pts |
| dval | 167 | 65% | 68% | -2 pts |
| asH | 129 | 65% | 67% | -2 pts |
| ema50h | 81 | 64% | 67% | -3 pts |
| poc | 103 | 64% | 68% | -3 pts |
| ema200 | 151 | 64% | 68% | -4 pts |
| do | 137 | 64% | 68% | -4 pts |
| vwapDn | 176 | 64% | 68% | -4 pts |
| vwapUp | 183 | 63% | 68% | -5 pts |
| dpoc | 228 | 63% | 69% | -5 pts |
| f1h | 236 | 63% | 69% | -6 pts |
| sl4h | 49 | 61% | 67% | -6 pts |
| dvah | 188 | 62% | 69% | -7 pts |
| pdh | 84 | 61% | 68% | -7 pts |
| pwl | 26 | 58% | 67% | -10 pts |
| sh4h | 38 | 58% | 68% | -10 pts |
| sl1h | 67 | 57% | 68% | -11 pts |
| f4h | 109 | 67% | 67% | 0 pts |
| ibh | 94 | 67% | 67% | 0 pts |

## Excursion

Perdedoras: se movieron a favor 0.82R en promedio; 87 de 258 llegaron a +1R antes del stop. Ganadoras: en contra 0.26R en promedio (n 524).

## Pesos activos vs en prueba (politica: tomar desde la calificacion)

| desde | activos n | activos acierto | activos E[R] | prueba n | prueba acierto | prueba E[R] |
|---|---|---|---|---|---|---|
| A+ | 72 | 62% | 0.614 | 84 | 62% | 0.656 |
| A | 527 | 66% | 0.644 | 508 | 66% | 0.658 |
| B | 782 | 67% | 0.701 | 765 | 67% | 0.696 |

## Experimentos

- **z-2026-11-16-rrmin** (shadow): Las zonas con R a TP1 corto (<1.5R) friegan el E[R] aunque ganan casi igual de seguido que las de R medio (67% vs 68% en vivo, n 75/62): 1.5-2.5R deja +0.88R y <1.5R solo +0.45R. Subir rrMin filtra esos setups chicos antes de calificar. · veredicto: igual

## Tus trades contra las zonas

| | n | acierto | E[R] | R total | PF |
|---|---|---|---|---|---|
| todos | 993 | 18% | -1.047 | -1039.98 | 0.14 |
| en zona | 226 | 12% | -0.971 | -219.44 | 0.09 |
| fuera de zona | 767 | 20% | -1.07 | -820.54 | 0.15 |
| en zona con ficha | 0 | – | – | 0 | – |
| en zona sin ficha (por precio) | 183 | 12% | -0.916 | -167.65 | 0.09 |
| antes del gatillo | 1 | 0% | -1.31 | -1.31 | – |
| despues del gatillo | 16 | 0% | -1.039 | -16.62 | – |
| zona que nunca se armo | 209 | 13% | -0.964 | -201.51 | 0.1 |

| zona del trade | n | acierto | E[R] |
|---|---|---|---|
| A+ | 90 | 18% | -0.726 |
| A | 71 | 14% | -0.886 |
| B | 65 | 2% | -1.402 |

Ejecucion (106 trades con zona resuelta): la zona gano y tu perdiste 37 veces; la zona perdio y tu ganaste 6. Tu R menos el R de la zona, en promedio: -0.85.

## Vivo: entrada ejecutable (orden limite)

Las zonas del vivo repasadas sobre las velas de 5 min del bus (1283 tocadas y resueltas medidas, sin medir: sin velas en el bus 237). Limite en la entrada de la zona, puesta desde la vela del toque hasta la que resuelve la zona; sale en TP1 o al cierre que invalida (regla `rl` del historico). 'atraviesa' = el precio paso mas alla de la entrada; 'toca' = llego a ella. 'bracket' = stop y TP1 como ordenes reales (mecha al stop = -1R, stop y TP1 en la misma vela = stop). '+ BE a +1R' = el mismo bracket con el stop a la entrada en cuanto el precio toca +1R (desde la vela siguiente al llenado). 'parcial 1/2 en +1R + BE' = el plan de salida de Jesus (trader-profile.exitPlan): cobra la mitad en +1R si llega antes que TP1 y el resto va a BE hasta TP1. Llenado = de las zonas elegibles, en cuantas se lleno la orden; acierto y E[R] solo de las llenadas.

| | elegibles | llenado | n | acierto | E[R] | PF |
|---|---|---|---|---|---|---|
| limite, armadas (atraviesa) | 665 | 72% | 482 | 57% (53%–62%) | 0.175 | 1.28 |
| limite, armadas (toca, regla del historico) | 665 | 73% | 486 | 58% (53%–62%) | 0.184 | 1.29 |
| limite, armadas, bracket stop/TP1 | 665 | 72% | 482 | 52% (47%–56%) | 0.263 | 1.57 |
| limite, armadas, bracket + BE a +1R | 665 | 72% | 482 | 47% (43%–52%) | 0.263 | 1.7 |
| limite, armadas, parcial 1/2 en +1R + BE | 665 | 72% | 482 | 60% (56%–65%) | 0.258 | 1.68 |
| limite, todas las tocadas (atraviesa) | 1283 | 73% | 937 | 55% (51%–58%) | 0.126 | 1.2 |
| gatillo (cierre de la vela de 5 min) | 665 | 98% | 650 | 62% (58%–66%) | -0.088 | 0.81 |

| grado | elegibles | limite llenado | limite n | limite acierto (IC 95%) | limite E[R] | bracket E[R] | gatillo n | gatillo E[R] | historico limite E[R] (armadas) |
|---|---|---|---|---|---|---|---|---|---|
| A+ | 63 | 73% | 46 | 48% (34%–62%) | 0.051 | 0.095 | 61 | -0.2 | 0.108 (n 426) |
| A | 394 | 70% | 276 | 56% (50%–62%) | 0.116 | 0.247 | 385 | -0.123 | 0.274 (n 1465) |
| B | 208 | 77% | 160 | 62% (55%–70%) | 0.311 | 0.339 | 204 | 0.011 | 0.195 (n 878) |

## Historico (backtest)

El mismo motor sobre las velas de 5 min del bus, 2026-09-10 a 2026-11-29 (80 dias): 5719 zonas tocadas, 3399 armadas, 3208 resueltas. TWAP y perfil por tiempo (sin volumen), sin regimen ni VIX, grafico de 5 min con velas cerradas.
E[R] **real**: entrando al cierre de la vela del gatillo y saliendo en TP1 o al cierre que invalida. Sirve para proponer experimentos; el vivo es el que confirma.

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| Todos (R real) | 3208 | 63% (61%–65%) | -0.134 | 0.72 |
| Todos (R teorico, entrada de la zona) | 3208 | 63% (61%–65%) | 0.589 | 2.59 |
| Tocadas que NUNCA se armaron | 2214 | 50% (47%–52%) | 0.218 | 1.43 |

### Historico: como entrar (R real)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| gatillo (cierre de la vela de 5 min) | 3208 | 61% (59%–62%) | -0.134 | 0.72 |
| limite en la entrada, todas las tocadas | 4665 | 51% (49%–52%) | 0.022 | 1.03 |
| limite en la entrada, solo las que se armaron | 2769 | 57% (55%–59%) | 0.224 | 1.36 |
| limite en la entrada, las que NUNCA se armaron | 1896 | 41% (39%–43%) | -0.271 | 0.69 |
| gatillo y luego limite si regresa a la entrada | 2089 | 43% (41%–45%) | -0.189 | 0.77 |

Gatillo + regreso a la entrada: el precio volvio a la entrada en 65% de las 3208 armadas (las demas se pierden: no hay trade).

| grado | gatillo n | gatillo E[R] | limite n | limite acierto | limite E[R] |
|---|---|---|---|---|---|
| A+ | 501 | -0.169 | 668 | 46% | -0.091 |
| A | 1666 | -0.087 | 2357 | 52% | 0.063 |
| B | 1041 | -0.19 | 1640 | 50% | 0.011 |

### Historico por grado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A | 1666 | 64% (62%–66%) | -0.087 | 0.81 |
| A+ | 501 | 60% (56%–64%) | -0.169 | 0.67 |
| B | 1041 | 63% (60%–66%) | -0.19 | 0.62 |

### Historico por mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BTCUSDT | 677 | 60% (56%–64%) | -0.175 | 0.66 |
| ES | 612 | 64% (60%–68%) | -0.148 | 0.69 |
| ETHUSDT | 733 | 62% (59%–66%) | -0.135 | 0.73 |
| GC | 611 | 63% (59%–67%) | -0.138 | 0.71 |
| NQ | 575 | 66% (62%–70%) | -0.062 | 0.86 |

### Historico por lado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| long | 1477 | 60% (57%–62%) | -0.173 | 0.67 |
| short | 1731 | 66% (63%–68%) | -0.1 | 0.78 |

### Historico por direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| a favor | 1882 | 62% (60%–64%) | -0.124 | 0.75 |
| contra | 269 | 67% (61%–72%) | -0.164 | 0.6 |
| neutral | 1057 | 64% (61%–66%) | -0.142 | 0.71 |

### Historico por regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| sin dato | 3208 | 63% (61%–65%) | -0.134 | 0.72 |

### Historico por regimen grafico

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| sin dato | 3208 | 63% (61%–65%) | -0.134 | 0.72 |

### Historico por sesion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| asia | 1231 | 63% (60%–65%) | -0.145 | 0.7 |
| london | 856 | 66% (62%–69%) | -0.103 | 0.78 |
| ny | 992 | 62% (59%–65%) | -0.138 | 0.71 |
| off | 129 | 60% (52%–68%) | -0.194 | 0.67 |

### Historico por grado x regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · sin dato | 1666 | 64% (62%–66%) | -0.087 | 0.81 |
| A+ · sin dato | 501 | 60% (56%–64%) | -0.169 | 0.67 |
| B · sin dato | 1041 | 63% (60%–66%) | -0.19 | 0.62 |

### Historico por grado x direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · a favor | 1158 | 63% (60%–66%) | -0.094 | 0.8 |
| A · contra | 2 · | 100% (34%–100%) | 0.215 | 99.0 |
| A · neutral | 506 | 66% (62%–70%) | -0.073 | 0.83 |
| A+ · a favor | 499 | 60% (56%–64%) | -0.16 | 0.68 |
| A+ · neutral | 2 · | 0% (0%–66%) | -2.515 | – |
| B · a favor | 225 | 60% (54%–67%) | -0.199 | 0.64 |
| B · contra | 267 | 67% (61%–72%) | -0.167 | 0.6 |
| B · neutral | 549 | 62% (58%–66%) | -0.198 | 0.62 |

### Historico por grado x mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BTCUSDT | 377 | 60% (55%–64%) | -0.148 | 0.7 |
| A · ES | 287 | 64% (58%–69%) | -0.138 | 0.71 |
| A · ETHUSDT | 397 | 65% (60%–70%) | -0.052 | 0.88 |
| A · GC | 311 | 67% (61%–72%) | -0.054 | 0.88 |
| A · NQ | 294 | 66% (61%–72%) | -0.043 | 0.9 |
| A+ · BTCUSDT | 87 | 61% (50%–70%) | -0.151 | 0.72 |
| A+ · ES | 100 | 60% (50%–69%) | -0.202 | 0.58 |
| A+ · ETHUSDT | 93 | 47% (38%–57%) | -0.404 | 0.41 |
| A+ · GC | 110 | 60% (51%–69%) | -0.147 | 0.7 |
| A+ · NQ | 111 | 69% (60%–77%) | 0.019 | 1.05 |
| B · BTCUSDT | 213 | 60% (53%–66%) | -0.234 | 0.58 |
| B · ES | 225 | 66% (59%–72%) | -0.138 | 0.71 |
| B · ETHUSDT | 243 | 63% (57%–69%) | -0.167 | 0.67 |
| B · GC | 190 | 60% (53%–67%) | -0.271 | 0.48 |
| B · NQ | 170 | 64% (57%–71%) | -0.148 | 0.67 |

### Historico por chop

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 50-61.8 | 1092 | 61% (58%–64%) | -0.185 | 0.64 |
| <50 tendencia | 1853 | 64% (62%–66%) | -0.117 | 0.75 |
| >=61.8 lateral | 263 | 68% (62%–73%) | -0.04 | 0.91 |

### Historico por estirado (ATR del VWAP)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1-2 | 609 | 61% (57%–65%) | -0.2 | 0.61 |
| <1 | 836 | 63% (60%–66%) | -0.129 | 0.73 |
| >=2 | 1763 | 64% (61%–66%) | -0.113 | 0.76 |

### Historico por R hasta TP1

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1.5-2.5R | 1181 | 61% (58%–64%) | -0.123 | 0.76 |
| <1.5R | 1782 | 65% (62%–67%) | -0.143 | 0.68 |
| >=2.5R | 245 | 60% (54%–66%) | -0.116 | 0.79 |

### Historico por distancia al crearse (ATR)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 2-6 | 53 | 62% (49%–74%) | -0.223 | 0.54 |
| <2 | 3142 | 63% (61%–65%) | -0.133 | 0.73 |
| >=6 | 13 · | 77% (50%–92%) | 0.049 | 1.15 |

### Historico: confluencias

| nivel | n con | acierto con | acierto sin | diferencia |
|---|---|---|---|---|
| pwh | 45 | 71% | 63% | +8 pts |
| loH | 477 | 70% | 62% | +8 pts |
| pwl | 162 | 70% | 63% | +7 pts |
| ibh | 372 | 67% | 62% | +4 pts |
| vah | 285 | 67% | 63% | +4 pts |
| ibl | 432 | 66% | 62% | +4 pts |
| ema200 | 604 | 66% | 62% | +4 pts |
| dvah | 707 | 65% | 62% | +3 pts |
| pmh | 32 | 66% | 63% | +3 pts |
| f15m | 1683 | 64% | 62% | +2 pts |
| val | 360 | 65% | 63% | +2 pts |
| pml | 94 | 65% | 63% | +2 pts |
| sl1h | 309 | 65% | 63% | +2 pts |
| mOpen | 113 | 65% | 63% | +2 pts |
| f1h | 933 | 64% | 63% | +1 pts |
| onh | 513 | 64% | 63% | +1 pts |
| pdMid | 317 | 64% | 63% | +1 pts |
| poc | 358 | 64% | 63% | +1 pts |
| vwapUp | 753 | 64% | 63% | +1 pts |
| onl | 511 | 64% | 63% | +1 pts |
| vwap | 790 | 64% | 63% | +1 pts |
| tdo | 547 | 63% | 63% | +0 pts |
| loL | 460 | 63% | 63% | +0 pts |
| sh4h | 177 | 63% | 63% | +0 pts |
| wo | 207 | 63% | 63% | +0 pts |
| pdh | 299 | 63% | 63% | +0 pts |
| dval | 754 | 63% | 63% | 0 pts |
| asL | 519 | 63% | 63% | 0 pts |
| pdc | 653 | 63% | 63% | 0 pts |
| do | 646 | 62% | 63% | -1 pts |
| sh5 | 868 | 62% | 63% | -1 pts |
| asH | 531 | 62% | 63% | -1 pts |
| f4h | 482 | 62% | 63% | -1 pts |
| sh1h | 313 | 62% | 63% | -1 pts |
| f5m | 2196 | 62% | 64% | -2 pts |
| vwapDn | 764 | 61% | 64% | -3 pts |
| ema50h | 416 | 60% | 64% | -4 pts |
| pdl | 317 | 60% | 63% | -4 pts |
| dpoc | 846 | 60% | 64% | -4 pts |
| sl4h | 232 | 59% | 63% | -5 pts |
| sl5 | 835 | 59% | 64% | -5 pts |
| gz | 209 | 56% | 64% | -8 pts |

Excursion historica: perdedoras a favor 0.99R en promedio, 529 de 1187 llegaron a +1R antes del stop; ganadoras en contra 0.26R (n 2021).
