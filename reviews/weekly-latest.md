# Meta-revision semanal · 2026-12-14 a 2026-12-18

Semana de reversion de regimen real: el lunes fue el dia mas extremo del mes (shock hawkish de
la Fed mas venta de acciones de IA, estiramiento de 6 a 10 ATR en los 5 instrumentos, bajista
confirmado), el martes profundizo la caida (PPI caliente, mas titulares hawkish de la Fed, YM
marco 11.57 ATR, record del bus), y entre miercoles y jueves NQ, ES e YM rompieron con cierre
sus tesis bajistas de 5-6 dias (politica de chips a China revertida, NVDA/SMH en rally, ataques
a petroleros en Oriente Medio mas inventario EIA real para CL) para cerrar la semana en
tendencia alcista limpia (YM con el primer cierre sobre 50000, ES sobre la apertura mensual).
GC fue la unica excepcion: sobrevivio cinco reversiones intra-sesion de su corto sin romper
3743, la hipotesis `H-2026-12-11-gc-corto-muere-en-sesion` paso a regla provisional
`R-GC-corto-muere-intrasesion` (5/6). El jueves y el viernes el cron de Netlify se congelo
(limite de uso de la cuenta) y las corridas pre-london/pre-ny no salieron ninguno de los 2 dias:
faltan 4 de las 15 oportunidades habituales de EM/prediccion esta semana.

## Marcador de la semana por instrumento

(`biasHitPct`/`scenarioAHitPct`/`zoneHitPct` = ventana rodante `hitLog`, 45 dias graded a
2026-12-18; "EM semana" = agregado desde `hitLog` de esta semana especifica, lunes a viernes,
11 de las 15 oportunidades habituales por los 2 dias sin pre-london/pre-ny; comparacion contra
`reviews/2026-12-12-semana.md`.)

- **NQ**: sesgo 54% (n=108) baja vs 58% (n=111) · escenario A 60% (n=82) sube leve vs 59%
  (n=88) · zona 24% (n=66) igual vs 24% (n=71) · EM esta semana 36% (4/11) baja vs 38% (5/13).
  El shock del lunes-martes acerto el sesgo de fondo pero fallo por sesion (rebote intermedio);
  la ruptura alcista del miercoles lo compenso, termino siendo el instrumento con el escenario
  A mas fiable de la semana.
- **ES**: sesgo 52% (n=102) igual vs 52% (n=103) · escenario A 50% (n=80) baja leve vs 51%
  (n=84) · zona 27% (n=51) baja leve vs 28% (n=58) · EM esta semana 45% (5/11) baja leve vs 46%
  (6/13). Un escalon detras de NQ toda la semana, igual que semanas anteriores: rompio su corto
  un dia mas tarde (jueves en vez de miercoles).
- **GC**: sesgo 59% (n=112) sube leve vs 58% (n=110) · escenario A 57% (n=87) baja leve vs 58%
  (n=90) · zona 30% (n=54) sube vs 25% (n=55) · EM esta semana 36% (4/11) baja vs 38% (5/13).
  El unico que no giro: cinco reversiones intra-sesion de su corto en 2 semanas, la zona
  (fade_vah en Londres) fue lo mejor calificado del instrumento.
- **YM**: sesgo 53% (n=98) baja vs 56% (n=97) · escenario A 55% (n=95) baja vs 58% (n=100) ·
  zona 19% (n=54) sube leve vs 18% (n=57) · EM esta semana 55% (6/11) sube leve vs 54% (7/13).
  El mas tranquilo del complejo hasta el miercoles, luego el que mas puntos corrio (primer
  cierre sobre 50000 el viernes).
- **CL**: sesgo 54% (n=100) sube leve vs 53% (n=101) · escenario A 51% (n=96) baja leve vs 53%
  (n=105) · zona 33% (n=55) sube vs 29% (n=62) · EM esta semana 36% (4/11) sube vs 31% (4/13).
  Confirmo el shock bajista lunes-martes, giro con catalizador real (petroleo, EIA) miercoles-
  jueves y cerro el viernes en balance con el COT en corto extremo.
- **Global**: `predictionScore` ponderado 57.3% (n=2904), practicamente igual al 57.4% (n=2864)
  de hace 2 semanas, pero a diferencia de las 2 ultimas semanas (mismo n identico ambas) esta
  semana si hubo calificacion manual nueva de `predictions[]` (+40 muestras): la propuesta de la
  semana pasada sobre distinguir "sin calificar" de "calificado sin cambio" deja de ser urgente.

## Donde fallo y lo que mejor paga

Blind spots con mas muestra: `scenA|ES|calendar=normal` 39% (n=44, vs 50% promedio), crece 2a
semana seguida (n=41 -> 44). `scenA|CL|news=high` 40% (n=42, vs 51% promedio), nuevo con la
mayor muestra de la semana: el escenario A de CL falla mas de 6 de cada 10 veces en sesiones
con noticia de alto impacto. `zone|ALL|crossAsset=against` 11% (n=36, vs 26% promedio): tercera
semana seguida con muestra creciendo (n=24 -> 31 -> 36), sigue sin via auto-aplicable
(`convictionCap` solo cubre `bias`, no `zone`), se repite la propuesta de metodo abajo. Mejores
fortalezas: `bias|GC|whipsaw=low` 71% (n=49, vs 59% promedio) y `scenA|ALL|conviction=media`
65% (n=48, vs 55% promedio), ambas repiten semana a semana.

## Expectativa en R

`python3 method/weekly_r.py`: plan +0.52R (n=18, 39% ganan), sube fuerte vs +0.04R (n=31, 26%
ganan) la semana pasada. Ejecucion -0.06R (n=59, 36% ganan, journal completo los 5 dias por
primera vez en 3 semanas), mejora fuerte vs -0.77R (n=38, 11% ganan, solo 2 dias de muestra) la
semana pasada, partida en contra +0.28R (n=29, 31% ganan) y fuera de zona -0.38R (n=30, 40%
ganan); cero posiciones clasificaron dentro del plan esta semana (13 sin calificar por falta de
stop de referencia), la primera vez sin ningun trade in-plan en varias semanas. Brecha +0.58R
por trade a favor del plan, se achica vs +0.81R la semana pasada (ambos lados mejoraron, el
plan mas que la ejecucion). Plan cripto -0.01R (n=10, 60% ganan), mejora leve vs -0.12R (n=13,
62% ganan).

## Plan vs ejecucion

`scorecard.execution.planFit` (ventana rodante ~45 dias, 1266 posiciones clasificadas, solo NQ
entre los futuros clasicos, el resto es ETHUSDT/BTCUSDT: consistente con que
`trader-profile.core.instruments` solo lista NQ/NDX y ETH): esta ventana el patron de fondo se
rompio. NQ in-plan 18% de acierto y -20.77pts medios (n=50) fue PEOR que off-zone (31%,
-6.91pts, n=553) y que against (24%, -11.42pts, n=534), al reves de lo medido en semanas
recientes (in-plan perdia varias veces menos que against). Con una semana de reversion de
regimen tan violenta, entrar justo en el nivel "correcto" no protegio: varias zonas de
continuacion (`pullback_cont`) saltaron por stop (-1R) justo antes de que el movimiento se
acelerara (ver review del 16-dic).

## Contexto fuera del grafico

El calendario y los titulares explicaron casi todo el movimiento grande de la semana: shock
hawkish de la Fed mas venta de IA el lunes (bajista, confirmado, tono cross-asset con el
resultado, VIX arriba), PPI caliente mas mas hawkish el martes (bajista, confirmado otra vez),
reversion de la politica de chips a China mas ataques a petroleros/EIA real el miercoles
(alcista, el giro real de la semana), repunte de semis continuado el jueves (alcista pero con
amplitud estrecha, RSP-SPY -1.11, rally de pocas manos) y Micron tras resultados explico solo la
Asia del viernes (titulares parados el resto del dia por la caida del feed). El tono cross-asset
fue a favor del resultado lunes-martes (risk-off real) y mixto miercoles-jueves (rally liderado
por semis, amplitud estrecha): si el NQ sigue subiendo con pocas manos, vigilar el contra-caso
de "rally fragil".

## Ejecucion de la semana

`live/journal.json` trajo los 5 dias esta semana (mejora real: las ultimas 2 semanas tuvieron
huecos de 2-3 dias sin ningun dato), aunque sigue sin clasificar sesgo/zona
(`scorecard.execution.ALL.classified` = false, guarda de datos de la seccion 6). Conteos crudos:
0/5 dias disciplinados, overtrade y revenge TRUE 4/5 dias (unica excepcion limpia: el martes
16-dic, 2 trades sin churn), round-trip 3/5 dias (15, 17 y 18-dic), racha de perdidas peor 7
seguidas (lunes 14-dic, mucho mejor que las 23 seguidas de hace 2 semanas). scratchRate 1/72
(~1.4%), fullStopRate 38/72 (~52.8%, peor que el 41% acumulado de 45 dias pero mejor que el 76%
de la semana pasada, aunque esa cifra salia de solo 2 dias de muestra). partialRate sin dato
(null los 5 dias). El wlPtsRatio vario mucho dia a dia (1.84, 5.4, sin dato, 0.97, 9.54), sin
patron claro.

## Perfil del trader

`state/trader-profile.json` bloque `observed` reescrito con la ventana 2026-12-14..2026-12-18
(los 5 dias con entrada en `live/journal.json byDay`, la primera semana completa sin huecos en 3
semanas): `disciplinedPct` 0%, `againstBiasRate` y `outsideEdgeRate` no medibles (journal sin
clasificar sesgo/zona, igual que siempre). `exitQuality`: `scratchRate` ~1.4% (1/72),
`fullStopRate` ~52.8% (38/72), `partialRate` no disponible. `exitBaseline` revisado contra
`../scalp-cc-bus/exit-baseline.json` (`generatedAt` 2026-11-22T02:51:47Z, sin archivo nuevo
desde esa fecha): NQ n=12843, sin cambio frente a la lectura ya vigente.

## Que se repitio

1. **GC resistio 5 reversiones intra-sesion de su corto en 2 semanas sin romper 3743**: la
   hipotesis `H-2026-12-11-gc-corto-muere-en-sesion` llega a 5/6 y ya vive como regla provisional
   `R-GC-corto-muere-intrasesion` en `models.GC`.
2. **`zone|ALL|crossAsset=against` sigue siendo el blind spot de zona con mas muestra del bus,
   tercera semana seguida** (n=24 -> 31 -> 36, pct 8% -> 10% -> 11%, siempre 15-17 puntos bajo
   el promedio): sigue sin mecanismo auto-aplicable, se repite la propuesta de metodo.
3. **El cron de Netlify se congelo 2 dias seguidos** (jueves 15:00 UTC, viernes 08:15 UTC) por
   limite de uso de la cuenta: pre-london y pre-ny no corrieron ninguno de los 2 dias, 4 de las
   15 oportunidades habituales de EM/prediccion de la semana se perdieron. Peor que semanas
   anteriores, donde el hueco era de 1 dia o de clasificacion, no de la corrida completa.
4. **El patron de ejecucion "in-plan pierde menos" se invirtio en esta ventana rodante** (NQ
   in-plan -20.77pts n=50 vs off-zone -6.91pts n=553 y against -11.42pts n=534): primera vez
   medida en varias semanas que entrar en la zona del plan no protegio mejor que el resto.

## Cambios de la semana

### Cambios aplicados

- `overrides.zonePriors.bounce_val`: 0.58 -> 0.53. `python3 method/zone_type_rates.py`: winRate
  agregado 0.464 (winN 56.0, live+0.5*seed) vs prior 0.58, diverge -0.116 (> 0.10, winN >= 30)
  -> -0.05 segun 6.1.
- `overrides.zonePriors.golden_zone`: 0.32 -> 0.27. Mismo script: winRate agregado 0.219
  (winN 32.0) vs prior 0.32, diverge -0.101 (> 0.10, winN >= 30) -> -0.05 segun 6.1.
- Revisados y SIN cambio: `overrides.predictionSkip` (`GC|range` se mantiene, rate 36.7% n=64,
  sigue bajo 40% con n>=20; ningun otro `SYM|kind` cae bajo el umbral, ningun `direction` bajo
  40% con n>=15); `overrides.zonePriors.retest_break` (diverge -0.024, bajo el umbral de 0.10);
  `overrides.convictionCap` (ningun blind spot `bias|<SYM>|<dim>=<valor>` llega a n>=40 esta
  semana; `ES|calendar=major` no aparece en `blindSpots`, sin muestra para evaluar su retiro).

### Propuestas de metodo

1. **Crear una via auto-aplicable para blind spots de ZONA por cross-asset** (se repite, ahora
   con mas evidencia). `zone|ALL|crossAsset=against` 11% (n=36) esta semana, tercera semana
   seguida con muestra creciendo (n=24 -> 31 -> 36) y brecha estable de 15-17 puntos bajo el
   promedio. Campo: `method/instructions.md` seccion 6.1 (nueva clase, p.ej.
   `overrides.zoneCrossAssetCap`) + `state/sa-state.json.overrides`.
2. **Separar en el weekly las sesiones perdidas por limite de cuenta/feed caido de las de
   mercado cerrado**, para no diluir el % de EM/predicciones calificables de la semana.
   Evidencia: esta semana 4 de 15 oportunidades se perdieron por 2 corridas que no salieron
   (jueves y viernes, `ejecucion_del_dato`), numero que hoy se mezcla en el mismo denominador
   que un domingo sin sesion o un feriado. Campo: `method/instructions.md` seccion 6.1 (el
   calculo de "EM esta semana") + `method/watchdog.md` (ya detecta corridas caidas, podria
   alimentar este conteo).

## Leccion de la semana

La semana fue de reversion de regimen real (shock bajista extremo lunes-martes, giro alcista
confirmado con catalizador en NQ/ES/YM entre miercoles y jueves) y hasta el patron de ejecucion
mas confiable se rompio: las posiciones dentro del plan de NQ perdieron mas que las demas
clases por primera vez en semanas, recordatorio de que ningun filtro de disciplina protege de
operar justo en el momento del giro.

## Regimen: como entro y como salio cada instrumento

- **NQ**: entro dia 2-3 bajista confirmando la semana anterior, shock extremo lunes-martes,
  ROMPIO el miercoles con cierre sobre 26505 (nuevo maximo de ciclo), confirmo dia 2-3
  jueves-viernes sin el pullback profundo que el plan esperaba (regla
  `R-NQ-tendencia-sin-pullback-3-sesiones`, 2/3), semana +1774pts. Sale CONFIRMO alcista dia 3.
- **ES**: mismo guion que NQ un escalon detras toda la semana, ROMPIO el jueves en la apertura
  de NY (7134), confirmo el viernes sobre la apertura mensual (7355.75). Sale CONFIRMO alcista
  dia 2.
- **GC**: el unico que no giro. Shock bajista lunes-martes confirmo el corto de fondo (y por
  primera vez no tuvo el round-trip que lo habia salvado 3 veces antes), pero desde ahi
  encadeno 4 reversiones intra-sesion mas (5/6 en 2 semanas) sin romper 3743, sobreviviendo por
  margenes cada vez mas finos (3.9pts el jueves, nuevo minimo de ciclo el viernes con
  recuperacion parcial). Sale ALIGN bajista dia 8, el counterCase mas fuerte de la semana.
- **YM**: igual que ES, el mas tranquilo del complejo hasta el miercoles, ROMPIO el jueves en NY
  (49047), cerro la semana con el primer cierre sobre 50000. Sale CONFIRMO alcista dia 2.
- **CL**: shock bajista lunes-martes, ROMPIO al alza el miercoles (ataques a petroleros, EIA
  todavia por venir), confirmo el jueves con el EIA real (maximo tras el dato) y cerro el
  viernes en balance (52% del ATR, COT en corto extremo, matiz sin extension limpia). Sale
  CONFIRMO alcista dia 3, el unico con reserva.
