# ms01 · Identidad y Perfil — persistencia

**Dominio:** Cuenta · **Almacenamiento:** db01 · `bd_identidad` (PostgreSQL) + db05 (redis-state)

> **Actualización 2 nov 2026:** todo el modelo está implementado (migraciones V1–V5 de ms01). Diferencias con el bosquejo: `hash_token` es `VARCHAR(64)` con `CHECK` de 64 hexadecimales (Hibernate no valida `CHAR` contra `String`); estado nuevo `INACTIVO`; `usuario` suma `version_sesion`, `estado_cambiado_en` y `notificaciones_personalizadas`; `perfil` suma `cuenta_broker_id` y las fechas del último evento aplicado; catálogos nuevos `tipo_vista`, `orden_portafolio` y `tipo_orden`; tabla nueva `certificacion_comisionista`; el número de documento se guarda cifrado (`numero_documento_cifrado`, AES-GCM) con una huella HMAC única (`huella_documento`). Claves nuevas en db05: `recuperacion:*`, `login:fallos:*`, `login:bloqueo:*`, `*:espera:*` y `jwt:deny:usuario:{id}` (versión de sesión). El diagrama aún no refleja estos cambios.
>
> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Usuarios, credenciales, roles, perfil, intereses y preferencias. Las tablas `estado_usuario`, `rol`, `usuario`, `usuario_rol` y `outbox` ya existen en `repositorios/repos/ms01-IdentidadPerfil/src/main/resources/db/migration/V1__identidad.sql`; el resto es propuesta para las siguientes migraciones.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis.

## Tablas de `bd_identidad` (db01)

| Tabla | Para qué |
|---|---|
| `estado_usuario` | ACTIVO · OPERACIONES_RESTRINGIDAS (existe en V1). |
| `rol` | INVERSIONISTA · COMISIONISTA · ADMINISTRADOR · OFICIAL_CUMPLIMIENTO · JUNTA_DIRECTIVA (existe en V1). |
| `usuario` | Datos personales y credencial (hash). Correo único sin distinguir mayúsculas (existe en V1). |
| `usuario_rol` | Roles del usuario (N:M) (existe en V1). |
| `nivel_experiencia` | PRINCIPIANTE · INTERMEDIO · AVANZADO (nivel declarado en el registro). |
| `perfil` | Datos de perfil 1:1 con el usuario: nivel, premium (proyección de ms11) y cuenta del broker (de CuentaBrokerCreada). |
| `interes_mercado` | Mercados de interés. `mercado_codigo` apunta lógicamente a ms02.mercado. |
| `interes_sector` | Sectores de interés. `sector_codigo` apunta lógicamente a ms02.sector. |
| `canal_notificacion` | SMS · EMAIL · WHATSAPP. |
| `evento_notificable` | Eventos que el usuario puede elegir notificar (orden ejecutada, alerta, apertura…). |
| `preferencia_notificacion` | Qué evento llega por qué canal (N:M de tres vías). Se replica a ms08 con PreferenciasActualizadas. |
| `preferencia_visualizacion` | Vista, orden y ocultar activos de menor peso. |
| `preferencia_operacion` | Tipo de orden por defecto, límite diario y doble autorización (los consulta ms04). |
| `refresh_token` | Refresh tokens rotados (se guarda solo el hash). `reemplazado_por` encadena la rotación para detectar reuso. |
| `outbox` | Outbox transaccional: el evento se escribe en la misma transacción que el cambio y un publicador aparte lo envía a inf02. |
| `inbox` | Inbox / idempotencia: registra el event_id ya procesado para descartar entregas repetidas de RabbitMQ. |

## Claves en Redis

| Almacén | Clave | Tipo | TTL | Contenido |
|---|---|---|---|---|
| db05 redis-state | `mfa:{userId}` | HASH | 300 s | hash SHA-256 del código + creado_en |
| db05 redis-state | `mfa:intentos:{userId}` | STRING (INCR) | 900 s | intentos fallidos / reenvíos |
| db05 redis-state | `jwt:deny:{jti}` | STRING | vida restante del token | lista de revocación (logout, restricción) |

## Notas de diseño

- El código MFA nunca se guarda en claro ni en PostgreSQL: solo su hash en db05 con TTL.
- `perfil.premium_hasta` es una proyección local de SuscripcionActivada/Cancelada (ms11); la fuente de verdad es `bd_suscripciones`.
- Las referencias a mercados y sectores son códigos de ms02 sin FK física (una base por servicio).

Consumo de RAM: ver [ram.md](ram.md).

## Fuente Mermaid

Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):

```mermaid
erDiagram
    estado_usuario ||--o{ usuario : "estado"
    usuario ||--o{ usuario_rol : "tiene"
    rol ||--o{ usuario_rol : "tiene"
    usuario ||--o| perfil : "tiene"
    nivel_experiencia ||--o{ perfil : "tiene"
    usuario ||--o{ interes_mercado : "tiene"
    usuario ||--o{ interes_sector : "tiene"
    usuario ||--o{ preferencia_notificacion : "tiene"
    evento_notificable ||--o{ preferencia_notificacion : "tiene"
    canal_notificacion ||--o{ preferencia_notificacion : "tiene"
    usuario ||--o| preferencia_visualizacion : "tiene"
    usuario ||--o| preferencia_operacion : "tiene"
    usuario ||--o{ refresh_token : "tiene"
    refresh_token |o--o{ refresh_token : "rotación"
    estado_usuario {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    rol {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    usuario {
        UUID id PK
        VARCHAR(254) correo UK
        VARCHAR(80) nombre
        VARCHAR(80) apellido
        VARCHAR(16) telefono
        VARCHAR(100) hash_contrasena
        VARCHAR(30) estado FK
        TIMESTAMPTZ creado_en
        TIMESTAMPTZ actualizado_en
    }
    usuario_rol {
        UUID usuario_id PK, FK
        VARCHAR(30) rol_codigo PK, FK
    }
    nivel_experiencia {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    perfil {
        UUID usuario_id PK, FK
        VARCHAR(30) nivel_codigo FK
        TIMESTAMPTZ premium_hasta "nulo"
        VARCHAR(30) cuenta_broker_estado "nulo"
        TIMESTAMPTZ actualizado_en
    }
    interes_mercado {
        UUID usuario_id PK, FK
        VARCHAR(10) mercado_codigo PK "ref. lógica"
    }
    interes_sector {
        UUID usuario_id PK, FK
        VARCHAR(30) sector_codigo PK "ref. lógica"
    }
    canal_notificacion {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    evento_notificable {
        VARCHAR(30) codigo PK
        VARCHAR(120) descripcion
    }
    preferencia_notificacion {
        UUID usuario_id PK, FK
        VARCHAR(30) evento_codigo PK, FK
        VARCHAR(30) canal_codigo PK, FK
    }
    preferencia_visualizacion {
        UUID usuario_id PK, FK
        VARCHAR(20) tipo_vista
        VARCHAR(20) orden
        BOOLEAN ocultar_menor_peso
        NUMERIC umbral_peso_pct "nulo"
    }
    preferencia_operacion {
        UUID usuario_id PK, FK
        VARCHAR(20) tipo_orden_defecto
        NUMERIC limite_diario_usd "nulo"
        BOOLEAN doble_autorizacion
        NUMERIC umbral_doble_aut_usd "nulo"
    }
    refresh_token {
        UUID id PK
        UUID usuario_id FK
        CHAR(64) hash_token UK
        TIMESTAMPTZ emitido_en
        TIMESTAMPTZ expira_en
        TIMESTAMPTZ revocado_en "nulo"
        UUID reemplazado_por FK "nulo"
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
