# 3. Dominio Mercado

*Acciones UD — Catálogo de Arquitectura · Documento 03 · Versión 1.0*

El dominio Mercado responde qué se puede operar, cuándo y a qué precio. Agrupa tres microservicios:

| ID | Microservicio | Sección |
|---|---|---|
| ms02 | Mercados | 3.1 |
| ms03 | Datos de Mercado | 3.2 |
| ms07 | Alertas y Watchlist | 3.3 |

---

## 3.1 ms02 — Mercados

| Campo | Valor |
|---|---|
| Dominio | Mercado |
| Lenguaje recomendado | Python ≈ Ruby |
| Requerimientos relacionados (preliminar) | RF-15, RF-16 (propiedades estáticas), RF-17, RF-18; dispara RF-19 y RF-20 |

### 3.1.1 Propósito

Es la fuente única de verdad de la información estática de los mercados: qué mercados y acciones están habilitados, sus zonas horarias, horarios, feriados y restricciones, y si un mercado está abierto en un momento dado.

### 3.1.2 Funcionalidades

- Catálogo de mercados (NYSE, NASDAQ, LSE, TSE, ASX, según el alcance que se defina) con su zona horaria.
- Catálogo de acciones habilitadas por mercado con sus propiedades estáticas: ticker, nombre de la empresa y sector.
- Horario regular de apertura y cierre, feriados y horarios especiales.
- Restricciones temporales sobre un mercado o una acción.
- Respuesta a la consulta "¿está abierto?" y cálculo de la próxima apertura (para el encolado fuera de horario).
- Planificador con líder único que publica `MercadoAbierto` y `MercadoCerrado` exactamente una vez.
- Módulo de administración para modificar horarios y publicar `HorarioMercadoCambiado` (escenario 7).
- Caché del estado abierto/cerrado en db04 para lecturas rápidas de ms04 y del frontend.

### 3.1.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/mercados` | Lista de mercados con su estado actual. |
| GET | `/mercados/{codigo}` | Detalle: zona horaria, horario y restricciones vigentes. |
| GET | `/mercados/{codigo}/estado` | Abierto o cerrado, y próxima apertura. |
| GET | `/mercados/{codigo}/calendario` | Feriados y horarios especiales. |
| GET | `/mercados/{codigo}/acciones` | Acciones habilitadas en el mercado. |
| GET | `/acciones/{ticker}` | Propiedades estáticas de una acción. |
| PUT | `/admin/mercados/{codigo}/horario` | Modifica apertura y cierre; publica `HorarioMercadoCambiado`. |
| POST | `/admin/mercados/{codigo}/feriados` | Registra un feriado u horario especial. |
| POST, DELETE | `/admin/mercados/{codigo}/restricciones` | Crea o retira una restricción temporal. |
| POST, DELETE | `/admin/mercados/{codigo}/acciones/{ticker}` | Habilita o deshabilita una acción. |

### 3.1.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db01 · `bd_mercados`: mercados, acciones, horarios, feriados, restricciones, outbox. |
| Almacenamiento | db04 · `mercado:{codigo}:estado`. |
| Almacenamiento | db05 · `lock:scheduler-mercados` (elección de líder). |
| Publica | `MercadoAbierto`, `MercadoCerrado`, `HorarioMercadoCambiado`. |

### 3.1.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Python (empate con Ruby) | Es un servicio de configuración con poca carga y mucho CRUD administrativo. Django Admin ofrece casi sin costo el módulo de configuración de mercados con interfaz intuitiva que pide el escenario 7; `zoneinfo` (biblioteca estándar) resuelve zonas horarias y cambios de horario de verano, y el planificador se implementa con APScheduler o Celery beat usando el lock de db05. |
| 2 | Ruby (empate con Python) | Rails con ActiveAdmin ofrece el mismo panel administrativo con muy poco código, y `ActiveSupport::TimeZone` es una de las mejores API de zonas horarias. Queda en segundo lugar solo por empate. |
| 3 | Java | Quartz Scheduler en modo clúster (JobStore JDBC) garantiza de forma nativa que cada disparo ocurra en un solo nodo, que es justamente el problema del líder único. No es la mejor opción porque, para un servicio mayormente CRUD, el costo de arranque y el código adicional de la JVM no se compensan. |

### 3.1.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Fuente única de verdad | Los horarios viven en un solo lugar; los demás servicios consultan o reciben eventos y nadie duplica calendarios. |
| Configuración sobre código | Cambiar un horario o un feriado no requiere desplegar (RNF-14). |
| Exclusión mutua (líder único) | La apertura de un mercado se anuncia una sola vez aunque haya varias réplicas; evita liberar dos veces las órdenes encoladas. |
| Separación por tasa de cambio | Lo estático (ms02) y lo que cambia cada segundo (ms03) están separados: un cambio de precio no toca el catálogo y viceversa. |

---

## 3.2 ms03 — Datos de Mercado

| Campo | Valor |
|---|---|
| Dominio | Mercado |
| Lenguaje recomendado | Go |
| Requerimientos relacionados (preliminar) | RF-16 (precio, volumen, capitalización), RF-21, RF-22; origen de RF-23 |

### 3.2.1 Propósito

Obtiene los precios del proveedor externo, los normaliza a un modelo interno estable y los distribuye: ticks en tiempo real por Redis y consultas de cotización e histórico para el dashboard.

### 3.2.2 Funcionalidades

- Conexión por WebSocket al proveedor de datos con reconexión automática.
- Normalización al modelo interno: ticker, último precio, bid, ask, spread, volumen y marca de tiempo.
- Publicación de cada tick en el canal `ticks.{ticker}` de db04.
- Caché de la última cotización (`cot:{ticker}`) y de las consultas de histórico (`hist:*`).
- Descarga y almacenamiento de series históricas (barras OHLCV) en db03.
- Indicadores básicos por acción: volumen, variación y capitalización de mercado.
- Detección de fluctuaciones significativas y publicación de `FluctuacionSignificativa`.
- Cambio de proveedor mediante el puerto `ProveedorCotizaciones`, sin modificar el dominio.
- Control de cuota del proveedor (limitación de llamadas REST y respuesta desde caché).

### 3.2.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/cotizaciones/{ticker}` | Última cotización desde la caché. |
| GET | `/cotizaciones?tickers=A,B,C` | Cotizaciones de varias acciones. |
| GET | `/historico/{ticker}?rango=&intervalo=` | Serie histórica OHLCV para gráficos. |
| GET | `/acciones/{ticker}/indicadores` | Volumen, variación y capitalización. |
| GET | `/admin/proveedor/estado` | Salud de la conexión y consumo de cuota del proveedor. |

### 3.2.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db03 · `mdb_mercado`: series históricas. |
| Almacenamiento | db04 · `cot:{ticker}`, `hist:*`, canal `ticks.{ticker}`. |
| Publica | `ticks.{ticker}` (Redis Pub/Sub, db04); `FluctuacionSignificativa` (RabbitMQ). |
| Integraciones | ext02 Alpaca Market Data (principal); ext03 Alpha Vantage y ext04 Polygon.io (alternativas detrás del mismo puerto). |

### 3.2.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Go | Es un servicio de ingesta continua: conexiones WebSocket de larga duración, muchos mensajes pequeños por segundo y reenvío inmediato. Las goroutines abaratan la concurrencia (una por conexión o por etapa), el consumo de memoria es bajo, las pausas del recolector de basura son cortas y la imagen Docker es un binario pequeño. Alpaca mantiene un SDK oficial en Go con streaming de datos de mercado. |
| 2 | TypeScript (Node.js) | El event loop de Node es muy eficiente para I/O de streaming y JSON, y Alpaca tiene SDK oficial para JavaScript. No es la mejor opción porque todo corre en un hilo de CPU: en picos de mensajes la normalización compite con la recepción y aumentan las latencias. |
| 3 | Python | `alpaca-py` es el SDK oficial más completo de Alpaca y Python facilita el cálculo de indicadores con pandas. No es la mejor opción porque su rendimiento por proceso es menor (GIL) y para el mismo volumen se requieren más réplicas. |

### 3.2.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Inversión de dependencias (puerto/adaptador) | Cambiar Alpaca Market Data por Alpha Vantage o Polygon.io consiste en escribir un adaptador nuevo, no en reescribir el servicio. |
| Capa anticorrupción | El resto del sistema ve siempre el mismo modelo de cotización aunque el proveedor cambie su formato. |
| Productor desacoplado (Pub/Sub) | ms03 publica ticks sin saber quién los consume (ms07, ms13); agregar consumidores no lo modifica. |
| Datos efímeros por diseño | No se persiste cada tick, solo el último y los históricos: un tick perdido lo reemplaza el siguiente. |
| Protección de recursos externos | La caché evita agotar la cuota del proveedor y absorbe picos de consultas del dashboard. |

### 3.2.7 Observaciones

Con el plan gratuito de Alpaca, los datos en tiempo real provienen de IEX (una sola bolsa) y no del consolidado SIP. Esta condición se documenta como restricción del proyecto.

---

## 3.3 ms07 — Alertas y Watchlist

| Campo | Valor |
|---|---|
| Dominio | Mercado |
| Lenguaje recomendado | Go |
| Requerimientos relacionados (preliminar) | RF-58, RF-59, RF-60 |

### 3.3.1 Propósito

Gestiona las listas de observación y las reglas de alerta de precio de cada usuario, y las evalúa contra el flujo de precios en tiempo real.

### 3.3.2 Funcionalidades

- Watchlist: agregar y quitar acciones (funcionalidad premium).
- Reglas de alerta por encima o por debajo de un umbral, y por movimientos de los activos observados.
- Verificación de la condición premium mediante el claim del token y los eventos de ms11.
- Índice de reglas en db05 como conjuntos ordenados por umbral, reconstruible desde db01.
- Evaluación de cada tick mediante consultas de rango, sin recorrer todas las reglas.
- Disparo único por regla, o con tiempo de enfriamiento si la regla es recurrente.
- Publicación de `AlertaDisparada` y registro del historial de disparos.

### 3.3.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/watchlist` | Acciones observadas por el usuario. |
| POST, DELETE | `/watchlist/{ticker}` | Agrega o quita una acción. |
| GET, POST | `/alertas` | Lista o crea reglas (ticker, dirección, umbral). |
| PATCH, DELETE | `/alertas/{id}` | Edita, pausa o elimina una regla. |
| GET | `/alertas/{id}/historial` | Disparos de la regla. |
| POST | `/admin/alertas/reindexar` | Reconstruye el índice de db05 desde db01. |

### 3.3.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db01 · `bd_alertas`: watchlists, reglas e historial (fuente de verdad). |
| Almacenamiento | db05 · `alertas:{ticker}:bajo` y `alertas:{ticker}:sobre` (índice). |
| Almacenamiento | db04 · suscripción a `ticks.*`. |
| Publica | `AlertaDisparada`. |
| Consume | `ticks.{ticker}` (db04); `SuscripcionActivada` y `SuscripcionCancelada` (ms11). |

### 3.3.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Go | Es un consumidor de alta frecuencia: cada tick dispara una consulta a Redis y, si aplica, un evento. Go ofrece latencia baja y estable, concurrencia simple para consumir y publicar en paralelo, y `go-redis` es un cliente maduro. El binario liviano facilita levantar réplicas si crece el número de tickers. |
| 2 | TypeScript (Node.js) | El modelo reactivo de Node con `ioredis` encaja bien con un flujo de mensajes. No es la mejor opción porque usa un solo hilo: si las reglas dejan de ser simples rangos y requieren cálculo, el impacto es notable. |
| 3 | Python | Como Redis realiza el trabajo pesado con los conjuntos ordenados, `asyncio` con `redis-py` es suficiente. No es la mejor opción por su mayor latencia y menor throughput por proceso. |

### 3.3.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Fuente de verdad separada del índice | db01 es la fuente de verdad; db05 solo acelera. Si se pierde el índice, se reconstruye. |
| Estructura de datos acorde al problema | Los conjuntos ordenados por umbral evalúan miles de reglas en tiempo logarítmico; responde a la preocupación expresada en reunión sobre múltiples clientes con objetivos personalizados. |
| Consumidor sin estado | Se puede reiniciar o escalar sin perder reglas. |
| Desacoplamiento | Solo emite `AlertaDisparada`; no sabe si la alerta llega por SMS, correo o pantalla. |

### 3.3.7 Observaciones

Las alertas solo notifican. Las órdenes condicionales (limit, stop, take profit) las ejecuta el broker a través de ms05, no este servicio.
