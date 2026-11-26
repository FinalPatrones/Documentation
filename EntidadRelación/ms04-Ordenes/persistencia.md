# ms04 · Órdenes — persistencia

**Dominio:** Trading · **Almacenamiento:** db01 · `bd_ordenes` (PostgreSQL), lecturas pesadas en db02

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Ciclo de vida de la orden: máquina de 11 estados (los 10 del enunciado + Ejecutada), transiciones con actor, encolado fuera de horario, doble autorización y estado de la saga.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis.

## Tablas de `bd_ordenes` (db01)

| Tabla | Para qué |
|---|---|
| `estado_orden` | PENDIENTE · FIRMADA_COMISIONISTA · ENVIADA · EN_EJECUCION · EJECUTADA · CANCELADA · RECHAZADA · EXPIRADA · EN_REVISION · FALLIDA · DETENIDA. |
| `transicion_permitida` | La máquina de estados como datos (Tabla 5 de requerimientos); un trigger o el dominio rechaza transiciones que no estén aquí. |
| `tipo_orden` | MARKET · LIMIT · STOP_LOSS · TAKE_PROFIT. |
| `lado_orden` | COMPRA · VENTA. |
| `vigencia` | DIA · GTC (hasta cancelar) · fecha. |
| `tipo_actor` | USUARIO · COMISIONISTA · SISTEMA · BROKER · CUMPLIMIENTO. |
| `orden` | Agregado Orden. `version` para bloqueo optimista; la clave de idempotencia evita duplicados por doble clic. |
| `transicion_estado` | Historial de cada cambio de estado: quién, cuándo y por qué (RF de trazabilidad). |
| `orden_encolada` | Marca de encolado fuera de horario: la orden sigue en PENDIENTE y se libera con MercadoAbierto. |
| `autorizacion` | Segunda autorización de órdenes grandes. |
| `ejecucion_orden` | Ejecuciones (parciales o totales) reportadas por ms05; la cantidad ejecutada se obtiene sumando. |
| `paso_saga` | RESERVAR · ENVIAR · LIQUIDAR · COMPENSAR · TERMINADA. |
| `saga_orden` | Estado de la saga orquestada (reserva en ms06 → OrdenLista → ejecutar o compensar). |
| `outbox` | Outbox transaccional: el evento se escribe en la misma transacción que el cambio y un publicador aparte lo envía a inf02. |
| `inbox` | Inbox / idempotencia: registra el event_id ya procesado para descartar entregas repetidas de RabbitMQ. |

## Notas de diseño

- "Encolada" no es un estado: es una orden PENDIENTE con fila en `orden_encolada` (Tabla 5: "marca encolada").
- `usuario_id`, `comisionista_id`, `ticker`, `mercado_codigo` y `reserva_id` son referencias lógicas a ms01, ms02 y ms06.
- El historial (`GET /ordenes`, `/estados`) se lee de db02; la validación de cancelación y la saga, del primario db01.
- `monto_estimado` y `comision_estimada` son la foto de la previsualización que el usuario confirmó, no un dato derivado.

## Fuente Mermaid

Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):

```mermaid
erDiagram
    estado_orden ||--o{ orden : "estado"
    tipo_orden ||--o{ orden : "tiene"
    lado_orden ||--o{ orden : "tiene"
    vigencia ||--o{ orden : "tiene"
    estado_orden ||--o{ transicion_permitida : "origen/destino"
    orden ||--o{ transicion_estado : "tiene"
    estado_orden ||--o{ transicion_estado : "tiene"
    tipo_actor ||--o{ transicion_estado : "tiene"
    orden ||--o| orden_encolada : "tiene"
    orden ||--o| autorizacion : "tiene"
    orden ||--o{ ejecucion_orden : "tiene"
    orden ||--o| saga_orden : "tiene"
    paso_saga ||--o{ saga_orden : "tiene"
    estado_orden {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
        BOOLEAN es_final
    }
    transicion_permitida {
        VARCHAR(30) estado_origen PK, FK
        VARCHAR(30) estado_destino PK, FK
    }
    tipo_orden {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
        BOOLEAN requiere_limite
        BOOLEAN requiere_stop
    }
    lado_orden {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    vigencia {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    tipo_actor {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    orden {
        UUID id PK
        UUID usuario_id "ref. lógica"
        UUID comisionista_id "ref. lógica; nulo"
        VARCHAR(10) mercado_codigo "ref. lógica"
        VARCHAR(12) ticker "ref. lógica"
        VARCHAR(30) lado FK
        VARCHAR(30) tipo FK
        VARCHAR(30) vigencia FK
        NUMERIC cantidad
        NUMERIC precio_limite "nulo"
        NUMERIC precio_stop "nulo"
        VARCHAR(30) estado FK
        UUID clave_idempotencia UK
        NUMERIC monto_estimado
        NUMERIC comision_estimada
        UUID reserva_id "ref. lógica; nulo"
        TIMESTAMPTZ creada_en
        TIMESTAMPTZ expira_en "nulo"
        INTEGER version
    }
    transicion_estado {
        BIGINT id PK
        UUID orden_id FK
        VARCHAR(30) estado_origen FK "nulo"
        VARCHAR(30) estado_destino FK
        VARCHAR(30) actor_tipo FK
        UUID actor_id "ref. lógica; nulo"
        VARCHAR(200) motivo "nulo"
        TIMESTAMPTZ ocurrida_en
    }
    orden_encolada {
        UUID orden_id PK, FK
        VARCHAR(10) mercado_codigo "ref. lógica"
        TIMESTAMPTZ confirmada_en
        TIMESTAMPTZ liberar_en
        TIMESTAMPTZ liberada_en "nulo"
    }
    autorizacion {
        UUID orden_id PK, FK
        TIMESTAMPTZ solicitada_en
        UUID resuelta_por "ref. lógica; nulo"
        TIMESTAMPTZ resuelta_en "nulo"
        BOOLEAN aprobada "nulo"
    }
    ejecucion_orden {
        BIGINT id PK
        UUID orden_id FK
        UUID event_id UK
        NUMERIC cantidad
        NUMERIC precio
        TIMESTAMPTZ ejecutada_en
    }
    paso_saga {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    saga_orden {
        UUID orden_id PK, FK
        VARCHAR(30) paso FK
        SMALLINT intentos
        TEXT ultimo_error "nulo"
        TIMESTAMPTZ actualizada_en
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
