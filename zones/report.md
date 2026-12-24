# Zonas de Mi Mesa · reporte del agente

Generado 2026-12-24T02:33:39Z · pesos `v1` · en prueba `s1`

46 dias · 17649 zonas · 2242 armadas (1755 resueltas, 487 abiertas) · 2000 trades de Mi Mesa.

`·` = muestra menor a 20: no sacar conclusiones. Acierto con intervalo 95% (Wilson). E[R] = R promedio por setup.

## Setups armados (gatillo de 5 min)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| Todos | 1755 | 66% (64%–68%) | 0.688 | 3.04 |
| Ultimos dias (desde 2026-12-10) | 681 | 67% (63%–70%) | 0.708 | 3.14 |
| Tocadas que NUNCA se armaron | 1710 | 62% (60%–64%) | 0.525 | 2.38 |

### Por grado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A | 941 | 64% (61%–67%) | 0.621 | 2.73 |
| A+ | 183 | 60% (53%–67%) | 0.514 | 2.29 |
| B | 631 | 71% (67%–74%) | 0.838 | 3.89 |

### Por mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BTCUSDT | 259 | 66% (60%–72%) | 0.694 | 3.07 |
| CL | 132 | 74% (66%–81%) | 0.888 | 4.45 |
| ES | 234 | 72% (66%–77%) | 0.818 | 3.9 |
| ETHUSDT | 448 | 61% (56%–65%) | 0.544 | 2.38 |
| GC | 175 | 70% (62%–76%) | 0.752 | 3.48 |
| NQ | 355 | 61% (56%–66%) | 0.56 | 2.44 |
| YM | 152 | 74% (67%–81%) | 0.95 | 4.7 |

### Por lado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| long | 781 | 64% (61%–68%) | 0.644 | 2.8 |
| short | 974 | 68% (65%–71%) | 0.723 | 3.24 |

### Por direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| a favor | 876 | 64% (60%–67%) | 0.622 | 2.71 |
| contra | 105 | 72% (63%–80%) | 0.87 | 4.15 |
| neutral | 774 | 68% (65%–72%) | 0.738 | 3.33 |

### Por regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| CHOP | 6 · | 50% (19%–81%) | 0.215 | 1.43 |
| sin dato | 1744 | 66% (64%–68%) | 0.688 | 3.04 |

### Por regimen grafico

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| BEAR | 447 | 64% (60%–69%) | 0.632 | 2.78 |
| BULL | 473 | 67% (63%–71%) | 0.756 | 3.29 |
| CHOP | 124 | 74% (66%–81%) | 0.894 | 4.46 |
| MIXED | 261 | 65% (59%–71%) | 0.646 | 2.85 |
| sin dato | 450 | 66% (61%–70%) | 0.639 | 2.86 |

### Por sesion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| asia | 694 | 64% (61%–68%) | 0.639 | 2.79 |
| london | 483 | 68% (63%–72%) | 0.747 | 3.31 |
| ny | 502 | 69% (65%–73%) | 0.743 | 3.41 |
| off | 76 | 55% (44%–66%) | 0.385 | 1.86 |

### Por grado x regimen

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BEAR | 5 · | 80% (38%–96%) | 1.072 | 6.36 |
| A · CHOP | 4 · | 25% (5%–70%) | -0.495 | 0.34 |
| A · sin dato | 932 | 64% (61%–67%) | 0.623 | 2.74 |
| A+ · sin dato | 183 | 60% (53%–67%) | 0.514 | 2.29 |
| B · CHOP | 2 · | 100% (34%–100%) | 1.635 | 99.0 |
| B · sin dato | 629 | 71% (67%–74%) | 0.836 | 3.87 |

### Por grado x direccion

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · a favor | 564 | 64% (60%–68%) | 0.644 | 2.82 |
| A · neutral | 377 | 64% (59%–68%) | 0.586 | 2.61 |
| A+ · a favor | 181 | 60% (53%–67%) | 0.508 | 2.28 |
| A+ · neutral | 2 · | 50% (10%–90%) | 1.0 | 3.0 |
| B · a favor | 131 | 64% (56%–72%) | 0.682 | 2.9 |
| B · contra | 105 | 72% (63%–80%) | 0.87 | 4.15 |
| B · neutral | 395 | 73% (68%–77%) | 0.882 | 4.25 |

### Por grado x mercado

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| A · BTCUSDT | 130 | 64% (55%–72%) | 0.633 | 2.75 |
| A · CL | 75 | 68% (57%–78%) | 0.617 | 2.93 |
| A · ES | 120 | 71% (62%–78%) | 0.778 | 3.67 |
| A · ETHUSDT | 253 | 63% (57%–69%) | 0.603 | 2.64 |
| A · GC | 100 | 66% (56%–74%) | 0.646 | 2.9 |
| A · NQ | 181 | 54% (46%–61%) | 0.35 | 1.75 |
| A · YM | 82 | 76% (65%–84%) | 0.995 | 5.08 |
| A+ · BTCUSDT | 23 | 61% (41%–78%) | 0.507 | 2.29 |
| A+ · CL | 17 · | 82% (59%–94%) | 1.332 | 8.55 |
| A+ · ES | 28 | 68% (49%–82%) | 0.564 | 2.76 |
| A+ · ETHUSDT | 38 | 40% (26%–55%) | 0.004 | 1.01 |
| A+ · GC | 18 · | 56% (34%–75%) | 0.418 | 1.94 |
| A+ · NQ | 47 | 64% (50%–76%) | 0.587 | 2.62 |
| A+ · YM | 12 · | 67% (39%–86%) | 0.719 | 3.16 |
| B · BTCUSDT | 106 | 71% (62%–79%) | 0.81 | 3.77 |
| B · CL | 40 | 82% (68%–91%) | 1.209 | 7.91 |
| B · ES | 86 | 74% (64%–82%) | 0.955 | 4.73 |
| B · ETHUSDT | 157 | 62% (54%–69%) | 0.578 | 2.51 |
| B · GC | 57 | 81% (69%–89%) | 1.043 | 6.4 |
| B · NQ | 127 | 71% (62%–78%) | 0.85 | 3.92 |
| B · YM | 58 | 74% (62%–84%) | 0.935 | 4.62 |

### Por chop

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 50-61.8 | 589 | 66% (62%–69%) | 0.642 | 2.86 |
| <50 tendencia | 990 | 66% (63%–68%) | 0.693 | 3.02 |
| >=61.8 lateral | 176 | 72% (64%–78%) | 0.814 | 3.87 |

### Por estirado (ATR del VWAP)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1-2 | 384 | 66% (61%–70%) | 0.602 | 2.75 |
| <1 | 470 | 65% (61%–70%) | 0.585 | 2.69 |
| >=2 | 901 | 67% (64%–70%) | 0.778 | 3.35 |

### Por R hasta TP1

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 1.5-2.5R | 660 | 64% (60%–68%) | 0.833 | 3.32 |
| <1.5R | 937 | 69% (66%–72%) | 0.486 | 2.56 |
| >=2.5R | 158 | 60% (52%–67%) | 1.277 | 4.15 |

### Por distancia al crearse (ATR)

| | n | acierto | E[R] | PF |
|---|---|---|---|---|
| 2-6 | 23 | 61% (41%–78%) | 0.416 | 2.06 |
| <2 | 1728 | 66% (64%–68%) | 0.689 | 3.04 |
| >=6 | 4 · | 75% (30%–95%) | 1.815 | 8.26 |

## Confluencias: acierto con y sin cada nivel

| nivel | n con | acierto con | acierto sin | diferencia |
|---|---|---|---|---|
| val | 219 | 75% | 65% | +10 pts |
| mOpen | 64 | 75% | 66% | +9 pts |
| pdMid | 187 | 74% | 65% | +9 pts |
| loL | 285 | 70% | 65% | +5 pts |
| f15m | 858 | 68% | 64% | +4 pts |
| sh5 | 491 | 69% | 65% | +4 pts |
| sh1h | 144 | 69% | 66% | +4 pts |
| f4h | 249 | 69% | 66% | +3 pts |
| pdc | 306 | 69% | 66% | +3 pts |
| onh | 294 | 69% | 66% | +3 pts |
| poc | 222 | 68% | 66% | +3 pts |
| loH | 248 | 68% | 66% | +2 pts |
| tdo | 337 | 68% | 66% | +2 pts |
| ibh | 223 | 68% | 66% | +2 pts |
| ibl | 222 | 67% | 66% | +1 pts |
| ema50h | 204 | 67% | 66% | +0 pts |
| pml | 42 | 67% | 66% | +0 pts |
| dvah | 404 | 66% | 66% | +0 pts |
| asH | 289 | 66% | 66% | 0 pts |
| do | 297 | 66% | 66% | -1 pts |
| f5m | 913 | 66% | 67% | -1 pts |
| vwap | 407 | 66% | 66% | -1 pts |
| ema200 | 325 | 66% | 66% | -1 pts |
| f1h | 507 | 65% | 67% | -2 pts |
| pwh | 81 | 64% | 66% | -2 pts |
| wo | 125 | 64% | 66% | -2 pts |
| gz | 85 | 64% | 66% | -3 pts |
| sl5 | 411 | 64% | 67% | -3 pts |
| vwapUp | 396 | 64% | 67% | -3 pts |
| dval | 379 | 63% | 67% | -4 pts |
| vah | 206 | 62% | 67% | -5 pts |
| sh4h | 78 | 62% | 66% | -5 pts |
| vwapDn | 403 | 62% | 67% | -5 pts |
| onl | 246 | 61% | 67% | -6 pts |
| asL | 237 | 61% | 67% | -6 pts |
| sl4h | 105 | 60% | 67% | -7 pts |
| dpoc | 511 | 61% | 68% | -7 pts |
| pdh | 149 | 60% | 67% | -7 pts |
| pdl | 155 | 59% | 67% | -8 pts |
| sl1h | 160 | 58% | 67% | -9 pts |
| pwl | 68 | 56% | 67% | -11 pts |

## Excursion

Perdedoras: se movieron a favor 0.72R en promedio; 172 de 593 llegaron a +1R antes del stop. Ganadoras: en contra 0.27R en promedio (n 1162).

## Pesos activos vs en prueba (politica: tomar desde la calificacion)

| desde | activos n | activos acierto | activos E[R] | prueba n | prueba acierto | prueba E[R] |
|---|---|---|---|---|---|---|
| A+ | 183 | 60% | 0.514 | 179 | 59% | 0.572 |
| A | 1124 | 64% | 0.603 | 1058 | 64% | 0.619 |
| B | 1755 | 66% | 0.688 | 1691 | 66% | 0.687 |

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

Las zonas del vivo repasadas sobre las velas de 5 min del bus (2559 tocadas y resueltas medidas, sin medir: sin velas en el bus 906). Limite en la entrada de la zona, puesta desde la vela del toque hasta la que resuelve la zona; sale en TP1 o al cierre que invalida (regla `rl` del historico). 'atraviesa' = el precio paso mas alla de la entrada; 'toca' = llego a ella. 'bracket' = stop y TP1 como ordenes reales (mecha al stop = -1R, stop y TP1 en la misma vela = stop). '+ BE a +1R' = el mismo bracket con el stop a la entrada en cuanto el precio toca +1R (desde la vela siguiente al llenado). 'parcial 1/2 en +1R + BE' = el plan de salida de Jesus (trader-profile.exitPlan): cobra la mitad en +1R si llega antes que TP1 y el resto va a BE hasta TP1. Llenado = de las zonas elegibles, en cuantas se lleno la orden; acierto y E[R] solo de las llenadas.

| | elegibles | llenado | n | acierto | E[R] | PF |
|---|---|---|---|---|---|---|
| limite, armadas (atraviesa) | 1282 | 75% | 958 | 62% (58%–65%) | 0.35 | 1.64 |
| limite, armadas (toca, regla del historico) | 1282 | 76% | 970 | 62% (59%–65%) | 0.364 | 1.68 |
| limite, armadas, bracket stop/TP1 | 1282 | 75% | 958 | 55% (52%–58%) | 0.345 | 1.79 |
| limite, armadas, bracket + BE a +1R | 1282 | 75% | 958 | 49% (46%–52%) | 0.325 | 1.92 |
| limite, armadas, parcial 1/2 en +1R + BE | 1282 | 75% | 958 | 63% (60%–66%) | 0.317 | 1.89 |
| limite, todas las tocadas (atraviesa) | 2559 | 74% | 1905 | 57% (55%–59%) | 0.225 | 1.38 |
| gatillo (cierre de la vela de 5 min) | 1282 | 97% | 1248 | 65% (62%–68%) | 0.027 | 1.07 |

| grado | elegibles | limite llenado | limite n | limite acierto (IC 95%) | limite E[R] | bracket E[R] | gatillo n | gatillo E[R] | historico limite E[R] (armadas) |
|---|---|---|---|---|---|---|---|---|---|
| A+ | 123 | 75% | 92 | 56% (46%–66%) | 0.123 | 0.303 | 119 | -0.123 | 0.137 (n 545) |
| A | 706 | 74% | 522 | 59% (55%–63%) | 0.267 | 0.282 | 686 | -0.023 | 0.249 (n 1875) |
| B | 453 | 76% | 344 | 67% (62%–72%) | 0.537 | 0.453 | 443 | 0.146 | 0.212 (n 1193) |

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
