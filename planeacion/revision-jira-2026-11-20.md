# Revisión del tablero AUD · 20-nov-2026

Sigue a `revision-jira-2026-11-19.md`. Hoy se hicieron dos cosas:

1. Se pasaron a **Listo** las tareas abiertas que ya están terminadas.
2. Se asignó un responsable a cada tarea que no lo tenía. La asignación aplicada está en la sección 3 y cambia en parte la recomendación de la sección 2.

Para saber qué está hecho se cruzaron las 90 issues abiertas (Por hacer y En curso) con los 220 PR de la organización FinalPatrones (título, descripción y rama) y se revisó el criterio de terminado de cada una contra lo que hace el PR.

## 1. Pasan a Listo (11)

Cada una tiene en Jira su comentario de cierre (PR + cómo comprobarlo). Siguen pendientes de pasar a VERIFICADO.

| Issue | Tarea | Responsable | PR |
|---|---|---|---|
| AUD-169 | S6-03 · ms07: alertas de precio con ZSET | Alejandro | ms07#1 · FrontEnd#28 |
| AUD-171 | S6-05 · ms04: órdenes En Revisión | Laura | ms04#11 · FrontEnd#39 |
| AUD-173 | S6-07 · ms09: volumen anómalo y Operaciones Restringidas | Alejandro | ms09#5 · FrontEnd#40 |
| AUD-190 | S7-08 · Escenario 6: núcleo (comisionista, aislamiento, firma) | Carlos | ms12#4, #6, #7 · inf04#18 · ms01#14 · ms04#12 · ms05#14 |
| AUD-205 | S5-15 · QA E2E: cancelación, encolado y notificaciones | Carlos | FrontEnd#52 (5/5 corridas en verde) |
| AUD-213 | S7-08f · Frontend ms12: escenario 6 | Carlos | FrontEnd#49, #50, #53, #55 |
| AUD-214 | S7-08b · ms04: OrdenFirmada → Firmada por Comisionista | Laura | ms04#12 |
| AUD-224 | Apoyo: autorización por objeto en ms12 | Alejandro | ms12#4, #6 |
| AUD-229 | Subtarea Laura (patrones de diseño, AUD-227) | Laura | ms02#7 (Chain of Responsibility) · ms04#13 (State) · ms05#15 (Adapter) |
| AUD-232 | S6-23 · Avatar y foto de perfil (db21) | Mateo | ms01#12, #13, #15 · FrontEnd#44, #45, #47, #50 · ms12#3, #5 |
| AUD-255 | S6-46 · ms12 + ms13: chat por WebSocket | **sin responsable** → recomendado: Mateo (autor de los PR) | ms12#6 · ms13#5 · inf05#28 · FrontEnd#53 |

**Siguen abiertas** (no cumplen todavía el criterio):

- **AUD-168:** no hay evidencia de que la restricción solo premium esté activa. Se relaciona con AUD-261.
- **AUD-206:** depende de configurar los destinos de las alarmas técnicas (AUD-238).
- **AUD-180:** no hay enlace al manual v1.
- **AUD-230 y las subtareas de patrones de Carlos y Alejandro (AUD-231, AUD-228):** no hay PR ni documento.

Por otro lado, **AUD-178** volvió a Listo y aparecieron en Listo AUD-155, AUD-162, AUD-166 y AUD-290. Ninguna de esas cinco se revisó hoy.

## 2. Responsables recomendados (65 tareas sin responsable)

Criterio para recomendar:

- **Quién conoce el servicio**, según los PR mergeados de cada repositorio:
  - Mateo: infraestructura (inf04/inf05), VPS, Infisical, ms01, ms06, ms08, ms10, ms13.
  - Laura: ms02, ms04, ms05, frontend de órdenes y requerimientos.
  - Alejandro: ms07, ms09, ms03 y ms13 (por sus PR), Jira, SonarCloud y gestión.
  - Carlos: ms11, ms14, ms12, QA y E2E, datos sembrados, arquitectura y SAD.
- **Equilibrar la carga.** Con lo que ya tiene cada uno abierto:

| Persona | Abiertas hoy | Recomendadas | Total |
|---|---|---|---|
| Mateo | 5 | 16 (+ AUD-255, ya en Listo) | 21 |
| Laura | 2 | 15 | 17 |
| Alejandro | 5 | 17 | 22 |
| Carlos | 5 | 16 | 21 |

Las tareas que tocan la VPS o Infisical se recomiendan a Mateo porque hoy solo él tiene ese acceso (AUD-240 resuelve eso).

**Prioridad.** Quedan 4 días para el cierre del 24-nov:

- **Alta:** afecta la demo, el cierre o la seguridad. Conviene hacerla antes del 24-nov.
- **Baja:** viene de los backlogs de los repositorios (etiqueta `backlog-pendiente`) y puede quedar documentada como trabajo futuro.

### Mateo

| Issue | Tarea | Prioridad | Por qué Mateo |
|---|---|---|---|
| AUD-238 | S6-29 · Infisical: ALARMAS_TECNICAS_DESTINOS y administrador inicial | Alta | Acceso a Infisical. Desbloquea AUD-206 |
| AUD-237 | S6-28 · Rotar ALPACA_CLIENT_SECRET | Alta | Secretos; seguridad |
| AUD-234 | S6-25 · Integrar ramas sin merge y limpiar ramas | Alta | Autor de casi todas las ramas |
| AUD-240 | S6-31 · VPS: llaves SSH del equipo | Alta | Único con acceso; reparte el acceso |
| AUD-235 | S6-26 · VPS: limitar runners y caché de build | Baja | Infraestructura |
| AUD-243 | S6-34 · inf01: token revocado en caché y 503 | Baja | inf01 + ms01 |
| AUD-288 | S6-79 · inf05: acelerar el playbook | Baja | inf05 |
| AUD-257 | S6-48 · inf04: OpenAPI de los servicios que faltan | Baja | inf04 |
| AUD-251 | S6-42 · ms01: avatar en /admin/usuarios y borrado al anonimizar | Baja | Extensión de su AUD-232 |
| AUD-250 | S6-41 · ms01: purga de refresh_token e inbox | Baja | ms01 |
| AUD-247 | S6-38 · ms01: canal del MFA por usuario | Baja | ms01 + ms08 |
| AUD-244 | S6-35 · ms01: cambio de correo y teléfono | Baja | ms01 |
| AUD-270 | S6-61 · ms08: webhook de Twilio y límite MFA | Baja | ms08 |
| AUD-271 | S6-62 · ms08: correo HTML y webhook de Resend | Baja | ms08 |
| AUD-269 | S6-60 · ms06: conciliación con Alpaca y liquidación | Baja | ms06 |
| AUD-278 | S6-69 · ms10: reproyección y lecturas en db02 | Baja | ms10 |

### Laura

| Issue | Tarea | Prioridad | Por qué Laura |
|---|---|---|---|
| AUD-291 | Error · Menú de opciones doble en celular | Alta | Frontend (10 PR); se ve en la demo |
| AUD-187 | S7-05 · Corregir observaciones del cliente y defectos | Alta | Requerimientos; coordina con el equipo |
| AUD-181 | S6-15 · Video de máximo 10 min | Alta | Coordina (participan los 4); menos carga |
| AUD-282 | S6-73 · Frontend: capacidad de compra y OTP | Baja | Frontend de órdenes |
| AUD-281 | S6-72 · Frontend: sectores y mercados desde ms02 | Baja | ms02 |
| AUD-256 | S6-47 · ms02: OpenAPI con drf-spectacular | Baja | ms02 |
| AUD-264 | S6-55 · ms04: salto de precio al liberar orden | Baja | ms04 |
| AUD-265 | S6-56 · ms04: Postman y openapi.yaml | Baja | ms04 |
| AUD-266 | S6-57 · ms04 + ms08: vencimiento de la cola | Baja | ms04 |
| AUD-267 | S6-58 · ms04: pool de db02 sin escrituras | Baja | ms04 |
| AUD-249 | S6-40 · ms04: preferencias de operación | Baja | ms04 |
| AUD-248 | S6-39 · ms01 + ms04: segundo factor para órdenes grandes | Baja | Lado ms04 (`ReglaAutorizacionDoble`, ms04#13) |
| AUD-268 | S6-59 · ms05: flujo trade_updates de Alpaca | Baja | ms05 (Adapter, ms05#15) |
| AUD-246 | S6-37 · ms05: estado de la cuenta del bróker | Baja | ms05 |
| AUD-245 | S6-36 · ms01 + ms05: datos del bróker tras rechazo | Baja | ms05 |

### Alejandro

| Issue | Tarea | Prioridad | Por qué Alejandro |
|---|---|---|---|
| AUD-182 | S6-16 · Review, acta y retrospectiva del Sprint 6 | Alta | Administra Jira y las actas |
| AUD-192 | S7-10 · Cierre con el cliente, retrospectiva y firmas | Alta | Gestión; también tiene el reporte de Jira (AUD-217) |
| AUD-227 | Patrones de diseño por integrante (padre) | Alta | Coordina las subtareas que faltan (AUD-228, AUD-230, AUD-231) |
| AUD-261 | S6-52 · ms07: alertas solo para premium | Alta | ms07; cierra también AUD-168 |
| AUD-242 | S6-33 · Protección de rama en main | Alta | Gestión y proceso (requiere admin de la organización) |
| AUD-263 | S6-54 · SonarCloud: ms07, ms10, inf05 | Baja | Va con su AUD-188 (SonarQube) |
| AUD-289 | S6-80 · Decidir SMS real con Twilio | Baja | Decisión de alcance con el cliente |
| AUD-252 | S6-43 · Requerimientos: recuperación e inventario de pantallas | Baja | Requerimientos y casos de uso |
| AUD-284 | S6-75 · Contratos: UsuarioRegistrado y convención de errores | Baja | Transversal; revisión de documentos |
| AUD-262 | S6-53 · ms07: limpieza del outbox y alertas por movimiento | Baja | ms07 |
| AUD-274 | S6-65 · ms09: actividad del usuario | Baja | ms09 |
| AUD-280 | S6-71 · ms13: revocación, contrato y pruebas del WS | Baja | Tiene PR en ms13 |
| AUD-275 | S6-66 · ms10: exportación PDF | Baja | Python, como ms09; descarga a Mateo |
| AUD-276 | S6-67 · ms10: P&G no realizada | Baja | Ídem |
| AUD-277 | S6-68 · ms10: reporte del comisionista y mensual | Baja | Ídem |
| AUD-272 | S6-63 · ms08: programar RESUMEN_DIARIO | Baja | Descarga a Mateo |
| AUD-273 | S6-64 · ms08: Telegram y limpieza del repo | Baja | Descarga a Mateo |

### Carlos

| Issue | Tarea | Prioridad | Por qué Carlos |
|---|---|---|---|
| AUD-183 | S7-01 · Entrega final y demo con acta | Alta | Hizo el acta de constitución (AUD-84) |
| AUD-179 | S6-13 · Manual técnico v1 | Alta | Arquitectura; va con su SAD (AUD-177, AUD-191) |
| AUD-241 | S6-32 · Demo: Twilio, saldo de usuarios y red | Alta | QA E2E (AUD-205); prepara datos de demo |
| AUD-233 | S6-24 · ms10: decidir datos sembrados de la junta | Alta | Hizo la siembra (AUD-220); se ve en la demo |
| AUD-286 | S6-77 · Catálogo de arquitectura: componentes nuevos | Baja | Arquitectura |
| AUD-285 | S6-76 · Postman con newman contra la VPS | Baja | QA |
| AUD-283 | S6-74 · Frontend: calidad, e2e en CI y chunks | Baja | Sus E2E (FrontEnd#52) |
| AUD-287 | S6-78 · Alertas de Grafana | Baja | Observabilidad (ms14) |
| AUD-279 | S6-70 · ms14: formato de log, filtros, OpenAPI | Baja | ms14 |
| AUD-239 | S6-30 · Secretos de Mojolicious en ms14 | Baja | ms14 |
| AUD-236 | S6-27 · db06: snapshots y retención de logs-* | Baja | db06 (ms14) |
| AUD-253 | S6-44 · ms11: reembolsos y disputas de Stripe | Baja | ms11 |
| AUD-254 | S6-45 · ms11: workflow calidad.yml | Baja | ms11 |
| AUD-258 | S6-49 · ms03: capitalización de mercado | Baja | Reparte ms03 para descargar a Alejandro |
| AUD-259 | S6-50 · ms03: caché negativa y estado del proveedor | Baja | Ídem |
| AUD-260 | S6-51 · ms03: Postman contra la VPS e Infisical | Baja | QA |

Las épicas sin responsable (AUD-86 a AUD-99) no se incluyen: agrupan tareas y no hace falta asignarlas.

## 3. Asignación aplicada en Jira (20-nov)

Se asignaron las 65 tareas sin responsable y AUD-255. Respecto a la recomendación de la sección 2 cambian dos criterios:

- **Las tareas que dependen unas de otras quedan con la misma persona.**
- **Las tareas grandes o de varios servicios se parten en subtareas**, una por cada persona que interviene.

### Cadenas que quedan con una sola persona

| Cadena | Responsable |
|---|---|
| Actas y cierre: AUD-182 → AUD-183 → AUD-192 (→ AUD-217, que ya tenía), y AUD-187, que sale de la demo | Alejandro |
| ms07 premium: AUD-261, con su AUD-168 | Alejandro |
| SonarCloud: AUD-263, con su AUD-188 | Alejandro |
| Revocación de tokens: AUD-243 (inf01) + AUD-280 (ms13) | Alejandro |
| ms03 completo: AUD-258, AUD-259, AUD-260 | Alejandro |
| Padre de las subtareas de patrones de cada integrante: AUD-227 | Alejandro |
| ms10 completo: AUD-233 (datos sembrados, sigue a su AUD-220), AUD-275, AUD-276, AUD-277, AUD-278 | Carlos |
| ms14 completo: AUD-279, AUD-239, AUD-236, AUD-287 | Carlos |
| ms11: AUD-253, AUD-254 (con su AUD-203) | Carlos |
| E2E y QA: AUD-283, AUD-285 (con su AUD-205) | Carlos |
| Twilio y MFA: AUD-289 (decidir SMS) → AUD-247 → AUD-270 | Mateo |
| ms08 completo: AUD-270, AUD-271, AUD-272, AUD-273 | Mateo |
| ms01 y avatar: AUD-251 (sigue a su AUD-232), AUD-250, AUD-244 | Mateo |
| Secretos: AUD-238 (desbloquea su AUD-206), AUD-237 | Mateo |
| VPS y ramas: AUD-234, AUD-235, AUD-240, AUD-288 | Mateo |
| Chat por WebSocket: AUD-255 (autor de los PR) | Mateo |
| Manuales: AUD-179 (manual técnico v1) → AUD-216 (manuales corregidos, que ya tenía) | Laura |
| ms04, ms05 y la saga: AUD-264 a AUD-269, AUD-249, AUD-246, AUD-245, AUD-248 | Laura |
| ms02 y su frontend: AUD-256, AUD-281, AUD-282, AUD-291 | Laura |
| Requerimientos: AUD-252 | Laura |

Quedan sueltas:

- AUD-241 (preparar la demo) → Carlos.
- AUD-242 (protección de rama) y AUD-257 (OpenAPI en inf04) → Alejandro.
- AUD-284 (contratos) y AUD-286 (catálogo) → Carlos, por arquitectura.

### Subtareas creadas

| Padre (responsable) | Subtareas |
|---|---|
| AUD-181 Video (Laura, también hace la edición final) | AUD-293 Mateo · AUD-294 Laura · AUD-295 Alejandro · AUD-296 Carlos: cada uno graba su parte |
| AUD-187 Observaciones del cliente (Alejandro, consolida la lista) | AUD-297 Mateo · AUD-298 Laura · AUD-299 Alejandro · AUD-300 Carlos: cada dueño corrige sus servicios |
| AUD-245 Datos del bróker tras un rechazo (Laura: ms05 y frontend) | AUD-301 Mateo: ms01 publica DatosIdentificacionActualizados |
| AUD-248 Segundo factor en órdenes grandes (Laura: ms04) | AUD-302 Mateo: ms01 incluye el valor en OperacionSensible |

### Carga resultante (tareas y subtareas abiertas)

| Persona | Ya tenía | Asignadas hoy | Subtareas nuevas | Total |
|---|---|---|---|---|
| Mateo | 5 | 15 (+ AUD-255, ya en Listo) | 4 | 24 |
| Laura | 2 | 17 | 2 | 21 |
| Alejandro | 5 | 16 | 2 | 23 |
| Carlos | 5 | 16 | 2 | 23 |

Las subtareas de Mateo en AUD-245 y AUD-248 son cambios pequeños en ms01.

### Sin responsable a propósito

- **Las 14 épicas** (AUD-86 a AUD-99): agrupan tareas de varias personas.
- **AUD-225:** historia ya en VERIFICADO; dice "cada integrante".
