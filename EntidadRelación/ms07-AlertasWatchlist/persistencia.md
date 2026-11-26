# ms07 · Alertas y Watchlist — persistencia

**Dominio:** Mercado · **Almacenamiento:** db01 · `bd_alertas` (PostgreSQL, fuente de verdad) + db05 (índice en ZSET) + db04 (suscripción a ticks)

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Watchlists, reglas de alerta e historial de disparos. PostgreSQL manda; db05 guarda un índice por umbral reconstruible para evaluar cada tick con una consulta de rango.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis.

## Tablas de `bd_alertas` (db01)

| Tabla | Para qué |
|---|---|
| `watchlist` | Lista de observación (premium). |
| `watchlist_accion` | Acciones de una watchlist. |
| `direccion_alerta` | SOBRE · BAJO. |
| `estado_regla` | ACTIVA · PAUSADA · DISPARADA · ELIMINADA. |
| `regla_alerta` | Regla de precio. Si es recurrente, `enfriamiento_s` evita disparos en ráfaga. |
| `disparo_alerta` | Historial de disparos (GET /alertas/{id}/historial). |
| `usuario_premium` | Proyección local de SuscripcionActivada / Cancelada (ms11) para no depender solo del claim del token. |
| `outbox` | Outbox transaccional: el evento se escribe en la misma transacción que el cambio y un publicador aparte lo envía a inf02. |
| `inbox` | Inbox / idempotencia: registra el event_id ya procesado para descartar entregas repetidas de RabbitMQ. |

## Claves en Redis

| Almacén | Clave | Tipo | TTL | Contenido |
|---|---|---|---|---|
| db05 redis-state | `alertas:{ticker}:sobre` | ZSET | sin TTL (reconstruible) | score = umbral · miembro = reglaId |
| db05 redis-state | `alertas:{ticker}:bajo` | ZSET | sin TTL (reconstruible) | score = umbral · miembro = reglaId |
| db05 redis-state | `alertas:cd:{reglaId}` | STRING | enfriamiento_s | bloqueo de re-disparo de reglas recurrentes |
| db04 redis-cache | `ticks.{ticker}` | canal Pub/Sub | — | SUBSCRIBE solo a tickers con reglas activas |

## Notas de diseño

- Evaluación de un tick a precio p: `ZRANGEBYSCORE alertas:{t}:sobre -inf p` y `ZRANGEBYSCORE alertas:{t}:bajo p +inf`; las reglas no recurrentes se sacan del ZSET con `ZREM` al disparar.
- Si db05 se pierde, el índice se reconstruye desde `regla_alerta` con `estado = ACTIVA`.

Consumo de RAM: ver [ram.md](ram.md).

## Fuente Mermaid

Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):

```mermaid
erDiagram
    watchlist ||--o{ watchlist_accion : "tiene"
    direccion_alerta ||--o{ regla_alerta : "tiene"
    estado_regla ||--o{ regla_alerta : "tiene"
    regla_alerta ||--o{ disparo_alerta : "tiene"
    watchlist {
        UUID id PK
        UUID usuario_id UK "ref. lógica"
        VARCHAR(60) nombre UK
        TIMESTAMPTZ creada_en
    }
    watchlist_accion {
        UUID watchlist_id PK, FK
        VARCHAR(12) ticker PK "ref. lógica"
        TIMESTAMPTZ agregada_en
    }
    direccion_alerta {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    estado_regla {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    regla_alerta {
        UUID id PK
        UUID usuario_id "ref. lógica"
        VARCHAR(12) ticker "ref. lógica"
        VARCHAR(30) direccion FK
        NUMERIC umbral
        BOOLEAN recurrente
        INTEGER enfriamiento_s "nulo"
        VARCHAR(30) estado FK
        TIMESTAMPTZ creada_en
        TIMESTAMPTZ actualizada_en
    }
    disparo_alerta {
        BIGINT id PK
        UUID regla_id FK
        NUMERIC precio
        TIMESTAMPTZ disparada_en
        UUID event_id UK
    }
    usuario_premium {
        UUID usuario_id PK "ref. lógica"
        TIMESTAMPTZ activo_hasta "nulo"
        TIMESTAMPTZ actualizado_en
    }
    outbox {
        UUID id PK
        VARCHAR(60) agregado_tipo
        UUID agregado_id
        VARCHAR(80) tipo_evento
        JSONB payload
        TIMESTAMPTZ creado_en
        TIMESTAMPTZ publicado_en "nulo"
    }
    inbox {
        UUID event_id PK
        VARCHAR(80) tipo_evento
        TIMESTAMPTZ recibido_en
        TIMESTAMPTZ procesado_en "nulo"
    }
```
