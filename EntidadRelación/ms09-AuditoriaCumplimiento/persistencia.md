# ms09 · Auditoría y Cumplimiento — persistencia

**Dominio:** Transparencia · **Almacenamiento:** db06 · índices `auditoria-*` (Elasticsearch) + db01 · `bd_cumplimiento` (PostgreSQL)

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. La evidencia de negocio es un documento append-only por evento en Elasticsearch, encadenado por hash. Las investigaciones, reglas de anomalía y restricciones son relacionales en `bd_cumplimiento`.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis.

**Modelo de documentos (Elasticsearch).** Cada caja verde azulado es un índice (o patrón de índices) con su mapping; filas sombreadas = objetos anidados. Mismo criterio que el diagrama de modelado de MongoDB.

## Tablas de `bd_cumplimiento` (db01)

| Tabla | Para qué |
|---|---|
| `regla_anomalia` | Reglas como plugins (spoofing, wash trading, volumen atípico). |
| `parametro_regla` | Parámetros de cada regla (ventana, umbral…). |
| `severidad` | BAJA · MEDIA · ALTA. |
| `estado_alerta` | NUEVA · EN_INVESTIGACION · DESCARTADA · CONFIRMADA. |
| `alerta_anomalia` | Anomalía detectada; los documentos de `auditoria-*` que la sustentan van en `evidencia_alerta`. |
| `evidencia_alerta` | Documentos de Elasticsearch que sustentan la alerta (1 fila por documento, 1FN). |
| `estado_investigacion` | ABIERTA · EN_CURSO · CERRADA. |
| `investigacion` | Caso abierto por cumplimiento. |
| `investigacion_alerta` | Alertas agrupadas en una investigación (N:M). |
| `nota_investigacion` | Documentación del caso. |
| `restriccion_usuario` | Restricciones aplicadas y levantadas (origen de UsuarioRestringido / RestriccionLevantada). |
| `reporte_auditoria` | Reportes generados (POST /auditoria/reportes). |
| `outbox` | Outbox transaccional: el evento se escribe en la misma transacción que el cambio y un publicador aparte lo envía a inf02. |
| `inbox` | Inbox / idempotencia: registra el event_id ya procesado para descartar entregas repetidas de RabbitMQ. |

## Índices en db06 (Elasticsearch)

### `auditoria-AAAA.MM`

Índice mensual append-only (Elasticsearch). `_id` = event_id para que un reintento no duplique. Sin updates ni deletes (rol de escritura solo con `create`).

```js
{
  event_id: <keyword>,  // _id
  tipo_evento: <keyword>,
  productor: <keyword>,  // ms#
  ocurrido_en: <date>,
  registrado_en: <date>,
  actor: {
    id: <keyword>,
    rol: <keyword>,
    ip: <ip>
  },
  usuario_id: <keyword>,  // ↗ ms01
  orden_id: <keyword>,  // ↗ ms04
  comisionista_id: <keyword>,
  ticker: <keyword>,
  mercado: <keyword>,
  estado: <keyword>,
  monto: <scaled_float>,
  contexto_mercado: {
    precio: <scaled_float>,
    bid: <scaled_float>,
    ask: <scaled_float>
  },
  payload: <flattened>,  // evento completo
  cadena: {
    secuencia: <long>,
    hash_anterior: <keyword>,
    hash: <keyword>  // SHA-256
  }
}
```

Índices: `alias auditoria (lectura)` · `ILM: hot → warm, sin borrado hasta definir retención legal`

## Notas de diseño

- Los IDs de evidencia (`evidencia_alerta.evento_id`) son `_id` de Elasticsearch: referencia lógica entre db01 y db06.
- La cadena de hash (`cadena.secuencia`, `hash_anterior`) la escribe un único consumidor en orden para que la secuencia no tenga huecos.
- La retención legal está pendiente (catálogo §9); hasta definirla, ILM no borra índices de auditoría.

Consumo de RAM: ver [ram.md](ram.md).

## Fuente Mermaid

Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):

```mermaid
erDiagram
    regla_anomalia ||--o{ parametro_regla : "tiene"
    regla_anomalia ||--o{ alerta_anomalia : "tiene"
    severidad ||--o{ alerta_anomalia : "tiene"
    estado_alerta ||--o{ alerta_anomalia : "tiene"
    alerta_anomalia ||--o{ evidencia_alerta : "tiene"
    estado_investigacion ||--o{ investigacion : "tiene"
    investigacion ||--o{ investigacion_alerta : "tiene"
    alerta_anomalia ||--o{ investigacion_alerta : "tiene"
    investigacion ||--o{ nota_investigacion : "tiene"
    investigacion |o--o{ restriccion_usuario : "tiene"
    regla_anomalia {
        VARCHAR(30) codigo PK
        VARCHAR(80) nombre
        VARCHAR(80) plugin
        VARCHAR(20) version
        BOOLEAN activa
    }
    parametro_regla {
        VARCHAR(30) regla_codigo PK, FK
        VARCHAR(40) nombre PK
        VARCHAR(80) valor
        VARCHAR(20) tipo_dato
    }
    severidad {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    estado_alerta {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    alerta_anomalia {
        UUID id PK
        VARCHAR(30) regla_codigo FK
        UUID usuario_id "ref. lógica"
        VARCHAR(30) severidad FK
        VARCHAR(30) estado FK
        TIMESTAMPTZ detectada_en
    }
    evidencia_alerta {
        UUID alerta_id PK, FK
        UUID evento_id PK "ref. lógica"
    }
    estado_investigacion {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    investigacion {
        UUID id PK
        UUID usuario_id "ref. lógica"
        UUID abierta_por "ref. lógica"
        VARCHAR(30) estado FK
        TIMESTAMPTZ abierta_en
        TIMESTAMPTZ cerrada_en "nulo"
        TEXT conclusion "nulo"
    }
    investigacion_alerta {
        UUID investigacion_id PK, FK
        UUID alerta_id PK, FK
    }
    nota_investigacion {
        BIGINT id PK
        UUID investigacion_id FK
        UUID autor_id "ref. lógica"
        TEXT texto
        TIMESTAMPTZ creada_en
    }
    restriccion_usuario {
        UUID id PK
        UUID usuario_id "ref. lógica"
        UUID investigacion_id FK "nulo"
        VARCHAR(20) origen "AUTOMATICA|MANUAL"
        UUID aplicada_por "ref. lógica; nulo"
        TIMESTAMPTZ aplicada_en
        UUID levantada_por "ref. lógica; nulo"
        TIMESTAMPTZ levantada_en "nulo"
    }
    reporte_auditoria {
        UUID id PK
        UUID solicitado_por "ref. lógica"
        JSONB filtros
        VARCHAR(20) estado
        VARCHAR(200) ruta_archivo "nulo"
        TIMESTAMPTZ solicitado_en
        TIMESTAMPTZ generado_en "nulo"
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
