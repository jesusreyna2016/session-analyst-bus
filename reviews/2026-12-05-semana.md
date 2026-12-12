# Meta-revision semanal · 2026-11-30 a 2026-12-04

Semana de whipsaw resuelto dos veces. Lunes y martes el complejo siguio el squeeze alcista del
viernes anterior sin pausa, reventando targets de continuacion (round-trip violento el lunes en
NY); martes fue noche de risk-on fuerte (VIX cayendo con fuerza) que rompio la regla de fade de
Asia en bloque en los 3 indices. Miercoles trajo la primera fisura bajista real (NQ/ES barrieron
300+ pts) pero se reclamo entera, y GC confirmo GIRA alcista con BOS real tras 4-5 sesiones de
conflicto 1h/4h. Jueves fue el dia mas violento: un titular geopolitico no calendarizado (Rusia
pidiendo a diplomaticos salir de Kiev) rompio las tesis alcistas en Londres, y horas despues un
panico cripto-cuantico (temor a que la computacion cuantica rompa el cifrado de Bitcoin) hundio
BTC -8.75/-12% y empujo el oro +3%; NY revirtio TODO en 3 de los 4 instrumentos afectados. La
noche siguiente (ya ciclo del viernes) un titular de dudas de financiamiento de OpenAI golpeo a
NQ/GC con autoridad real (NQ barrio el PDL, 90% del ADR consumido), mientras YM NO confirmo el
minimo del complejo (SMT alcista real) y se convirtio en la historia de la semana: rompio el
techo del no-trade y el PDH con 1h/4h ya alineados, 6.94 ATR estirado, el numero mas extremo del
bus. El NFP del viernes por la manana no rompio el rebote de Londres. CL fue aparte toda la
semana: giro alcista de 2 dias deshecho por completo el jueves sin catalizador, cerrando en
12.69 ATR estirado, el mayor medido en meses.

**Nota de datos (afecta este reporte):** la `pre-asia` formal del viernes 2026-12-04 no corrio
(no existe `reviews/2026-12-04.md` ni `hitLog["2026-12-04"]`; solo quedaron los cierres parciales
de Asia/Londres escritos por `pre-london`/`pre-ny` en `state.reviews["2026-12-04"]`, sin
calificacion automatica con velas reales). El marcador de sesgo/escenario A/EM de esta semana usa
4 de los 5 dias (lunes a jueves); viernes queda sin calificar hasta que alguien lo corra a mano o
el watchdog lo marque. Ver propuesta de metodo abajo.

## Marcador de la semana por instrumento

(`biasHitPct`/`scenarioAHitPct`/`zoneHitPct` = ventana rodante `hitLog`, 48 dias graded a
2026-12-03; "EM semana" = agregado desde `hitLog` de esta semana especifica, SOLO lunes-jueves
(12 de las 15 oportunidades habituales, viernes sin calificar); `/\` contra
`reviews/2026-11-28-semana.md`.)

- **NQ**: sesgo 54% (n=110) igual vs 54% (n=107) · escenario A 53% (n=88) baja vs 57% (n=86) ·
  zona 25% (n=72) baja leve vs 26% (n=70) · EM esta semana 17% (2/12) cae fuerte vs 70% (7/10).
  El rolling de sesgo/escenario no se movio mucho pese a dos giros completos de narrativa en la
  semana (bajista->alcista reafirmado jueves->bajista otra vez viernes); el EM es lo que si se
  rompio: el modelo sobre-estimo el rango casi toda la semana.
- **ES**: sesgo 51% (n=105) sube leve vs 50% (n=102) · escenario A 48% (n=85) baja leve vs 49%
  (n=83) · zona 26% (n=57) baja leve vs 27% (n=55) · EM esta semana 0% (0/12) cae fuerte vs 40%
  (4/10), el peor EM de los 5 esta semana otra vez (ya lo fue la semana pasada). Mismo guion que
  NQ, un escalon detras.
- **GC**: sesgo 56% (n=112) sube leve vs 55% (n=102) · escenario A 55% (n=89) sube vs 51%
  (n=90) · zona 27% (n=56) sube leve vs 26% (n=57) · EM esta semana 42% (5/12) baja vs 70%
  (7/10). Tercera sesion seguida bajo banda el jueves en pleno dia de extension (blow-off +
  round-trip 8.28 ATR arriba a 8.28 ATR abajo): la calibracion automatica sigue un paso atras del
  tamano real del movimiento.
- **YM**: sesgo 53% (n=96) sube leve vs 52% (n=89) · escenario A 58% (n=101) baja leve vs 60%
  (n=97) · zona 15% (n=52) baja vs 17% (n=54) · EM esta semana 17% (2/12) cae fuerte vs 60%
  (6/10). La semana la gano al final: el unico que no siguio al complejo el jueves y termino con
  el movimiento mas limpio y extremo de los 5 el viernes.
- **CL**: sesgo 57% (n=107) sube vs 55% (n=99) · escenario A 54% (n=106) baja leve vs 56%
  (n=104) · zona 31% (n=62) sube vs 27% (n=63) · EM esta semana 58% (7/12) baja leve vs 60%
  (6/10), el unico de los 5 que mantuvo el EM razonablemente calibrado pese a ser el instrumento
  con el estiramiento mas extremo medido en meses (12.69 ATR el jueves).
- **Global**: `predictionScore` ponderado 57.4% (n=2864) practicamente igual vs 57.5% (n=2812).

## Donde fallo y lo que mejor paga

Blind spots con mas muestra: `scenA|ES|whipsaw=low` 37% (n=30, vs 48% promedio): cuando el
riesgo de chop medido es bajo (tendencia aparentemente clara) el escenario A de ES falla mas de
6 de cada 10 veces, nuevo en la lista esta semana, sin repeticion todavia para proponer nada.
`zone|ALL|crossAsset=against` 8% (n=24, vs 25% promedio): operar una zona cuando el tono
cross-asset va en contra del lado de la zona casi nunca paga, la brecha mas grande del bus esta
semana. `zone|NQ|weekday=wed` 14% (n=21, vs 25% promedio): las zonas de NQ el miercoles siguen
flojas, consistente con el patron de reversion-sin-resolucion que NQ tuvo este miercoles tambien.
Mejores fortalezas: `scenA|YM|conviction=media` 91% (n=11, vs 58% promedio) y
`bias|GC|conviction=alta` 82% (n=11, vs 56% promedio), las dos de mayor muestra del bus con
mejor acierto esta semana.

## Expectativa en R

`python3 method/weekly_r.py 2026-11-30 2026-12-04`: plan -0.01R (n=36, 28% ganan) -- mejora
fuerte vs -0.09R (n=16) la semana pasada. Ejecucion -0.59R (n=131, 24% ganan), partida en contra
-0.26R (n=47, 32% ganan), dentro del plan -0.75R (n=25, 20% ganan) y fuera de zona -0.79R (n=59,
20% ganan): esta semana, a diferencia de la pasada, "en contra" perdio MENOS que "dentro del
plan" y "fuera de zona", algo atipico que se anota pero con muestra de una sola semana. Brecha
+0.58R por trade a favor del plan, se ensancha vs +0.36R la semana pasada (el plan mejoro mas de
lo que mejoro la ejecucion real). Plan cripto -0.10R (n=17, 65% ganan), tasa de acierto solida
pese a expectativa negativa.

## Plan vs ejecucion

`scorecard.execution.planFit` (acumulado 45 dias, 1611 posiciones clasificadas por
`plan_vs_exec.py`): operar dentro del plan en NQ sigue perdiendo menos aunque no gana mas: in-plan
24% de acierto y -0.70pts medios (n=58) contra off-zone 30% y -6.74pts (n=789) y against 25% y
-12.45pts (n=582). El patron de fondo no cambia: estar dentro del plan no sube la tasa de
acierto, pero SI recorta el tamano de la perdida casi 10x frente a operar en contra del sesgo.

## Contexto fuera del grafico

El motor real de la semana no estuvo casi nunca en el calendario: martes fue VIX cayendo fuerte
(risk-on) sin dato que lo explicara, miercoles fue reversion pura sin catalizador visible, y
jueves combino dos titulares no calendarizados (geopolitica Rusia-Kiev + panico cripto-cuantico)
que rompieron tesis en Londres y que NY borro por completo en 3 de 4 instrumentos. El unico
evento SI calendarizado de peso, el NFP del viernes, fue el que menos movio: paso sin romper el
rebote de Londres. El tono cross-asset (VIX, cripto) siguio siendo mas util para explicar el
movimiento despues del hecho que para anticiparlo antes.

## Ejecucion de la semana

Guarda de datos activa los 5 dias: `scorecard.execution.ALL.classified` = false (44 dias
seguidos sin clasificar sesgo/zona desde 2026-11-06, incluida esta semana entera): no se puede
decir "X% disciplinado" ni "Y% contra el sesgo" con esos campos. Los conteos crudos si valen:
131 trades en la semana (29/37/19/39/7 lunes a viernes), disciplinado 0 de 5 dias, `overtrade` y
`revenge` TRUE los 5 dias (igual que la ventana de 45 dias, 42-43/45), racha de perdidas peor 19
seguidas (martes), `scratchRate` ~0%, `fullStopRate` semanal ~54% (71 de 131, peor que el 37.8%
de la ventana de 45 dias). Jueves y viernes llegaron via `src:"mfp"` (relleno nocturno sin
clasificar, igual que las semanas anteriores); lunes a miercoles tampoco clasificaron esta vez,
pese a no venir de `mfp`: el clasificador sigue sin funcionar para ningun dia de la ventana.

## Perfil del trader

`state/trader-profile.json` bloque `observed` reescrito con la ventana 2026-11-30..2026-12-04
(5 de 5 dias con dato, a diferencia de semanas recientes con huecos): `disciplinedPct` 0%,
`againstBiasRate` y `outsideEdgeRate` no medibles (journal sin clasificar sesgo/zona los 5 dias).
`exitQuality`: `scratchRate` 0%, `fullStopRate` 54% (71/131, peor que el 39% acumulado de 45
dias), `partialRate` no disponible. `exitBaseline` revisado contra
`../scalp-cc-bus/exit-baseline.json` (asOf 2026-11-22, sin archivo nuevo desde entonces): NQ
n=12843, sin cambio frente a la lectura ya vigente. La ejecucion de esta semana (churn/revenge
los 5 dias, racha record de 19) no contradice `patterns[]`; se deja sin tocar.

## Que se repitio

1. **El EM sobre-estimo el rango casi toda la semana** en los indices (NQ/ES/YM, EM semanal
   17%/0%/17% vs 70%/40%/60% la semana pasada) y en GC en dias de extension (3a sesion seguida
   bajo banda el jueves): consistente con la vigilancia que el `pre-asia` del lunes ya pedia
   ("si se repite 2-3 dias mas, revisar en el weekly"). CL fue la unica excepcion, EM razonable
   pese al estiramiento mas extremo medido en meses.
2. **Operar fuera de zona o en contra sigue sin pagar**, confirmado otra vez: in-plan pierde
   10x menos que against (-0.70 vs -12.45pts, n=58 vs 582, acumulado 45 dias).
3. **El journal lleva 44 dias seguidos sin clasificar sesgo/zona**, y esta semana por primera
   vez en varias semanas los 5 dias tuvieron entrada de trades (131 en total) pero NINGUNO
   clasificado: la fuga de fondo (overtrade/revenge) sigue sin mostrar mejora, racha record de
   19 perdidas seguidas el martes.
4. **`bias|ES|calendar=major` cae a 8 puntos bajo el promedio** (43% n=46 vs 51%), segunda
   semana consecutiva bajo el umbral de 12 que sostenia `overrides.convictionCap` (la pasada ya
   habia caido a 11): se retira el override esta semana (ver Cambios aplicados).
5. **La `pre-asia` formal de un dia de la semana no corrio** (viernes 2026-12-04): el weekly no
   tiene como distinguir "no corrio" de "classified:false"; se anota como propuesta de metodo
   (relacionada con la que ya se dejo la semana pasada sobre `byDay` faltante del journal, pero
   aplicada ahora a `hitLog`/`reviews` diarios).

## Cambios de la semana

### Cambios aplicados

- `overrides.convictionCap["ES|calendar=major"]`: **retirado**. La brecha bajo el promedio del
  bus cayo a 8 puntos esta semana (43% n=46 vs 51% promedio), segunda semana consecutiva bajo el
  umbral de 12 que sostenia el override (la semana pasada ya habia caido a 11, primera vez bajo
  el umbral). Cumple la regla de retiro de la seccion 6.1 ("si una condicion deja de cumplirse 2
  semanas seguidas, el weekly retira el override").
- `overrides.predictionSkip["GC|range"]` se mantiene (rate 37.3%, n=63, sigue bajo 40% con
  n>=20, sin cambio de condicion).
- `overrides.zonePriors`: sin cambios esta semana (`python3 method/zone_type_rates.py`, ningun
  arquetipo con `winN>=30` y divergencia > 0.10; `bounce_val` diverge -0.089, bajo el umbral).

### Propuestas de metodo

1. **El EM de GC en dias de extension/blow-off necesita una via mas rapida que el `mult` de 30
   dias.** Evidencia: 3 sesiones seguidas bajo banda el jueves (Asia/Londres/NY) en un dia de
   8.28 ATR de estiramiento, mismo patron senalado el lunes para los indices (NQ/ES/YM bajo
   banda 7 de 9 tramos) que se repitio el resto de la semana (EM semanal NQ 17%, ES 0%, YM 17%
   vs 70%/40%/60% la semana pasada). Campo: `method/instructions.md` seccion 5
   (`emCalibration`) / `method/update_scorecard.py` (considerar un ajuste condicionado a
   `whipsawRisk`/ATR estirado, no solo al promedio de 30 dias).
2. **El weekly no distingue "la pre-asia de un dia no corrio" de "classified:false".** Evidencia:
   viernes 2026-12-04 sin `reviews/2026-12-04.md` ni `hitLog["2026-12-04"]`; el unico rastro es
   el cierre parcial en prosa que dejaron `pre-london`/`pre-ny`. Relacionado con la propuesta ya
   dejada la semana pasada sobre `byDay` faltante del journal, pero este es un gap distinto (el
   propio agente, no el journal externo). Campo: `method/watchdog.md` (marcar explicito "pre-asia
   ausente" cuando falte `hitLog[<fecha>]` y exista plan de ese dia) y este archivo
   (`method/instructions.md` seccion 6.1, paso 3).

## Leccion de la semana

Dos giros completos de narrativa en 5 dias (bajista->alcista reafirmado el jueves->bajista de
nuevo el viernes) y el rolling de sesgo/escenario A casi no se movio, pero el EM si se rompio en
bloque: cuando el mercado hace swings de esta magnitud, el riesgo real no esta en acertar la
direccion sino en que el tamano calibrado del movimiento se queda corto o largo por semanas
completas, no por un dia suelto.

## Regimen: como entro y como sale cada instrumento

- **NQ**: entro largo (dia 1 confirmado de la semana pasada, estirado), extendio sin pausa
  lunes y martes, tuvo la primera duda real el miercoles (reclamada), se reafirmo largo el
  jueves tras la prueba mas violenta medida hasta ahora, y lo rompio todo el viernes con el
  titular de OpenAI. Sale en frameConflict real (1h bajista, 4h todavia alcista), sin GO, topado
  en el techo de un FVG.
- **ES**: mismo guion que NQ, un escalon detras toda la semana. Sale bajista dia 1, topado por
  NFP (override que se retira esta semana).
- **GC**: entro largo (dia 5, conflicto de marcos abierto), confirmo GIRA con BOS real el
  miercoles, se disparo con el panico cripto-cuantico el jueves (8.28 ATR arriba) y lo devolvio
  entero horas despues (8.28 ATR abajo), la reversion mas violenta medida en este instrumento.
  Sale bajista dia 1, AVOID, 3.1 ATR estirado tras el rebote.
- **YM**: entro largo dia 1, fue el mas tranquilo del complejo toda la semana (sin seguir los
  extremos de los demas), y se convirtio en la historia del viernes: rompio el techo del
  no-trade y el PDH con 1h/4h alineados. Sale largo dia 1, 6.94 ATR estirado, el numero mas
  extremo del bus esta semana.
- **CL**: entro corto reconfirmado, vivio el squeeze mas fuerte de la semana el lunes-martes
  (rompiendo su propio nivel de invalidacion 85.48), pero el giro alcista de 2 dias se deshizo
  por completo el jueves sin ningun catalizador, extendiendo a 12.69 ATR, el mayor medido en
  meses. Sale en corto, nueva pierna confirmada tecnicamente, sin catalizador de calendario que
  la explique.
