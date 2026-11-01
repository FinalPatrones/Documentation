# Universidad Distrital Francisco José de Caldas

**Facultad de Ingeniería — Proyecto Curricular de Ingeniería de Sistemas**

# Especificación de Requerimientos del Sistema

## Plataforma de Day Trading: Acciones UD

**Integrantes:**

1. Laura Sofía Culma Ospina — Cód. 20231020163
2. Daniel Mateo Molina Ballesteros — Cód. 20221020102
3. Alejandro Nuñez Barrera — Cód. 20231020139
4. Carlos Alberto Barriga Gamez — Cód. 20222020179

**Asignatura:** Diseño de Software
**Docente:** Helio Henry Ramírez Arevalo

Bogotá D.C., Colombia — 2026

---

## Índice

1. Introducción y Alcance
   - 1.1. Descripción General del Proyecto
   - 1.2. Objetivos del Sistema
   - 1.3. Alcance del Sistema
   - 1.4. Decisiones de Alcance Vigentes
2. Actores del Sistema
3. Requerimientos Funcionales
4. Requerimientos No Funcionales
5. Restricciones de Tecnología y Negocio
6. Modelo de Estados de la Orden
7. Casos de Uso del Sistema
   - 7.1. CU-01: Autenticación de usuario con MFA
   - 7.2. CU-02: Colocación de orden de compra
   - 7.3. CU-03: Cancelación de orden
   - 7.4. CU-04: Propuesta y firma de órdenes por comisionista
   - 7.5. CU-05: Modificación de ventanas operativas de mercado y resolución de órdenes en revisión
   - 7.6. CU-06: Auditoría de operaciones anómalas y restricción de cuenta
   - 7.7. CU-07: Suscripción a membresía Premium y su gestión
   - 7.8. CU-08: Registro de usuario y apertura de cuenta en custodio
   - 7.9. CU-09: Consulta del dashboard ejecutivo
   - 7.10. CU-10: Colocación de orden de venta
   - 7.11. CU-11: Configuración de orden Stop Loss / Take Profit
   - 7.12. CU-12: Disparo y ejecución automática de órdenes
   - 7.13. CU-13: Apertura y cierre de mercado y procesamiento de órdenes encoladas
   - 7.14. CU-14: Gestión de perfil y preferencias
   - 7.15. CU-15: Alertas de precio y gestión de Watchlist
   - 7.16. CU-16: Consulta de portafolio y transacciones
   - 7.17. CU-17: Configuración de parámetros de comisión
   - 7.18. CU-18: Generación de reportes por perfil
   - 7.19. CU-19: Revisión y firma de orden enviada por cliente
   - 7.20. CU-20: Operación por mandato del cliente
   - 7.21. CU-21: Levantamiento de restricción de usuario
   - 7.22. CU-22: Depósito y retiro de fondos
   - 7.23. CU-23: Consulta de trazabilidad de una orden
   - 7.24. Casos de uso de apoyo (resumidos)
   - 7.25. CU-29: Monitoreo técnico y atención de alarmas
   - 7.26. CU-30: Definición del perfil de inversión
   - 7.27. CU-31: Liquidación de comisiones del comisionista
   - 7.28. CU-32: Alertas de fluctuaciones significativas
   - 7.29. CU-33: Envío del resumen diario de operaciones
   - 7.30. CU-34: Edición de datos personales e intereses
   - 7.31. CU-35: Búsqueda y reporte de auditoría
   - 7.32. CU-36: Consulta del panel de notificaciones
8. Diagramas de Casos de Uso del Sistema
   - 8.1. Casos de Uso Transversales (Todos los Roles)
   - 8.2. Casos de Uso: Inversionista / Trader
   - 8.3. Casos de Uso: Comisionista
   - 8.4. Casos de Uso: Administrador
   - 8.5. Casos de Uso: Consulta y Seguimiento
   - 8.6. Casos de Uso: Oficial de Cumplimiento / Auditor
   - 8.7. Casos de Uso: Junta Directiva
   - 8.8. Casos de Uso: Planificador del Sistema (Scheduler)
9. Matriz de Trazabilidad
10. Historias de Usuario
    - 10.1. Cuenta y acceso
    - 10.2. Mercado e información
    - 10.3. Operación bursátil
    - 10.4. Comisionistas
    - 10.5. Cumplimiento y auditoría
    - 10.6. Administración y gestión del negocio

---

# 1. Introducción y Alcance

## 1.1. Descripción General del Proyecto

**Acciones UD** es una plataforma web responsiva de Day Trading, creada por administradores, economistas e ingenieros de sistemas. Está pensada para inversionistas principiantes y experimentados que quieren comprar y vender acciones el mismo día en los mercados NYSE y NASDAQ de Estados Unidos.

La custodia de los fondos y la ejecución de las órdenes las maneja un aliado regulado (**Alpaca Broker API**), que mantiene los fondos separados de la plataforma; Alpaca es además el único proveedor de datos de mercado (**Alpaca Market Data API**). Además, la plataforma incluye al **Comisionista** certificado, un intermediario autorizado que asesora a los usuarios, revisa y firma sus órdenes y, cuando el cliente lo autoriza, gestiona órdenes a su nombre.

## 1.2. Objetivos del Sistema

**Objetivo general.** Ofrecer una plataforma de Day Trading con consulta de mercado en tiempo real, gestión de portafolios, ejecución de órdenes (directa y asistida) y trazabilidad completa de operaciones y fondos.

**Objetivos específicos.**

1. Integrar Alpaca (Broker API para la custodia y la ejecución, y Market Data API para las cotizaciones) como único proveedor de ejecución y datos de mercado, con baja latencia.
2. Ofrecer autenticación multifactor (MFA) y control de acceso por roles: Inversionista, Comisionista, Administrador, Oficial de Cumplimiento y Junta Directiva.
3. Calcular y dividir de forma parametrizable las comisiones de cada transacción, informándolas al usuario antes de confirmar.
4. Registrar eventos en sistemas centralizados de logs (ElasticSearch, Splunk) para auditoría, no repudio y cumplimiento normativo.
5. Cobrar suscripciones Premium mediante Stripe y habilitar sus funciones.
6. Gestionar los horarios, feriados y restricciones de los mercados NYSE y NASDAQ, incluyendo el encolamiento de órdenes fuera de horario.

## 1.3. Alcance del Sistema

- Registro, autenticación con MFA obligatorio y recuperación de acceso.
- Gestión de perfiles (notificaciones, visualización del portafolio, configuración de operaciones) y suscripciones Premium (alertas de precio y Watchlist).
- Operación bursátil de compra y venta con órdenes Market y Limit, y órdenes condicionales Stop Loss y Take Profit sobre posiciones existentes, exclusivamente en los mercados NYSE y NASDAQ y en dólares (USD).
- Encolamiento de órdenes emitidas fuera del horario de mercado y su procesamiento en la apertura.
- Intermediación de Comisionistas: propuestas, revisión y firma de órdenes, y operación por mandato del cliente.
- Depósito y retiro de fondos en la cuenta de custodio.
- Auditoría, trazabilidad completa de órdenes, detección de patrones anómalos y restricción de cuentas bajo investigación.
- Reportes por perfil y dashboards para accionistas y directivos.
- Administración de mercados, comisiones, usuarios internos y roles.
- Monitoreo técnico con logs centralizados y alarmas.
- Perfil de inversión del cliente y liquidación de comisiones del comisionista.
- Resumen diario, alertas de fluctuaciones y panel de notificaciones.
- Capacidad para atender hasta 100 usuarios (registrados y concurrentes), con una arquitectura que permite escalar después sin reescribir el núcleo.

**Fuera de alcance (propuesto):** venta en corto, apalancamiento, instrumentos distintos de acciones, reembolsos de suscripciones, las bolsas LSE, TSE y ASX, la operación en divisas distintas del USD (y su conversión), y el uso de proveedores de datos o de ejecución distintos de Alpaca (Bloomberg, Polygon.io, Alpha Vantage).

## 1.4. Decisiones de Alcance Vigentes

Esta versión del documento incorpora las siguientes decisiones de alcance, que reducen y simplifican la versión anterior:

- **Capacidad de 100 usuarios.** El prototipo se dimensiona para hasta 100 usuarios, tanto registrados como concurrentes (antes: 5 000 registrados y 1 500 concurrentes). La arquitectura sigue siendo modular y escalable, pero no se prueba a mayor escala.
- **Alpaca como único proveedor.** Alpaca provee la custodia, la ejecución de órdenes y los datos de mercado. Se retiran Bloomberg, Polygon.io y Alpha Vantage, y con ellos el proveedor alterno de datos.
- **Dos bolsas de Estados Unidos.** Solo se opera en NYSE y NASDAQ, que comparten el mismo horario y la misma zona horaria (hora del Este de EE. UU.). Se retiran LSE, TSE y ASX.
- **Moneda única.** Todas las operaciones, saldos y comisiones son en USD; se retira la conversión de divisas.

---

# 2. Actores del Sistema

**Tabla 1: Actores y sistemas externos.**

| Actor | Descripción y rol en el sistema |
|---|---|
| Inversionista / Trader | Usuario final (principiante o experimentado). Compra y vende acciones, consulta su portafolio, deposita y retira fondos, configura su perfil, puede contratar un comisionista o suscribirse a Premium. |
| Comisionista | Especialista financiero certificado. Asesora a sus clientes asignados, propone inversiones, revisa y firma las órdenes de sus clientes antes de enviarlas al mercado y, bajo mandato, opera a su nombre. Solo accede a los portafolios y órdenes de sus clientes. |
| Administrador | Usuario interno que configura la plataforma: horarios y calendarios de mercado, porcentajes de comisión y su reparto, usuarios internos y roles. |
| Oficial de Cumplimiento / Legal (auditor) | Responsable de auditoría, control de riesgos y prevención de fraude. Revisa transacciones atípicas, consulta la trazabilidad de órdenes, genera reportes regulatorios, restringe cuentas y levanta las restricciones. |
| Miembro de Junta Directiva | Accionista o directivo que consulta indicadores de usuarios, transacciones e ingresos por comisiones. |
| Planificador del sistema (Scheduler) | Actor interno que dispara procesos temporales: apertura y cierre de mercados, procesamiento de órdenes encoladas, reportes automáticos, conciliación de saldos y expiración de órdenes. |
| Broker aliado (Alpaca Broker API) | Sistema externo que custodia los fondos, crea las cuentas, ejecuta las órdenes en NYSE y NASDAQ y procesa depósitos y retiros. |
| Proveedor de mercado (Alpaca Market Data API) | Sistema externo de Alpaca, único proveedor de datos de mercado, que entrega cotizaciones, velas (candlesticks), Bid/Ask e históricos de los activos de NYSE y NASDAQ. |
| Pasarela de pagos (Stripe) | Sistema externo que cobra las suscripciones Premium (mensual o anual) y notifica los resultados mediante webhooks. |
| Proveedor de mensajería | Sistemas externos (por ejemplo Twilio y SendGrid) que entregan las notificaciones por SMS o correo electrónico. |
| Servicio de logs centralizado | Sistema externo (ElasticSearch, Splunk) que recibe eventos, telemetría y auditoría. |

---

# 3. Requerimientos Funcionales

**Tabla 2: Requerimientos funcionales.**

| ID | Nombre | Descripción verificable |
|---|---|---|
| RF-01 | Registro de usuarios y onboarding | Permite registrar inversionistas con datos personales y de identificación (los exigidos por el broker), sector de interés, perfil bursátil inicial (principiante o experimentado), nivel de riesgo y objetivos financieros (RF-53), preferencias de notificación y aceptación de términos. |
| RF-02 | Apertura de cuenta en custodio | Al registrar un usuario, crea su cuenta en Alpaca Broker API para la custodia de fondos y guarda el identificador externo de la cuenta. |
| RF-03 | Autenticación multifactor (MFA) | Exige a todos los roles un código OTP de un solo uso y vigencia limitada, enviado por correo o SMS, para iniciar sesión. |
| RF-04 | Visualización de cotizaciones | Muestra en el dashboard inicial, según los sectores de interés registrados por el usuario, cotizaciones en tiempo real (Bid, Ask, Spread, último precio, volumen, capitalización de mercado) de los activos autorizados de NYSE y NASDAQ, obtenidas de Alpaca Market Data, e indica si su mercado está abierto o cerrado. |
| RF-05 | Creación de orden de compra | Registra órdenes de compra Market y Limit; valida que el saldo disponible cubra el total más la comisión, reserva los fondos y envía la orden al mercado o la encola si este está cerrado. |
| RF-06 | Creación de orden de venta | Registra órdenes de venta Market y Limit; valida que el usuario tenga al menos una (1) acción de la posición elegida y que la cantidad no supere las acciones disponibles. |
| RF-07 | Cancelación de órdenes | Permite cancelar órdenes en estado “Pendiente” (incluidas las encoladas) o el remanente de órdenes “En Ejecución”, y libera los fondos o acciones reservados. |
| RF-08 | Cálculo de comisiones | Calcula la comisión sobre el valor total de la transacción, redondeada a dos decimales (2 % por defecto, parametrizable); se suma en la compra y se resta en la venta, y se informa al usuario antes de confirmar. |
| RF-09 | División de comisiones con comisionista | Si la orden la gestiona un comisionista, divide la comisión (por defecto 60 % Acciones UD, 40 % comisionista, parametrizable) y muestra el desglose de forma transparente. |
| RF-10 | Asociación de comisionista | Permite al inversionista elegir y vincular un comisionista certificado al registrarse o desde su perfil. |
| RF-11 | Propuesta y firma de órdenes delegadas | Permite al comisionista armar propuestas a nombre de su cliente y enviarlas al mercado tras la aprobación del cliente y la firma del comisionista. |
| RF-12 | Aislamiento de portafolios | Limita al comisionista a ver solo las órdenes y portafolios de los inversionistas que lo contrataron. |
| RF-13 | Encolamiento fuera de horario | Si la orden se emite con el mercado cerrado, pide confirmación expresa para encolarla hasta la siguiente apertura y registra la confirmación para su trazabilidad. |
| RF-14 | Gestión de horarios de mercado | Permite al Administrador ajustar apertura, cierre, feriados y contingencias de NYSE y NASDAQ, considerando su zona horaria (hora del Este de EE. UU.). |
| RF-15 | Actualización de posiciones y portafolio | Al confirmarse la ejecución (total o parcial) de una orden, actualiza de inmediato las acciones, el precio promedio de compra y los fondos disponibles. |
| RF-16 | Suscripción Premium | Procesa pagos con Stripe (USD $12/mes o USD $120/año), puede contratarse al registrarse o desde la gestión de perfil, y habilita Watchlist y alertas personalizadas. |
| RF-17 | Listas de seguimiento (Watchlist) | Permite a usuarios Premium agregar y quitar activos de su lista de seguimiento. |
| RF-18 | Notificaciones | Toda operación genera una notificación por los canales elegidos por el usuario (email o SMS) sobre apertura y cierre de mercados, estado de órdenes, cambios de saldo y umbrales de precio. |
| RF-19 | Auditoría y registro inmutable | Envía la traza completa de cada transacción y cambio de estado a Splunk o ElasticSearch, con encadenamiento que permita detectar alteraciones. |
| RF-20 | Detección de inconsistencias y restricción | Detecta volúmenes anómalos de operación según un umbral parametrizable, asigna automáticamente al usuario el estado “Operaciones Restringidas” hasta que concluya la investigación y alerta al Oficial de Cumplimiento; el oficial también puede restringir manualmente. |
| RF-21 | Dashboard ejecutivo | Consolida usuarios activos y registrados, volumen transaccional, comisiones por fuente y mercado, crecimiento de usuarios por interés y segmentación por tipo de inversionista para la Junta Directiva. |
| RF-22 | Reserva de activos y control de posición | Al crear una orden de venta reserva las acciones involucradas; permite vender todas las acciones disponibles e impide la venta en corto. |
| RF-23 | Órdenes Stop Loss y Take Profit | Permite crear sobre una posición existente órdenes de venta condicionales que se activan cuando el precio cae hasta (Stop Loss) o sube hasta (Take Profit) el nivel definido. |
| RF-24 | Ejecución automática de órdenes condicionales | Cuando el precio alcanza la condición de una orden Limit, Stop Loss o Take Profit y el mercado está abierto, la orden se envía y ejecuta automáticamente sin intervención del usuario. |
| RF-25 | Procesamiento de órdenes encoladas | Al abrir el mercado, revalida y envía las órdenes encoladas en orden de llegada, y expira las que superen su vigencia. |
| RF-26 | Gestión de perfil y preferencias | Permite configurar notificaciones, visualización del portafolio (tipo, orden, ocultar activos de menor peso), configuración de operaciones (tipo de orden por defecto, límite de operaciones diarias, autorización doble para órdenes grandes) y reportes automáticos. |
| RF-27 | Alertas de precio | Permite a usuarios Premium definir alertas por encima o por debajo de un umbral y recibir la notificación cuando se cumpla. |
| RF-28 | Consulta de portafolio, saldo e historial | Muestra posiciones (cantidad, precio de compra, valor actual, ganancia o pérdida), saldo disponible y reservado, y el historial de transacciones con desglose de comisiones. |
| RF-29 | Parametrización de comisiones | Permite al Administrador modificar el porcentaje de comisión (por mercado, si aplica) y la división plataforma/comisionista con fecha de vigencia, sin afectar órdenes ya confirmadas. |
| RF-30 | Reportes por perfil | Genera, por demanda o automáticamente, reportes de ganancias y pérdidas por periodo, resumen de activos, portafolio por cliente y por comisionista, comisiones pagadas, transacciones del periodo y órdenes. |
| RF-31 | Revisión de órdenes por comisionista | Cuando el usuario tiene comisionista, este analiza la orden antes de su envío y la aprueba y firma, o la rechaza con justificación. |
| RF-32 | Operación por mandato | Permite al comisionista vigilar el mercado y generar órdenes a nombre del cliente que lo autorizó, dentro de los límites del mandato, con notificación inmediata al cliente. |
| RF-33 | Levantamiento de restricción | Permite al Oficial de Cumplimiento levantar la condición “Operaciones Restringidas” con justificación y decidir el destino de las órdenes detenidas. |
| RF-34 | Resolución de órdenes “En Revisión” | Tras un cambio de horario del mercado, reevalúa las órdenes afectadas: las reanuda, las re-encola con confirmación del usuario, las cancela o las expira. |
| RF-35 | Depósito y retiro de fondos | Permite al inversionista depositar y retirar fondos de su cuenta de custodio y refleja los movimientos en su saldo y en el libro de movimientos. |
| RF-36 | Gestión de la suscripción | Permite cambiar de plan, cancelar la suscripción y degradar la cuenta a estándar ante fallo definitivo de pago o vencimiento. |
| RF-37 | Alertas sobre la Watchlist | Permite configurar alertas para movimientos específicos de los activos observados. |
| RF-38 | Recuperación de acceso y cierre de sesión | Permite restablecer la contraseña mediante enlace de un solo uso y cerrar sesión, invalidando los tokens activos. |
| RF-39 | Cambio o desvinculación de comisionista | Permite al inversionista desvincular o cambiar su comisionista, definiendo el destino de las órdenes pendientes. |
| RF-40 | Administración de usuarios internos y roles | Permite al Administrador dar de alta, asignar rol, activar y desactivar comisionistas, oficiales, directivos y administradores. |
| RF-41 | Ejecución y cancelación parcial | Maneja órdenes ejecutadas parcialmente: liquida y registra lo ejecutado, y permite cancelar el remanente. |
| RF-42 | Histórico y estadísticas del activo | Muestra el comportamiento histórico del activo (velas, máximos, mínimos, volumen) en periodos seleccionables. |
| RF-43 | Autorización doble para órdenes grandes | Exige una confirmación adicional (OTP) cuando el total de la orden supera el umbral que el usuario definió en su perfil. |
| RF-44 | Consulta de trazabilidad de orden | Muestra quién creó, validó y firmó la orden, cuándo se envió al mercado, cada cambio de estado, las ejecuciones y las condiciones de mercado, y permite exportar la evidencia. |
| RF-45 | Notificación de apertura y cierre de mercados | Notifica a los usuarios suscritos o con operaciones hacia un mercado su apertura y cierre, según el calendario vigente. |
| RF-46 | Moneda única de operación (USD) | Define el dólar estadounidense (USD) como la única moneda de operación, de saldos y de comisiones. Como NYSE y NASDAQ cotizan en USD, el sistema no realiza conversión de divisas. |
| RF-47 | Conciliación de saldos y posiciones | Compara periódicamente el saldo y las posiciones locales con los del broker y registra y alerta las discrepancias. |
| RF-48 | Bloqueo por restricción de cuenta | Rechaza toda orden nueva de un usuario en “Operaciones Restringidas” y detiene sus órdenes pendientes. |
| RF-49 | Prevención de órdenes duplicadas | Cada orden lleva una clave de idempotencia para evitar duplicados ante reintentos o webhooks repetidos. |
| RF-50 | Catálogo de activos y horarios por mercado | Mantiene el catálogo de activos habilitados por mercado (código, nombre, sector, precio, volumen y capitalización de mercado) y el horario de las dos bolsas soportadas: NYSE y NASDAQ, ambas de 9:30 a 16:00 (hora del Este de EE. UU.). Las acciones disponibles pueden variar según el análisis del equipo y según lo que ofrezca Alpaca. |
| RF-51 | Detección de patrones de manipulación | Detecta patrones de manipulación del mercado, como spoofing (muchas órdenes colocadas y canceladas en poco tiempo) y wash trading (compras y ventas del mismo activo por el mismo usuario en un periodo corto), y alerta al Oficial de Cumplimiento. |
| RF-52 | Monitoreo técnico y alarmas | Envía los logs técnicos (accesos, errores y rendimiento) al servicio de logs centralizado y dispara alarmas al administrador ante accesos no autorizados, errores críticos o tiempos de respuesta fuera de lo permitido. |
| RF-53 | Perfil de inversión | Permite registrar y actualizar el nivel de riesgo y los objetivos financieros del inversionista, y permite al comisionista asociado consultarlos para definir su estrategia. |
| RF-54 | Liquidación de comisiones del comisionista | Acumula por comisionista y periodo la parte de la comisión que le corresponde, genera el reporte de comisiones por pagar y registra su liquidación. El pago en sí queda fuera del sistema. |
| RF-55 | Alertas de fluctuaciones significativas | Notifica a los usuarios con posiciones u órdenes en un activo cuando su precio varía más de un porcentaje parametrizable en un periodo definido. |
| RF-56 | Resumen diario de operaciones | Genera al cierre del día y envía por los canales elegidos un resumen de las órdenes, ejecuciones, comisiones y saldo del usuario que lo activó, y lo guarda como dato consolidado para reportes. |
| RF-57 | Edición de datos personales e intereses | Permite modificar después del registro los datos personales, de contacto y los sectores de interés; los datos que exige el broker se actualizan también en Alpaca y se guarda el historial de cambios. |
| RF-58 | Módulo de auditoría y reporte de auditoría | Ofrece al Oficial de Cumplimiento filtros (usuario, periodo, activo, volumen, estado de la orden y comisionista) y genera el reporte de auditoría con el resumen de actividad, la comparación con el promedio y las operaciones anómalas, exportable. |
| RF-59 | Panel de notificaciones | Muestra al usuario su historial de notificaciones y a Administrador y Oficial un panel con todas, con su canal, tipo y estado de envío (enviada, entregada o fallida). |

---

# 4. Requerimientos No Funcionales

**Tabla 3: Requerimientos no funcionales.**

| ID | Atributo | Descripción medible |
|---|---|---|
| RNF-01 | Rendimiento (Concurrencia) | Mantener tiempos de respuesta del sistema menores o iguales a 2 segundos bajo una carga de hasta 100 usuarios concurrentes. |
| RNF-02 | Rendimiento (Transacción) | Confirmar y procesar la deducción/ejecución de órdenes de compra (Market Order) en un tiempo límite inferior a 5 segundos. |
| RNF-03 | Escalabilidad | Soportar un volumen de hasta 100 usuarios registrados en la plataforma sin comprometer el desempeño operativo. |
| RNF-04 | Seguridad (Autenticación y Sesión) | Proveer autenticación unificada en todo el sistema basada en tokens JWT o cookies de sesión seguras (HttpOnly y SameSite), exigiendo factor de autenticación multifactor (MFA/OTP) para el inicio de sesión. |
| RNF-05 | Modelo de Datos y Normalización | Diseñar y mantener la base de datos relacional debidamente normalizada hasta Tercera Forma Normal (3FN), garantizando consistencia e integridad referencial en balances y transacciones. |
| RNF-06 | Disponibilidad | El sistema debe garantizar un porcentaje de disponibilidad operativa de al menos 99.9 % durante las ventanas de funcionamiento de los mercados soportados (NYSE y NASDAQ). |
| RNF-07 | Conservación y trazabilidad | Conservar el histórico de transacciones y la traza de auditoría durante el tiempo que exija la normativa aplicable, y mantenerlos disponibles para auditorías. |
| RNF-08 | Usabilidad | Ofrecer una interfaz web responsiva y fácil de usar, accesible desde computador y celular. |
| RNF-09 | Observabilidad (logs centralizados y alarmas) | Todos los servicios envían sus logs (accesos, errores y rendimiento) al servicio centralizado (ElasticSearch o Splunk), con alarmas para accesos no autorizados, errores críticos y tiempos de respuesta superiores a los 2 segundos de RNF-01. |
| RNF-10 | Confidencialidad | Proteger los datos personales, de identificación y financieros: cifrado en tránsito (TLS) y en reposo, sin guardar contraseñas ni códigos OTP en texto plano ni en los logs, y acceso solo para quien lo necesite. |
| RNF-11 | Exactitud monetaria | Representar y calcular todos los valores monetarios y las comisiones con tipos decimales exactos (nunca punto flotante), con una única regla de redondeo a dos decimales en todo el sistema. |
| RNF-12 | Tolerancia a fallos de proveedores | Ante la caída o lentitud de un proveedor externo (Alpaca, mensajería o Stripe), el sistema usa tiempos de espera, reintentos idempotentes y datos en caché cuando aplique, sin perder órdenes ni dejar fondos inconsistentes. Como Alpaca es el único proveedor de ejecución y de datos de mercado, no existe proveedor alterno: ante su caída, el sistema suspende la evaluación de órdenes condicionales, informa a los usuarios y retoma al restablecerse el servicio. |
| RNF-13 | Autorización por rol y por objeto | Cada solicitud valida el rol del usuario y su permiso sobre el objeto consultado (por ejemplo, el comisionista solo accede a las órdenes y portafolios de sus clientes), y registra los intentos denegados. |
| RNF-14 | Configurabilidad sin desplegar | Los horarios y calendarios de mercado, los porcentajes de comisión y su reparto, y los umbrales (restricción y fluctuaciones) se cambian desde el sistema, sin modificar código ni volver a desplegar. |
| RNF-15 | Interoperabilidad | Los proveedores externos, incluido Alpaca, se usan mediante interfaces propias (adaptadores), de modo que cambiar de proveedor afecte solo el módulo del adaptador. |
| RNF-16 | Portabilidad y desarrollo en paralelo | El sistema se empaqueta para cambiar de servidor o proveedor de nube (VPS) sin modificar el código, y se divide en módulos con interfaces acordadas que el equipo pueda desarrollar en paralelo. |
| RNF-17 | Escalabilidad horizontal | La capacidad requerida de 100 usuarios debe poder atenderse con un único servidor (VPS). El diseño debe permitir atender más carga en el futuro agregando instancias del servicio, sin cambiar el código. |

---

# 5. Restricciones de Tecnología y Negocio

**Tabla 4: Restricciones.**

| ID | Tipo | Restricción | Establecida por |
|---|---|---|---|
| RT-01 | Negocio | Despliegue público: la aplicación debe quedar publicada en internet y accesible en cualquier momento; no se acepta que funcione solo en localhost. | Docente (enunciado, entregable 6). |
| RT-02 | Tecnología | Alpaca (Broker API y Market Data API) es el único proveedor de custodia, ejecución de órdenes y datos de mercado; no se integran otros proveedores de datos ni de ejecución. | Decisión de alcance del equipo. |
| RT-03 | Negocio | Solo se opera en las bolsas NYSE y NASDAQ de Estados Unidos y en dólares (USD); LSE, TSE, ASX y las demás divisas quedan fuera de alcance. | Decisión de alcance del equipo. |
| RT-04 | Tecnología | El prototipo se dimensiona para hasta 100 usuarios (registrados y concurrentes) sobre un único servidor VPS. | Decisión de alcance del equipo. |

---

# 6. Modelo de Estados de la Orden

Los estados definidos en el enunciado son: Pendiente, Enviada, Firmada por Comisionista, En Ejecución, Cancelada, Rechazada, Expirada, En Revisión, Fallida y Detenida. Se propone agregar el estado final **Ejecutada**, necesario para representar una orden completada.

**Tabla 5: Estados de la orden.**

| Estado | Significado | Transiciones posibles |
|---|---|---|
| Pendiente | Orden creada y validada, con fondos o acciones reservados, a la espera de una condición: revisión del comisionista, apertura del mercado (marca “encolada”) o precio objetivo (Limit, Stop Loss, Take Profit). | Firmada por Comisionista, Enviada, Cancelada, Rechazada, Expirada, En Revisión, Detenida. |
| Firmada por Comisionista | El comisionista revisó, aprobó y firmó la orden. | Enviada, Cancelada. |
| Enviada | Remitida al broker, a la espera de su aceptación. | En Ejecución, Cancelada (antes de la aceptación), Rechazada, Fallida. |
| En Ejecución | Aceptada por el broker y en curso, incluyendo ejecuciones parciales. | Ejecutada, Cancelada (remanente), Fallida. |
| Ejecutada | Orden completamente ejecutada (estado final propuesto). | — |
| Cancelada | Cancelada por el usuario o el comisionista (estado final). | — |
| Rechazada | Rechazada por validación, por el comisionista, por el usuario o por el broker (estado final). | — |
| Expirada | Superó su vigencia sin ejecutarse (estado final). | — |
| En Revisión | Afectada por un cambio de horario o restricción de mercado; requiere resolución. | Pendiente, Cancelada, Expirada. |
| Fallida | Error técnico o del broker; las reservas se liberan (estado final). | — |
| Detenida | Suspendida por restricción de la cuenta del usuario. | Pendiente (reanudada), Cancelada. |

---

# 7. Casos de Uso del Sistema

La Tabla 6 resume los casos de uso y su actor principal. Los casos CU-01 a CU-23 y CU-29 a CU-36 se detallan con la plantilla del Anexo 6 del enunciado; los casos de apoyo CU-24 a CU-28 se resumen en la Subsección 7.24 por tratarse de flujos operacionales complementarios y directos. En los flujos, *Usuario* designa al actor principal salvo que se indique otro entre corchetes.

**Tabla 6: Resumen de casos de uso.**

| ID | Caso de uso | Actor principal | Detalle |
|---|---|---|---|
| CU-01 | Autenticación de usuario con MFA | Todos los roles | Completo |
| CU-02 | Colocación de orden de compra | Inversionista | Completo |
| CU-03 | Cancelación de orden | Inversionista | Completo |
| CU-04 | Propuesta y firma de órdenes por comisionista | Comisionista | Completo |
| CU-05 | Modificación de ventanas de mercado y resolución de órdenes en revisión | Administrador | Completo |
| CU-06 | Auditoría de operaciones anómalas y restricción de cuenta | Oficial de Cumplimiento | Completo |
| CU-07 | Suscripción a membresía Premium y su gestión | Inversionista | Completo |
| CU-08 | Registro de usuario y apertura de cuenta en custodio | Inversionista | Completo |
| CU-09 | Consulta del dashboard ejecutivo | Junta Directiva | Completo |
| CU-10 | Colocación de orden de venta | Inversionista | Completo |
| CU-11 | Configuración de orden Stop Loss / Take Profit | Inversionista | Completo |
| CU-12 | Disparo y ejecución automática de órdenes | Planificador (Scheduler) | Completo |
| CU-13 | Apertura y cierre de mercado y procesamiento de órdenes encoladas | Planificador (Scheduler) | Completo |
| CU-14 | Gestión de perfil y preferencias | Inversionista | Completo |
| CU-15 | Alertas de precio y gestión de Watchlist | Inversionista Premium | Completo |
| CU-16 | Consulta de portafolio y transacciones | Inversionista | Completo |
| CU-17 | Configuración de parámetros de comisión | Administrador | Completo |
| CU-18 | Generación de reportes por perfil | Inversionista, Comisionista, Oficial | Completo |
| CU-19 | Revisión y firma de orden enviada por cliente | Comisionista | Completo |
| CU-20 | Operación por mandato del cliente | Comisionista | Completo |
| CU-21 | Levantamiento de restricción de usuario | Oficial de Cumplimiento | Completo |
| CU-22 | Depósito y retiro de fondos | Inversionista | Completo |
| CU-23 | Consulta de trazabilidad de una orden | Oficial, Inversionista, Comisionista | Completo |
| CU-24 | Recuperación de contraseña y cierre de sesión | Todos los roles | Resumen |
| CU-25 | Cambio o desvinculación de comisionista | Inversionista | Resumen |
| CU-26 | Administración de usuarios internos y roles | Administrador | Resumen |
| CU-27 | Consulta del histórico de un activo | Inversionista | Resumen |
| CU-28 | Conciliación de saldos con el broker | Planificador (Scheduler) | Resumen |
| CU-29 | Monitoreo técnico y atención de alarmas | Administrador | Completo |
| CU-30 | Definición del perfil de inversión | Inversionista | Completo |
| CU-31 | Liquidación de comisiones del comisionista | Administrador | Completo |
| CU-32 | Alertas de fluctuaciones significativas | Planificador (Scheduler) | Completo |
| CU-33 | Envío del resumen diario de operaciones | Planificador (Scheduler) | Completo |
| CU-34 | Edición de datos personales e intereses | Inversionista | Completo |
| CU-35 | Búsqueda y reporte de auditoría | Oficial de Cumplimiento | Completo |
| CU-36 | Consulta del panel de notificaciones | Inversionista, Administrador, Oficial | Completo |

---

## 7.1. CU-01: Autenticación de usuario con MFA

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-01: Autenticación de usuario con MFA |
| **Descripción general** | Permite que cualquier usuario registrado inicie sesión con sus credenciales y un segundo factor de un solo uso. |
| **Actores y entidades involucradas** | Inversionista, Comisionista, Administrador, Oficial de Cumplimiento, Miembro de Junta Directiva; servicio de identidad; proveedor de mensajería; servicio de logs. |
| **Precondiciones** | El usuario está registrado, tiene un canal MFA verificado y su estado no es “Inactivo”. Un usuario “Operaciones Restringidas” puede ingresar, pero no operar. |

**Flujo normal de eventos**

1. **Usuario:** Ingresa correo y contraseña.
2. **Sistema:** Valida las credenciales y el estado del usuario.
3. **Sistema:** Genera un código OTP de un solo uso, con vigencia limitada y parametrizable, y lo envía por el canal preferido (correo o SMS).
4. **Usuario:** Ingresa el código recibido.
5. **Sistema:** Valida que el código sea correcto y vigente.
6. **Sistema:** Emite el token de sesión con el rol del usuario, registra el acceso y redirige al dashboard del rol.

**Postcondiciones principales:** Sesión autenticada con el rol correspondiente y evento de acceso registrado en los logs de seguridad.

**Caminos de excepción**

- 2a. Credenciales inválidas: el sistema suma un intento fallido y muestra un mensaje genérico.
- 2b. Usuario inactivo: el sistema niega el acceso y registra el intento.
- 3a. Falla el envío del código: el sistema avisa y permite reenviarlo después de 60 segundos o por el canal alterno.
- 5a. Código inválido o expirado: el sistema suma un intento fallido; tras tres intentos, bloquea la sesión temporalmente.

---

## 7.2. CU-02: Colocación de orden de compra

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-02: Colocación de orden de compra |
| **Descripción general** | El inversionista compra acciones de NYSE o NASDAQ mediante una orden Market o Limit, con validación de fondos, cálculo previo de comisión y confirmación del desglose. |
| **Actores y entidades involucradas** | Inversionista; proveedor de mercado (Alpaca Market Data); broker (Alpaca); servicio de mercados (horarios); servicio de comisiones; servicio de auditoría; proveedor de mensajería. |
| **Precondiciones** | Usuario autenticado, en estado “Activo”, con cuenta vinculada en el broker y fondos disponibles. |

**Flujo normal de eventos**

1. **Usuario:** Selecciona el activo, el tipo de orden (Market o Limit), la cantidad y, si aplica, el precio límite.
2. **Sistema:** Consulta la cotización vigente y la muestra (Bid, Ask).
3. **Sistema:** Valida que el usuario no esté restringido (RF-48) y que no supere su límite de operaciones diarias.
4. **Sistema:** Calcula el total de la transacción y la comisión (redondeada a dos decimales), todo en USD.
5. **Sistema:** Verifica que el saldo disponible cubra el total más la comisión.
6. **Sistema:** Valida que el mercado de destino esté abierto.
7. **Usuario:** Revisa el desglose (precio estimado, comisión, total) y confirma; si el total supera el umbral de orden grande, ingresa una autorización adicional (RF-43).
8. **Sistema:** Crea la orden en estado “Pendiente” con clave de idempotencia, reserva los fondos y registra el evento de auditoría.
9. **Sistema:** Envía la orden al broker (“Enviada”) y, al ser aceptada, pasa a “En Ejecución”.
10. **Sistema:** Recibe la confirmación, liquida el precio real de ejecución y la comisión, actualiza el portafolio, pasa la orden a “Ejecutada” y notifica al usuario. Para una orden Market, la confirmación debe darse en menos de 5 segundos.

**Postcondiciones principales:** Posición incrementada, saldo debitado, comisión registrada, orden en estado final o En Ejecución y registro auditable generado.

**Caminos de excepción**

- 3a. Usuario restringido o límite diario superado: el sistema rechaza la orden e informa el motivo.
- 5a. Fondos insuficientes: el sistema cancela el proceso e informa la falta de saldo.
- 6a. Mercado cerrado: el sistema ofrece encolar la orden para el siguiente día hábil; si el usuario confirma, la orden queda “Pendiente” con marca de encolamiento, con los fondos reservados, y se registra la confirmación (RF-13).
- 7a. Variación de precio: si el precio de una orden Market varió más de la tolerancia respecto al estimado, el sistema pide reconfirmar.
- 7b. El usuario no confirma: no se crea la orden.
- 8a. Usuario con comisionista: la orden queda “Pendiente” de revisión y continúa en CU-19.
- 9a. El broker rechaza la orden: la orden pasa a “Rechazada” y se libera la reserva.
- 9b. Falla o timeout del broker: la orden pasa a “Fallida”, se libera la reserva y el reintento es idempotente (RF-49).
- 10a. Ejecución parcial: la orden permanece “En Ejecución”; se liquida lo ejecutado y se mantiene la reserva del remanente (RF-41).

---

## 7.3. CU-03: Cancelación de orden

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-03: Cancelación de orden |
| **Descripción general** | El usuario cancela una orden que aún no se ha ejecutado totalmente y recupera los fondos o acciones reservados. |
| **Actores y entidades involucradas** | Inversionista; broker; servicio de órdenes; servicio de fondos; proveedor de mensajería. |
| **Precondiciones** | Existe una orden del usuario en estado “Pendiente” (incluida la encolada), “Enviada” o “En Ejecución”. |

**Flujo normal de eventos**

1. **Usuario:** Entra a su historial de órdenes activas.
2. **Usuario:** Elige la orden y selecciona “Cancelar Orden”.
3. **Sistema:** Si la orden ya fue enviada, verifica con el broker que no se haya ejecutado por completo.
4. **Sistema:** Solicita la cancelación al broker (si fue enviada).
5. **Sistema:** Cambia el estado a “Cancelada” y registra el evento.
6. **Sistema:** Libera los fondos o acciones reservados.
7. **Sistema:** Envía la confirmación de cancelación.

**Postcondiciones principales:** Orden cancelada (o remanente cancelado) y activos liberados de inmediato.

**Caminos de excepción**

- 3a. Orden ya ejecutada: el sistema informa que no se puede cancelar y actualiza la orden a “Ejecutada”.
- 3b. Ejecución parcial: se cancela solo el remanente; la parte ejecutada se conserva y su comisión se cobra sobre lo ejecutado (RF-41).
- 4a. El broker no responde: la orden conserva su estado, se informa al usuario y se reintenta.

---

## 7.4. CU-04: Propuesta y firma de órdenes por comisionista

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-04: Propuesta y firma de órdenes por comisionista |
| **Descripción general** | El comisionista arma una propuesta de inversión para un cliente asociado; tras la aprobación del cliente, la firma y se envía al mercado con la comisión dividida. |
| **Actores y entidades involucradas** | Comisionista; Inversionista (cliente); broker; servicio de comisiones; proveedor de mensajería; servicio de auditoría. |
| **Precondiciones** | El comisionista tiene una relación contractual activa con el cliente y está autenticado. |

**Flujo normal de eventos**

1. **Comisionista:** Entra a su panel y elige un cliente de su cartera.
2. **Sistema:** Carga solo el portafolio, el saldo y el perfil de inversión de ese cliente (RF-12, RF-53).
3. **Comisionista:** Arma la propuesta con una o más órdenes (activo, tipo, cantidad, precio) según la estrategia acordada.
4. **Sistema:** Valida fondos y mercado, calcula total, comisión y la división 60 % plataforma / 40 % comisionista, y muestra el desglose.
5. **Sistema:** Envía la propuesta al panel del inversionista y le notifica.
6. **Inversionista:** Revisa y aprueba la propuesta con un clic.
7. **Comisionista:** Ingresa su firma digital o credencial de autorización.
8. **Sistema:** Marca las órdenes como “Firmada por Comisionista”, registra quién propuso, aprobó y firmó, y reserva los fondos.
9. **Sistema:** Envía las órdenes al broker; al ejecutarse, liquida la comisión dividida y notifica al cliente.

**Postcondiciones principales:** Orden enviada a ejecución con la comisión dividida y la aprobación completamente trazable.

**Caminos de excepción**

- 4a. Fondos insuficientes: el sistema impide enviar la propuesta e informa al comisionista.
- 4b. Mercado cerrado: la propuesta puede encolarse con confirmación del cliente (RF-13).
- 6a. El inversionista rechaza la propuesta: la orden pasa a “Rechazada” y se archiva el evento.
- 6b. El inversionista no responde en el plazo: la propuesta pasa a “Expirada”.
- 7a. El comisionista no firma: la orden no se envía y permanece “Pendiente” hasta expirar.

---

## 7.5. CU-05: Modificación de ventanas operativas de mercado y resolución de órdenes en revisión

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-05: Modificación de ventanas operativas de mercado y resolución de órdenes en revisión |
| **Descripción general** | El administrador actualiza horarios, feriados o restricciones de un mercado; el sistema reacciona sobre las órdenes y los usuarios afectados y resuelve las órdenes que quedaron “En Revisión”. |
| **Actores y entidades involucradas** | Administrador; Inversionista; servicio de mercados; servicio de órdenes; proveedor de mensajería; servicio de auditoría. |
| **Precondiciones** | Usuario autenticado con rol de administrador. |

**Flujo normal de eventos**

1. **Administrador:** Abre el módulo de configuración de mercados.
2. **Administrador:** Elige la bolsa (NYSE o NASDAQ).
3. **Administrador:** Modifica apertura, cierre o agrega una suspensión por feriado o contingencia.
4. **Sistema:** Valida los parámetros y pide confirmar el cambio.
5. **Sistema:** Aplica la nueva ventana en el motor de validación de órdenes y reprograma los eventos de apertura y cierre.
6. **Sistema:** Cambia a “En Revisión” las órdenes pendientes del mercado que se vean afectadas.
7. **Sistema:** Notifica a los usuarios con posiciones, órdenes o suscripción en ese mercado, explicando el efecto sobre sus operaciones.
8. **Sistema:** Evalúa cada orden en revisión contra la nueva ventana: si es ejecutable, la devuelve a “Pendiente”; si el mercado no operará ese día, pide al usuario confirmar su re-encolamiento para la siguiente apertura.
9. **Inversionista:** Confirma el re-encolamiento o cancela la orden; el sistema actualiza el estado y registra la decisión.

**Postcondiciones principales:** Calendario bursátil actualizado, usuarios notificados y todas las órdenes afectadas resueltas y trazadas.

**Caminos de excepción**

- 4a. Parámetros inválidos (cierre anterior a la apertura o ventanas solapadas): el sistema rechaza el cambio y resalta el error.
- 4b. El administrador cancela: no se aplica ningún cambio.
- 9a. El usuario no responde antes del vencimiento: la orden pasa a “Expirada” y se liberan las reservas.
- 9b. El usuario cancela: la orden pasa a “Cancelada” y se liberan las reservas.

---

## 7.6. CU-06: Auditoría de operaciones anómalas y restricción de cuenta

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-06: Auditoría de operaciones anómalas y restricción de cuenta |
| **Descripción general** | El sistema restringe automáticamente a un usuario con actividad atípica y el oficial de cumplimiento revisa su historial, genera el reporte y mantiene la restricción hasta concluir la investigación. |
| **Actores y entidades involucradas** | Oficial de Cumplimiento / Legal; servicio de auditoría; servicio de identidad; servicio de órdenes; proveedor de mensajería. |
| **Precondiciones** | El sistema detectó un patrón atípico (por ejemplo, un número inusualmente alto de órdenes en un periodo corto) o el oficial inicia una revisión periódica. |

**Flujo normal de eventos**

1. **Sistema:** Detecta el patrón atípico según el umbral definido (o un patrón de spoofing o wash trading, RF-51), asigna al usuario el estado “Operaciones Restringidas”, bloquea nuevas órdenes, pasa sus órdenes pendientes a “Detenida” (RF-48) y alerta al oficial.
2. **Oficial:** Entra al módulo de auditoría y filtra por usuario, periodo (por ejemplo, últimos 30 días) y volumen.
3. **Sistema:** Muestra el historial: fechas y horas, activos, volúmenes, precios, confirmaciones de ejecución y estados de cada orden.
4. **Sistema:** Compara la actividad del usuario con los patrones promedio de la plataforma e identifica operaciones anómalas.
5. **Oficial:** Genera el reporte de cumplimiento y lo comparte con el equipo para iniciar una investigación más profunda.
6. **Oficial:** Mantiene la restricción hasta que concluya la investigación (el levantamiento se hace en CU-21).
7. **Sistema:** Envía una notificación interna y un registro inmutable al clúster de logs.

**Postcondiciones principales:** Cuenta restringida, órdenes pendientes detenidas y reporte de auditoría firmado por el oficial.

**Caminos de excepción**

- 1a. Revisión periódica sin alarma: el oficial inicia en el paso 2; si encuentra anomalías, restringe la cuenta manualmente y el flujo continúa igual.
- 1b. Umbral no definido o ajustado: el Administrador puede parametrizar el umbral.
- 6a. Actividad lícita: el oficial agrega notas de cierre y levanta la restricción (CU-21).

---

## 7.7. CU-07: Suscripción a membresía Premium y su gestión

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-07: Suscripción a membresía Premium y su gestión |
| **Descripción general** | El inversionista contrata la suscripción Premium, mensual o anual, y luego puede cambiar de plan o cancelarla; se habilitan o retiran la Watchlist y las alertas de precio. |
| **Actores y entidades involucradas** | Inversionista; pasarela de pagos (Stripe); servicio de suscripciones; proveedor de mensajería. |
| **Precondiciones** | Usuario autenticado. Para contratar, su suscripción está en estado “Estándar”; también puede contratarse durante el registro (CU-08). |

**Flujo normal de eventos**

1. **Usuario:** Elige la membresía Premium en su perfil.
2. **Usuario:** Escoge la facturación: mensual (USD $12) o anual (USD $120).
3. **Sistema:** Crea la intención de pago en Stripe y muestra el formulario seguro (Stripe Elements).
4. **Usuario:** Ingresa los datos de pago y confirma.
5. **Sistema:** Recibe el webhook de confirmación de Stripe (procesado de forma idempotente).
6. **Sistema:** Cambia el estado de la suscripción a “Premium” (no el rol del usuario), registra la factura y notifica.
7. **Sistema:** Habilita la Watchlist y las alertas de precio.

**Postcondiciones principales:** Suscripción Premium activa (o actualizada, cancelada o degradada), factura generada y funciones Premium coherentes con Stripe.

**Caminos de excepción**

- 5a. Pago rechazado: el sistema recibe el webhook de error, avisa al usuario y mantiene el estado estándar.
- 1a. Usuario ya Premium: continúa en el flujo de gestión (A).
- A. Cambio de plan o cancelación: el usuario ve su plan, próxima renovación y estado, y elige cambiar de plan o cancelar; el sistema lo solicita a Stripe, aplica la cancelación al final del periodo ya pagado y notifica.
- B. Fallo de pago recurrente: tras agotar los reintentos de Stripe, el sistema degrada la cuenta a estándar, desactiva alertas y Watchlist (conservando los datos un tiempo definido) y notifica.
- A1. Stripe no responde: el sistema informa que el cambio no se pudo aplicar y reintenta.

---

## 7.8. CU-08: Registro de usuario y apertura de cuenta en custodio

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-08: Registro de usuario y apertura de cuenta en custodio |
| **Descripción general** | Una persona se registra como inversionista, y el sistema crea su usuario y su cuenta de custodia en el broker. |
| **Actores y entidades involucradas** | Inversionista; broker (Alpaca); servicio de identidad; servicio de perfiles; proveedor de mensajería; servicio de auditoría. |
| **Precondiciones** | La persona no tiene cuenta en la plataforma. |

**Flujo normal de eventos**

1. **Usuario:** Ingresa sus datos personales y de identificación (los que exige el broker), sector de interés, perfil bursátil, perfil de inversión (RF-53), preferencias de notificación y canal MFA, y acepta los términos.
2. **Usuario:** Opcionalmente, elige un comisionista certificado (RF-10), autoriza un mandato de operación o contrata Premium (CU-07).
3. **Sistema:** Valida los datos y la unicidad del correo.
4. **Sistema:** Verifica el correo o teléfono con un código de confirmación.
5. **Sistema:** Crea el usuario con estado “Activo” y configura el MFA.
6. **Sistema:** Solicita al broker la apertura de la cuenta y guarda el identificador externo.
7. **Sistema:** Envía la notificación de bienvenida y registra el evento.

**Postcondiciones principales:** Usuario registrado, con cuenta de custodia vinculada y evento auditado.

**Caminos de excepción**

- 3a. Datos inválidos o correo ya registrado: el sistema rechaza el registro e indica el error.
- 4a. Código de verificación incorrecto: se permite reintentar o reenviarlo.
- 6a. Falla la creación de la cuenta en el broker: el usuario queda “Pendiente de cuenta en custodio”, sin poder operar; el sistema avisa y reintenta.
- 6b. El broker rechaza los datos de identificación: el sistema informa y permite corregirlos.
- 3b. Se alcanzó la capacidad de 100 usuarios registrados: el sistema informa que no hay cupos disponibles y no crea el usuario (RNF-03).

---

## 7.9. CU-09: Consulta del dashboard ejecutivo

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-09: Consulta del dashboard ejecutivo |
| **Descripción general** | La Junta Directiva consulta los indicadores de negocio de un periodo. |
| **Actores y entidades involucradas** | Miembro de Junta Directiva; servicio de reportes; servicio de identidad. |
| **Precondiciones** | Usuario autenticado con acceso a reportes empresariales. |

**Flujo normal de eventos**

1. **Directivo:** Abre el módulo de reportes empresariales.
2. **Directivo:** Elige el periodo (por ejemplo, el último trimestre).
3. **Sistema:** Consolida usuarios activos y registrados, volumen total operado, número de transacciones y comisiones, y crecimiento de nuevos usuarios por interés.
4. **Sistema:** Calcula los ingresos por fuente (comisión directa o con asesoría de comisionista) y por mercado.
5. **Sistema:** Segmenta los usuarios por tipo (principiante, experimentado, con comisionista) y las transacciones por mercado y grupo.
6. **Sistema:** Muestra gráficos de crecimiento y tablas por mercado y sector.

**Postcondiciones principales:** Indicadores del negocio consultados por la Junta Directiva.

**Caminos de excepción**

- 3a. No hay datos en el periodo: el sistema informa que no hay información disponible.
- 3b. Sin permiso de acceso: el sistema niega el acceso y registra el intento.

---

## 7.10. CU-10: Colocación de orden de venta

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-10: Colocación de orden de venta |
| **Descripción general** | El inversionista vende acciones de su portafolio con una orden Market o Limit. |
| **Actores y entidades involucradas** | Inversionista; proveedor de mercado (Alpaca Market Data); broker (Alpaca); servicio de portafolio; servicio de comisiones; proveedor de mensajería. |
| **Precondiciones** | Usuario autenticado, “Activo”, con al menos una (1) acción de la posición que desea vender. |

**Flujo normal de eventos**

1. **Usuario:** Selecciona la posición, la cantidad (puede vender todas las acciones disponibles), el tipo de orden y, si aplica, el precio límite.
2. **Sistema:** Valida que el usuario no esté restringido y que la cantidad no supere las acciones disponibles (sin venta en corto).
3. **Sistema:** Consulta la cotización, y calcula total y comisión (que se resta del valor de venta).
4. **Sistema:** Valida que el mercado esté abierto.
5. **Usuario:** Revisa el desglose y confirma; si la orden es grande, ingresa la autorización adicional.
6. **Sistema:** Crea la orden “Pendiente”, reserva las acciones y la envía al broker.
7. **Sistema:** Al ejecutarse, acredita el valor de venta menos la comisión, actualiza la posición, pasa la orden a “Ejecutada” y notifica.

**Postcondiciones principales:** Posición reducida, fondos acreditados netos de comisión y registro auditable. Ejemplo: vender 3 de 5 acciones de TSLA a USD $280 genera USD $840 brutos, menos la comisión.

**Caminos de excepción**

- 2a. Cantidad superior a la disponible: el sistema rechaza la orden e informa el máximo vendible.
- 4a. Mercado cerrado: se ofrece encolar la orden con confirmación del usuario (RF-13).
- 6a. Usuario con comisionista: la orden queda pendiente de revisión (CU-19).
- 6b. Rechazo o falla del broker: la orden pasa a “Rechazada” o “Fallida” y se liberan las acciones.
- 7a. Ejecución parcial: se liquida lo ejecutado y se mantiene la reserva del remanente.

---

## 7.11. CU-11: Configuración de orden Stop Loss / Take Profit

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-11: Configuración de orden Stop Loss / Take Profit |
| **Descripción general** | El inversionista define, sobre una posición que posee, una orden de venta que se activa automáticamente al llegar a un precio de pérdida máxima o de ganancia objetivo. |
| **Actores y entidades involucradas** | Inversionista (o comisionista bajo mandato); servicio de órdenes; proveedor de mercado (Alpaca Market Data). |
| **Precondiciones** | Usuario autenticado, “Activo”, con acciones disponibles de la posición. |

**Flujo normal de eventos**

1. **Usuario:** Selecciona la posición y el tipo de orden condicional (Stop Loss o Take Profit).
2. **Usuario:** Define la cantidad y el precio de activación.
3. **Sistema:** Valida la coherencia: el Stop Loss debe estar por debajo y el Take Profit por encima del precio actual.
4. **Sistema:** Calcula y muestra la comisión estimada.
5. **Usuario:** Confirma la orden.
6. **Sistema:** Reserva las acciones, registra la orden “Pendiente” y la deja monitoreada para su activación (CU-12).

**Postcondiciones principales:** Orden condicional registrada, acciones reservadas y evento auditado.

**Caminos de excepción**

- 3a. Precio de activación incoherente: el sistema rechaza la orden e indica el rango válido.
- 3b. Acciones insuficientes o ya reservadas: el sistema informa la cantidad disponible.
- 6a. Mercado cerrado: la orden queda “Pendiente” y se evalúa desde la apertura.

---

## 7.12. CU-12: Disparo y ejecución automática de órdenes

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-12: Disparo y ejecución automática de órdenes |
| **Descripción general** | El motor automático del sistema detecta que una orden Limit, Stop Loss o Take Profit cumple su condición de precio y la envía y ejecuta sin intervención del usuario. |
| **Actores y entidades involucradas** | Planificador (Scheduler) / Motor de órdenes; proveedor de mercado (Alpaca Market Data); broker (Alpaca); servicio de portafolio; proveedor de mensajería. |
| **Precondiciones** | Existen órdenes “Pendientes” con condición de precio y el mercado está abierto. |

**Flujo normal de eventos**

1. **Sistema:** Monitorea las cotizaciones de los activos con órdenes pendientes.
2. **Sistema:** Detecta que se cumple la condición: Limit (precio igual o mejor que el límite), Stop Loss (precio menor o igual al nivel) o Take Profit (precio mayor o igual al nivel).
3. **Sistema:** Revalida el estado del usuario y las reservas.
4. **Sistema:** Envía la orden al broker (“Enviada”) y luego pasa a “En Ejecución”.
5. **Sistema:** Al recibir la ejecución, liquida fondos y comisión, actualiza la posición, pasa la orden a “Ejecutada” y notifica al usuario.
6. **Sistema:** Registra la traza: precio y hora de activación, cotización observada y datos de ejecución.

**Postcondiciones principales:** Orden ejecutada automáticamente, con portafolio actualizado y trazabilidad del disparo.

**Caminos de excepción**

- 3a. Usuario restringido: la orden pasa a “Detenida” y no se envía.
- 4a. El broker rechaza o falla: la orden pasa a “Rechazada” o “Fallida” y se liberan las reservas.
- 4b. Ejecución parcial: se liquida lo ejecutado y la orden continúa “En Ejecución”.
- 2a. El mercado cierra sin activación: la orden se mantiene o pasa a “Expirada” según su vigencia.
- 1a. Falla Alpaca Market Data: al no existir proveedor alterno, el sistema suspende la evaluación, alerta al operador y la retoma cuando el servicio se restablece (RNF-12).

---

## 7.13. CU-13: Apertura y cierre de mercado y procesamiento de órdenes encoladas

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-13: Apertura y cierre de mercado y procesamiento de órdenes encoladas |
| **Descripción general** | El sistema anuncia la apertura y el cierre de cada mercado (NYSE y NASDAQ) y, al abrir, procesa las órdenes que los usuarios encolaron fuera de horario. |
| **Actores y entidades involucradas** | Planificador (Scheduler); servicio de mercados; servicio de órdenes; broker; servicio de notificaciones; proveedor de mensajería. |
| **Precondiciones** | Existe un calendario de mercado vigente (hora del Este de EE. UU. y feriados). Para el procesamiento, hay órdenes “Pendientes” con marca de encolamiento para el mercado que abre. |

**Flujo normal de eventos**

1. **Sistema:** En el instante de apertura o cierre según el calendario, emite el evento correspondiente al mercado.
2. **Sistema:** Notifica la apertura o el cierre a los usuarios suscritos o con posiciones u órdenes hacia ese mercado, según sus canales y preferencias.
3. **Sistema:** En la apertura, obtiene las órdenes encoladas de ese mercado, ordenadas por fecha de creación.
4. **Sistema:** Revalida cada orden: usuario no restringido, saldo o posición disponible y cotización.
5. **Sistema:** Envía las órdenes válidas al broker y continúa como en CU-02 o CU-10.
6. **Sistema:** Notifica a los usuarios el resultado de sus órdenes encoladas.

**Postcondiciones principales:** Usuarios notificados; órdenes encoladas enviadas, rechazadas o expiradas, con trazabilidad del encolamiento y de su procesamiento.

**Caminos de excepción**

- 2a. Falla un canal de envío: el sistema reintenta y usa el canal alterno.
- 3a. Día no hábil o mercado suspendido: las órdenes permanecen encoladas hasta la siguiente apertura.
- 4a. Saldo insuficiente o posición inexistente: la orden pasa a “Rechazada” y se liberan las reservas.
- 4b. Usuario restringido: la orden pasa a “Detenida”.
- 4c. Orden con vigencia vencida: la orden pasa a “Expirada”.
- Cierre: las órdenes del día no ejecutadas se procesan según su vigencia (pueden pasar a “Expirada”).
- 1a. El calendario cambió (CU-05): el sistema recalcula la programación.

---

## 7.14. CU-14: Gestión de perfil y preferencias

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-14: Gestión de perfil y preferencias |
| **Descripción general** | El usuario configura su perfil, notificaciones, visualización del portafolio y parámetros de operación. |
| **Actores y entidades involucradas** | Inversionista; servicio de perfiles; servicio de notificaciones; servicio de suscripciones. |
| **Precondiciones** | Usuario autenticado. |

**Flujo normal de eventos**

1. **Usuario:** Abre la sección de gestión de perfil.
2. **Usuario:** Modifica las preferencias de una o más categorías: notificaciones (canales email o SMS; apertura y cierre de mercados; resumen diario; confirmaciones; alertas de precio); visualización del portafolio (tipo de gráfico o lista, orden predeterminado, ocultar activos de menor peso); operaciones (tipo de orden por defecto, límite de operaciones diarias, umbral de autorización doble); reportes automáticos mensuales y canal MFA.
3. **Sistema:** Valida los valores y verifica el derecho a las funciones Premium.
4. **Sistema:** Guarda los cambios, los aplica de inmediato y registra el evento.

**Postcondiciones principales:** Preferencias actualizadas y aplicadas, y evento auditado.

**Caminos de excepción**

- 3a. Opción Premium sin suscripción: el sistema ofrece contratarla (CU-07).
- 3b. Cambio de canal MFA: requiere verificar un OTP en el nuevo canal.
- 3c. Valor fuera de rango: el sistema rechaza el cambio e indica el límite permitido.

---

## 7.15. CU-15: Alertas de precio y gestión de Watchlist

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-15: Alertas de precio y gestión de Watchlist |
| **Descripción general** | El usuario Premium administra su lista de seguimiento, define alertas de precio sobre los activos y recibe una notificación cuando se cumplen. |
| **Actores y entidades involucradas** | Inversionista Premium; servicio de alertas y watchlist; proveedor de mercado (Alpaca Market Data); proveedor de mensajería. |
| **Precondiciones** | Usuario autenticado, con suscripción Premium vigente. |

**Flujo normal de eventos**

1. **Usuario:** Abre su Watchlist.
2. **Sistema:** Muestra los activos observados con su cotización en tiempo real.
3. **Usuario:** Agrega o quita un activo de los habilitados en la plataforma.
4. **Usuario:** Define una alerta: activo, dirección (por encima o por debajo) y precio umbral.
5. **Sistema:** Valida el derecho Premium y el activo, y guarda la regla.
6. **Sistema:** Evalúa la regla contra el flujo de precios en tiempo real.
7. **Sistema:** Al cumplirse la condición, envía la notificación por los canales del usuario y marca la alerta como disparada.
8. **Usuario:** Puede ejecutar una orden desde la notificación (CU-02 o CU-10).

**Postcondiciones principales:** Watchlist y alertas actualizadas, o alerta disparada y evento auditado.

**Caminos de excepción**

- 5a. Usuario sin Premium: el sistema ofrece contratar la suscripción (CU-07).
- 3a. Activo ya incluido o no habilitado: el sistema lo informa y rechaza el cambio.
- 6a. Sin datos del proveedor: la alerta no se evalúa y el sistema registra la degradación.
- 1a. Premium vencido: la lista se conserva sin acceso hasta renovar.

---

## 7.16. CU-16: Consulta de portafolio y transacciones

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-16: Consulta de portafolio y transacciones |
| **Descripción general** | El usuario consulta sus posiciones, saldo e historial de transacciones con el desglose de comisiones. |
| **Actores y entidades involucradas** | Inversionista (o comisionista, solo para sus clientes); servicio de portafolio; proveedor de mercado (Alpaca Market Data). |
| **Precondiciones** | Usuario autenticado. |

**Flujo normal de eventos**

1. **Usuario:** Abre su portafolio.
2. **Sistema:** Muestra cada posición (activo, cantidad, precio de compra, valor actual, ganancia o pérdida y porcentaje), el saldo disponible y el reservado, según sus preferencias de visualización.
3. **Usuario:** Filtra el historial por periodo, activo o tipo de operación.
4. **Sistema:** Muestra cada transacción con valor de compra o venta, comisión de la plataforma y comisión del comisionista, si aplica.
5. **Usuario:** Selecciona una orden para ver su detalle y estados (CU-23).

**Postcondiciones principales:** Información del portafolio y de las transacciones consultada.

**Caminos de excepción**

- 2a. Sin posiciones: el sistema muestra el portafolio vacío y el saldo.
- 2b. Cotización no disponible: se usa el último precio conocido con su marca de hora.
- 1a. Comisionista consulta un cliente que no es suyo: el sistema niega el acceso y lo registra (RF-12).

---

## 7.17. CU-17: Configuración de parámetros de comisión

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-17: Configuración de parámetros de comisión |
| **Descripción general** | El administrador modifica el porcentaje de comisión y el reparto entre plataforma y comisionista. |
| **Actores y entidades involucradas** | Administrador; servicio de comisiones; servicio de auditoría; proveedor de mensajería. |
| **Precondiciones** | Usuario autenticado con rol de administrador. |

**Flujo normal de eventos**

1. **Administrador:** Abre el módulo de parámetros de comisión.
2. **Sistema:** Muestra los valores vigentes (porcentaje, por mercado si aplica, y reparto 60/40).
3. **Administrador:** Ingresa los nuevos valores y su fecha de vigencia.
4. **Sistema:** Valida los valores (porcentaje en rango válido; el reparto suma 100 %).
5. **Administrador:** Confirma el cambio.
6. **Sistema:** Guarda la nueva versión, la aplica solo a órdenes futuras, registra el evento y comunica la tarifa a los usuarios con anticipación.

**Postcondiciones principales:** Parámetros actualizados, versionados y auditados.

**Caminos de excepción**

- 4a. Valores inválidos: el sistema rechaza el cambio e indica el error.
- 6a. Órdenes ya confirmadas: conservan la comisión que se informó al usuario.

---

## 7.18. CU-18: Generación de reportes por perfil

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-18: Generación de reportes por perfil |
| **Descripción general** | Los usuarios obtienen reportes de acuerdo con su perfil, por demanda o de forma automática. |
| **Actores y entidades involucradas** | Inversionista, Comisionista, Oficial de Cumplimiento; servicio de reportes; planificador (Scheduler); proveedor de mensajería. |
| **Precondiciones** | Usuario autenticado. Para el reporte automático, el usuario lo solicitó en su registro o perfil. |

**Flujo normal de eventos**

1. **Usuario:** Elige el tipo de reporte disponible para su perfil: ganancias y pérdidas por periodo, resumen de activos, portafolio por cliente o por comisionista, comisiones pagadas, transacciones del periodo u órdenes.
2. **Usuario:** Define el periodo y los filtros.
3. **Sistema:** Verifica los permisos (aislamiento de portafolios) y genera el reporte desde los datos consolidados.
4. **Sistema:** Lo muestra y permite exportarlo (PDF o CSV), y registra la generación.
5. **Automático — Sistema:** el planificador genera el reporte mensual para los usuarios que lo solicitaron y lo notifica.

**Postcondiciones principales:** Reporte generado, disponible para consulta y registrado.

**Caminos de excepción**

- 3a. Sin datos en el periodo: el sistema lo informa.
- 3b. Sin permiso: el sistema niega el acceso y lo registra.
- 3c. Reporte voluminoso: se genera de forma asíncrona y se notifica cuando está listo.

---

## 7.19. CU-19: Revisión y firma de orden enviada por cliente

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-19: Revisión y firma de orden enviada por cliente |
| **Descripción general** | El comisionista analiza las órdenes de sus clientes antes de que lleguen al mercado y las firma o las rechaza. |
| **Actores y entidades involucradas** | Comisionista; Inversionista (cliente); servicio de órdenes; broker; servicio de comisiones; proveedor de mensajería. |
| **Precondiciones** | Un cliente asociado a un comisionista confirmó una orden (CU-02 o CU-10) que quedó “Pendiente” de revisión. |

**Flujo normal de eventos**

1. **Comisionista:** Ve la cola de órdenes pendientes de sus clientes.
2. **Comisionista:** Abre una orden y analiza su conveniencia con el portafolio, el perfil de riesgo y los datos del mercado.
3. **Comisionista:** Decide aprobar y firmar con su credencial de autorización.
4. **Sistema:** Marca la orden “Firmada por Comisionista”, registra quién la firmó y cuándo, y calcula la división de la comisión.
5. **Sistema:** Envía la orden al broker y notifica al cliente.

**Postcondiciones principales:** Orden firmada y enviada, o rechazada, con la decisión del comisionista totalmente trazable.

**Caminos de excepción**

- 3a. El comisionista rechaza la orden: debe indicar la justificación; la orden pasa a “Rechazada”, se liberan las reservas y se notifica al cliente.
- 3b. No hay respuesta en el plazo: la orden pasa a “Expirada” y se libera la reserva.
- 4a. Cliente restringido: la orden pasa a “Detenida”.
- 5a. Mercado cerrado: la orden queda encolada con la confirmación previa del cliente.

---

## 7.20. CU-20: Operación por mandato del cliente

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-20: Operación por mandato del cliente |
| **Descripción general** | El comisionista vigila el mercado y genera órdenes a nombre de un cliente que lo autorizó previamente. |
| **Actores y entidades involucradas** | Comisionista; Inversionista (cliente); servicio de asesoría; servicio de órdenes; broker; proveedor de mensajería. |
| **Precondiciones** | El cliente otorgó un mandato vigente al comisionista (en el registro o en su perfil) con límites definidos. |

**Flujo normal de eventos**

1. **Comisionista:** Selecciona un cliente con mandato vigente.
2. **Sistema:** Verifica la vigencia y los límites del mandato, y carga solo el portafolio de ese cliente.
3. **Comisionista:** Crea la orden a nombre del cliente.
4. **Sistema:** Valida fondos, mercado y límites; calcula la comisión y su división.
5. **Comisionista:** Firma la orden.
6. **Sistema:** Registra “creada por el comisionista a nombre del cliente bajo el mandato”, envía la orden y notifica de inmediato al cliente.

**Postcondiciones principales:** Orden enviada a nombre del cliente, con el mandato registrado y el cliente informado.

**Caminos de excepción**

- 2a. Mandato revocado o vencido: el sistema niega la operación y pide propuesta con aprobación (CU-04).
- 4a. La orden excede los límites del mandato: el sistema la rechaza o exige aprobación del cliente.
- 4b. Cliente restringido: el sistema bloquea la orden.

---

## 7.21. CU-21: Levantamiento de restricción de usuario

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-21: Levantamiento de restricción de usuario |
| **Descripción general** | El oficial de cumplimiento levanta la restricción de un usuario al concluir la investigación. |
| **Actores y entidades involucradas** | Oficial de Cumplimiento / Legal; servicio de identidad; servicio de órdenes; servicio de auditoría; proveedor de mensajería. |
| **Precondiciones** | El usuario está en “Operaciones Restringidas” y existe un caso de investigación abierto. |

**Flujo normal de eventos**

1. **Oficial:** Abre el caso del usuario y revisa sus hallazgos.
2. **Oficial:** Decide levantar la restricción y registra la justificación.
3. **Oficial:** Decide qué hacer con las órdenes “Detenidas”: reanudarlas o cancelarlas.
4. **Sistema:** Cambia el estado del usuario a “Activo” y procesa las órdenes según la decisión (“Pendiente” o “Cancelada” con liberación de reservas).
5. **Sistema:** Notifica al usuario, cierra el caso y registra la traza firmada.

**Postcondiciones principales:** Usuario habilitado de nuevo para operar, o restricción confirmada, con el caso auditado.

**Caminos de excepción**

- 2a. La investigación continúa: se mantiene la restricción y se registran las notas.
- 2b. Se confirma la infracción: el caso se escala según el procedimiento interno.

---

## 7.22. CU-22: Depósito y retiro de fondos

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-22: Depósito y retiro de fondos |
| **Descripción general** | El inversionista agrega o retira dinero de su cuenta de custodio. |
| **Actores y entidades involucradas** | Inversionista; broker (Alpaca); servicio de fondos; proveedor de mensajería; servicio de auditoría. |
| **Precondiciones** | Usuario autenticado, “Activo”, con cuenta de custodio vinculada. |

**Flujo normal de eventos**

1. **Usuario:** Elige depositar o retirar e ingresa el monto y el método disponible.
2. **Sistema:** Valida el monto, los límites y, para retiros, que el saldo disponible (sin reservas) lo cubra.
3. **Sistema:** Pide una autenticación adicional (OTP) por tratarse de movimiento de fondos.
4. **Sistema:** Solicita la operación al broker.
5. **Sistema:** Al recibir la confirmación del broker, actualiza el saldo y el libro de movimientos y notifica al usuario.

**Postcondiciones principales:** Saldo actualizado tras la confirmación del broker y movimiento auditado.

**Caminos de excepción**

- 2a. Monto inválido o superior al disponible: el sistema rechaza la solicitud.
- 4a. El broker rechaza o la transferencia falla: el sistema informa, no modifica el saldo y registra el evento.
- 2b. Usuario restringido: los retiros se bloquean mientras dure la investigación.

---

## 7.23. CU-23: Consulta de trazabilidad de una orden

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-23: Consulta de trazabilidad de una orden |
| **Descripción general** | Se reconstruye el ciclo de vida completo de una orden para auditoría, resolución de conflictos y no repudio. |
| **Actores y entidades involucradas** | Oficial de Cumplimiento (todas las órdenes), Inversionista (las propias), Comisionista (las de sus clientes); servicio de auditoría. |
| **Precondiciones** | Usuario autenticado y con permiso sobre la orden. |

**Flujo normal de eventos**

1. **Usuario:** Busca la orden por identificador o por filtros.
2. **Sistema:** Verifica los permisos del usuario sobre la orden.
3. **Sistema:** Muestra la línea de tiempo: quién creó la orden, quién la validó, qué comisionista la firmó, la confirmación de encolamiento, el momento del envío al mercado, cada cambio de estado, las ejecuciones, las comisiones y las condiciones de mercado.
4. **Usuario:** Exporta la evidencia en un formato verificable.

**Postcondiciones principales:** Trazabilidad completa consultada y consulta registrada.

**Caminos de excepción**

- 2a. Sin permiso: el sistema niega el acceso y registra el intento.
- 1a. Orden inexistente: el sistema lo informa.
- 3a. El clúster de logs no responde: el sistema consulta la fuente transaccional y marca la traza como parcial.

---

## 7.24. Casos de uso de apoyo (resumidos)

Los casos de uso de apoyo comprenden operaciones administrativas o de consulta complementarias que siguen patrones operacionales directos.

**Tabla 7: Casos de uso de apoyo.**

| ID | Caso de uso | Actor | Flujo resumido y excepciones |
|---|---|---|---|
| CU-24 | Recuperación de contraseña y cierre de sesión | Todos los roles | El usuario solicita recuperar su contraseña con su correo; el sistema envía un enlace de un solo uso y vigencia limitada, sin revelar si el correo existe; el usuario define una contraseña que cumpla la política y valida un OTP; el sistema invalida las sesiones activas y notifica. El cierre de sesión invalida el token. Excepciones: enlace expirado o ya usado; contraseña débil. |
| CU-25 | Cambio o desvinculación de comisionista | Inversionista | El usuario elige desvincular o cambiar de comisionista; el sistema pide decidir qué hacer con las órdenes pendientes que dependen del comisionista actual (cancelarlas o mantenerlas hasta su resolución), termina la relación (el comisionista anterior pierde de inmediato el acceso), da acceso al nuevo y notifica a ambos. Excepción: el comisionista elegido no está disponible. |
| CU-26 | Administración de usuarios internos y roles | Administrador | El administrador crea, activa, desactiva o cambia el rol de comisionistas, oficiales, directivos y administradores (para comisionistas, registra su certificación); el sistema valida, exige configurar el MFA, envía la invitación y audita. Excepciones: correo duplicado o certificación inválida; no se puede desactivar al último administrador. |
| CU-27 | Consulta del histórico de un activo | Inversionista | El usuario selecciona un activo habilitado y un periodo; el sistema obtiene velas y estadísticas (máximo, mínimo, volumen, capitalización) de Alpaca Market Data o de la caché y muestra el gráfico. Excepción: si Alpaca Market Data no está disponible, muestra datos en caché con aviso de antigüedad. |
| CU-28 | Conciliación de saldos con el broker | Planificador (Scheduler) | Periódicamente, el sistema compara saldos y posiciones locales con los del broker, registra las diferencias y alerta al administrador y al oficial; los ajustes requieren aprobación del administrador y quedan auditados. Excepción: si el broker no responde, reintenta y alerta si persiste. |

---

## 7.25. CU-29: Monitoreo técnico y atención de alarmas

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-29: Monitoreo técnico y atención de alarmas |
| **Descripción general** | El sistema envía sus logs técnicos al servicio centralizado y dispara alarmas ante accesos no autorizados, errores o bajo rendimiento; el administrador las atiende. |
| **Actores y entidades involucradas** | Administrador; servicio de logs (ElasticSearch o Splunk); servicio de alarmas; proveedor de mensajería. |
| **Precondiciones** | Los servicios están desplegados con el envío de logs activo y las reglas de alarma configuradas. |

**Flujo normal de eventos**

1. **Sistema:** Cada servicio envía al servicio de logs sus eventos técnicos: accesos, errores y tiempos de respuesta.
2. **Sistema:** Evalúa las reglas de alarma (accesos no autorizados repetidos, tasa de errores y tiempo de respuesta superior a 2 segundos).
3. **Sistema:** Al cumplirse una regla, crea la alarma con su severidad y notifica al administrador.
4. **Administrador:** Abre el panel de alarmas y revisa el detalle y los logs relacionados.
5. **Administrador:** Atiende la alarma y registra la acción tomada.
6. **Sistema:** Marca la alarma como resuelta y conserva el registro.

**Postcondiciones principales:** Alarmas atendidas y registradas, y eventos técnicos disponibles para análisis.

**Caminos de excepción**

- 1a. El servicio de logs no responde: el sistema guarda los eventos en un búfer local y reintenta el envío.
- 3a. Alarma repetida: el sistema la agrupa con la anterior para no saturar al administrador.
- 3b. Falla el canal de notificación: el sistema usa el canal alterno.

---

## 7.26. CU-30: Definición del perfil de inversión

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-30: Definición del perfil de inversión |
| **Descripción general** | El inversionista registra su nivel de riesgo y sus objetivos financieros, y el comisionista asociado los usa para definir su estrategia. |
| **Actores y entidades involucradas** | Inversionista; Comisionista (solo consulta); servicio de perfiles; servicio de auditoría. |
| **Precondiciones** | Usuario autenticado. El perfil también puede definirse durante el registro (CU-08). |

**Flujo normal de eventos**

1. **Usuario:** Abre la sección “Perfil de inversión”.
2. **Sistema:** Muestra el perfil actual, o vacío si no existe.
3. **Usuario:** Indica su nivel de riesgo y sus objetivos financieros.
4. **Sistema:** Valida los datos y guarda una nueva versión con fecha.
5. **Sistema:** Notifica el cambio al comisionista asociado, si existe, y registra el evento.
6. **Comisionista:** Consulta el perfil de sus clientes al preparar propuestas (CU-04).

**Postcondiciones principales:** Perfil guardado con historial de versiones y disponible para el comisionista asociado.

**Caminos de excepción**

- 3a. Datos incompletos: el sistema pide completarlos.
- 6a. El comisionista consulta un cliente que no es suyo: el sistema niega el acceso y lo registra (RF-12).

---

## 7.27. CU-31: Liquidación de comisiones del comisionista

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-31: Liquidación de comisiones del comisionista |
| **Descripción general** | El sistema acumula por periodo las comisiones que corresponden a cada comisionista y el administrador registra su liquidación; el comisionista consulta lo causado y lo liquidado. |
| **Actores y entidades involucradas** | Administrador; Comisionista; Planificador (Scheduler); servicio de comisiones; proveedor de mensajería; servicio de auditoría. |
| **Precondiciones** | Existen órdenes ejecutadas con comisión dividida (RF-09) en el periodo. |

**Flujo normal de eventos**

1. **Sistema:** Al cerrar el periodo (por ejemplo, mensual), el planificador suma por comisionista la parte que le corresponde de cada orden ejecutada.
2. **Sistema:** Genera el reporte de comisiones por pagar, con el detalle por cliente y por orden.
3. **Administrador:** Revisa el reporte y lo aprueba.
4. **Administrador:** Registra la liquidación, con la fecha y la referencia del pago hecho fuera de la plataforma.
5. **Sistema:** Marca las comisiones como “Liquidadas”, registra el evento y notifica al comisionista.
6. **Comisionista:** Consulta lo causado y lo liquidado de sus clientes.

**Postcondiciones principales:** Comisiones causadas y liquidadas por comisionista y periodo, con trazabilidad.

**Caminos de excepción**

- 1a. La comisión cambió durante el periodo (CU-17): se usa la versión vigente al confirmarse cada orden.
- 3a. El administrador encuentra una diferencia: devuelve el reporte y el sistema lo recalcula.

---

## 7.28. CU-32: Alertas de fluctuaciones significativas

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-32: Alertas de fluctuaciones significativas |
| **Descripción general** | El motor de eventos del sistema detecta variaciones fuertes del precio de un activo y avisa a los usuarios afectados. |
| **Actores y entidades involucradas** | Planificador (Scheduler) / Motor de alertas; proveedor de mercado (Alpaca Market Data); proveedor de mensajería; servicio de notificaciones. |
| **Precondiciones** | Existe un umbral de fluctuación definido (parametrizable) y el mercado del activo está abierto. |

**Flujo normal de eventos**

1. **Sistema:** Monitorea el precio de los activos con posiciones u órdenes de los usuarios.
2. **Sistema:** Calcula la variación porcentual del precio en la ventana de tiempo definida.
3. **Sistema:** Si supera el umbral, identifica a los usuarios con posiciones u órdenes en ese activo.
4. **Sistema:** Envía la notificación por los canales y preferencias de cada usuario, con el precio y la variación.
5. **Sistema:** Registra la alerta para no repetirla durante un periodo de espera.
6. **Usuario:** Puede ejecutar una orden desde la notificación (CU-02 o CU-10).

**Postcondiciones principales:** Usuarios informados de la fluctuación y alerta registrada.

**Caminos de excepción**

- 1a. Falla el proveedor de datos: el sistema suspende la evaluación y registra la degradación.
- 4a. El usuario desactivó este tipo de alerta: no se le envía la notificación.
- 4b. El canal falla: el sistema usa el canal alterno.

---

## 7.29. CU-33: Envío del resumen diario de operaciones

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-33: Envío del resumen diario de operaciones |
| **Descripción general** | El sistema genera al cierre del día un resumen de las operaciones de cada usuario que lo activó y se lo envía. |
| **Actores y entidades involucradas** | Planificador (Scheduler); Inversionista; servicio de reportes; proveedor de mensajería. |
| **Precondiciones** | El usuario activó el resumen diario en su perfil (CU-14) y el mercado cerró. |

**Flujo normal de eventos**

1. **Sistema:** Al cierre del día de operación, el planificador dispara la generación de los resúmenes.
2. **Sistema:** Consolida por usuario las órdenes del día, las ejecuciones, las comisiones y el saldo final, a partir de los registros de auditoría.
3. **Sistema:** Genera el resumen y lo guarda como dato consolidado para reportes posteriores (CU-18).
4. **Sistema:** Lo envía por los canales elegidos por el usuario.
5. **Sistema:** Registra el envío en el panel de notificaciones (CU-36).

**Postcondiciones principales:** Resumen enviado y registrado, y datos consolidados disponibles para reportes.

**Caminos de excepción**

- 2a. Sin operaciones en el día: no se envía resumen.
- 4a. Falla el canal: el sistema reintenta y usa el canal alterno.

---

## 7.30. CU-34: Edición de datos personales e intereses

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-34: Edición de datos personales e intereses |
| **Descripción general** | El inversionista modifica sus datos personales, de contacto y sectores de interés después del registro. |
| **Actores y entidades involucradas** | Inversionista; broker (Alpaca); servicio de perfiles; proveedor de mensajería; servicio de auditoría. |
| **Precondiciones** | Usuario autenticado y “Activo”. |

**Flujo normal de eventos**

1. **Usuario:** Abre la sección de datos personales.
2. **Sistema:** Muestra los datos actuales.
3. **Usuario:** Modifica sus datos personales, de contacto o sus sectores de interés.
4. **Sistema:** Valida los valores.
5. **Sistema:** Si cambió un dato de identificación que exige el broker, solicita su actualización a Alpaca.
6. **Sistema:** Si cambió el correo o el teléfono, verifica el nuevo con un código (OTP) antes de aplicarlo.
7. **Sistema:** Guarda los cambios junto con la versión anterior, registra el evento y notifica por el canal anterior.

**Postcondiciones principales:** Datos actualizados, con historial de cambios y evento auditado.

**Caminos de excepción**

- 4a. Datos inválidos o correo ya registrado: el sistema rechaza el cambio e indica el error.
- 5a. El broker rechaza la actualización: no se aplica el cambio y se informa al usuario.
- 6a. Código incorrecto: el sistema permite reintentar o cancelar el cambio.

---

## 7.31. CU-35: Búsqueda y reporte de auditoría

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-35: Búsqueda y reporte de auditoría |
| **Descripción general** | El oficial de cumplimiento consulta el registro de auditoría con filtros y genera el reporte de auditoría. |
| **Actores y entidades involucradas** | Oficial de Cumplimiento / Legal; servicio de auditoría; servicio de logs. |
| **Precondiciones** | Usuario autenticado con rol de oficial de cumplimiento. |

**Flujo normal de eventos**

1. **Oficial:** Abre el módulo de auditoría.
2. **Oficial:** Aplica los filtros: usuario, periodo, activo, volumen, estado de la orden o comisionista.
3. **Sistema:** Consulta el registro de auditoría y muestra los resultados con fecha y hora, activo, volumen, precio, confirmaciones y estados.
4. **Oficial:** Selecciona una orden o un usuario para ver el detalle (CU-23).
5. **Oficial:** Solicita el reporte de auditoría.
6. **Sistema:** Genera el reporte con el resumen de actividad, la comparación con el promedio de la plataforma y las operaciones anómalas.
7. **Sistema:** Permite exportarlo (PDF o CSV) y registra quién lo generó y cuándo.

**Postcondiciones principales:** Reporte de auditoría generado, exportado y registrado.

**Caminos de excepción**

- 3a. Sin resultados: el sistema lo informa.
- 3b. Consulta muy grande: se procesa de forma asíncrona y se notifica cuando está listo.
- 3c. El clúster de logs no responde: el sistema consulta la fuente transaccional y marca el reporte como parcial.

---

## 7.32. CU-36: Consulta del panel de notificaciones

| Campo | Contenido |
|---|---|
| **ID / Título** | CU-36: Consulta del panel de notificaciones |
| **Descripción general** | El usuario consulta el historial y el estado de envío de sus notificaciones; el administrador y el oficial consultan las de todos los usuarios. |
| **Actores y entidades involucradas** | Inversionista (las propias); Administrador y Oficial de Cumplimiento (todas); servicio de notificaciones; proveedor de mensajería. |
| **Precondiciones** | Usuario autenticado. |

**Flujo normal de eventos**

1. **Usuario:** Abre el panel de notificaciones.
2. **Sistema:** Muestra las notificaciones permitidas según su rol.
3. **Usuario:** Filtra por periodo, tipo (orden, saldo, mercado, alerta o resumen), canal y estado (enviada, entregada o fallida).
4. **Sistema:** Muestra cada notificación con fecha y hora, canal, destinatario, estado y el evento que la originó.
5. **Usuario:** Selecciona una notificación fallida para ver el detalle y la causa.
6. **Administrador:** Puede reenviarla.

**Postcondiciones principales:** Estado de las notificaciones consultado, con evidencia disponible para auditoría.

**Caminos de excepción**

- 2a. Sin permiso: el sistema niega el acceso y lo registra.
- 4a. El proveedor no confirma la entrega: la notificación queda como “Enviada sin confirmación”.

---

# 8. Diagramas de Casos de Uso del Sistema

En esta sección se presentan los diagramas de casos de uso modelados para la plataforma Acciones UD, agrupados de acuerdo con el actor principal que interactúa con el sistema.

> **Nota:** los diagramas del PDF original son imágenes; aquí se conserva su título, su descripción y los casos de uso que contienen.

## 8.1. Casos de Uso Transversales (Todos los Roles)

*[Diagrama `uc Todos`: el actor genérico “Usuario” (generalizado por Inversionista, Comisionista, Administrador, Oficial de Cumplimiento y Junta Directiva) se asocia con CU-01 y CU-24.]*

**Figura 1:** Diagrama de casos de uso: Autenticación, MFA y gestión de credenciales (CU-01, CU-24).

## 8.2. Casos de Uso: Inversionista / Trader

*[Diagrama `uc Diagrama Casos de Uso`: el actor Inversionista se asocia con los paquetes “Operación bursátil” (CU-02, CU-03, CU-10, CU-11, CU-16, CU-22, CU-27) y “Cuenta y perfil” (CU-14, CU-25, CU-08 con «include» de CU-30, CU-34). El actor Inversionista Premium (generalización de Inversionista) se asocia con el paquete “Premium” (CU-07 con «extend» hacia CU-08, y CU-15). El Comisionista aparece como «actor secundario» de CU-25.]*

**Figura 2:** Diagrama de casos de uso: Inversionista (CU-02, CU-03, CU-07, CU-08, CU-10, CU-11, CU-14, CU-15, CU-16, CU-22, CU-25, CU-27, CU-30, CU-34).

## 8.3. Casos de Uso: Comisionista

*[Diagrama `uc CU - Comisionista`: el Comisionista se asocia con CU-04, CU-19 y CU-20; el Inversionista aparece como «actor secundario» en los tres.]*

**Figura 3:** Diagrama de casos de uso: Comisionista (CU-04, CU-19, CU-20).

## 8.4. Casos de Uso: Administrador

*[Diagrama `uc CU - Administrador`: paquete “Configuración de la plataforma” (CU-05, CU-17, CU-26) y paquete “Operación y finanzas” (CU-29, CU-31). El Inversionista es «actor secundario» de CU-05 y el Comisionista es actor de CU-31.]*

**Figura 4:** Diagrama de casos de uso: Administrador (CU-05, CU-17, CU-26, CU-29, CU-31).

## 8.5. Casos de Uso: Consulta y Seguimiento (Inversionista, Administrador, Oficial de Cumplimiento, Comisionista)

*[Diagrama `uc Consulta y Seguimiento`: paquete “Reportes y Trazabilidad” (CU-18 y CU-23, asociados a Comisionista, Inversionista y Oficial de Cumplimiento) y paquete “Notificaciones” (CU-36, asociado a Inversionista, Oficial de Cumplimiento y Administrador).]*

**Figura 5:** Diagrama de casos de uso: Consulta y Seguimiento (Inversionista, Administrador, Oficial de Cumplimiento, Comisionista) (CU-36).

## 8.6. Casos de Uso: Oficial de Cumplimiento / Auditor

*[Diagrama `uc CU - Oficial de cumplimiento`: el Oficial de Cumplimiento se asocia con CU-06, CU-21 y CU-35.]*

**Figura 6:** Diagrama de casos de uso: Oficial de Cumplimiento (CU-06, CU-21, CU-23, CU-35).

## 8.7. Casos de Uso: Junta Directiva

*[Diagrama `uc JuntaDirectiva`: la Junta Directiva se asocia con CU-09.]*

**Figura 7:** Diagrama de casos de uso: Junta Directiva (CU-09).

## 8.8. Casos de Uso: Planificador del Sistema (Scheduler)

*[Diagrama `uc Planificador`: paquete “Mercado y órdenes” (CU-12, CU-13, CU-32) y paquete “Conciliación y resúmenes” (CU-28, CU-33), todos asociados al Planificador.]*

**Figura 8:** Diagrama de casos de uso: Planificador / Scheduler (CU-12, CU-13, CU-28, CU-32, CU-33).

---

# 9. Matriz de Trazabilidad

La Tabla 8 relaciona cada requerimiento funcional con los casos de uso que lo cubren.

**Tabla 8: Matriz de trazabilidad: requerimientos funcionales vs. casos de uso.**

| ID | Requerimiento | Casos de uso |
|---|---|---|
| RF-01 | Registro de usuarios y onboarding | CU-08 |
| RF-02 | Apertura de cuenta en custodio | CU-08 |
| RF-03 | Autenticación multifactor (MFA) | CU-01, CU-08, CU-24 |
| RF-04 | Visualización de cotizaciones | CU-02, CU-10, CU-15, CU-27 |
| RF-05 | Creación de orden de compra | CU-02, CU-19 |
| RF-06 | Creación de orden de venta | CU-10, CU-19 |
| RF-07 | Cancelación de órdenes | CU-03 |
| RF-08 | Cálculo de comisiones | CU-02, CU-04, CU-10, CU-20 |
| RF-09 | División de comisiones con comisionista | CU-04, CU-19, CU-20 |
| RF-10 | Asociación de comisionista | CU-08, CU-25 |
| RF-11 | Propuesta y firma de órdenes delegadas | CU-04, CU-20 |
| RF-12 | Aislamiento de portafolios | CU-04, CU-16, CU-18, CU-19, CU-20, CU-23, CU-30, CU-31 |
| RF-13 | Encolamiento fuera de horario | CU-02, CU-10, CU-13 |
| RF-14 | Gestión de horarios de mercado | CU-05, CU-13 |
| RF-15 | Actualización de posiciones y portafolio | CU-02, CU-10, CU-12 |
| RF-16 | Suscripción Premium | CU-07 |
| RF-17 | Listas de seguimiento (Watchlist) | CU-15 |
| RF-18 | Notificaciones | CU-01, CU-02, CU-03, CU-05, CU-08, CU-10, CU-12, CU-13, CU-15, CU-32, CU-33, CU-36 |
| RF-19 | Auditoría y registro inmutable | CU-02, CU-03, CU-04, CU-05, CU-06, CU-08, CU-10, CU-12, CU-17, CU-19, CU-20, CU-21, CU-23, CU-26, CU-29, CU-34, CU-35 |
| RF-20 | Detección de inconsistencias y restricción | CU-06 |
| RF-21 | Dashboard ejecutivo | CU-09 |
| RF-22 | Reserva de activos y control de posición | CU-10, CU-11 |
| RF-23 | Órdenes Stop Loss y Take Profit | CU-11 |
| RF-24 | Ejecución automática de órdenes condicionales | CU-12 |
| RF-25 | Procesamiento de órdenes encoladas | CU-13 |
| RF-26 | Gestión de perfil y preferencias | CU-14 |
| RF-27 | Alertas de precio | CU-15 |
| RF-28 | Consulta de portafolio, saldo e historial | CU-16 |
| RF-29 | Parametrización de comisiones | CU-17 |
| RF-30 | Reportes por perfil | CU-18 |
| RF-31 | Revisión de órdenes por comisionista | CU-19 |
| RF-32 | Operación por mandato | CU-20 |
| RF-33 | Levantamiento de restricción | CU-21 |
| RF-34 | Resolución de órdenes “En Revisión” | CU-05 |
| RF-35 | Depósito y retiro de fondos | CU-22 |
| RF-36 | Gestión de la suscripción | CU-07 |
| RF-37 | Alertas sobre la Watchlist | CU-15 |
| RF-38 | Recuperación de acceso y cierre de sesión | CU-24 |
| RF-39 | Cambio o desvinculación de comisionista | CU-25 |
| RF-40 | Administración de usuarios internos y roles | CU-26 |
| RF-41 | Ejecución y cancelación parcial | CU-02, CU-03, CU-10, CU-12 |
| RF-42 | Histórico y estadísticas del activo | CU-27 |
| RF-43 | Autorización doble para órdenes grandes | CU-02, CU-10, CU-14 |
| RF-44 | Consulta de trazabilidad de orden | CU-23 |
| RF-45 | Notificación de apertura y cierre de mercados | CU-13 |
| RF-46 | Moneda única de operación (USD) | CU-02, CU-10 |
| RF-47 | Conciliación de saldos y posiciones | CU-28 |
| RF-48 | Bloqueo por restricción de cuenta | CU-02, CU-06, CU-10, CU-12, CU-21 |
| RF-49 | Prevención de órdenes duplicadas | CU-02, CU-10 |
| RF-50 | Catálogo de activos y horarios por mercado | CU-02, CU-05, CU-10, CU-13, CU-27 |
| RF-51 | Detección de patrones de manipulación | CU-06 |
| RF-52 | Monitoreo técnico y alarmas | CU-29 |
| RF-53 | Perfil de inversión | CU-04, CU-08, CU-30 |
| RF-54 | Liquidación de comisiones del comisionista | CU-31 |
| RF-55 | Alertas de fluctuaciones significativas | CU-32 |
| RF-56 | Resumen diario de operaciones | CU-33 |
| RF-57 | Edición de datos personales e intereses | CU-34 |
| RF-58 | Módulo de auditoría y reporte de auditoría | CU-06, CU-35 |
| RF-59 | Panel de notificaciones | CU-33, CU-36 |

---

# 10. Historias de Usuario

Las historias de usuario traducen los requerimientos funcionales y los casos de uso a unidades de trabajo para el backlog del equipo Scrum. Cada historia sigue el formato *Como [rol], quiero [acción], para [beneficio]*, incluye criterios de aceptación en formato Dado / Cuando / Entonces y se enlaza con sus casos de uso (CU) y requerimientos (RF).

Los criterios de aceptación cubren el flujo normal y los caminos de excepción más relevantes del caso de uso; el detalle completo está en la Sección 7.

La prioridad (Alta, Media o Baja) es una propuesta del equipo y debe validarse con el cliente en la planeación del primer sprint.

Las historias de los casos de apoyo CU-24, CU-25, CU-26, CU-27 y CU-28 se redactan con criterios claros y completos para guiar el desarrollo.

**Tabla 9: Resumen de historias de usuario.**

| ID | Historia | Rol | Casos de uso | Prioridad |
|---|---|---|---|---|
| HU-01 | Registro y apertura de cuenta en custodio | Inversionista | CU-08 | Alta |
| HU-02 | Inicio de sesión con MFA | Todos los roles | CU-01 | Alta |
| HU-03 | Recuperación de contraseña y cierre de sesión | Todos los roles | CU-24 | Media |
| HU-04 | Gestión de perfil y preferencias | Inversionista | CU-14 | Media |
| HU-05 | Edición de datos personales e intereses | Inversionista | CU-34 | Baja |
| HU-06 | Definición del perfil de inversión | Inversionista | CU-30 | Media |
| HU-07 | Suscripción a Premium | Inversionista | CU-07 | Media |
| HU-08 | Gestión de la suscripción | Inversionista Premium | CU-07 | Baja |
| HU-09 | Visualización de cotizaciones en tiempo real | Inversionista | CU-02, CU-10 | Alta |
| HU-10 | Consulta del histórico de un activo | Inversionista | CU-27 | Media |
| HU-11 | Watchlist y alertas de precio | Inversionista Premium | CU-15 | Media |
| HU-12 | Alertas de fluctuaciones significativas | Inversionista | CU-32 | Baja |
| HU-13 | Configuración de horarios de mercado | Administrador | CU-05 | Alta |
| HU-14 | Decisión sobre órdenes en revisión | Inversionista | CU-05 | Media |
| HU-15 | Procesamiento de órdenes encoladas en la apertura | Inversionista | CU-13 | Alta |
| HU-16 | Compra de acciones | Inversionista | CU-02 | Alta |
| HU-17 | Venta de acciones | Inversionista | CU-10 | Alta |
| HU-18 | Órdenes Stop Loss y Take Profit | Inversionista | CU-11 | Media |
| HU-19 | Ejecución automática de órdenes condicionales | Inversionista | CU-12 | Media |
| HU-20 | Cancelación de órdenes | Inversionista | CU-03 | Alta |
| HU-21 | Depósito y retiro de fondos | Inversionista | CU-22 | Alta |
| HU-22 | Consulta de portafolio y transacciones | Inversionista | CU-16 | Alta |
| HU-23 | Vinculación y cambio de comisionista | Inversionista | CU-25, CU-08 | Media |
| HU-24 | Propuesta y firma de órdenes | Comisionista | CU-04 | Media |
| HU-25 | Revisión y firma de órdenes de clientes | Comisionista | CU-19 | Media |
| HU-26 | Operación por mandato del cliente | Comisionista | CU-20 | Baja |
| HU-27 | Aislamiento de la cartera de clientes | Comisionista | CU-16, CU-23 | Alta |
| HU-28 | Liquidación de comisiones | Administrador | CU-31 | Baja |
| HU-29 | Detección y restricción de operaciones anómalas | Oficial de Cumplimiento | CU-06 | Alta |
| HU-30 | Levantamiento de restricción de usuario | Oficial de Cumplimiento | CU-21 | Media |
| HU-31 | Trazabilidad de una orden | Oficial, Inversionista, Comisionista | CU-23 | Alta |
| HU-32 | Búsqueda y reporte de auditoría | Oficial de Cumplimiento | CU-35 | Media |
| HU-33 | Parametrización de comisiones | Administrador | CU-17 | Alta |
| HU-34 | Administración de usuarios internos y roles | Administrador | CU-26 | Media |
| HU-35 | Dashboard ejecutivo | Junta Directiva | CU-09 | Baja |
| HU-36 | Reportes por perfil | Inversionista, Comisionista, Oficial | CU-18 | Media |
| HU-37 | Monitoreo técnico y alarmas | Administrador | CU-29 | Media |
| HU-38 | Conciliación de saldos con el broker | Administrador | CU-28 | Media |
| HU-39 | Panel de notificaciones | Inversionista, Administrador, Oficial | CU-36 | Media |
| HU-40 | Resumen diario de operaciones | Inversionista | CU-33 | Baja |

---

## 10.1. Cuenta y acceso

### HU-01: Registro y apertura de cuenta en custodio

**Historia:** Como persona interesada en invertir, quiero registrarme con mis datos personales, sectores de interés y perfil bursátil, para operar en la plataforma con una cuenta de custodia a mi nombre.

**Criterios de aceptación**

1. Dado que ingreso datos válidos y un correo no registrado, cuando verifico el código de confirmación, entonces el sistema crea mi usuario en estado “Activo”, solicita la cuenta al broker y guarda su identificador externo.
2. Dado que el correo ya está registrado o los datos son inválidos, cuando envío el formulario, entonces el sistema rechaza el registro e indica el error.
3. Dado que el broker falla al crear la cuenta, cuando termino el registro, entonces quedo en estado “Pendiente de cuenta en custodio” sin poder operar y el sistema reintenta la creación.
4. Dado que ya hay 100 usuarios registrados, cuando intento registrarme, entonces el sistema informa que no hay cupos disponibles y no crea el usuario.

**Trazabilidad:** Casos de uso: CU-08. Requerimientos: RF-01, RF-02, RF-10, RF-53. **Prioridad (propuesta):** Alta

### HU-02: Inicio de sesión con MFA

**Historia:** Como usuario registrado de cualquier rol, quiero iniciar sesión con mis credenciales y un código de un solo uso, para acceder de forma segura a las funciones de mi rol.

**Criterios de aceptación**

1. Dado que mis credenciales son correctas y mi usuario no está inactivo, cuando ingreso el código OTP vigente, entonces el sistema emite la sesión con mi rol, registra el acceso y me lleva a mi dashboard.
2. Dado que ingreso un código inválido o expirado tres veces, cuando intento una vez más, entonces el sistema bloquea la sesión temporalmente.
3. Dado que no recibo el código, cuando solicito reenviarlo, entonces el sistema lo reenvía después de 60 segundos o por el canal alterno.

**Trazabilidad:** Casos de uso: CU-01. Requerimientos: RF-03. **Prioridad (propuesta):** Alta

### HU-03: Recuperación de contraseña y cierre de sesión

**Historia:** Como usuario registrado de cualquier rol, quiero restablecer mi contraseña y cerrar mi sesión, para recuperar el acceso a mi cuenta y proteger mi sesión en equipos ajenos.

**Criterios de aceptación**

1. Dado que solicito recuperar mi contraseña, cuando ingreso mi correo, entonces el sistema envía un enlace de un solo uso y vigencia limitada sin revelar si el correo existe.
2. Dado que el enlace es válido y defino una contraseña que cumple la política, cuando valido el OTP, entonces el sistema invalida mis sesiones activas y me notifica.
3. Dado que cierro sesión, cuando confirmo la acción, entonces el sistema invalida mi token.

**Trazabilidad:** Casos de uso: CU-24. Requerimientos: RF-38. **Prioridad (propuesta):** Media

### HU-04: Gestión de perfil y preferencias

**Historia:** Como inversionista, quiero configurar mis notificaciones, la visualización del portafolio y mis parámetros de operación, para adaptar la plataforma a mi forma de operar.

**Criterios de aceptación**

1. Dado que modifico valores dentro de los rangos permitidos, cuando guardo los cambios, entonces el sistema los aplica de inmediato y registra el evento.
2. Dado que elijo una opción Premium sin suscripción vigente, cuando intento guardarla, entonces el sistema me ofrece contratar Premium.
3. Dado que cambio mi canal MFA, cuando guardo el cambio, entonces el sistema exige verificar un OTP en el nuevo canal.

**Trazabilidad:** Casos de uso: CU-14. Requerimientos: RF-26, RF-43. **Prioridad (propuesta):** Media

### HU-05: Edición de datos personales e intereses

**Historia:** Como inversionista, quiero actualizar mis datos personales, de contacto y mis sectores de interés, para mantener mi información vigente sin volver a registrarme.

**Criterios de aceptación**

1. Dado que cambio un dato que exige el broker, cuando guardo la modificación, entonces el sistema lo actualiza también en Alpaca y conserva la versión anterior.
2. Dado que cambio mi correo o teléfono, cuando guardo la modificación, entonces el sistema verifica el nuevo dato con un código antes de aplicarlo.
3. Dado que el broker rechaza la actualización, cuando guardo la modificación, entonces el sistema no aplica el cambio y me informa.

**Trazabilidad:** Casos de uso: CU-34. Requerimientos: RF-57. **Prioridad (propuesta):** Baja

### HU-06: Definición del perfil de inversión

**Historia:** Como inversionista, quiero registrar mi nivel de riesgo y mis objetivos financieros, para que mi comisionista los use para proponerme una estrategia adecuada.

**Criterios de aceptación**

1. Dado que ingreso mi nivel de riesgo y mis objetivos, cuando guardo el perfil, entonces el sistema guarda una nueva versión con fecha y notifica a mi comisionista, si tengo uno.
2. Dado que dejo datos incompletos, cuando intento guardar, entonces el sistema me pide completarlos.

**Trazabilidad:** Casos de uso: CU-30. Requerimientos: RF-53. **Prioridad (propuesta):** Media

### HU-07: Suscripción a Premium

**Historia:** Como inversionista, quiero contratar la membresía Premium mensual (USD $12) o anual (USD $120), para usar la Watchlist y las alertas de precio.

**Criterios de aceptación**

1. Dado que elijo un plan y el pago se confirma en Stripe, cuando el sistema recibe el webhook, entonces mi suscripción pasa a “Premium”, se genera la factura y se habilitan Watchlist y alertas.
2. Dado que el pago es rechazado, cuando el sistema recibe el webhook de error, entonces me avisa y mi cuenta se mantiene en estándar.
3. Dado que Stripe envía el mismo evento más de una vez, cuando el sistema lo recibe, entonces lo procesa una sola vez.

**Trazabilidad:** Casos de uso: CU-07. Requerimientos: RF-16. **Prioridad (propuesta):** Media

### HU-08: Gestión de la suscripción

**Historia:** Como inversionista Premium, quiero cambiar de plan o cancelar mi suscripción, para controlar lo que pago.

**Criterios de aceptación**

1. Dado que tengo una suscripción activa, cuando cancelo, entonces el sistema aplica la cancelación al final del periodo ya pagado y me notifica.
2. Dado que fallan los reintentos de un pago recurrente, cuando Stripe agota los intentos, entonces el sistema degrada mi cuenta a estándar, desactiva alertas y Watchlist, y me notifica.

**Trazabilidad:** Casos de uso: CU-07. Requerimientos: RF-36. **Prioridad (propuesta):** Baja

---

## 10.2. Mercado e información

### HU-09: Visualización de cotizaciones en tiempo real

**Historia:** Como inversionista, quiero ver en mi dashboard las cotizaciones de los activos de mis sectores de interés, para decidir con información actualizada.

**Criterios de aceptación**

1. Dado que tengo sectores de interés registrados, cuando abro el dashboard, entonces veo Bid, Ask, Spread, último precio, volumen y capitalización de los activos autorizados de NYSE y NASDAQ.
2. Dado que consulto un activo, cuando miro su cotización, entonces el sistema indica si su mercado está abierto o cerrado.
3. Dado que la cotización no está disponible, cuando abro el portafolio, entonces el sistema muestra el último precio conocido con su marca de hora.

**Trazabilidad:** Casos de uso: CU-02, CU-10, CU-15, CU-27. Requerimientos: RF-04. **Prioridad (propuesta):** Alta

### HU-10: Consulta del histórico de un activo

**Historia:** Como inversionista, quiero ver el comportamiento histórico de un activo en periodos seleccionables, para analizar su tendencia antes de operar.

**Criterios de aceptación**

1. Dado que selecciono un activo habilitado y un periodo, cuando consulto el histórico, entonces el sistema muestra velas, máximo, mínimo, volumen y capitalización.
2. Dado que el proveedor no está disponible, cuando consulto el histórico, entonces el sistema muestra los datos en caché con aviso de antigüedad.

**Trazabilidad:** Casos de uso: CU-27. Requerimientos: RF-42. **Prioridad (propuesta):** Media

### HU-11: Watchlist y alertas de precio

**Historia:** Como inversionista Premium, quiero administrar mi lista de seguimiento y definir alertas por encima o por debajo de un precio, para enterarme cuando un activo llegue al precio que me interesa.

**Criterios de aceptación**

1. Dado que tengo Premium vigente, cuando agrego un activo habilitado y defino una alerta con dirección y umbral, entonces el sistema guarda la regla y la evalúa contra los precios en tiempo real.
2. Dado que el precio cumple la condición, cuando se evalúa la regla, entonces recibo la notificación por mis canales y la alerta queda marcada como disparada.
3. Dado que no tengo Premium, cuando intento crear una alerta, entonces el sistema me ofrece contratar la suscripción.

**Trazabilidad:** Casos de uso: CU-15. Requerimientos: RF-17, RF-27, RF-37. **Prioridad (propuesta):** Media

### HU-12: Alertas de fluctuaciones significativas

**Historia:** Como inversionista con posiciones u órdenes abiertas, quiero recibir un aviso cuando el precio de un activo varía fuertemente, para reaccionar a tiempo ante cambios bruscos.

**Criterios de aceptación**

1. Dado que la variación del activo supera el umbral parametrizado en la ventana definida, cuando el sistema evalúa el precio, entonces recibo la notificación con el precio y la variación por mis canales.
2. Dado que desactivé este tipo de alerta, cuando ocurre la fluctuación, entonces no recibo la notificación.
3. Dado que ya recibí una alerta del mismo activo, cuando el precio sigue fluctuando, entonces el sistema no la repite durante el periodo de espera.

**Trazabilidad:** Casos de uso: CU-32. Requerimientos: RF-55. **Prioridad (propuesta):** Baja

### HU-13: Configuración de horarios de mercado

**Historia:** Como administrador, quiero ajustar apertura, cierre, feriados y contingencias de NYSE y NASDAQ, para que la plataforma opere según el calendario real de cada bolsa.

**Criterios de aceptación**

1. Dado que elijo una bolsa y defino una nueva ventana o un feriado válidos, cuando confirmo el cambio, entonces el sistema lo aplica, reprograma la apertura y el cierre, y notifica a los usuarios afectados.
2. Dado que el cierre es anterior a la apertura o las ventanas se solapan, cuando intento guardar, entonces el sistema rechaza el cambio y resalta el error.
3. Dado que el cambio afecta órdenes pendientes, cuando se aplica la nueva ventana, entonces esas órdenes pasan a “En Revisión”.

**Trazabilidad:** Casos de uso: CU-05. Requerimientos: RF-14, RF-34, RF-50. **Prioridad (propuesta):** Alta

### HU-14: Decisión sobre órdenes en revisión

**Historia:** Como inversionista con órdenes afectadas por un cambio de horario, quiero decidir si mantengo, re-encolo o cancelo mis órdenes, para no perder el control de mis fondos y posiciones.

**Criterios de aceptación**

1. Dado que mi orden es ejecutable con la nueva ventana, cuando el sistema la evalúa, entonces vuelve a “Pendiente”.
2. Dado que el mercado no operará ese día, cuando confirmo el reencolamiento, entonces la orden queda encolada para la siguiente apertura y se registra mi decisión.
3. Dado que no respondo antes del vencimiento o cancelo, cuando se cumple el plazo o cancelo, entonces la orden pasa a “Expirada” o “Cancelada” y se liberan las reservas.

**Trazabilidad:** Casos de uso: CU-05. Requerimientos: RF-34. **Prioridad (propuesta):** Media

### HU-15: Procesamiento de órdenes encoladas en la apertura

**Historia:** Como inversionista, quiero que mis órdenes encoladas se envíen cuando abra el mercado, para operar sin estar conectado en el instante de la apertura.

**Criterios de aceptación**

1. Dado que el mercado abre y tengo órdenes encoladas, cuando el planificador emite la apertura, entonces el sistema revalida cada orden en orden de llegada y envía las válidas al broker.
2. Dado que mi saldo o posición ya no alcanza, o estoy restringido, cuando se revalida la orden, entonces pasa a “Rechazada” o “Detenida” y se liberan las reservas, según el caso.
3. Dado que mi orden superó su vigencia, cuando abre el mercado, entonces pasa a “Expirada” y recibo la notificación del resultado.

**Trazabilidad:** Casos de uso: CU-13. Requerimientos: RF-13, RF-25, RF-45. **Prioridad (propuesta):** Alta

---

## 10.3. Operación bursátil

### HU-16: Compra de acciones

**Historia:** Como inversionista, quiero comprar acciones con una orden Market o Limit, viendo antes el total y la comisión, para invertir con certeza del costo y con mis fondos protegidos.

**Criterios de aceptación**

1. Dado que tengo saldo para el total más la comisión y el mercado está abierto, cuando reviso el desglose y confirmo, entonces el sistema crea la orden “Pendiente” con clave de idempotencia, reserva los fondos y la envía al broker.
2. Dado que el saldo es insuficiente, estoy restringido o superé mi límite diario, cuando intento confirmar, entonces el sistema no crea la orden e informa el motivo.
3. Dado que el mercado está cerrado, cuando confirmo, entonces el sistema pide confirmación expresa de encolamiento y la registra.
4. Dado que el total supera mi umbral de orden grande, cuando confirmo, entonces el sistema exige una autorización adicional con OTP.
5. Dado que la orden Market es aceptada, cuando el broker confirma la ejecución, entonces el sistema liquida el precio real y la comisión en USD, actualiza mi portafolio y me notifica en menos de 5 segundos.

**Trazabilidad:** Casos de uso: CU-02. Requerimientos: RF-05, RF-08, RF-13, RF-43, RF-46, RF-48, RF-49. **Prioridad (propuesta):** Alta

### HU-17: Venta de acciones

**Historia:** Como inversionista, quiero vender acciones de mi portafolio con una orden Market o Limit, para convertir mis posiciones en fondos.

**Criterios de aceptación**

1. Dado que tengo al menos una acción de la posición, cuando elijo una cantidad no mayor a la disponible y confirmo, entonces el sistema reserva las acciones y envía la orden.
2. Dado que la cantidad supera las acciones disponibles, cuando intento confirmar, entonces el sistema rechaza la orden e informa el máximo vendible (sin venta en corto).
3. Dado que la orden se ejecuta, cuando el broker confirma, entonces el sistema acredita el valor de venta menos la comisión y actualiza la posición.

**Trazabilidad:** Casos de uso: CU-10. Requerimientos: RF-06, RF-08, RF-22. **Prioridad (propuesta):** Alta

### HU-18: Órdenes Stop Loss y Take Profit

**Historia:** Como inversionista, quiero definir sobre una posición un precio de pérdida máxima o de ganancia objetivo, para vender automáticamente sin vigilar el mercado.

**Criterios de aceptación**

1. Dado que tengo acciones disponibles de la posición, cuando defino cantidad y un precio de activación coherente, entonces el sistema reserva las acciones y deja la orden “Pendiente” monitoreada.
2. Dado que el Stop Loss está por encima, o el Take Profit por debajo, del precio actual, cuando intento confirmar, entonces el sistema rechaza la orden e indica el rango válido.
3. Dado que las acciones están insuficientes o ya reservadas, cuando intento confirmar, entonces el sistema informa la cantidad disponible.

**Trazabilidad:** Casos de uso: CU-11. Requerimientos: RF-23, RF-22. **Prioridad (propuesta):** Media

### HU-19: Ejecución automática de órdenes condicionales

**Historia:** Como inversionista, quiero que mis órdenes Limit, Stop Loss y Take Profit se ejecuten solas al cumplirse su condición, para no depender de estar frente a la pantalla.

**Criterios de aceptación**

1. Dado que el mercado está abierto y el precio cumple la condición, cuando el sistema la detecta, entonces revalida mi estado y mis reservas, envía la orden, liquida, actualiza mi portafolio y me notifica.
2. Dado que estoy restringido, cuando se cumple la condición, entonces la orden pasa a “Detenida” y no se envía.
3. Dado que el broker rechaza o falla, cuando se envía la orden, entonces pasa a “Rechazada” o “Fallida” y se liberan las reservas.
4. Dado que la ejecución es parcial, cuando el broker confirma una parte, entonces se liquida lo ejecutado y la orden sigue “En Ejecución”.

**Trazabilidad:** Casos de uso: CU-12. Requerimientos: RF-24, RF-15, RF-41. **Prioridad (propuesta):** Media

### HU-20: Cancelación de órdenes

**Historia:** Como inversionista, quiero cancelar una orden que aún no se ejecutó totalmente, para recuperar los fondos o acciones reservados.

**Criterios de aceptación**

1. Dado que mi orden está “Pendiente”, “Enviada” o “En Ejecución”, cuando la cancelo, entonces el sistema consulta al broker, cambia el estado a “Cancelada”, libera las reservas y me confirma.
2. Dado que la orden ya se ejecutó por completo, cuando intento cancelar, entonces el sistema informa que no es posible y actualiza la orden a “Ejecutada”.
3. Dado que la orden se ejecutó parcialmente, cuando la cancelo, entonces se cancela solo el remanente y la comisión se cobra sobre lo ejecutado.

**Trazabilidad:** Casos de uso: CU-03. Requerimientos: RF-07, RF-41. **Prioridad (propuesta):** Alta

### HU-21: Depósito y retiro de fondos

**Historia:** Como inversionista, quiero depositar y retirar dinero de mi cuenta de custodio, para tener fondos para operar y disponer de mis ganancias.

**Criterios de aceptación**

1. Dado que indico un monto válido y, para retiros, mi saldo disponible sin reservas lo cubre, cuando confirmo con un OTP, entonces el sistema solicita la operación al broker y, con su confirmación, actualiza mi saldo y el libro de movimientos.
2. Dado que el broker rechaza o la transferencia falla, cuando se procesa la solicitud, entonces el sistema no modifica mi saldo, me informa y registra el evento.
3. Dado que estoy en “Operaciones Restringidas”, cuando intento retirar, entonces el sistema bloquea el retiro.

**Trazabilidad:** Casos de uso: CU-22. Requerimientos: RF-35. **Prioridad (propuesta):** Alta

### HU-22: Consulta de portafolio y transacciones

**Historia:** Como inversionista, quiero ver mis posiciones, mi saldo y el historial de transacciones con el desglose de comisiones, para conocer mi situación financiera en la plataforma.

**Criterios de aceptación**

1. Dado que tengo posiciones, cuando abro mi portafolio, entonces veo cantidad, precio de compra, valor actual, ganancia o pérdida y porcentaje, y el saldo disponible y reservado según mis preferencias.
2. Dado que filtro el historial por periodo, activo o tipo, cuando aplico el filtro, entonces veo cada transacción con la comisión de la plataforma y la del comisionista, si aplica.
3. Dado que no tengo posiciones, cuando abro mi portafolio, entonces veo el portafolio vacío y mi saldo.

**Trazabilidad:** Casos de uso: CU-16. Requerimientos: RF-28, RF-15. **Prioridad (propuesta):** Alta

---

## 10.4. Comisionistas

### HU-23: Vinculación y cambio de comisionista

**Historia:** Como inversionista, quiero elegir, cambiar o desvincular a mi comisionista certificado, para recibir asesoría y poder cambiar de asesor cuando lo decida.

**Criterios de aceptación**

1. Dado que elijo un comisionista certificado al registrarme o desde mi perfil, cuando confirmo, entonces el sistema crea la vinculación y le da acceso solo a mi información.
2. Dado que desvinculo o cambio de comisionista, cuando confirmo, entonces el sistema me pide decidir el destino de las órdenes pendientes, el comisionista anterior pierde el acceso de inmediato y se notifica a ambos.
3. Dado que el comisionista elegido no está disponible, cuando intento vincularlo, entonces el sistema me informa y me permite elegir otro.

**Trazabilidad:** Casos de uso: CU-25, CU-08. Requerimientos: RF-10, RF-39. **Prioridad (propuesta):** Media

### HU-24: Propuesta y firma de órdenes

**Historia:** Como comisionista, quiero armar propuestas de inversión para mis clientes y firmarlas tras su aprobación, para ejecutar estrategias acordadas con el cliente de forma trazable.

**Criterios de aceptación**

1. Dado que tengo una relación activa con el cliente, cuando armo una propuesta con una o más órdenes, entonces el sistema valida fondos y mercado, calcula la comisión con el reparto 60/40 y la envía al cliente.
2. Dado que el cliente aprueba la propuesta y yo ingreso mi firma, cuando confirmo, entonces las órdenes pasan a “Firmada por Comisionista”, se registra quién propuso, aprobó y firmó, y se envían al broker.
3. Dado que el cliente rechaza o no responde en el plazo, cuando se cumple el plazo, entonces la orden pasa a “Rechazada” o la propuesta a “Expirada”.

**Trazabilidad:** Casos de uso: CU-04. Requerimientos: RF-11, RF-09, RF-12. **Prioridad (propuesta):** Media

### HU-25: Revisión y firma de órdenes de clientes

**Historia:** Como comisionista, quiero revisar las órdenes que mis clientes confirman antes de que lleguen al mercado, para aprobarlas con criterio profesional o rechazarlas con justificación.

**Criterios de aceptación**

1. Dado que un cliente mío confirmó una orden pendiente de revisión, cuando la apruebo y firmo con mi credencial, entonces la orden pasa a “Firmada por Comisionista”, se registra la firma y se envía al broker.
2. Dado que rechazo la orden, cuando indico la justificación, entonces la orden pasa a “Rechazada”, se liberan las reservas y se notifica al cliente.
3. Dado que no respondo en el plazo, cuando se cumple el plazo, entonces la orden pasa a “Expirada” y se libera la reserva.

**Trazabilidad:** Casos de uso: CU-19. Requerimientos: RF-31, RF-09. **Prioridad (propuesta):** Media

### HU-26: Operación por mandato del cliente

**Historia:** Como comisionista, quiero generar órdenes a nombre de un cliente que me autorizó, para aprovechar oportunidades del mercado dentro de los límites acordados.

**Criterios de aceptación**

1. Dado que el cliente tiene un mandato vigente, cuando creo y firmo una orden dentro de sus límites, entonces el sistema la envía, registra que fue creada bajo mandato y notifica de inmediato al cliente.
2. Dado que el mandato está revocado o vencido, cuando intento operar, entonces el sistema niega la operación y pide una propuesta con aprobación.
3. Dado que la orden excede los límites del mandato, cuando intento firmarla, entonces el sistema la rechaza o exige la aprobación del cliente.

**Trazabilidad:** Casos de uso: CU-20. Requerimientos: RF-32. **Prioridad (propuesta):** Baja

### HU-27: Aislamiento de la cartera de clientes

**Historia:** Como comisionista, quiero ver únicamente las órdenes y portafolios de mis clientes, para cumplir la privacidad de la información de los demás inversionistas.

**Criterios de aceptación**

1. Dado que consulto un cliente asociado a mí, cuando abro su portafolio u órdenes, entonces el sistema muestra la información.
2. Dado que consulto un cliente que no es mío, cuando intento abrirlo, entonces el sistema niega el acceso y registra el intento.

**Trazabilidad:** Casos de uso: CU-16, CU-23, CU-30. Requerimientos: RF-12. **Prioridad (propuesta):** Alta

### HU-28: Liquidación de comisiones

**Historia:** Como administrador, quiero revisar y registrar la liquidación de las comisiones de cada comisionista por periodo, para llevar el control de lo causado y lo pagado.

**Criterios de aceptación**

1. Dado que cierra el periodo, cuando el planificador acumula lo ejecutado, entonces el sistema genera el reporte de comisiones por pagar con detalle por cliente y orden.
2. Dado que apruebo el reporte y registro la fecha y la referencia del pago externo, cuando confirmo, entonces las comisiones quedan “Liquidadas” y se notifica al comisionista.
3. Dado que encuentro una diferencia, cuando devuelvo el reporte, entonces el sistema lo recalcula.

**Trazabilidad:** Casos de uso: CU-31. Requerimientos: RF-54. **Prioridad (propuesta):** Baja

---

## 10.5. Cumplimiento y auditoría

### HU-29: Detección y restricción de operaciones anómalas

**Historia:** Como oficial de cumplimiento, quiero que el sistema detecte y restrinja automáticamente a usuarios con actividad atípica, para prevenir el fraude y la manipulación del mercado.

**Criterios de aceptación**

1. Dado que un usuario supera el umbral de volumen o presenta un patrón de spoofing o wash trading, cuando el sistema lo detecta, entonces lo pasa a “Operaciones Restringidas”, bloquea nuevas órdenes, detiene las pendientes y me alerta.
2. Dado que reviso un usuario sospechoso en una revisión periódica, cuando lo restrinjo manualmente, entonces el flujo continúa igual que con la detección automática.
3. Dado que filtro por usuario, periodo y volumen, cuando abro el módulo de auditoría, entonces veo su historial y su comparación con el promedio de la plataforma.

**Trazabilidad:** Casos de uso: CU-06. Requerimientos: RF-20, RF-48, RF-51. **Prioridad (propuesta):** Alta

### HU-30: Levantamiento de restricción de usuario

**Historia:** Como oficial de cumplimiento, quiero levantar la restricción de un usuario al concluir la investigación, para habilitarlo de nuevo cuando su actividad es lícita.

**Criterios de aceptación**

1. Dado que existe un caso abierto y registro la justificación, cuando levanto la restricción, entonces el usuario vuelve a “Activo” y el sistema procesa sus órdenes “Detenidas” según mi decisión.
2. Dado que la investigación continúa, cuando reviso el caso, entonces la restricción se mantiene y se registran las notas.
3. Dado que se confirma la infracción, cuando cierro el caso, entonces el caso se escala según el procedimiento interno.

**Trazabilidad:** Casos de uso: CU-21. Requerimientos: RF-33, RF-48. **Prioridad (propuesta):** Media

### HU-31: Trazabilidad de una orden

**Historia:** Como oficial de cumplimiento, inversionista o comisionista, quiero reconstruir el ciclo de vida completo de una orden, para auditar, resolver conflictos y contar con evidencia de no repudio.

**Criterios de aceptación**

1. Dado que tengo permiso sobre la orden, cuando la busco, entonces veo quién la creó, validó y firmó, el encolamiento, el envío, cada cambio de estado, las ejecuciones, las comisiones y las condiciones de mercado.
2. Dado que no tengo permiso, cuando intento consultarla, entonces el sistema niega el acceso y registra el intento.
3. Dado que el clúster de logs no responde, cuando consulto la traza, entonces el sistema usa la fuente transaccional y la marca como parcial.

**Trazabilidad:** Casos de uso: CU-23. Requerimientos: RF-44, RF-19, RF-12. **Prioridad (propuesta):** Alta

### HU-32: Búsqueda y reporte de auditoría

**Historia:** Como oficial de cumplimiento, quiero consultar el registro de auditoría con filtros y generar el reporte de auditoría, para revisar la actividad y entregar evidencia regulatoria.

**Criterios de aceptación**

1. Dado que aplico filtros por usuario, periodo, activo, volumen, estado o comisionista, cuando consulto, entonces el sistema muestra los resultados con fecha y hora, activo, volumen, precio y estado.
2. Dado que solicito el reporte, cuando lo genero, entonces incluye resumen de actividad, comparación con el promedio y operaciones anómalas, exportable a PDF o CSV.
3. Dado que la consulta es muy grande, cuando la ejecuto, entonces se procesa de forma asíncrona y se me notifica al terminar.

**Trazabilidad:** Casos de uso: CU-35. Requerimientos: RF-58, RF-19. **Prioridad (propuesta):** Media

---

## 10.6. Administración y gestión del negocio

### HU-33: Parametrización de comisiones

**Historia:** Como administrador, quiero modificar el porcentaje de comisión y el reparto entre la plataforma y el comisionista, para ajustar el modelo de ingresos sin desplegar de nuevo.

**Criterios de aceptación**

1. Dado que ingreso un porcentaje válido, un reparto que suma 100 % y una fecha de vigencia, cuando confirmo, entonces el sistema guarda una nueva versión, la aplica solo a órdenes futuras y comunica la tarifa a los usuarios.
2. Dado que los valores son inválidos, cuando intento guardar, entonces el sistema rechaza el cambio e indica el error.
3. Dado que una orden ya fue confirmada, cuando cambia la tarifa, entonces la orden conserva la comisión informada al usuario.

**Trazabilidad:** Casos de uso: CU-17. Requerimientos: RF-29, RF-08, RF-09. **Prioridad (propuesta):** Alta

### HU-34: Administración de usuarios internos y roles

**Historia:** Como administrador, quiero crear, activar, desactivar y cambiar el rol de comisionistas, oficiales, directivos y administradores, para controlar quién opera con privilegios internos.

**Criterios de aceptación**

1. Dado que el correo no está duplicado y, para comisionistas, la certificación es válida, cuando creo el usuario, entonces el sistema exige configurar el MFA, envía la invitación y audita la acción.
2. Dado que modifico el rol o estado de un colaborador interno, cuando guardo los cambios, entonces el sistema actualiza sus permisos de acceso y revoca las sesiones activas en caso de desactivación.
3. Dado que intento desactivar al último administrador, cuando confirmo, entonces el sistema lo impide y muestra mensaje de advertencia.

**Trazabilidad:** Casos de uso: CU-26. Requerimientos: RF-40. **Prioridad (propuesta):** Media

### HU-35: Dashboard ejecutivo

**Historia:** Como miembro de la Junta Directiva, quiero consultar los indicadores de usuarios, transacciones e ingresos de un periodo, para tomar decisiones sobre el negocio.

**Criterios de aceptación**

1. Dado que elijo un periodo, por ejemplo el último trimestre, cuando abro el dashboard, entonces veo usuarios activos y registrados, volumen, comisiones por fuente y mercado, crecimiento por interés y segmentación por tipo de usuario.
2. Dado que no hay datos en el periodo, cuando consulto, entonces el sistema informa que no hay información.
3. Dado que no tengo permiso, cuando intento ingresar, entonces el sistema niega el acceso y registra el intento.

**Trazabilidad:** Casos de uso: CU-09. Requerimientos: RF-21. **Prioridad (propuesta):** Baja

### HU-36: Reportes por perfil

**Historia:** Como inversionista, comisionista u oficial de cumplimiento, quiero generar reportes según mi perfil, por demanda o automáticos, para revisar mi actividad y mis resultados en un periodo.

**Criterios de aceptación**

1. Dado que elijo el tipo de reporte, el periodo y los filtros, cuando lo genero, entonces el sistema lo muestra, permite exportarlo a PDF o CSV y registra la generación.
2. Dado que activé el reporte mensual, cuando llega el cierre del mes, entonces el planificador lo genera y me lo notifica.
3. Dado que no tengo permiso sobre los datos pedidos, cuando intento generarlo, entonces el sistema niega el acceso y lo registra.

**Trazabilidad:** Casos de uso: CU-18. Requerimientos: RF-30, RF-12. **Prioridad (propuesta):** Media

### HU-37: Monitoreo técnico y alarmas

**Historia:** Como administrador, quiero recibir alarmas ante accesos no autorizados, errores críticos o respuestas lentas, para atender los problemas técnicos antes de que afecten a los usuarios.

**Criterios de aceptación**

1. Dado que se cumple una regla de alarma (accesos no autorizados repetidos, tasa de errores o respuesta mayor a 2 segundos), cuando el sistema la evalúa, entonces crea la alarma con su severidad y me notifica.
2. Dado que atiendo una alarma, cuando registro la acción tomada, entonces el sistema la marca como resuelta y conserva el registro.
3. Dado que el servicio de logs no responde, cuando se generan eventos, entonces el sistema los guarda en un búfer local y reintenta.

**Trazabilidad:** Casos de uso: CU-29. Requerimientos: RF-52. **Prioridad (propuesta):** Media

### HU-38: Conciliación de saldos con el broker

**Historia:** Como administrador, quiero que el sistema compare periódicamente los saldos y posiciones locales con los del broker, para detectar y corregir discrepancias.

**Criterios de aceptación**

1. Dado que el planificador ejecuta la conciliación, cuando hay diferencias, entonces el sistema las registra en una bitácora y genera una alerta al administrador y al oficial.
2. Dado que se detecta una discrepancia no automática, cuando reviso la discrepancia reportada, entonces el ajuste de saldo o posición solo se aplica tras mi aprobación explícita y queda auditado.
3. Dado que el broker no responde, cuando se ejecuta la conciliación, entonces el sistema reintenta y alerta si persiste.

**Trazabilidad:** Casos de uso: CU-28. Requerimientos: RF-47. **Prioridad (propuesta):** Media

### HU-39: Panel de notificaciones

**Historia:** Como inversionista, administrador u oficial de cumplimiento, quiero consultar el historial y el estado de envío de las notificaciones, para verificar que los avisos llegaron y reenviar los que fallaron.

**Criterios de aceptación**

1. Dado que abro el panel, cuando filtro por periodo, tipo, canal o estado, entonces veo solo las notificaciones permitidas para mi rol, con canal, destinatario, estado y evento de origen.
2. Dado que una notificación está fallida y soy administrador, cuando la selecciono, entonces veo la causa y puedo reenviarla.
3. Dado que el proveedor no confirma la entrega, cuando se consulta el estado, entonces la notificación queda como “Enviada sin confirmación”.

**Trazabilidad:** Casos de uso: CU-36. Requerimientos: RF-59, RF-18. **Prioridad (propuesta):** Media

### HU-40: Resumen diario de operaciones

**Historia:** Como inversionista, quiero recibir al cierre del día un resumen de mis órdenes, ejecuciones, comisiones y saldo, para revisar mi jornada sin entrar a la plataforma.

**Criterios de aceptación**

1. Dado que activé el resumen diario y tuve operaciones, cuando cierra el mercado, entonces recibo el resumen por mis canales y queda guardado como dato consolidado.
2. Dado que no tuve operaciones en el día, cuando cierra el mercado, entonces no se envía resumen.
3. Dado que falla el canal, cuando se envía el resumen, entonces el sistema reintenta y usa el canal alterno.

**Trazabilidad:** Casos de uso: CU-33. Requerimientos: RF-56. **Prioridad (propuesta):** Baja
