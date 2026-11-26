# Notificaciones por canal preferido y estadísticas del activo (AUD-95, AUD-92)

8-nov-2026. Cierre de las tareas abiertas de las épicas EP-08 (AUD-95) y EP-05 (AUD-92).

| Tarea | Repositorio y rama | Resumen |
|---|---|---|
| AUD-157 · S5-02 | ms08 `feat/ms08/notificaciones/eventos-canal-preferido` | Consumidor de `ms08.eventos`, réplica de E01 y E02 en db03, plantillas, dedupe `{eventId}:{destinatario}`, cuotas, DLQ y `GET /notificaciones`. |
| AUD-206 · S6-03b | misma rama de ms08 | AlertaDisparada al usuario, HorarioMercadoCambiado a los interesados en el mercado, AlarmaTecnica al equipo (`ALARMAS_TECNICAS_DESTINOS`). |
| (apoyo a AUD-157) | ms01 `feat/ms01/notificaciones/contacto-interno` | `GET /interno/usuarios/{id}/contacto` para usuarios que ms08 no tiene replicados. |
| AUD-164 · S5-09 | ms03 `feat/ms03/historico/series-y-estadisticas` | Barras diarias en `mdb_mercado.barras_diarias`, descarga incremental y estadísticas verificadas contra pandas y numpy. |
| AUD-201 · S5-10b | FrontEnd `feat/frontend/notificaciones/centro-y-estadisticas` | Centro de notificaciones, contador de avisos y tarjeta de estadísticas. |

**Decisiones que cruzan repositorios**
- E06 `HorarioMercadoCambiado`: el campo `tipo` pasa a `tipoHorario` porque choca con el sobre. Se detectó al probar con RabbitMQ real.
- ms08 no usa `datos-broker` de ms01 para el contacto (trae datos de identidad que no necesita): endpoint propio.
- AUD-156 (preferencias en ms01) ya estaba implementada en el código desde el 2-nov; en Jira sigue "Por hacer".

Detalle y verificación en el apunte de cada repositorio.
