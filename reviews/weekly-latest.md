# Meta-revision semanal · 2026-12-21 a 2026-12-25

Semana de Navidad: 3 dias normales (lunes a miercoles) seguidos de cierre anticipado el
24-dic (CME ~12:15-12:30 CT, con un hueco de datos en Londres) y feriado completo el 25-dic
(0 velas en las 3 sesiones, confirma H-2026-12-25-navidad-feriado-sin-trigger 2/2). El lunes
fue el peor dia del playbook de reversion del periodo (0 de 15 zonas propuestas "worked"), con
GC confirmando su patron de corto-muere-intrasesion por 6a vez con un round-trip violento
(3708 -> 3628.8). El martes NQ/ES/YM comprimieron el margen a su invalidacion de tendencia a
minimos del ciclo (58.75/67.5/49 pts) mientras GC reafirmo el corto bajista SIN el round-trip
violento por primera vez en 8 intentos y CL sostuvo su shock de petroleo sin catalizador sin
revertir dentro de sesion, tambien por primera vez en la serie. El miercoles fue blow-off
generalizado (los 5 instrumentos >=6x ATR de 5m a la vez): NQ/ES resolvieron con autoridad
(maximos nuevos) mientras CL colapso con el EIA real matando su tesis larga de 5 dias en NY.

## Marcador de la semana por instrumento

(`biasHitPct`/`scenarioAHitPct`/`zoneHitPct` = ventana rodante `hitLog`, 44 dias graded a
2026-12-25; "EM semana" = agregado de `hitLog` de esta semana especifica, lunes a viernes,
11 de las 15 oportunidades habituales por el hueco de Londres del 24-dic y el feriado completo
del 25-dic; comparacion contra `reviews/2026-12-19-semana.md`.)

- **NQ**: sesgo 52% (n=107) baja vs 54% (n=108) · escenario A 61% (n=79) sube leve vs 60%
  (n=82) · zona 24% (n=55) igual vs 24% (n=66) · EM esta semana 36% (4/11) igual vs 36% (4/11).
  Tercera semana de tendencia alcista sin dar el pullback esperado hasta que por fin llego,
  temprano y rapido el miercoles en Asia (no en el horario que el `focus` mas vigilaba), y
  siguio extendiendo el jueves pese al blow-off del miercoles (12.6x ATR): confirma
  `H-2026-12-23-stretch-5-simbolos-blowoff` EN CONTRA (0/2). Escenario A fue el mas fiable del
  bus esta semana.
- **ES**: sesgo 53% (n=101) sube leve vs 52% (n=102) · escenario A 52% (n=77) sube leve vs 50%
  (n=80) · zona 28% (n=47) sube leve vs 27% (n=51) · EM esta semana 18% (2/11) baja fuerte vs
  45% (5/11). Mismo guion que NQ un escalon detras toda la semana (margen a invalidacion 67.5
  pts el martes vs 58.75 de NQ), resolvio el miercoles con maximo nuevo 7455. Escenario A sube
  pero sigue siendo el mas debil del complejo de indices.
- **GC**: sesgo 59% (n=109) igual vs 59% (n=112) · escenario A 54% (n=85) baja leve vs 57%
  (n=87) · zona 24% (n=51) baja vs 30% (n=54) · EM esta semana 9% (1/11) baja fuerte vs 36%
  (4/11). El giro de caracter mas interesante de la semana: confirmo por 6a vez el round-trip
  violento el lunes, pero dio la primera ruptura SIN round-trip tras 8 intentos del patron
  contrario el martes (minimo nuevo 3583.9, rebote de gestion limpio hasta casi 3638), seguido
  de balance/indecision miercoles-jueves. El mas flojo del bus en zona esta semana.
- **YM**: sesgo 55% (n=97) sube vs 53% (n=98) · escenario A 54% (n=92) baja leve vs 55% (n=95)
  · zona 18% (n=55) baja leve vs 19% (n=54) · EM esta semana 27% (3/11) se desploma vs 55%
  (6/11), la caida mas fuerte del bus. Lunes barrio el maximo de ciclo con el margen mas
  estrecho medido en la serie (49 pts) sin romper, cerro practicamente plano; siguio con los
  otros indices el jueves sin dar el fade esperado.
- **CL**: sesgo 55% (n=99) sube leve vs 54% (n=100) · escenario A 47% (n=93) baja vs 51%
  (n=96) · zona 32% (n=53) baja leve vs 33% (n=55) · EM esta semana 36% (4/11) igual vs 36%
  (4/11). Lunes-martes sostuvo el shock de petroleo sin catalizador sin revertir dentro de
  sesion (contra-evidencia de `R-CL-reversal-completo-sin-catalizador`), miercoles el EIA real
  mato la tesis larga de 5 dias con un colapso en NY. Sigue siendo el instrumento donde el
  escenario A muere mas rapido justo en el momento del catalizador.
- **Global**: `predictionScore` ponderado 57.5% (n=2992), practicamente igual al 57.3%
  (n=2904) de la semana pasada (+88 muestras nuevas).

## Donde fallo y lo que mejor paga

Blind spots con mas muestra: `scenA|ES|calendar=normal` 40% (n=42, vs 52% promedio), 4a semana
con la misma brecha (39%->40%, n=44->42): el escenario A de ES sigue fallando mas de 6 de cada
10 veces en dias de calendario normal, sin via auto-aplicable (`convictionCap` solo cubre
`bias`, no `scenA`). `bias|GC|frame=conflict` 39% (n=33, vs 59% promedio), el conflicto de
marcos sigue siendo el peor contexto medido de GC, consistente con el giro de caracter de esta
semana. `bias|YM|crossAsset=with` 40% (n=25, vs 55% promedio): operar YM cuando el cross-asset
va A FAVOR de su sesgo rinde peor que cuando va en contra (65%, tambien en fortalezas). Aparte
(via `contextScore`, no entra en el top-20 de `blindSpots` esta semana): `zone|ALL|crossAsset=
against` sube a 16% (n=49) desde 11% (n=36), 4a semana seguida con muestra creciendo y sin
mecanismo auto-aplicable (se repite la propuesta de metodo). Mejores fortalezas:
`bias|GC|whipsaw=low` 70% (n=53, vs 59% promedio) y `scenA|ES|calendar=major` 66% (n=35, vs
52% promedio), ambas repiten semana a semana.

## Expectativa en R

`python3 method/weekly_r.py`: plan -0.49R (n=24, 25% ganan), se invierte fuerte vs +0.52R
(n=18, 39% ganan) la semana pasada, el peor numero de plan medido en varias semanas (coincide
con el dia 0/15 del lunes y la familia `sweep_*` rota). Ejecucion +0.05R (n=40, 35% ganan),
partida en contra +0.04R (n=35, 31% ganan) y fuera de zona +0.05R (n=4, 50% ganan), con 1 trade
in-plan (+0.37R, 100% gana, muestra minima) y 2 posiciones sin stop del plan para medir.
Brecha -0.54R por trade (plan peor que ejecucion), se invierte vs +0.58R de la semana pasada:
por primera vez en el periodo medido la ejecucion gano al plan, aunque con muestra chica de
in-plan. Plan cripto -0.02R (n=15, 53% ganan), estable vs -0.01R la semana pasada.

## Plan vs ejecucion

`scorecard.execution.planFit` (ventana rodante ~45 dias, 1019 posiciones clasificadas de 855
totales): NQ `in-plan` sigue perdiendo mas (19.6% acierto, -20.07 pts medios, n=51) que
`off-zone` (27.1%, -12.94 pts, n=387) y que `against` (24.5%, -10.6 pts, n=453); la inversion
del patron de fondo entra ya en su 3a semana consecutiva, entrar en la zona del plan sigue sin
proteger mejor. Cripto de referencia secundaria: BTCUSDT `in-plan` 0% acierto (n=4, -177.51
pts medios, la peor celda del bus) vs `off-zone` 50% (n=16, +48.16 pts).

## Contexto fuera del grafico

El calendario explico una parte del movimiento y los titulares la otra: el shock de petroleo
lunes-martes (titular, sin calendario) explico que CL sostuviera el movimiento sin revertir; el
EIA real del miercoles (calendarizado) explico el colapso de CL en NY; GDP final + Core PCE +
Durable Goods + Dallas Fed PCE del jueves no trajeron sorpresa (`macro.reactions` vacio) y no
explicaron el `miss` de sesgo en NY; el titular de Trump sobre controles de exportacion de
chips del viernes (risk-off para NQ) no tuvo mercado real donde aplicarse (feriado). El tono
cross-asset (VIX -27% en 5 dias, risk-on de fondo) fue A FAVOR del resultado martes-miercoles
(rally de indices), pero no crea setup por si solo, como manda la regla 8c.

## Ejecucion de la semana

`live/journal.json` trajo 4 de los 5 dias (falta el 24-dic; su unico fill quedo registrado
dentro de la entrada del 23-dic por desfase horario), sigue sin clasificar sesgo/zona
(`scorecard.execution.ALL.classified` = false, guarda de datos de la seccion 6: no se dice "%
disciplinado" ni "% fuera de zona" como veredicto). Conteos crudos (4 dias con dato, 45 trades):
0/4 dias disciplinados, `overtrade` TRUE 3/4 dias, `revenge` TRUE 4/4 dias (peor que el 4/5 de
la semana pasada), `roundTrip` 0/4 dias (mejora fuerte vs 3/5), racha de perdidas peor 6
seguidas (lunes y martes, mejor que las 7 de la semana pasada). `scratchRate` 0/45 (0%, baja
vs 1.4%), `fullStopRate` 29/45 (~64.4%, peor que el 52.8% de la semana pasada y que el 45%
acumulado de la ventana rodante). `partialRate` sin dato los 4 dias. El `wlPtsRatio` vario sin
patron claro (1.86, sin dato, 0.46, 2.63), igual que semanas anteriores.

## Perfil del trader

`state/trader-profile.json` bloque `observed` reescrito con la ventana 2026-12-21..2026-12-25
(4 de 5 dias con dato, falta el 24-dic): `disciplinedPct` 0%, `againstBiasRate`/
`outsideEdgeRate` no medibles (guarda de datos). `exitQuality`: `scratchRate` 0%, `fullStopRate`
64.4%, `partialRate` sin dato. `exitBaseline` revisado contra
`../scalp-cc-bus/exit-baseline.json` (`generatedAt` 2026-11-22, mismo n=12843 NQ): sigue sin
archivo nuevo, ya ~5 semanas sin actualizar, sin cambio frente a la lectura vigente.

## Que se repitio

1. **GC cambio de caracter a mitad de semana**: confirmo por 6a vez el round-trip violento el
   lunes y por primera vez en 8 intentos NO lo dio el martes; el patron de fondo
   (corto-muere-intrasesion) sigue vivo pero con menos violencia en el ultimo ciclo, vigilar si
   es el inicio de un cambio real o solo una pausa.
2. **La familia `sweep_*` sigue sin pagar**: 0/3 el lunes, `zoneEdge` `sweep|against` se
   mantiene en avgR -0.53 (n=47), sigue tope B por regla (falta avgR>0 con n>=15).
3. **`zone|ALL|crossAsset=against` sigue siendo el blind spot de zona con mas muestra del bus,
   4a semana seguida** (n=24->31->36->49, pct 8%->10%->11%->16%), todavia sin mecanismo
   auto-aplicable.
4. **4 de las 15 oportunidades habituales de EM/prediccion se perdieron**, igual que la semana
   pasada (tambien 4/15), pero por causa distinta: la semana pasada fue el cron de Netlify
   caido 2 dias, esta semana fue el feriado completo del 25-dic mas el hueco de datos de
   Londres del 24-dic. Se repite la propuesta de separar ambas causas en el denominador.

## Cambios de la semana

### Cambios aplicados

Ninguno esta semana. Revisados y SIN cambio: `overrides.predictionSkip` (`GC|range` se
mantiene, rate 35.7% n=70, sigue bajo 40% con n>=20; ningun otro `SYM|kind` cae bajo el umbral,
ningun `direction` bajo 40% con n>=15); `overrides.zonePriors` (`python3
method/zone_type_rates.py`: `retest_break` diverge -0.026, `bounce_val` -0.082, `golden_zone`
-0.051, los 3 bajo el umbral de 0.10; ningun otro tipo con winN>=30 diverge mas de 0.10);
`overrides.convictionCap` (ningun blind spot `bias|<SYM>|<dim>=<valor>` llega a n>=40 esta
semana, el mayor es `bias|GC|frame=conflict` con n=33).

### Propuestas de metodo

1. **EM no se ajusta en vísperas con cierre anticipado de CME**: los 5 instrumentos salieron
   `under` la banda el 24-dic (el `atrD` de 14 dias no sabe que ese dia dura menos horas de
   RTH). Propuesta: anadir un factor de recorte a `expectedMove.base` cuando
   `calendarContext` marca cierre anticipado (vispera de Navidad/Thanksgiving/4 de julio),
   proporcional a las horas de sesion que realmente quedan. Campo: `method/instructions.md`
   seccion 5 (EM) + `calendarContext.tags`.
2. **Crear una via auto-aplicable para blind spots de ZONA por cross-asset** (se repite, 4a
   semana con mas evidencia). `zone|ALL|crossAsset=against` 16% (n=49) esta semana, sube desde
   11% (n=36), sigue sin mecanismo. Campo: `method/instructions.md` seccion 6.1 (nueva clase,
   p.ej. `overrides.zoneCrossAssetCap`) + `state/sa-state.json.overrides`.
3. **Separar en el denominador de "EM/predicciones de la semana" las sesiones perdidas por
   feriado/mercado cerrado de las perdidas por cron caido o feed roto** (se repite, ahora con
   el caso inverso: esta semana el hueco fue 100% mercado cerrado, la semana pasada 100% cron
   caido, ambos se cuentan igual hoy como "4/15" sin distincion). Campo:
   `method/instructions.md` seccion 6.1 (calculo "EM esta semana") + `method/watchdog.md`.

## Leccion de la semana

El dia mas duro para el playbook (lunes, 0/15 zonas worked) coincidio con el peor numero de R
del plan medido en semanas (-0.49R), pero el patron de GC que parecia mas solido (6
confirmaciones seguidas del round-trip violento) cambio de caracter justo al dia siguiente: ni
una racha larga de confirmaciones garantiza que el patron se repita la proxima vez.

## Regimen: como entro y como salio cada instrumento

- **NQ**: entro dia 6-7 de tendencia alcista sin pullback real, lo dio por fin el miercoles en
  Asia, siguio extendiendo sin pausa el jueves pese al blow-off (12.6x ATR el miercoles). Sale
  CONFIRMO alcista, extendido, sin el retroceso real que el blow-off hacia esperar.
- **ES**: mismo guion un escalon detras de NQ toda la semana, rompio el miercoles con maximo
  nuevo 7455. Sale CONFIRMO alcista, extendido.
- **GC**: entro en el corto de fondo con el round-trip violento de siempre (lunes, 6a vez),
  cambio de caracter el martes (ruptura sin round-trip, primera vez en 8 intentos). Sale en
  balance/indecision tras el rebote de gestion, el giro de caracter mas relevante de la semana.
- **YM**: entro con el margen mas estrecho medido en la serie (49 pts) sin romper, siguio con
  los indices sin dar el fade esperado. Sale CONFIRMO alcista sin pullback real, el mas
  estirado del complejo.
- **CL**: entro sosteniendo el shock de petroleo sin catalizador (primera vez sin revertir
  dentro de sesion), el EIA real del miercoles mato la tesis larga de 5 dias. Sale en corto
  nuevo con tension real (reclaim alcista en minimos sin romper invalidacion), dia 2 del giro.
