# ms05 · Ejecución — persistencia

**Dominio:** Trading · **Almacenamiento:** db01 · `bd_ejecucion` (PostgreSQL)

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Mapeo usuario ↔ cuenta de Alpaca (Broker API) y orden interna ↔ orden externa, eventos crudos del broker, registro de llamadas y conciliación.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis.

## Tablas de `bd_ejecucion` (db01)

| Tabla | Para qué |
|---|---|
| `estado_cuenta_broker` | SUBMITTED · APPROVED · ACTIVE · REJECTED · DISABLED (estados de Alpaca). |
| `cuenta_broker` | Cuenta de Alpaca de cada usuario, creada al recibir UsuarioRegistrado. |
| `mapeo_estado` | Traducción de estados de Alpaca a los estados internos (new→ENVIADA, filled→EJECUTADA…). |
| `orden_externa` | Orden enviada al broker. `client_order_id` = ID interno de ms04 (idempotencia ante reintentos). |
| `evento_broker` | Eventos del flujo trade_updates tal como llegan (fill, partial_fill, rejected, canceled). |
| `llamada_broker` | Registro de cada llamada HTTP a la Broker API (reintentos, latencia, límite de peticiones). |
| `conciliacion` | Corrida de conciliación (periódica o manual). |
| `diferencia_conciliacion` | Diferencias encontradas entre el estado interno y el del broker. |
| `outbox` | Outbox transaccional: el evento se escribe en la misma transacción que el cambio y un publicador aparte lo envía a inf02. |
| `inbox` | Inbox / idempotencia: registra el event_id ya procesado para descartar entregas repetidas de RabbitMQ. |

## Notas de diseño

- Las credenciales de Alpaca (OAuth2 client credentials) no se guardan en la base: vienen de Infisical (`/ms05`).
- `evento_broker.alpaca_event_id` único hace idempotente el consumo del flujo del broker, igual que `inbox` para RabbitMQ.
- `llamada_broker` crece rápido: se propone particionarla por mes y conservar 90 días.

## Fuente Mermaid

Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):

```mermaid
erDiagram
    estado_cuenta_broker ||--o{ cuenta_broker : "tiene"
    cuenta_broker ||--o{ orden_externa : "tiene"
    mapeo_estado ||--o{ orden_externa : "tiene"
    orden_externa ||--o{ evento_broker : "tiene"
    orden_externa |o--o{ llamada_broker : "tiene"
    conciliacion ||--o{ diferencia_conciliacion : "tiene"
    orden_externa ||--o{ diferencia_conciliacion : "tiene"
    estado_cuenta_broker {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    cuenta_broker {
        UUID usuario_id PK "ref. lógica"
        UUID alpaca_account_id UK
        VARCHAR(20) numero_cuenta UK
        VARCHAR(30) estado FK
        TIMESTAMPTZ creada_en
        TIMESTAMPTZ actualizada_en
    }
    mapeo_estado {
        VARCHAR(30) estado_externo PK
        VARCHAR(30) estado_interno "ref. lógica"
        VARCHAR(80) evento_publicado "nulo"
    }
    orden_externa {
        UUID orden_id PK "ref. lógica"
        UUID usuario_id FK
        UUID alpaca_order_id UK "nulo"
        VARCHAR(30) estado_externo FK
        TIMESTAMPTZ enviada_en "nulo"
        TIMESTAMPTZ actualizada_en
    }
    evento_broker {
        BIGINT id PK
        VARCHAR(40) alpaca_event_id UK
        UUID orden_id FK
        VARCHAR(30) tipo
        NUMERIC cantidad "nulo"
        NUMERIC precio "nulo"
        TIMESTAMPTZ ocurrido_en
        JSONB payload
    }
    llamada_broker {
        BIGINT id PK
        UUID orden_id FK "nulo"
        VARCHAR(8) metodo
        VARCHAR(200) ruta
        SMALLINT estado_http "nulo"
        SMALLINT intento
        INTEGER duracion_ms "nulo"
        TEXT error "nulo"
        TIMESTAMPTZ solicitada_en
    }
    conciliacion {
        BIGINT id PK
        VARCHAR(30) disparada_por
        TIMESTAMPTZ iniciada_en
        TIMESTAMPTZ terminada_en "nulo"
        INTEGER ordenes_revisadas
    }
    diferencia_conciliacion {
        BIGINT id PK
        BIGINT conciliacion_id FK
        UUID orden_id FK
        VARCHAR(30) estado_interno
        VARCHAR(30) estado_broker
        TIMESTAMPTZ resuelta_en "nulo"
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
