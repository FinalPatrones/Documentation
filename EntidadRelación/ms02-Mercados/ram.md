# ms02 · Mercados — consumo de RAM

**Proceso:** Django + APScheduler. Límite sugerido 256 MB.

> Estimaciones de orden de magnitud para dimensionar la VPS; se validan con `INFO memory` / `MEMORY USAGE` de Redis y `docker stats` cuando el servicio esté desplegado.

| Clave | Supuesto | Claves / entradas | Bytes c/u (aprox., con overhead) | Total |
|---|---|---|---|---|
| `mercado:{codigo}:estado` | 5 mercados | 5 | 200 | 1000 B |
| `lock:scheduler-mercados` | 1 lock | 1 | 100 | 100 B |
| **Total** | | | | **1 KB** |

El consumo en Redis es despreciable (menos de 2 KB). Lo importante no es el tamaño sino el comportamiento:

- `mercado:{codigo}:estado` vive en db04 (volátil): si se pierde por LRU o reinicio, ms02 lo recalcula en la siguiente lectura. El TTL de 60 s garantiza que un cambio de horario se refleje en menos de un minuto aunque falle la invalidación explícita.
- `lock:scheduler-mercados` vive en db05 (persistente) porque perderlo en silencio permitiría dos líderes y `MercadoAbierto` duplicado. La instancia líder lo renueva cada 10 s; si muere, el lock expira a los 30 s y otra réplica lo toma.

En el proceso, el catálogo de mercados y horarios (unas decenas de filas) puede tenerse en memoria con invalidación al recibir un cambio del panel de administración.
