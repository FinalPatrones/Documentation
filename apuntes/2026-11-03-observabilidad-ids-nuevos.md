# 2026-11-03 · Observabilidad: IDs nuevos y diferencias con el catálogo

Implementación: inf05 `feat/inf05/observabilidad/grafana-loki-prometheus` (rol `observabilidad`). Detalle en `repositorios/repos/inf05-Ansible/docs/apuntes/2026-11-03-observabilidad.md`.

## IDs nuevos (para agregar a `docs/arquitectura/catalogo-arquitectura.md`)

| ID | Componente | Tipo | Usado por |
|---|---|---|---|
| **inf06** | 📊 Grafana | Infraestructura (interfaz de observabilidad) | Equipo de operación; lee db07 y db18 |
| **db18** | 🔥 Prometheus | Almacén de métricas (series de tiempo) | inf03 (escribe por *remote write*), inf06 (lee) |
| **db19** | 💾 `prometheus_data` | Volumen con nombre | db18 |
| **db20** | 💾 `grafana_data` | Volumen con nombre | inf06 |

Se reutilizan inf03 (Alloy), db07 (Loki), db13 (`loki_data`) y db17 (`alloy_data`).

## Diferencias con el catálogo

- **inf03 lee los logs del socket de Docker, no de db15.** Ningún servicio escribe hoy archivos en `/srv/acciones-ud/logs`. Con el socket se cubren todos los contenedores sin tocar los ms#. db15 y `loki.source.file` quedan para cuando ms14 los necesite.
- **inf03 también recoge métricas** (host y contenedores). El catálogo solo le asignaba logs.
- **db07 está en una red propia** (`acciones-ud-observabilidad`), no en `datos`. ms14 tendrá que unirse a ella cuando lea Loki.
- **Grafana solo por la IP** (`http://51.161.102.40/grafana/`), con la misma regla que la documentación OpenAPI (§10).
