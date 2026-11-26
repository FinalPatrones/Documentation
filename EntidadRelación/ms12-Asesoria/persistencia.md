# ms12 · Asesoría (condicional) — persistencia

**Dominio:** Cuenta · **Almacenamiento:** db01 · `bd_asesoria` (PostgreSQL)

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Comisionistas certificados, asociación cliente–comisionista, perfil de inversión, propuestas con varias órdenes, revisión y firma. Condicional al escenario 6 (en negociación).

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis.

## Tablas de `bd_asesoria` (db01)

| Tabla | Para qué |
|---|---|
| `comisionista` | Comisionista certificado (el usuario tiene rol COMISIONISTA en ms01). |
| `tipo_acuerdo` | CONTINUO · PUNTUAL (por negociar con el cliente). |
| `estado_asociacion` | ACTIVA · TERMINADA. |
| `asociacion` | Relación cliente–comisionista. Índice único parcial: un cliente tiene a lo sumo una asociación ACTIVA. |
| `tolerancia_riesgo` | CONSERVADOR · MODERADO · AGRESIVO. |
| `perfil_inversion` | Perfil de riesgo y objetivos del cliente. |
| `estado_propuesta` | PENDIENTE · APROBADA · RECHAZADA · VENCIDA. |
| `propuesta` | Propuesta de estrategia del comisionista para un cliente. |
| `propuesta_orden` | Órdenes que componen la propuesta; `orden_id` se llena cuando ms04 la crea. |
| `orden_por_revisar` | Órdenes del cliente (OrdenCreada de ms04) que esperan revisión del comisionista. |
| `firma` | Firma del comisionista sobre una orden (origen de OrdenFirmada). |
| `outbox` | Outbox transaccional: el evento se escribe en la misma transacción que el cambio y un publicador aparte lo envía a inf02. |
| `inbox` | Inbox / idempotencia: registra el event_id ya procesado para descartar entregas repetidas de RabbitMQ. |

## Notas de diseño

- La autorización por objeto ("cada comisionista ve solo a sus clientes") se resuelve con `asociacion` ACTIVA.
- Si el escenario 6 se recorta, la base completa desaparece; ms04 y ms06 siguen soportando el estado Firmada por Comisionista y la división 60/40.

## Fuente Mermaid

Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):

```mermaid
erDiagram
    comisionista ||--o{ asociacion : "tiene"
    tipo_acuerdo ||--o{ asociacion : "tiene"
    estado_asociacion ||--o{ asociacion : "tiene"
    tolerancia_riesgo ||--o{ perfil_inversion : "tiene"
    asociacion ||--o{ propuesta : "tiene"
    estado_propuesta ||--o{ propuesta : "tiene"
    propuesta ||--o{ propuesta_orden : "tiene"
    asociacion ||--o{ orden_por_revisar : "tiene"
    asociacion ||--o{ firma : "tiene"
    propuesta_orden |o--o{ firma : "si viene de propuesta"
    comisionista {
        UUID usuario_id PK "ref. lógica"
        VARCHAR(40) numero_certificacion UK
        VARCHAR(80) entidad_certificadora
        DATE certificado_hasta
        BOOLEAN activo
        TEXT biografia "nulo"
    }
    tipo_acuerdo {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    estado_asociacion {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    asociacion {
        UUID id PK
        UUID cliente_id "ref. lógica"
        UUID comisionista_id FK
        VARCHAR(30) tipo_acuerdo FK
        VARCHAR(30) estado FK
        BOOLEAN opera_a_nombre
        TIMESTAMPTZ iniciada_en
        TIMESTAMPTZ terminada_en "nulo"
    }
    tolerancia_riesgo {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    perfil_inversion {
        UUID cliente_id PK "ref. lógica"
        VARCHAR(30) tolerancia FK
        SMALLINT horizonte_meses
        TEXT objetivos
        TIMESTAMPTZ actualizado_en
    }
    estado_propuesta {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    propuesta {
        UUID id PK
        UUID asociacion_id FK
        VARCHAR(120) titulo
        TEXT justificacion
        VARCHAR(30) estado FK
        TIMESTAMPTZ creada_en
        TIMESTAMPTZ respondida_en "nulo"
    }
    propuesta_orden {
        UUID id PK
        UUID propuesta_id FK
        VARCHAR(12) ticker "ref. lógica"
        VARCHAR(10) lado
        VARCHAR(20) tipo_orden
        NUMERIC cantidad
        NUMERIC precio_limite "nulo"
        NUMERIC precio_stop "nulo"
        UUID orden_id "ref. lógica; nulo"
    }
    orden_por_revisar {
        UUID orden_id PK "ref. lógica"
        UUID asociacion_id FK
        TIMESTAMPTZ recibida_en
        VARCHAR(20) estado "PENDIENTE|FIRMADA|RECHAZADA"
    }
    firma {
        UUID orden_id PK "ref. lógica"
        UUID asociacion_id FK
        UUID propuesta_orden_id FK "nulo"
        CHAR(64) hash_firma
        TIMESTAMPTZ firmada_en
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
