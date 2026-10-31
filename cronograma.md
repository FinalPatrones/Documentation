# Acciones UD — Cronograma por sprints

> **Versión 3 (16-oct-2026).** Reconstruido a partir del enunciado ([2026-3 Instrumento Financiero.pdf](../enunciado/instrumento-financiero-2026-3.pdf)) y del [acta de constitución](../entregables/acta-constitucion.docx) (§2.3.1 reuniones, §5.2 cronograma, §5.3 épicas). Es el mismo plan que está cargado en Jira (proyecto AUD, tablero 2). La versión anterior quedó en [cronograma-v2.md](../obsoletos/cronograma-v2.md).

## 1. Supuestos

- **7 sprints de una semana**: 2 de planeación, 4 de desarrollo y 1 de implementación. Cada semana de Jira es un sprint.
- **Semanas de martes a lunes**, para que cada sprint empiece el día de la reunión con el cliente. El Sprint 7 va del martes 17 (entrega final) al martes 24-nov (cierre y firmas).
- **Capacidad planeada: 36 – 38 puntos por sprint de desarrollo** (4 personas, 18 – 26 h/semana cada una según el acta §2.4). Se recalcula con la velocidad real al cerrar el Sprint 3.
- **Tareas puntuales**: el trabajo de cada sprint está partido en tareas por componente (`ms#`, `db#`, `inf#`), cada una con la HU, RF y CU de origen en sus referencias. Cada tarea de desarrollo incluye sus pruebas y su pantalla cuando aplica (DoD).
- Las tareas **no tienen responsable asignado**: se reparten en el sprint planning.
- Festivos (lunes): 2-nov y 16-nov. Caen en el último día del Sprint 4 y del Sprint 6.

## 2. Vista general

| Sprint | Fechas | Fase | Objetivo | Pts | Hito al cerrar |
|---|---|---|---|---|---|
| **Sprint 1 · Planeación I** | 6 oct – 12 oct | Planeación | Organización Scrum, arquitectura base, requerimientos, casos de uso, DoD y backlog | 28 | Catálogo, requerimientos, CU, DoD, manual v0 ✅ |
| **Sprint 2 · Planeación II** | 13 oct – 19 oct | Planeación | Alcance priorizado con el cliente, acta firmada, HU y diagramas de CU, mockup, SAD v0.1, VPS con CI | 40 | Acta firmada · VPS con CI |
| **Sprint 3 · Ver el mercado** | 20 oct – 26 oct | Desarrollo | Inc. 1: registro, cuenta en Alpaca, login con MFA, roles y dashboard con cotizaciones reales | 38 | Demo martes 27-oct |
| **Sprint 4 · Comprar y vender** | 27 oct – 2 nov | Desarrollo | Inc. 2: depósito y retiro, compra y venta Market/Limit con la saga completa, portafolio y saldo | 37 | Demo martes 3-nov |
| **Sprint 5 · Operar informado** | 3 nov – 9 nov | Desarrollo | Inc. 3: notificaciones, registro inmutable, historial, cancelación, SL/TP y encolado | 36 | Demo martes 10-nov |
| **Sprint 6 · Premium y cumplim.** | 10 nov – 16 nov | Desarrollo | Inc. 4: premium, horarios, auditoría y restricción, reportes, junta, logs; documentación de la entrega | 38 | **Entrega final martes 17-nov** |
| **Sprint 7 · Implementación** | 17 nov – 24 nov | Implementación | Entrega final 17-nov, despliegue final, pruebas de carga y fallos, correcciones, cierre y firmas 24-nov | 20 | Cierre y firmas martes 24-nov |

```mermaid
gantt
  dateFormat YYYY-MM-DD
  axisFormat %d-%b
  section Planeación
  Sprint 1 Planeación I             :done, s1, 2026-10-06, 7d
  Sprint 2 Planeación II            :active, s2, 2026-10-13, 7d
  section Desarrollo
  Sprint 3 Ver el mercado           :s3, 2026-10-20, 7d
  Sprint 4 Comprar y vender         :s4, 2026-10-27, 7d
  Sprint 5 Operar informado         :s5, 2026-11-03, 7d
  Sprint 6 Premium y cumplimiento   :s6, 2026-11-10, 7d
  section Implementación
  Entrega final                     :milestone, 2026-11-17, 0d
  Sprint 7 Implementación           :s7, 2026-11-17, 8d
  Cierre y firmas                   :milestone, 2026-11-24, 0d
```

## 3. Ceremonias (acta §2.3.1)

| Ceremonia | Cuándo | Duración | Salida |
|---|---|---|---|
| Reunión con el cliente (review) | Martes o jueves, al inicio de cada sprint | 30 – 60 min | Acta con el cliente (mínimo una por sprint) |
| Sprint planning | Inicio de cada sprint, después de la reunión con el cliente, 6:00 – 8:00 p.m. | 2 h | Sprint backlog en Jira con tareas estimadas |
| Daily modificado | Lunes, miércoles y viernes, 7:00 p.m. | 10 – 15 min | Jira actualizado; impedimentos registrados |
| Refinamiento del backlog | Miércoles, 7:00 – 8:00 p.m. | 1 h | Tareas del siguiente sprint con referencias y puntos; decisiones de arquitectura aprobadas |
| Revisión y retrospectiva | Sábado de cierre del sprint, 7:00 – 8:00 p.m. | 1 h | Acta interna y acciones de mejora |

Cada sprint tiene en Jira una tarea de ceremonia ("Review con el cliente, acta y retrospectiva") para dejar evidencia del entregable 3.

## 4. Épicas en Jira

| Épica | Uso |
|---|---|
| **AUD-83** Historias de Usuario · **AUD-84** Acta de Constitución con y sin Costos · **AUD-85** Diagramas Casos de Uso | Épicas de Laura (se conservan); agrupan tareas de planeación |
| PL-01 Gestión del proyecto y entregables · PL-02 Arquitectura, requerimientos y SAD | Planeación, documentación y cierre |
| EP-01 – EP-12 | Las 12 épicas funcionales del acta §5.3 |

---

## 5. Planeación

### Sprint 1 · Planeación I (6 – 12 oct) — cerrado

**Objetivo:** Organización Scrum, arquitectura base, requerimientos, casos de uso, DoD y backlog.

| # | Tarea | Épica | Pts | Referencias |
|---|---|---|---|---|
| S1-01 | Reunión de arranque (8-oct): Scrum, roles, dailies L-M-V 7 p.m. y acta | PL-01 | 1 |  |
| S1-02 | Configurar Jira: proyecto AUD, tablero y columnas | PL-01 | 1 |  |
| S1-03 | Catálogo de arquitectura: ms01–ms14, db01–db17, inf01–inf04, ext01–ext07 | PL-02 | 5 |  |
| S1-04 | Diagrama por dominios con la numeración del catálogo | PL-02 | 2 |  |
| S1-05 | Documento de patrones arquitectónicos | PL-02 | 3 |  |
| S1-06 | Especificación de requerimientos: RF-01–RF-59, RNF-01–RNF-17 y estados de la orden | PL-02 | 5 |  |
| S1-07 | Descripción de los casos de uso CU-01–CU-36 | AUD-85 | 3 |  |
| S1-08 | Definición de terminado (DoD) | PL-01 | 1 |  |
| S1-09 | Manual de aplicación v0 | PL-01 | 2 |  |
| S1-10 | Backlog de historias trazado a RF/CU y estimado | AUD-83 | 3 |  |
| S1-11 | Cronograma v2 y propuesta de priorización del alcance | PL-01 | 2 |  |
| S1-12 | Revisión y retrospectiva del Sprint 1 | PL-01 | — |  |

### Sprint 2 · Planeación II (13 – 19 oct) — en curso

**Objetivo:** Alcance priorizado con el cliente, acta firmada, HU y diagramas de CU, mockup, SAD v0.1, VPS con CI.

| # | Tarea | Épica | Pts | Referencias |
|---|---|---|---|---|
| S2-01 | Reunión con el cliente (13-oct): priorización del alcance y acta | PL-01 | 1 |  |
| S2-02 | Acta: metodología, roles, reuniones, objetivos y metas | AUD-84 | 2 | Entregable 1 |
| S2-03 | Acta: cotización escenario académico y de producción | AUD-84 | 3 | Entregable 1 |
| S2-04 | Acta: cronograma por sprints, WBS y épicas (cronograma v3) | AUD-84 | 2 | Entregable 1 |
| S2-05 | Revisión de calidad y firma del acta de constitución | AUD-84 | 1 | Entregable 1 |
| S2-06 | Ajustar historias de usuario con decisiones del cliente y criterios de aceptación | AUD-83 | 3 |  |
| S2-07 | Refinamiento y planning poker del Sprint 3 | AUD-83 | 1 |  |
| S2-08 | Diagramas de casos de uso por actor | AUD-85 | 3 | Inversionista, Comisionista, Administrador, Oficial de Cumplimiento, Junta Directiva |
| S2-09 | Mockup de las pantallas principales | PL-01 | 3 |  |
| S2-10 | SAD v0.1: generalidades, stakeholders, motivadores, restricciones y escenarios de calidad | PL-02 | 3 | Entregable 4 |
| S2-11 | Decidir lenguajes por ms# y framework del frontend | PL-02 | 1 |  |
| S2-12 | Contratos de eventos (nombre + payload) y modelo relacional v1 en 3FN | PL-02 | 3 |  |
| S2-13 | VPS pública con Docker Compose, dominio y TLS | EP-01 | 5 | inf04 · antes HU-01 |
| S2-14 | Repositorio, CI de calidad (cobertura, SonarQube) y despliegue automático | EP-01 | 5 | antes HU-02 |
| S2-15 | Cuentas sandbox: Alpaca Broker API, SendGrid, Twilio, Stripe y SonarCloud | PL-01 | 2 | ext: Alpaca Broker API (no Trading API), 5 números verificados en Twilio |
| S2-16 | Plantillas de actas (equipo y cliente) y plan de pruebas | PL-01 | 2 | Entregables 2 y 3 |
| S2-17 | Revisión y retrospectiva del Sprint 2 | PL-01 | — |  |

**Salida:** acta firmada con el alcance priorizado, historias y diagramas de casos de uso, Sprint 3 planeado y VPS pública con CI de calidad.

## 6. Desarrollo

### Sprint 3 · Inc. 1 "Ver el mercado con acceso seguro" (20 – 26 oct)

**Objetivo:** Inc. 1: registro, cuenta en Alpaca, login con MFA, roles y dashboard con cotizaciones reales.

| # | Tarea | Épica | Pts | Referencias |
|---|---|---|---|---|
| S3-01 | inf01: enrutamiento /api/* y validación de JWT con auth_request a ms01 | EP-01 | 3 | HU-03 · RF-03 |
| S3-02 | inf02: vhosts /critico y /soporte, exchange acciones.eventos, DLQ y Shovel | EP-01 | 3 | HU-04 |
| S3-03 | Outbox transaccional e inbox con event_id reutilizables | EP-01 | 2 | HU-04 · RF-49 |
| S3-04 | ms01: modelo de identidad en 3FN (usuarios, roles, estado, intereses) | EP-02 | 2 | HU-06 · HU-09 |
| S3-05 | ms01: registro de usuario y evento UsuarioRegistrado | EP-02 | 3 | HU-06 · RF-01 · CU-08 |
| S3-06 | ms05: crear la cuenta en Alpaca Broker API al consumir UsuarioRegistrado | EP-02 | 5 | HU-08 · RF-02 · CU-08 |
| S3-07 | ms01: inicio de sesión, emisión de JWT y JWKS | EP-02 | 2 | HU-07 · RF-03 · CU-01 |
| S3-08 | ms01 + ms08: MFA con código hasheado en db05 y envío por endpoint interno | EP-02 | 5 | HU-10 · RF-03 · CU-01 · el código nunca pasa por el bus |
| S3-09 | ms01: administración de usuarios internos, roles y estado | EP-02 | 3 | HU-09 · RF-40 · CU-26 |
| S3-10 | ms02: catálogo de mercados y acciones con estado abierto/cerrado | EP-04 | 3 | HU-16 · RF-50 · CU-13 |
| S3-11 | ms03: cotización de una acción con caché en db04 | EP-05 | 3 | HU-20 · RF-04 |
| S3-12 | Frontend: registro, login con MFA y dashboard por intereses | EP-05 | 3 | HU-22 · RF-04 · Escenario 1 |
| S3-13 | Pruebas de integración del Inc. 1 y cobertura en ms01 | EP-01 | 1 | DoD |
| S3-14 | Review con el cliente (27-oct), acta y retrospectiva del Sprint 3 | PL-01 | — | Entregable 3 |

**Servicios que nacen:** ms01, ms02, ms03, ms05 (cuentas), ms08 (solo el envío del código MFA). **Escenarios:** 1 (parcial) y 5.
**Riesgo:** depende de que la Alpaca Broker API sandbox esté aprobada antes del 20-oct (S2-15).

### Sprint 4 · Inc. 2 "Comprar y vender" (27 oct – 2 nov)

**Objetivo:** Inc. 2: depósito y retiro, compra y venta Market/Limit con la saga completa, portafolio y saldo.

| # | Tarea | Épica | Pts | Referencias |
|---|---|---|---|---|
| S4-01 | ms06: modelo de fondos y portafolio en 3FN (cuentas, movimientos, reservas, posiciones) | EP-07 | 2 |  |
| S4-02 | ms06: depósito y retiro de fondos con OTP sobre el sandbox de Alpaca | EP-07 | 5 | HU-33 · RF-35 · CU-22 |
| S4-03 | ms06: comisión 2 % parametrizable, división 60/40 y redondeo a 2 decimales | EP-07 | 3 | HU-36 · RF-08 · RF-09 |
| S4-04 | ms04: máquina de estados de la orden con los 11 estados | EP-06 | 3 | Incluye Firmada por Comisionista y Detenida aunque sus flujos lleguen después |
| S4-05 | ms04: previsualizar total y comisión antes de confirmar | EP-06 | 2 | HU-28 · RF-08 |
| S4-06 | ms04: saga de compra con reserva síncrona en ms06 y evento OrdenLista | EP-06 | 5 | HU-24 · RF-05 · RF-49 · CU-02 |
| S4-07 | ms05: enviar Market/Limit a Alpaca y publicar el resultado con ejecución parcial | EP-06 | 5 | HU-26 · RF-15 · RF-41 · OrdenEjecutada / OrdenRechazada |
| S4-08 | ms06: liquidar o compensar la reserva con inbox idempotente | EP-07 | 2 | HU-24 · HU-26 |
| S4-09 | ms04: venta Market y Limit validando la posición disponible | EP-06 | 3 | HU-25 · RF-06 · RF-22 · CU-10 |
| S4-10 | ms06: portafolio valorizado y saldo con movimientos desglosados | EP-07 | 3 | HU-34 · HU-35 · RF-28 · CU-16 |
| S4-11 | Frontend: fondos, ticket de orden con previsualización, portafolio y saldo | EP-06 | 3 | Escenarios 2 y 4 |
| S4-12 | Prueba de punta a punta de la saga y confirmación Market < 5 s | EP-06 | 1 | RNF-02 · DoD |
| S4-13 | Review con el cliente (3-nov), acta y retrospectiva del Sprint 4 | PL-01 | — | Entregable 3 |

**Servicios que nacen:** ms04, ms06; ms05 empieza a enviar órdenes. **Escenarios:** 2 (sin notificación) y 4.
**Es el sprint más riesgoso:** la saga (reserva → Alpaca → liquidación, ejecución parcial o compensación) debe funcionar de punta a punta.

### Sprint 5 · Inc. 3 "Operar informado y con trazabilidad" (3 – 9 nov)

**Objetivo:** Inc. 3: notificaciones, registro inmutable, historial, cancelación, SL/TP y encolado.

| # | Tarea | Épica | Pts | Referencias |
|---|---|---|---|---|
| S5-01 | ms01: preferencias de notificación por canal (SMS, correo, WhatsApp) y evento | EP-03 | 3 | HU-12 · RF-18 · RF-26 · CU-14 |
| S5-02 | ms08: notificar órdenes y movimientos de saldo por el canal preferido | EP-08 | 5 | HU-40 · RF-18 |
| S5-03 | ms09: registro inmutable de eventos de negocio en Elasticsearch (db06) | EP-10 | 5 | HU-48 · RF-19 |
| S5-04 | ms04: historial de órdenes con sus transiciones de estado (lectura en db02) | EP-06 | 4 | HU-27 · RF-44 · CU-16 |
| S5-05 | ms04 + ms05: cancelar una orden o su remanente y liberar la reserva | EP-06 | 5 | HU-29 · RF-07 · RF-41 · CU-03 · Escenario 10 |
| S5-06 | ms04 + ms05: Stop Loss y Take Profit como órdenes nativas de Alpaca | EP-06 | 4 | HU-30 · RF-23 · CU-11 |
| S5-07 | ms02: scheduler líder con lock en db05 que publica MercadoAbierto/MercadoCerrado | EP-04 | 2 | HU-31 |
| S5-08 | ms04: encolar órdenes fuera de horario con confirmación y liberarlas en la apertura | EP-06 | 3 | HU-31 · RF-13 · RF-25 · CU-13 |
| S5-09 | ms03: histórico y estadísticas del activo | EP-05 | 3 | HU-21 · RF-42 · CU-27 |
| S5-10 | Frontend: historial, cancelación, SL/TP, encolado, preferencias e histórico | EP-06 | 2 |  |
| S5-11 | Review con el cliente (10-nov), acta y retrospectiva del Sprint 5 | PL-01 | — | Entregable 3 |

**Servicios que nacen:** ms08 completo, ms09. **Escenarios:** 2 completo y 10.

### Sprint 6 · Inc. 4 "Premium, cumplimiento y gobierno" (10 – 16 nov)

**Objetivo:** Inc. 4: premium, horarios, auditoría y restricción, reportes, junta, logs; documentación de la entrega.

| # | Tarea | Épica | Pts | Referencias |
|---|---|---|---|---|
| S6-01 | ms11: suscripción premium con Stripe y webhook /webhooks/stripe | EP-09 | 5 | HU-44 · RF-16 · CU-07 · USD 12/mes o 120/año |
| S6-02 | ms07: watchlist para usuarios premium | EP-09 | 2 | HU-45 · RF-17 |
| S6-03 | ms07: alertas de precio con índice ZSET en db05 y aviso por ms08 | EP-09 | 5 | HU-46 · RF-27 · RF-37 · CU-15 · Escenarios 1 y 3 |
| S6-04 | ms02: administrar horarios, feriados y contingencias con aviso a suscritos | EP-04 | 3 | HU-17 · RF-14 · CU-05 · Escenario 7 |
| S6-05 | ms04: pasar órdenes pendientes a En Revisión y resolverlas | EP-04 | 3 | HU-18 · RF-34 |
| S6-06 | ms09: trazabilidad completa de una orden y filtros de auditoría | EP-10 | 4 | HU-49 · HU-50 · RF-44 · RF-58 · CU-23 · CU-35 |
| S6-07 | ms09: volumen anómalo y estado Operaciones Restringidas en ms01 | EP-10 | 5 | HU-51 · RF-20 · RF-48 · CU-06 · Escenario 8 |
| S6-08 | ms10: reporte del usuario exportable a CSV | EP-11 | 3 | HU-54 · RF-30 · CU-18 |
| S6-09 | ms10: dashboard ejecutivo de la junta | EP-11 | 3 | HU-55 · RF-21 · CU-09 · Escenario 9 |
| S6-10 | Logs técnicos: db15 → inf03 Alloy → db07 Loki → ms14 → db06, con alarmas | EP-01 | 5 | HU-05 · RF-52 · CU-29 |
| S6-11 | SAD v1.0: puntos de vista, diagramas y modelo relacional | PL-02 | — | Entregable 4 |
| S6-12 | Documento de requerimientos adicionales del cliente (2 o más) | PL-01 | — | Entregable 5 |
| S6-13 | Manual técnico v1 | PL-01 | — | Entregable 7 |
| S6-14 | Manual de usuario v1 | PL-01 | — | Entregable 8 |
| S6-15 | Video de máximo 10 minutos con todos los integrantes | PL-01 | — | Entregable 10 · grabar el fin de semana 14–15 nov |
| S6-16 | Review interna, acta y retrospectiva del Sprint 6 | PL-01 | — |  |

**Servicios que nacen:** ms07, ms10, ms11, ms14 y la pila de logs. **Escenarios:** 1, 3, 7, 8 y 9. Con esto quedan cubiertos los 9 escenarios no condicionales.
**Carga:** 38 puntos de desarrollo más la documentación de la entrega del 17-nov (S6-11 a S6-15, sin puntos). Si la velocidad del Sprint 3 sale por debajo de 36, se aplica la línea de corte de la §8.

## 7. Implementación

### Sprint 7 · Implementación (17 – 24 nov)

**Objetivo:** Entrega final 17-nov, despliegue final, pruebas de carga y fallos, correcciones, cierre y firmas 24-nov.

| # | Tarea | Épica | Pts | Referencias |
|---|---|---|---|---|
| S7-01 | Entrega final y demo al cliente (17-nov) con acta | PL-01 | — | Entregables 3 y 6 |
| S7-02 | Despliegue de la versión final: release etiquetado, respaldos y URL pública | EP-01 | 2 | Entregable 6 · no localhost |
| S7-03 | Pruebas de carga: 1 500 concurrentes ≤ 2 s y 5 000 registrados | EP-01 | 3 | RNF-01 · RNF-03 |
| S7-04 | Pruebas de tolerancia a fallos: caída de RabbitMQ y de Alpaca | EP-01 | 3 | RNF-12 · sin pérdida de órdenes ni fondos inconsistentes |
| S7-05 | Corregir observaciones del cliente y defectos abiertos | PL-01 | 5 |  |
| S7-06 | Verificar criterios de aceptación, cobertura y SonarQube de todo lo entregado | PL-01 | 2 | DoD |
| S7-07 | Extensión: recuperación de contraseña y cierre de sesión | EP-02 | 3 | Antes HU-11 · RF-38 · solo si sobra capacidad |
| S7-08 | Extensión condicional: núcleo del escenario 6 (elegir comisionista, aislamiento y firma) | EP-12 | — | Estimado en 16 pts · solo si el cliente lo aprueba y sobra capacidad |
| S7-09 | Documentación final: SAD con escenarios medidos, manuales corregidos y reporte de Jira | PL-01 | 2 | Entregables 4, 7, 8 y 9 |
| S7-10 | Cierre con el cliente, retrospectiva final y firmas de aceptación (24-nov) | PL-01 | — |  |

## 8. Capacidad y línea de corte

| Sprint | Puntos | Tareas |
|---|---|---|
| Sprint 1 · Planeación I | 28 | 12 |
| Sprint 2 · Planeación II | 40 | 17 |
| Sprint 3 · Ver el mercado | 38 | 14 |
| Sprint 4 · Comprar y vender | 37 | 13 |
| Sprint 5 · Operar informado | 36 | 11 |
| Sprint 6 · Premium y cumplim. | 38 | 16 |
| Sprint 7 · Implementación | 20 | 10 |
| **Desarrollo (3 – 6)** | **149** | 54 |

Si la velocidad real queda por debajo de lo planeado, se simplifica en este orden sin perder escenarios:

1. S3-12: el dashboard por intereses se reduce a una lista filtrada.
2. S5-09: histórico solo con gráfico de cierre, sin velas.
3. S6-07: la restricción automática se demuestra con un umbral fijo.
4. S4-02: solo depósito en el Sprint 4; el retiro pasa al Sprint 7.
5. S6-08 / S6-09: reporte solo en CSV y dashboard de la junta con tres métricas.

Las extensiones del Sprint 7 (S7-07, S7-08) solo se toman si sobra capacidad y, en el caso del escenario 6, si el cliente lo aprueba.

## 9. Entregables del curso por sprint

| Entregable | S1 | S2 | S3 | S4 | S5 | S6 | S7 |
|---|---|---|---|---|---|---|---|
| 1. Acta de constitución | borrador | **firmada** | | | | | |
| 2. Actas con el equipo | ● | ● | ● | ● | ● | ● | ● |
| 3. Actas con el cliente | | ● 13-oct | ● 20-oct | ● 27-oct | ● 3-nov | ● 10-nov | ● 17 y 24-nov |
| 4. SAD | | v0.1 | | | | **v1.0** | final + firmas |
| 5. Requerimientos adicionales (2+) | | | | | | **●** | |
| 6. Proyecto funcional público | | VPS + CI | Inc. 1 | Inc. 2 | Inc. 3 | Inc. 4 | **despliegue final** |
| 7. Manual técnico | | | → | → | → | **v1** | final |
| 8. Manual de usuario | ✅ v0 | | → | → | → | **v1** | final |
| 9. Reporte de Jira | | ● | ● | ● | ● | ● | **final** |
| 10. Video (≤ 10 min, todos) | | | | | | **grabado** | ajustes |

## 10. Dependencias externas y pendientes

- **Alpaca Broker API (sandbox):** bloquea S3-06 y toda la ruta de órdenes. Plan B: Trading API detrás del mismo adaptador de ms05 (no cumple el DoD §3.1).
- **SendGrid y Twilio:** el MFA está en el Sprint 3, así que el envío de correo debe funcionar antes del 20-oct.
- **Stripe:** claves de prueba y webhook público antes del Sprint 6.
- **Pendiente con el cliente:** el acta §4.2 incluye la intermediación de comisionistas, pero el cronograma del acta §5.2 no la programa. Queda como extensión condicional (S7-08). También siguen abiertas las bolsas fuera de EE. UU. (LSE, TSE, ASX) y el disparo interno de órdenes condicionales.

## 11. Cambios frente a la versión 2 (12-oct)

| Cambio | Motivo |
|---|---|
| Sprints renumerados 1 – 7; las dos semanas de planeación son los Sprints 1 y 2 en Jira | Pedido del equipo; coincide con las semanas S1 – S7 del acta |
| El "Sprint 0 · Infraestructura" desaparece; VPS y CI quedan como tareas del Sprint 2 | Eran trabajo de la semana de Planeación II |
| Las 70 historias (AUD-1 – AUD-82) se reemplazan por tareas puntuales por sprint | Pedido del equipo; las referencias HU/RF/CU quedan en cada tarea |
| Historias Should, Could y en negociación sin sprint se retiran de Jira | Pedido del equipo; siguen documentadas en [backlog.md](../requerimientos/backlog.md) |
| Se agrega el Sprint 7 · Implementación con sus tareas | Acta §5.2 (semana 17 – 24 nov) |
| Ceremonias según el acta: refinamiento miércoles, revisión y retro sábado | Acta §2.3.1 |
| Documentación de la entrega (SAD v1.0, manuales, video, requerimientos adicionales) como tareas del Sprint 6 | Deben estar listos el martes 17-nov |
