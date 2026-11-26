# ms07 · Alertas y Watchlist — consumo de RAM

**Proceso:** Go. Límite sugerido 128 MB (no guarda reglas en el proceso).

> Estimaciones de orden de magnitud para dimensionar la VPS; se validan con `INFO memory` / `MEMORY USAGE` de Redis y `docker stats` cuando el servicio esté desplegado.

| Clave | Supuesto | Claves / entradas | Bytes c/u (aprox., con overhead) | Total |
|---|---|---|---|---|
| `alertas:{ticker}:sobre · bajo (entradas)` | 10 000 reglas activas (supuesto holgado) | 10.000 | 110 | 1,0 MB |
| `alertas:{ticker}:sobre · bajo (claves)` | 500 tickers × 2 direcciones | 1.000 | 90 | 88 KB |
| `alertas:cd:{reglaId}` | ≈ 10 % de reglas recurrentes en enfriamiento | 1.000 | 100 | 98 KB |
| **Total** | | | | **1,2 MB** |

**db05 (redis-state, 128 MB, `noeviction`).** Cada entrada del ZSET es un UUID (36 B) más el score; mientras un ZSET tenga ≤ 128 entradas Redis lo guarda como *listpack* (muy compacto) y por encima pasa a skiplist (≈ 100 B por entrada). Con 10 000 reglas el índice ocupa ≈ 1–2 MB; incluso con 100 000 reglas quedaría por debajo de 15 MB. Es el consumidor más grande de db05, por eso es el que hay que vigilar: con `noeviction`, si db05 se llena, fallan también MFA y locks. Se propone una alarma al 70 % de `used_memory` y, si se alcanza, limitar reglas por usuario (p. ej. 50).

Los ZSET no llevan TTL porque son un índice; sí lo llevan las claves de enfriamiento `alertas:cd:*`.

**db04 (Pub/Sub).** ms07 se suscribe solo a los `ticks.{ticker}` que tienen reglas activas, no a `ticks.*`, para no recibir (ni bufferizar) precios que no evalúa.

**En el proceso.** No se cargan reglas en memoria: Redis hace la consulta de rango. Solo se mantiene el conjunto de tickers suscritos y un pool de trabajadores con canal acotado para publicar `AlertaDisparada` en el outbox.
