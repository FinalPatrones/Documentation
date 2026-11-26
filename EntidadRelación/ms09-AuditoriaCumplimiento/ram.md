# ms09 · Auditoría y Cumplimiento — consumo de RAM

**Proceso:** Python (pandas para análisis por ventanas). Límite sugerido 512 MB.

> Estimaciones de orden de magnitud para dimensionar la VPS; se validan con `INFO memory` / `MEMORY USAGE` de Redis y `docker stats` cuando el servicio esté desplegado.

ms09 no usa Redis. Su memoria relevante está en Elasticsearch (db06) y en el análisis de comportamiento.

**db06 (Elasticsearch).** Heap de 1 GB (`ES_JAVA_OPTS=-Xms1g -Xmx1g`), compartido con ms14 (`logs-*`), en un contenedor de 2 GB: la otra mitad la usa Lucene a través del caché de páginas del sistema operativo. Para no presionar el heap:
- Índices **mensuales** con 1 shard primario y 0 réplicas (un solo nodo): pocos shards = menos memoria fija por shard.
- `payload` como `flattened` evita la explosión de campos del mapping (cada campo nuevo cuesta memoria en el heap).
- Las búsquedas de la traza de una orden van por `orden_id` (keyword) y no traen el `payload` salvo en el detalle.

**En el proceso.** El reporte de actividad (30 días frente al promedio de la plataforma) se calcula con **agregaciones de Elasticsearch** (`terms`, `date_histogram`, `avg`) y solo el resultado agregado se lleva a pandas; nunca se cargan los eventos crudos de toda la plataforma en un DataFrame. Las reglas de anomalía que necesitan ventana corta (p. ej. 5 min) mantienen en memoria solo la ventana deslizante por usuario activo, con tope de tamaño.
