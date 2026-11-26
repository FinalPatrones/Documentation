# Acciones UD — Priorización del alcance

> **Para la reunión con el cliente del martes 13-oct.** Fuentes: *Especificación de Requerimientos del Sistema* (59 RF, 36 CU), [backlog](../requerimientos/backlog.md) (70 historias estimadas) y [cronograma](cronograma.md).

## 1. Por qué necesitamos priorizar

La especificación pone **todo** en alcance. Estimado historia por historia, con el costo del DoD (revisión, pruebas con cobertura ≥ 80 %, análisis estático y despliegue automático), el trabajo supera lo que el equipo puede construir en 4 sprints antes del 17-nov.

| | Puntos de historia |
|---|---|
| Alcance completo de la especificación | **277** |
| Capacidad del equipo en 4 sprints (30 – 36 por sprint) | **120 – 144** |
| Propuesta de **Must** (lo indispensable para cubrir los escenarios del enunciado) | 157 (149 simplificando algunas historias) |

Aun el Must supera la capacidad (entre 5 y 37 pts según la velocidad real). Por eso pedimos al cliente decidir los puntos de la §2 y validar la línea de la §3.

## 2. Decisiones que necesitamos del cliente

| # | Decisión | Opciones | Recomendación del equipo |
|---|---|---|---|
| D1 | **Bolsas** (RF-14, RF-50) | (a) Solo NYSE y NASDAQ · (b) LSE, TSE y ASX visibles solo con su horario, sin operar · (c) Operar en las cinco | **(a) o (b).** El broker en sandbox (Alpaca) solo opera EE. UU.; operar fuera exige otro broker con OAuth y otro proveedor de datos (+8 pts y un riesgo alto de integración) |
| D2 | **Divisas** (RF-46) | (a) Solo activos en USD · (b) Conversión GBP, JPY y AUD | **(a)**, consecuencia de D1. La propia especificación deja la decisión abierta |
| D3 | **Escenario 6 — comisionistas** (34 pts en total) | (A) Fuera de la entrega del 17-nov; el modelo queda preparado (estado *Firmada por Comisionista* y división 60/40 ya calculada) · (B) Núcleo de 16 pts: elegir comisionista, aislamiento de portafolios, revisión y firma de órdenes · (C) Completo, con propuestas, mandato, desvinculación, perfil de inversión y liquidación | **(A)**, con (B) como extensión de la semana de estabilización si el tiempo lo permite. (B) dentro de los sprints solo cabe sacando otra cosa del mismo tamaño (por ejemplo, premium completo, con lo que se pierden los escenarios 1 y 3). (C) no es viable |
| D4 | **Disparo de órdenes condicionales** (CU-12) | (a) Limit, Stop Loss y Take Profit se envían como órdenes nativas al broker, que las dispara · (b) La plataforma vigila precios y revalida al usuario antes de disparar | **(a).** Es más confiable y más barato. Con (a), un usuario restringido después de colocar la orden no se revalida en el instante del disparo; las órdenes se cancelan al restringirlo |
| D5 | **Disponibilidad** (RNF-06) | (a) 99,9 % en horario de mercado · (b) 99,5 % en horario de mercado | **(b).** El despliegue es una sola VPS con un nodo de mensajería (decisión de costo del proyecto); 99,9 % exige redundancia que no está en el alcance |
| D6 | **Fondos** (RF-35) | Depósitos y retiros simulados en el sandbox del broker | Confirmar que basta con dinero simulado |
| D7 | **Ejemplo de compra del enunciado** | 2 × $175,60 = $351,20 no incluye la comisión del 2 %; con comisión son $358,22 | Confirmar que siempre se cobra la comisión |
| D8 | **Retención del histórico** (RNF-07) | Plazo legal de conservación | Definir el plazo (para el proyecto basta con documentarlo) |
| D9 | **Línea Must / Should / Could** | Ver §3 | Validar o mover historias; lo que suba debe compensarse con algo que baje |

## 3. Propuesta de prioridad por funcionalidad

| Funcionalidad | RF principales | Prioridad | Pts | Sprint |
|---|---|---|---|---|
| Infraestructura pública, CI de calidad, mensajería | RT-01 | Must | 18 | S2 – Inc 1 |
| Registro, cuenta en el broker, login con MFA, roles | RF-01 – 03, RF-40 | Must | 21 | Inc 1 |
| Mercados, cotizaciones, dashboard por intereses, histórico | RF-04, RF-42, RF-50 | Must | 12 | Inc 1, 3 |
| Compra y venta Market y Limit, comisión previa, ejecución parcial | RF-05 – 08, RF-15, RF-22, RF-41, RF-49 | Must | 24 | Inc 2 |
| Depósito y retiro, portafolio, saldo y movimientos | RF-28, RF-35 | Must | 13 | Inc 2 |
| Cancelación, Stop Loss / Take Profit, encolado fuera de horario, historial | RF-07, RF-13, RF-23 – 25, RF-44 | Must | 20 | Inc 3 |
| Notificaciones y preferencias de notificación | RF-18, RF-26 | Must | 8 | Inc 3 |
| Registro inmutable, trazabilidad y filtros de auditoría | RF-19, RF-44, RF-58 | Must | 11 | Inc 3, 4 |
| Volumen anómalo, restricción y bloqueo automático | RF-20, RF-48 | Must | 5 | Inc 4 |
| Horarios administrables y órdenes *En Revisión* | RF-14, RF-34 | Must | 8 | Inc 4 |
| Premium: Stripe, watchlist y alertas de precio | RF-16, RF-17, RF-27, RF-37 | Must | 12 | Inc 4 |
| Reporte del usuario y dashboard de la junta | RF-21, RF-30 | Must | 10 | Inc 4 |
| Logs técnicos centralizados con alarmas | RF-52 | Must | 5 | Inc 4 |
| Recuperación de contraseña y cierre de sesión | RF-38 | Should | 3 | S7 si hay tiempo |
| Levantar restricción, reporte de auditoría | RF-33, RF-58 | Should | 8 | S7 si hay tiempo |
| Límite diario y autorización doble, preferencias de operación | RF-26, RF-43 | Should | 7 | — |
| Edición de datos personales, gestión de la suscripción | RF-36, RF-57 | Should | 6 | — |
| Parametrizar comisiones, G/P por periodo | RF-29, RF-30 | Should | 6 | — |
| Precios en tiempo real (WebSocket), aviso de apertura y cierre, fluctuaciones | RF-04, RF-45, RF-55 | Should | 10 | — |
| Panel de alarmas técnicas | RF-52 | Should | 3 | — |
| Resumen diario, panel de notificaciones, reporte mensual, conciliación, spoofing / wash trading, visualización del portafolio | RF-26, RF-30, RF-47, RF-51, RF-56, RF-59 | Could | 17 | — |
| Comisionistas (escenario 6) | RF-09 – 12, RF-31, RF-32, RF-39, RF-53, RF-54 | Según D3 | 16 – 37 | — |
| Bolsas fuera de EE. UU. y divisas | RF-14, RF-46, RF-50 | Según D1 – D2 | 8 | — |
| Disparo interno de órdenes condicionales | RF-24 | Según D4 | 5 | — |

**Escenarios del enunciado que cubre el Must:** 1 (dashboard y alertas), 2 (compra), 3 (alertas), 4 (venta), 5 (MFA), 7 (horarios), 8 (auditoría y restricción), 9 (junta) y 10 (cancelación). El escenario 6 depende de D3.

## 4. Qué pasa después de la reunión

1. El equipo ajusta el backlog y el cronograma con las decisiones, y las deja en el acta de constitución (S2).
2. Al cerrar el Sprint 1 (26-oct) se mide la velocidad real. Si es menor a 30 puntos, se aplica la línea de corte del cronograma (§4) y se informa al cliente en la review del 27-oct.
3. Lo que el cliente suba de prioridad entra a cambio de algo de igual tamaño; el total por sprint no crece.
