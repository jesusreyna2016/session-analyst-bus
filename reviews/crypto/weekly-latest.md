# Revisión semanal cripto · domingo 2026-12-27 (CT)

Semana cripto lunes 2026-12-21 00:00 UTC a lunes 2026-12-28 00:00 UTC (14 corridas).

## Ventaja

Histórico completo (`method/crypto_edge.py --out reviews/crypto/edge-latest.md`):
**Plan menos control: -0.10R ± 0.22 · sin diferencia (ruido).** La regla A+ de la 1c (vigente
desde el 12-dic: a favor de las 24 h, checklist no en contra, ≤ 2 % del precio) sigue sin superar
al control de forma clara: zonas que cumplen la regla 72 % acierto, +0.05R ± 0.28 (n=43 resueltas)
contra el control al azar 68 % acierto, -0.04R ± 0.16 (n=105). Nominalmente mejor, pero el margen
(+0.09R) cae dentro de 1 error típico combinado: ruido, no evidencia suficiente todavía. El plan
entero sigue sin ventaja medida frente al control (plan 64 % acierto -0.15R n=140 vs control
68 % -0.04R n=105).

## Marcador de la semana

Predicciones de texto: **18/56 (32 %)**. Zonas resueltas (no rotas, no abiertas): **10/29 (34 %)**.
Por símbolo (acumulado histórico, no solo la semana): ETH 43/189 (23 %), BTC 44/174 (25 %), sin
diferencia real entre monedas.
**Close contra ny (solo esta semana):** close 5/16 (31 %), ny 5/13 (38 %) — muestra corta (n<20
cada uno), no se puede concluir que la ny mejore el plan del close. En el histórico completo la
ny sí resuelve mejor que el close (69 % n=201 vs 60 % n=209, -0.01R vs -0.22R): vigilar si se
sostiene con más semanas.

## Fin de semana contra entre semana

Esta semana: entre semana (lun-vie) 8/24 (33 %) de zonas resueltas ganaron; fin de semana (sáb-dom)
2/5 (40 %). Diferencia dentro del ruido, ambas muestras muy cortas (n<20): sin conclusión.

## Dónde fallo

Peores contextos medidos (histórico completo, n ≥ 20): titular de ETF 15 % (n=55, el peor con
muestra grande) y hueco de CME por debajo del precio 18 % (n=50). Mejores: racha de salidas de
ETF 34 % (n=35) y liquidaciones mayoría largas 38 % (n=24). Ningún contexto medido pasa de 40 %
de acierto con n grande: el punto ciego de contexto sigue intacto, igual que las semanas
anteriores. Por tipo de zona (familia): sweep 77 % acierto pero -0.05R (n=39, gana en tasa, pierde
en R neto por el stop barato típico de barridas); reversión 52 % acierto y -0.26R (n=63, la peor
familia en R); continuación 69 % acierto -0.08R (n=35).

## Contexto fuera del gráfico

La semana tuvo varios titulares de hackeo (Coinbase, Binance/WSJ, Lido/Launchnodes, Butter
Network) que activaron la regla dura de riesgo ALTO repetidas veces sin que el precio reaccionara
de forma consistente a la baja: ninguno fue de la red de ETH directamente. Miedo extremo se
mantuvo entre 10 y 16/100 toda la semana mientras el precio subía con fuerza varios días (25-dic,
26-dic antes del giro, 27-dic): el miedo extremo no explicó nada esta semana, otro dato a favor
de dejarlo fuera del sesgo. Los datos de flujo de ETF siguieron casi todos con la misma cifra de
Nochebuena (DefiLlama sin publicar fin de semana ni, esta vez, tampoco el lunes a esta hora):
poco informativos toda la semana.

## Semana que entra

Minuta de la Fed (FOMC Meeting Minutes) miércoles 30 de diciembre a las 19:00 UTC, alto impacto
USD. Inventarios de crudo el mismo día (poco relevante para cripto directo, sí para el contexto
macro general). Boletín semanal de la API martes 29-dic y almacenamiento de gas natural
31-dic (sin relevancia directa cripto). Fin de año/trimestre el 31-dic: posibles flujos de
rebalanceo, fía menos de rupturas limpias esos días.

## Propuestas de método

Sin propuestas: la regla A+ de la 1c sigue sin superar al control de forma clara (+0.05R n=43
vs -0.04R n=105 del control, diferencia dentro de 1 error típico combinado). Mantenerla como
está hasta que la muestra crezca. Ningún contexto de `byContext` cruza el umbral de 40 % de
acierto con n ≥ 20 en ninguna dirección que justifique un cambio de regla esta semana.
