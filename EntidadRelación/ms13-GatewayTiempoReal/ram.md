# ms13 · Gateway tiempo real — consumo de RAM

**Proceso:** Go. Límite sugerido 192 MB por instancia.

> Estimaciones de orden de magnitud para dimensionar la VPS; se validan con `INFO memory` / `MEMORY USAGE` de Redis y `docker stats` cuando el servicio esté desplegado.

ms13 es el servicio donde la RAM **es** el modelo de datos. Estimación por conexión con Go + `gorilla/websocket` (o `nhooyr/websocket`):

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

**db04 / db05.** ms13 no escribe claves. En db04 su costo es el búfer de salida Pub/Sub de cada instancia (acotado por `client-output-buffer-limit pubsub`). En db05 solo hace `EXISTS jwt:deny:{jti}` al abrir y periódicamente.
