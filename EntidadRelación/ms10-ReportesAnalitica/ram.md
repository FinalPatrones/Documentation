# ms10 · Reportes y Analítica — consumo de RAM

**Proceso:** Python (pandas, WeasyPrint). Límite sugerido 512 MB.

> Estimaciones de orden de magnitud para dimensionar la VPS; se validan con `INFO memory` / `MEMORY USAGE` de Redis y `docker stats` cuando el servicio esté desplegado.

ms10 no usa Redis. El riesgo de memoria está en el proceso, al generar reportes.

- Las agregaciones se hacen **en SQL sobre db02** (`GROUP BY` trimestre, mercado, sector) y a pandas solo llega el resultado agregado (cientos de filas), no las transacciones crudas.
- Las exportaciones CSV se escriben en *streaming* (cursor del lado del servidor, `fetchmany` de 5 000 filas), así un CSV grande no se carga entero en memoria.
- Los PDF (WeasyPrint) son lo más costoso: se generan de a uno en un trabajador en segundo plano (concurrencia 1–2) para que dos exportaciones simultáneas no dupliquen el pico.
- `rm_metricas_trimestre` existe precisamente para que el dashboard de la junta no recalcule en cada consulta.

En PostgreSQL, las consultas pesadas usan `work_mem` de db02; se propone un `work_mem` mayor solo para el usuario de ms10 en la réplica (`ALTER ROLE … SET work_mem = '32MB'`).
