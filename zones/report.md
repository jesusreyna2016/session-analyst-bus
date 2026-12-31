# Zonas de Mi Mesa · reporte del agente

Generado 2026-12-31T02:33:53Z · pesos `v1` · en prueba `s1`

52 dias · 19877 zonas · 2560 armadas (2017 resueltas, 543 abiertas) · 2000 trades de Mi Mesa.

`·` = muestra menor a 20: no sacar conclusiones. Acierto con intervalo 95% (Wilson). E[R] = R promedio por setup.

## Setups armados (gatillo de 5 min)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| Todos | 2017 | 67% (65%–69%) | 0.704 | 3.13 |
| Ultimos dias (desde 2026-12-17) | 617 | 69% (65%–72%) | 0.753 | 3.41 |
| Tocadas que NUNCA se armaron | 1905 | 63% (60%–65%) | 0.546 | 2.46 |

### Por grado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A | 1084 | 66% (63%–68%) | 0.646 | 2.87 |
| A+ | 209 | 63% (56%–69%) | 0.575 | 2.54 |
| B | 724 | 70% (67%–74%) | 0.828 | 3.79 |

### Por mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BTCUSDT | 292 | 67% (61%–72%) | 0.707 | 3.13 |
| CL | 165 | 75% (68%–81%) | 0.904 | 4.64 |
| ES | 253 | 73% (67%–78%) | 0.851 | 4.17 |
| ETHUSDT | 536 | 62% (58%–66%) | 0.563 | 2.47 |
| GC | 192 | 70% (64%–76%) | 0.779 | 3.62 |
| NQ | 406 | 63% (58%–67%) | 0.598 | 2.6 |
| YM | 173 | 73% (66%–79%) | 0.896 | 4.3 |

### Por lado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| long | 964 | 65% (62%–68%) | 0.663 | 2.91 |
| short | 1053 | 68% (66%–71%) | 0.742 | 3.35 |

### Por direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| a favor | 995 | 65% (62%–68%) | 0.642 | 2.83 |
| contra | 125 | 70% (62%–78%) | 0.841 | 3.84 |
| neutral | 897 | 69% (66%–72%) | 0.754 | 3.41 |

### Por regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| CHOP | 6 · | 50% (19%–81%) | 0.215 | 1.43 |
| sin dato | 2006 | 67% (65%–69%) | 0.705 | 3.13 |

### Por regimen grafico

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 529 | 65% (61%–69%) | 0.653 | 2.87 |
| BULL | 579 | 68% (64%–72%) | 0.767 | 3.43 |
| CHOP | 140 | 76% (68%–82%) | 0.94 | 4.87 |
| MIXED | 319 | 66% (60%–70%) | 0.662 | 2.92 |
| sin dato | 450 | 66% (61%–70%) | 0.639 | 2.86 |

### Por sesion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| asia | 810 | 65% (62%–68%) | 0.651 | 2.86 |
| london | 551 | 69% (65%–72%) | 0.772 | 3.47 |
| ny | 564 | 70% (66%–73%) | 0.758 | 3.48 |
| off | 92 | 58% (47%–67%) | 0.443 | 2.04 |

### Por grado x regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| A · CHOP | 4 · | 25% (5%–70%) | -0.495 | 0.34 |
| A · sin dato | 1075 | 66% (63%–68%) | 0.648 | 2.88 |
| A+ · sin dato | 209 | 63% (56%–69%) | 0.575 | 2.54 |
| B · CHOP | 2 · | 100% (34%–100%) | 1.635 | 99.0 |
| B · sin dato | 722 | 70% (67%–73%) | 0.826 | 3.77 |

### Por grado x direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · a favor | 653 | 65% (62%–69%) | 0.649 | 2.88 |
| A · neutral | 431 | 66% (61%–70%) | 0.642 | 2.87 |
| A+ · a favor | 206 | 63% (56%–69%) | 0.57 | 2.52 |
| A+ · neutral | 3 · | 67% (21%–94%) | 0.97 | 3.91 |
| B · a favor | 136 | 65% (57%–73%) | 0.718 | 3.08 |
| B · contra | 125 | 70% (62%–78%) | 0.841 | 3.84 |
| B · neutral | 463 | 72% (67%–76%) | 0.857 | 4.03 |

### Por grado x mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BTCUSDT | 150 | 64% (56%–71%) | 0.628 | 2.74 |
| A · CL | 93 | 74% (64%–82%) | 0.775 | 4.0 |
| A · ES | 129 | 73% (65%–80%) | 0.839 | 4.09 |
| A · ETHUSDT | 310 | 64% (58%–69%) | 0.59 | 2.62 |
| A · GC | 112 | 66% (57%–74%) | 0.665 | 2.96 |
| A · NQ | 197 | 57% (50%–64%) | 0.423 | 1.98 |
| A · YM | 93 | 73% (63%–81%) | 0.917 | 4.41 |
| A+ · BTCUSDT | 26 | 65% (46%–81%) | 0.622 | 2.8 |
| A+ · CL | 23 | 78% (58%–90%) | 1.178 | 6.42 |
| A+ · ES | 30 | 70% (52%–83%) | 0.607 | 3.02 |
| A+ · ETHUSDT | 49 | 49% (36%–62%) | 0.239 | 1.47 |
| A+ · GC | 18 · | 56% (34%–75%) | 0.418 | 1.94 |
| A+ · NQ | 48 | 62% (48%–75%) | 0.554 | 2.48 |
| A+ · YM | 15 · | 73% (48%–89%) | 0.861 | 4.23 |
| B · BTCUSDT | 116 | 71% (62%–78%) | 0.827 | 3.82 |
| B · CL | 49 | 76% (62%–85%) | 1.021 | 5.17 |
| B · ES | 94 | 74% (65%–82%) | 0.946 | 4.7 |
| B · ETHUSDT | 177 | 62% (55%–69%) | 0.606 | 2.6 |
| B · GC | 62 | 82% (71%–90%) | 1.089 | 7.14 |
| B · NQ | 161 | 70% (62%–76%) | 0.825 | 3.71 |
| B · YM | 65 | 72% (60%–82%) | 0.875 | 4.16 |

### Por chop

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 50-61.8 | 679 | 66% (62%–70%) | 0.644 | 2.9 |
| <50 tendencia | 1146 | 66% (64%–69%) | 0.714 | 3.13 |
| >=61.8 lateral | 192 | 73% (66%–79%) | 0.854 | 4.15 |

### Por estirado (ATR del VWAP)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1-2 | 450 | 66% (62%–71%) | 0.622 | 2.85 |
| <1 | 544 | 66% (62%–70%) | 0.606 | 2.79 |
| >=2 | 1023 | 68% (65%–70%) | 0.792 | 3.44 |

### Por R hasta TP1

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1.5-2.5R | 748 | 65% (62%–69%) | 0.864 | 3.48 |
| <1.5R | 1092 | 69% (66%–72%) | 0.493 | 2.59 |
| >=2.5R | 177 | 61% (54%–68%) | 1.331 | 4.41 |

### Por distancia al crearse (ATR)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 2-6 | 25 | 60% (41%–77%) | 0.398 | 1.99 |
| <2 | 1987 | 67% (65%–69%) | 0.705 | 3.14 |
| >=6 | 5 · | 80% (38%–96%) | 1.756 | 9.78 |

## Confluencias: acierto con y sin cada nivel

| nivel | n con | acierto con | acierto sin | diferencia |
|---|---|---|---|---|
| val | 247 | 75% | 66% | +10 pts |
| pdMid | 213 | 74% | 66% | +8 pts |
| mOpen | 67 | 75% | 67% | +8 pts |
| f15m | 969 | 69% | 65% | +5 pts |
| sh1h | 165 | 71% | 67% | +4 pts |
| loL | 350 | 70% | 66% | +4 pts |
| f4h | 277 | 70% | 66% | +4 pts |
| poc | 264 | 70% | 66% | +3 pts |
| onh | 318 | 69% | 67% | +2 pts |
| sh5 | 547 | 69% | 66% | +2 pts |
| tdo | 375 | 69% | 66% | +2 pts |
| pdc | 351 | 69% | 67% | +2 pts |
| ema200 | 380 | 68% | 67% | +2 pts |
| loH | 286 | 68% | 67% | +2 pts |
| ibl | 269 | 68% | 67% | +1 pts |
| vwap | 475 | 67% | 67% | +0 pts |
| asH | 315 | 67% | 67% | +0 pts |
| do | 345 | 66% | 67% | -1 pts |
| dvah | 454 | 66% | 67% | -1 pts |
| f1h | 571 | 66% | 67% | -1 pts |
| f5m | 1038 | 66% | 68% | -1 pts |
| ema50h | 246 | 66% | 67% | -1 pts |
| ibh | 254 | 66% | 67% | -1 pts |
| pwh | 90 | 66% | 67% | -1 pts |
| pml | 54 | 65% | 67% | -2 pts |
| sl5 | 496 | 65% | 68% | -2 pts |
| wo | 147 | 65% | 67% | -2 pts |
| vwapUp | 450 | 65% | 68% | -3 pts |
| vah | 240 | 64% | 67% | -3 pts |
| dval | 450 | 64% | 68% | -4 pts |
| onl | 308 | 63% | 68% | -4 pts |
| pdh | 173 | 63% | 67% | -4 pts |
| asL | 288 | 63% | 68% | -5 pts |
| sh4h | 84 | 62% | 67% | -5 pts |
| vwapDn | 474 | 63% | 68% | -6 pts |
| gz | 104 | 62% | 67% | -6 pts |
| dpoc | 577 | 62% | 69% | -7 pts |
| sl4h | 113 | 60% | 67% | -7 pts |
| sl1h | 186 | 60% | 68% | -8 pts |
| pdl | 188 | 60% | 68% | -8 pts |
| pwl | 74 | 57% | 67% | -10 pts |

## Excursion

Perdedoras: se movieron a favor 0.72R en promedio; 201 de 667 llegaron a +1R antes del stop. Ganadoras: en contra 0.26R en promedio (n 1350).

## Pesos activos vs en prueba (politica: tomar desde la calificacion)

| desde | activos n | activos acierto | activos E[R] | prueba n | prueba acierto | prueba E[R] |
|---|---|---|---|---|---|---|
| A+ | 209 | 63% | 0.575 | 200 | 62% | 0.62 |
| A | 1293 | 65% | 0.635 | 1202 | 65% | 0.648 |
| B | 2017 | 67% | 0.704 | 1935 | 67% | 0.708 |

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

Las zonas del vivo repasadas sobre las velas de 5 min del bus (2823 tocadas y resueltas medidas, sin medir: sin velas en el bus 1099). Limite en la entrada de la zona, puesta desde la vela del toque hasta la que resuelve la zona; sale en TP1 o al cierre que invalida (regla `rl` del historico). 'atraviesa' = el precio paso mas alla de la entrada; 'toca' = llego a ella. 'bracket' = stop y TP1 como ordenes reales (mecha al stop = -1R, stop y TP1 en la misma vela = stop). '+ BE a +1R' = el mismo bracket con el stop a la entrada en cuanto el precio toca +1R (desde la vela siguiente al llenado). 'parcial 1/2 en +1R + BE' = el plan de salida de Jesus (trader-profile.exitPlan): cobra la mitad en +1R si llega antes que TP1 y el resto va a BE hasta TP1. Llenado = de las zonas elegibles, en cuantas se lleno la orden; acierto y E[R] solo de las llenadas.

| | elegibles | llenado | n | acierto | E[R] | PF |
|---|---|---|---|---|---|---|
| limite, armadas (atraviesa) | 1429 | 76% | 1082 | 62% (59%–65%) | 0.362 | 1.67 |
| limite, armadas (toca, regla del historico) | 1429 | 77% | 1096 | 62% (59%–65%) | 0.377 | 1.71 |
| limite, armadas, bracket stop/TP1 | 1429 | 76% | 1082 | 54% (51%–57%) | 0.332 | 1.75 |
| limite, armadas, bracket + BE a +1R | 1429 | 76% | 1082 | 48% (45%–51%) | 0.305 | 1.84 |
| limite, armadas, parcial 1/2 en +1R + BE | 1429 | 76% | 1082 | 62% (59%–65%) | 0.3 | 1.83 |
| limite, todas las tocadas (atraviesa) | 2823 | 75% | 2123 | 58% (55%–60%) | 0.241 | 1.42 |
| gatillo (cierre de la vela de 5 min) | 1429 | 97% | 1388 | 65% (63%–68%) | 0.043 | 1.11 |

| grado | elegibles | limite llenado | limite n | limite acierto (IC 95%) | limite E[R] | bracket E[R] | gatillo n | gatillo E[R] | historico limite E[R] (armadas) |
|---|---|---|---|---|---|---|---|---|---|
| A+ | 137 | 76% | 104 | 58% (48%–67%) | 0.153 | 0.302 | 132 | -0.071 | 0.149 (n 576) |
| A | 785 | 75% | 591 | 60% (56%–64%) | 0.299 | 0.27 | 761 | 0.003 | 0.247 (n 1988) |
| B | 507 | 76% | 387 | 65% (60%–70%) | 0.515 | 0.433 | 495 | 0.134 | 0.203 (n 1263) |

## Historico (backtest)

El mismo motor sobre las velas de 5 min del bus, 2026-09-10 a 2026-12-27 (108 dias): 7786 zonas tocadas, 4689 armadas, 4444 resueltas. TWAP y perfil por tiempo (sin volumen), sin regimen ni VIX, grafico de 5 min con velas cerradas.
E[R] **real**: entrando al cierre de la vela del gatillo y saliendo en TP1 o al cierre que invalida. Sirve para proponer experimentos; el vivo es el que confirma.

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| Todos (R real) | 4444 | 63% (61%–64%) | -0.135 | 0.72 |
| Todos (R teorico, entrada de la zona) | 4444 | 63% (61%–64%) | 0.586 | 2.58 |
| Tocadas que NUNCA se armaron | 2960 | 49% (47%–51%) | 0.204 | 1.4 |

### Historico: como entrar (R real)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| gatillo (cierre de la vela de 5 min) | 4444 | 60% (59%–62%) | -0.135 | 0.72 |
| limite en la entrada, todas las tocadas | 6348 | 50% (49%–51%) | 0.011 | 1.02 |
| limite en la entrada, solo las que se armaron | 3827 | 57% (55%–58%) | 0.218 | 1.35 |
| limite en la entrada, las que NUNCA se armaron | 2521 | 40% (38%–42%) | -0.302 | 0.66 |
| gatillo y luego limite si regresa a la entrada | 2911 | 43% (41%–45%) | -0.181 | 0.78 |

Gatillo + regreso a la entrada: el precio volvio a la entrada en 66% de las 4444 armadas (las demas se pierden: no hay trade).

| grado | gatillo n | gatillo E[R] | limite n | limite acierto | limite E[R] |
|---|---|---|---|---|---|
| A+ | 676 | -0.142 | 889 | 47% | -0.069 |
| A | 2275 | -0.101 | 3187 | 51% | 0.036 |
| B | 1493 | -0.183 | 2272 | 50% | 0.008 |

### Historico por grado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A | 2275 | 63% (61%–65%) | -0.101 | 0.79 |
| A+ | 676 | 61% (57%–65%) | -0.142 | 0.71 |
| B | 1493 | 63% (60%–65%) | -0.183 | 0.64 |

### Historico por mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BTCUSDT | 940 | 61% (57%–64%) | -0.161 | 0.69 |
| ES | 841 | 64% (60%–67%) | -0.139 | 0.7 |
| ETHUSDT | 1049 | 62% (59%–65%) | -0.129 | 0.74 |
| GC | 829 | 63% (59%–66%) | -0.145 | 0.7 |
| NQ | 785 | 65% (62%–68%) | -0.094 | 0.79 |

### Historico por lado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| long | 2098 | 60% (58%–62%) | -0.171 | 0.67 |
| short | 2346 | 65% (63%–67%) | -0.102 | 0.78 |

### Historico por direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| a favor | 2526 | 62% (61%–64%) | -0.115 | 0.76 |
| contra | 368 | 67% (62%–72%) | -0.159 | 0.61 |
| neutral | 1550 | 62% (60%–65%) | -0.16 | 0.68 |

### Historico por regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| sin dato | 4444 | 63% (61%–64%) | -0.135 | 0.72 |

### Historico por regimen grafico

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| sin dato | 4444 | 63% (61%–64%) | -0.135 | 0.72 |

### Historico por sesion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| asia | 1697 | 63% (60%–65%) | -0.133 | 0.72 |
| london | 1176 | 65% (62%–67%) | -0.118 | 0.75 |
| ny | 1364 | 62% (60%–65%) | -0.133 | 0.72 |
| off | 207 | 57% (50%–64%) | -0.255 | 0.59 |

### Historico por grado x regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · sin dato | 2275 | 63% (61%–65%) | -0.101 | 0.79 |
| A+ · sin dato | 676 | 61% (57%–65%) | -0.142 | 0.71 |
| B · sin dato | 1493 | 63% (60%–65%) | -0.183 | 0.64 |

### Historico por grado x direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · a favor | 1543 | 63% (60%–65%) | -0.104 | 0.78 |
| A · contra | 3 · | 100% (44%–100%) | 0.277 | 99.0 |
| A · neutral | 729 | 64% (61%–68%) | -0.094 | 0.79 |
| A+ · a favor | 674 | 61% (58%–65%) | -0.135 | 0.72 |
| A+ · neutral | 2 · | 0% (0%–66%) | -2.515 | – |
| B · a favor | 309 | 63% (58%–69%) | -0.129 | 0.75 |
| B · contra | 365 | 67% (62%–71%) | -0.162 | 0.61 |
| B · neutral | 819 | 61% (57%–64%) | -0.213 | 0.6 |

### Historico por grado x mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BTCUSDT | 505 | 61% (57%–66%) | -0.117 | 0.76 |
| A · ES | 382 | 64% (59%–68%) | -0.123 | 0.74 |
| A · ETHUSDT | 562 | 63% (59%–67%) | -0.084 | 0.82 |
| A · GC | 430 | 65% (60%–69%) | -0.082 | 0.82 |
| A · NQ | 396 | 64% (60%–69%) | -0.101 | 0.78 |
| A+ · BTCUSDT | 111 | 58% (48%–66%) | -0.203 | 0.64 |
| A+ · ES | 151 | 62% (54%–69%) | -0.17 | 0.63 |
| A+ · ETHUSDT | 136 | 55% (47%–63%) | -0.236 | 0.59 |
| A+ · GC | 131 | 62% (53%–70%) | -0.132 | 0.72 |
| A+ · NQ | 147 | 69% (61%–76%) | 0.013 | 1.03 |
| B · BTCUSDT | 324 | 60% (55%–66%) | -0.216 | 0.61 |
| B · ES | 308 | 65% (60%–70%) | -0.144 | 0.7 |
| B · ETHUSDT | 351 | 64% (59%–69%) | -0.16 | 0.68 |
| B · GC | 268 | 60% (54%–66%) | -0.252 | 0.51 |
| B · NQ | 242 | 64% (57%–69%) | -0.147 | 0.68 |

### Historico por chop

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 50-61.8 | 1485 | 61% (58%–63%) | -0.175 | 0.65 |
| <50 tendencia | 2596 | 63% (61%–65%) | -0.123 | 0.74 |
| >=61.8 lateral | 363 | 67% (62%–72%) | -0.052 | 0.88 |

### Historico por estirado (ATR del VWAP)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1-2 | 839 | 62% (58%–65%) | -0.188 | 0.63 |
| <1 | 1146 | 64% (61%–66%) | -0.115 | 0.75 |
| >=2 | 2459 | 63% (61%–65%) | -0.125 | 0.74 |

### Historico por R hasta TP1

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1.5-2.5R | 1640 | 61% (58%–63%) | -0.125 | 0.76 |
| <1.5R | 2461 | 65% (63%–66%) | -0.142 | 0.68 |
| >=2.5R | 343 | 59% (54%–64%) | -0.123 | 0.78 |

### Historico por distancia al crearse (ATR)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 2-6 | 68 | 60% (48%–71%) | -0.26 | 0.48 |
| <2 | 4359 | 63% (61%–64%) | -0.133 | 0.72 |
| >=6 | 17 · | 82% (59%–94%) | 0.035 | 1.13 |

### Historico: confluencias

| nivel | n con | acierto con | acierto sin | diferencia |
|---|---|---|---|---|
| mOpen | 169 | 70% | 62% | +8 pts |
| pwl | 202 | 68% | 62% | +6 pts |
| loH | 647 | 67% | 62% | +4 pts |
| vah | 411 | 66% | 62% | +4 pts |
| ibl | 600 | 65% | 62% | +3 pts |
| pmh | 32 | 66% | 63% | +3 pts |
| pml | 101 | 65% | 63% | +3 pts |
| onl | 717 | 65% | 62% | +2 pts |
| poc | 503 | 65% | 62% | +2 pts |
| ema200 | 843 | 65% | 62% | +2 pts |
| f15m | 2344 | 64% | 62% | +2 pts |
| val | 506 | 65% | 62% | +2 pts |
| pwh | 99 | 65% | 63% | +2 pts |
| sl1h | 450 | 64% | 63% | +2 pts |
| f1h | 1318 | 64% | 62% | +2 pts |
| vwap | 1088 | 64% | 62% | +2 pts |
| do | 867 | 64% | 62% | +2 pts |
| asL | 724 | 64% | 63% | +1 pts |
| pdMid | 457 | 64% | 63% | +1 pts |
| tdo | 770 | 64% | 63% | +1 pts |
| ibh | 541 | 64% | 63% | +1 pts |
| loL | 691 | 64% | 63% | +1 pts |
| dvah | 976 | 63% | 63% | +0 pts |
| vwapUp | 1000 | 63% | 63% | +0 pts |
| dval | 1033 | 63% | 63% | +0 pts |
| pdc | 885 | 63% | 63% | +0 pts |
| sh5 | 1196 | 63% | 63% | 0 pts |
| onh | 699 | 62% | 63% | 0 pts |
| wo | 308 | 62% | 63% | 0 pts |
| f5m | 2953 | 63% | 63% | -1 pts |
| vwapDn | 1040 | 62% | 63% | -1 pts |
| pdl | 420 | 62% | 63% | -1 pts |
| pdh | 415 | 62% | 63% | -1 pts |
| sh4h | 249 | 61% | 63% | -2 pts |
| f4h | 645 | 61% | 63% | -2 pts |
| asH | 708 | 61% | 63% | -2 pts |
| sh1h | 418 | 61% | 63% | -2 pts |
| ema50h | 580 | 61% | 63% | -2 pts |
| sl5 | 1149 | 61% | 63% | -2 pts |
| dpoc | 1180 | 60% | 64% | -3 pts |
| sl4h | 304 | 60% | 63% | -4 pts |
| gz | 278 | 58% | 63% | -5 pts |

Excursion historica: perdedoras a favor 1.01R en promedio, 762 de 1653 llegaron a +1R antes del stop; ganadoras en contra 0.26R (n 2791).
