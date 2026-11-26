# ms03 · Datos de Mercado — consumo de RAM

**Proceso:** Go. Límite sugerido 128 MB (en la práctica 30–60 MB).

> Estimaciones de orden de magnitud para dimensionar la VPS; se validan con `INFO memory` / `MEMORY USAGE` de Redis y `docker stats` cuando el servicio esté desplegado.

| Clave | Supuesto | Claves / entradas | Bytes c/u (aprox., con overhead) | Total |
|---|---|---|---|---|
| `cot:{ticker}` | 500 acciones habilitadas (supuesto) | 500 | 320 | 156 KB |
| `hist:{ticker}:{rango}:{intervalo}` | 500 acciones × 3 rangos activos, ≈ 10 KB c/u | 1.500 | 10.000 | 14,3 MB |
| **Total** | | | | **14,5 MB** |

**db04 (redis-cache, 256 MB, `allkeys-lru`).** ms03 es el principal consumidor de db04. `cot:*` es pequeño y constante (una clave por ticker, se sobreescribe en cada tick). `hist:*` es el que puede crecer: un rango de 1 día en velas de 5 min son 78 barras (≈ 6 KB) y un año diario son 252 barras (≈ 20 KB). Con el supuesto de 500 acciones se queda en ≈ 15 MB; si se habilitara todo el mercado de EE. UU. (≈ 10 000 tickers) el LRU expulsa primero los históricos menos consultados, que es justo lo que se quiere. Por eso `cot:*` **no** lleva TTL (debe estar siempre) y `hist:*` **sí**.

**Pub/Sub.** Los canales `ticks.{ticker}` no guardan mensajes: el costo de memoria está en los búferes de salida de cada suscriptor (ms07 y cada réplica de ms13). Se recomienda `client-output-buffer-limit pubsub 32mb 8mb 60` para que un suscriptor lento sea desconectado antes de inflar la memoria de db04.

**db03 (MongoDB).** El caché de WiredTiger se comparte con ms08; se propone fijarlo en 0,5 GB (`--wiredTigerCacheSizeGB 0.5`), porque por defecto toma la mitad de la RAM de la VPS. El conjunto de trabajo de ms03 son los últimos días de `barras_1m` y los índices `{meta.ticker, t}`: con 500 tickers × 390 min ≈ 195 000 barras por día; las colecciones de series de tiempo las comprimen por cubetas, así que unos pocos días caben en decenas de MB.

**En el proceso.** Una goroutine por conexión al proveedor y un canal con búfer acotado (p. ej. 4 096 ticks) entre recepción y publicación; si se llena se descartan ticks intermedios del mismo ticker (solo importa el último), así la memoria no crece con los picos.
