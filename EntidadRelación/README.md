# EntidadRelación — persistencia por microservicio

Bosquejo del modelo de datos de cada ms# (26 oct 2026), derivado de `docs/arquitectura/catalogo-arquitectura.md`. Solo ms01 tiene esquema implementado (`V1__identidad.sql`); el resto es propuesta para revisar en equipo antes de escribir migraciones.

- Relacional (db01 PostgreSQL, una base por servicio, 3FN): diagrama entidad-relación + fuente Mermaid.
- No relacional (db03 MongoDB): diagrama de modelado de datos de MongoDB (colecciones, embebidos y referencias). Los índices de Elasticsearch (db06) y el estado en memoria de ms13 se dibujan con la misma notación.
- `ram.md`: cómo piensa consumir la RAM el servicio, solo donde aplica (Redis, caché de MongoDB, heap de Elasticsearch o memoria del proceso relevante).

| ms# | Servicio | Almacenamiento | Diagrama | RAM |
|---|---|---|---|---|
| ms01 | [Identidad y Perfil](ms01-IdentidadPerfil/persistencia.md) | db01 · `bd_identidad` (PostgreSQL) + db05 (redis-state) | Entidad-relación | [ram.md](ms01-IdentidadPerfil/ram.md) |
| ms02 | [Mercados](ms02-Mercados/persistencia.md) | db01 · `bd_mercados` (PostgreSQL) + db04 (redis-cache) + db05 (redis-state) | Entidad-relación | [ram.md](ms02-Mercados/ram.md) |
| ms03 | [Datos de Mercado](ms03-DatosMercado/persistencia.md) | db03 · `mdb_mercado` (MongoDB) + db04 (redis-cache) | Modelado MongoDB | [ram.md](ms03-DatosMercado/ram.md) |
| ms04 | [Órdenes](ms04-Ordenes/persistencia.md) | db01 · `bd_ordenes` (PostgreSQL), lecturas pesadas en db02 | Entidad-relación | — |
| ms05 | [Ejecución](ms05-Ejecucion/persistencia.md) | db01 · `bd_ejecucion` (PostgreSQL) | Entidad-relación | — |
| ms06 | [Portafolio y Fondos](ms06-PortafolioFondos/persistencia.md) | db01 · `bd_portafolio` (PostgreSQL), lecturas en db02, lectura de `cot:{ticker}` en db04 | Entidad-relación | — |
| ms07 | [Alertas y Watchlist](ms07-AlertasWatchlist/persistencia.md) | db01 · `bd_alertas` (PostgreSQL, fuente de verdad) + db05 (índice en ZSET) + db04 (suscripción a ticks) | Entidad-relación | [ram.md](ms07-AlertasWatchlist/ram.md) |
| ms08 | [Notificaciones](ms08-Notificaciones/persistencia.md) | db03 · `mdb_notificaciones` (MongoDB) | Modelado MongoDB | [ram.md](ms08-Notificaciones/ram.md) |
| ms09 | [Auditoría y Cumplimiento](ms09-AuditoriaCumplimiento/persistencia.md) | db06 · índices `auditoria-*` (Elasticsearch) + db01 · `bd_cumplimiento` (PostgreSQL) | E-R + documentos (ES) | [ram.md](ms09-AuditoriaCumplimiento/ram.md) |
| ms10 | [Reportes y Analítica](ms10-ReportesAnalitica/persistencia.md) | db01 · `bd_reportes` (PostgreSQL, modelos de lectura), consultas pesadas en db02 | Entidad-relación | [ram.md](ms10-ReportesAnalitica/ram.md) |
| ms11 | [Suscripciones](ms11-Suscripciones/persistencia.md) | db01 · `bd_suscripciones` (PostgreSQL) | Entidad-relación | — |
| ms12 | [Asesoría (condicional)](ms12-Asesoria/persistencia.md) | db01 · `bd_asesoria` (PostgreSQL) | Entidad-relación | — |
| ms13 | [Gateway tiempo real](ms13-GatewayTiempoReal/persistencia.md) | Sin base propia: db04 (Pub/Sub) + db05 (lectura de `jwt:deny:*`) + estado en memoria del proceso | Memoria + Redis | [ram.md](ms13-GatewayTiempoReal/ram.md) |
| ms14 | [Procesador de logs](ms14-ProcesadorLogs/persistencia.md) | Lee db15 (archivos) y db07 (Loki); escribe db06 · índices `logs-*` (Elasticsearch) | Documentos (ES) | [ram.md](ms14-ProcesadorLogs/ram.md) |

## Convenciones comunes

- Cada base relacional tiene `outbox` si publica eventos e `inbox` si consume (obligatorio en ms04, ms05 y ms06; recomendado en los demás). Mismo esquema de `outbox` que `V1__identidad.sql` de ms01.
- Entre servicios no hay llaves foráneas: se guarda el ID del otro ms# (`↗` en los diagramas) y la consistencia llega por eventos.
- Dinero en `NUMERIC` (nunca `float`), fechas en `TIMESTAMPTZ`, IDs de agregado en `UUID`, catálogos como tablas de códigos.
- Los diagramas se regeneran con `python3 _fuente/generar.py` (requiere Graphviz); el modelo está en `_fuente/modelo.py`.

## Presupuesto global de RAM (propuesta)

Límites de contenedor sugeridos para sumar el tamaño de la VPS (patrones-arquitectonicos §10.4). Son topes (`mem_limit`), no consumo típico; los lenguajes siguen siendo el panorama del catálogo, no el stack final.

| Componente | Límite | Configuración clave |
|---|---|---|
| db01 PostgreSQL primario | 1 GB | `shared_buffers=256MB`, `work_mem=4MB`, pool de conexiones por servicio |
| db02 PostgreSQL réplica | 768 MB | `work_mem` mayor solo para ms10 |
| db03 MongoDB | 1 GB | `--wiredTigerCacheSizeGB 0.5` (ms03 + ms08) |
| db04 redis-cache | 320 MB | `maxmemory 256mb`, `allkeys-lru`, `client-output-buffer-limit pubsub 32mb 8mb 60` |
| db05 redis-state | 192 MB | `maxmemory 128mb`, `noeviction`; holgura para el *fork* de la reescritura del AOF |
| db06 Elasticsearch | 2 GB | heap 1 GB (ms09 + ms14) |
| db07 Loki | 512 MB | |
| inf01 Nginx · inf02 RabbitMQ · inf03 Alloy | 64 MB · 512 MB · 128 MB | RabbitMQ `vm_memory_high_watermark` relativo al límite |
| ms01 · ms04 · ms06 (JVM) | 512 MB c/u | `-Xmx384m` |
| ms02 · ms05 · ms12 (Python) | 256 MB c/u | |
| ms09 · ms10 (Python, análisis) | 512 MB c/u | |
| ms11 (Ruby) | 384 MB | |
| ms08 (Node.js) | 256 MB | |
| ms03 · ms14 | 128 MB c/u | |
| ms07 | 128 MB | |
| ms13 | 192 MB | por instancia |
| **Suma de límites** | **≈ 10,9 GB** | → VPS de **12 GB como mínimo, 16 GB recomendado** (sistema operativo y caché de páginas para PostgreSQL y Lucene) |

Uso de Redis por servicio (detalle en cada `ram.md`):

| Almacén | Servicio | Peor caso estimado | De |
|---|---|---|---|
| db04 redis-cache | ms03 (`cot:*`, `hist:*`) | ≈ 15 MB (500 tickers) | 256 MB |
| db04 redis-cache | ms02 (`mercado:*:estado`) | < 2 KB | |
| db04 redis-cache | ms07, ms13 (Pub/Sub) | búferes de salida, ≤ 32 MB por suscriptor | |
| db05 redis-state | ms07 (índice de alertas) | ≈ 1–2 MB (10 000 reglas) | 128 MB |
| db05 redis-state | ms01 (MFA, revocación) | < 1 MB | |
| db05 redis-state | ms02 (lock) | < 1 KB | |

ms04, ms05, ms06, ms11 y ms12 no tienen `ram.md`: solo usan PostgreSQL (cuyo consumo es el de db01/db02) y ms06 apenas **lee** `cot:{ticker}` de db04 sin escribir claves.
