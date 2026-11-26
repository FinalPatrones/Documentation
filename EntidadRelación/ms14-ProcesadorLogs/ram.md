# ms14 · Procesador de logs — consumo de RAM

**Proceso:** Perl. Límite sugerido 128 MB.

> Estimaciones de orden de magnitud para dimensionar la VPS; se validan con `INFO memory` / `MEMORY USAGE` de Redis y `docker stats` cuando el servicio esté desplegado.

ms14 es una tubería por lotes; su memoria se mantiene constante si se respetan dos reglas:

- **Lectura en streaming.** Cada archivo de db15 (o cada página de Loki con `limit` + `start`) se recorre línea a línea (`while (<$fh>)`), nunca se carga el día completo en memoria.
- **Bulk acotado.** Los documentos normalizados se acumulan en lotes de 2 000 líneas (≈ 2–4 MB) y se envían a `_bulk` de Elasticsearch; al confirmar, el lote se libera.

La detección de patrones técnicos (accesos no autorizados repetidos, ráfagas de errores) usa contadores por ventana de 1–5 min en un hash de Perl con expiración manual; se limpia al cerrar cada ventana, así que crece con el número de IPs/usuarios distintos por ventana (pocos miles de entradas, < 5 MB).

**db06 (Elasticsearch).** Comparte el heap de 1 GB con ms09. Los índices `logs-*` son diarios y numerosos: se recomienda 1 shard por índice y una política ILM que los borre a los N días (pendiente con la retención), porque cada shard abierto consume memoria fija del heap.
