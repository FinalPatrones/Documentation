# ms11 · Suscripciones — persistencia

**Dominio:** Cuenta · **Almacenamiento:** db01 · `bd_suscripciones` (PostgreSQL)

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Planes, cliente de Stripe por usuario, suscripciones, sesiones de checkout, pagos y webhooks de Stripe ya procesados.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis.

## Tablas de `bd_suscripciones` (db01)

| Tabla | Para qué |
|---|---|
| `plan` | MENSUAL (USD 12) · ANUAL (USD 120). |
| `cliente_stripe` | Cliente de Stripe de cada usuario. |
| `estado_suscripcion` | ACTIVA · CANCELADA · VENCIDA · PAGO_FALLIDO · INCOMPLETA. |
| `suscripcion` | Suscripción del usuario; `cancelar_al_final` = canceló la renovación pero sigue activa hasta `periodo_fin`. |
| `sesion_checkout` | Sesiones de Stripe Checkout creadas (modo prueba). |
| `estado_pago` | PAGADO · FALLIDO · REEMBOLSADO. |
| `pago` | Facturas pagadas o fallidas (historial de pagos). |
| `evento_stripe` | Webhooks de Stripe ya procesados: idempotencia (Stripe reintenta). |
| `outbox` | Outbox transaccional: el evento se escribe en la misma transacción que el cambio y un publicador aparte lo envía a inf02. |

## Notas de diseño

- `evento_stripe` hace el papel de inbox para los webhooks (no consume de RabbitMQ).
- No se guarda ningún dato de tarjeta: todo el pago ocurre en Stripe Checkout.
- El repo Rails tiene además `cache_schema.rb`, `queue_schema.rb` y `cable_schema.rb` (Solid Cache/Queue/Cable de Rails 8); si se usan, viven en la misma `bd_suscripciones` y no forman parte del dominio.

## Fuente Mermaid

Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):

```mermaid
erDiagram
    cliente_stripe ||--o{ suscripcion : "tiene"
    plan ||--o{ suscripcion : "tiene"
    estado_suscripcion ||--o{ suscripcion : "tiene"
    cliente_stripe ||--o{ sesion_checkout : "tiene"
    plan ||--o{ sesion_checkout : "tiene"
    suscripcion ||--o{ pago : "tiene"
    estado_pago ||--o{ pago : "tiene"
    plan {
        VARCHAR(20) codigo PK
        VARCHAR(60) nombre
        NUMERIC precio_usd
        VARCHAR(10) intervalo "month|year"
        VARCHAR(60) stripe_price_id UK
        BOOLEAN activo
    }
    cliente_stripe {
        UUID usuario_id PK "ref. lógica"
        VARCHAR(60) stripe_customer_id UK
        TIMESTAMPTZ creado_en
    }
    estado_suscripcion {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    suscripcion {
        UUID id PK
        UUID usuario_id FK
        VARCHAR(20) plan_codigo FK
        VARCHAR(60) stripe_subscription_id UK
        VARCHAR(30) estado FK
        TIMESTAMPTZ periodo_inicio
        TIMESTAMPTZ periodo_fin
        BOOLEAN cancelar_al_final
        TIMESTAMPTZ creada_en
        TIMESTAMPTZ actualizada_en
    }
    sesion_checkout {
        VARCHAR(80) stripe_session_id PK
        UUID usuario_id FK
        VARCHAR(20) plan_codigo FK
        VARCHAR(20) estado
        TIMESTAMPTZ creada_en
        TIMESTAMPTZ completada_en "nulo"
    }
    estado_pago {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    pago {
        UUID id PK
        UUID suscripcion_id FK
        VARCHAR(60) stripe_invoice_id UK
        NUMERIC monto
        CHAR(3) moneda
        VARCHAR(30) estado FK
        TIMESTAMPTZ ocurrido_en
    }
    evento_stripe {
        VARCHAR(60) stripe_event_id PK
        VARCHAR(60) tipo
        TIMESTAMPTZ recibido_en
        TIMESTAMPTZ procesado_en "nulo"
        JSONB payload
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
```
