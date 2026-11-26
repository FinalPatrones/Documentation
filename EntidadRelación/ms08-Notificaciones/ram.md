# ms08 · Notificaciones — consumo de RAM

**Proceso:** Node.js (TypeScript). Límite sugerido 256 MB (`--max-old-space-size=192`).

> Estimaciones de orden de magnitud para dimensionar la VPS; se validan con `INFO memory` / `MEMORY USAGE` de Redis y `docker stats` cuando el servicio esté desplegado.

ms08 no usa Redis; su memoria está en el proceso y en el caché de WiredTiger de db03.

**db03 (MongoDB).** Comparte con ms03 el caché de WiredTiger propuesto de 0,5 GB. El conjunto de trabajo de ms08 es pequeño y estable:

| Colección | Tamaño estimado | ¿Debe estar en RAM? |
|---|---|---|
| `preferencias` | 10 000 usuarios × ≈ 1 KB ≈ 10 MB | Sí (se lee en cada evento) |
| `plantillas` | decenas de documentos, < 1 MB | Sí |
| `notificaciones` | crece con el tiempo (≈ 1,5 KB por envío) | Solo los índices y los últimos días |
| `eventos_procesados` | acotada por el TTL de 7 días | Sí (índice de `_id`) |

**En el proceso.** La memoria la acota RabbitMQ: con `prefetch` = 20 nunca hay más de 20 eventos en vuelo por réplica. Las plantillas compiladas se cachean en memoria (pocos KB cada una) y se invalidan al editar. El resumen diario se arma por lotes (cursor de MongoDB por usuario), no cargando todos los usuarios a la vez.
