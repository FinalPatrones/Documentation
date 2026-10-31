# Acciones UD — Patrones arquitectónicos: dónde, cómo y cuándo

> Barrido inicial para orientar la arquitectura. Se toma como base el enunciado *Instrumento Financiero*, la reunión del 8-oct y la Hoja2 del .ods (14 microservicios).
> Cuando se entreguen los requerimientos y los casos de uso, este documento se ajusta según el alcance final.

---

## 0. Resumen rápido

| Patrón | ¿Aplica? | Dónde | Rol en la solución |
|---|---|---|---|
| Microservicios | **Sí — estilo macro** | Todo el backend | División por dominio y desarrollo en paralelo (RNF-18) |
| Capas | **Sí** | Sistema completo (cliente → gateway → servicios → datos) y por dentro de los servicios CRUD | Organización simple donde no hay integraciones externas |
| Hexagonal / Puertos y Adaptadores | **Sí — selectivo** | Órdenes, Ejecución (Alpaca), Datos de Mercado, Suscripciones (Stripe), Notificaciones | Aislar el dominio de proveedores que todavía no están decididos |
| Basada en Eventos | **Sí — columna vertebral** | Flujo de órdenes, notificaciones, auditoría, reportes | Reaccionar a cambios sin acoplar servicios |
| Pub-Sub / Bus de Eventos | **Sí — mecanismo** | RabbitMQ (eventos de negocio) + Redis Pub/Sub (precios en tiempo real) | Transporte de los eventos |
| Broker | **Sí** | RabbitMQ (broker de mensajes), Nginx (API Gateway) | Intermediación cliente↔servicios y servicio↔servicio |
| Maestro-Esclavo | **Sí** | PostgreSQL primario-réplica, Redis réplica, scheduler líder de mercados | Escalar lecturas (RNF-01/03) y garantizar que un trabajo corra una sola vez |
| Tubería y Filtro | **Sí** | Analítica, auditoría y detección de anomalías; cadena de validación de órdenes | Procesar logs y eventos por etapas |
| Microkernel | **Parcial** | Motor de reglas de anomalías; canales de notificación | Agregar reglas o canales sin tocar el núcleo |
| P2P | **No** | — | Se descarta, justificación en §9 |

---

## 1. Identidad + Usuarios en un solo servicio

**Recomendación: sí, fusionarlos.** Queda un solo servicio, **Identidad y Perfil**.

**A favor**
- El registro es un solo caso de uso: crea credenciales, perfil, intereses, nivel (principiante/experimentado) y preferencias. Con dos servicios habría que coordinar una transacción distribuida desde el primer sprint.
- El JWT se valida en el gateway con la llave pública. Las rutas de negocio no consultan al servicio de identidad, así que no se vuelve un cuello de botella por estar fusionado.
- Con un equipo de 4 y 6–7 semanas, cada servicio menos es un repo, un pipeline y una base de datos menos.

**Cuidado con**
- **Separar módulos por dentro** (`auth/` y `perfil/`) con interfaces claras. Si después hay que partirlo, el corte ya está hecho.
- **Cómo se enteran otros servicios de las preferencias:** Notificaciones necesita los canales de cada usuario y Reportes necesita los intereses. Que no los consulten de forma síncrona en cada envío. El servicio publica `PreferenciasActualizadas` y `UsuarioRegistrado`, y cada consumidor guarda su propia copia.
- **Relación cliente–comisionista:** si el escenario 6 sobrevive, esa relación vive en **Asesoría** y no en Perfil. Es la que decide quién ve qué portafolio (RF-51), así que es una regla de autorización del dominio de asesoría.
- **Crear la cuenta en Alpaca** no debe ir dentro de la transacción de registro. Identidad publica `UsuarioRegistrado` y el servicio de Ejecución crea la cuenta en Alpaca de forma asíncrona. Si falla, se reintenta sin tumbar el registro.

---

## 2. Mapa de servicios propuesto (14 → ~11)

| # | Servicio | Patrón interno | BD | Publica | Consume |
|---|---|---|---|---|---|
| 1 | **Identidad y Perfil** (Auth + Usuarios) | Capas | PostgreSQL | `UsuarioRegistrado`, `PreferenciasActualizadas` | `UsuarioRestringido` |
| 2 | **Mercados** | Capas + scheduler líder | PostgreSQL | `MercadoAbierto`, `MercadoCerrado`, `HorarioMercadoCambiado` | — |
| 3 | **Datos de Mercado** | Hexagonal (puerto `ProveedorCotizaciones`) | Redis + Mongo/serie de tiempo | Ticks → Redis Pub/Sub | — |
| 4 | **Órdenes** | Hexagonal + máquina de estados + filtros de validación | PostgreSQL | `OrdenCreada`, `OrdenEstadoCambiado` | `OrdenEjecutada`, `MercadoAbierto`, `HorarioMercadoCambiado` |
| 5 | **Ejecución** (adaptador Alpaca) | Hexagonal / anticorrupción + cola de trabajo | PostgreSQL (mapeo de IDs) | `OrdenEjecutada`, `OrdenRechazada` | `OrdenLista`, `UsuarioRegistrado` |
| 6 | **Portafolio y Fondos** (+ Comisiones como módulo) | Capas | PostgreSQL | `SaldoActualizado`, `ComisionLiquidada` | `OrdenCreada` (reserva), `OrdenEjecutada`, `OrdenCancelada` |
| 7 | **Alertas y Watchlist** | Event-driven (disparadores) | PostgreSQL + Redis | `AlertaDisparada` | Ticks (Redis) |
| 8 | **Notificaciones** | Event-driven + microkernel de canales | MongoDB | — | Casi todo |
| 9 | **Auditoría y Cumplimiento** | Tubería y filtro + reglas como plugins | Elasticsearch (append-only) | `UsuarioRestringido`, `AnomaliaDetectada` | Todos los eventos de negocio |
| 10 | **Reportes y Analítica** | CQRS (modelos de lectura) | Réplicas PG / almacén analítico | — | Eventos + réplicas |
| 11 | **Suscripciones** (Stripe) | Hexagonal | PostgreSQL | `SuscripcionActivada/Cancelada` | Webhooks de Stripe |
| 12 | **Asesoría** *(condicional, escenario 6)* | Capas | PostgreSQL | `PropuestaAprobada`, `OrdenFirmada` | — |
| — | **Gateway de tiempo real (WebSocket)** | Pub-Sub | — | — | Ticks Redis, `OrdenEstadoCambiado` |

> **Comisiones:** la Hoja2 la tiene como servicio aparte para trabajar en paralelo. Por dominio es un cálculo con parámetros (2 %, 60/40, redondeo) que se usa en el momento de liquidar. Propongo dejarla como **módulo de Portafolio y Fondos**. Si se separa, que sea un servicio sin estado y con parámetros configurables.

---

## 3. Vista vertical (borrador)

```mermaid
flowchart TB
  C[Cliente web responsivo] -->|HTTPS| GW[Nginx · API Gateway<br/>valida JWT]
  C <-->|WebSocket| RT[Gateway tiempo real]

  GW --> ID[Identidad y Perfil]
  GW --> MK[Mercados]
  GW --> OR[Órdenes]
  GW --> PF[Portafolio y Fondos]
  GW --> AL[Alertas y Watchlist]
  GW --> SU[Suscripciones]
  GW --> AU[Auditoría]
  GW --> RP[Reportes]

  MD[Datos de Mercado] -->|ticks| RPS[(Redis Pub/Sub)]
  RPS --> RT
  RPS --> AL

  OR -->|OrdenLista| MQ{{RabbitMQ<br/>exchange de eventos}}
  MQ --> EX[Ejecución · adaptador Alpaca]
  EX <--> ALP[(Alpaca API)]
  EX -->|OrdenEjecutada| MQ
  MQ --> PF
  MQ --> OR
  MQ --> NT[Notificaciones] --> TW[(Twilio / SendGrid)]
  MQ --> AU
  MQ --> RP
  AL -->|AlertaDisparada| MQ
  MK -->|MercadoAbierto / HorarioCambiado| MQ
  SU <--> STR[(Stripe sandbox)]

  subgraph PG[PostgreSQL primario-réplica]
    P1[(Primario · escrituras)] -.replicación.-> R1[(Réplica · lecturas)]
  end
  OR --> P1
  PF --> P1
  RP --> R1
  AU --> ES[(Elasticsearch)]
  LOKI[(Loki · logs diarios)] --> PIPE[Tubería de análisis] --> ES
```

---

## 4. Patrón por patrón

### 4.1 Microservicios — estilo macro
- **Dónde:** todo el backend, con los servicios de §2.
- **Cómo:** una base de datos por servicio (*database per service*). Ningún servicio escribe en la BD de otro. La comunicación síncrona (REST) se usa solo para consultas que el usuario está esperando. Lo demás va por eventos.
- **Cuándo:** desde el sprint del núcleo (semana del 27). Empezar con Mercados, Datos de Mercado, Órdenes y Ejecución.
- **Riesgo:** con 4 personas, 14 servicios es demasiado. Por eso se consolidan a ~11.

### 4.2 Capas
- **Nivel sistema:** Presentación (frontend) → Gateway → Servicios de dominio → Datos/Integraciones. Es la "vista vertical" que se pidió en la reunión.
- **Nivel servicio:** en los servicios con poca lógica de integración (Identidad y Perfil, Mercados, Portafolio, Asesoría) se usa Controlador → Servicio → Repositorio. No vale la pena el costo de hexagonal en todos.

### 4.3 Hexagonal / Puertos y Adaptadores
- **Dónde:** en los servicios que dependen de **proveedores externos todavía no decididos**:
  - **Datos de Mercado:** puerto `ProveedorCotizaciones` con adaptadores `AlpacaData`, `AlphaVantage`, `Polygon`. La tarea de "investigar APIs más completas" sigue abierta. Con este puerto, cambiar de proveedor (o pasar a Saxo si se amplían las bolsas) no toca el dominio.
  - **Ejecución:** puerto `BrokerEjecucion` con adaptador Alpaca. También funciona como **capa anticorrupción**: los estados de Alpaca se traducen a los 10 estados del enunciado.
  - **Órdenes:** el dominio (máquina de estados, reglas de compra y venta) queda puro y testeable. Los puertos de salida son repositorio y publicador de eventos.
  - **Suscripciones:** puerto `PasarelaPago` con adaptador Stripe sandbox.
  - **Notificaciones:** puerto `CanalEnvio` con adaptadores SMS/WhatsApp (Twilio) y Email (SendGrid).
- **Beneficio extra:** en las pruebas se usan adaptadores falsos, sin gastar los 100 SMS del plan gratuito de Twilio.

### 4.4 Basada en Eventos
- **Dónde:** es el flujo principal del negocio. Eventos de dominio que propongo:
  `UsuarioRegistrado`, `OrdenCreada`, `OrdenLista`, `OrdenEstadoCambiado`, `OrdenEjecutada`, `OrdenCancelada`, `SaldoActualizado`, `AlertaDisparada`, `MercadoAbierto`, `MercadoCerrado`, `HorarioMercadoCambiado`, `SuscripcionActivada`, `AnomaliaDetectada`, `UsuarioRestringido`.
- **Qué resuelve del enunciado:**
  - "Toda operación debe generar una notificación": Notificaciones se suscribe a los eventos y ningún servicio tiene que llamarla.
  - "Toda operación queda registrada": Auditoría se suscribe a todos los eventos de negocio.
  - Escenario 7: `HorarioMercadoCambiado` hace que Órdenes pase las pendientes a *En Revisión* y que Notificaciones avise a los suscritos.
  - Escenario 8: `AnomaliaDetectada` → `UsuarioRestringido` → Identidad cambia el estado y Órdenes bloquea las nuevas.
- **Patrones complementarios necesarios** (no están en la lista, pero sin ellos el estilo es frágil en un sistema financiero):
  - **Transactional Outbox:** el evento se guarda en la misma transacción que el cambio de estado y un *relay* lo publica a RabbitMQ. Sin esto puede quedar una orden en BD sin evento, o un evento sin orden, y se pierde la trazabilidad (RF-67, RF-68).
  - **Saga (orquestada por Órdenes):** reservar saldo → enviar a Alpaca → ejecutar → liquidar comisión. Si falla, la compensación libera la reserva (escenario 10, RF-29).
  - **Consumidores idempotentes:** RabbitMQ entrega *al menos una vez*, así que un mismo `OrdenEjecutada` no puede descontar saldo dos veces.

### 4.5 Pub-Sub / Bus de Eventos — dos buses con propósitos distintos
| | **RabbitMQ** | **Redis Pub/Sub (o Streams)** |
|---|---|---|
| Qué transporta | Eventos de negocio (órdenes, saldo, auditoría) | Ticks de precio |
| Garantía | Durable, ack, reintentos, DLQ | Efímero: un tick perdido lo reemplaza el siguiente |
| Volumen | Bajo-medio | Alto |
| Consumidores | Portafolio, Notificaciones, Auditoría, Reportes | Gateway WebSocket, evaluador de Alertas |

- **Por qué separarlos:** si los precios pasan por RabbitMQ, la cola se llena de mensajes que no necesitan durabilidad y compiten con los eventos de órdenes.
- **Topología RabbitMQ:** un *topic exchange* `acciones.eventos` con claves `orden.*`, `usuario.*`, `mercado.*`. Cada servicio tiene su propia cola enlazada y su **DLQ**.

### 4.6 Broker
- **RabbitMQ** es el broker de mensajes entre servicios.
- **Nginx como API Gateway** es el broker cliente→servicios: enruta, valida JWT, aplica *rate limiting* y termina TLS.
- **El "encolador de solicitudes":**
  - **Cola de trabajo hacia Alpaca** (`ordenes.ejecucion`) con *competing consumers* en Ejecución. Sirve para absorber picos, respetar el rate limit de Alpaca y reintentar con *backoff*.
  - **Ojo con las órdenes fuera de horario (RF-35):** **no se dejan esperando en RabbitMQ** hasta el día siguiente. RabbitMQ no es un programador de tareas, y el usuario debe poder ver y cancelar la orden. La orden se guarda en PostgreSQL con estado *Pendiente/encolada*. Cuando Mercados publica `MercadoAbierto` para ese mercado, Órdenes la libera hacia la cola de ejecución. Así queda trazado el hecho y la confirmación del usuario.

### 4.7 Maestro-Esclavo (Primario-Réplica)
- **PostgreSQL:**
  - El primario recibe las escrituras. Las réplicas, con *streaming replication*, atienden las lecturas pesadas: Reportes, dashboard de la junta, historial de órdenes y consultas de auditoría.
  - **Regla crítica:** lo que se acaba de escribir se lee del **primario**: saldo antes de comprar, estado de una orden recién creada, validación de cancelación (escenario 10). El retraso de la réplica puede mostrar un saldo viejo y dejar comprar sin fondos.
  - El enrutamiento lectura/escritura lo puede hacer un pooler (Pgpool-II, que ya viene en `bitnami/postgresql-ha`) o la app con dos *datasources*. La segunda opción es más explícita y evita sorpresas con funciones que escriben.
- **Redis:** primario + réplica (o Sentinel) para que la caché de cotizaciones no sea un punto único de falla en horario de mercado (RNF-04).
- **Scheduler de Mercados (líder único):** el proceso que publica `MercadoAbierto` y `MercadoCerrado` debe correr **una sola vez**, aunque haya varias réplicas del servicio. Se usa elección de líder (por ejemplo, un lock en Redis o un *advisory lock* de PostgreSQL). Si no, se liberan órdenes encoladas por duplicado.
- **Cuándo:** no hace falta desde el día 1. Empezar con un solo primario y separar desde ya el código en `escritura`/`lectura`. La réplica se agrega como cambio de infraestructura antes de las pruebas de carga (1 500 concurrentes, menos de 2 s).

### 4.8 Tubería y Filtro
- **Analítica y auditoría (tu idea):**
  ```
  Logs (Loki, archivo diario) ─┐
  Eventos de negocio (RabbitMQ)┴─▶ [Parsear] ─▶ [Normalizar] ─▶ [Enriquecer: usuario, mercado, sector]
       ─▶ [Detectar anomalías: spoofing, wash trading, volumen atípico] ─▶ [Agregar métricas]
       ─▶ Elasticsearch (consultas y filtros de auditoría) + almacén analítico (junta)
  ```
  Cada filtro es independiente y reemplazable. Aquí entra el procesamiento con Perl que se mencionó.
- **Cadena de validación de órdenes** (interna en Órdenes):
  `mercado abierto?` → `usuario no restringido?` → `límite diario` → `fondos / acciones suficientes` → `doble autorización` → `cálculo y previsualización de comisión`.
  Cada paso se puede agregar o quitar sin tocar los demás. Es útil porque el alcance todavía puede cambiar.
- **Distinción importante: logs ≠ registro de auditoría.**
  - **Loki** sirve para observabilidad (errores, rendimiento, RNF-17).
  - La **trazabilidad de negocio con no repudio** (quién creó, validó, firmó y envió, RF-68) debe salir de **eventos de dominio** guardados de forma append-only. Un log de texto puede perderse o rotarse.
  - Las dos fuentes alimentan la tubería, pero la segunda es la evidencia.

### 4.9 Microkernel — uso puntual
- **Motor de reglas de anomalías (Auditoría):** el núcleo recorre las transacciones y cada regla (spoofing, wash trading, volumen atípico frente al promedio) es un plugin con la interfaz `evaluar(ventana) → hallazgos`. Si el cliente pide otra regla, se agrega un plugin.
- **Canales de notificación:** SMS, Email y WhatsApp como plugins registrados. Se solapa con hexagonal; basta con un registro de adaptadores.
- **Tipos de orden** (candidato): Market, Limit, Stop Loss, Take Profit y quizá Trailing Stop como estrategias registradas. Solo si **no** se delegan todas a Alpaca (ver §5).
- **No aplica** como estilo general del sistema.

### 4.10 P2P — descartado
Un sistema financiero necesita una autoridad central para el saldo, el orden de las transacciones, la auditoría y el no repudio (RNF-08). En P2P ningún nodo es la fuente de verdad, y eso va en contra de la trazabilidad y del control de acceso estricto (RNF-05, RNF-06). En el SAD conviene **documentar el descarte con esta justificación**, porque el profesor puede preguntar por qué no se usó.

---

## 5. Tus otras ideas, revisadas

### "Un servicio que monitorea y guarda en BD, otro que solo consulta esa BD para lanzar alertas"
La intención es buena (separar escritura de evaluación), pero **compartir la base de datos entre dos microservicios es un antipatrón**: se acoplan por esquema y no se pueden desplegar de forma independiente. Depende de qué se está monitoreando:

| Qué se monitorea | Propuesta |
|---|---|
| **Precios del mercado** | Datos de Mercado escribe la serie de tiempo **y publica el tick** en Redis. Alertas **no consulta la BD**: escucha el stream y evalúa contra sus reglas, que tiene en memoria/Redis. Hacer *polling* a una BD para alertas en tiempo real agrega latencia y carga. |
| **Comportamiento de usuarios** (escenario 8) | Auditoría escribe en Elasticsearch. El detector de anomalías **sí puede consultar Elasticsearch** con ventanas de tiempo ("últimos 30 días", "N órdenes en M minutos"), porque Elastic es un motor de consultas pensado para eso. Si se separan en dos servicios, uno es el dueño del índice y el otro tiene acceso **solo de lectura** (CQRS). |

### WebSockets
- Un **gateway de tiempo real** dedicado, sin lógica de negocio: se suscribe a Redis (ticks y cambios de estado de órdenes) y los reenvía al navegador por canal (`ticker:AAPL`, `usuario:{id}`).
- Para escalarlo horizontalmente, como cada instancia se suscribe a Redis, no hace falta *sticky session* para el fan-out. Sí hace falta para mantener la conexión, o configurar Nginx con `proxy_set_header Upgrade`.
- El cliente se autentica con el JWT al abrir el socket.

### Disparadores (triggers)
Hay dos tipos y conviene no mezclarlos:
1. **Alertas de precio y watchlist** (escenarios 1 y 3): solo notifican, no operan. Se evalúan en Alertas contra el stream.
2. **Órdenes condicionales** (Limit, Stop Loss, Take Profit): **mueven dinero**. En la reunión se habló de apoyarse en las capacidades nativas de Alpaca, así que la recomendación es **enviarlas a Alpaca como orden nativa** cuando el tipo lo permita (hay que verificar tipo por tipo) y no disparar la compra nosotros. Si se disparan internamente, una caída del evaluador puede dejar sin ejecutar un stop loss, que es justo la orden que protege al usuario.

### Analítica con tubos y filtros
De acuerdo, ver §4.8. Para Reportes, la tubería además alimenta **modelos de lectura (CQRS)**: tablas o índices ya agregados por trimestre, mercado, sector y tipo de usuario. Así el dashboard de la junta (escenario 9) no recalcula sobre las tablas transaccionales.

---

## 6. Cuándo entra cada patrón (según el cronograma de la reunión)

| Semana | Entregable del cronograma | Patrones que entran |
|---|---|---|
| **Sem. del 20** | Acta de constitución + mockup | Decisión de estilos documentada en el SAD; contratos de eventos (nombres + payload) en borrador |
| **Sem. del 27** | Núcleo: mercados + integración Alpaca | Microservicios base, Nginx gateway, capas (Mercados), **hexagonal** (Datos de Mercado, Ejecución), Redis Pub/Sub + WebSocket, scheduler líder |
| **Sem. del 3** | Autenticación, contratos, comisiones | Identidad y Perfil fusionado, **RabbitMQ + outbox**, saga de órdenes, cadena de validación (tubería), Portafolio/Comisiones |
| **Posteriores** | Pagos + notificaciones | Hexagonal en Suscripciones (Stripe) y Notificaciones; microkernel de canales |
| **Antes del 17** | Entrega final | **Tubería de analítica/auditoría** → Elasticsearch, reglas de anomalías como plugins, CQRS de reportes, **réplica PostgreSQL** + pruebas de carga |
| **Hasta el 24** | Correcciones y documentación | Escenarios de calidad del SAD validados contra las mediciones reales |

---

## 7. Decisiones que dependen de los requerimientos que vienen

- **Escenario 6:** si se recorta, Asesoría desaparece. Igual se mantienen el estado *Firmada por Comisionista* y la división 60/40 como configuración, porque el enunciado los menciona fuera del escenario.
- **Bolsas fuera de EE. UU.:** si se recortan, el scheduler de Mercados se simplifica a una zona horaria. El puerto hexagonal de Datos de Mercado y de Ejecución se mantiene igual.
- **Tipos de orden nativos en Alpaca:** define si hace falta el microkernel de tipos de orden o un evaluador propio de stop/take-profit.
- **Tiempo de retención legal:** define la política de ciclo de vida de los índices en Elasticsearch y de los archivos en Loki.

---

## 8. Decisión RabbitMQ (riesgo aceptado)

- **Un solo nodo** de RabbitMQ, con dos vhosts:
  - `/critico`: órdenes ↔ ejecución ↔ portafolio.
  - `/soporte`: notificaciones, auditoría, reportes.
- **Outbox obligatorio** en todo servicio que publique. Si el broker se cae, los eventos se demoran pero no se pierden.
- **Publisher confirms**, colas durables, y en cada cola `x-max-length`, DLQ y TTL según el caso. Una cola atascada (por ejemplo, Twilio caído) no debe llegar a la alarma de memoria, porque esa alarma bloquea a **todos** los publicadores del nodo.
- **Idempotencia financiera en PostgreSQL** (tabla *inbox* por consumidor, con `event_id` único), no en Redis.
- **En el SAD:** queda como riesgo aceptado, con un escenario de calidad de disponibilidad (caída del broker, 0 eventos perdidos). La evolución prevista es un clúster de 3 nodos con quorum queues cuando haya más de un servidor.

---

## 9. Redis: implementación

### 9.1 Dos instancias, no una
Hay dos tipos de uso con políticas de memoria **incompatibles**. La caché puede perder datos; los locks, los códigos MFA y el índice de alertas no.

| Instancia | Uso | `maxmemory-policy` | Persistencia | Volumen |
|---|---|---|---|---|
| **redis-cache** | Caché de cotizaciones e histórico, Pub/Sub de ticks y eventos para el WebSocket | `allkeys-lru` | Ninguna (`save ""`, `appendonly no`) | **No** |
| **redis-state** | MFA, revocación de JWT, locks del scheduler, índice de alertas | `noeviction` | AOF `appendfsync everysec` | **Sí** |

> Si redis-cache se reinicia, solo se pierde caché y se vuelve a llenar sola. Si redis-state usara LRU, Redis podría expulsar en silencio un código MFA o una regla de alerta, y eso es un error funcional difícil de rastrear.
> **Pub/Sub no persiste**: un mensaje publicado cuando nadie escucha se pierde. Para ticks está bien porque el siguiente lo reemplaza. **Nunca** se usa Pub/Sub para eventos de negocio; esos van por RabbitMQ.

### 9.2 Diseño de llaves y canales

**redis-cache**
| Llave / canal | Tipo | Escribe | Lee | TTL |
|---|---|---|---|---|
| `cot:{ticker}` | Hash (`last`, `bid`, `ask`, `vol`, `ts`) | Datos de Mercado | Gateway WS, Órdenes (previsualización), frontend vía API | 60 s |
| `hist:{ticker}:{rango}` | String (JSON) | Datos de Mercado | Dashboard | 5 min (o hasta el cierre si el mercado ya cerró) |
| `mercado:{codigo}:estado` | String (`ABIERTO`/`CERRADO`) | Mercados | Órdenes, frontend | Hasta el próximo cambio; Mercados lo invalida |
| canal `ticks.{ticker}` | Pub/Sub | Datos de Mercado | Gateway WS, evaluador de Alertas | — |
| canal `usuario.{id}` | Pub/Sub | Relay desde eventos `OrdenEstadoCambiado` / `SaldoActualizado` | Gateway WS | — |

> La caché de cotizaciones es **solo para mostrar y previsualizar**. El precio que se usa en una Market Order es el que confirma Alpaca en la ejecución, no el que está en caché.

**redis-state**
| Llave | Tipo | Escribe | Lee | TTL |
|---|---|---|---|---|
| `mfa:{userId}` | Hash (`hash_codigo`, `canal`) | Identidad | Identidad | 5 min |
| `mfa:intentos:{userId}` | Counter (INCR) | Identidad | Identidad (bloqueo tras N intentos) | 15 min |
| `jwt:deny:{jti}` | String | Identidad (logout, usuario restringido) | Gateway | Lo que le quede de vida al token |
| `lock:scheduler-mercados` | String (`SET NX PX`) | Mercados (líder) | Mercados | 30 s, renovado por el líder |
| `alertas:{ticker}:bajo` | Sorted set (score = umbral, member = alertaId) | Alertas | Evaluador | — |
| `alertas:{ticker}:sobre` | Sorted set | Alertas | Evaluador | — |

### 9.3 Evaluación de alertas con sorted sets
Esto responde la preocupación de la reunión sobre manejar muchos clientes con objetivos personalizados:

```
Llega tick AAPL = 172.40
  ZRANGEBYSCORE alertas:AAPL:bajo 172.40 +inf   → alertas con umbral ≥ 172.40 (se cumplió "bajar a")
  ZRANGEBYSCORE alertas:AAPL:sobre -inf 172.40  → alertas con umbral ≤ 172.40 (se cumplió "subir a")
  Por cada hallazgo: ZREM (evita disparos repetidos) → publica AlertaDisparada en RabbitMQ /soporte
```
- Evaluar cuesta O(log n + k), sin recorrer todas las alertas en cada tick.
- **La fuente de verdad es PostgreSQL** (tabla de alertas del servicio). Redis es un índice que se reconstruye al arrancar el evaluador. Si se pierde, se regenera.
- Si en el futuro hay alertas recurrentes en vez de una sola vez, se vuelven a insertar con un tiempo de enfriamiento.

### 9.4 WebSocket sobre Redis
- Cada instancia del Gateway WS se suscribe a `ticks.*` (o solo a los tickers que piden sus clientes) y a `usuario.{id}` de los usuarios conectados.
- Como el fan-out sale de Redis, se pueden levantar varias instancias del gateway sin coordinarlas entre sí.
- En Nginx: `proxy_http_version 1.1`, `Upgrade`/`Connection` y un `proxy_read_timeout` largo en la ruta `/ws`.
- La autenticación es con el JWT al abrir la conexión. Luego se revisa `jwt:deny:{jti}` para cortar sockets de usuarios restringidos o que cerraron sesión.

### 9.5 Lo que NO va en Redis
- Saldos, reservas, estado de órdenes y límite diario de transacciones: se leen y validan en **PostgreSQL primario**.
- Idempotencia de consumidores financieros: tabla *inbox* en PostgreSQL.
- Eventos de negocio: RabbitMQ.

---

## 10. Ubicación de volúmenes (VPS + Docker Compose)

### 10.1 Árbol en el host
```
/srv/acciones-ud/
├── config/                  # bind mounts, solo lectura (:ro), versionados en git
│   ├── nginx/               # nginx.conf, sitios, rutas /api y /ws
│   ├── rabbitmq/            # rabbitmq.conf, definitions.json (vhosts, exchanges, colas, políticas)
│   ├── redis/               # redis-cache.conf, redis-state.conf
│   ├── postgres/            # postgresql.conf, pg_hba.conf, init/ (crea BD y usuario por servicio)
│   ├── loki/                # loki-config.yaml (retención)
│   └── promtail/            # promtail-config.yaml (qué archivos recoge)
├── certs/                   # Let's Encrypt (bind mount :ro en nginx)
├── logs/                    # bind mount: archivos planos diarios por servicio
│   ├── identidad/
│   ├── ordenes/
│   ├── ejecucion/
│   └── .../                 # app escribe {servicio}-YYYY-MM-DD.log → Promtail → Loki
└── backups/                 # bind mount: dumps de PG, snapshots de Elastic, export de Mongo
    ├── postgres/
    ├── elasticsearch/
    └── mongo/
```
Los **datos de los motores** van en **volúmenes con nombre** de Docker, no en bind mounts. Así se evitan problemas de UID y permisos (postgres = 999, elasticsearch = 1000, rabbitmq = 999).

### 10.2 Volumen por componente
| Componente | Ruta en el contenedor | Volumen | Notas |
|---|---|---|---|
| PostgreSQL primario | `/var/lib/postgresql/data` | `pg_primary_data` | Una instancia con **una BD y un usuario por servicio** (database-per-service lógico) |
| PostgreSQL réplica | `/var/lib/postgresql/data` | `pg_replica_data` | Se crea con `pg_basebackup` desde el primario. En la misma VPS **escala lecturas, no da alta disponibilidad** |
| MongoDB | `/data/db` | `mongo_data` | Historial de notificaciones y series de tiempo de precios |
| redis-state | `/data` | `redis_state_data` | AOF |
| redis-cache | — | **ninguno** | Volátil a propósito |
| RabbitMQ | `/var/lib/rabbitmq` | `rabbitmq_data` | ⚠️ Fijar `hostname: rabbitmq` en el compose: el directorio de datos depende del nombre del nodo. Si cambia, al reiniciar arranca vacío |
| Elasticsearch | `/usr/share/elasticsearch/data` | `es_data` | Host: `vm.max_map_count=262144`. Montar además `/srv/acciones-ud/backups/elasticsearch` como `path.repo` para snapshots |
| Loki | `/loki` | `loki_data` | Chunks e índice. La retención se configura en `loki-config.yaml` |
| Promtail | `/var/log/acciones-ud` | bind `logs/` (:ro) | + `positions.yaml` en un volumen pequeño para no releer archivos |
| Nginx | `/etc/nginx`, `/etc/letsencrypt` | bind `config/nginx`, `certs` (:ro) | — |
| Microservicios | `/var/log/app` | bind `logs/{servicio}` | **Sin estado**: no llevan volumen de datos |

### 10.3 Fragmento de compose
```yaml
services:
  rabbitmq:
    image: rabbitmq:3-management
    hostname: rabbitmq                # obligatorio para no perder datos al recrear
    volumes:
      - rabbitmq_data:/var/lib/rabbitmq
      - /srv/acciones-ud/config/rabbitmq:/etc/rabbitmq/conf.d:ro

  redis-cache:
    image: redis:7
    command: ["redis-server", "/usr/local/etc/redis/redis.conf"]
    volumes:
      - /srv/acciones-ud/config/redis/redis-cache.conf:/usr/local/etc/redis/redis.conf:ro
    # sin volumen de datos

  redis-state:
    image: redis:7
    command: ["redis-server", "/usr/local/etc/redis/redis.conf"]
    volumes:
      - redis_state_data:/data
      - /srv/acciones-ud/config/redis/redis-state.conf:/usr/local/etc/redis/redis.conf:ro

  ordenes:
    image: acciones-ud/ordenes
    volumes:
      - /srv/acciones-ud/logs/ordenes:/var/log/app

volumes:
  pg_primary_data:
  pg_replica_data:
  mongo_data:
  redis_state_data:
  rabbitmq_data:
  es_data:
  loki_data:
```
```conf
# redis-cache.conf                  # redis-state.conf
maxmemory 256mb                     maxmemory 128mb
maxmemory-policy allkeys-lru        maxmemory-policy noeviction
save ""                             appendonly yes
appendonly no                       appendfsync everysec
```

### 10.4 Cuidados de una sola VPS
- **Disco:** PostgreSQL primario, réplica, Elasticsearch y Loki compiten por el mismo disco. La réplica en el mismo disco ayuda poco con la E/S. Monitorear el espacio libre, porque Elasticsearch deja los índices en solo lectura al pasar el 95 %.
- **RAM:** Elasticsearch es lo más pesado; fijar `ES_JAVA_OPTS=-Xms1g -Xmx1g` como mínimo. Calcular el tamaño de la VPS sumando ES, PG×2, Mongo, RabbitMQ, 2 Redis y ~11 servicios.
- **Backups:** `pg_dump` diario por BD (cron) hacia `backups/postgres`, snapshot de Elasticsearch hacia `path.repo`, y copia **fuera de la VPS**. Si la VPS se pierde, un backup local se pierde con ella.
- **Logs:** la rotación la hace la app (un archivo por día). Promtail recoge y Loki retiene; los archivos locales se borran con un cron tras N días.
