# 7. Almacenamiento y volúmenes

*Acciones UD — Catálogo de Arquitectura · Documento 07 · Versión 1.0*

El prefijo `db#` identifica cualquier almacenamiento: motores de base de datos, cachés, motores de búsqueda, almacenes de logs, volúmenes con nombre y carpetas del host (bind mounts).

## 7.1 Resumen

| ID | Elemento | Tipo | Usado por |
|---|---|---|---|
| db01 | PostgreSQL primario | Relacional | ms01, ms02, ms04, ms05, ms06, ms07, ms09, ms10, ms11, ms12 |
| db02 | PostgreSQL réplica | Relacional (solo lectura) | Lecturas de ms04, ms06, ms10 |
| db03 | MongoDB | No relacional (documentos) | ms03, ms08 |
| db04 | redis-cache | Caché y Pub/Sub (volátil) | ms02, ms03, ms06, ms07, ms13 |
| db05 | redis-state | Clave-valor con persistencia | ms01, ms02, ms07, ms13 |
| db06 | Elasticsearch | Motor de búsqueda (documentos) | ms09 (`auditoria-*`), ms14 (`logs-*`) |
| db07 | Loki | Almacén de logs | inf03 (escritura), ms14 (lectura) |
| db08 | `pg_primary_data` | Volumen con nombre | db01 |
| db09 | `pg_replica_data` | Volumen con nombre | db02 |
| db10 | `mongo_data` | Volumen con nombre | db03 |
| db11 | `redis_state_data` | Volumen con nombre | db05 |
| db12 | `es_data` | Volumen con nombre | db06 |
| db13 | `loki_data` | Volumen con nombre | db07 |
| db14 | `rabbitmq_data` | Volumen con nombre | inf02 |
| db15 | Logs planos diarios | Bind mount (`/srv/acciones-ud/logs/{servicio}/`) | Todos los ms# (escritura); inf03 y ms14 (lectura) |
| db16 | Backups | Bind mount (`/srv/acciones-ud/backups/`) | db01, db03, db06 |
| db17 | `alloy_data` | Volumen con nombre | inf03 |

---

## 7.2 Motores de almacenamiento

### 7.2.1 db01 — PostgreSQL primario

| Campo | Detalle |
|---|---|
| Tipo | Relacional |
| Usado por | ms01, ms02, ms04, ms05, ms06, ms07, ms09, ms10, ms11, ms12 |
| Contenido | Una instancia con una base y un usuario por servicio: `bd_identidad`, `bd_mercados`, `bd_ordenes`, `bd_ejecucion`, `bd_portafolio`, `bd_alertas`, `bd_cumplimiento`, `bd_reportes`, `bd_suscripciones`, `bd_asesoria`. Cada base incluye sus tablas `outbox` e `inbox`. |
| Configuración clave | Recibe todas las escrituras. Normalizada en tercera forma normal (entregable 6). Cada servicio solo tiene permisos sobre su propia base. Volumen: db08. |
| Justificación | Datos transaccionales que exigen propiedades ACID: dinero, órdenes e identidad. |

### 7.2.2 db02 — PostgreSQL réplica

| Campo | Detalle |
|---|---|
| Tipo | Relacional (solo lectura) |
| Usado por | Lecturas de ms04, ms06, ms10 |
| Contenido | Copia completa de db01 mediante streaming replication. |
| Configuración clave | Solo atiende lecturas pesadas: historial de órdenes, movimientos y reportes. Lo recién escrito (saldo antes de comprar, validación de cancelación) se lee del primario. Volumen: db09. |
| Justificación | Escalar las lecturas para cumplir 1 500 usuarios concurrentes con respuesta menor a 2 s (RNF-01). |

### 7.2.3 db03 — MongoDB

| Campo | Detalle |
|---|---|
| Tipo | No relacional (documentos) |
| Usado por | ms03, ms08 |
| Contenido | `mdb_mercado` (series históricas OHLCV) y `mdb_notificaciones` (plantillas, preferencias replicadas e historial de envíos). |
| Configuración clave | Colecciones de series de tiempo para el histórico; índices por usuario y fecha para notificaciones. Volumen: db10. |
| Justificación | Documentos de esquema flexible y series de tiempo con alto volumen de inserción. |

### 7.2.4 db04 — redis-cache

| Campo | Detalle |
|---|---|
| Tipo | Caché y Pub/Sub (volátil) |
| Usado por | ms02, ms03, ms06, ms07, ms13 |
| Contenido | Claves `cot:{ticker}`, `hist:*`, `mercado:{codigo}:estado`; canales `ticks.{ticker}` y `usuario.{id}`. |
| Configuración clave | `maxmemory-policy allkeys-lru`, sin persistencia (`save ""`, `appendonly no`). Sin volumen, de forma intencional. |
| Justificación | Latencia de microsegundos para precios y difusión en tiempo real; la pérdida de su contenido no afecta la consistencia del sistema. |

### 7.2.5 db05 — redis-state

| Campo | Detalle |
|---|---|
| Tipo | Clave-valor con persistencia |
| Usado por | ms01, ms02, ms07, ms13 |
| Contenido | `mfa:{userId}`, `mfa:intentos:{userId}`, `jwt:deny:{jti}`, `lock:scheduler-mercados`, `alertas:{ticker}:bajo` y `alertas:{ticker}:sobre`. |
| Configuración clave | `maxmemory-policy noeviction`, AOF con `appendfsync everysec`. Volumen: db11. |
| Justificación | Estado efímero que no puede perderse de forma silenciosa (códigos, locks e índice de alertas). |

### 7.2.6 db06 — Elasticsearch

| Campo | Detalle |
|---|---|
| Tipo | Motor de búsqueda (documentos) |
| Usado por | ms09 (`auditoria-*`), ms14 (`logs-*`) |
| Contenido | Índices append-only de auditoría y de logs normalizados. |
| Configuración clave | Heap de al menos 1 GB; `vm.max_map_count=262144` en el host; `path.repo` apuntando a db16 para snapshots. Volumen: db12. |
| Justificación | Búsqueda y filtrado sobre millones de eventos (escenario 8) y centralización de logs exigida por el enunciado. |

### 7.2.7 db07 — Loki

| Campo | Detalle |
|---|---|
| Tipo | Almacén de logs |
| Usado por | inf03 (escritura), ms14 (lectura) |
| Contenido | Logs crudos de todos los contenedores, indexados por etiquetas. |
| Configuración clave | Retención configurada en `loki-config.yaml`. Volumen: db13. |
| Justificación | Almacenar logs de forma económica y consultable (LogQL) antes de procesarlos. |

---

## 7.3 Volúmenes y carpetas del host

| ID | Elemento | Respalda a | Contenido | Configuración clave | Justificación |
|---|---|---|---|---|---|
| db08 | `pg_primary_data` | db01 | Directorio de datos del PostgreSQL primario (`/var/lib/postgresql/data`). | Respaldo diario con `pg_dump` hacia db16. | Persistencia de db01. |
| db09 | `pg_replica_data` | db02 | Directorio de datos de la réplica. | Se inicializa con `pg_basebackup` desde db01. | Persistencia de db02. |
| db10 | `mongo_data` | db03 | Directorio `/data/db` de MongoDB. | Exportación periódica hacia db16. | Persistencia de db03. |
| db11 | `redis_state_data` | db05 | Archivo AOF de redis-state (`/data`). | — | Que locks, códigos e índice sobrevivan a un reinicio. |
| db12 | `es_data` | db06 | Datos de Elasticsearch (`/usr/share/elasticsearch/data`). | Vigilar el disco: por encima del 95 % los índices pasan a solo lectura. | Persistencia de db06. |
| db13 | `loki_data` | db07 | Chunks e índice de Loki (`/loki`). | Retención según `loki-config.yaml`. | Persistencia de db07. |
| db14 | `rabbitmq_data` | inf02 | Colas durables y definiciones de RabbitMQ (`/var/lib/rabbitmq`). | Requiere `hostname` fijo en Compose: si cambia, el nodo arranca vacío. | Que los mensajes en cola sobrevivan a un reinicio. |
| db15 | Logs planos diarios | Todos los ms# | Un archivo por servicio y por día: `{servicio}-AAAA-MM-DD.log`. | Limpieza por cron tras N días (Loki conserva la copia). | Registro diario en archivo plano acordado en reunión. |
| db16 | Backups | db01, db03, db06 | Dumps de PostgreSQL, exportaciones de MongoDB y snapshots de Elasticsearch. | Copia diaria fuera de la VPS. | Recuperación ante pérdida de datos. |
| db17 | `alloy_data` | inf03 | Posiciones de lectura de cada archivo de log. | — | Que el recolector no relea ni pierda líneas tras un reinicio. |
