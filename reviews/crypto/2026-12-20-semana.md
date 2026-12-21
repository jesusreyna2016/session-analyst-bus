# Revision semanal cripto · semana del 14 al 20 de diciembre (cierra domingo 20, CT)

## Ventaja

Todo el historico (`method/crypto_edge.py`, 354 zonas plan vs 354 control): **plan menos control
-0.13R ± 0.23, sin diferencia (ruido)**. El plan entero sigue sin ventaja medida contra un control
al azar.

La regla del 2026-12-12 (A+ solo a favor de las 24 h, sin Trend Checklist en contra, a <= 2 % del
precio) ya tiene muestra para mirarla sola: zonas que **cumplen** la regla, 90 (34 resueltas,
79 % de acierto, **+0.13R ± 0.29**); zonas que **no cumplen**, 264 (86 resueltas, 60 % de acierto,
-0.24R ± 0.17). La diferencia dentro del plan es grande, pero **no hay una comparacion directa
de "cumple" contra su propio control al azar con n >= 20** en este reporte: con el control general
en -0.01R ± 0.17, la brecha (0.13 frente a -0.01) es menor que el margen de error de la zona
"cumple" (± 0.29). Dicho sin adornos: la regla mejora el plan por dentro, pero todavia no esta
probado que le gane al control. Seguir midiendo antes de tocar el umbral.

## Marcador de la semana

Zonas worked/n por simbolo (resueltas, worked = llego al primer objetivo antes que al stop):
**ETHUSDT 2/5 (40 %)**, **BTCUSDT 4/5 (80 %)**. Predicciones de texto de la semana: **2/28 (7 %)**,
la peor racha del mes (0/8 lunes 14, 0/8 martes 15, 0/8 miercoles 16, 2/4 jueves 17, sin
predicciones resolubles el resto por el apagon de datos).

Close contra ny: **close 5/14 (36 %)**, **ny 1/4 (25 %)**; muestra chica en los dos lados, no
alcanza para decir si el update de la manana mejora o empeora el plan del cierre esta semana.

## Fin de semana contra entre semana

Entre semana (lunes a viernes, con datos solo lunes a jueves): **6/18 zonas resueltas, 33 %**.
Fin de semana (sabado y domingo): **0 zonas resueltas**, las dos corridas de ese tramo (sabado ny,
domingo close y ny) salieron sin feed cripto por el apagon de mas de 19 horas que empezo el
viernes por la tarde. Sin comparacion posible esta semana por el apagon, no por falta de setups.

## Donde fallo

Las claves de contexto (`byContext`, historico completo) con peor acierto y n >= 8: **titular de
etf 8/55 (15 %)**, **volatilidad implicita subiendo 26/129 (20 %)**, **hueco del CME por debajo
del precio 9/46 (20 %)**, **fondeo cargado de cortos 29/143 (20 %)**. Las 2 mejores con n >= 8:
**liquidaciones mayoria largas 5/10 (50 %)** y **prima de Coinbase plana 5/10 (50 %)**, aunque las
dos con muestra chica (n=10, apenas sobre el minimo). Por familia de zona (historico completo): la
**reversion** es la peor (55 % de acierto, n=53, -0.23R neto); **barrida** (76 %, n=37, -0.08R) y
**continuacion** (74 %, n=27, -0.07R) acertaron mas pero siguen en rojo neto de comisiones.

## Contexto fuera del grafico

La semana completa sin un hackeo de un exchange grande o de un protocolo de ETH que calificara
para subir el riesgo a ALTO (los titulares de hackeo fueron menores o de otras monedas: CertiK,
Etherscan/Microsoft, el puente de DOGE). El fondeo roto entre neutral y cargado de cortos varias
veces sin quedarse en un lado; miedo extremo todos los dias (5 a 14 sobre 100); volatilidad
implicita subiendo la mayor parte de la semana. El driver de fondo fue mas regulatorio que de
precio (SEC y WisdomTree tokenizando ETF, confirmacion de comisionados de la SEC/CFTC) y la cola
de salida de staking de ETH, que siguio creciendo toda la semana. El mayor evento real de la
semana no fue de mercado sino de datos: un apagon del feed cripto de mas de 19 horas (viernes
tarde a sabado noche UTC) que dejo 4 corridas seguidas sin plan operable.

## Semana que entra

Banco de Japon (gobernador Ueda) el miercoles 24 a la 01:05 UTC. **PCE subyacente y PIB final de
EE.UU., los dos de alto impacto, el miercoles 23 a las 13:30 UTC**: no cargar tamano de swing esa
noche. Confianza del consumidor CB el lunes 22 a las 15:00 UTC (impacto medio). Semana corta por
Navidad (jueves 24-viernes 25): liquidez mas fina de lo normal incluso entre semana.

## Propuestas de metodo

Sin propuestas firmes todavia. La regla de la 1c sigue mejorando por dentro del plan (cumple
+0.13R n=34 frente a no cumple -0.24R n=86, los dos ya sobre el minimo de 20) pero el plan entero
contra control sigue en ruido (-0.13R ± 0.23) y no hay una comparacion de "cumple" contra su propio
control con n >= 20: no tocar el umbral del 2 % ni los otros cortes de la 1c esta semana, seguir
acumulando muestra. El apagon de datos de mas de 19 horas (viernes a sabado) es un problema de
infraestructura, no de metodo: fuera del alcance de esta revision.
