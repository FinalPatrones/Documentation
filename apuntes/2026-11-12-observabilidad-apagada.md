# 2026-11-12 · Observabilidad apagada en la VPS (inf03, db07, db18, inf06)

## Contexto

El 12 nov la VPS (`51.161.102.40`: 2 vCPU, 3,7 GiB de RAM, 2 GiB de swap) estaba a punto de colgarse:

- carga promedio ≈5;
- swap llena;
- 84 % de la CPU en el kernel;
- ≈1,8 GB/s de lectura de disco.

Causas encontradas:

1. **inf03 Grafana Alloy:** con su tope de 256 MB, releía su propio binario del disco (≈3,8 GB/s, 92 % de CPU) y dejó al resto sin E/S.
2. **ms05 en un ciclo de reinicios:** dos migraciones `0006` de Django en conflicto (`0006_orden_externa_precio_stop` y `0006_transferencias_seguimiento_y_rechazos`); falta un `makemigrations --merge`.
3. **Carga que no es de producción en la VPS:** dos runners self-hosted de GitHub Actions y 5,6 GB de caché de compilación.

## Decisión

- **Se apaga todo el stack de observabilidad:** inf03 Alloy, db07 Loki, db18 Prometheus e inf06 Grafana (este ya estaba apagado). Los logs de los contenedores se ven con **Dozzle**, que se queda.
- **En la VPS (a mano, 12 nov):** `docker update --restart=no` y `docker stop` de inf03, db07 y db18. Los volúmenes se conservan.
  - Resultado: la lectura de disco bajó a ~0, la CPU ociosa pasó de 0 % a 57–92 % y la RAM disponible de 1,3 a 1,6 GiB.
- **inf05, rama `fix/inf05/observabilidad/apagar-stack`:**
  - interruptor `OBSERVABILIDAD_ACTIVA` (Infisical `prod` `/compartidos`), **apagado por defecto**, para que el playbook no recree el stack;
  - con el stack apagado, `/grafana/` sale de Nginx;
  - Alloy queda con 512 MB por si se vuelve a activar.

  Apunte: `inf05-Ansible/docs/apuntes/2026-11-12-observabilidad-apagada.md`.
- **ms14, rama `docs/ms14/tuberia/sin-loki`:** la única fuente es **db15**. El código ya leía db15; la lectura desde Loki (prevista para S6-10) queda fuera. Apunte: `ms14-ProcesadorLogs/docs/apuntes/2026-11-12-sin-loki.md`.

## Impacto en la arquitectura

- **Cadena de logs técnicos.** La que describe `CLAUDE.md` y el catálogo era: archivos diarios (db15) → Alloy (inf03) → Loki (db07) → ms14 → Elasticsearch (db06). En la VPS queda así:

  ```
  docker logs → db15 (timer de inf05 #22) → ms14 → db06 (logs-*)
  ```

  El patrón **tubería y filtro** de ms14 no cambia: solo cambia la entrada.
- **inf03, db07, db18 e inf06 siguen en el catálogo,** como componentes **apagados en la VPS por recursos**; no se eliminan del diseño. Se pueden prender con `OBSERVABILIDAD_ACTIVA=true` si la VPS crece. El stack completo pide ~1,5 GB de topes.
- **Sin métricas ni alertas** mientras esté apagado. Las alertas de Grafana del backlog quedan en espera.

## Recaída (12 nov, 23:05)

El merge de inf05 #22 (db15) corrió el playbook completo y recreó Alloy, Loki y Prometheus, porque la rama del interruptor aún no estaba en `main`. Coincidió con un `ng build` del frontend en el runner de la VPS. Resultado:

- carga de 38;
- 2,5 GB/s de lectura y 95 % de CPU en el kernel;
- Docker sin responder.

Se congelaron los procesos (`SIGSTOP`) y se detuvieron los contenedores con `restart=no`; la VPS se recuperó en ~3 min. La rama `fix/inf05/observabilidad/apagar-stack` ya está sobre `main` con el #22, y db15 queda fuera del interruptor.

## Pendientes

- **Merge urgente de inf05 `fix/inf05/observabilidad/apagar-stack`** (ya integra el #22).
- **VPS:**
  - sacar los runners de GitHub Actions o limitarlos;
  - `docker builder prune` para recuperar 5,6 GB;
  - evaluar subir el plan: con 4 GB, los 14 ms#, las bases, Elasticsearch y RabbitMQ van justos.
- **Catálogo de arquitectura:** marcar inf03, db07, db18 e inf06 como apagados en la VPS y la nueva entrada de ms14.
