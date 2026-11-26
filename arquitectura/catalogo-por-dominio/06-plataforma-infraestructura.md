# 6. Plataforma e infraestructura

*Acciones UD — Catálogo de Arquitectura · Documento 06 · Versión 1.0*

Este documento reúne las piezas transversales que no pertenecen a un dominio de negocio: el microservicio de tiempo real (ms13) y los componentes de infraestructura (inf01–inf04).

| ID | Componente | Sección |
|---|---|---|
| ms13 | Gateway tiempo real | 6.1 |
| inf01 | Nginx — API Gateway | 6.2 |
| inf02 | RabbitMQ — bus de eventos | 6.3 |
| inf03 | Grafana Alloy — recolector de logs | 6.4 |
| inf04 | Docker Engine y Compose | 6.5 |

---

## 6.1 ms13 — Gateway tiempo real

| Campo | Valor |
|---|---|
| Dominio | Plataforma |
| Lenguaje recomendado | Go ≈ Elixir |
| Requerimientos relacionados (preliminar) | RF-23; entrega en pantalla de RF-60 y RF-63 |

### 6.1.1 Propósito

Mantiene las conexiones WebSocket del navegador y envía en tiempo real los precios y los cambios que le interesan a cada usuario.

### 6.1.2 Funcionalidades

- Conexiones WebSocket autenticadas con el JWT al momento de abrirlas.
- Suscripción del cliente a los tickers que está visualizando.
- Reenvío de ticks desde `ticks.{ticker}` (db04).
- Reenvío de eventos por usuario: estado de orden, saldo y alertas disparadas.
- Reparto entre instancias mediante el canal `usuario.{id}` (la instancia que tiene el socket entrega el mensaje).
- Cierre de conexiones cuando el token se revoca o el usuario queda restringido.
- Latidos (heartbeats) y límites por conexión.

### 6.1.3 Interfaces

| Tipo | Ruta o mensaje | Descripción |
|---|---|---|
| GET | `/ws` | Apertura de la conexión WebSocket (upgrade). |
| WS (cliente) | `suscribir`, `desuscribir {ticker}` | Mensajes del cliente para elegir qué precios recibir. |
| WS (servidor) | `tick`, `orden.estado`, `saldo`, `alerta` | Mensajes del servidor hacia el navegador. |
| GET | `/admin/conexiones` | Métricas de conexiones activas. |

### 6.1.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db04 · suscripción a `ticks.*` y `usuario.{id}`. |
| Almacenamiento | db05 · lectura de `jwt:deny:{jti}`. |
| Publica | `usuario.{id}` (db04, reparto interno). |
| Consume | `ticks.{ticker}` (db04); `OrdenEstadoCambiado`, `SaldoActualizado`, `AlertaDisparada`, `UsuarioEstadoCambiado` (RabbitMQ, vhost `/soporte`). |

### 6.1.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Go (empate con Elixir) | Mantener 1 500 o más conexiones persistentes es su caso ideal: una goroutine por conexión cuesta pocos KB, una sola instancia sostiene miles de sockets, las librerías WebSocket son maduras y la integración con Redis Pub/Sub es directa. |
| 2 | Elixir (empate con Go) | La máquina virtual BEAM está diseñada para millones de procesos livianos y conexiones persistentes; Phoenix Channels y Phoenix PubSub resuelven sockets, canales y reparto distribuido. Es la referencia de la industria para tiempo real; queda en segundo lugar solo por empate. |
| 3 | TypeScript (Node.js) | Socket.IO con su adaptador de Redis es muy productivo. No es la mejor opción porque cada proceso usa un hilo: con 1 500 conexiones concurrentes hay que escalar por procesos y cuidar que el event loop no se bloquee. |

### 6.1.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Sin lógica de negocio (pass-through) | No duplica reglas: solo autentica, enruta y entrega. |
| Sin estado compartido | El estado de reparto vive en Redis; se agregan instancias sin coordinarlas. |
| Aislamiento | Una tormenta de conexiones no afecta a la API REST del gateway ni a los servicios. |
| Seguridad en el handshake | Solo un usuario autenticado recibe datos de su cuenta; un token revocado cierra el socket. |

---

## 6.2 inf01 — Nginx (API Gateway)

Punto único de entrada HTTP/HTTPS. Termina TLS (certificados en `/srv/acciones-ud/certs`), enruta `/api/{recurso}` al microservicio correspondiente y `/ws` a ms13, aplica límite de peticiones (`limit_req`) y controla la autenticación de las peticiones.

### 6.2.1 Tabla de enrutamiento

| Ruta pública | Destino | Observación |
|---|---|---|
| `/api/auth`, `/api/usuarios` | ms01 | |
| `/api/mercados`, `/api/acciones` | ms02 | |
| `/api/cotizaciones`, `/api/historico` | ms03 | |
| `/api/ordenes` | ms04 | |
| `/api/portafolio`, `/api/fondos`, `/api/pyg`, `/api/comisionistas/me/liquidaciones` | ms06 | |
| `/api/watchlist`, `/api/alertas` | ms07 | |
| `/api/notificaciones` | ms08 | |
| `/api/auditoria`, `/api/cumplimiento` | ms09 | |
| `/api/reportes` | ms10 | |
| `/api/suscripciones` | ms11 | |
| `/api/comisionistas`, `/api/asesoria` | ms12 | |
| `/ws` | ms13 | WebSocket. |
| `/webhooks/stripe` | ms11 | Sin JWT; validado por firma. |
| `/webhooks/twilio` | ms08 | Sin JWT; validado por firma. |

Las rutas `/interno/*` nunca se publican: solo existen en la red `backend`.

### 6.2.2 Validación del JWT

La versión de código abierto de Nginx no incluye validación de JWT; la directiva `auth_jwt` pertenece a NGINX Plus, que es de pago. Las opciones en evaluación son:

| Opción | Descripción |
|---|---|
| `auth_request` | Subpetición contra `/auth/verificar` de ms01, con caché corta del resultado. |
| OpenResty | Nginx con Lua y una librería JWT, que valida el token en el propio gateway. |
| Validación por servicio | Cada servicio valida el JWT con el JWKS publicado por ms01. |

Los diagramas previos indican "Nginx valida JWT" sin esta precisión; este catálogo prevalece sobre ellos.

---

## 6.3 inf02 — RabbitMQ (bus de eventos)

Broker de mensajes para los eventos de negocio. Se despliega en un solo nodo (riesgo aceptado y documentado) con dos virtual hosts.

| Virtual host | Eventos | Consumidores |
|---|---|---|
| `/critico` | Órdenes, ejecución, saldo, mercados e identidad. | ms01, ms04, ms05, ms06 |
| `/soporte` | Notificaciones, auditoría, reportes y tiempo real. | ms08, ms09, ms10, ms13 |

**Aislamiento entre vhosts.** Un consumidor de `/soporte` no puede leer un exchange de `/critico`. Esto se resuelve con el plugin Shovel, que copia los eventos de `/critico` hacia `/soporte`; así los consumidores de soporte no consumen recursos del vhost crítico.

**Configuración:**

- Un exchange de tipo topic por vhost (`acciones.eventos`).
- Una cola por consumidor, con cola de mensajes muertos (DLQ) por cola.
- Límite de longitud de cola (`x-max-length`).
- Publisher confirms y colas durables.
- Volumen db14 y `hostname` fijo en el archivo de Compose.

---

## 6.4 inf03 — Grafana Alloy (recolector de logs)

Lee los archivos de logs de db15 y los envía a Loki (db07).

- Reemplaza a Promtail, que Grafana declaró obsoleto en favor de Alloy (con fin de soporte anunciado para 2026; debe verificarse el estado vigente antes de la selección definitiva).
- Usa el volumen db17 para guardar sus posiciones de lectura.

---

## 6.5 inf04 — Docker Engine y Compose

Ejecuta todos los contenedores en una VPS con IP pública.

| Red | Componentes |
|---|---|
| `edge` | inf01, ms13 |
| `backend` | Microservicios (ms#), inf02, db04, inf03 |
| `datos` | db01, db02, db03, db05, db06, db07 |

La configuración se monta en bind mounts de solo lectura bajo `/srv/acciones-ud/config/`.
