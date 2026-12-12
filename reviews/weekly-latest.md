# Meta-revision semanal · 2026-12-07 a 2026-12-11

Semana con dos catalizadores de calendario reales, algo raro frente a semanas recientes
dominadas por titulares sueltos. Lunes el cron de Netlify se congelo a las 01:15 CT (sin
creditos) y dejo Londres/NY de ese dia sin calificacion automatica, justo cuando GC y CL
giraban su tesis multi-dia (squeeze alcista por COT crowded-short en GC, aceptacion alcista en
CL). Martes fue un dia de resolucion alcista real en los 5 instrumentos sin catalizador de
calendario claro, con YM rompiendo con autoridad su invalidacion bajista de 2 dias. Miercoles
fue dia FOMC (hike 25pb a 4.25%, conferencia dovish 13:30 CT): NQ y GC rompieron sus tesis de 3
dias con una GIRA alcista violenta (GC 4.17 ATR, el mas extremo medido hasta entonces), ES e YM
hicieron un round-trip completo sin resolucion. Jueves el CPI (core y/y 2.9% vs 2.6% previo) fue
el catalizador real: repreciacion hawkish de verdad (DXY +1.01%, VIX +22.9% en backwardation)
que borro la GIRA de la Fed dentro de la propia sesion de Asia y reencendio la venta en todo el
complejo a la vez, incluido GC (no actuo de refugio esta vez). CL hizo su propio round-trip
completo (breakout alcista real por la mañana, 4.94 ATR, devuelto entero). Viernes fue el dia de
las reversiones: NQ/ES/GC barrieron el minimo de Asia (fade de 24h) y revirtieron con autoridad
en Londres/NY sin romper la tesis bajista de fondo; YM fue el unico que no confirmo la venta
(dia casi plano); CL fue el unico limpio, confirmando el movimiento de 24h sin rebote tras un
titular de desescalada en Iran (petroleo -7% el jueves).

**Nota de datos (afecta varias secciones de este reporte):** `live/journal.json` solo trae
`byDay` hasta 2026-12-08 (`updatedAt` 2026-12-12T04:40Z); miercoles, jueves y viernes (3 de 5
dias) no tienen ninguna entrada de ejecucion real, ni siquiera sin clasificar. Es peor que el
hueco de semanas recientes (donde los 5 dias si tenian entrada, aunque sin clasificar
sesgo/zona). La ejecucion de esta semana (R, disciplina, perfil del trader) se calcula SOLO con
lunes y martes (38 trades). Separado de esto, `scorecard.predictionScore` llego con el MISMO
n (2864) y el MISMO rate (57.4%) que hace una semana exacta: ningun dia califico a mano las
`predictions[]` de los planes esta semana (ver Que se repitio y Propuestas de metodo).

## Marcador de la semana por instrumento

(`biasHitPct`/`scenarioAHitPct`/`zoneHitPct` = ventana rodante `hitLog`, 46 dias graded a
2026-12-11; "EM semana" = agregado desde `hitLog` de esta semana especifica, lunes a viernes
completos, 13 de las 15 oportunidades habituales tuvieron llamada calificable en los 5
instrumentos; `/\` contra `reviews/2026-12-05-semana.md`.)

- **NQ**: sesgo 58% (n=111) sube vs 54% (n=110) · escenario A 59% (n=88) sube vs 53% (n=88) ·
  zona 24% (n=71) baja leve vs 25% (n=72) · EM esta semana 38% (5/13) sube fuerte vs 17% (2/12).
  El dia FOMC y el CPI rompieron la tesis bajista de 3 dias dos veces en la misma semana (GIRA
  miercoles, muerta el jueves, bajista de nuevo el viernes) sin que el sesgo de sesion dejara de
  acertar: el EM es lo que mas mejoro, aunque sigue sub-calibrado en dias de shock real.
- **ES**: sesgo 52% (n=103) sube leve vs 51% (n=105) · escenario A 51% (n=84) sube leve vs 48%
  (n=85) · zona 28% (n=58) sube leve vs 26% (n=57) · EM esta semana 46% (6/13) sube fuerte vs 0%
  (0/12), el peor EM de la semana pasada se recupero del todo. Mismo guion que NQ, un escalon
  detras toda la semana (round-trip sin resolucion neta el miercoles).
- **GC**: sesgo 58% (n=110) sube leve vs 56% (n=112) · escenario A 58% (n=90) sube leve vs 55%
  (n=89) · zona 25% (n=55) baja leve vs 27% (n=56) · EM esta semana 38% (5/13) baja leve vs 42%
  (5/12). El instrumento mas violento de la semana: tercera reversion del corto dentro de la
  misma sesion (4, 10 y 11-dic), estiramiento record de 13.7 ATR el jueves, y la primera vez
  medida que NO actuo de refugio en un shock de tasas real (cayo con los indices).
- **YM**: sesgo 56% (n=97) sube leve vs 53% (n=96) · escenario A 58% (n=100) igual vs 58%
  (n=101) · zona 18% (n=57) sube vs 15% (n=52) · EM esta semana 54% (7/13) sube fuerte vs 17%
  (2/12). Fue el mas tranquilo del complejo toda la semana (no siguio los extremos de los
  demas) y el unico que no confirmo la venta del viernes.
- **CL**: sesgo 53% (n=101) baja vs 57% (n=107) · escenario A 53% (n=105) baja leve vs 54%
  (n=106) · zona 29% (n=62) baja leve vs 31% (n=62) · EM esta semana 31% (4/13) baja fuerte vs
  58% (7/12). Tercer ciclo GIRA-ROTA-GIRA de la semana (patron ya conocido de su modelo), pero
  cerro siendo el UNICO dia limpio del viernes: confirmo su propia tesis sin contradiccion
  mientras el resto del complejo revertia.
- **Global**: `predictionScore` ponderado 57.4% (n=2864), identico a la semana pasada (ver Nota
  de datos: no hubo calificacion manual de `predictions[]` ningun dia esta semana).

## Donde fallo y lo que mejor paga

Blind spots con mas muestra: `scenA|ES|calendar=normal` 37% (n=41, vs 51% promedio), nuevo esta
semana con la mayor muestra del bus: el escenario A de ES falla mas de 6 de cada 10 veces en
dias SIN calendario mayor, justo lo contrario de lo que se esperaria. `scenA|CL|crossAsset=mixed`
39% (n=33, vs 53% promedio), nuevo, sin repeticion todavia. `zone|ALL|crossAsset=against` 10%
(n=31, vs 25% promedio): **segunda semana consecutiva** con muestra grande y creciendo (n=24 la
semana pasada, pct 8% entonces), operar una zona cuando el tono cross-asset va en contra sigue
sin pagar casi nunca; no hay via auto-aplicable para esto en `overrides` (solo existe para
`bias`), se deja como propuesta de metodo abajo. Tambien repite `zone|NQ|weekday=wed` (9%
n=22, vs 14% n=21 la semana pasada), mismo patron de reversion-sin-resolucion de NQ los
miercoles. Mejores fortalezas: `scenA|ALL|conviction=media` 66% (n=82, vs 56% promedio) y
`bias|GC|whipsaw=low` 70% (n=50, vs 58% promedio), las dos de mayor muestra del bus.

## Expectativa en R

`python3 method/weekly_r.py 2026-12-07 2026-12-11`: plan +0.04R (n=31, 26% ganan) -- mejora vs
-0.01R (n=36) la semana pasada. Ejecucion -0.77R (n=38, 11% ganan, SOLO lunes y martes por el
hueco de journal de arriba), partida en contra -0.85R (n=24, 8% ganan), dentro del plan -1.46R
(n=3, 0% ganan) y fuera de zona -0.41R (n=11, 18% ganan): esta semana "dentro del plan" perdio
MAS que "fuera de zona", lo contrario del patron habitual, pero con n=3 es ruido puro, no una
señal real. Brecha +0.81R por trade a favor del plan, se ensancha vs +0.58R la semana pasada (el
plan mejoro y la ejecucion real empeoro, ambos empujan la brecha en la misma direccion). Plan
cripto -0.12R (n=13, 62% ganan), estable vs -0.10R (n=17, 65% ganan) la semana pasada.

## Plan vs ejecucion

`scorecard.execution.planFit` (ventana rodante ~45 dias, 1508 posiciones clasificadas totales,
1340 en NQ): operar dentro del plan en NQ sigue perdiendo menos que las otras dos clases: in-plan
25% de acierto y -2.46pts medios (n=76) contra off-zone 30% y -7.73pts (n=674) y against 23% y
-13.11pts (n=588). El patron de fondo no cambia (in-plan pierde ~5x menos que against), aunque
el tamaño medio de la perdida en-plan empeoro frente a la lectura anterior (-0.70pts hace una
semana).

## Contexto fuera del grafico

A diferencia de semanas recientes, el calendario SI explico los movimientos mas grandes: FOMC el
miercoles (hike dovish, GIRA real en NQ/GC) y CPI el jueves (repreciacion hawkish real, venta
generalizada con dolar fuerte y VIX en backwardation). El unico driver no calendarizado de peso
fue el titular de desescalada en Iran que hundio el petroleo el jueves y sostuvo el unico dia
limpio de CL el viernes. El tono cross-asset (VIX, DXY) fue con el resultado del dia en el shock
del jueves (confirmo la venta) pero el EM calibrado para rango "normal" se quedo corto en los dos
eventos de calendario (GC NY +70% sobre banda el miercoles, los 3 indices OVER en NY el jueves):
el calendario explico la direccion mejor que de costumbre, pero el tamaño del movimiento sigue
sorprendiendo a la calibracion automatica.

## Ejecucion de la semana

Guarda de datos activa: `scorecard.execution.ALL.classified` = false (ventana rodante, sin
clasificar sesgo/zona). Y esta semana el hueco es mayor que de costumbre: solo lunes (23 trades)
y martes (15 trades) tienen entrada en `live/journal.json`, 38 trades en total, ambos via
`src:"mfp"` (relleno nocturno sin clasificar). `disciplined` false los 2 dias, `overtrade` y
`revenge` TRUE los 2 dias, racha de perdidas peor 23 seguidas (lunes). `scratchRate` 1/38 (~3%),
`fullStopRate` 29/38 (~76%, mucho peor que el 39.1% acumulado de la ventana de 45 dias, aunque
con solo 2 dias de muestra). Miercoles a viernes (justo los 3 dias de mas movimiento real, FOMC +
CPI + reversiones) quedan sin ningun dato de ejecucion.

## Perfil del trader

`state/trader-profile.json` bloque `observed` reescrito con la ventana 2026-12-07..2026-12-11
(SOLO 2 de 5 dias con dato en `live/journal.json byDay`, lunes y martes, ambos via `src:"mfp"`;
miercoles a viernes sin entrada): `disciplinedPct` 0%, `againstBiasRate` y `outsideEdgeRate` no
medibles (journal sin clasificar sesgo/zona, igual que semanas anteriores). `exitQuality`:
`scratchRate` ~3% (1/38), `fullStopRate` ~76% (29/38, peor que el 39% acumulado de 45 dias, con
muestra chica), `partialRate` no disponible. `exitBaseline` revisado contra
`../scalp-cc-bus/exit-baseline.json` (`generatedAt` 2026-11-22T02:51:47Z, sin archivo nuevo desde
entonces): NQ n=12843, sin cambio frente a la lectura ya vigente.

## Que se repitio

1. **`zone|ALL|crossAsset=against` sigue siendo el blind spot de zona con mas muestra del bus,
   segunda semana seguida** (n=24 -> n=31, pct 8% -> 10%, siempre ~15-17 puntos bajo el
   promedio): no hay mecanismo auto-aplicable para zonas por cross-asset en `overrides` (solo
   existe `convictionCap` para `bias`), se deja como propuesta de metodo.
2. **El EM se sigue quedando corto en dias de catalizador puntual dentro de la sesion**: GC NY
   +70% sobre banda el miercoles (FOMC) y los 3 indices OVER en NY el jueves (CPI), mismo patron
   señalado la semana del 2026-12-05 para GC en extension, ahora confirmado en un contexto
   distinto (catalizador de calendario, no solo estiramiento tecnico).
3. **`predictionScore` no recibio ninguna calificacion manual nueva esta semana** (n identico,
   2864, al de hace exactamente 7 dias): el paso de calificar `predictions[]` a mano no corrio
   ningun dia de esta semana.
4. **El journal de ejecucion real sigue bloqueado**, y esta semana con un hueco mayor (3 de 5
   dias sin ninguna entrada, no solo sin clasificar) justo en los dias de mas movimiento real.

## Cambios de la semana

### Cambios aplicados

Ninguno. Se revisaron las 3 vias auto-aplicables y ninguna dispara esta semana:
- `overrides.predictionSkip`: `GC|range` se mantiene (rate 37.3%, n=63, sigue bajo 40% con
  n>=20, sin cambio). Ningun otro kind cae bajo el umbral (ninguno de los 25 `SYM|kind` qued
  con rate<0.40 y n>=20, ni ningun `direction` con rate<0.40 y n>=15).
- `overrides.zonePriors`: sin cambios (`python3 method/zone_type_rates.py`, ningun arquetipo con
  `winN>=30` y divergencia > 0.10; `bounce_val` diverge -0.099 y `golden_zone` -0.094, ambos bajo
  el umbral).
- `overrides.convictionCap`: ningun blind spot `bias|<SYM>|<dim>=<valor>` llega a n>=40 esta
  semana (el mayor es `bias|ES|weekday=mon` con n=18); sin disparo nuevo. `ES|calendar=major`
  (override activo, añadido manualmente por la pre-asia del 2026-12-09 para el dia FOMC) ya no
  aparece en `blindSpots` esta semana, sin muestra para evaluar su retiro.

### Propuestas de metodo

1. **Crear una via auto-aplicable para blind spots de ZONA por cross-asset** (hoy
   `convictionCap` solo cubre `bias`). Evidencia: `zone|ALL|crossAsset=against` 8% (n=24) la
   semana pasada y 10% (n=31) esta semana, dos semanas seguidas con n>=24 y brecha >=15 puntos
   bajo el promedio (25%). Campo: `method/instructions.md` seccion 6.1 (nueva clase
   auto-aplicable, p.ej. `overrides.zoneCrossAssetCap`) + `state/sa-state.json.overrides`.
2. **El EM necesita una via de calibracion separada para catalizadores de calendario dentro de
   la sesion** (FOMC/CPI/etc.), no solo para estiramiento tecnico. Evidencia: GC NY +70% sobre
   banda el 2026-12-09 (FOMC) y NQ/ES/YM OVER en NY el 2026-12-10 (CPI), mismo patron de la
   propuesta ya dejada el 2026-12-05 para GC en extension, ahora repetido con un catalizador
   calendarizado real. Campo: `method/instructions.md` seccion 5 (`emCalibration`) /
   `method/update_scorecard.py`.
3. **El weekly no distingue "`predictions[]` no se calificaron esta semana" de "se calificaron
   y no cambiaron".** Evidencia: `predictionScore` con n=2864 identico dos weeklies seguidos
   (2026-12-05 y 2026-12-12). Campo: `method/instructions.md` paso 5 (calificacion manual de
   `predictions[]` en cada `pre-asia`) y seccion 6.1 (chequeo explicito: si el `n` total de
   `predictionScore` no cambio vs el weekly anterior, marcar "sin calificacion nueva" en vez de
   reportarlo como si fuera una lectura fresca).

## Leccion de la semana

Esta semana tuvo dos catalizadores de calendario reales (FOMC miercoles, CPI jueves) que, a
diferencia de las semanas recientes dominadas por titulares sueltos, SI explicaron los
movimientos mas grandes del bus -- pero el EM calibrado para rango "normal" se quedo corto en
los dos (GC NY +70% el miercoles, 3 indices OVER el jueves): saber que viene el catalizador no
basta si el presupuesto de rango sigue midiendo con la vara de un dia comun.

## Regimen: como entro y como salio cada instrumento

- **NQ**: entro dia 2-3 bajista (confirmando la semana pasada), GIRA alcista real con el FOMC
  del miercoles (rompio el IBH de referencia), esa GIRA murio dentro de la sesion de Asia del
  jueves mismo (1h bajo 26976 a los 20 min), y el CPI reencendio la venta con autoridad. Sale
  EVOLVING bajista dia 3, sin resolucion limpia (barrio el minimo el viernes y revirtio sin
  romper la invalidacion).
- **ES**: mismo guion que NQ, un escalon detras toda la semana (round-trip sin resolucion neta
  el miercoles en vez de GIRA confirmada). Sale EVOLVING bajista dia 3.
- **GC**: entro GIRA alcista confirmada el lunes (BOS real, COT crowded-short), estiramiento
  record con el FOMC del miercoles (4.17 ATR), el CPI del jueves lo revirtio junto con el resto
  del complejo sin actuar de refugio (13.7 ATR, el mas extremo medido en meses), y el viernes
  GIRA alcista otra vez (tercera reversion del corto dentro de la misma sesion esta semana).
  Sale EVOLVING dia 3, counterCase fortalecido: una cuarta repeticion confirmaria el giro.
- **YM**: entro dia 2 bajista arrastrando al complejo, GIRA confirmada el martes rompiendo su
  invalidacion con autoridad, round-trip sin resolucion el miercoles (FOMC, reinicia NEUTRAL),
  venta con el complejo el jueves, y el viernes fue el UNICO que no confirmo la venta (dia casi
  plano). Sale EVOLVING dia 3, el mas tranquilo del complejo toda la semana.
- **CL**: entro GIRA alcista reiniciada el lunes, round-trip de nuevo martes-miercoles (tercer
  ciclo GIRA-ROTA-GIRA medido en pocas sesiones), sostuvo su GIRA el jueves pese al EIA y al CPI
  combinados (breakout real de 4.94 ATR, devuelto entero), y el viernes confirmo bajista con
  autoridad tras el titular de desescalada en Iran (-7% el jueves). Sale ALIGN bajista dia 4, el
  unico dia limpio de la semana.
