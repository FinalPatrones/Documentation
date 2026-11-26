# ms02 · Mercados — persistencia

**Dominio:** Mercado · **Almacenamiento:** db01 · `bd_mercados` (PostgreSQL) + db04 (redis-cache) + db05 (redis-state)

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Fuente de verdad de la información estática de los mercados: catálogo, acciones habilitadas, horarios, feriados y restricciones.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis.

## Tablas de `bd_mercados` (db01)

| Tabla | Para qué |
|---|---|
| `mercado` | NYSE, NASDAQ (y LSE, TSE, ASX según el alcance). Zona horaria IANA para `zoneinfo`. |
| `sector` | Sectores (tecnología, energía, salud…). |
| `accion` | Acciones habilitadas por mercado con sus propiedades estáticas. |
| `horario_regular` | Apertura y cierre por día de la semana (hora local del mercado). |
| `tipo_horario_especial` | FERIADO · CIERRE_ANTICIPADO · APERTURA_TARDIA. |
| `horario_especial` | Feriados y horarios especiales por fecha. |
| `restriccion` | Restricción temporal sobre un mercado completo o sobre una acción. |
| `cambio_horario` | Historial de cambios de horario (escenario 7); origen de HorarioMercadoCambiado. |
| `outbox` | Outbox transaccional: el evento se escribe en la misma transacción que el cambio y un publicador aparte lo envía a inf02. |

## Claves en Redis

| Almacén | Clave | Tipo | TTL | Contenido |
|---|---|---|---|---|
| db04 redis-cache | `mercado:{codigo}:estado` | HASH | 60 s | abierto, próxima apertura, actualizado_en |
| db05 redis-state | `lock:scheduler-mercados` | STRING (SET NX PX) | 30 s renovable | id de la instancia líder del scheduler |

## Notas de diseño

- No consume eventos, por eso no tiene `inbox`.
- `creada_por` y `cambiado_por` son IDs de ms01 (referencia lógica).
- El estado abierto/cerrado no se guarda en PostgreSQL: se calcula con horario + feriados + zona horaria y se cachea en db04.

Consumo de RAM: ver [ram.md](ram.md).

## Fuente Mermaid

Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):

```mermaid
erDiagram
    mercado ||--o{ accion : "tiene"
    sector ||--o{ accion : "tiene"
    mercado ||--o{ horario_regular : "tiene"
    mercado ||--o{ horario_especial : "tiene"
    tipo_horario_especial ||--o{ horario_especial : "tiene"
    mercado ||--o{ restriccion : "tiene"
    accion |o--o{ restriccion : "tiene"
    mercado ||--o{ cambio_horario : "tiene"
    mercado {
        VARCHAR(10) codigo PK
        VARCHAR(80) nombre
        VARCHAR(40) zona_horaria
        CHAR(3) moneda
        BOOLEAN habilitado
    }
    sector {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    accion {
        BIGINT id PK
        VARCHAR(10) mercado_codigo FK, UK
        VARCHAR(12) ticker UK
        VARCHAR(120) nombre_empresa
        VARCHAR(30) sector_codigo FK
        BOOLEAN habilitada
    }
    horario_regular {
        VARCHAR(10) mercado_codigo PK, FK
        SMALLINT dia_semana PK
        TIME apertura
        TIME cierre
    }
    tipo_horario_especial {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    horario_especial {
        BIGINT id PK
        VARCHAR(10) mercado_codigo FK, UK
        DATE fecha UK
        VARCHAR(30) tipo_codigo FK
        TIME apertura "nulo"
        TIME cierre "nulo"
        VARCHAR(120) descripcion
    }
    restriccion {
        BIGINT id PK
        VARCHAR(10) mercado_codigo FK
        BIGINT accion_id FK "nulo"
        VARCHAR(200) motivo
        TIMESTAMPTZ inicia_en
        TIMESTAMPTZ termina_en "nulo"
        UUID creada_por "ref. lógica"
    }
    cambio_horario {
        BIGINT id PK
        VARCHAR(10) mercado_codigo FK
        SMALLINT dia_semana
        TIME apertura_anterior
        TIME cierre_anterior
        TIME apertura_nueva
        TIME cierre_nuevo
        DATE vigente_desde
        UUID cambiado_por "ref. lógica"
        TIMESTAMPTZ cambiado_en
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
