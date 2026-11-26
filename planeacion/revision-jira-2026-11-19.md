# Revisión del tablero AUD · 19-nov-2026

Se revisaron las 21 issues que estaban en **Listo**. Para cada una se miró:

- el criterio de terminado;
- el comentario de cierre obligatorio (PR + cómo comprobarlo, `CLAUDE.md`);
- el estado de los PR en GitHub (los 25 PR citados están mergeados);
- una prueba de humo en `https://accionesud.online`: las rutas `/api/*` responden 401 sin token (servicio desplegado detrás de inf01) y las pantallas cargan con 200.

No se probó con tokens de cada rol ni se entró a la VPS (el acceso por ssh fue bloqueado en esta sesión).

**Resultado:** 12 pasan a **VERIFICADO** y 9 vuelven a **En curso**. Cada una tiene un comentario en Jira con el motivo.

## Pasan a VERIFICADO (12)

| Issue | Tarea | Responsable | Evidencia |
|---|---|---|---|
| AUD-167 | S6-01 · ms11: suscripción premium con Stripe | Carlos | ms11#9, #10 · inf04#14. `/api/suscripciones/*` y `/webhooks/stripe` sin firma → 401 |
| AUD-170 | S6-04 · ms02: horarios, feriados y contingencias | Laura | ms02#3. El pendiente (ms02-publicador) quedó resuelto con inf04#15 |
| AUD-172 | S6-06 · ms09: traza de una orden y filtros | Alejandro | ms09#4 · FrontEnd#40 |
| AUD-174 | S6-08 · ms10: reporte CSV del usuario | Mateo | ms10#1 · inf04#12. *Nota:* el enlace a la documentación apunta a la VPS de OVH, que ya venció |
| AUD-175 | S6-09 · ms10: dashboard de la junta | Mateo | ms10#2 |
| AUD-176 | S6-10 · Logs técnicos db15 → Alloy → Loki | Mateo | inf05#22 · inf04#11 |
| AUD-207 | S6-10b · ms14: indexación en db06 y AlarmaTecnica | Carlos | inf05#27 · ms14#7 · inf04#16 · FrontEnd#48. 100 309 documentos indexados, sin duplicados en producción. La alarma llegó a ms08 en local |
| AUD-208 | S6-18 · Frontend: watchlist y alertas | Alejandro | FrontEnd#28, #29, #39 · ms07#2 |
| AUD-209 | S6-19 · Frontend: SL/TP, horarios, En Revisión | Laura | FrontEnd#36, #39 · ms04#11 · ms02#3 · inf04#15 |
| AUD-210 | S6-21 · Frontend: reporte CSV y dashboard de la junta | Mateo | FrontEnd#34 |
| AUD-211 | S6-22 · Frontend: panel de la tubería ms14 | Carlos | ms14#4 · FrontEnd#40 |
| AUD-220 | Apoyo: datos sembrados de la junta | Carlos | ms10#2 (`sembrar_junta`, ya corrido en producción) |

## Vuelven a En curso (9)

| Issue | Tarea | Responsable | Por qué no está lista | Qué falta para cerrarla |
|---|---|---|---|---|
| AUD-168 | S6-02 · ms07: watchlist premium | Alejandro | El criterio pide 403 para un usuario no premium. El cierre deja esa restricción pendiente de `ALERTAS_SOLO_PREMIUM=true` y no hay evidencia de que esté activa | Activar la variable en Infisical `/ms07`, redesplegar y comentar la prueba (no premium → 403, premium → 200) |
| AUD-169 | S6-03 · ms07: alertas de precio con ZSET | Alejandro | No tiene comentario de cierre. El código existe (ms07#1, FrontEnd#28) | Comentar: disparo único al cruzar el umbral, aviso que llega a ms08 y reindexado del índice |
| AUD-171 | S6-05 · ms04: órdenes En Revisión | Laura | No tiene comentario de cierre. El código existe (ms04#11, FrontEnd#39) | Comentar los PR y el flujo: cambio de horario → En Revisión → reconfirmar o cancelar |
| AUD-178 | S6-12 · Requerimientos adicionales del cliente | Laura | No tiene comentario. No se encontró el documento ni en el repo ni en Drive | Enlace al documento (2 o más requerimientos) y quién lo revisó |
| AUD-180 | S6-14 · Manual de usuario v1 | Alejandro | No tiene comentario. Solo existe el manual v0 | Enlace al manual v1 completo y quién lo revisó |
| AUD-205 | S5-15 · QA E2E: cancelación, encolado y notificaciones | Carlos | No tiene comentario. Existe FrontEnd#52, pero no hay evidencia de que las pruebas pasen de forma repetible | PR, comando y resultado de corridas en verde (o del job de CI) |
| AUD-206 | S6-03b · ms08: AlertaDisparada, HorarioMercadoCambiado, AlarmaTecnica | Mateo | El cierre dice que `ALARMAS_TECNICAS_DESTINOS` está "pendiente de configurar", así que AlarmaTecnica no tiene destinatario | Configurar los destinos y comprobar que AlarmaTecnica y HorarioMercadoCambiado llegan como aviso |
| AUD-230 | Subtarea "Mateo" (de AUD-227, patrones de diseño) | Mateo | No tiene descripción ni comentario, y la tarea padre AUD-227 sigue en Por hacer | Enlace al aporte (ms# y patrones revisados) |
| AUD-232 | S6-23 · ms01 + Frontend: avatar en Azure Blob (db21) | Mateo | No tiene comentario de cierre. El código existe (ms01#12, #13, #15 · FrontEnd#44, #45, #47, #50 · ms12#3, #5) | Comentar los PR y los pasos para comprobarlo (avatar de color, subir y quitar foto, endpoints) |

## Observaciones

- Cinco de las nueve devueltas (AUD-169, 171, 205, 232 y en parte 168) tienen el código mergeado. Les falta sobre todo el comentario de cierre con la evidencia: con ese comentario pueden pasar directo a VERIFICADO.
- AUD-207 está verificada, pero la AlarmaTecnica solo llega al equipo técnico cuando se cierre AUD-206.
