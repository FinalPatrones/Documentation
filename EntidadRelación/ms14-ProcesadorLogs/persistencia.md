# ms14 · Procesador de logs — persistencia

**Dominio:** Transparencia · **Almacenamiento:** Lee db15 (archivos) y db07 (Loki); escribe db06 · índices `logs-*` (Elasticsearch)

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. No tiene base propia. Su salida es un documento normalizado por línea de log en `logs-*`. Para el estado de la tubería (última ejecución, filtros) se propone un índice pequeño `tuberia-ejecuciones` en el mismo db06, en vez de crear un almacenamiento nuevo.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Modelo de documentos (Elasticsearch).** Cada caja verde azulado es un índice (o patrón de índices) con su mapping; filas sombreadas = objetos anidados. Mismo criterio que el diagrama de modelado de MongoDB.

## Índices en db06 (Elasticsearch)

### `logs-AAAA.MM.DD`

Índice diario (Elasticsearch). `_id` determinista = SHA-1(servicio + archivo + n.º de línea) para que reprocesar un día no duplique.

```js
{
  _id: <keyword>,  // determinista
  @timestamp: <date>,
  servicio: <keyword>,  // ms#
  nivel: <keyword>,  // INFO|WARN|ERROR
  trace_id: <keyword>,
  usuario_id: <keyword>,  // ↗ ms01
  evento: <keyword>,
  mensaje: <text>,
  http: {
    metodo: <keyword>,
    ruta: <keyword>,
    estado: <short>,
    duracion_ms: <integer>
  },
  contexto: {  // enriquecer
    rol: <keyword>,
    mercado: <keyword>,
    sector: <keyword>
  },
  clasificacion: <keyword>,  // error|acceso|rendimiento
  origen: {
    archivo: <keyword>,
    linea: <long>
  }
}
```

Índices: `ILM: borrar a los N días (definir con retención)` · `alias logs (lectura)`

### `tuberia-ejecuciones`

Propuesta: una entrada por ejecución diaria o reproceso (GET /admin/tuberia/estado).

```js
{
  _id: <keyword>,  // fecha + inicio
  fecha_procesada: <date>,
  iniciada_en: <date>,
  terminada_en: <date>,
  fuente: <keyword>,  // loki|archivos
  lineas: {
    leidas: <long>,
    indexadas: <long>,
    descartadas: <long>
  },
  errores: {
    filtro: <keyword>,
    mensaje: <text>
  },
  filtros: <keyword>,  // orden aplicado
  alarmas_publicadas: <integer>
}
```

## Notas de diseño

- `tuberia-ejecuciones` es una propuesta (no está en el catálogo): evita crear un db# nuevo solo para unas pocas filas de estado.
- La configuración de filtros (`GET · PUT /admin/tuberia/filtros`) puede vivir en el mismo índice como documento `_id = config` o en un archivo de `/srv/acciones-ud/config` (decidir).
- `AlarmaTecnica` se publica sin outbox relacional: la ejecución es idempotente por `_id` determinista, así que reprocesar el día vuelve a detectarla.

Consumo de RAM: ver [ram.md](ram.md).
