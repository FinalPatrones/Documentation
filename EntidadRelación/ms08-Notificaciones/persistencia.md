# ms08 · Notificaciones — persistencia

**Dominio:** Transparencia · **Almacenamiento:** db03 · `mdb_notificaciones` (MongoDB)

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. Plantillas por evento y canal, copia local de preferencias (desde PreferenciasActualizadas), historial de envíos con su estado de entrega, cuotas de proveedores y eventos ya procesados.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Diagrama de modelado de datos (MongoDB).** Cada caja verde es una colección; las filas sombreadas son subdocumentos **embebidos** (└). Las flechas discontinuas son **referencias** (se guarda el `_id` del otro documento, no hay join). Las punteadas rojas van a claves de Redis.

## Colecciones de `mdb_notificaciones` (db03)

### `plantillas`

Una plantilla por evento, canal, idioma y versión. Solo una versión activa por (evento, canal, idioma).

```js
{
  _id: <ObjectId>,
  evento: <String>,  // OrdenEjecutada…
  canal: <String>,  // SMS|EMAIL|WHATSAPP
  idioma: <String>,  // es
  version: <Int32>,
  asunto: <String>,  // solo EMAIL
  cuerpo: <String>,  // Handlebars/MJML
  variables: <Array<String>>,
  activa: <Boolean>,
  actualizada: {
    por: <UUID>,  // ↗ ms01
    en: <Date>
  }
}
```

Índices: `único {evento, canal, idioma, version}` · `parcial único {evento, canal, idioma} si activa`

### `preferencias`

Copia local por usuario; se reemplaza completa con cada PreferenciasActualizadas (la fuente es ms01).

```js
{
  _id: <UUID>,  // usuarioId ↗ ms01
  contacto: {
    correo: <String>,
    telefono: <String>,  // E.164
    whatsapp: <String>
  },
  eventos: [ {
    evento: <String>,
    canales: <Array<String>>
  } ],
  mercados_suscritos: <Array<String>>,  // ↗ ms02
  resumen_diario: {
    activo: <Boolean>,
    hora: <String>,  // HH:mm
    zona: <String>
  },
  version_evento: <Date>  // descarta eventos viejos
}
```

Índices: `{mercados_suscritos: 1}` · `{resumen_diario.activo: 1, resumen_diario.hora: 1}`

### `notificaciones`

Historial de envíos. Un documento por (evento, usuario, canal); los intentos van embebidos porque siempre se leen juntos y son pocos.

```js
{
  _id: <ObjectId>,
  usuario_id: <UUID>,  // ↗ ms01
  evento: {
    id: <UUID>,  // event_id
    tipo: <String>,
    ocurrido_en: <Date>
  },
  canal: <String>,
  destino: <String>,  // enmascarado
  plantilla: {  // ref
    id: <ObjectId>,
    version: <Int32>
  },
  contenido: <String>,  // renderizado
  estado: <String>,  // PENDIENTE|ENVIADA|ENTREGADA|FALLIDA|DLQ
  proveedor: {
    nombre: <String>,  // twilio|sendgrid
    mensaje_id: <String>
  },
  intentos: [ {
    n: <Int32>,
    en: <Date>,
    resultado: <String>,
    error: <String>
  } ],
  creada_en: <Date>,
  entregada_en: <Date>
}
```

Índices: `único {evento.id, usuario_id, canal} (deduplicación)` · `{usuario_id: 1, creada_en: -1}` · `{proveedor.mensaje_id: 1} (webhook)` · `{estado: 1, creada_en: 1}`

### `cuotas_proveedor`

Contador diario por proveedor para no pasar el plan gratuito.

```js
{
  _id: {
    proveedor: <String>,
    dia: <String>  // AAAA-MM-DD
  },
  enviados: <Int32>,  // $inc
  limite: <Int32>
}
```

### `eventos_procesados`

Inbox: event_id ya consumido de `/soporte`. Índice TTL de 7 días.

```js
{
  _id: <UUID>,  // event_id
  tipo: <String>,
  recibido_en: <Date>  // TTL 7 d
}
```

Índices: `TTL {recibido_en} 604800 s`

## Notas de diseño

- El envío del código MFA (`/interno/envios/mfa`) se registra en `notificaciones` **sin** el código: `contenido` queda como "[código MFA]".
- Se embeben los intentos (pocos, acotados por la política de reintentos) y se referencian plantillas y preferencias (cambian por su cuenta).
- `destino` se guarda enmascarado (+57 3** *** 1234) para minimizar datos personales en el historial.

Consumo de RAM: ver [ram.md](ram.md).
