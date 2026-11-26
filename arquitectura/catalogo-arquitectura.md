# Acciones UD — Catálogo de arquitectura

> Panorama técnico completo de la solución, numerado para poder referenciarlo en requerimientos, casos de uso, Jira y el SAD.
> Es un panorama, no una decisión de equipo: los lenguajes recomendados están pensados para lo mejor de cada servicio, sin considerar todavía las capacidades del equipo.
> Se ajustará cuando se entreguen los requerimientos y casos de uso. Las referencias RF-xx corresponden al barrido inicial de requerimientos.

![Arquitectura por dominios](diagrama-dominios.png)

## Contenido
1. [Convenciones](#1-convenciones)
2. [Mapa general](#2-mapa-general)
3. [Microservicios (ms01–ms14)](#3-microservicios-ms01ms14)
4. [Almacenamiento y volúmenes (db01–db17)](#4-almacenamiento-y-volúmenes-db01db17)
5. [Infraestructura (inf01–inf04)](#5-infraestructura-inf01inf04)
6. [APIs externas (ext01–ext08)](#6-apis-externas-ext01ext08)
7. [Catálogo de eventos](#7-catálogo-de-eventos)
8. [Decisiones transversales](#8-decisiones-transversales)
9. [Pendientes por verificar](#9-pendientes-por-verificar)

---

## 1. Convenciones

**Prefijos**

| Prefijo | Qué numera |
|---|---|
| `ms#` | Microservicio (lógica de negocio desplegada como contenedor propio) |
| `db#` | Cualquier almacenamiento: base relacional, no relacional, caché, motor de búsqueda, almacén de logs o volumen |
| `inf#` | Pieza de infraestructura que no contiene lógica de negocio |
| `ext#` | API externa que consume la solución |

**Frentes funcionales (colores del diagrama)**

| Dominio | Microservicios | De qué se encarga |
|---|---|---|
| **Cuenta** | ms01, ms11, ms12 | Quién es el usuario, qué puede hacer y qué contrató (identidad, perfil, suscripción, asesoría). |
| **Mercado** | ms02, ms03, ms07 | Qué se puede operar, cuándo y a qué precio (mercados, cotizaciones, alertas). |
| **Trading** | ms04, ms05, ms06 | El dinero y las órdenes (creación, ejecución en el broker, portafolio, fondos y comisiones). |
| **Transparencia** | ms08, ms09, ms10, ms14 | Que todo quede informado, registrado y medible (notificaciones, auditoría, reportes, logs). |
| **Plataforma** | ms13 | Piezas transversales que no pertenecen a un dominio de negocio (entrada, tiempo real, mensajería, contenedores). |

**Tecnologías**

| Lenguajes | Datos | Infraestructura | Externos |
|---|---|---|---|
| 🐍 Python · ☕ Java · 🟪 C# · 🐹 Go | 🐘 PostgreSQL · 🍃 MongoDB · 🟥 Redis | 🟩 Nginx · 🐇 RabbitMQ | 🦙 Alpaca · 📈 Alpha Vantage · 🔷 Polygon.io |
| 🟦 TypeScript (Node.js) · 💎 Ruby · 🐪 Perl · 💧 Elixir | 🔍 Elasticsearch · 🪵 Loki · 💾 volumen · 📂 carpeta del host | 🐳 Docker · 🚚 Grafana Alloy · ⚡ WebSocket | 📱 Twilio · ✉️ Resend · 💳 Stripe |

En las recomendaciones de lenguaje, **≈** significa empate técnico: cualquiera de los dos es la mejor opción y la diferencia la pondrá el contexto del equipo.

**Rutas de los endpoints:** las rutas públicas se exponen como `/api/<ruta>` a través de inf01; `/interno/*` solo existe en la red backend; `/webhooks/*` no usa JWT y se valida por firma del proveedor.

---

## 2. Mapa general

| ID | Microservicio | Dominio | Lenguaje recomendado | Datos | Externos |
|---|---|---|---|---|---|
| **ms01** | Identidad y Perfil | Cuenta | ☕ Java ≈ 🟪 C# | db01·bd_identidad · db05 | — |
| **ms02** | Mercados | Mercado | 🐍 Python ≈ 💎 Ruby | db01·bd_mercados · db04 · db05 | — |
| **ms03** | Datos de Mercado | Mercado | 🐹 Go | db03·mdb_mercado · db04 | ext02, ext03 |
| **ms04** | Órdenes | Trading | ☕ Java ≈ 🟪 C# | db01·bd_ordenes · db02 | — |
| **ms05** | Ejecución | Trading | 🐍 Python | db01·bd_ejecucion | ext01 |
| **ms06** | Portafolio y Fondos | Trading | ☕ Java ≈ 🟪 C# | db01·bd_portafolio · db02 · db04 | — |
| **ms07** | Alertas y Watchlist | Mercado | 🐹 Go | db01·bd_alertas · db05 · db04 | — |
| **ms08** | Notificaciones | Transparencia | 🟦 TypeScript (Node.js) ≈ 🐍 Python | db03·mdb_notificaciones | ext05, ext06, ext08 |
| **ms09** | Auditoría y Cumplimiento | Transparencia | 🐍 Python | db06 · db01·bd_cumplimiento | — |
| **ms10** | Reportes y Analítica | Transparencia | 🐍 Python | db01·bd_reportes · db02 | — |
| **ms11** | Suscripciones | Cuenta | 💎 Ruby ≈ 🐍 Python ≈ 🟦 TypeScript (Node.js) | db01·bd_suscripciones | ext07 |
| **ms12** | Asesoría (condicional) | Cuenta | 🐍 Python ≈ 💎 Ruby | db01·bd_asesoria | — |
| **ms13** | Gateway tiempo real | Plataforma | 🐹 Go ≈ 💧 Elixir | db04 · db05 | — |
| **ms14** | Procesador de logs | Transparencia | 🐪 Perl | db15 · db07 → db06 | — |

---

## 3. Microservicios (ms01–ms14)

### ms01 · Identidad y Perfil

**Dominio:** Cuenta · **Lenguaje recomendado:** ☕ Java ≈ 🟪 C#

**Propósito.** Único dueño del agregado *usuario*: credenciales, segundo factor, tokens, roles, estado y perfil (datos personales, intereses, nivel y preferencias). Fusiona los antiguos servicios de autenticación y de usuarios.

**Cubre (barrido de RF):** RF-01, RF-02, RF-03, RF-04 (parcial), RF-06, RF-07, RF-08, RF-09 a RF-13, RF-14 (parcial); dispara RF-05.

#### Funcionalidades

- Registro con datos personales, intereses (mercados/sectores) y nivel (principiante/experimentado).
- Inicio de sesión con contraseña + código de verificación por correo y/o SMS (MFA).
- Generación del código MFA (guardado como hash con TTL) y bloqueo tras N intentos fallidos.
- Emisión de access token y refresh token (JWT firmado) y rotación del refresh token.
- Revocación de tokens (logout, usuario restringido) mediante lista de revocación con TTL.
- Verificación de tokens para el gateway (subpetición `auth_request`) y publicación de llaves públicas (JWKS).
- Gestión de roles: inversionista, comisionista, administrador, legal/cumplimiento y junta directiva.
- Estado del usuario: activo u *Operaciones Restringidas*; reacciona a `UsuarioRestringido`.
- Perfil: preferencias de notificación (eventos y canales), de visualización del portafolio y de operaciones (tipo de orden por defecto, límite diario, doble autorización).
- Marca de usuario *premium* en el token al recibir `SuscripcionActivada`.
- Publicación de cambios del usuario para que otros servicios mantengan su propia copia.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/auth/registro` | Crea el usuario con su perfil inicial, intereses y nivel; publica `UsuarioRegistrado`. |
| POST | `/auth/login` | Valida credenciales y solicita el envío del código MFA. |
| POST | `/auth/mfa/verificar` | Valida el código y entrega access + refresh token. |
| POST | `/auth/mfa/reenviar` | Reenvía el código, con límite de intentos. |
| POST | `/auth/token/refrescar` | Rota el refresh token y entrega un access token nuevo. |
| POST | `/auth/logout` | Revoca el token actual. |
| GET | `/auth/verificar` | Subpetición de Nginx: valida firma, expiración y revocación del token. |
| GET | `/.well-known/jwks.json` | Llaves públicas para validar los JWT. |
| GET · PATCH | `/usuarios/me` | Consulta o actualiza los datos personales. |
| GET · PUT | `/usuarios/me/intereses` | Intereses de mercado y sector. |
| GET · PUT | `/usuarios/me/preferencias/notificaciones` | Eventos a notificar y canales (SMS, Email, WhatsApp). |
| GET · PUT | `/usuarios/me/preferencias/visualizacion` | Tipo de vista, orden y ocultar activos de menor peso. |
| GET · PUT | `/usuarios/me/preferencias/operaciones` | Tipo de orden por defecto, límite diario y doble autorización. |
| PUT · DELETE | `/usuarios/me/avatar` | Sube (PNG, JPG/JPEG, WebP → PNG circular con transparencia en db21) o quita la foto de perfil (AUD-232). |
| GET | `/usuarios/{id}/avatar` | Imagen de perfil: foto o avatar predeterminado de color derivado del UUID; permisos comisionista ↔ cliente con ms12. |
| GET | `/admin/usuarios` | Listado de usuarios con filtros (administrador). |
| PATCH | `/admin/usuarios/{id}/roles` | Asigna o retira roles. |
| PATCH | `/admin/usuarios/{id}/estado` | Cambia el estado: activo u Operaciones Restringidas. |

#### Datos, eventos e integraciones

- 💾 db01 · `bd_identidad`: usuarios, credenciales (hash), roles, perfil, intereses, preferencias, outbox.
- 💾 db05 · `mfa:{userId}`, `mfa:intentos:{userId}`, `jwt:deny:{jti}`.
- ☁️ db21 · contenedor `avatares`: avatar predeterminado (SVG) y foto de perfil (PNG circular) por usuario (AUD-232).
- **Publica:** `UsuarioRegistrado`, `PreferenciasActualizadas`, `UsuarioEstadoCambiado`
- **Consume:** UsuarioRestringido / RestriccionLevantada (ms09); SuscripcionActivada / SuscripcionCancelada (ms11); CuentaBrokerCreada (ms05)
- **Externo:** El código MFA se entrega por ms08 mediante un endpoint interno síncrono, nunca por el bus de eventos.

#### Lenguajes recomendados

1. ☕ **Java** — *empate técnico con 🟪 C#*

   Es el servicio con mayor superficie de ataque, así que conviene el ecosistema con más controles de seguridad listos y auditados. Spring Security cubre autenticación, autorización por rol y por método, codificadores de contraseña (bcrypt/argon2) y protección ante ataques comunes; Spring Authorization Server emite tokens estándar (OAuth2/OIDC) con su JWKS, de modo que cualquier servicio, en cualquier lenguaje, valida el token sin preguntarle a ms01. La integración con PostgreSQL (JPA) y Redis es madura, y el rendimiento de la JVM aguanta bien estar en el camino caliente de `auth_request`.

2. 🟪 **C#** — *empate técnico con ☕ Java*

   ASP.NET Core Identity trae de fábrica gestión de usuarios y roles, bloqueo por intentos fallidos y doble factor; es tan completo como Spring Security. No queda por debajo en capacidad: queda segundo solo porque ambos son equivalentes y Java tiene más material para emisión de tokens OIDC propios.

3. 🐍 **Python**

   Django trae modelo de usuarios, hashing seguro y panel de administración (útil para roles y estados); `djangorestframework-simplejwt` y `django-otp` cubren JWT y MFA. No es la mejor opción porque emitir tokens estándar con JWKS y rotación exige ensamblar varias librerías de terceros, y su rendimiento por proceso es menor en un servicio que se consulta en cada petición (mitigable con caché en Nginx).


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Alta cohesión / responsabilidad única** | Identidad y perfil son el mismo agregado *usuario*: el registro es una sola transacción local, sin coordinar dos servicios. |
| **Mínimo privilegio** | Cada rol recibe en el token solo los permisos que necesita; los demás servicios autorizan con esos claims. |
| **Defensa en profundidad** | Contraseña + MFA + revocación + límite de peticiones en Nginx: si una capa falla, las otras siguen. |
| **Diseño sin estado (stateless)** | Con JWT no hay sesión compartida; se pueden levantar réplicas. Solo la lista de revocación vive en db05. |
| **Minimización de datos sensibles** | El código MFA no pasa por RabbitMQ: no queda en colas, DLQ ni en la auditoría. Se guarda como hash y expira. |
| **Comunicación por eventos** | Los demás servicios reciben `PreferenciasActualizadas` y guardan su copia; no consultan a ms01 en cada envío. |

> **Nota.** Alternativa de no construir: Keycloak (Java) como proveedor de identidad listo (MFA, roles, OIDC), dejando en ms01 solo el perfil.

---

### ms02 · Mercados

**Dominio:** Mercado · **Lenguaje recomendado:** 🐍 Python ≈ 💎 Ruby

**Propósito.** Fuente única de verdad de la información *estática* de los mercados: qué mercados y acciones están habilitados, sus zonas horarias, horarios, feriados y restricciones, y si un mercado está abierto ahora.

**Cubre (barrido de RF):** RF-15, RF-16 (propiedades estáticas), RF-17, RF-18; dispara RF-19 y RF-20.

#### Funcionalidades

- Catálogo de mercados (NYSE, NASDAQ, LSE, TSE, ASX, según el alcance que se defina) con su zona horaria.
- Catálogo de acciones habilitadas por mercado con propiedades estáticas: ticker, nombre de la empresa y sector.
- Horario regular de apertura y cierre, feriados y horarios especiales.
- Restricciones temporales sobre un mercado o una acción.
- Respuesta a "¿está abierto?" y cálculo de la próxima apertura (para el encolado fuera de horario).
- Scheduler con líder único que publica `MercadoAbierto` y `MercadoCerrado` exactamente una vez.
- Módulo de administración para modificar horarios y publicar `HorarioMercadoCambiado` (escenario 7).
- Caché del estado abierto/cerrado en db04 para lecturas rápidas de ms04 y del frontend.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/mercados` | Lista de mercados con su estado actual. |
| GET | `/mercados/{codigo}` | Detalle: zona horaria, horario y restricciones vigentes. |
| GET | `/mercados/{codigo}/estado` | Abierto/cerrado y próxima apertura. |
| GET | `/mercados/{codigo}/calendario` | Feriados y horarios especiales. |
| GET | `/mercados/{codigo}/acciones` | Acciones habilitadas en el mercado. |
| GET | `/acciones/{ticker}` | Propiedades estáticas de una acción. |
| PUT | `/admin/mercados/{codigo}/horario` | Modifica apertura/cierre y publica `HorarioMercadoCambiado`. |
| POST | `/admin/mercados/{codigo}/feriados` | Registra un feriado u horario especial. |
| POST · DELETE | `/admin/mercados/{codigo}/restricciones` | Crea o retira una restricción temporal. |
| POST · DELETE | `/admin/mercados/{codigo}/acciones/{ticker}` | Habilita o deshabilita una acción. |

#### Datos, eventos e integraciones

- 💾 db01 · `bd_mercados`: mercados, acciones, horarios, feriados, restricciones, outbox.
- 💾 db04 · `mercado:{codigo}:estado`.
- 💾 db05 · `lock:scheduler-mercados` (elección de líder).
- **Publica:** `MercadoAbierto`, `MercadoCerrado`, `HorarioMercadoCambiado`

#### Lenguajes recomendados

1. 🐍 **Python** — *empate técnico con 💎 Ruby*

   Es un servicio de configuración con poca carga y mucho CRUD administrativo. Django Admin entrega casi gratis el "módulo de configuración de mercados con interfaz intuitiva" que pide el escenario 7; `zoneinfo` (biblioteca estándar) resuelve zonas horarias y cambios de horario de verano, y el scheduler se implementa con APScheduler o Celery beat usando el lock de db05.

2. 💎 **Ruby** — *empate técnico con 🐍 Python*

   Rails con ActiveAdmin da el mismo panel administrativo con muy poco código, y `ActiveSupport::TimeZone` es de las mejores APIs de zonas horarias. Queda segundo solo por empate.

3. ☕ **Java**

   Quartz Scheduler en modo clúster (JobStore JDBC) garantiza de forma nativa que cada disparo ocurra en un solo nodo, que es justo el problema del líder único. No es la mejor opción porque para un servicio mayormente CRUD el costo de arranque y el código adicional de la JVM no se compensan.


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Fuente única de verdad** | Los horarios viven en un solo lugar; los demás consultan o reciben eventos, nadie duplica calendarios. |
| **Configuración sobre código** | Cambiar un horario o un feriado no requiere desplegar (RNF-14). |
| **Exclusión mutua (líder único)** | La apertura de un mercado se anuncia una sola vez aunque haya varias réplicas; evita liberar órdenes encoladas dos veces. |
| **Separación por tasa de cambio** | Lo estático (ms02) y lo que cambia cada segundo (ms03) están separados: un cambio de precio no toca el catálogo y viceversa. |

---

### ms03 · Datos de Mercado

**Dominio:** Mercado · **Lenguaje recomendado:** 🐹 Go

**Propósito.** Trae los precios del proveedor externo, los normaliza a un modelo interno estable y los distribuye: ticks en tiempo real por Redis y consultas de cotización e histórico para el dashboard.

**Cubre (barrido de RF):** RF-16 (precio, volumen, capitalización), RF-21, RF-22; origen de RF-23.

#### Funcionalidades

- Conexión por WebSocket al proveedor de datos y reconexión automática.
- Normalización a modelo interno: ticker, último precio, bid, ask, spread, volumen y marca de tiempo.
- Publicación de cada tick en el canal `ticks.{ticker}` de db04.
- Caché de la última cotización (`cot:{ticker}`) y de consultas de histórico (`hist:*`).
- Descarga y almacenamiento de series históricas (barras OHLCV) en db03.
- Indicadores básicos por acción: volumen, variación, capitalización de mercado.
- Detección de fluctuaciones significativas y publicación de `FluctuacionSignificativa`.
- Cambio de proveedor mediante el puerto `ProveedorCotizaciones`, sin tocar el dominio.
- Control de cuota del proveedor (limitar llamadas REST y servir desde caché).

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/cotizaciones/{ticker}` | Última cotización desde la caché. |
| GET | `/cotizaciones?tickers=A,B,C` | Cotizaciones de varias acciones. |
| GET | `/historico/{ticker}?rango=&intervalo=` | Serie histórica OHLCV para gráficos. |
| GET | `/acciones/{ticker}/indicadores` | Volumen, variación y capitalización. |
| GET | `/admin/proveedor/estado` | Salud de la conexión y consumo de cuota del proveedor. |

#### Datos, eventos e integraciones

- 💾 db03 · `mdb_mercado`: series históricas.
- 💾 db04 · `cot:{ticker}`, `hist:*`, canal `ticks.{ticker}`.
- **Publica:** `ticks.{ticker} (Redis Pub/Sub, db04)`, `FluctuacionSignificativa (RabbitMQ)`
- **Externo:** ext02 Alpaca Market Data (principal)
- **Externo:** ext03 Alpha Vantage y ext04 Polygon.io (alternativas detrás del mismo puerto)

#### Lenguajes recomendados

1. 🐹 **Go**

   Es un servicio de ingesta continua: conexiones WebSocket largas, muchos mensajes pequeños por segundo y reenvío inmediato. Las goroutines hacen barata la concurrencia (una por conexión o por etapa), el consumo de memoria es bajo, las pausas del recolector de basura son cortas y la imagen Docker es un binario pequeño. Alpaca mantiene un SDK oficial en Go con streaming de datos de mercado.

2. 🟦 **TypeScript (Node.js)**

   El event loop de Node es muy eficiente para I/O de streaming y JSON, y Alpaca tiene SDK oficial para JavaScript. No es la mejor opción porque todo corre en un hilo de CPU: en picos de mensajes la normalización compite con la recepción y suben las latencias.

3. 🐍 **Python**

   `alpaca-py` es el SDK oficial más completo de Alpaca y Python facilita calcular indicadores con pandas. No es la mejor opción porque su rendimiento por proceso es menor (GIL) y para el mismo volumen se necesitan más réplicas.


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Inversión de dependencias (puerto/adaptador)** | Cambiar Alpaca Data por Alpha Vantage o Polygon es escribir un adaptador nuevo, no reescribir el servicio. |
| **Capa anticorrupción** | El resto del sistema ve siempre el mismo modelo de cotización aunque el proveedor cambie su formato. |
| **Productor desacoplado (Pub/Sub)** | ms03 publica ticks sin saber quién los consume (ms07, ms13); agregar consumidores no lo modifica. |
| **Datos efímeros por diseño** | No se persiste cada tick, solo el último y los históricos: un tick perdido lo reemplaza el siguiente. |
| **Protección de recursos externos** | La caché evita agotar la cuota del proveedor y absorbe picos de consultas del dashboard. |

> **Nota.** Con el plan gratuito de Alpaca los datos en tiempo real provienen de IEX (una sola bolsa), no del consolidado SIP; documentarlo como restricción.

---

### ms04 · Órdenes

**Dominio:** Trading · **Lenguaje recomendado:** ☕ Java ≈ 🟪 C#

**Propósito.** Núcleo del negocio: recibe, valida y gobierna el ciclo de vida de cada orden, orquesta la saga de compra/venta y deja la trazabilidad de cada transición.

**Cubre (barrido de RF):** RF-20, RF-24 a RF-28, RF-30 a RF-35, RF-37, RF-38.

#### Funcionalidades

- Creación de órdenes de compra y venta: Market, Limit, Stop Loss y Take Profit.
- Previsualización: total, comisión y resultado de las validaciones antes de confirmar.
- Cadena de validación: mercado abierto → usuario no restringido → límite diario → fondos o acciones suficientes (ms06) → doble autorización si es grande.
- Confirmación explícita del usuario y, para órdenes grandes, segunda autorización.
- Máquina de estados: Pendiente, Enviada, Firmada por Comisionista, En Ejecución, Cancelada, Rechazada, Expirada, En Revisión, Fallida, Detenida; historial de transiciones con actor y hora.
- Orquestación de la saga: reservar saldo → enviar a ejecución → confirmar o compensar (liberar reserva).
- Encolado fuera de horario con confirmación del usuario y liberación al recibir `MercadoAbierto`.
- Cancelación de órdenes pendientes, validando con ms05 que el broker no las haya procesado.
- Paso automático a *En Revisión* ante `HorarioMercadoCambiado`.
- Expiración de órdenes según su vigencia.
- Recepción de órdenes firmadas por comisionista (`OrdenFirmada` de ms12).
- Historial de órdenes con filtros y outbox transaccional para todos sus eventos.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/ordenes/previsualizar` | Calcula total, comisión y validaciones sin crear la orden. |
| POST | `/ordenes` | Crea la orden; si el mercado está cerrado exige la confirmación de encolado. |
| GET | `/ordenes` | Historial con filtros (estado, ticker, fechas). |
| GET | `/ordenes/pendientes` | Órdenes pendientes y encoladas. |
| GET | `/ordenes/{id}` | Detalle de la orden y su ejecución. |
| GET | `/ordenes/{id}/estados` | Historial de transiciones (quién, cuándo, por qué). |
| POST | `/ordenes/{id}/autorizar` | Segunda autorización de una orden grande. |
| POST | `/ordenes/{id}/cancelar` | Cancela si el mercado todavía no la procesó. |

#### Datos, eventos e integraciones

- 💾 db01 · `bd_ordenes`: órdenes, transiciones, encoladas, outbox, inbox.
- 💾 db02 · lecturas del historial.
- **Publica:** `OrdenCreada`, `OrdenLista`, `OrdenEstadoCambiado`, `OrdenCancelada`
- **Consume:** OrdenEjecutada / OrdenRechazada (ms05); MercadoAbierto / HorarioMercadoCambiado (ms02); OrdenFirmada (ms12); UsuarioEstadoCambiado (ms01)

#### Lenguajes recomendados

1. ☕ **Java** — *empate técnico con 🟪 C# (Kotlin es igual de válido sobre la JVM)*

   Es el servicio con el dominio más rico y las reglas más críticas. El tipado fuerte permite modelar el agregado *Orden* y objetos de valor como *Dinero* (con `BigDecimal`) para que una regla inválida no compile. Spring maneja transacciones ACID de forma madura, Spring Statemachine modela los diez estados y sus transiciones, y el ecosistema tiene patrones probados de outbox y sagas sobre RabbitMQ.

2. 🟪 **C#** — *empate técnico con ☕ Java*

   C# tiene `decimal` nativo en base 10, ideal para dinero, y MassTransit trae listas la máquina de estados de saga y el transactional outbox para RabbitMQ: probablemente es la pila que exige menos código propio para este servicio. Queda segundo solo por empate.

3. 🐹 **Go**

   Rendimiento alto y despliegue simple. No es la mejor opción porque modelar un dominio rico, la máquina de estados y la saga requiere más código manual, y no tiene decimal nativo (se usa `shopspring/decimal`).


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Agregado con invariantes (DDD)** | Las reglas de compra/venta y las transiciones válidas viven en un solo objeto; ningún otro servicio puede dejar una orden en un estado imposible. |
| **Arquitectura hexagonal (inversión de dependencias)** | El dominio se prueba sin RabbitMQ, sin base de datos y sin Alpaca. |
| **Fallar rápido (fail fast)** | La cadena de validación rechaza antes de reservar saldo o enviar al broker. |
| **Abierto/cerrado (filtros de validación)** | Agregar una regla nueva (por ejemplo, una restricción del cliente) es agregar un filtro, no modificar los existentes. |
| **Consistencia local + outbox** | El evento sale si y solo si la orden se guardó: no hay órdenes sin evento ni eventos sin orden. |
| **Saga con compensación** | Si la ejecución falla, la reserva de saldo se libera de forma automática y trazable. |
| **Trazabilidad por diseño** | Cada transición guarda actor, hora y motivo: alimenta RF-68 y el no repudio. |

---

### ms05 · Ejecución

**Dominio:** Trading · **Lenguaje recomendado:** 🐍 Python

**Propósito.** Única pieza del sistema que habla con el broker. Crea las cuentas de los usuarios en Alpaca, envía las órdenes, recibe sus ejecuciones y traduce todo al modelo interno.

**Cubre (barrido de RF):** RF-05, RF-36; soporta RF-30, RF-31 y RF-34.

#### Funcionalidades

- Creación de la cuenta del usuario en Alpaca al recibir `UsuarioRegistrado` y guardado del mapeo usuario ↔ cuenta.
- Envío de órdenes con un identificador de cliente igual al ID interno (idempotencia ante reintentos).
- Uso de los tipos de orden nativos del broker cuando los soporta (limit, stop), en lugar de dispararlos internamente.
- Consumo del flujo de eventos del broker: ejecución parcial, total, rechazo, cancelación.
- Traducción de estados del broker a los estados internos del enunciado.
- Cancelación en el broker y consulta de estado para validar cancelaciones.
- Reintentos con espera exponencial y respeto del límite de peticiones del broker.
- Conciliación periódica entre órdenes abiertas internas y las del broker.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/interno/ordenes/{id}/estado-externo` | Estado de la orden en el broker (lo usa ms04 antes de cancelar). |
| POST | `/interno/ordenes/{id}/cancelar` | Solicita la cancelación en el broker. |
| GET | `/interno/cuentas/{usuarioId}` | Estado de la cuenta del usuario en el broker. |
| POST | `/admin/conciliacion` | Dispara una conciliación manual. |
| GET | `/admin/broker/estado` | Salud de la conexión con el broker. |

#### Datos, eventos e integraciones

- 💾 db01 · `bd_ejecucion`: mapeo de cuentas y de órdenes (ID interno ↔ ID externo), registro de llamadas, inbox.
- **Publica:** `OrdenEjecutada`, `OrdenEjecucionParcial`, `OrdenRechazada`, `CuentaBrokerCreada`
- **Consume:** OrdenLista (ms04); UsuarioRegistrado (ms01)
- **Externo:** ext01 Alpaca Broker API

#### Lenguajes recomendados

1. 🐍 **Python**

   `alpaca-py` es el SDK oficial más completo y mantenido de Alpaca: en un solo paquete trae Trading, Market Data y **Broker API**, que es la API que permite crear cuentas para usuarios finales (lo que pide el enunciado), además del streaming de eventos. El servicio es casi todo I/O (llamadas HTTP y un flujo de eventos), así que el menor rendimiento de Python no es limitante, y tener el SDK oficial reduce el riesgo de interpretar mal la API del broker.

2. 🐹 **Go**

   SDK oficial de Alpaca en Go y concurrencia excelente para el flujo de eventos y un pool de trabajadores. No es la mejor opción porque hay que verificar que el SDK cubra la Broker API; si no, esos endpoints requieren un cliente HTTP propio.

3. 🟪 **C#**

   SDK oficial de Alpaca para .NET (`Alpaca.Markets`) y tipado fuerte. Misma salvedad que Go: verificar la cobertura de la Broker API.


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Capa anticorrupción** | Ningún otro servicio conoce el modelo ni los estados del broker; si Alpaca cambia, cambia solo ms05. |
| **Puerto/adaptador (`BrokerEjecucion`)** | Permite cambiar de broker o usar un broker simulado en las pruebas. |
| **Idempotencia** | El ID de cliente igual al ID interno evita órdenes duplicadas cuando hay reintentos. |
| **Aislamiento de fallos (bulkhead)** | Si el broker no responde, las órdenes esperan en su cola sin afectar al resto del sistema. |
| **Conciliación** | Detecta y corrige diferencias entre lo que cree el sistema y lo que sabe el broker. |

> **Nota.** Para crear cuentas por usuario se necesita la **Broker API** de Alpaca (con sandbox), no la Trading API, que opera una sola cuenta propia.

---

### ms06 · Portafolio y Fondos

**Dominio:** Trading · **Lenguaje recomendado:** ☕ Java ≈ 🟪 C#

**Propósito.** Libro contable del usuario: posiciones, saldo disponible y reservado, movimientos, comisiones (incluye el antiguo servicio de Comisiones como módulo) y ganancias o pérdidas.

**Cubre (barrido de RF):** RF-26 (validación de fondos), RF-29, RF-39 a RF-49.

#### Funcionalidades

- Posiciones por usuario: cantidad, precio promedio de compra y valor actual (con la cotización de db04).
- Saldo disponible, reservado y total.
- Reserva y liberación de saldo, llamada de forma síncrona por la saga de ms04.
- Validación de fondos suficientes (compra) y de acciones suficientes (venta).
- Libro de movimientos inmutable: compra, venta, comisión, reserva y liberación.
- Cálculo de comisión: porcentaje parametrizable por mercado (2 % por defecto) sobre precio × cantidad.
- División parametrizable cuando hay comisionista (60 % Acciones UD, 40 % comisionista) y redondeo a 2 decimales.
- Previsualización de comisión para ms04 y desglose por transacción para el usuario.
- Liquidación de comisiones por comisionista.
- Ganancias y pérdidas realizadas y no realizadas por periodo.
- Conciliación del saldo interno con la cuenta del broker.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/portafolio` | Posiciones con valorización y % de ganancia o pérdida. |
| GET | `/portafolio/posiciones/{ticker}` | Detalle de una posición. |
| GET | `/fondos/saldo` | Disponible, reservado y total. |
| GET | `/fondos/movimientos` | Libro de movimientos con filtros. |
| GET | `/fondos/movimientos/{id}` | Desglose: valor, comisión Acciones UD y comisión del comisionista. |
| GET | `/pyg?desde=&hasta=` | Ganancias y pérdidas en el periodo. |
| GET | `/comisionistas/me/liquidaciones` | Liquidación del comisionista autenticado. |
| GET · PUT | `/admin/comisiones/parametros` | Porcentaje por mercado y división entre Acciones UD y comisionista. |
| POST | `/interno/fondos/validar` | Valida fondos o acciones (ms04). |
| POST | `/interno/comisiones/calcular` | Calcula la comisión de una orden (ms04). |
| POST · DELETE | `/interno/reservas` | Crea o libera una reserva de saldo (saga de ms04). |

#### Datos, eventos e integraciones

- 💾 db01 · `bd_portafolio`: posiciones, cuentas de saldo, movimientos, reservas, parámetros de comisión, inbox, outbox.
- 💾 db02 · lecturas de movimientos.
- 💾 db04 · lectura de `cot:{ticker}` para valorizar.
- **Publica:** `SaldoActualizado`, `PortafolioActualizado`, `ComisionLiquidada`
- **Consume:** OrdenEjecutada (ms05); OrdenCancelada (ms04); OrdenRechazada (ms05)

#### Lenguajes recomendados

1. ☕ **Java** — *empate técnico con 🟪 C#*

   Es dinero: la prioridad es la corrección bajo concurrencia. `BigDecimal` evita errores de punto flotante y las transacciones ACID con bloqueo pesimista (`SELECT … FOR UPDATE` vía JPA) impiden el doble gasto cuando llegan dos órdenes a la vez. El tipado fuerte hace difícil mezclar montos con otros números por error.

2. 🟪 **C#** — *empate técnico con ☕ Java*

   `decimal` nativo de 28–29 dígitos en base 10 y control de concurrencia de EF Core: misma corrección con menos ceremonia. Queda segundo solo por empate.

3. 🐍 **Python**

   `Decimal` de la biblioteca estándar y `select_for_update` del ORM de Django dan la misma corrección. No es la mejor opción porque rinde menos con muchas escrituras concurrentes y su tipado opcional deja más riesgo de mezclar `float` con `Decimal`.


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Libro inmutable (append-only)** | El saldo se puede reconstruir sumando movimientos y nada se borra: base del no repudio y de la auditoría. |
| **Consistencia fuerte local** | Con bloqueos en la transacción el saldo nunca queda negativo ni se reserva dos veces. |
| **Idempotencia (inbox por `event_id`)** | Un `OrdenEjecutada` entregado dos veces por RabbitMQ no descuenta dos veces. |
| **Configuración externa** | El 2 % y la división 60/40 se cambian sin desplegar (RF-44 a RF-46). |
| **Alta cohesión** | La comisión se calcula donde se liquida: no hay que coordinar otro servicio para mover dinero. |

---

### ms07 · Alertas y Watchlist

**Dominio:** Mercado · **Lenguaje recomendado:** 🐹 Go

**Propósito.** Gestiona las listas de observación y las reglas de alerta de precio de cada usuario y las evalúa contra el flujo de precios en tiempo real.

**Cubre (barrido de RF):** RF-58, RF-59, RF-60.

#### Funcionalidades

- Watchlist: agregar y quitar acciones (funcionalidad premium).
- Reglas de alerta por encima o por debajo de un umbral, y por movimientos de activos observados.
- Verificación de premium con el claim del token y los eventos de ms11.
- Índice de reglas en db05 como conjuntos ordenados por umbral, reconstruible desde db01.
- Evaluación de cada tick con consultas de rango (sin recorrer todas las reglas).
- Disparo único por regla (o con tiempo de enfriamiento si es recurrente).
- Publicación de `AlertaDisparada` y registro del historial de disparos.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/watchlist` | Acciones observadas por el usuario. |
| POST · DELETE | `/watchlist/{ticker}` | Agrega o quita una acción. |
| GET · POST | `/alertas` | Lista o crea reglas (ticker, dirección, umbral). |
| PATCH · DELETE | `/alertas/{id}` | Edita, pausa o elimina una regla. |
| GET | `/alertas/{id}/historial` | Disparos de la regla. |
| POST | `/admin/alertas/reindexar` | Reconstruye el índice de db05 desde db01. |

#### Datos, eventos e integraciones

- 💾 db01 · `bd_alertas`: watchlists, reglas e historial (fuente de verdad).
- 💾 db05 · `alertas:{ticker}:bajo` y `alertas:{ticker}:sobre` (índice).
- 💾 db04 · suscripción a `ticks.*`.
- **Publica:** `AlertaDisparada`
- **Consume:** ticks.{ticker} (db04); SuscripcionActivada / SuscripcionCancelada (ms11)

#### Lenguajes recomendados

1. 🐹 **Go**

   Es un consumidor de alta frecuencia: cada tick dispara una consulta a Redis y, si aplica, un evento. Go da latencia baja y estable, concurrencia simple para consumir y publicar en paralelo, y `go-redis` es un cliente maduro. El binario liviano facilita levantar réplicas si crecen los tickers.

2. 🟦 **TypeScript (Node.js)**

   El modelo reactivo de Node con `ioredis` encaja bien con un flujo de mensajes. No es la mejor opción porque es un solo hilo: si las reglas dejan de ser simples rangos y requieren cálculo, se nota.

3. 🐍 **Python**

   Como Redis hace el trabajo pesado con los conjuntos ordenados, `asyncio` + `redis-py` alcanza. No es la mejor opción por su mayor latencia y menor throughput por proceso.


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Fuente de verdad separada del índice** | db01 manda; db05 solo acelera. Si se pierde el índice, se reconstruye. |
| **Estructura de datos acorde al problema** | Los conjuntos ordenados por umbral evalúan miles de reglas en tiempo logarítmico: responde a la preocupación de la reunión por los múltiples clientes con objetivos personalizados. |
| **Consumidor sin estado** | Se puede reiniciar o escalar sin perder reglas. |
| **Desacoplamiento** | Solo emite `AlertaDisparada`; no sabe si la alerta llega por SMS, correo o pantalla. |

> **Nota.** Las alertas solo notifican; las órdenes condicionales (limit, stop, take profit) las ejecuta el broker vía ms05, no este servicio.

---

### ms08 · Notificaciones

**Dominio:** Transparencia · **Lenguaje recomendado:** 🟦 TypeScript (Node.js) ≈ 🐍 Python

**Propósito.** Convierte eventos de negocio en mensajes para el usuario por el canal que eligió, y guarda la evidencia de cada envío.

**Cubre (barrido de RF):** RF-11, RF-19, RF-57, RF-60 (envío), RF-63 a RF-66.

#### Funcionalidades

- Consumo de eventos: órdenes, saldo, alertas, apertura y cierre de mercados, cambios de horario, cancelaciones, suscripción, anomalías.
- Copia local de preferencias de cada usuario (desde `PreferenciasActualizadas`).
- Resolución de destinatarios: el usuario, los suscritos a un mercado, el comisionista, cumplimiento.
- Plantillas por evento y por canal.
- Envío por SMS y WhatsApp (Twilio), por correo (Resend; antes SendGrid, cambiado el 27-oct) y por Telegram (bot con long polling).
- Envío inmediato del código MFA por endpoint interno, sin pasar por el bus.
- Resumen diario de operaciones programado para quien lo pidió.
- Reintentos con espera, cola de mensajes muertos y deduplicación.
- Historial de envíos con su estado de entrega.
- Control de cuotas de los proveedores (plan gratuito).

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/notificaciones` | Historial de notificaciones del usuario. |
| GET | `/notificaciones/{id}` | Detalle y estado de entrega. |
| POST | `/interno/envios/mfa` | Envío inmediato del código MFA (solo ms01, red interna). |
| POST | `/interno/envios` | Envío bajo demanda (reportes, administración). |
| GET · PUT | `/admin/plantillas/{id}` | Consulta o edita una plantilla. |
| GET | `/admin/envios/fallidos` | Envíos fallidos o en cola de mensajes muertos. |
| POST | `/admin/envios/{id}/reintentar` | Reintenta un envío. |
| POST | `/webhooks/twilio/estado` | Callback de estado de entrega del proveedor. |

#### Datos, eventos e integraciones

- 💾 db03 · `mdb_notificaciones`: plantillas, preferencias replicadas e historial de envíos.
- **Consume:** Prácticamente todos los eventos de negocio (vhost `/soporte`)
- **Externo:** ext05 Twilio (SMS y WhatsApp)
- **Externo:** ext06 Resend (correo)
- **Externo:** ext08 Telegram Bot API (canal adicional, se apaga con `TELEGRAM_ACTIVO`)

#### Lenguajes recomendados

1. 🟦 **TypeScript (Node.js)** — *empate técnico con 🐍 Python*

   El servicio es I/O puro: consumir de la cola, renderizar una plantilla y llamar una API externa. El event loop de Node maneja muchas llamadas HTTP concurrentes con pocos recursos; Twilio y SendGrid tienen SDK oficial para Node, y hay motores de plantillas maduros para correo (Handlebars, MJML).

2. 🐍 **Python** — *empate técnico con 🟦 TypeScript*

   SDKs oficiales de Twilio y SendGrid, Jinja2 para plantillas y clientes maduros de RabbitMQ. Igual de adecuado; queda segundo solo por empate.

3. 💎 **Ruby**

   SDKs oficiales de Twilio y SendGrid y ActionMailer para plantillas de correo. No es la mejor opción por su menor rendimiento por proceso en I/O concurrente y una comunidad más pequeña de consumidores de RabbitMQ.


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Consumidor reactivo (event-driven)** | Ningún servicio llama a Notificaciones: publican eventos y este servicio reacciona. Cumple RF-63 sin acoplar a nadie. |
| **Abierto/cerrado (canales como plugins)** | Agregar un canal (por ejemplo, push) es agregar un adaptador, no tocar el núcleo. |
| **Idempotencia y deduplicación** | Un reintento no envía dos SMS iguales. |
| **Aislamiento de fallos** | Vive en `/soporte` con DLQ y límite de cola: si Twilio se cae, las órdenes siguen fluyendo. |
| **Minimización de datos** | El código MFA llega por un endpoint interno y no queda en colas ni auditoría. |

---

### ms09 · Auditoría y Cumplimiento

**Dominio:** Transparencia · **Lenguaje recomendado:** 🐍 Python

**Propósito.** Registro inmutable de todo lo que pasa en el negocio, trazabilidad completa de cada orden y detección de comportamientos que requieren revisión regulatoria.

**Cubre (barrido de RF):** RF-67 a RF-72, RF-73 (consulta).

#### Funcionalidades

- Consumo de todos los eventos de negocio y almacenamiento append-only en Elasticsearch.
- Encadenamiento por hash de los registros (cada uno incluye el hash del anterior) para evidenciar manipulación.
- Trazabilidad de cada orden: quién la creó, quién la validó, qué comisionista la firmó, cuándo se envió al mercado, cómo se ejecutó y con qué condiciones de mercado.
- Búsqueda con filtros por usuario, periodo, activo, tipo de evento y estado.
- Reporte de auditoría: resumen de actividad, comparativa con el promedio de la plataforma y operaciones anómalas.
- Motor de reglas de anomalías como plugins: spoofing, wash trading, volumen atípico en ventana corta.
- Alerta a cumplimiento y restricción automática del usuario (`UsuarioRestringido`).
- Gestión de investigaciones: abrir, documentar, cerrar y levantar la restricción.
- Política de retención según la normativa.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/auditoria/eventos` | Búsqueda con filtros (usuario, fechas, tipo, activo). |
| GET | `/auditoria/ordenes/{id}/traza` | Trazabilidad completa de una orden. |
| GET | `/auditoria/usuarios/{id}/actividad?dias=30` | Actividad del usuario y métricas frente al promedio. |
| POST | `/auditoria/reportes` | Genera un reporte de auditoría. |
| GET | `/auditoria/reportes/{id}` | Descarga el reporte. |
| GET | `/cumplimiento/alertas` | Anomalías detectadas. |
| POST · PATCH | `/cumplimiento/investigaciones` | Abre o actualiza una investigación. |
| POST | `/cumplimiento/usuarios/{id}/restringir` | Restricción manual. |
| POST | `/cumplimiento/usuarios/{id}/levantar-restriccion` | Levanta la restricción al cerrar la investigación. |
| GET · PUT | `/admin/reglas-anomalia` | Activa y parametriza las reglas. |

#### Datos, eventos e integraciones

- 💾 db06 · índices `auditoria-*` (append-only).
- 💾 db01 · `bd_cumplimiento`: investigaciones y parámetros de reglas.
- **Publica:** `AnomaliaDetectada`, `UsuarioRestringido`, `RestriccionLevantada`
- **Consume:** Todos los eventos de negocio (vhost `/soporte`)

#### Lenguajes recomendados

1. 🐍 **Python**

   La parte difícil es analizar comportamiento: comparar a un usuario contra el promedio, trabajar con ventanas de tiempo y estadísticas. pandas y NumPy lo hacen directo, scikit-learn permite pasar de reglas a modelos de detección si se necesita, el cliente oficial de Elasticsearch es maduro y cargar reglas como plugins es trivial en un lenguaje dinámico.

2. ☕ **Java**

   Elasticsearch está escrito en Java y su cliente oficial es de primera; Drools es un motor de reglas maduro que encaja con el enfoque de reglas como plugins. No es la mejor opción porque el análisis estadístico exploratorio es bastante más verboso y lento de iterar que en Python.

*Solo se listan 2: no hay una tercera opción que aporte algo real para esta necesidad.*

#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Inmutabilidad (append-only)** | Nada se edita ni se borra: es la evidencia del no repudio. |
| **Separación de funciones** | Legal y cumplimiento consultan e investigan, pero no pueden modificar el registro. |
| **Abierto/cerrado (reglas como plugins)** | Una nueva regla de manipulación de mercado se agrega sin tocar el núcleo. |
| **Consistencia eventual aceptada** | La auditoría nunca frena una transacción; se registra unos milisegundos después. |
| **Mínimo privilegio** | Solo el rol legal ve trazas completas con datos personales. |

> **Nota.** Divide el trabajo con ms14: ms09 analiza el comportamiento de negocio (eventos); ms14 procesa logs técnicos.

---

### ms10 · Reportes y Analítica

**Dominio:** Transparencia · **Lenguaje recomendado:** 🐍 Python

**Propósito.** Responde todas las preguntas de lectura pesada (reportes de usuario y comisionista, dashboard de la junta) sin cargar a los servicios transaccionales.

**Cubre (barrido de RF):** RF-48, RF-74, RF-75, RF-76.

#### Funcionalidades

- Modelos de lectura (CQRS) alimentados por eventos: transacciones, comisiones, usuarios, por mercado y por sector.
- Reporte del usuario: ganancias y pérdidas en el periodo, resumen de activos, transacciones y comisiones pagadas.
- Reporte del comisionista: portafolio por cliente y comisiones.
- Reporte mensual automático para quien lo pidió (con comisiones del comisionista y de Acciones UD).
- Dashboard de la junta: usuarios activos y registrados en tres trimestres, ingresos por fuente y mercado, volumen operado, tendencias por mercado y sector, tipos de usuario.
- Exportación a PDF y CSV, programada o bajo demanda.
- Reconstrucción de un modelo de lectura reprocesando eventos.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/reportes/usuario/resumen?desde=&hasta=` | Ganancias y pérdidas, activos y transacciones. |
| GET | `/reportes/usuario/comisiones` | Comisiones pagadas con desglose. |
| GET | `/reportes/comisionista/clientes` | Portafolio por cliente (rol comisionista). |
| GET | `/reportes/comisionista/comisiones` | Comisiones del comisionista. |
| GET | `/reportes/junta/dashboard?trimestres=3` | Métricas de negocio para la junta. |
| POST | `/reportes/exportaciones` | Genera un PDF o CSV. |
| GET | `/reportes/exportaciones/{id}` | Descarga la exportación. |
| POST | `/admin/reportes/reproyectar` | Reconstruye un modelo de lectura. |

#### Datos, eventos e integraciones

- 💾 db01 · `bd_reportes`: modelos de lectura desnormalizados.
- 💾 db02 · consultas pesadas sobre la réplica.
- **Consume:** OrdenEjecutada, ComisionLiquidada, SaldoActualizado, UsuarioRegistrado, SuscripcionActivada, entre otros (vhost `/soporte`)

#### Lenguajes recomendados

1. 🐍 **Python**

   Es un servicio de agregación y presentación de datos, no de alta concurrencia. pandas hace las agregaciones por trimestre, mercado y sector en pocas líneas; WeasyPrint o ReportLab generan los PDF y matplotlib o Plotly los gráficos, todo en el mismo ecosistema.

2. ☕ **Java**

   JasperReports es un motor de reportes empresarial maduro (plantillas, agrupaciones, PDF). No es la mejor opción porque iterar sobre agregaciones nuevas es más lento que en Python.

*Solo se listan 2: no hay una tercera opción que aporte algo real para esta necesidad.*

#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **CQRS (separar lectura de escritura)** | Un reporte trimestral pesado no bloquea ni ralentiza la creación de órdenes. |
| **Modelos desnormalizados por caso de uso** | El dashboard de la junta no necesita joins entre bases de otros servicios. |
| **Consistencia eventual explícita** | Cada reporte indica hasta qué momento está actualizado. |
| **Reconstrucción desde eventos** | Si cambia la definición de un reporte, se reproyecta desde los eventos. |

---

### ms11 · Suscripciones

**Dominio:** Cuenta · **Lenguaje recomendado:** 💎 Ruby ≈ 🐍 Python ≈ 🟦 TypeScript (Node.js)

**Propósito.** Gestiona el plan premium del usuario: cobro con Stripe, estado de la suscripción y habilitación de las funciones premium.

**Cubre (barrido de RF):** RF-04 y RF-14 (parcial), RF-61, RF-62.

#### Funcionalidades

- Catálogo de planes: mensual (USD 12) y anual (USD 120).
- Creación de la sesión de pago en Stripe Checkout (modo de prueba).
- Recepción de webhooks de Stripe con verificación de firma.
- Estado de la suscripción: activa, cancelada, vencida, pago fallido.
- Publicación de eventos para habilitar o deshabilitar funciones premium.
- Cancelación y acceso al portal de cliente de Stripe.
- Historial de pagos.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/suscripciones/planes` | Planes disponibles. |
| POST | `/suscripciones/checkout` | Crea la sesión de pago y devuelve la URL. |
| GET | `/suscripciones/me` | Estado actual de la suscripción. |
| POST | `/suscripciones/me/cancelar` | Cancela la renovación. |
| POST | `/suscripciones/portal` | URL del portal de cliente de Stripe. |
| GET | `/suscripciones/me/pagos` | Historial de pagos. |
| POST | `/webhooks/stripe` | Eventos de Stripe (verificados por firma, sin JWT). |

#### Datos, eventos e integraciones

- 💾 db01 · `bd_suscripciones`: suscripciones, pagos, eventos de Stripe procesados.
- **Publica:** `SuscripcionActivada`, `SuscripcionCancelada`, `PagoFallido`
- **Externo:** ext07 Stripe

#### Lenguajes recomendados

1. 💎 **Ruby** — *empate técnico con 🐍 Python y 🟦 TypeScript*

   Stripe tiene SDK oficial equivalente en los tres y el servicio es pequeño (checkout, webhooks y estado), así que ninguno es claramente superior. Ruby lleva una ventaja práctica: Stripe construyó su plataforma principalmente en Ruby y la gema `pay` de Rails resuelve suscripciones y webhooks de Stripe con muy poco código propio.

2. 🐍 **Python** — *empate técnico*

   `stripe-python` oficial y un framework liviano (FastAPI o Django) bastan. Igual de adecuado.

3. 🟦 **TypeScript (Node.js)** — *empate técnico*

   `stripe-node` trae tipos de toda la API, útil para validar los payloads de los webhooks. Igual de adecuado.


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Puerto/adaptador (`PasarelaPago`)** | Cambiar de pasarela o simularla en pruebas sin tocar la lógica de planes. |
| **Idempotencia en webhooks** | Stripe reenvía eventos; se procesan una sola vez por su identificador. |
| **Autenticidad por firma** | Solo se aceptan webhooks firmados por Stripe; la ruta no lleva JWT. |
| **Fuente de verdad externa** | Stripe manda sobre el estado del pago; el servicio refleja ese estado. |

---

### ms12 · Asesoría (condicional)

**Dominio:** Cuenta · **Lenguaje recomendado:** 🐍 Python ≈ 💎 Ruby

**Propósito.** Relación entre inversionistas y comisionistas: asociación, propuestas de estrategia, aprobación del cliente y firma de órdenes. Su alcance depende de lo que se negocie del escenario 6.

**Cubre (barrido de RF):** RF-50 a RF-57.

#### Funcionalidades

- Catálogo de comisionistas certificados.
- Asociación cliente–comisionista en el registro o desde el perfil; tipo de acuerdo continuo o puntual (por negociar).
- Autorización por objeto: cada comisionista ve solo a sus clientes.
- Consulta del perfil de inversión del cliente (riesgo y objetivos).
- Propuestas de estrategia con varias órdenes.
- Aprobación de la propuesta con un clic por parte del cliente.
- Firma de las órdenes por el comisionista y envío a ms04 (`OrdenFirmada`).
- Revisión de las órdenes que el cliente envía antes de su ejecución.
- Órdenes generadas a nombre del cliente cuando este lo autorizó.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/comisionistas` | Catálogo de comisionistas certificados. |
| POST · DELETE | `/asesoria/asociaciones` | Crea o termina la asociación con un comisionista. |
| GET | `/asesoria/clientes` | Cartera del comisionista. |
| GET | `/asesoria/clientes/{id}/perfil-inversion` | Perfil de riesgo y objetivos del cliente. |
| GET · POST | `/asesoria/propuestas` | Lista o crea propuestas de estrategia. |
| POST | `/asesoria/propuestas/{id}/aprobar` | Aprobación con un clic (cliente). |
| POST | `/asesoria/propuestas/{id}/rechazar` | Rechazo de la propuesta (cliente). |
| GET | `/asesoria/ordenes/por-revisar` | Órdenes de clientes pendientes de revisión. |
| POST | `/asesoria/ordenes/{id}/firmar` | Firma del comisionista; publica `OrdenFirmada`. |

#### Datos, eventos e integraciones

- 💾 db01 · `bd_asesoria`: asociaciones, perfiles de inversión, propuestas, firmas.
- **Publica:** `AsociacionCreada`, `PropuestaCreada`, `PropuestaAprobada`, `OrdenFirmada`
- **Consume:** OrdenCreada (ms04) para órdenes por revisar

#### Lenguajes recomendados

1. 🐍 **Python** — *empate técnico con 💎 Ruby*

   Es un servicio de flujo de trabajo con reglas de autorización por objeto. Django REST Framework trae permisos por objeto y extensiones como `django-guardian` o `rules` para expresar "este comisionista solo ve a sus clientes" en un solo lugar.

2. 💎 **Ruby** — *empate técnico con 🐍 Python*

   Rails con Pundit o CanCanCan es el estándar para políticas de autorización por objeto; igual de adecuado.

3. ☕ **Java**

   Spring Security con `@PreAuthorize` por objeto es muy robusto. No es la mejor opción porque agrega bastante ceremonia para un servicio de CRUD con flujo.


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Autorización a nivel de objeto (mínimo privilegio)** | Implementa RF-51 de forma centralizada, no repartida en cada endpoint. |
| **Separación de funciones** | El comisionista propone y firma; el cliente aprueba: ninguno puede hacer las dos cosas, base del no repudio. |
| **Desacoplamiento del núcleo** | ms04 no conoce las reglas de asesoría; solo recibe `OrdenFirmada`. |
| **Aislamiento del alcance** | Si el escenario 6 se recorta, se retira el servicio sin modificar el núcleo de órdenes. |

---

### ms13 · Gateway tiempo real

**Dominio:** Plataforma · **Lenguaje recomendado:** 🐹 Go ≈ 💧 Elixir

**Propósito.** Mantiene las conexiones WebSocket del navegador y empuja en tiempo real los precios y los cambios que le interesan a cada usuario.

**Cubre (barrido de RF):** RF-23; entrega en pantalla de RF-60 y RF-63.

#### Funcionalidades

- Conexiones WebSocket autenticadas con el JWT al abrir.
- Suscripción del cliente a los tickers que está viendo.
- Reenvío de ticks desde `ticks.{ticker}` (db04).
- Reenvío de eventos por usuario: estado de orden, saldo y alertas disparadas.
- Reparto entre instancias por el canal `usuario.{id}` (la instancia que tiene el socket lo entrega).
- Cierre de conexiones cuando el token se revoca o el usuario queda restringido.
- Latidos (heartbeats) y límites por conexión.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/ws` | Apertura de la conexión WebSocket (upgrade). |
| WS | `suscribir / desuscribir {ticker}` | Mensajes del cliente para elegir qué precios recibir. |
| WS | `tick · orden.estado · saldo · alerta` | Mensajes del servidor hacia el navegador. |
| GET | `/admin/conexiones` | Métricas de conexiones activas. |

#### Datos, eventos e integraciones

- 💾 db04 · suscripción a `ticks.*` y `usuario.{id}`.
- 💾 db05 · lectura de `jwt:deny:{jti}`.
- **Publica:** `usuario.{id} (db04, reparto interno)`
- **Consume:** ticks.{ticker} (db04); OrdenEstadoCambiado, SaldoActualizado, AlertaDisparada, UsuarioEstadoCambiado (RabbitMQ `/soporte`)

#### Lenguajes recomendados

1. 🐹 **Go** — *empate técnico con 💧 Elixir*

   Mantener 1 500 o más conexiones persistentes es su caso ideal: una goroutine por conexión cuesta pocos KB, una sola instancia sostiene miles de sockets, las librerías WebSocket son maduras y la integración con Redis Pub/Sub es directa.

2. 💧 **Elixir** — *empate técnico con 🐹 Go*

   La máquina virtual BEAM está diseñada para millones de procesos livianos y conexiones persistentes; Phoenix Channels y Phoenix PubSub resuelven sockets, canales y reparto distribuido listos. Es la referencia de la industria para tiempo real; queda segundo solo por empate.

3. 🟦 **TypeScript (Node.js)**

   Socket.IO con su adaptador de Redis es muy productivo. No es la mejor opción porque cada proceso usa un hilo: con 1 500 concurrentes hay que escalar por procesos y cuidar que el event loop no se bloquee.


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Sin lógica de negocio (pass-through)** | No duplica reglas: solo autentica, enruta y entrega. |
| **Sin estado compartido** | El estado de reparto vive en Redis; se agregan instancias sin coordinarlas. |
| **Aislamiento** | Una tormenta de conexiones no afecta a la API REST de Nginx ni a los servicios. |
| **Seguridad en el handshake** | Solo un usuario autenticado recibe datos de su cuenta; un token revocado corta el socket. |

---

### ms14 · Procesador de logs

**Dominio:** Transparencia · **Lenguaje recomendado:** 🐪 Perl

**Propósito.** Implementa el patrón tubería y filtro sobre los logs técnicos: los toma de Loki (o de los archivos diarios), los transforma por etapas y los indexa en Elasticsearch para monitoreo, optimización y prevención de fraude técnico.

**Cubre (barrido de RF):** RF-73; RNF-09 y RNF-17.

#### Funcionalidades

- Lectura de los logs del día desde Loki (o directamente de los archivos planos de db15).
- Filtro *parsear*: expresiones regulares por formato de cada servicio.
- Filtro *normalizar*: esquema común (hora, servicio, nivel, usuario, traceId, evento).
- Filtro *enriquecer*: rol, mercado, sector y datos de contexto.
- Filtro *clasificar*: errores, accesos, rendimiento.
- Detección de patrones técnicos: accesos no autorizados repetidos, latencias altas, errores en ráfaga; publica `AlarmaTecnica`.
- Indexación en Elasticsearch (`logs-*`) con identificador determinista por línea.
- Ejecución diaria por lotes y reproceso de un día puntual.

#### Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/admin/tuberia/ejecutar?fecha=` | Procesa o reprocesa un día. |
| GET | `/admin/tuberia/estado` | Última ejecución, líneas procesadas y errores. |
| GET · PUT | `/admin/tuberia/filtros` | Activa, desactiva u ordena filtros. |

#### Datos, eventos e integraciones

- 💾 db15 · archivos planos diarios (lectura).
- 💾 db07 · Loki (lectura, LogQL).
- 💾 db06 · índices `logs-*` (escritura).
- **Publica:** `AlarmaTecnica`

#### Lenguajes recomendados

1. 🐪 **Perl**

   El trabajo central es transformar texto línea a línea con expresiones regulares sobre formatos heterogéneos, que es el caso para el que Perl fue diseñado: las regex son parte del lenguaje, los filtros quedan cortos y CPAN tiene módulos para JSON y HTTP. Para el volumen de logs de esta plataforma, la expresividad pesa más que el throughput.

2. 🐹 **Go**

   Si el volumen crece, Go da mucho más throughput y permite una tubería y filtro literal: una goroutine por filtro conectadas por canales. No es la mejor opción hoy porque escribir y ajustar parsers de texto es más verboso que en Perl.

3. 🐍 **Python**

   Buen soporte de regex y de librerías de datos para la detección de patrones. No es la mejor opción porque es más lento que Go en parseo masivo y menos expresivo que Perl para regex.


#### Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| **Tubería y filtro** | Cada etapa es independiente, reemplazable y se prueba por separado. |
| **Composición sobre modificación** | Un formato nuevo es un filtro nuevo en la cadena, no un cambio en los existentes. |
| **Procesamiento por lotes idempotente** | Reprocesar un día no duplica documentos gracias al identificador determinista. |
| **Observabilidad separada de la evidencia de negocio** | Los logs sirven para operar y optimizar; la evidencia legal sale de los eventos de ms09. |

> **Nota.** Alternativa de no construir: Logstash o Vector implementan tuberías de filtros listas; ms14 propio se justifica si se quiere mostrar el patrón explícitamente.

---

## 4. Almacenamiento y volúmenes (db01–db17)

| ID | Elemento | Tipo | Usado por |
|---|---|---|---|
| **db01** | 🐘 PostgreSQL primario | Relacional | ms01, ms02, ms04, ms05, ms06, ms07, ms09, ms10, ms11, ms12 |
| **db02** | 🐘 PostgreSQL réplica | Relacional (solo lectura) | lecturas de ms04, ms06, ms10 |
| **db03** | 🍃 MongoDB | No relacional (documentos) | ms03, ms08 |
| **db04** | 🟥 redis-cache | Caché y Pub/Sub (volátil) | ms02, ms03, ms06, ms07, ms13 |
| **db05** | 🟥 redis-state | Clave-valor con persistencia | ms01, ms02, ms07, ms13 |
| **db06** | 🔍 Elasticsearch | Motor de búsqueda (documentos) | ms09 (auditoria-*), ms14 (logs-*) |
| **db07** | 🪵 Loki | Almacén de logs | inf03 (escribe), ms14 (lee) |
| **db08** | 💾 pg_primary_data | Volumen con nombre | db01 |
| **db09** | 💾 pg_replica_data | Volumen con nombre | db02 |
| **db10** | 💾 mongo_data | Volumen con nombre | db03 |
| **db11** | 💾 redis_state_data | Volumen con nombre | db05 |
| **db12** | 💾 es_data | Volumen con nombre | db06 |
| **db13** | 💾 loki_data | Volumen con nombre | db07 |
| **db14** | 💾 rabbitmq_data | Volumen con nombre | inf02 |
| **db15** | 📂 logs planos diarios | Bind mount (`/srv/acciones-ud/logs/{servicio}/`) | todos los ms# (escriben), inf03 y ms14 (leen) |
| **db16** | 📂 backups | Bind mount (`/srv/acciones-ud/backups/`) | db01, db03, db06 |
| **db17** | 💾 alloy_data | Volumen con nombre | inf03 |
| **db21** | ☁️ Azure Blob Storage | Almacenamiento de objetos externo (fuera de la VPS) | db16 (copia cifrada), ms01 (avatares) |
| **db22** | 💾 ms14_estado | Volumen con nombre (`acciones-ud-ms14-estado`, `/var/lib/ms14`) | ms14: historial de la tubería y outbox de `AlarmaTecnica` (S6-10b, 15-nov) |

### db01 · 🐘 PostgreSQL primario

- **Tipo:** Relacional
- **Usado por:** ms01, ms02, ms04, ms05, ms06, ms07, ms09, ms10, ms11, ms12
- **Qué guarda:** Una instancia con una base y un usuario por servicio: `bd_identidad`, `bd_mercados`, `bd_ordenes`, `bd_ejecucion`, `bd_portafolio`, `bd_alertas`, `bd_cumplimiento`, `bd_reportes`, `bd_suscripciones`, `bd_asesoria`. Cada una con sus tablas `outbox` e `inbox`.
- **Configuración clave:** Recibe todas las escrituras. Normalizada en 3FN (entregable 6). Cada servicio solo tiene permisos sobre su base. Volumen: db08.
- **Por qué existe:** Datos transaccionales con ACID: dinero, órdenes, identidad.

### db02 · 🐘 PostgreSQL réplica

- **Tipo:** Relacional (solo lectura)
- **Usado por:** lecturas de ms04, ms06, ms10
- **Qué guarda:** Copia por streaming replication de todo db01.
- **Configuración clave:** Solo lecturas pesadas: historial de órdenes, movimientos, reportes. Lo recién escrito (saldo antes de comprar, validación de cancelación) se lee del primario. Volumen: db09.
- **Por qué existe:** Escalar lecturas para cumplir 1 500 concurrentes con menos de 2 s (RNF-01).

### db03 · 🍃 MongoDB

- **Tipo:** No relacional (documentos)
- **Usado por:** ms03, ms08
- **Qué guarda:** `mdb_mercado` (series históricas OHLCV) y `mdb_notificaciones` (plantillas, preferencias replicadas, historial de envíos).
- **Configuración clave:** Colecciones de series de tiempo para el histórico; índices por usuario y fecha para notificaciones. Volumen: db10.
- **Por qué existe:** Documentos de esquema flexible y series de tiempo con alto volumen de inserción.

### db04 · 🟥 redis-cache

- **Tipo:** Caché y Pub/Sub (volátil)
- **Usado por:** ms02, ms03, ms06, ms07, ms13
- **Qué guarda:** `cot:{ticker}`, `hist:*`, `mercado:{codigo}:estado`; canales `ticks.{ticker}` y `usuario.{id}`.
- **Configuración clave:** `maxmemory-policy allkeys-lru`, sin persistencia (`save ""`, `appendonly no`). Sin volumen a propósito.
- **Por qué existe:** Latencia de microsegundos para precios y difusión en tiempo real; perder su contenido no rompe nada.

### db05 · 🟥 redis-state

- **Tipo:** Clave-valor con persistencia
- **Usado por:** ms01, ms02, ms07, ms13
- **Qué guarda:** `mfa:{userId}`, `mfa:intentos:{userId}`, `jwt:deny:{jti}`, `lock:scheduler-mercados`, `alertas:{ticker}:bajo|sobre`.
- **Configuración clave:** `maxmemory-policy noeviction`, AOF con `appendfsync everysec`. Volumen: db11.
- **Por qué existe:** Estado efímero pero que no se puede perder en silencio (códigos, locks, índice de alertas).

### db06 · 🔍 Elasticsearch

- **Tipo:** Motor de búsqueda (documentos)
- **Usado por:** ms09 (auditoria-*), ms14 (logs-*)
- **Qué guarda:** Índices append-only de auditoría y de logs normalizados.
- **Configuración clave:** Heap de al menos 1 GB; `vm.max_map_count=262144` en el host; `path.repo` apuntando a db16 para snapshots. Volumen: db12.
- **Por qué existe:** Búsqueda y filtros sobre millones de eventos (escenario 8) y centralización de logs que pide el enunciado.

### db07 · 🪵 Loki

- **Tipo:** Almacén de logs
- **Usado por:** inf03 (escribe), ms14 (lee)
- **Qué guarda:** Logs crudos de todos los contenedores, indexados por etiquetas.
- **Configuración clave:** Retención configurada en `loki-config.yaml`. Volumen: db13.
- **Por qué existe:** Guardar logs de forma barata y consultable (LogQL) antes de procesarlos.

### db08 · 💾 pg_primary_data

- **Tipo:** Volumen con nombre
- **Usado por:** db01
- **Qué guarda:** Directorio de datos del PostgreSQL primario (`/var/lib/postgresql/data`).
- **Configuración clave:** Respaldo diario con `pg_dump` hacia db16.
- **Por qué existe:** Persistencia de db01.

### db09 · 💾 pg_replica_data

- **Tipo:** Volumen con nombre
- **Usado por:** db02
- **Qué guarda:** Directorio de datos de la réplica.
- **Configuración clave:** Se crea con `pg_basebackup` desde db01.
- **Por qué existe:** Persistencia de db02.

### db10 · 💾 mongo_data

- **Tipo:** Volumen con nombre
- **Usado por:** db03
- **Qué guarda:** Directorio `/data/db` de MongoDB.
- **Configuración clave:** Export periódico hacia db16.
- **Por qué existe:** Persistencia de db03.

### db11 · 💾 redis_state_data

- **Tipo:** Volumen con nombre
- **Usado por:** db05
- **Qué guarda:** Archivo AOF de redis-state (`/data`).
- **Configuración clave:** —
- **Por qué existe:** Que locks, códigos e índice sobrevivan a un reinicio.

### db12 · 💾 es_data

- **Tipo:** Volumen con nombre
- **Usado por:** db06
- **Qué guarda:** Datos de Elasticsearch (`/usr/share/elasticsearch/data`).
- **Configuración clave:** Vigilar disco: sobre 95 % los índices pasan a solo lectura.
- **Por qué existe:** Persistencia de db06.

### db13 · 💾 loki_data

- **Tipo:** Volumen con nombre
- **Usado por:** db07
- **Qué guarda:** Chunks e índice de Loki (`/loki`).
- **Configuración clave:** Retención según `loki-config.yaml`.
- **Por qué existe:** Persistencia de db07.

### db14 · 💾 rabbitmq_data

- **Tipo:** Volumen con nombre
- **Usado por:** inf02
- **Qué guarda:** Colas durables y definiciones de RabbitMQ (`/var/lib/rabbitmq`).
- **Configuración clave:** Requiere `hostname` fijo en el compose: si cambia, el nodo arranca vacío.
- **Por qué existe:** Que los mensajes en cola sobrevivan a un reinicio.

### db15 · 📂 logs planos diarios

- **Tipo:** Bind mount (`/srv/acciones-ud/logs/{servicio}/`)
- **Usado por:** todos los ms# (escriben), inf03 y ms14 (leen)
- **Qué guarda:** Un archivo por servicio y por día: `{servicio}-AAAA-MM-DD.log`.
- **Configuración clave:** Limpieza por cron tras N días (Loki conserva la copia).
- **Por qué existe:** Registro diario en archivo plano acordado en la reunión.

### db16 · 📂 backups

- **Tipo:** Bind mount (`/srv/acciones-ud/backups/`)
- **Usado por:** db01, db03, db06
- **Qué guarda:** Dumps de PostgreSQL, exports de MongoDB y snapshots de Elasticsearch.
- **Configuración clave:** Copia diaria fuera de la VPS, en db21. Rol `respaldos` de inf05 (timer diario 03:15): `pg_dump -Fc` por base y globales de db01, `mongodump` de db03, cifrado con age y `manifiesto.sha256`; 7 días en la VPS.
- **Por qué existe:** Recuperación ante pérdida de datos.

### db21 · ☁️ Azure Blob Storage

- **Tipo:** Almacenamiento de objetos externo (cuenta `accionesudpatrones`, `eastus`, RA-GRS, nivel Hot). Nuevo el 8 nov 2026 (AUD-184); db18–db20 los usa la observabilidad de inf05.
- **Usado por:** db16 (el rol `respaldos` de inf05 escribe; la prueba de restauración lee desde un equipo del equipo) y ms01 (contenedor privado `avatares`, desde el 14-nov, AUD-232).
- **Qué guarda:** Los respaldos diarios de db16, **cifrados con age antes de salir de la VPS**, en `AAAA-MM-DD/`. En el contenedor `avatares`, el avatar predeterminado y la foto de perfil de cada usuario (`usuarios/{id}/`), con SAS propia de ms01. A futuro, los snapshots de db06 en otro contenedor.
- **Configuración clave:** Acceso anónimo apagado, TLS 1.2, firewall con la IP de la VPS, un SAS por contenedor (solo Crear y Escribir, restringido a esa IP) en Infisical `prod` `/respaldos`. La llave privada age nunca está en la VPS. Ciclo de vida: Cool a los 7 días, borrar a los 60.
- **Por qué existe:** Que una pérdida total de la VPS no se lleve también los respaldos. Pagado con créditos de Azure for Students: para el cliente se cotiza como respaldo externo con su costo real.

### db17 · 💾 alloy_data

- **Tipo:** Volumen con nombre
- **Usado por:** inf03
- **Qué guarda:** Posiciones de lectura de cada archivo de log.
- **Configuración clave:** —
- **Por qué existe:** Que el recolector no relea ni pierda líneas tras un reinicio.

---

## 5. Infraestructura (inf01–inf04)

### inf01 · 🟩 Nginx · API Gateway

Punto único de entrada HTTP/HTTPS: termina TLS (certificados en `/srv/acciones-ud/certs`), enruta `/api/{recurso}` al ms# correspondiente y `/ws` a ms13, aplica límite de peticiones (`limit_req`) y valida el JWT.

- Rutas: `/api/auth`, `/api/usuarios` → ms01 · `/api/mercados`, `/api/acciones` → ms02 · `/api/cotizaciones`, `/api/historico` → ms03 · `/api/ordenes` → ms04 · `/api/portafolio`, `/api/fondos`, `/api/pyg`, `/api/comisionistas/me/liquidaciones` → ms06 · `/api/watchlist`, `/api/alertas` → ms07 · `/api/notificaciones` → ms08 · `/api/auditoria`, `/api/cumplimiento` → ms09 · `/api/reportes` → ms10 · `/api/suscripciones` → ms11 · `/api/comisionistas`, `/api/asesoria` → ms12 · `/ws` → ms13 · `/webhooks/stripe` → ms11 (sin JWT) · `/webhooks/twilio` → ms08.
- Las rutas `/interno/*` nunca se publican: solo existen en la red backend.
- **Corrección importante:** el Nginx de código abierto no trae validación de JWT (la directiva `auth_jwt` es de NGINX Plus, que es pago). Opciones: `auth_request` contra `/auth/verificar` de ms01 con caché corta del resultado; usar OpenResty (Nginx + Lua) con una librería JWT; o validar el JWT en cada servicio con el JWKS de ms01. Los diagramas anteriores decían "Nginx valida JWT" sin esta precisión.

### inf02 · 🐇 RabbitMQ · bus de eventos

Broker de mensajes para los eventos de negocio. Un nodo (riesgo aceptado y documentado), con dos vhosts.

- `/critico`: eventos de órdenes, ejecución, saldo, mercados, identidad. Consumidores: ms01, ms04, ms05, ms06.
- `/soporte`: notificaciones, auditoría, reportes y tiempo real (ms08, ms09, ms10, ms13).
- **Detalle de diseño:** los vhosts están aislados; un consumidor de `/soporte` no puede leer un exchange de `/critico`. Se resuelve con el plugin **Shovel**, que copia los eventos de `/critico` hacia `/soporte`. Así los consumidores de soporte no consumen recursos del vhost crítico.
- Un exchange topic por vhost (`acciones.eventos`), una cola por consumidor, DLQ por cola, `x-max-length`, publisher confirms y colas durables.
- Volumen: db14. `hostname` fijo en el compose.

### inf03 · 🚚 Grafana Alloy · recolector de logs

Lee los archivos de db15 y los envía a Loki (db07).

- Reemplaza a Promtail, que Grafana declaró obsoleto en favor de Alloy (con fin de soporte anunciado para 2026; verificar el estado vigente antes de elegir).
- Volumen: db17 para sus posiciones de lectura.

### inf04 · 🐳 Docker Engine + Compose

Ejecuta todos los contenedores en la VPS con IP pública.

- Tres redes: `edge` (inf01, ms13), `backend` (ms#, inf02, db04, inf03) y `datos` (db01, db02, db03, db05, db06, db07).
- Configuración en bind mounts de solo lectura bajo `/srv/acciones-ud/config/`.

---

## 6. APIs externas (ext01–ext08)

| ID | API | Consume | Para qué | Observación |
|---|---|---|---|---|
| **ext01** | 🦙 Alpaca Broker API | ms05 | Creación de cuentas para usuarios finales, envío y cancelación de órdenes por cuenta y flujo de eventos de operaciones. Tiene entorno sandbox. | Es la API correcta para "crear una cuenta por usuario registrado"; la Trading API opera una sola cuenta propia. |
| **ext02** | 🦙 Alpaca Market Data | ms03 | Cotizaciones, barras históricas y streaming por WebSocket de acciones de EE. UU. | Plan gratuito con datos en tiempo real de IEX; el consolidado de todas las bolsas (SIP) es de pago. |
| **ext03** | 📈 Alpha Vantage | ms03 (alternativa) | API REST de cotizaciones, histórico e indicadores, con cobertura de algunas bolsas fuera de EE. UU. | Cuota gratuita muy limitada; útil como respaldo o para histórico, no para streaming. |
| **ext04** | 🔷 Polygon.io | ms03 (alternativa) | REST y WebSocket de mercado de EE. UU. | El plan gratuito es limitado y con datos diferidos; verificar condiciones vigentes. |
| **ext05** | 📱 Twilio | ms08 | Envío de SMS y WhatsApp; callbacks de estado de entrega. | Plan gratuito con números verificados (los 4 integrantes y el profesor). Twilio Verify es una alternativa para el MFA. |
| **ext06** | ✉️ Resend | ms08 | Envío de correo transaccional (resúmenes, confirmaciones, reportes). | Reemplaza a SendGrid desde el 27-oct: dominio `accionesud.online` verificado, remitente `no-reply@accionesud.online`. API REST, sin SDK. |
| **ext07** | 💳 Stripe | ms11 | Checkout, suscripciones (Billing), portal de cliente y webhooks. | Modo de prueba (sandbox) acordado en la reunión; webhooks entran por inf01 hacia ms11. |
| **ext08** | ✈️ Telegram Bot API | ms08 | Canal de notificación adicional. El usuario vincula su cuenta con un enlace de un solo uso (ms01 guarda el chat). | Gratis; long polling, sin ruta pública. Pendiente de aprobación del cliente: se apaga con `TELEGRAM_ACTIVO`. |

---

## 7. Catálogo de eventos

Los eventos de `/critico` se copian a `/soporte` con el plugin Shovel de RabbitMQ (ver inf02).

Sobre, payload y reglas de versión de cada evento: [`contratos-eventos.md`](contratos-eventos.md) (v1, 26 oct).

| Evento | Publica | Consumen | Canal |
|---|---|---|---|
| `UsuarioRegistrado` | ms01 | ms05 · ms08 · ms09 · ms10 | /critico → /soporte |
| `PreferenciasActualizadas` | ms01 | ms08 · ms10 | /soporte |
| `UsuarioEstadoCambiado` | ms01 | ms04 · ms13 · ms09 | /critico → /soporte |
| `MercadoAbierto · MercadoCerrado` | ms02 | ms04 · ms08 | /critico → /soporte |
| `HorarioMercadoCambiado` | ms02 | ms04 · ms08 · ms09 | /critico → /soporte |
| `ticks.{ticker}` | ms03 | ms07 · ms13 | Redis Pub/Sub (db04) |
| `FluctuacionSignificativa` | ms03 | ms08 | /soporte |
| `OrdenCreada` | ms04 | ms12 · ms09 | /critico → /soporte |
| `OrdenLista` | ms04 | ms05 | /critico |
| `OrdenEstadoCambiado` | ms04 | ms08 · ms09 · ms10 · ms13 | /critico → /soporte |
| `OrdenCancelada` | ms04 | ms06 · ms08 · ms09 | /critico → /soporte |
| `OrdenEjecutada · OrdenEjecucionParcial` | ms05 | ms04 · ms06 · ms08 · ms09 · ms10 | /critico → /soporte |
| `OrdenRechazada` | ms05 | ms04 · ms06 · ms08 · ms09 | /critico → /soporte |
| `CuentaBrokerCreada` | ms05 | ms01 · ms08 | /critico → /soporte |
| `SaldoActualizado · PortafolioActualizado` | ms06 | ms08 · ms10 · ms13 | /critico → /soporte |
| `ComisionLiquidada` | ms06 | ms09 · ms10 | /critico → /soporte |
| `AlertaDisparada` | ms07 | ms08 · ms13 | /soporte |
| `SuscripcionActivada · SuscripcionCancelada · PagoFallido` | ms11 | ms01 · ms07 · ms08 · ms10 | /critico → /soporte |
| `PropuestaCreada · PropuestaAprobada · AsociacionCreada` | ms12 | ms08 · ms09 | /soporte |
| `OrdenFirmada` | ms12 | ms04 · ms09 | /critico → /soporte |
| `AnomaliaDetectada` | ms09 | ms08 | /soporte |
| `UsuarioRestringido · RestriccionLevantada` | ms09 | ms01 · ms04 · ms08 | /critico → /soporte |
| `AlarmaTecnica` | ms14 | ms08 | /soporte |

---

## 8. Decisiones transversales

- **Outbox transaccional.** Todo ms# que publica guarda el evento en su tabla `outbox` en la misma transacción que el cambio; un proceso lo publica en inf02. Si RabbitMQ cae, los eventos esperan en la base y no se pierden.
- **Inbox / idempotencia.** Los consumidores que mueven dinero o estados (ms04, ms05, ms06) registran el `event_id` procesado en una tabla `inbox` de su base.
- **Saga orquestada por ms04.** Reservar saldo (ms06, síncrono) → `OrdenLista` (ms05) → `OrdenEjecutada` (liquidar) o `OrdenRechazada` (compensar liberando la reserva).
- **Órdenes condicionales en el broker.** Limit y stop se envían como órdenes nativas a Alpaca cuando el tipo lo permite; no se disparan internamente.
- **Fuera de horario.** La orden queda en db01 como encolada y se libera con `MercadoAbierto`; no espera dentro de RabbitMQ.
- **Dos Redis.** db04 volátil (caché y Pub/Sub) y db05 persistente (MFA, revocación, locks, índice de alertas): políticas de memoria incompatibles.
- **Lecturas y escrituras.** Escrituras y lecturas inmediatas al primario (db01); lecturas pesadas a la réplica (db02).
- **Un RabbitMQ con dos vhosts.** Riesgo aceptado con outbox, límites por cola, DLQ y Shovel de `/critico` a `/soporte`; evolución: clúster de 3 nodos con quorum queues.

---

## 9. Pendientes por verificar

- [ ] Alcance de bolsas: con Alpaca solo se cubren bolsas de EE. UU.; LSE, TSE y ASX requieren otro proveedor o quedar fuera (acta de constitución).
- [ ] Cobertura de la Broker API de Alpaca en los SDK de Go y .NET (ms05).
- [ ] Tipos de orden nativos en Alpaca: confirmar cuáles se envían directo (limit, stop, take profit, trailing stop).
- [ ] Estado de soporte de Promtail frente a Grafana Alloy (inf03).
- [ ] Cuotas vigentes de los planes gratuitos de Alpha Vantage, Polygon.io y Twilio.
- [ ] Validación del JWT en el gateway: `auth_request`, OpenResty o validación en cada servicio (inf01).
- [ ] Tiempo de retención legal del histórico (afecta db06, db07 y db16).
- [ ] Alcance del escenario 6 (ms12) tras la negociación con el cliente.
