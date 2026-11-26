# ms03 · Datos de Mercado — persistencia

**Dominio:** Mercado · **Almacenamiento:** db03 · `mdb_mercado` (MongoDB) + db04 (redis-cache)

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Series históricas OHLCV, indicadores por acción, fluctuaciones detectadas y estado del proveedor. No es relacional: se modela con colecciones de MongoDB (series de tiempo para las barras).

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Diagrama de modelado de datos (MongoDB).** Cada caja verde es una colección; las filas sombreadas son subdocumentos **embebidos** (└). Las flechas discontinuas son **referencias** (se guarda el `_id` del otro documento, no hay join). Las punteadas rojas van a claves de Redis.

## Colecciones de `mdb_mercado` (db03)

### `barras_1m`

Colección de series de tiempo (`timeseries: {timeField: "t", metaField: "meta", granularity: "minutes"}`), `expireAfterSeconds` = 90 días.

```js
{
  t: <Date>,  // timeField
  meta: {  // metaField
    ticker: <String>,
    mercado: <String>,
    proveedor: <String>
  },
  o: <Decimal128>,
  h: <Decimal128>,
  l: <Decimal128>,
  c: <Decimal128>,
  v: <Int64>,
  vwap: <Decimal128>,
  n: <Int32>  // operaciones
}
```

Índices: `{meta.ticker: 1, t: -1}`

### `barras_1d`

Serie de tiempo diaria (`granularity: "hours"`), sin expiración: alimenta rangos de 1 mes a varios años.

```js
{
  t: <Date>,  // timeField
  meta: {  // metaField
    ticker: <String>,
    mercado: <String>,
    proveedor: <String>
  },
  o: <Decimal128>,
  h: <Decimal128>,
  l: <Decimal128>,
  c: <Decimal128>,
  v: <Int64>
}
```

Índices: `{meta.ticker: 1, t: -1}`

### `instrumentos`

Una ficha por acción con los datos dinámicos que no son de ms02 (capitalización, indicadores) y los IDs del ticker en cada proveedor.

```js
{
  _id: <String>,  // ticker
  mercado: <String>,  // ↗ ms02
  proveedores: {
    alpaca: <String>,
    alphavantage: <String>
  },
  indicadores: {  // embebido
    ultimo: <Decimal128>,
    cierre_anterior: <Decimal128>,
    variacion_pct: <Decimal128>,
    volumen_dia: <Int64>,
    capitalizacion: <Decimal128>,
    acciones_circulacion: <Int64>,
    actualizado_en: <Date>
  },
  historico_completo_desde: <Date>
}
```

Índices: `{mercado: 1}`

### `fluctuaciones`

Fluctuaciones significativas detectadas. El propio documento hace de outbox: `publicacion` se actualiza cuando el evento llega a inf02 (atomicidad de un solo documento, sin transacción multi-documento).

```js
{
  _id: <UUID>,  // = event_id
  ticker: <String>,
  detectada_en: <Date>,
  precio_ref: <Decimal128>,
  precio: <Decimal128>,
  variacion_pct: <Decimal128>,
  ventana_s: <Int32>,
  publicacion: {  // outbox
    estado: <String>,  // PENDIENTE|PUBLICADA
    intentos: <Int32>,
    publicada_en: <Date>
  }
}
```

Índices: `{publicacion.estado: 1, detectada_en: 1}` · `{ticker: 1, detectada_en: -1}`

### `estado_proveedor`

Salud de la conexión y consumo de cuota de cada proveedor (GET /admin/proveedor/estado).

```js
{
  _id: <String>,  // alpaca|alphavantage|polygon
  conectado: <Boolean>,
  ultima_reconexion: <Date>,
  ventana: {
    inicio: <Date>,
    llamadas: <Int32>,
    limite: <Int32>
  }
}
```

## Claves en Redis

| Almacén | Clave | Tipo | TTL | Contenido |
|---|---|---|---|---|
| db04 redis-cache | `cot:{ticker}` | HASH | sin TTL (LRU) | último, bid, ask, spread, volumen, ts |
| db04 redis-cache | `hist:{ticker}:{rango}:{intervalo}` | STRING (JSON) | 60 s intradía · 1 h diario | respuesta de /historico ya serializada |
| db04 redis-cache | `ticks.{ticker}` | canal Pub/Sub | — | un mensaje por tick (no ocupa memoria si nadie está suscrito) |

## Notas de diseño

- Se usan `Decimal128` para precios (nunca `double`) para no arrastrar errores de punto flotante hacia ms06.
- Las propiedades estáticas (nombre de empresa, sector) son de ms02; `instrumentos` solo guarda lo que ms03 obtiene del proveedor.
- Para que `fluctuaciones` funcione como outbox basta un `updateOne` atómico; no hace falta replica set para transacciones.

Consumo de RAM: ver [ram.md](ram.md).
