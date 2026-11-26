# ms10 · Reportes y Analítica — persistencia

**Dominio:** Transparencia · **Almacenamiento:** db01 · `bd_reportes` (PostgreSQL, modelos de lectura), consultas pesadas en db02

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Lado de lectura (CQRS) alimentado por eventos. Las tablas `rm_*` están desnormalizadas a propósito: son proyecciones que se pueden borrar y reconstruir reprocesando eventos, por eso no se exige 3FN en ellas (sí en el resto de tablas).

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis.

## Tablas de `bd_reportes` (db01)

| Tabla | Para qué |
|---|---|
| `rm_transaccion` | Proyección de OrdenEjecutada + ComisionLiquidada: una fila lista para reportes de usuario y comisionista. |
| `rm_usuario` | Proyección de UsuarioRegistrado, Suscripcion* y actividad (para el dashboard de la junta). |
| `rm_saldo_diario` | Foto diaria de saldo y valor del portafolio (SaldoActualizado / PortafolioActualizado). |
| `rm_ingreso` | Ingresos por fuente (comisión o suscripción) y mercado. |
| `rm_metricas_trimestre` | Agregado precalculado para la junta (3 trimestres). |
| `suscripcion_reporte` | Quién pidió el reporte mensual automático y en qué formato. |
| `exportacion` | Exportaciones PDF/CSV programadas o bajo demanda. |
| `proyeccion` | Punto de control de cada proyección para reconstruirla (POST /admin/reportes/reproyectar). |
| `inbox` | Inbox / idempotencia: registra el event_id ya procesado para descartar entregas repetidas de RabbitMQ. |

## Notas de diseño

- Las relaciones dibujadas entre `rm_*` son lógicas (no se declaran FK): una proyección puede llegar antes que otra.
- No publica eventos, por eso no tiene `outbox`.
- Para reconstruir una proyección se trunca la tabla `rm_*` y se reprocesan los eventos desde `auditoria-*` (ms09) o desde una cola de reproceso.

Consumo de RAM: ver [ram.md](ram.md).

## Fuente Mermaid

Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):

```mermaid
erDiagram
    rm_usuario ||--o{ rm_transaccion : "usuario_id"
    rm_usuario ||--o{ rm_saldo_diario : "tiene"
    rm_usuario ||--o| suscripcion_reporte : "tiene"
    rm_transaccion {
        UUID orden_id PK "ref. lógica"
        UUID usuario_id "ref. lógica"
        UUID comisionista_id "ref. lógica; nulo"
        VARCHAR(12) ticker
        VARCHAR(10) mercado
        VARCHAR(30) sector
        VARCHAR(10) lado
        NUMERIC cantidad
        NUMERIC precio
        NUMERIC monto
        NUMERIC comision_acciones_ud
        NUMERIC comision_comisionista
        TIMESTAMPTZ ejecutada_en
    }
    rm_usuario {
        UUID usuario_id PK "ref. lógica"
        VARCHAR(30) tipo_usuario
        TIMESTAMPTZ registrado_en
        BOOLEAN premium
        TIMESTAMPTZ ultima_operacion_en "nulo"
    }
    rm_saldo_diario {
        UUID usuario_id PK "ref. lógica"
        DATE fecha PK
        NUMERIC saldo
        NUMERIC valor_portafolio
    }
    rm_ingreso {
        BIGINT id PK
        VARCHAR(20) fuente
        VARCHAR(10) mercado "nulo"
        NUMERIC monto
        UUID event_id UK
        TIMESTAMPTZ ocurrido_en
    }
    rm_metricas_trimestre {
        CHAR(7) trimestre PK
        VARCHAR(10) mercado PK
        VARCHAR(30) sector PK
        NUMERIC volumen
        NUMERIC ingresos
        INTEGER usuarios_activos
    }
    suscripcion_reporte {
        UUID usuario_id PK "ref. lógica"
        VARCHAR(5) formato "PDF|CSV"
        BOOLEAN activo
    }
    exportacion {
        UUID id PK
        UUID solicitada_por "ref. lógica"
        VARCHAR(40) tipo_reporte
        VARCHAR(5) formato
        JSONB parametros
        VARCHAR(20) estado
        VARCHAR(200) ruta_archivo "nulo"
        TIMESTAMPTZ creada_en
        TIMESTAMPTZ terminada_en "nulo"
    }
    proyeccion {
        VARCHAR(40) nombre PK
        UUID ultimo_event_id "nulo"
        TIMESTAMPTZ ultimo_evento_en "nulo"
        TIMESTAMPTZ reconstruida_en "nulo"
    }
    inbox {
        UUID event_id PK
        VARCHAR(80) tipo_evento
        TIMESTAMPTZ recibido_en
        TIMESTAMPTZ procesado_en "nulo"
    }
```
