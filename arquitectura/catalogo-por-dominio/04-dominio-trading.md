# 4. Dominio Trading

*Acciones UD — Catálogo de Arquitectura · Documento 04 · Versión 1.0*

El dominio Trading concentra el dinero y las órdenes: creación, ejecución en el broker, portafolio, fondos y comisiones. Agrupa tres microservicios:

| ID | Microservicio | Sección |
|---|---|---|
| ms04 | Órdenes | 4.1 |
| ms05 | Ejecución | 4.2 |
| ms06 | Portafolio y Fondos | 4.3 |

---

## 4.1 ms04 — Órdenes

| Campo | Valor |
|---|---|
| Dominio | Trading |
| Lenguaje recomendado | Java ≈ C# |
| Requerimientos relacionados (preliminar) | RF-20, RF-24 a RF-28, RF-30 a RF-35, RF-37, RF-38 |

### 4.1.1 Propósito

Es el núcleo del negocio: recibe, valida y gobierna el ciclo de vida de cada orden, orquesta la saga de compra y venta, y deja la trazabilidad de cada transición.

### 4.1.2 Funcionalidades

- Creación de órdenes de compra y venta: Market, Limit, Stop Loss y Take Profit.
- Previsualización: total, comisión y resultado de las validaciones antes de confirmar.
- Cadena de validación: mercado abierto, usuario no restringido, límite diario, fondos o acciones suficientes (ms06) y doble autorización para órdenes grandes.
- Confirmación explícita del usuario y, para órdenes grandes, segunda autorización.
- Máquina de estados: Pendiente, Enviada, Firmada por Comisionista, En Ejecución, Cancelada, Rechazada, Expirada, En Revisión, Fallida y Detenida; historial de transiciones con actor y hora.
- Orquestación de la saga: reservar saldo, enviar a ejecución, y confirmar o compensar (liberar la reserva).
- Encolado fuera de horario con confirmación del usuario y liberación al recibir `MercadoAbierto`.
- Cancelación de órdenes pendientes, validando con ms05 que el broker no las haya procesado.
- Paso automático a *En Revisión* ante `HorarioMercadoCambiado`.
- Expiración de órdenes según su vigencia.
- Recepción de órdenes firmadas por comisionista (`OrdenFirmada` de ms12).
- Historial de órdenes con filtros y outbox transaccional para todos sus eventos.

### 4.1.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/ordenes/previsualizar` | Calcula total, comisión y validaciones sin crear la orden. |
| POST | `/ordenes` | Crea la orden; si el mercado está cerrado exige la confirmación de encolado. |
| GET | `/ordenes` | Historial con filtros (estado, ticker, fechas). |
| GET | `/ordenes/pendientes` | Órdenes pendientes y encoladas. |
| GET | `/ordenes/{id}` | Detalle de la orden y su ejecución. |
| GET | `/ordenes/{id}/estados` | Historial de transiciones (quién, cuándo y por qué). |
| POST | `/ordenes/{id}/autorizar` | Segunda autorización de una orden grande. |
| POST | `/ordenes/{id}/cancelar` | Cancela la orden si el mercado todavía no la procesó. |

### 4.1.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db01 · `bd_ordenes`: órdenes, transiciones, encoladas, outbox, inbox. |
| Almacenamiento | db02 · lecturas del historial. |
| Publica | `OrdenCreada`, `OrdenLista`, `OrdenEstadoCambiado`, `OrdenCancelada`. |
| Consume | `OrdenEjecutada` y `OrdenRechazada` (ms05); `MercadoAbierto` y `HorarioMercadoCambiado` (ms02); `OrdenFirmada` (ms12); `UsuarioEstadoCambiado` (ms01). |

### 4.1.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Java (empate con C#; Kotlin es igualmente válido sobre la JVM) | Es el servicio con el dominio más rico y las reglas más críticas. El tipado fuerte permite modelar el agregado *Orden* y objetos de valor como *Dinero* (con `BigDecimal`) para que una regla inválida no compile. Spring maneja transacciones ACID de forma madura, Spring Statemachine modela los diez estados y sus transiciones, y el ecosistema tiene patrones probados de outbox y sagas sobre RabbitMQ. |
| 2 | C# (empate con Java) | C# tiene el tipo `decimal` nativo en base 10, ideal para dinero, y MassTransit incluye la máquina de estados de saga y el transactional outbox para RabbitMQ: probablemente es la pila que exige menos código propio para este servicio. Queda en segundo lugar solo por empate. |
| 3 | Go | Rendimiento alto y despliegue simple. No es la mejor opción porque modelar un dominio rico, la máquina de estados y la saga requiere más código manual, y no tiene tipo decimal nativo (se usa `shopspring/decimal`). |

### 4.1.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Agregado con invariantes (DDD) | Las reglas de compra y venta y las transiciones válidas viven en un solo objeto; ningún otro servicio puede dejar una orden en un estado imposible. |
| Arquitectura hexagonal (inversión de dependencias) | El dominio se prueba sin RabbitMQ, sin base de datos y sin Alpaca. |
| Fallar rápido | La cadena de validación rechaza antes de reservar saldo o enviar al broker. |
| Abierto/cerrado (filtros de validación) | Agregar una regla nueva (por ejemplo, una restricción del cliente) consiste en agregar un filtro, no en modificar los existentes. |
| Consistencia local y outbox | El evento sale si y solo si la orden se guardó: no hay órdenes sin evento ni eventos sin orden. |
| Saga con compensación | Si la ejecución falla, la reserva de saldo se libera de forma automática y trazable. |
| Trazabilidad por diseño | Cada transición guarda actor, hora y motivo; alimenta RF-68 y el no repudio. |

---

## 4.2 ms05 — Ejecución

| Campo | Valor |
|---|---|
| Dominio | Trading |
| Lenguaje recomendado | Python |
| Requerimientos relacionados (preliminar) | RF-05, RF-36; soporta RF-30, RF-31 y RF-34 |

### 4.2.1 Propósito

Es la única pieza del sistema que se comunica con el broker. Crea las cuentas de los usuarios en Alpaca, envía las órdenes, recibe sus ejecuciones y traduce todo al modelo interno.

### 4.2.2 Funcionalidades

- Creación de la cuenta del usuario en Alpaca al recibir `UsuarioRegistrado` y almacenamiento del mapeo usuario–cuenta.
- Envío de órdenes con un identificador de cliente igual al identificador interno (idempotencia ante reintentos).
- Uso de los tipos de orden nativos del broker cuando están soportados (limit, stop), en lugar de dispararlos internamente.
- Consumo del flujo de eventos del broker: ejecución parcial, total, rechazo y cancelación.
- Traducción de los estados del broker a los estados internos definidos en el enunciado.
- Cancelación en el broker y consulta de estado para validar cancelaciones.
- Reintentos con espera exponencial, respetando el límite de peticiones del broker.
- Conciliación periódica entre las órdenes abiertas internas y las del broker.

### 4.2.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/interno/ordenes/{id}/estado-externo` | Estado de la orden en el broker (lo usa ms04 antes de cancelar). |
| POST | `/interno/ordenes/{id}/cancelar` | Solicita la cancelación en el broker. |
| GET | `/interno/cuentas/{usuarioId}` | Estado de la cuenta del usuario en el broker. |
| POST | `/admin/conciliacion` | Dispara una conciliación manual. |
| GET | `/admin/broker/estado` | Salud de la conexión con el broker. |

### 4.2.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db01 · `bd_ejecucion`: mapeo de cuentas y de órdenes (identificador interno e identificador externo), registro de llamadas, inbox. |
| Publica | `OrdenEjecutada`, `OrdenEjecucionParcial`, `OrdenRechazada`, `CuentaBrokerCreada`. |
| Consume | `OrdenLista` (ms04); `UsuarioRegistrado` (ms01). |
| Integraciones | ext01 Alpaca Broker API. |

### 4.2.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Python | `alpaca-py` es el SDK oficial más completo y mantenido de Alpaca: en un solo paquete incluye Trading, Market Data y Broker API, que es la API que permite crear cuentas para usuarios finales (lo que pide el enunciado), además del streaming de eventos. El servicio es casi todo I/O (llamadas HTTP y un flujo de eventos), por lo que el menor rendimiento de Python no es limitante, y contar con el SDK oficial reduce el riesgo de interpretar mal la API del broker. |
| 2 | Go | SDK oficial de Alpaca en Go y concurrencia excelente para el flujo de eventos y un pool de trabajadores. No es la mejor opción porque debe verificarse que el SDK cubra la Broker API; de lo contrario, esos endpoints requieren un cliente HTTP propio. |
| 3 | C# | SDK oficial de Alpaca para .NET (`Alpaca.Markets`) y tipado fuerte. Aplica la misma salvedad que en Go: verificar la cobertura de la Broker API. |

### 4.2.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Capa anticorrupción | Ningún otro servicio conoce el modelo ni los estados del broker; si Alpaca cambia, solo cambia ms05. |
| Puerto/adaptador (`BrokerEjecucion`) | Permite cambiar de broker o usar un broker simulado en las pruebas. |
| Idempotencia | El identificador de cliente igual al identificador interno evita órdenes duplicadas cuando hay reintentos. |
| Aislamiento de fallos (bulkhead) | Si el broker no responde, las órdenes esperan en su cola sin afectar al resto del sistema. |
| Conciliación | Detecta y corrige diferencias entre el estado que registra el sistema y el que registra el broker. |

### 4.2.7 Observaciones

Para crear cuentas por usuario se requiere la Broker API de Alpaca (con entorno sandbox), no la Trading API, que opera una sola cuenta propia.

---

## 4.3 ms06 — Portafolio y Fondos

| Campo | Valor |
|---|---|
| Dominio | Trading |
| Lenguaje recomendado | Java ≈ C# |
| Requerimientos relacionados (preliminar) | RF-26 (validación de fondos), RF-29, RF-39 a RF-49 |

### 4.3.1 Propósito

Es el libro contable del usuario: posiciones, saldo disponible y reservado, movimientos, comisiones y ganancias o pérdidas. Incluye como módulo interno el cálculo de comisiones, que en versiones anteriores era un servicio independiente.

### 4.3.2 Funcionalidades

- Posiciones por usuario: cantidad, precio promedio de compra y valor actual (con la cotización de db04).
- Saldo disponible, reservado y total.
- Reserva y liberación de saldo, invocadas de forma síncrona por la saga de ms04.
- Validación de fondos suficientes (compra) y de acciones suficientes (venta).
- Libro de movimientos inmutable: compra, venta, comisión, reserva y liberación.
- Cálculo de comisión: porcentaje parametrizable por mercado (2 % por defecto) sobre precio por cantidad.
- División parametrizable cuando interviene un comisionista (60 % Acciones UD, 40 % comisionista) con redondeo a 2 decimales.
- Previsualización de la comisión para ms04 y desglose por transacción para el usuario.
- Liquidación de comisiones por comisionista.
- Ganancias y pérdidas realizadas y no realizadas por periodo.
- Conciliación del saldo interno con la cuenta del broker.

### 4.3.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/portafolio` | Posiciones con valorización y porcentaje de ganancia o pérdida. |
| GET | `/portafolio/posiciones/{ticker}` | Detalle de una posición. |
| GET | `/fondos/saldo` | Saldo disponible, reservado y total. |
| GET | `/fondos/movimientos` | Libro de movimientos con filtros. |
| GET | `/fondos/movimientos/{id}` | Desglose: valor, comisión de Acciones UD y comisión del comisionista. |
| GET | `/pyg?desde=&hasta=` | Ganancias y pérdidas en el periodo. |
| GET | `/comisionistas/me/liquidaciones` | Liquidación del comisionista autenticado. |
| GET, PUT | `/admin/comisiones/parametros` | Porcentaje por mercado y división entre Acciones UD y comisionista. |
| POST | `/interno/fondos/validar` | Valida fondos o acciones (ms04). |
| POST | `/interno/comisiones/calcular` | Calcula la comisión de una orden (ms04). |
| POST, DELETE | `/interno/reservas` | Crea o libera una reserva de saldo (saga de ms04). |

### 4.3.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db01 · `bd_portafolio`: posiciones, cuentas de saldo, movimientos, reservas, parámetros de comisión, inbox, outbox. |
| Almacenamiento | db02 · lecturas de movimientos. |
| Almacenamiento | db04 · lectura de `cot:{ticker}` para valorizar. |
| Publica | `SaldoActualizado`, `PortafolioActualizado`, `ComisionLiquidada`. |
| Consume | `OrdenEjecutada` y `OrdenRechazada` (ms05); `OrdenCancelada` (ms04). |

### 4.3.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Java (empate con C#) | Es dinero: la prioridad es la corrección bajo concurrencia. `BigDecimal` evita errores de punto flotante y las transacciones ACID con bloqueo pesimista (`SELECT … FOR UPDATE` mediante JPA) impiden el doble gasto cuando llegan dos órdenes al mismo tiempo. El tipado fuerte dificulta mezclar montos con otros valores numéricos por error. |
| 2 | C# (empate con Java) | Tipo `decimal` nativo de 28 a 29 dígitos en base 10 y control de concurrencia de EF Core: la misma corrección con menos ceremonia. Queda en segundo lugar solo por empate. |
| 3 | Python | `Decimal` de la biblioteca estándar y `select_for_update` del ORM de Django ofrecen la misma corrección. No es la mejor opción porque rinde menos con muchas escrituras concurrentes y su tipado opcional deja más riesgo de mezclar `float` con `Decimal`. |

### 4.3.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Libro inmutable (append-only) | El saldo se puede reconstruir sumando movimientos y nada se borra: base del no repudio y de la auditoría. |
| Consistencia fuerte local | Con bloqueos en la transacción, el saldo nunca queda negativo ni se reserva dos veces. |
| Idempotencia (inbox por `event_id`) | Un `OrdenEjecutada` entregado dos veces por RabbitMQ no descuenta dos veces. |
| Configuración externa | El 2 % y la división 60/40 se cambian sin desplegar (RF-44 a RF-46). |
| Alta cohesión | La comisión se calcula donde se liquida: no es necesario coordinar otro servicio para mover dinero. |
