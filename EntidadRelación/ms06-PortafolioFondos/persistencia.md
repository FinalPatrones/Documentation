# ms06 · Portafolio y Fondos — persistencia

**Dominio:** Trading · **Almacenamiento:** db01 · `bd_portafolio` (PostgreSQL), lecturas en db02, lectura de `cot:{ticker}` en db04

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Libro contable: saldo, posiciones, reservas de la saga, movimientos inmutables, comisiones (con división comisionista) y ganancias realizadas.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis.

## Tablas de `bd_portafolio` (db01)

| Tabla | Para qué |
|---|---|
| `cuenta_saldo` | Saldo por usuario. `disponible` y `reservado` se materializan para poder bloquear la fila (`SELECT … FOR UPDATE`); el total es la suma y no se guarda. |
| `posicion` | Acciones que tiene el usuario. El valor actual se calcula con `cot:{ticker}` de db04, no se guarda. |
| `estado_reserva` | ACTIVA · CONSUMIDA · LIBERADA. |
| `tipo_reserva` | FONDOS (compra) · ACCIONES (venta). |
| `reserva` | Reserva síncrona pedida por la saga de ms04; una por orden. |
| `tipo_movimiento` | DEPOSITO · COMPRA · VENTA · COMISION · RESERVA · LIBERACION · RETIRO. |
| `movimiento` | Libro inmutable (solo INSERT). Fuente para conciliar el saldo materializado. |
| `parametro_comision` | Porcentaje de comisión por mercado con vigencia (2 % por defecto). |
| `parametro_division` | División de la comisión cuando hay comisionista (60/40) con vigencia. |
| `liquidacion_comisionista` | Liquidación periódica de comisiones a un comisionista. |
| `comision` | Desglose de la comisión cobrada en un movimiento (redondeo a 2 decimales). |
| `pyg_realizada` | Ganancia o pérdida realizada en una venta (costo promedio vs. precio de venta). |
| `outbox` | Outbox transaccional: el evento se escribe en la misma transacción que el cambio y un publicador aparte lo envía a inf02. |
| `inbox` | Inbox / idempotencia: registra el event_id ya procesado para descartar entregas repetidas de RabbitMQ. |

## Notas de diseño

- Única desnormalización controlada: `disponible`/`reservado` en `cuenta_saldo` (y `cantidad` en `posicion`), necesaria para el bloqueo pesimista contra doble gasto. Se verifica contra `movimiento` en la conciliación.
- `comision.base` y `porcentaje` congelan los parámetros vigentes en el momento; por eso no dependen de `parametro_comision`.
- ms06 solo **lee** `cot:{ticker}` de db04 para valorizar; no escribe en Redis, así que no tiene `ram.md` propio (ver README).

## Fuente Mermaid

Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):

```mermaid
erDiagram
    cuenta_saldo ||--o{ posicion : "tiene"
    cuenta_saldo ||--o{ reserva : "tiene"
    cuenta_saldo ||--o{ movimiento : "tiene"
    estado_reserva ||--o{ reserva : "tiene"
    tipo_reserva ||--o{ reserva : "tiene"
    tipo_movimiento ||--o{ movimiento : "tiene"
    reserva |o--o{ movimiento : "tiene"
    movimiento ||--o| comision : "tiene"
    liquidacion_comisionista |o--o{ comision : "tiene"
    movimiento ||--o| pyg_realizada : "tiene"
    cuenta_saldo {
        UUID usuario_id PK "ref. lógica"
        CHAR(3) moneda
        NUMERIC disponible
        NUMERIC reservado
        INTEGER version
        TIMESTAMPTZ actualizada_en
    }
    posicion {
        UUID usuario_id PK, FK
        VARCHAR(12) ticker PK "ref. lógica"
        VARCHAR(10) mercado_codigo "ref. lógica"
        NUMERIC cantidad
        NUMERIC cantidad_reservada
        NUMERIC costo_promedio
        TIMESTAMPTZ actualizada_en
    }
    estado_reserva {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    tipo_reserva {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    reserva {
        UUID id PK
        UUID orden_id UK "ref. lógica"
        UUID usuario_id FK
        VARCHAR(30) tipo FK
        NUMERIC monto "nulo"
        VARCHAR(12) ticker "nulo"
        NUMERIC cantidad "nulo"
        VARCHAR(30) estado FK
        TIMESTAMPTZ creada_en
        TIMESTAMPTZ cerrada_en "nulo"
    }
    tipo_movimiento {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    movimiento {
        UUID id PK
        UUID usuario_id FK
        VARCHAR(30) tipo FK
        UUID orden_id "ref. lógica; nulo"
        UUID reserva_id FK "nulo"
        NUMERIC monto
        VARCHAR(12) ticker "nulo"
        NUMERIC cantidad "nulo"
        NUMERIC precio "nulo"
        TIMESTAMPTZ ocurrido_en
    }
    parametro_comision {
        VARCHAR(10) mercado_codigo PK "ref. lógica"
        TIMESTAMPTZ vigente_desde PK
        NUMERIC porcentaje
    }
    parametro_division {
        TIMESTAMPTZ vigente_desde PK
        NUMERIC pct_acciones_ud
        NUMERIC pct_comisionista
    }
    liquidacion_comisionista {
        UUID id PK
        UUID comisionista_id "ref. lógica"
        DATE periodo_desde
        DATE periodo_hasta
        NUMERIC total
        TIMESTAMPTZ liquidada_en
    }
    comision {
        UUID movimiento_id PK, FK
        NUMERIC base
        NUMERIC porcentaje
        NUMERIC parte_acciones_ud
        NUMERIC parte_comisionista
        UUID comisionista_id "ref. lógica; nulo"
        UUID liquidacion_id FK "nulo"
    }
    pyg_realizada {
        UUID movimiento_id PK, FK
        NUMERIC costo_base
        NUMERIC ingreso
        NUMERIC resultado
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
