# Zonas de Mi Mesa · reporte del agente

Generado 2026-12-23T02:33:50Z · pesos `v1` · en prueba `s1`

45 dias · 17116 zonas · 2154 armadas (1681 resueltas, 473 abiertas) · 2000 trades de Mi Mesa.

`·` = muestra menor a 20: no sacar conclusiones. Acierto con intervalo 95% (Wilson). E[R] = R promedio por setup.

## Setups armados (gatillo de 5 min)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| Todos | 1681 | 66% (64%–69%) | 0.693 | 3.06 |
| Ultimos dias (desde 2026-12-09) | 669 | 67% (63%–70%) | 0.705 | 3.11 |
| Tocadas que NUNCA se armaron | 1655 | 62% (60%–65%) | 0.533 | 2.41 |

### Por grado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A | 903 | 65% (62%–68%) | 0.634 | 2.79 |
| A+ | 178 | 61% (53%–68%) | 0.527 | 2.34 |
| B | 600 | 71% (67%–74%) | 0.83 | 3.83 |

### Por mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BTCUSDT | 253 | 67% (61%–72%) | 0.708 | 3.13 |
| CL | 119 | 77% (69%–84%) | 0.976 | 5.3 |
| ES | 224 | 71% (65%–76%) | 0.796 | 3.74 |
| ETHUSDT | 434 | 61% (56%–65%) | 0.541 | 2.38 |
| GC | 166 | 70% (62%–76%) | 0.753 | 3.5 |
| NQ | 343 | 62% (57%–67%) | 0.576 | 2.51 |
| YM | 142 | 73% (65%–80%) | 0.938 | 4.5 |

### Por lado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| long | 728 | 64% (61%–68%) | 0.648 | 2.82 |
| short | 953 | 68% (65%–71%) | 0.727 | 3.26 |

### Por direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| a favor | 848 | 64% (61%–67%) | 0.627 | 2.74 |
| contra | 102 | 72% (63%–80%) | 0.88 | 4.21 |
| neutral | 731 | 68% (65%–72%) | 0.742 | 3.35 |

### Por regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| CHOP | 6 · | 50% (19%–81%) | 0.215 | 1.43 |
| sin dato | 1670 | 66% (64%–69%) | 0.693 | 3.06 |

### Por regimen grafico

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 427 | 65% (60%–69%) | 0.637 | 2.81 |
| BULL | 434 | 68% (63%–72%) | 0.773 | 3.38 |
| CHOP | 120 | 74% (66%–81%) | 0.902 | 4.49 |
| MIXED | 250 | 65% (59%–70%) | 0.644 | 2.83 |
| sin dato | 450 | 66% (61%–70%) | 0.639 | 2.86 |

### Por sesion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| asia | 667 | 64% (61%–68%) | 0.647 | 2.82 |
| london | 465 | 68% (64%–72%) | 0.752 | 3.35 |
| ny | 473 | 69% (65%–73%) | 0.747 | 3.44 |
| off | 76 | 55% (44%–66%) | 0.385 | 1.86 |

### Por grado x regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| A · CHOP | 4 · | 25% (5%–70%) | -0.495 | 0.34 |
| A · sin dato | 894 | 65% (62%–68%) | 0.637 | 2.81 |
| A+ · sin dato | 178 | 61% (53%–68%) | 0.527 | 2.34 |
| B · CHOP | 2 · | 100% (34%–100%) | 1.635 | 99.0 |
| B · sin dato | 598 | 71% (67%–74%) | 0.827 | 3.81 |

### Por grado x direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · a favor | 547 | 65% (61%–69%) | 0.656 | 2.88 |
| A · neutral | 356 | 64% (59%–69%) | 0.6 | 2.67 |
| A+ · a favor | 176 | 61% (53%–68%) | 0.522 | 2.33 |
| A+ · neutral | 2 · | 50% (10%–90%) | 1.0 | 3.0 |
| B · a favor | 125 | 63% (55%–71%) | 0.65 | 2.77 |
| B · contra | 102 | 72% (63%–80%) | 0.88 | 4.21 |
| B · neutral | 373 | 73% (68%–77%) | 0.876 | 4.2 |

### Por grado x mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BTCUSDT | 129 | 64% (55%–71%) | 0.623 | 2.71 |
| A · CL | 68 | 72% (60%–81%) | 0.726 | 3.6 |
| A · ES | 113 | 70% (61%–78%) | 0.758 | 3.52 |
| A · ETHUSDT | 244 | 64% (58%–70%) | 0.611 | 2.7 |
| A · GC | 96 | 68% (58%–76%) | 0.692 | 3.14 |
| A · NQ | 177 | 54% (47%–61%) | 0.365 | 1.8 |
| A · YM | 76 | 75% (64%–83%) | 1.012 | 5.05 |
| A+ · BTCUSDT | 23 | 61% (41%–78%) | 0.507 | 2.29 |
| A+ · CL | 16 · | 88% (64%–96%) | 1.478 | 12.82 |
| A+ · ES | 27 | 67% (48%–81%) | 0.549 | 2.65 |
| A+ · ETHUSDT | 38 | 40% (26%–55%) | 0.004 | 1.01 |
| A+ · GC | 18 · | 56% (34%–75%) | 0.418 | 1.94 |
| A+ · NQ | 44 | 66% (51%–78%) | 0.623 | 2.83 |
| A+ · YM | 12 · | 67% (39%–86%) | 0.719 | 3.16 |
| B · BTCUSDT | 101 | 72% (63%–80%) | 0.861 | 4.11 |
| B · CL | 35 | 83% (67%–92%) | 1.232 | 8.19 |
| B · ES | 84 | 74% (64%–82%) | 0.927 | 4.54 |
| B · ETHUSDT | 152 | 61% (53%–69%) | 0.564 | 2.45 |
| B · GC | 52 | 79% (66%–88%) | 0.98 | 5.63 |
| B · NQ | 122 | 71% (63%–79%) | 0.867 | 4.02 |
| B · YM | 54 | 72% (59%–82%) | 0.882 | 4.17 |

### Por chop

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 50-61.8 | 566 | 66% (62%–70%) | 0.65 | 2.91 |
| <50 tendencia | 943 | 66% (63%–69%) | 0.695 | 3.03 |
| >=61.8 lateral | 172 | 72% (64%–78%) | 0.818 | 3.87 |

### Por estirado (ATR del VWAP)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1-2 | 372 | 66% (61%–70%) | 0.605 | 2.76 |
| <1 | 448 | 66% (61%–70%) | 0.601 | 2.76 |
| >=2 | 861 | 67% (64%–70%) | 0.778 | 3.36 |

### Por R hasta TP1

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1.5-2.5R | 631 | 65% (61%–68%) | 0.85 | 3.41 |
| <1.5R | 903 | 68% (65%–71%) | 0.477 | 2.51 |
| >=2.5R | 147 | 61% (53%–69%) | 1.341 | 4.46 |

### Por distancia al crearse (ATR)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 2-6 | 23 | 61% (41%–78%) | 0.416 | 2.06 |
| <2 | 1654 | 66% (64%–69%) | 0.694 | 3.07 |
| >=6 | 4 · | 75% (30%–95%) | 1.815 | 8.26 |

## Confluencias: acierto con y sin cada nivel

| nivel | n con | acierto con | acierto sin | diferencia |
|---|---|---|---|---|
| val | 216 | 75% | 65% | +10 pts |
| mOpen | 62 | 74% | 66% | +8 pts |
| pdMid | 174 | 74% | 66% | +8 pts |
| loL | 263 | 71% | 66% | +6 pts |
| f15m | 832 | 69% | 64% | +5 pts |
| sh5 | 476 | 70% | 65% | +4 pts |
| f4h | 240 | 70% | 66% | +4 pts |
| tdo | 320 | 69% | 66% | +3 pts |
| onh | 290 | 69% | 66% | +3 pts |
| pdc | 293 | 69% | 66% | +3 pts |
| sh1h | 139 | 68% | 66% | +2 pts |
| loH | 243 | 68% | 66% | +2 pts |
| ibh | 209 | 68% | 66% | +2 pts |
| poc | 213 | 68% | 66% | +1 pts |
| ema50h | 195 | 67% | 66% | +0 pts |
| pml | 42 | 67% | 66% | +0 pts |
| vwap | 388 | 66% | 66% | +0 pts |
| asH | 284 | 66% | 66% | 0 pts |
| ema200 | 315 | 66% | 66% | -1 pts |
| ibl | 213 | 66% | 66% | -1 pts |
| dvah | 394 | 66% | 67% | -1 pts |
| do | 284 | 65% | 67% | -2 pts |
| f5m | 873 | 66% | 67% | -2 pts |
| gz | 82 | 65% | 66% | -2 pts |
| f1h | 481 | 65% | 67% | -2 pts |
| wo | 116 | 64% | 67% | -3 pts |
| sl5 | 399 | 64% | 67% | -3 pts |
| vah | 188 | 64% | 67% | -3 pts |
| vwapUp | 385 | 64% | 67% | -3 pts |
| pwh | 75 | 63% | 67% | -4 pts |
| dval | 357 | 63% | 67% | -4 pts |
| onl | 227 | 63% | 67% | -4 pts |
| asL | 224 | 62% | 67% | -5 pts |
| vwapDn | 379 | 62% | 68% | -6 pts |
| sh4h | 76 | 60% | 67% | -6 pts |
| dpoc | 493 | 62% | 68% | -6 pts |
| pdh | 146 | 60% | 67% | -7 pts |
| sl4h | 105 | 60% | 67% | -7 pts |
| pdl | 150 | 59% | 67% | -8 pts |
| sl1h | 151 | 59% | 67% | -8 pts |
| pwl | 66 | 56% | 67% | -11 pts |

## Excursion

Perdedoras: se movieron a favor 0.72R en promedio; 165 de 565 llegaron a +1R antes del stop. Ganadoras: en contra 0.27R en promedio (n 1116).

## Pesos activos vs en prueba (politica: tomar desde la calificacion)

| desde | activos n | activos acierto | activos E[R] | prueba n | prueba acierto | prueba E[R] |
|---|---|---|---|---|---|---|
| A+ | 178 | 61% | 0.527 | 175 | 59% | 0.578 |
| A | 1081 | 64% | 0.616 | 1015 | 64% | 0.631 |
| B | 1681 | 66% | 0.693 | 1621 | 66% | 0.692 |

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

Las zonas del vivo repasadas sobre las velas de 5 min del bus (2469 tocadas y resueltas medidas, sin medir: sin velas en el bus 867). Limite en la entrada de la zona, puesta desde la vela del toque hasta la que resuelve la zona; sale en TP1 o al cierre que invalida (regla `rl` del historico). 'atraviesa' = el precio paso mas alla de la entrada; 'toca' = llego a ella. 'bracket' = stop y TP1 como ordenes reales (mecha al stop = -1R, stop y TP1 en la misma vela = stop). '+ BE a +1R' = el mismo bracket con el stop a la entrada en cuanto el precio toca +1R (desde la vela siguiente al llenado). 'parcial 1/2 en +1R + BE' = el plan de salida de Jesus (trader-profile.exitPlan): cobra la mitad en +1R si llega antes que TP1 y el resto va a BE hasta TP1. Llenado = de las zonas elegibles, en cuantas se lleno la orden; acierto y E[R] solo de las llenadas.

| | elegibles | llenado | n | acierto | E[R] | PF |
|---|---|---|---|---|---|---|
| limite, armadas (atraviesa) | 1231 | 75% | 918 | 61% (58%–64%) | 0.338 | 1.62 |
| limite, armadas (toca, regla del historico) | 1231 | 76% | 930 | 62% (59%–65%) | 0.353 | 1.65 |
| limite, armadas, bracket stop/TP1 | 1231 | 75% | 918 | 55% (52%–58%) | 0.353 | 1.81 |
| limite, armadas, bracket + BE a +1R | 1231 | 75% | 918 | 49% (46%–53%) | 0.333 | 1.95 |
| limite, armadas, parcial 1/2 en +1R + BE | 1231 | 75% | 918 | 63% (60%–66%) | 0.323 | 1.92 |
| limite, todas las tocadas (atraviesa) | 2469 | 74% | 1834 | 57% (55%–59%) | 0.216 | 1.37 |
| gatillo (cierre de la vela de 5 min) | 1231 | 97% | 1199 | 65% (62%–68%) | 0.02 | 1.05 |

| grado | elegibles | limite llenado | limite n | limite acierto (IC 95%) | limite E[R] | bracket E[R] | gatillo n | gatillo E[R] | historico limite E[R] (armadas) |
|---|---|---|---|---|---|---|---|---|---|
| A+ | 121 | 75% | 91 | 57% (47%–67%) | 0.145 | 0.318 | 117 | -0.115 | 0.137 (n 545) |
| A | 679 | 74% | 499 | 59% (55%–63%) | 0.26 | 0.296 | 660 | -0.035 | 0.249 (n 1875) |
| B | 431 | 76% | 328 | 66% (61%–71%) | 0.511 | 0.448 | 422 | 0.144 | 0.212 (n 1193) |

## Historico (backtest)

El mismo motor sobre las velas de 5 min del bus, 2026-09-10 a 2026-12-20 (101 dias): 7362 zonas tocadas, 4422 armadas, 4190 resueltas. TWAP y perfil por tiempo (sin volumen), sin regimen ni VIX, grafico de 5 min con velas cerradas.
E[R] **real**: entrando al cierre de la vela del gatillo y saliendo en TP1 o al cierre que invalida. Sirve para proponer experimentos; el vivo es el que confirma.

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| Todos (R real) | 4190 | 63% (61%–64%) | -0.134 | 0.72 |
| Todos (R teorico, entrada de la zona) | 4190 | 63% (61%–64%) | 0.586 | 2.57 |
| Tocadas que NUNCA se armaron | 2814 | 49% (47%–51%) | 0.197 | 1.38 |

### Historico: como entrar (R real)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| gatillo (cierre de la vela de 5 min) | 4190 | 61% (59%–62%) | -0.134 | 0.72 |
| limite en la entrada, todas las tocadas | 6019 | 50% (49%–51%) | 0.011 | 1.02 |
| limite en la entrada, solo las que se armaron | 3613 | 57% (55%–58%) | 0.22 | 1.36 |
| limite en la entrada, las que NUNCA se armaron | 2406 | 40% (38%–42%) | -0.303 | 0.66 |
| gatillo y luego limite si regresa a la entrada | 2754 | 43% (42%–45%) | -0.175 | 0.78 |

Gatillo + regreso a la entrada: el precio volvio a la entrada en 66% de las 4190 armadas (las demas se pierden: no hay trade).

| grado | gatillo n | gatillo E[R] | limite n | limite acierto | limite E[R] |
|---|---|---|---|---|---|
| A+ | 637 | -0.149 | 841 | 46% | -0.084 |
| A | 2143 | -0.1 | 3021 | 51% | 0.034 |
| B | 1410 | -0.178 | 2157 | 50% | 0.015 |

### Historico por grado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A | 2143 | 63% (61%–65%) | -0.1 | 0.79 |
| A+ | 637 | 61% (57%–64%) | -0.149 | 0.7 |
| B | 1410 | 63% (60%–66%) | -0.178 | 0.64 |

### Historico por mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BTCUSDT | 888 | 60% (57%–63%) | -0.172 | 0.67 |
| ES | 801 | 64% (61%–67%) | -0.131 | 0.72 |
| ETHUSDT | 964 | 62% (59%–65%) | -0.14 | 0.72 |
| GC | 787 | 63% (60%–66%) | -0.142 | 0.7 |
| NQ | 750 | 66% (62%–69%) | -0.076 | 0.83 |

### Historico por lado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| long | 1922 | 60% (58%–62%) | -0.175 | 0.66 |
| short | 2268 | 65% (63%–67%) | -0.099 | 0.78 |

### Historico por direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| a favor | 2375 | 62% (60%–64%) | -0.119 | 0.76 |
| contra | 347 | 68% (63%–72%) | -0.148 | 0.63 |
| neutral | 1468 | 63% (60%–65%) | -0.153 | 0.69 |

### Historico por regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| sin dato | 4190 | 63% (61%–64%) | -0.134 | 0.72 |

### Historico por regimen grafico

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| sin dato | 4190 | 63% (61%–64%) | -0.134 | 0.72 |

### Historico por sesion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| asia | 1587 | 63% (61%–66%) | -0.126 | 0.73 |
| london | 1117 | 64% (62%–67%) | -0.119 | 0.75 |
| ny | 1301 | 62% (59%–64%) | -0.14 | 0.71 |
| off | 185 | 58% (51%–65%) | -0.239 | 0.61 |

### Historico por grado x regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · sin dato | 2143 | 63% (61%–65%) | -0.1 | 0.79 |
| A+ · sin dato | 637 | 61% (57%–64%) | -0.149 | 0.7 |
| B · sin dato | 1410 | 63% (60%–66%) | -0.178 | 0.64 |

### Historico por grado x direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · a favor | 1445 | 62% (60%–65%) | -0.11 | 0.77 |
| A · contra | 3 · | 100% (44%–100%) | 0.277 | 99.0 |
| A · neutral | 695 | 65% (61%–68%) | -0.082 | 0.81 |
| A+ · a favor | 635 | 61% (57%–65%) | -0.142 | 0.71 |
| A+ · neutral | 2 · | 0% (0%–66%) | -2.515 | – |
| B · a favor | 295 | 64% (58%–69%) | -0.12 | 0.77 |
| B · contra | 344 | 67% (62%–72%) | -0.152 | 0.62 |
| B · neutral | 771 | 61% (57%–64%) | -0.212 | 0.6 |

### Historico por grado x mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BTCUSDT | 483 | 60% (56%–65%) | -0.129 | 0.74 |
| A · ES | 368 | 64% (59%–69%) | -0.118 | 0.75 |
| A · ETHUSDT | 507 | 63% (58%–67%) | -0.094 | 0.8 |
| A · GC | 405 | 65% (60%–70%) | -0.076 | 0.83 |
| A · NQ | 380 | 65% (60%–70%) | -0.081 | 0.82 |
| A+ · BTCUSDT | 103 | 57% (48%–66%) | -0.197 | 0.65 |
| A+ · ES | 141 | 61% (53%–69%) | -0.176 | 0.62 |
| A+ · ETHUSDT | 126 | 54% (45%–62%) | -0.269 | 0.55 |
| A+ · GC | 126 | 61% (52%–69%) | -0.135 | 0.72 |
| A+ · NQ | 141 | 69% (61%–76%) | 0.006 | 1.01 |
| B · BTCUSDT | 302 | 60% (55%–66%) | -0.232 | 0.59 |
| B · ES | 292 | 66% (60%–71%) | -0.125 | 0.73 |
| B · ETHUSDT | 331 | 64% (58%–69%) | -0.161 | 0.68 |
| B · GC | 256 | 60% (54%–66%) | -0.25 | 0.51 |
| B · NQ | 229 | 65% (59%–71%) | -0.118 | 0.73 |

### Historico por chop

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 50-61.8 | 1394 | 61% (59%–64%) | -0.172 | 0.66 |
| <50 tendencia | 2445 | 63% (61%–65%) | -0.123 | 0.74 |
| >=61.8 lateral | 351 | 66% (61%–71%) | -0.061 | 0.86 |

### Historico por estirado (ATR del VWAP)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1-2 | 779 | 62% (58%–65%) | -0.191 | 0.62 |
| <1 | 1086 | 63% (60%–66%) | -0.117 | 0.75 |
| >=2 | 2325 | 63% (61%–65%) | -0.122 | 0.75 |

### Historico por R hasta TP1

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1.5-2.5R | 1547 | 60% (58%–63%) | -0.133 | 0.75 |
| <1.5R | 2323 | 65% (63%–67%) | -0.139 | 0.69 |
| >=2.5R | 320 | 60% (54%–65%) | -0.101 | 0.81 |

### Historico por distancia al crearse (ATR)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 2-6 | 66 | 61% (48%–72%) | -0.255 | 0.49 |
| <2 | 4109 | 63% (61%–64%) | -0.133 | 0.73 |
| >=6 | 15 · | 80% (55%–93%) | 0.055 | 1.2 |

### Historico: confluencias

| nivel | n con | acierto con | acierto sin | diferencia |
|---|---|---|---|---|
| mOpen | 161 | 70% | 62% | +7 pts |
| pwl | 197 | 68% | 63% | +5 pts |
| loH | 614 | 67% | 62% | +5 pts |
| pwh | 79 | 67% | 63% | +4 pts |
| pml | 99 | 67% | 63% | +4 pts |
| vah | 393 | 66% | 62% | +4 pts |
| onl | 664 | 66% | 62% | +3 pts |
| f15m | 2211 | 64% | 61% | +3 pts |
| poc | 465 | 65% | 62% | +3 pts |
| pmh | 32 | 66% | 63% | +3 pts |
| ibl | 558 | 65% | 62% | +3 pts |
| val | 479 | 65% | 62% | +3 pts |
| f1h | 1239 | 64% | 62% | +2 pts |
| ibh | 497 | 65% | 63% | +2 pts |
| ema200 | 794 | 64% | 62% | +2 pts |
| loL | 641 | 65% | 62% | +2 pts |
| pdMid | 420 | 64% | 63% | +2 pts |
| vwap | 1016 | 64% | 62% | +2 pts |
| asL | 678 | 64% | 62% | +2 pts |
| do | 815 | 64% | 62% | +2 pts |
| dvah | 921 | 64% | 62% | +2 pts |
| sl1h | 427 | 64% | 63% | +2 pts |
| pdc | 834 | 64% | 63% | +1 pts |
| tdo | 734 | 64% | 63% | +1 pts |
| vwapUp | 949 | 63% | 63% | +1 pts |
| dval | 973 | 63% | 63% | +1 pts |
| sh5 | 1134 | 63% | 63% | +0 pts |
| onh | 674 | 62% | 63% | -1 pts |
| f5m | 2800 | 62% | 64% | -1 pts |
| vwapDn | 971 | 62% | 63% | -1 pts |
| pdh | 397 | 62% | 63% | -2 pts |
| f4h | 617 | 61% | 63% | -2 pts |
| ema50h | 553 | 61% | 63% | -2 pts |
| sh4h | 240 | 61% | 63% | -2 pts |
| sh1h | 398 | 61% | 63% | -2 pts |
| asH | 683 | 61% | 63% | -2 pts |
| pdl | 402 | 61% | 63% | -2 pts |
| sl5 | 1083 | 61% | 64% | -3 pts |
| dpoc | 1102 | 60% | 64% | -3 pts |
| sl4h | 299 | 59% | 63% | -4 pts |
| gz | 270 | 58% | 63% | -5 pts |
| wo | 290 | 63% | 63% | 0 pts |

Excursion historica: perdedoras a favor 1.0R en promedio, 707 de 1558 llegaron a +1R antes del stop; ganadoras en contra 0.26R (n 2632).
