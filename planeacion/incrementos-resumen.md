# Incrementos por semana (resumen de cronograma.md)

> Archivo temporal. La fuente es [cronograma.md](cronograma.md) (versión 2, 12-oct).

| Sem. | Fechas | Incremento proyectado | Qué se puede demostrar al cerrar | Servicios nuevos | Pts |
|---|---|---|---|---|---|
| **S1** | 6 – 12 oct | Planeación I (sin incremento de software) | Catálogo de arquitectura, especificación de requerimientos (59 RF, 36 CU), DoD, manual v0 y backlog re-trazado | — | — |
| **S2** | 13 – 19 oct | Sprint 0: infraestructura y CI de calidad | Alcance priorizado con el cliente, acta firmada, backlog en Jira, mockup, SAD v0.1 y VPS pública con Compose + TLS + CI con cobertura y SonarQube (HU-01, HU-02) | inf04 (VPS + Compose) | 10 |
| **S3** | 20 – 26 oct | **Inc. 1 — Ver el mercado con acceso seguro** | Registro, cuenta automática en Alpaca, inicio de sesión **con MFA**, usuarios internos y roles, y un dashboard con mercados y cotizaciones reales. Gateway con JWT y RabbitMQ + outbox | ms01, ms02, ms03, ms05 (cuentas), ms08 (envío del código) | 38 |
| **S4** | 27 oct – 2 nov | **Inc. 2 — Comprar y vender** | Depósito y retiro, compra y venta **Market y Limit** con previsualización de comisión, ejecución parcial, portafolio y saldo (CU-02, CU-10, CU-16, CU-22; E2 parcial, E4) | ms04, ms06; ms05 envía órdenes | 37 |
| **S5** | 3 – 9 nov | **Inc. 3 — Operar informado y con trazabilidad** | Notificaciones, registro inmutable, historial de órdenes, cancelación y remanente, Stop Loss / Take Profit, encolado con procesamiento en la apertura, histórico de precios (E2 completo, E5, E10) | ms08, ms09 | 36 |
| **S6** | 10 – 16 nov | **Inc. 4 — Premium, cumplimiento y gobierno** | Stripe, watchlist y alertas, horarios y órdenes *En Revisión*, auditoría y trazabilidad, restricción automática, reporte del usuario, dashboard de la junta, logs con alarmas (E1, E3, E7, E8, E9) | ms07, ms10, ms11, ms14 | 46 → 38 con línea de corte |
| **S7** | 17 – 24 nov | Estabilización | Entrega final (17-nov), correcciones, pruebas de carga y de tolerancia a fallos, extensiones Should si sobra capacidad, cierre y firmas (24-nov) | — | extensiones |

**Incremento acumulado:** S3 ver con acceso seguro → S4 operar → S5 operar informado y con trazabilidad → S6 producto completo (los 9 escenarios no condicionales) → S7 producto estable y aceptado.

**Fuera de los sprints hasta que el cliente decida:** escenario 6 (34 pts; núcleo 16), bolsas fuera de EE. UU. y divisas (8), disparo interno de órdenes (5).
