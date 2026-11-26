"""Modelo de persistencia por microservicio (bosquejo, 26 oct 2026).

Fuente de los diagramas de docs/EntidadRelación. Se edita aquí y se regenera con
`python3 generar.py`. Banderas de columna: PK, FK, UK, LR (referencia lógica a
otro ms#: no hay llave foránea física entre bases), N (admite nulo).
Relaciones: (padre, hijo, tipo, etiqueta) con tipo 1N, 0N (FK que admite nulo),
11 (uno a uno) o NN (tabla puente, se dibuja como dos 1N).
"""

# --------------------------------------------------------------------------
# Tablas comunes del patrón outbox / inbox (catálogo §8)
# --------------------------------------------------------------------------

def outbox():
    return ("outbox", "Outbox transaccional: el evento se escribe en la misma transacción que el cambio y un publicador aparte lo envía a inf02.", [
        ("id", "UUID", "PK"),
        ("agregado_tipo", "VARCHAR(60)", ""),
        ("agregado_id", "UUID", ""),
        ("tipo_evento", "VARCHAR(80)", ""),
        ("payload", "JSONB", ""),
        ("creado_en", "TIMESTAMPTZ", ""),
        ("publicado_en", "TIMESTAMPTZ", "N"),
    ])


def inbox():
    return ("inbox", "Inbox / idempotencia: registra el event_id ya procesado para descartar entregas repetidas de RabbitMQ.", [
        ("event_id", "UUID", "PK"),
        ("tipo_evento", "VARCHAR(80)", ""),
        ("recibido_en", "TIMESTAMPTZ", ""),
        ("procesado_en", "TIMESTAMPTZ", "N"),
    ])


def catalogo(nombre, desc, extra=()):
    return (nombre, desc, [("codigo", "VARCHAR(30)", "PK"), ("descripcion", "VARCHAR(120)", ""), *extra])


# --------------------------------------------------------------------------
# Servicios
# --------------------------------------------------------------------------

SERVICIOS = []


def servicio(**kw):
    kw.setdefault("tablas", [])
    kw.setdefault("relaciones", [])
    kw.setdefault("colecciones", [])
    kw.setdefault("refs_doc", [])
    kw.setdefault("redis", [])
    kw.setdefault("redis_refs", [])
    kw.setdefault("notas", [])
    kw.setdefault("ram", None)
    SERVICIOS.append(kw)


# ms01 · Identidad y Perfil ------------------------------------------------
servicio(
    id="ms01", carpeta="ms01-IdentidadPerfil", nombre="Identidad y Perfil", dominio="Cuenta",
    almacenes="db01 · `bd_identidad` (PostgreSQL) + db05 (redis-state)",
    base="bd_identidad",
    resumen="Usuarios, credenciales, roles, perfil, intereses y preferencias. Las tablas `estado_usuario`, `rol`, `usuario`, `usuario_rol` y `outbox` ya existen en `repositorios/repos/ms01-IdentidadPerfil/src/main/resources/db/migration/V1__identidad.sql`; el resto es propuesta para las siguientes migraciones.",
    tablas=[
        catalogo("estado_usuario", "ACTIVO · OPERACIONES_RESTRINGIDAS (existe en V1)."),
        catalogo("rol", "INVERSIONISTA · COMISIONISTA · ADMINISTRADOR · OFICIAL_CUMPLIMIENTO · JUNTA_DIRECTIVA (existe en V1)."),
        ("usuario", "Datos personales y credencial (hash). Correo único sin distinguir mayúsculas (existe en V1).", [
            ("id", "UUID", "PK"), ("correo", "VARCHAR(254)", "UK"), ("nombre", "VARCHAR(80)", ""),
            ("apellido", "VARCHAR(80)", ""), ("telefono", "VARCHAR(16)", ""), ("hash_contrasena", "VARCHAR(100)", ""),
            ("estado", "VARCHAR(30)", "FK"), ("creado_en", "TIMESTAMPTZ", ""), ("actualizado_en", "TIMESTAMPTZ", ""),
        ]),
        ("usuario_rol", "Roles del usuario (N:M) (existe en V1).", [
            ("usuario_id", "UUID", "PK,FK"), ("rol_codigo", "VARCHAR(30)", "PK,FK"),
        ]),
        catalogo("nivel_experiencia", "PRINCIPIANTE · INTERMEDIO · AVANZADO (nivel declarado en el registro)."),
        ("perfil", "Datos de perfil 1:1 con el usuario: nivel, premium (proyección de ms11) y cuenta del broker (de CuentaBrokerCreada).", [
            ("usuario_id", "UUID", "PK,FK"), ("nivel_codigo", "VARCHAR(30)", "FK"),
            ("premium_hasta", "TIMESTAMPTZ", "N"), ("cuenta_broker_estado", "VARCHAR(30)", "N"),
            ("actualizado_en", "TIMESTAMPTZ", ""),
        ]),
        ("interes_mercado", "Mercados de interés. `mercado_codigo` apunta lógicamente a ms02.mercado.", [
            ("usuario_id", "UUID", "PK,FK"), ("mercado_codigo", "VARCHAR(10)", "PK,LR"),
        ]),
        ("interes_sector", "Sectores de interés. `sector_codigo` apunta lógicamente a ms02.sector.", [
            ("usuario_id", "UUID", "PK,FK"), ("sector_codigo", "VARCHAR(30)", "PK,LR"),
        ]),
        catalogo("canal_notificacion", "SMS · EMAIL · WHATSAPP."),
        catalogo("evento_notificable", "Eventos que el usuario puede elegir notificar (orden ejecutada, alerta, apertura…)."),
        ("preferencia_notificacion", "Qué evento llega por qué canal (N:M de tres vías). Se replica a ms08 con PreferenciasActualizadas.", [
            ("usuario_id", "UUID", "PK,FK"), ("evento_codigo", "VARCHAR(30)", "PK,FK"), ("canal_codigo", "VARCHAR(30)", "PK,FK"),
        ]),
        ("preferencia_visualizacion", "Vista, orden y ocultar activos de menor peso.", [
            ("usuario_id", "UUID", "PK,FK"), ("tipo_vista", "VARCHAR(20)", ""), ("orden", "VARCHAR(20)", ""),
            ("ocultar_menor_peso", "BOOLEAN", ""), ("umbral_peso_pct", "NUMERIC(5,2)", "N"),
        ]),
        ("preferencia_operacion", "Tipo de orden por defecto, límite diario y doble autorización (los consulta ms04).", [
            ("usuario_id", "UUID", "PK,FK"), ("tipo_orden_defecto", "VARCHAR(20)", ""),
            ("limite_diario_usd", "NUMERIC(18,2)", "N"), ("doble_autorizacion", "BOOLEAN", ""),
            ("umbral_doble_aut_usd", "NUMERIC(18,2)", "N"),
        ]),
        ("refresh_token", "Refresh tokens rotados (se guarda solo el hash). `reemplazado_por` encadena la rotación para detectar reuso.", [
            ("id", "UUID", "PK"), ("usuario_id", "UUID", "FK"), ("hash_token", "CHAR(64)", "UK"),
            ("emitido_en", "TIMESTAMPTZ", ""), ("expira_en", "TIMESTAMPTZ", ""), ("revocado_en", "TIMESTAMPTZ", "N"),
            ("reemplazado_por", "UUID", "FK,N"),
        ]),
        outbox(), inbox(),
    ],
    relaciones=[
        ("estado_usuario", "usuario", "1N", "estado"),
        ("usuario", "usuario_rol", "1N", ""), ("rol", "usuario_rol", "1N", ""),
        ("usuario", "perfil", "11", ""), ("nivel_experiencia", "perfil", "1N", ""),
        ("usuario", "interes_mercado", "1N", ""), ("usuario", "interes_sector", "1N", ""),
        ("usuario", "preferencia_notificacion", "1N", ""), ("evento_notificable", "preferencia_notificacion", "1N", ""),
        ("canal_notificacion", "preferencia_notificacion", "1N", ""),
        ("usuario", "preferencia_visualizacion", "11", ""), ("usuario", "preferencia_operacion", "11", ""),
        ("usuario", "refresh_token", "1N", ""), ("refresh_token", "refresh_token", "0N", "rotación"),
    ],
    redis=[("db05", "redis-state", [
        ("mfa:{userId}", "HASH", "300 s", "hash SHA-256 del código + creado_en"),
        ("mfa:intentos:{userId}", "STRING (INCR)", "900 s", "intentos fallidos / reenvíos"),
        ("jwt:deny:{jti}", "STRING", "vida restante del token", "lista de revocación (logout, restricción)"),
    ])],
    redis_refs=[("usuario", "db05", "id → {userId}")],
    notas=[
        "El código MFA nunca se guarda en claro ni en PostgreSQL: solo su hash en db05 con TTL.",
        "`perfil.premium_hasta` es una proyección local de SuscripcionActivada/Cancelada (ms11); la fuente de verdad es `bd_suscripciones`.",
        "Las referencias a mercados y sectores son códigos de ms02 sin FK física (una base por servicio).",
    ],
    ram=dict(
        proceso="JVM (Spring Boot). Límite de contenedor sugerido 512 MB con `-Xmx384m`.",
        claves=[
            ("mfa:{userId}", "≈ 1 500 logins simultáneos en pico (RNF-01)", 1500, 220),
            ("mfa:intentos:{userId}", "mismo universo que mfa", 1500, 90),
            ("jwt:deny:{jti}", "logouts y revocaciones dentro de la vida del access token (15 min)", 3000, 110),
        ],
        texto="""Todas las claves de ms01 en db05 llevan TTL, así que la memoria se recicla sola: el peor caso queda por debajo de 1 MB de los 128 MB de `maxmemory` de db05. Como db05 es `noeviction`, **una clave sin TTL es un error**: si db05 se llenara, los `SET` fallarían y nadie podría iniciar sesión. Por eso el TTL se fija en el mismo comando (`SET … EX` / `HSET` + `EXPIRE` en un `MULTI`).

El access token dura 15 min, así que `jwt:deny:{jti}` nunca vive más que eso. Si en el futuro el access token se alarga, la lista de revocación crece proporcionalmente.

En la JVM no se guarda estado de sesión (servicio sin estado); la única caché en proceso propuesta es la de las llaves JWKS propias (unos KB).""",
    ),
)

# ms02 · Mercados -----------------------------------------------------------
servicio(
    id="ms02", carpeta="ms02-Mercados", nombre="Mercados", dominio="Mercado",
    almacenes="db01 · `bd_mercados` (PostgreSQL) + db04 (redis-cache) + db05 (redis-state)",
    base="bd_mercados",
    resumen="Fuente de verdad de la información estática de los mercados: catálogo, acciones habilitadas, horarios, feriados y restricciones.",
    tablas=[
        ("mercado", "NYSE, NASDAQ (y LSE, TSE, ASX según el alcance). Zona horaria IANA para `zoneinfo`.", [
            ("codigo", "VARCHAR(10)", "PK"), ("nombre", "VARCHAR(80)", ""), ("zona_horaria", "VARCHAR(40)", ""),
            ("moneda", "CHAR(3)", ""), ("habilitado", "BOOLEAN", ""),
        ]),
        catalogo("sector", "Sectores (tecnología, energía, salud…)."),
        ("accion", "Acciones habilitadas por mercado con sus propiedades estáticas.", [
            ("id", "BIGINT", "PK"), ("mercado_codigo", "VARCHAR(10)", "FK,UK"), ("ticker", "VARCHAR(12)", "UK"),
            ("nombre_empresa", "VARCHAR(120)", ""), ("sector_codigo", "VARCHAR(30)", "FK"), ("habilitada", "BOOLEAN", ""),
        ]),
        ("horario_regular", "Apertura y cierre por día de la semana (hora local del mercado).", [
            ("mercado_codigo", "VARCHAR(10)", "PK,FK"), ("dia_semana", "SMALLINT", "PK"),
            ("apertura", "TIME", ""), ("cierre", "TIME", ""),
        ]),
        catalogo("tipo_horario_especial", "FERIADO · CIERRE_ANTICIPADO · APERTURA_TARDIA."),
        ("horario_especial", "Feriados y horarios especiales por fecha.", [
            ("id", "BIGINT", "PK"), ("mercado_codigo", "VARCHAR(10)", "FK,UK"), ("fecha", "DATE", "UK"),
            ("tipo_codigo", "VARCHAR(30)", "FK"), ("apertura", "TIME", "N"), ("cierre", "TIME", "N"),
            ("descripcion", "VARCHAR(120)", ""),
        ]),
        ("restriccion", "Restricción temporal sobre un mercado completo o sobre una acción.", [
            ("id", "BIGINT", "PK"), ("mercado_codigo", "VARCHAR(10)", "FK"), ("accion_id", "BIGINT", "FK,N"),
            ("motivo", "VARCHAR(200)", ""), ("inicia_en", "TIMESTAMPTZ", ""), ("termina_en", "TIMESTAMPTZ", "N"),
            ("creada_por", "UUID", "LR"),
        ]),
        ("cambio_horario", "Historial de cambios de horario (escenario 7); origen de HorarioMercadoCambiado.", [
            ("id", "BIGINT", "PK"), ("mercado_codigo", "VARCHAR(10)", "FK"), ("dia_semana", "SMALLINT", ""),
            ("apertura_anterior", "TIME", ""), ("cierre_anterior", "TIME", ""), ("apertura_nueva", "TIME", ""),
            ("cierre_nuevo", "TIME", ""), ("vigente_desde", "DATE", ""), ("cambiado_por", "UUID", "LR"),
            ("cambiado_en", "TIMESTAMPTZ", ""),
        ]),
        outbox(),
    ],
    relaciones=[
        ("mercado", "accion", "1N", ""), ("sector", "accion", "1N", ""),
        ("mercado", "horario_regular", "1N", ""), ("mercado", "horario_especial", "1N", ""),
        ("tipo_horario_especial", "horario_especial", "1N", ""),
        ("mercado", "restriccion", "1N", ""), ("accion", "restriccion", "0N", ""),
        ("mercado", "cambio_horario", "1N", ""),
    ],
    redis=[
        ("db04", "redis-cache", [("mercado:{codigo}:estado", "HASH", "60 s", "abierto, próxima apertura, actualizado_en")]),
        ("db05", "redis-state", [("lock:scheduler-mercados", "STRING (SET NX PX)", "30 s renovable", "id de la instancia líder del scheduler")]),
    ],
    redis_refs=[("mercado", "db04", "codigo → estado")],
    notas=[
        "No consume eventos, por eso no tiene `inbox`.",
        "`creada_por` y `cambiado_por` son IDs de ms01 (referencia lógica).",
        "El estado abierto/cerrado no se guarda en PostgreSQL: se calcula con horario + feriados + zona horaria y se cachea en db04.",
    ],
    ram=dict(
        proceso="Django + APScheduler. Límite sugerido 256 MB.",
        claves=[
            ("mercado:{codigo}:estado", "5 mercados", 5, 200),
            ("lock:scheduler-mercados", "1 lock", 1, 100),
        ],
        texto="""El consumo en Redis es despreciable (menos de 2 KB). Lo importante no es el tamaño sino el comportamiento:

- `mercado:{codigo}:estado` vive en db04 (volátil): si se pierde por LRU o reinicio, ms02 lo recalcula en la siguiente lectura. El TTL de 60 s garantiza que un cambio de horario se refleje en menos de un minuto aunque falle la invalidación explícita.
- `lock:scheduler-mercados` vive en db05 (persistente) porque perderlo en silencio permitiría dos líderes y `MercadoAbierto` duplicado. La instancia líder lo renueva cada 10 s; si muere, el lock expira a los 30 s y otra réplica lo toma.

En el proceso, el catálogo de mercados y horarios (unas decenas de filas) puede tenerse en memoria con invalidación al recibir un cambio del panel de administración.""",
    ),
)

# ms03 · Datos de Mercado ---------------------------------------------------
servicio(
    id="ms03", carpeta="ms03-DatosMercado", nombre="Datos de Mercado", dominio="Mercado",
    almacenes="db03 · `mdb_mercado` (MongoDB) + db04 (redis-cache)",
    base="mdb_mercado",
    tipo="mongo",
    resumen="Series históricas OHLCV, indicadores por acción, fluctuaciones detectadas y estado del proveedor. No es relacional: se modela con colecciones de MongoDB (series de tiempo para las barras).",
    colecciones=[
        ("barras_1m", "Colección de series de tiempo (`timeseries: {timeField: \"t\", metaField: \"meta\", granularity: \"minutes\"}`), `expireAfterSeconds` = 90 días.", [
            ("t", "Date", "timeField"),
            ("meta", "Objeto", "metaField", [("ticker", "String", ""), ("mercado", "String", ""), ("proveedor", "String", "")]),
            ("o", "Decimal128", ""), ("h", "Decimal128", ""), ("l", "Decimal128", ""), ("c", "Decimal128", ""),
            ("v", "Int64", ""), ("vwap", "Decimal128", ""), ("n", "Int32", "operaciones"),
        ], ["{meta.ticker: 1, t: -1}"]),
        ("barras_1d", "Serie de tiempo diaria (`granularity: \"hours\"`), sin expiración: alimenta rangos de 1 mes a varios años.", [
            ("t", "Date", "timeField"),
            ("meta", "Objeto", "metaField", [("ticker", "String", ""), ("mercado", "String", ""), ("proveedor", "String", "")]),
            ("o", "Decimal128", ""), ("h", "Decimal128", ""), ("l", "Decimal128", ""), ("c", "Decimal128", ""),
            ("v", "Int64", ""),
        ], ["{meta.ticker: 1, t: -1}"]),
        ("instrumentos", "Una ficha por acción con los datos dinámicos que no son de ms02 (capitalización, indicadores) y los IDs del ticker en cada proveedor.", [
            ("_id", "String", "ticker"), ("mercado", "String", "↗ ms02"),
            ("proveedores", "Objeto", "", [("alpaca", "String", ""), ("alphavantage", "String", "")]),
            ("indicadores", "Objeto", "embebido", [
                ("ultimo", "Decimal128", ""), ("cierre_anterior", "Decimal128", ""), ("variacion_pct", "Decimal128", ""),
                ("volumen_dia", "Int64", ""), ("capitalizacion", "Decimal128", ""), ("acciones_circulacion", "Int64", ""),
                ("actualizado_en", "Date", ""),
            ]),
            ("historico_completo_desde", "Date", ""),
        ], ["{mercado: 1}"]),
        ("fluctuaciones", "Fluctuaciones significativas detectadas. El propio documento hace de outbox: `publicacion` se actualiza cuando el evento llega a inf02 (atomicidad de un solo documento, sin transacción multi-documento).", [
            ("_id", "UUID", "= event_id"), ("ticker", "String", ""), ("detectada_en", "Date", ""),
            ("precio_ref", "Decimal128", ""), ("precio", "Decimal128", ""), ("variacion_pct", "Decimal128", ""),
            ("ventana_s", "Int32", ""),
            ("publicacion", "Objeto", "outbox", [("estado", "String", "PENDIENTE|PUBLICADA"), ("intentos", "Int32", ""), ("publicada_en", "Date", "")]),
        ], ["{publicacion.estado: 1, detectada_en: 1}", "{ticker: 1, detectada_en: -1}"]),
        ("estado_proveedor", "Salud de la conexión y consumo de cuota de cada proveedor (GET /admin/proveedor/estado).", [
            ("_id", "String", "alpaca|alphavantage|polygon"), ("conectado", "Boolean", ""),
            ("ultima_reconexion", "Date", ""), ("ventana", "Objeto", "", [("inicio", "Date", ""), ("llamadas", "Int32", ""), ("limite", "Int32", "")]),
        ], []),
    ],
    refs_doc=[
        ("barras_1m", "instrumentos", "meta.ticker → _id"),
        ("barras_1d", "instrumentos", "meta.ticker → _id"),
        ("fluctuaciones", "instrumentos", "ticker → _id"),
    ],
    redis=[("db04", "redis-cache", [
        ("cot:{ticker}", "HASH", "sin TTL (LRU)", "último, bid, ask, spread, volumen, ts"),
        ("hist:{ticker}:{rango}:{intervalo}", "STRING (JSON)", "60 s intradía · 1 h diario", "respuesta de /historico ya serializada"),
        ("ticks.{ticker}", "canal Pub/Sub", "—", "un mensaje por tick (no ocupa memoria si nadie está suscrito)"),
    ])],
    redis_refs=[("instrumentos", "db04", "_id → {ticker}")],
    notas=[
        "Se usan `Decimal128` para precios (nunca `double`) para no arrastrar errores de punto flotante hacia ms06.",
        "Las propiedades estáticas (nombre de empresa, sector) son de ms02; `instrumentos` solo guarda lo que ms03 obtiene del proveedor.",
        "Para que `fluctuaciones` funcione como outbox basta un `updateOne` atómico; no hace falta replica set para transacciones.",
    ],
    ram=dict(
        proceso="Go. Límite sugerido 128 MB (en la práctica 30–60 MB).",
        claves=[
            ("cot:{ticker}", "500 acciones habilitadas (supuesto)", 500, 320),
            ("hist:{ticker}:{rango}:{intervalo}", "500 acciones × 3 rangos activos, ≈ 10 KB c/u", 1500, 10_000),
        ],
        texto="""**db04 (redis-cache, 256 MB, `allkeys-lru`).** ms03 es el principal consumidor de db04. `cot:*` es pequeño y constante (una clave por ticker, se sobreescribe en cada tick). `hist:*` es el que puede crecer: un rango de 1 día en velas de 5 min son 78 barras (≈ 6 KB) y un año diario son 252 barras (≈ 20 KB). Con el supuesto de 500 acciones se queda en ≈ 15 MB; si se habilitara todo el mercado de EE. UU. (≈ 10 000 tickers) el LRU expulsa primero los históricos menos consultados, que es justo lo que se quiere. Por eso `cot:*` **no** lleva TTL (debe estar siempre) y `hist:*` **sí**.

**Pub/Sub.** Los canales `ticks.{ticker}` no guardan mensajes: el costo de memoria está en los búferes de salida de cada suscriptor (ms07 y cada réplica de ms13). Se recomienda `client-output-buffer-limit pubsub 32mb 8mb 60` para que un suscriptor lento sea desconectado antes de inflar la memoria de db04.

**db03 (MongoDB).** El caché de WiredTiger se comparte con ms08; se propone fijarlo en 0,5 GB (`--wiredTigerCacheSizeGB 0.5`), porque por defecto toma la mitad de la RAM de la VPS. El conjunto de trabajo de ms03 son los últimos días de `barras_1m` y los índices `{meta.ticker, t}`: con 500 tickers × 390 min ≈ 195 000 barras por día; las colecciones de series de tiempo las comprimen por cubetas, así que unos pocos días caben en decenas de MB.

**En el proceso.** Una goroutine por conexión al proveedor y un canal con búfer acotado (p. ej. 4 096 ticks) entre recepción y publicación; si se llena se descartan ticks intermedios del mismo ticker (solo importa el último), así la memoria no crece con los picos.""",
    ),
)

# ms04 · Órdenes ------------------------------------------------------------
servicio(
    id="ms04", carpeta="ms04-Ordenes", nombre="Órdenes", dominio="Trading",
    almacenes="db01 · `bd_ordenes` (PostgreSQL), lecturas pesadas en db02",
    base="bd_ordenes",
    resumen="Ciclo de vida de la orden: máquina de 11 estados (los 10 del enunciado + Ejecutada), transiciones con actor, encolado fuera de horario, doble autorización y estado de la saga.",
    tablas=[
        catalogo("estado_orden", "PENDIENTE · FIRMADA_COMISIONISTA · ENVIADA · EN_EJECUCION · EJECUTADA · CANCELADA · RECHAZADA · EXPIRADA · EN_REVISION · FALLIDA · DETENIDA.", [("es_final", "BOOLEAN", "")]),
        ("transicion_permitida", "La máquina de estados como datos (Tabla 5 de requerimientos); un trigger o el dominio rechaza transiciones que no estén aquí.", [
            ("estado_origen", "VARCHAR(30)", "PK,FK"), ("estado_destino", "VARCHAR(30)", "PK,FK"),
        ]),
        catalogo("tipo_orden", "MARKET · LIMIT · STOP_LOSS · TAKE_PROFIT.", [("requiere_limite", "BOOLEAN", ""), ("requiere_stop", "BOOLEAN", "")]),
        catalogo("lado_orden", "COMPRA · VENTA."),
        catalogo("vigencia", "DIA · GTC (hasta cancelar) · fecha."),
        catalogo("tipo_actor", "USUARIO · COMISIONISTA · SISTEMA · BROKER · CUMPLIMIENTO."),
        ("orden", "Agregado Orden. `version` para bloqueo optimista; la clave de idempotencia evita duplicados por doble clic.", [
            ("id", "UUID", "PK"), ("usuario_id", "UUID", "LR"), ("comisionista_id", "UUID", "LR,N"),
            ("mercado_codigo", "VARCHAR(10)", "LR"), ("ticker", "VARCHAR(12)", "LR"),
            ("lado", "VARCHAR(30)", "FK"), ("tipo", "VARCHAR(30)", "FK"), ("vigencia", "VARCHAR(30)", "FK"),
            ("cantidad", "NUMERIC(18,6)", ""), ("precio_limite", "NUMERIC(18,4)", "N"), ("precio_stop", "NUMERIC(18,4)", "N"),
            ("estado", "VARCHAR(30)", "FK"), ("clave_idempotencia", "UUID", "UK"),
            ("monto_estimado", "NUMERIC(18,2)", ""), ("comision_estimada", "NUMERIC(18,2)", ""),
            ("reserva_id", "UUID", "LR,N"), ("creada_en", "TIMESTAMPTZ", ""), ("expira_en", "TIMESTAMPTZ", "N"),
            ("version", "INTEGER", ""),
        ]),
        ("transicion_estado", "Historial de cada cambio de estado: quién, cuándo y por qué (RF de trazabilidad).", [
            ("id", "BIGINT", "PK"), ("orden_id", "UUID", "FK"), ("estado_origen", "VARCHAR(30)", "FK,N"),
            ("estado_destino", "VARCHAR(30)", "FK"), ("actor_tipo", "VARCHAR(30)", "FK"), ("actor_id", "UUID", "LR,N"),
            ("motivo", "VARCHAR(200)", "N"), ("ocurrida_en", "TIMESTAMPTZ", ""),
        ]),
        ("orden_encolada", "Marca de encolado fuera de horario: la orden sigue en PENDIENTE y se libera con MercadoAbierto.", [
            ("orden_id", "UUID", "PK,FK"), ("mercado_codigo", "VARCHAR(10)", "LR"),
            ("confirmada_en", "TIMESTAMPTZ", ""), ("liberar_en", "TIMESTAMPTZ", ""), ("liberada_en", "TIMESTAMPTZ", "N"),
        ]),
        ("autorizacion", "Segunda autorización de órdenes grandes.", [
            ("orden_id", "UUID", "PK,FK"), ("solicitada_en", "TIMESTAMPTZ", ""), ("resuelta_por", "UUID", "LR,N"),
            ("resuelta_en", "TIMESTAMPTZ", "N"), ("aprobada", "BOOLEAN", "N"),
        ]),
        ("ejecucion_orden", "Ejecuciones (parciales o totales) reportadas por ms05; la cantidad ejecutada se obtiene sumando.", [
            ("id", "BIGINT", "PK"), ("orden_id", "UUID", "FK"), ("event_id", "UUID", "UK"),
            ("cantidad", "NUMERIC(18,6)", ""), ("precio", "NUMERIC(18,4)", ""), ("ejecutada_en", "TIMESTAMPTZ", ""),
        ]),
        catalogo("paso_saga", "RESERVAR · ENVIAR · LIQUIDAR · COMPENSAR · TERMINADA."),
        ("saga_orden", "Estado de la saga orquestada (reserva en ms06 → OrdenLista → ejecutar o compensar).", [
            ("orden_id", "UUID", "PK,FK"), ("paso", "VARCHAR(30)", "FK"), ("intentos", "SMALLINT", ""),
            ("ultimo_error", "TEXT", "N"), ("actualizada_en", "TIMESTAMPTZ", ""),
        ]),
        outbox(), inbox(),
    ],
    relaciones=[
        ("estado_orden", "orden", "1N", "estado"), ("tipo_orden", "orden", "1N", ""), ("lado_orden", "orden", "1N", ""),
        ("vigencia", "orden", "1N", ""),
        ("estado_orden", "transicion_permitida", "1N", "origen/destino"),
        ("orden", "transicion_estado", "1N", ""), ("estado_orden", "transicion_estado", "1N", ""),
        ("tipo_actor", "transicion_estado", "1N", ""),
        ("orden", "orden_encolada", "11", ""), ("orden", "autorizacion", "11", ""),
        ("orden", "ejecucion_orden", "1N", ""), ("orden", "saga_orden", "11", ""), ("paso_saga", "saga_orden", "1N", ""),
    ],
    notas=[
        "\"Encolada\" no es un estado: es una orden PENDIENTE con fila en `orden_encolada` (Tabla 5: \"marca encolada\").",
        "`usuario_id`, `comisionista_id`, `ticker`, `mercado_codigo` y `reserva_id` son referencias lógicas a ms01, ms02 y ms06.",
        "El historial (`GET /ordenes`, `/estados`) se lee de db02; la validación de cancelación y la saga, del primario db01.",
        "`monto_estimado` y `comision_estimada` son la foto de la previsualización que el usuario confirmó, no un dato derivado.",
    ],
)

# ms05 · Ejecución ----------------------------------------------------------
servicio(
    id="ms05", carpeta="ms05-Ejecucion", nombre="Ejecución", dominio="Trading",
    almacenes="db01 · `bd_ejecucion` (PostgreSQL)",
    base="bd_ejecucion",
    resumen="Mapeo usuario ↔ cuenta de Alpaca (Broker API) y orden interna ↔ orden externa, eventos crudos del broker, registro de llamadas y conciliación.",
    tablas=[
        catalogo("estado_cuenta_broker", "SUBMITTED · APPROVED · ACTIVE · REJECTED · DISABLED (estados de Alpaca)."),
        ("cuenta_broker", "Cuenta de Alpaca de cada usuario, creada al recibir UsuarioRegistrado.", [
            ("usuario_id", "UUID", "PK,LR"), ("alpaca_account_id", "UUID", "UK"), ("numero_cuenta", "VARCHAR(20)", "UK"),
            ("estado", "VARCHAR(30)", "FK"), ("creada_en", "TIMESTAMPTZ", ""), ("actualizada_en", "TIMESTAMPTZ", ""),
        ]),
        ("mapeo_estado", "Traducción de estados de Alpaca a los estados internos (new→ENVIADA, filled→EJECUTADA…).", [
            ("estado_externo", "VARCHAR(30)", "PK"), ("estado_interno", "VARCHAR(30)", "LR"), ("evento_publicado", "VARCHAR(80)", "N"),
        ]),
        ("orden_externa", "Orden enviada al broker. `client_order_id` = ID interno de ms04 (idempotencia ante reintentos).", [
            ("orden_id", "UUID", "PK,LR"), ("usuario_id", "UUID", "FK"), ("alpaca_order_id", "UUID", "UK,N"),
            ("estado_externo", "VARCHAR(30)", "FK"), ("enviada_en", "TIMESTAMPTZ", "N"), ("actualizada_en", "TIMESTAMPTZ", ""),
        ]),
        ("evento_broker", "Eventos del flujo trade_updates tal como llegan (fill, partial_fill, rejected, canceled).", [
            ("id", "BIGINT", "PK"), ("alpaca_event_id", "VARCHAR(40)", "UK"), ("orden_id", "UUID", "FK"),
            ("tipo", "VARCHAR(30)", ""), ("cantidad", "NUMERIC(18,6)", "N"), ("precio", "NUMERIC(18,4)", "N"),
            ("ocurrido_en", "TIMESTAMPTZ", ""), ("payload", "JSONB", ""),
        ]),
        ("llamada_broker", "Registro de cada llamada HTTP a la Broker API (reintentos, latencia, límite de peticiones).", [
            ("id", "BIGINT", "PK"), ("orden_id", "UUID", "FK,N"), ("metodo", "VARCHAR(8)", ""), ("ruta", "VARCHAR(200)", ""),
            ("estado_http", "SMALLINT", "N"), ("intento", "SMALLINT", ""), ("duracion_ms", "INTEGER", "N"),
            ("error", "TEXT", "N"), ("solicitada_en", "TIMESTAMPTZ", ""),
        ]),
        ("conciliacion", "Corrida de conciliación (periódica o manual).", [
            ("id", "BIGINT", "PK"), ("disparada_por", "VARCHAR(30)", ""), ("iniciada_en", "TIMESTAMPTZ", ""),
            ("terminada_en", "TIMESTAMPTZ", "N"), ("ordenes_revisadas", "INTEGER", ""),
        ]),
        ("diferencia_conciliacion", "Diferencias encontradas entre el estado interno y el del broker.", [
            ("id", "BIGINT", "PK"), ("conciliacion_id", "BIGINT", "FK"), ("orden_id", "UUID", "FK"),
            ("estado_interno", "VARCHAR(30)", ""), ("estado_broker", "VARCHAR(30)", ""), ("resuelta_en", "TIMESTAMPTZ", "N"),
        ]),
        outbox(), inbox(),
    ],
    relaciones=[
        ("estado_cuenta_broker", "cuenta_broker", "1N", ""), ("cuenta_broker", "orden_externa", "1N", ""),
        ("mapeo_estado", "orden_externa", "1N", ""), ("orden_externa", "evento_broker", "1N", ""),
        ("orden_externa", "llamada_broker", "0N", ""), ("conciliacion", "diferencia_conciliacion", "1N", ""),
        ("orden_externa", "diferencia_conciliacion", "1N", ""),
    ],
    notas=[
        "Las credenciales de Alpaca (OAuth2 client credentials) no se guardan en la base: vienen de Infisical (`/ms05`).",
        "`evento_broker.alpaca_event_id` único hace idempotente el consumo del flujo del broker, igual que `inbox` para RabbitMQ.",
        "`llamada_broker` crece rápido: se propone particionarla por mes y conservar 90 días.",
    ],
)

# ms06 · Portafolio y Fondos -----------------------------------------------
servicio(
    id="ms06", carpeta="ms06-PortafolioFondos", nombre="Portafolio y Fondos", dominio="Trading",
    almacenes="db01 · `bd_portafolio` (PostgreSQL), lecturas en db02, lectura de `cot:{ticker}` en db04",
    base="bd_portafolio",
    resumen="Libro contable: saldo, posiciones, reservas de la saga, movimientos inmutables, comisiones (con división comisionista) y ganancias realizadas.",
    tablas=[
        ("cuenta_saldo", "Saldo por usuario. `disponible` y `reservado` se materializan para poder bloquear la fila (`SELECT … FOR UPDATE`); el total es la suma y no se guarda.", [
            ("usuario_id", "UUID", "PK,LR"), ("moneda", "CHAR(3)", ""), ("disponible", "NUMERIC(18,2)", ""),
            ("reservado", "NUMERIC(18,2)", ""), ("version", "INTEGER", ""), ("actualizada_en", "TIMESTAMPTZ", ""),
        ]),
        ("posicion", "Acciones que tiene el usuario. El valor actual se calcula con `cot:{ticker}` de db04, no se guarda.", [
            ("usuario_id", "UUID", "PK,FK"), ("ticker", "VARCHAR(12)", "PK,LR"), ("mercado_codigo", "VARCHAR(10)", "LR"),
            ("cantidad", "NUMERIC(18,6)", ""), ("cantidad_reservada", "NUMERIC(18,6)", ""), ("costo_promedio", "NUMERIC(18,4)", ""),
            ("actualizada_en", "TIMESTAMPTZ", ""),
        ]),
        catalogo("estado_reserva", "ACTIVA · CONSUMIDA · LIBERADA."),
        catalogo("tipo_reserva", "FONDOS (compra) · ACCIONES (venta)."),
        ("reserva", "Reserva síncrona pedida por la saga de ms04; una por orden.", [
            ("id", "UUID", "PK"), ("orden_id", "UUID", "UK,LR"), ("usuario_id", "UUID", "FK"), ("tipo", "VARCHAR(30)", "FK"),
            ("monto", "NUMERIC(18,2)", "N"), ("ticker", "VARCHAR(12)", "N"), ("cantidad", "NUMERIC(18,6)", "N"),
            ("estado", "VARCHAR(30)", "FK"), ("creada_en", "TIMESTAMPTZ", ""), ("cerrada_en", "TIMESTAMPTZ", "N"),
        ]),
        catalogo("tipo_movimiento", "DEPOSITO · COMPRA · VENTA · COMISION · RESERVA · LIBERACION · RETIRO."),
        ("movimiento", "Libro inmutable (solo INSERT). Fuente para conciliar el saldo materializado.", [
            ("id", "UUID", "PK"), ("usuario_id", "UUID", "FK"), ("tipo", "VARCHAR(30)", "FK"),
            ("orden_id", "UUID", "LR,N"), ("reserva_id", "UUID", "FK,N"), ("monto", "NUMERIC(18,2)", ""),
            ("ticker", "VARCHAR(12)", "N"), ("cantidad", "NUMERIC(18,6)", "N"), ("precio", "NUMERIC(18,4)", "N"),
            ("ocurrido_en", "TIMESTAMPTZ", ""),
        ]),
        ("parametro_comision", "Porcentaje de comisión por mercado con vigencia (2 % por defecto).", [
            ("mercado_codigo", "VARCHAR(10)", "PK,LR"), ("vigente_desde", "TIMESTAMPTZ", "PK"), ("porcentaje", "NUMERIC(6,4)", ""),
        ]),
        ("parametro_division", "División de la comisión cuando hay comisionista (60/40) con vigencia.", [
            ("vigente_desde", "TIMESTAMPTZ", "PK"), ("pct_acciones_ud", "NUMERIC(5,2)", ""), ("pct_comisionista", "NUMERIC(5,2)", ""),
        ]),
        ("liquidacion_comisionista", "Liquidación periódica de comisiones a un comisionista.", [
            ("id", "UUID", "PK"), ("comisionista_id", "UUID", "LR"), ("periodo_desde", "DATE", ""),
            ("periodo_hasta", "DATE", ""), ("total", "NUMERIC(18,2)", ""), ("liquidada_en", "TIMESTAMPTZ", ""),
        ]),
        ("comision", "Desglose de la comisión cobrada en un movimiento (redondeo a 2 decimales).", [
            ("movimiento_id", "UUID", "PK,FK"), ("base", "NUMERIC(18,2)", ""), ("porcentaje", "NUMERIC(6,4)", ""),
            ("parte_acciones_ud", "NUMERIC(18,2)", ""), ("parte_comisionista", "NUMERIC(18,2)", ""),
            ("comisionista_id", "UUID", "LR,N"), ("liquidacion_id", "UUID", "FK,N"),
        ]),
        ("pyg_realizada", "Ganancia o pérdida realizada en una venta (costo promedio vs. precio de venta).", [
            ("movimiento_id", "UUID", "PK,FK"), ("costo_base", "NUMERIC(18,2)", ""), ("ingreso", "NUMERIC(18,2)", ""),
            ("resultado", "NUMERIC(18,2)", ""),
        ]),
        outbox(), inbox(),
    ],
    relaciones=[
        ("cuenta_saldo", "posicion", "1N", ""), ("cuenta_saldo", "reserva", "1N", ""), ("cuenta_saldo", "movimiento", "1N", ""),
        ("estado_reserva", "reserva", "1N", ""), ("tipo_reserva", "reserva", "1N", ""),
        ("tipo_movimiento", "movimiento", "1N", ""), ("reserva", "movimiento", "0N", ""),
        ("movimiento", "comision", "11", ""), ("liquidacion_comisionista", "comision", "0N", ""),
        ("movimiento", "pyg_realizada", "11", ""),
    ],
    notas=[
        "Única desnormalización controlada: `disponible`/`reservado` en `cuenta_saldo` (y `cantidad` en `posicion`), necesaria para el bloqueo pesimista contra doble gasto. Se verifica contra `movimiento` en la conciliación.",
        "`comision.base` y `porcentaje` congelan los parámetros vigentes en el momento; por eso no dependen de `parametro_comision`.",
        "ms06 solo **lee** `cot:{ticker}` de db04 para valorizar; no escribe en Redis, así que no tiene `ram.md` propio (ver README).",
    ],
)

# ms07 · Alertas y Watchlist ------------------------------------------------
servicio(
    id="ms07", carpeta="ms07-AlertasWatchlist", nombre="Alertas y Watchlist", dominio="Mercado",
    almacenes="db01 · `bd_alertas` (PostgreSQL, fuente de verdad) + db05 (índice en ZSET) + db04 (suscripción a ticks)",
    base="bd_alertas",
    resumen="Watchlists, reglas de alerta e historial de disparos. PostgreSQL manda; db05 guarda un índice por umbral reconstruible para evaluar cada tick con una consulta de rango.",
    tablas=[
        ("watchlist", "Lista de observación (premium).", [
            ("id", "UUID", "PK"), ("usuario_id", "UUID", "LR,UK"), ("nombre", "VARCHAR(60)", "UK"), ("creada_en", "TIMESTAMPTZ", ""),
        ]),
        ("watchlist_accion", "Acciones de una watchlist.", [
            ("watchlist_id", "UUID", "PK,FK"), ("ticker", "VARCHAR(12)", "PK,LR"), ("agregada_en", "TIMESTAMPTZ", ""),
        ]),
        catalogo("direccion_alerta", "SOBRE · BAJO."),
        catalogo("estado_regla", "ACTIVA · PAUSADA · DISPARADA · ELIMINADA."),
        ("regla_alerta", "Regla de precio. Si es recurrente, `enfriamiento_s` evita disparos en ráfaga.", [
            ("id", "UUID", "PK"), ("usuario_id", "UUID", "LR"), ("ticker", "VARCHAR(12)", "LR"),
            ("direccion", "VARCHAR(30)", "FK"), ("umbral", "NUMERIC(18,4)", ""), ("recurrente", "BOOLEAN", ""),
            ("enfriamiento_s", "INTEGER", "N"), ("estado", "VARCHAR(30)", "FK"), ("creada_en", "TIMESTAMPTZ", ""),
            ("actualizada_en", "TIMESTAMPTZ", ""),
        ]),
        ("disparo_alerta", "Historial de disparos (GET /alertas/{id}/historial).", [
            ("id", "BIGINT", "PK"), ("regla_id", "UUID", "FK"), ("precio", "NUMERIC(18,4)", ""),
            ("disparada_en", "TIMESTAMPTZ", ""), ("event_id", "UUID", "UK"),
        ]),
        ("usuario_premium", "Proyección local de SuscripcionActivada / Cancelada (ms11) para no depender solo del claim del token.", [
            ("usuario_id", "UUID", "PK,LR"), ("activo_hasta", "TIMESTAMPTZ", "N"), ("actualizado_en", "TIMESTAMPTZ", ""),
        ]),
        outbox(), inbox(),
    ],
    relaciones=[
        ("watchlist", "watchlist_accion", "1N", ""), ("direccion_alerta", "regla_alerta", "1N", ""),
        ("estado_regla", "regla_alerta", "1N", ""), ("regla_alerta", "disparo_alerta", "1N", ""),
    ],
    redis=[
        ("db05", "redis-state", [
            ("alertas:{ticker}:sobre", "ZSET", "sin TTL (reconstruible)", "score = umbral · miembro = reglaId"),
            ("alertas:{ticker}:bajo", "ZSET", "sin TTL (reconstruible)", "score = umbral · miembro = reglaId"),
            ("alertas:cd:{reglaId}", "STRING", "enfriamiento_s", "bloqueo de re-disparo de reglas recurrentes"),
        ]),
        ("db04", "redis-cache", [("ticks.{ticker}", "canal Pub/Sub", "—", "SUBSCRIBE solo a tickers con reglas activas")]),
    ],
    redis_refs=[("regla_alerta", "db05", "índice ZSET (POST /admin/alertas/reindexar)")],
    notas=[
        "Evaluación de un tick a precio p: `ZRANGEBYSCORE alertas:{t}:sobre -inf p` y `ZRANGEBYSCORE alertas:{t}:bajo p +inf`; las reglas no recurrentes se sacan del ZSET con `ZREM` al disparar.",
        "Si db05 se pierde, el índice se reconstruye desde `regla_alerta` con `estado = ACTIVA`.",
    ],
    ram=dict(
        proceso="Go. Límite sugerido 128 MB (no guarda reglas en el proceso).",
        claves=[
            ("alertas:{ticker}:sobre · bajo (entradas)", "10 000 reglas activas (supuesto holgado)", 10_000, 110),
            ("alertas:{ticker}:sobre · bajo (claves)", "500 tickers × 2 direcciones", 1000, 90),
            ("alertas:cd:{reglaId}", "≈ 10 % de reglas recurrentes en enfriamiento", 1000, 100),
        ],
        texto="""**db05 (redis-state, 128 MB, `noeviction`).** Cada entrada del ZSET es un UUID (36 B) más el score; mientras un ZSET tenga ≤ 128 entradas Redis lo guarda como *listpack* (muy compacto) y por encima pasa a skiplist (≈ 100 B por entrada). Con 10 000 reglas el índice ocupa ≈ 1–2 MB; incluso con 100 000 reglas quedaría por debajo de 15 MB. Es el consumidor más grande de db05, por eso es el que hay que vigilar: con `noeviction`, si db05 se llena, fallan también MFA y locks. Se propone una alarma al 70 % de `used_memory` y, si se alcanza, limitar reglas por usuario (p. ej. 50).

Los ZSET no llevan TTL porque son un índice; sí lo llevan las claves de enfriamiento `alertas:cd:*`.

**db04 (Pub/Sub).** ms07 se suscribe solo a los `ticks.{ticker}` que tienen reglas activas, no a `ticks.*`, para no recibir (ni bufferizar) precios que no evalúa.

**En el proceso.** No se cargan reglas en memoria: Redis hace la consulta de rango. Solo se mantiene el conjunto de tickers suscritos y un pool de trabajadores con canal acotado para publicar `AlertaDisparada` en el outbox.""",
    ),
)

# ms08 · Notificaciones -----------------------------------------------------
servicio(
    id="ms08", carpeta="ms08-Notificaciones", nombre="Notificaciones", dominio="Transparencia",
    almacenes="db03 · `mdb_notificaciones` (MongoDB)",
    base="mdb_notificaciones",
    tipo="mongo",
    resumen="Plantillas por evento y canal, copia local de preferencias (desde PreferenciasActualizadas), historial de envíos con su estado de entrega, cuotas de proveedores y eventos ya procesados.",
    colecciones=[
        ("plantillas", "Una plantilla por evento, canal, idioma y versión. Solo una versión activa por (evento, canal, idioma).", [
            ("_id", "ObjectId", ""), ("evento", "String", "OrdenEjecutada…"), ("canal", "String", "SMS|EMAIL|WHATSAPP"),
            ("idioma", "String", "es"), ("version", "Int32", ""), ("asunto", "String", "solo EMAIL"),
            ("cuerpo", "String", "Handlebars/MJML"), ("variables", "Array<String>", ""), ("activa", "Boolean", ""),
            ("actualizada", "Objeto", "", [("por", "UUID", "↗ ms01"), ("en", "Date", "")]),
        ], ["único {evento, canal, idioma, version}", "parcial único {evento, canal, idioma} si activa"]),
        ("preferencias", "Copia local por usuario; se reemplaza completa con cada PreferenciasActualizadas (la fuente es ms01).", [
            ("_id", "UUID", "usuarioId ↗ ms01"),
            ("contacto", "Objeto", "", [("correo", "String", ""), ("telefono", "String", "E.164"), ("whatsapp", "String", "")]),
            ("eventos", "Array<Objeto>", "", [("evento", "String", ""), ("canales", "Array<String>", "")]),
            ("mercados_suscritos", "Array<String>", "↗ ms02"),
            ("resumen_diario", "Objeto", "", [("activo", "Boolean", ""), ("hora", "String", "HH:mm"), ("zona", "String", "")]),
            ("version_evento", "Date", "descarta eventos viejos"),
        ], ["{mercados_suscritos: 1}", "{resumen_diario.activo: 1, resumen_diario.hora: 1}"]),
        ("notificaciones", "Historial de envíos. Un documento por (evento, usuario, canal); los intentos van embebidos porque siempre se leen juntos y son pocos.", [
            ("_id", "ObjectId", ""), ("usuario_id", "UUID", "↗ ms01"),
            ("evento", "Objeto", "", [("id", "UUID", "event_id"), ("tipo", "String", ""), ("ocurrido_en", "Date", "")]),
            ("canal", "String", ""), ("destino", "String", "enmascarado"),
            ("plantilla", "Objeto", "ref", [("id", "ObjectId", ""), ("version", "Int32", "")]),
            ("contenido", "String", "renderizado"), ("estado", "String", "PENDIENTE|ENVIADA|ENTREGADA|FALLIDA|DLQ"),
            ("proveedor", "Objeto", "", [("nombre", "String", "twilio|sendgrid"), ("mensaje_id", "String", "")]),
            ("intentos", "Array<Objeto>", "", [("n", "Int32", ""), ("en", "Date", ""), ("resultado", "String", ""), ("error", "String", "")]),
            ("creada_en", "Date", ""), ("entregada_en", "Date", ""),
        ], ["único {evento.id, usuario_id, canal} (deduplicación)", "{usuario_id: 1, creada_en: -1}", "{proveedor.mensaje_id: 1} (webhook)", "{estado: 1, creada_en: 1}"]),
        ("cuotas_proveedor", "Contador diario por proveedor para no pasar el plan gratuito.", [
            ("_id", "Objeto", "", [("proveedor", "String", ""), ("dia", "String", "AAAA-MM-DD")]),
            ("enviados", "Int32", "$inc"), ("limite", "Int32", ""),
        ], []),
        ("eventos_procesados", "Inbox: event_id ya consumido de `/soporte`. Índice TTL de 7 días.", [
            ("_id", "UUID", "event_id"), ("tipo", "String", ""), ("recibido_en", "Date", "TTL 7 d"),
        ], ["TTL {recibido_en} 604800 s"]),
    ],
    refs_doc=[
        ("notificaciones", "plantillas", "plantilla.id → _id"),
        ("notificaciones", "preferencias", "usuario_id → _id"),
        ("notificaciones", "eventos_procesados", "evento.id → _id"),
    ],
    notas=[
        "El envío del código MFA (`/interno/envios/mfa`) se registra en `notificaciones` **sin** el código: `contenido` queda como \"[código MFA]\".",
        "Se embeben los intentos (pocos, acotados por la política de reintentos) y se referencian plantillas y preferencias (cambian por su cuenta).",
        "`destino` se guarda enmascarado (+57 3** *** 1234) para minimizar datos personales en el historial.",
    ],
    ram=dict(
        proceso="Node.js (TypeScript). Límite sugerido 256 MB (`--max-old-space-size=192`).",
        claves=[],
        texto="""ms08 no usa Redis; su memoria está en el proceso y en el caché de WiredTiger de db03.

**db03 (MongoDB).** Comparte con ms03 el caché de WiredTiger propuesto de 0,5 GB. El conjunto de trabajo de ms08 es pequeño y estable:

| Colección | Tamaño estimado | ¿Debe estar en RAM? |
|---|---|---|
| `preferencias` | 10 000 usuarios × ≈ 1 KB ≈ 10 MB | Sí (se lee en cada evento) |
| `plantillas` | decenas de documentos, < 1 MB | Sí |
| `notificaciones` | crece con el tiempo (≈ 1,5 KB por envío) | Solo los índices y los últimos días |
| `eventos_procesados` | acotada por el TTL de 7 días | Sí (índice de `_id`) |

**En el proceso.** La memoria la acota RabbitMQ: con `prefetch` = 20 nunca hay más de 20 eventos en vuelo por réplica. Las plantillas compiladas se cachean en memoria (pocos KB cada una) y se invalidan al editar. El resumen diario se arma por lotes (cursor de MongoDB por usuario), no cargando todos los usuarios a la vez.""",
    ),
)

# ms09 · Auditoría y Cumplimiento ------------------------------------------
servicio(
    id="ms09", carpeta="ms09-AuditoriaCumplimiento", nombre="Auditoría y Cumplimiento", dominio="Transparencia",
    almacenes="db06 · índices `auditoria-*` (Elasticsearch) + db01 · `bd_cumplimiento` (PostgreSQL)",
    base="bd_cumplimiento",
    tipo="mixto",
    resumen="La evidencia de negocio es un documento append-only por evento en Elasticsearch, encadenado por hash. Las investigaciones, reglas de anomalía y restricciones son relacionales en `bd_cumplimiento`.",
    tablas=[
        ("regla_anomalia", "Reglas como plugins (spoofing, wash trading, volumen atípico).", [
            ("codigo", "VARCHAR(30)", "PK"), ("nombre", "VARCHAR(80)", ""), ("plugin", "VARCHAR(80)", ""),
            ("version", "VARCHAR(20)", ""), ("activa", "BOOLEAN", ""),
        ]),
        ("parametro_regla", "Parámetros de cada regla (ventana, umbral…).", [
            ("regla_codigo", "VARCHAR(30)", "PK,FK"), ("nombre", "VARCHAR(40)", "PK"), ("valor", "VARCHAR(80)", ""),
            ("tipo_dato", "VARCHAR(20)", ""),
        ]),
        catalogo("severidad", "BAJA · MEDIA · ALTA."),
        catalogo("estado_alerta", "NUEVA · EN_INVESTIGACION · DESCARTADA · CONFIRMADA."),
        ("alerta_anomalia", "Anomalía detectada; los documentos de `auditoria-*` que la sustentan van en `evidencia_alerta`.", [
            ("id", "UUID", "PK"), ("regla_codigo", "VARCHAR(30)", "FK"), ("usuario_id", "UUID", "LR"),
            ("severidad", "VARCHAR(30)", "FK"), ("estado", "VARCHAR(30)", "FK"), ("detectada_en", "TIMESTAMPTZ", ""),
        ]),
        ("evidencia_alerta", "Documentos de Elasticsearch que sustentan la alerta (1 fila por documento, 1FN).", [
            ("alerta_id", "UUID", "PK,FK"), ("evento_id", "UUID", "PK,LR"),
        ]),
        catalogo("estado_investigacion", "ABIERTA · EN_CURSO · CERRADA."),
        ("investigacion", "Caso abierto por cumplimiento.", [
            ("id", "UUID", "PK"), ("usuario_id", "UUID", "LR"), ("abierta_por", "UUID", "LR"), ("estado", "VARCHAR(30)", "FK"),
            ("abierta_en", "TIMESTAMPTZ", ""), ("cerrada_en", "TIMESTAMPTZ", "N"), ("conclusion", "TEXT", "N"),
        ]),
        ("investigacion_alerta", "Alertas agrupadas en una investigación (N:M).", [
            ("investigacion_id", "UUID", "PK,FK"), ("alerta_id", "UUID", "PK,FK"),
        ]),
        ("nota_investigacion", "Documentación del caso.", [
            ("id", "BIGINT", "PK"), ("investigacion_id", "UUID", "FK"), ("autor_id", "UUID", "LR"),
            ("texto", "TEXT", ""), ("creada_en", "TIMESTAMPTZ", ""),
        ]),
        ("restriccion_usuario", "Restricciones aplicadas y levantadas (origen de UsuarioRestringido / RestriccionLevantada).", [
            ("id", "UUID", "PK"), ("usuario_id", "UUID", "LR"), ("investigacion_id", "UUID", "FK,N"),
            ("origen", "VARCHAR(20)", "AUTOMATICA|MANUAL"), ("aplicada_por", "UUID", "LR,N"), ("aplicada_en", "TIMESTAMPTZ", ""),
            ("levantada_por", "UUID", "LR,N"), ("levantada_en", "TIMESTAMPTZ", "N"),
        ]),
        ("reporte_auditoria", "Reportes generados (POST /auditoria/reportes).", [
            ("id", "UUID", "PK"), ("solicitado_por", "UUID", "LR"), ("filtros", "JSONB", ""), ("estado", "VARCHAR(20)", ""),
            ("ruta_archivo", "VARCHAR(200)", "N"), ("solicitado_en", "TIMESTAMPTZ", ""), ("generado_en", "TIMESTAMPTZ", "N"),
        ]),
        outbox(), inbox(),
    ],
    relaciones=[
        ("regla_anomalia", "parametro_regla", "1N", ""), ("regla_anomalia", "alerta_anomalia", "1N", ""),
        ("severidad", "alerta_anomalia", "1N", ""), ("estado_alerta", "alerta_anomalia", "1N", ""),
        ("alerta_anomalia", "evidencia_alerta", "1N", ""),
        ("estado_investigacion", "investigacion", "1N", ""), ("investigacion", "investigacion_alerta", "1N", ""),
        ("alerta_anomalia", "investigacion_alerta", "1N", ""), ("investigacion", "nota_investigacion", "1N", ""),
        ("investigacion", "restriccion_usuario", "0N", ""),
    ],
    colecciones=[
        ("auditoria-AAAA.MM", "Índice mensual append-only (Elasticsearch). `_id` = event_id para que un reintento no duplique. Sin updates ni deletes (rol de escritura solo con `create`).", [
            ("event_id", "keyword", "_id"), ("tipo_evento", "keyword", ""), ("productor", "keyword", "ms#"),
            ("ocurrido_en", "date", ""), ("registrado_en", "date", ""),
            ("actor", "object", "", [("id", "keyword", ""), ("rol", "keyword", ""), ("ip", "ip", "")]),
            ("usuario_id", "keyword", "↗ ms01"), ("orden_id", "keyword", "↗ ms04"), ("comisionista_id", "keyword", ""),
            ("ticker", "keyword", ""), ("mercado", "keyword", ""), ("estado", "keyword", ""),
            ("monto", "scaled_float", ""),
            ("contexto_mercado", "object", "", [("precio", "scaled_float", ""), ("bid", "scaled_float", ""), ("ask", "scaled_float", "")]),
            ("payload", "flattened", "evento completo"),
            ("cadena", "object", "", [("secuencia", "long", ""), ("hash_anterior", "keyword", ""), ("hash", "keyword", "SHA-256")]),
        ], ["alias auditoria (lectura)", "ILM: hot → warm, sin borrado hasta definir retención legal"]),
    ],
    refs_doc=[],
    notas=[
        "Los IDs de evidencia (`evidencia_alerta.evento_id`) son `_id` de Elasticsearch: referencia lógica entre db01 y db06.",
        "La cadena de hash (`cadena.secuencia`, `hash_anterior`) la escribe un único consumidor en orden para que la secuencia no tenga huecos.",
        "La retención legal está pendiente (catálogo §9); hasta definirla, ILM no borra índices de auditoría.",
    ],
    ram=dict(
        proceso="Python (pandas para análisis por ventanas). Límite sugerido 512 MB.",
        claves=[],
        texto="""ms09 no usa Redis. Su memoria relevante está en Elasticsearch (db06) y en el análisis de comportamiento.

**db06 (Elasticsearch).** Heap de 1 GB (`ES_JAVA_OPTS=-Xms1g -Xmx1g`), compartido con ms14 (`logs-*`), en un contenedor de 2 GB: la otra mitad la usa Lucene a través del caché de páginas del sistema operativo. Para no presionar el heap:
- Índices **mensuales** con 1 shard primario y 0 réplicas (un solo nodo): pocos shards = menos memoria fija por shard.
- `payload` como `flattened` evita la explosión de campos del mapping (cada campo nuevo cuesta memoria en el heap).
- Las búsquedas de la traza de una orden van por `orden_id` (keyword) y no traen el `payload` salvo en el detalle.

**En el proceso.** El reporte de actividad (30 días frente al promedio de la plataforma) se calcula con **agregaciones de Elasticsearch** (`terms`, `date_histogram`, `avg`) y solo el resultado agregado se lleva a pandas; nunca se cargan los eventos crudos de toda la plataforma en un DataFrame. Las reglas de anomalía que necesitan ventana corta (p. ej. 5 min) mantienen en memoria solo la ventana deslizante por usuario activo, con tope de tamaño.""",
    ),
)

# ms10 · Reportes y Analítica ----------------------------------------------
servicio(
    id="ms10", carpeta="ms10-ReportesAnalitica", nombre="Reportes y Analítica", dominio="Transparencia",
    almacenes="db01 · `bd_reportes` (PostgreSQL, modelos de lectura), consultas pesadas en db02",
    base="bd_reportes",
    resumen="Lado de lectura (CQRS) alimentado por eventos. Las tablas `rm_*` están desnormalizadas a propósito: son proyecciones que se pueden borrar y reconstruir reprocesando eventos, por eso no se exige 3FN en ellas (sí en el resto de tablas).",
    tablas=[
        ("rm_transaccion", "Proyección de OrdenEjecutada + ComisionLiquidada: una fila lista para reportes de usuario y comisionista.", [
            ("orden_id", "UUID", "PK,LR"), ("usuario_id", "UUID", "LR"), ("comisionista_id", "UUID", "LR,N"),
            ("ticker", "VARCHAR(12)", ""), ("mercado", "VARCHAR(10)", ""), ("sector", "VARCHAR(30)", ""), ("lado", "VARCHAR(10)", ""),
            ("cantidad", "NUMERIC(18,6)", ""), ("precio", "NUMERIC(18,4)", ""), ("monto", "NUMERIC(18,2)", ""),
            ("comision_acciones_ud", "NUMERIC(18,2)", ""), ("comision_comisionista", "NUMERIC(18,2)", ""), ("ejecutada_en", "TIMESTAMPTZ", ""),
        ]),
        ("rm_usuario", "Proyección de UsuarioRegistrado, Suscripcion* y actividad (para el dashboard de la junta).", [
            ("usuario_id", "UUID", "PK,LR"), ("tipo_usuario", "VARCHAR(30)", ""), ("registrado_en", "TIMESTAMPTZ", ""),
            ("premium", "BOOLEAN", ""), ("ultima_operacion_en", "TIMESTAMPTZ", "N"),
        ]),
        ("rm_saldo_diario", "Foto diaria de saldo y valor del portafolio (SaldoActualizado / PortafolioActualizado).", [
            ("usuario_id", "UUID", "PK,LR"), ("fecha", "DATE", "PK"), ("saldo", "NUMERIC(18,2)", ""), ("valor_portafolio", "NUMERIC(18,2)", ""),
        ]),
        ("rm_ingreso", "Ingresos por fuente (comisión o suscripción) y mercado.", [
            ("id", "BIGINT", "PK"), ("fuente", "VARCHAR(20)", ""), ("mercado", "VARCHAR(10)", "N"), ("monto", "NUMERIC(18,2)", ""),
            ("event_id", "UUID", "UK"), ("ocurrido_en", "TIMESTAMPTZ", ""),
        ]),
        ("rm_metricas_trimestre", "Agregado precalculado para la junta (3 trimestres).", [
            ("trimestre", "CHAR(7)", "PK"), ("mercado", "VARCHAR(10)", "PK"), ("sector", "VARCHAR(30)", "PK"),
            ("volumen", "NUMERIC(20,2)", ""), ("ingresos", "NUMERIC(18,2)", ""), ("usuarios_activos", "INTEGER", ""),
        ]),
        ("suscripcion_reporte", "Quién pidió el reporte mensual automático y en qué formato.", [
            ("usuario_id", "UUID", "PK,LR"), ("formato", "VARCHAR(5)", "PDF|CSV"), ("activo", "BOOLEAN", ""),
        ]),
        ("exportacion", "Exportaciones PDF/CSV programadas o bajo demanda.", [
            ("id", "UUID", "PK"), ("solicitada_por", "UUID", "LR"), ("tipo_reporte", "VARCHAR(40)", ""), ("formato", "VARCHAR(5)", ""),
            ("parametros", "JSONB", ""), ("estado", "VARCHAR(20)", ""), ("ruta_archivo", "VARCHAR(200)", "N"),
            ("creada_en", "TIMESTAMPTZ", ""), ("terminada_en", "TIMESTAMPTZ", "N"),
        ]),
        ("proyeccion", "Punto de control de cada proyección para reconstruirla (POST /admin/reportes/reproyectar).", [
            ("nombre", "VARCHAR(40)", "PK"), ("ultimo_event_id", "UUID", "N"), ("ultimo_evento_en", "TIMESTAMPTZ", "N"),
            ("reconstruida_en", "TIMESTAMPTZ", "N"),
        ]),
        inbox(),
    ],
    relaciones=[
        ("rm_usuario", "rm_transaccion", "1N", "usuario_id"), ("rm_usuario", "rm_saldo_diario", "1N", ""),
        ("rm_usuario", "suscripcion_reporte", "11", ""),
    ],
    notas=[
        "Las relaciones dibujadas entre `rm_*` son lógicas (no se declaran FK): una proyección puede llegar antes que otra.",
        "No publica eventos, por eso no tiene `outbox`.",
        "Para reconstruir una proyección se trunca la tabla `rm_*` y se reprocesan los eventos desde `auditoria-*` (ms09) o desde una cola de reproceso.",
    ],
    ram=dict(
        proceso="Python (pandas, WeasyPrint). Límite sugerido 512 MB.",
        claves=[],
        texto="""ms10 no usa Redis. El riesgo de memoria está en el proceso, al generar reportes.

- Las agregaciones se hacen **en SQL sobre db02** (`GROUP BY` trimestre, mercado, sector) y a pandas solo llega el resultado agregado (cientos de filas), no las transacciones crudas.
- Las exportaciones CSV se escriben en *streaming* (cursor del lado del servidor, `fetchmany` de 5 000 filas), así un CSV grande no se carga entero en memoria.
- Los PDF (WeasyPrint) son lo más costoso: se generan de a uno en un trabajador en segundo plano (concurrencia 1–2) para que dos exportaciones simultáneas no dupliquen el pico.
- `rm_metricas_trimestre` existe precisamente para que el dashboard de la junta no recalcule en cada consulta.

En PostgreSQL, las consultas pesadas usan `work_mem` de db02; se propone un `work_mem` mayor solo para el usuario de ms10 en la réplica (`ALTER ROLE … SET work_mem = '32MB'`).""",
    ),
)

# ms11 · Suscripciones ------------------------------------------------------
servicio(
    id="ms11", carpeta="ms11-Suscripciones", nombre="Suscripciones", dominio="Cuenta",
    almacenes="db01 · `bd_suscripciones` (PostgreSQL)",
    base="bd_suscripciones",
    resumen="Planes, cliente de Stripe por usuario, suscripciones, sesiones de checkout, pagos y webhooks de Stripe ya procesados.",
    tablas=[
        ("plan", "MENSUAL (USD 12) · ANUAL (USD 120).", [
            ("codigo", "VARCHAR(20)", "PK"), ("nombre", "VARCHAR(60)", ""), ("precio_usd", "NUMERIC(10,2)", ""),
            ("intervalo", "VARCHAR(10)", "month|year"), ("stripe_price_id", "VARCHAR(60)", "UK"), ("activo", "BOOLEAN", ""),
        ]),
        ("cliente_stripe", "Cliente de Stripe de cada usuario.", [
            ("usuario_id", "UUID", "PK,LR"), ("stripe_customer_id", "VARCHAR(60)", "UK"), ("creado_en", "TIMESTAMPTZ", ""),
        ]),
        catalogo("estado_suscripcion", "ACTIVA · CANCELADA · VENCIDA · PAGO_FALLIDO · INCOMPLETA."),
        ("suscripcion", "Suscripción del usuario; `cancelar_al_final` = canceló la renovación pero sigue activa hasta `periodo_fin`.", [
            ("id", "UUID", "PK"), ("usuario_id", "UUID", "FK"), ("plan_codigo", "VARCHAR(20)", "FK"),
            ("stripe_subscription_id", "VARCHAR(60)", "UK"), ("estado", "VARCHAR(30)", "FK"),
            ("periodo_inicio", "TIMESTAMPTZ", ""), ("periodo_fin", "TIMESTAMPTZ", ""), ("cancelar_al_final", "BOOLEAN", ""),
            ("creada_en", "TIMESTAMPTZ", ""), ("actualizada_en", "TIMESTAMPTZ", ""),
        ]),
        ("sesion_checkout", "Sesiones de Stripe Checkout creadas (modo prueba).", [
            ("stripe_session_id", "VARCHAR(80)", "PK"), ("usuario_id", "UUID", "FK"), ("plan_codigo", "VARCHAR(20)", "FK"),
            ("estado", "VARCHAR(20)", ""), ("creada_en", "TIMESTAMPTZ", ""), ("completada_en", "TIMESTAMPTZ", "N"),
        ]),
        catalogo("estado_pago", "PAGADO · FALLIDO · REEMBOLSADO."),
        ("pago", "Facturas pagadas o fallidas (historial de pagos).", [
            ("id", "UUID", "PK"), ("suscripcion_id", "UUID", "FK"), ("stripe_invoice_id", "VARCHAR(60)", "UK"),
            ("monto", "NUMERIC(10,2)", ""), ("moneda", "CHAR(3)", ""), ("estado", "VARCHAR(30)", "FK"), ("ocurrido_en", "TIMESTAMPTZ", ""),
        ]),
        ("evento_stripe", "Webhooks de Stripe ya procesados: idempotencia (Stripe reintenta).", [
            ("stripe_event_id", "VARCHAR(60)", "PK"), ("tipo", "VARCHAR(60)", ""), ("recibido_en", "TIMESTAMPTZ", ""),
            ("procesado_en", "TIMESTAMPTZ", "N"), ("payload", "JSONB", ""),
        ]),
        outbox(),
    ],
    relaciones=[
        ("cliente_stripe", "suscripcion", "1N", ""), ("plan", "suscripcion", "1N", ""), ("estado_suscripcion", "suscripcion", "1N", ""),
        ("cliente_stripe", "sesion_checkout", "1N", ""), ("plan", "sesion_checkout", "1N", ""),
        ("suscripcion", "pago", "1N", ""), ("estado_pago", "pago", "1N", ""),
    ],
    notas=[
        "`evento_stripe` hace el papel de inbox para los webhooks (no consume de RabbitMQ).",
        "No se guarda ningún dato de tarjeta: todo el pago ocurre en Stripe Checkout.",
        "El repo Rails tiene además `cache_schema.rb`, `queue_schema.rb` y `cable_schema.rb` (Solid Cache/Queue/Cable de Rails 8); si se usan, viven en la misma `bd_suscripciones` y no forman parte del dominio.",
    ],
)

# ms12 · Asesoría -----------------------------------------------------------
servicio(
    id="ms12", carpeta="ms12-Asesoria", nombre="Asesoría (condicional)", dominio="Cuenta",
    almacenes="db01 · `bd_asesoria` (PostgreSQL)",
    base="bd_asesoria",
    resumen="Comisionistas certificados, asociación cliente–comisionista, perfil de inversión, propuestas con varias órdenes, revisión y firma. Condicional al escenario 6 (en negociación).",
    tablas=[
        ("comisionista", "Comisionista certificado (el usuario tiene rol COMISIONISTA en ms01).", [
            ("usuario_id", "UUID", "PK,LR"), ("numero_certificacion", "VARCHAR(40)", "UK"), ("entidad_certificadora", "VARCHAR(80)", ""),
            ("certificado_hasta", "DATE", ""), ("activo", "BOOLEAN", ""), ("biografia", "TEXT", "N"),
        ]),
        catalogo("tipo_acuerdo", "CONTINUO · PUNTUAL (por negociar con el cliente)."),
        catalogo("estado_asociacion", "ACTIVA · TERMINADA."),
        ("asociacion", "Relación cliente–comisionista. Índice único parcial: un cliente tiene a lo sumo una asociación ACTIVA.", [
            ("id", "UUID", "PK"), ("cliente_id", "UUID", "LR"), ("comisionista_id", "UUID", "FK"), ("tipo_acuerdo", "VARCHAR(30)", "FK"),
            ("estado", "VARCHAR(30)", "FK"), ("opera_a_nombre", "BOOLEAN", ""), ("iniciada_en", "TIMESTAMPTZ", ""),
            ("terminada_en", "TIMESTAMPTZ", "N"),
        ]),
        catalogo("tolerancia_riesgo", "CONSERVADOR · MODERADO · AGRESIVO."),
        ("perfil_inversion", "Perfil de riesgo y objetivos del cliente.", [
            ("cliente_id", "UUID", "PK,LR"), ("tolerancia", "VARCHAR(30)", "FK"), ("horizonte_meses", "SMALLINT", ""),
            ("objetivos", "TEXT", ""), ("actualizado_en", "TIMESTAMPTZ", ""),
        ]),
        catalogo("estado_propuesta", "PENDIENTE · APROBADA · RECHAZADA · VENCIDA."),
        ("propuesta", "Propuesta de estrategia del comisionista para un cliente.", [
            ("id", "UUID", "PK"), ("asociacion_id", "UUID", "FK"), ("titulo", "VARCHAR(120)", ""), ("justificacion", "TEXT", ""),
            ("estado", "VARCHAR(30)", "FK"), ("creada_en", "TIMESTAMPTZ", ""), ("respondida_en", "TIMESTAMPTZ", "N"),
        ]),
        ("propuesta_orden", "Órdenes que componen la propuesta; `orden_id` se llena cuando ms04 la crea.", [
            ("id", "UUID", "PK"), ("propuesta_id", "UUID", "FK"), ("ticker", "VARCHAR(12)", "LR"), ("lado", "VARCHAR(10)", ""),
            ("tipo_orden", "VARCHAR(20)", ""), ("cantidad", "NUMERIC(18,6)", ""), ("precio_limite", "NUMERIC(18,4)", "N"),
            ("precio_stop", "NUMERIC(18,4)", "N"), ("orden_id", "UUID", "LR,N"),
        ]),
        ("orden_por_revisar", "Órdenes del cliente (OrdenCreada de ms04) que esperan revisión del comisionista.", [
            ("orden_id", "UUID", "PK,LR"), ("asociacion_id", "UUID", "FK"), ("recibida_en", "TIMESTAMPTZ", ""),
            ("estado", "VARCHAR(20)", "PENDIENTE|FIRMADA|RECHAZADA"),
        ]),
        ("firma", "Firma del comisionista sobre una orden (origen de OrdenFirmada).", [
            ("orden_id", "UUID", "PK,LR"), ("asociacion_id", "UUID", "FK"), ("propuesta_orden_id", "UUID", "FK,N"),
            ("hash_firma", "CHAR(64)", ""), ("firmada_en", "TIMESTAMPTZ", ""),
        ]),
        outbox(), inbox(),
    ],
    relaciones=[
        ("comisionista", "asociacion", "1N", ""), ("tipo_acuerdo", "asociacion", "1N", ""), ("estado_asociacion", "asociacion", "1N", ""),
        ("tolerancia_riesgo", "perfil_inversion", "1N", ""),
        ("asociacion", "propuesta", "1N", ""), ("estado_propuesta", "propuesta", "1N", ""), ("propuesta", "propuesta_orden", "1N", ""),
        ("asociacion", "orden_por_revisar", "1N", ""), ("asociacion", "firma", "1N", ""), ("propuesta_orden", "firma", "0N", "si viene de propuesta"),
    ],
    notas=[
        "La autorización por objeto (\"cada comisionista ve solo a sus clientes\") se resuelve con `asociacion` ACTIVA.",
        "Si el escenario 6 se recorta, la base completa desaparece; ms04 y ms06 siguen soportando el estado Firmada por Comisionista y la división 60/40.",
    ],
)

# ms13 · Gateway tiempo real ------------------------------------------------
servicio(
    id="ms13", carpeta="ms13-GatewayTiempoReal", nombre="Gateway tiempo real", dominio="Plataforma",
    almacenes="Sin base propia: db04 (Pub/Sub) + db05 (lectura de `jwt:deny:*`) + estado en memoria del proceso",
    base=None,
    tipo="redis",
    resumen="No persiste nada: es un servicio de conexiones. Su \"modelo de datos\" es el estado en memoria de cada instancia (conexiones y suscripciones) y los canales de Redis que escucha.",
    colecciones=[
        ("conexion (memoria)", "Una por WebSocket abierto en esta instancia.", [
            ("id", "String", ""), ("usuario_id", "UUID", "del JWT"), ("jti", "String", "para revocación"),
            ("expira_en", "Time", "exp del JWT"), ("tickers", "Set<String>", "suscritos"),
            ("salida", "chan Mensaje", "búfer 64"), ("ultimo_latido", "Time", ""),
        ], []),
        ("indice_ticker (memoria)", "ticker → conexiones suscritas (para reenviar un tick en O(suscriptores)).", [
            ("ticker", "String", "clave"), ("conexiones", "Set<conexion.id>", ""),
        ], []),
        ("indice_usuario (memoria)", "usuario → conexiones (un usuario puede tener varias pestañas).", [
            ("usuario_id", "UUID", "clave"), ("conexiones", "Set<conexion.id>", ""),
        ], []),
    ],
    refs_doc=[
        ("indice_ticker (memoria)", "conexion (memoria)", "conexiones"),
        ("indice_usuario (memoria)", "conexion (memoria)", "conexiones"),
    ],
    redis=[
        ("db04", "redis-cache", [
            ("ticks.{ticker}", "canal Pub/Sub", "—", "SUBSCRIBE al primer cliente que mira el ticker; UNSUBSCRIBE al último"),
            ("usuario.{id}", "canal Pub/Sub", "—", "reparto entre instancias de eventos por usuario"),
        ]),
        ("db05", "redis-state", [("jwt:deny:{jti}", "STRING (lectura)", "lo fija ms01", "si existe, se cierra la conexión")]),
    ],
    redis_refs=[("indice_ticker (memoria)", "db04", "SUBSCRIBE"), ("conexion (memoria)", "db05", "EXISTS jti")],
    notas=[
        "Los eventos de RabbitMQ (`/soporte`: OrdenEstadoCambiado, SaldoActualizado, AlertaDisparada, UsuarioEstadoCambiado) se reenvían a `usuario.{id}` para que los entregue la instancia que tiene el socket.",
        "Si la instancia se reinicia, los clientes se reconectan y vuelven a suscribirse: no hay nada que recuperar.",
    ],
    ram=dict(
        proceso="Go. Límite sugerido 192 MB por instancia.",
        claves=[],
        texto="""ms13 es el servicio donde la RAM **es** el modelo de datos. Estimación por conexión con Go + `gorilla/websocket` (o `nhooyr/websocket`):

| Concepto | Por conexión |
|---|---|
| Goroutines de lectura y escritura (pila inicial 8 KB c/u) | ≈ 16 KB |
| Búferes de lectura y escritura del WebSocket (4 KB c/u) | ≈ 8 KB |
| Canal de salida (64 mensajes × ≈ 200 B, lleno en el peor caso) | ≈ 13 KB |
| Estructura `conexion` + entradas en los índices + 10 tickers suscritos | ≈ 2 KB |
| **Total peor caso** | **≈ 40 KB** |

Con 1 500 conexiones concurrentes (RNF-01): 1 500 × 40 KB ≈ **60 MB**, más ≈ 20 MB de base del proceso. Por eso el límite de 192 MB deja holgura para picos y para una segunda instancia en la misma VPS.

Reglas para que la memoria no crezca sin control:
- **Canal de salida acotado**: si un navegador lento llena sus 64 mensajes, se descartan ticks viejos del mismo ticker (solo vale el último precio) y, si son eventos de usuario, se cierra la conexión para que el cliente se reconecte y consulte por REST.
- **Suscripción por demanda**: la instancia se suscribe en db04 solo a los `ticks.{ticker}` que algún cliente suyo está mirando (no `PSUBSCRIBE ticks.*`), y a `usuario.{id}` solo de los usuarios conectados.
- **Latidos**: conexiones sin latido en 60 s se cierran y liberan su memoria.
- Límite de tickers por conexión (p. ej. 50) y de conexiones por usuario (p. ej. 5).

**db04 / db05.** ms13 no escribe claves. En db04 su costo es el búfer de salida Pub/Sub de cada instancia (acotado por `client-output-buffer-limit pubsub`). En db05 solo hace `EXISTS jwt:deny:{jti}` al abrir y periódicamente.""",
    ),
)

# ms14 · Procesador de logs -------------------------------------------------
servicio(
    id="ms14", carpeta="ms14-ProcesadorLogs", nombre="Procesador de logs", dominio="Transparencia",
    almacenes="Lee db15 (archivos) y db07 (Loki); escribe db06 · índices `logs-*` (Elasticsearch)",
    base=None,
    tipo="es",
    resumen="No tiene base propia. Su salida es un documento normalizado por línea de log en `logs-*`. Para el estado de la tubería (última ejecución, filtros) se propone un índice pequeño `tuberia-ejecuciones` en el mismo db06, en vez de crear un almacenamiento nuevo.",
    colecciones=[
        ("logs-AAAA.MM.DD", "Índice diario (Elasticsearch). `_id` determinista = SHA-1(servicio + archivo + n.º de línea) para que reprocesar un día no duplique.", [
            ("_id", "keyword", "determinista"), ("@timestamp", "date", ""), ("servicio", "keyword", "ms#"),
            ("nivel", "keyword", "INFO|WARN|ERROR"), ("trace_id", "keyword", ""), ("usuario_id", "keyword", "↗ ms01"),
            ("evento", "keyword", ""), ("mensaje", "text", ""),
            ("http", "object", "", [("metodo", "keyword", ""), ("ruta", "keyword", ""), ("estado", "short", ""), ("duracion_ms", "integer", "")]),
            ("contexto", "object", "enriquecer", [("rol", "keyword", ""), ("mercado", "keyword", ""), ("sector", "keyword", "")]),
            ("clasificacion", "keyword", "error|acceso|rendimiento"),
            ("origen", "object", "", [("archivo", "keyword", ""), ("linea", "long", "")]),
        ], ["ILM: borrar a los N días (definir con retención)", "alias logs (lectura)"]),
        ("tuberia-ejecuciones", "Propuesta: una entrada por ejecución diaria o reproceso (GET /admin/tuberia/estado).", [
            ("_id", "keyword", "fecha + inicio"), ("fecha_procesada", "date", ""), ("iniciada_en", "date", ""),
            ("terminada_en", "date", ""), ("fuente", "keyword", "loki|archivos"),
            ("lineas", "object", "", [("leidas", "long", ""), ("indexadas", "long", ""), ("descartadas", "long", "")]),
            ("errores", "nested", "", [("filtro", "keyword", ""), ("mensaje", "text", "")]),
            ("filtros", "keyword", "orden aplicado"), ("alarmas_publicadas", "integer", ""),
        ], []),
    ],
    refs_doc=[("tuberia-ejecuciones", "logs-AAAA.MM.DD", "fecha_procesada → índice del día")],
    notas=[
        "`tuberia-ejecuciones` es una propuesta (no está en el catálogo): evita crear un db# nuevo solo para unas pocas filas de estado.",
        "La configuración de filtros (`GET · PUT /admin/tuberia/filtros`) puede vivir en el mismo índice como documento `_id = config` o en un archivo de `/srv/acciones-ud/config` (decidir).",
        "`AlarmaTecnica` se publica sin outbox relacional: la ejecución es idempotente por `_id` determinista, así que reprocesar el día vuelve a detectarla.",
    ],
    ram=dict(
        proceso="Perl. Límite sugerido 128 MB.",
        claves=[],
        texto="""ms14 es una tubería por lotes; su memoria se mantiene constante si se respetan dos reglas:

- **Lectura en streaming.** Cada archivo de db15 (o cada página de Loki con `limit` + `start`) se recorre línea a línea (`while (<$fh>)`), nunca se carga el día completo en memoria.
- **Bulk acotado.** Los documentos normalizados se acumulan en lotes de 2 000 líneas (≈ 2–4 MB) y se envían a `_bulk` de Elasticsearch; al confirmar, el lote se libera.

La detección de patrones técnicos (accesos no autorizados repetidos, ráfagas de errores) usa contadores por ventana de 1–5 min en un hash de Perl con expiración manual; se limpia al cerrar cada ventana, así que crece con el número de IPs/usuarios distintos por ventana (pocos miles de entradas, < 5 MB).

**db06 (Elasticsearch).** Comparte el heap de 1 GB con ms09. Los índices `logs-*` son diarios y numerosos: se recomienda 1 shard por índice y una política ILM que los borre a los N días (pendiente con la retención), porque cada shard abierto consume memoria fija del heap.""",
    ),
)
