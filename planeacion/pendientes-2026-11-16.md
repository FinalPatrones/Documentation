# Pendientes consolidados — 16-nov-2026 (víspera de la entrega)

> **Subido a Jira el 16-nov:** lo que no estaba en Jira quedó como **AUD-233 a AUD-289**. Son tareas S6-24 a S6-80, sin responsable, en el Sprint 6 (id 9) y con las etiquetas `backlog-pendiente` y `sprint-6`. Lo marcado como desactualizado en §8 y lo que ya existe en `main` no se subió. Tampoco lo que ya cubre otra tarea (AUD-184, 212, 214, 224, 232…).

Recopila lo que sigue abierto en:

- el backlog global (`backlog.md`) y los `docs/backlog.md` de cada repositorio;
- Jira (proyecto AUD, todo lo que no está en `Listo` o `VERIFICADO`);
- el estado de git de los repos en `repositorios/repos/`.

Contrastarlo con la realidad dejó a la vista que **varios backlogs están atrasados**: tienen como pendientes cosas que Jira ya da por verificadas (ver §7). Las ramas sin merge se calcularon con `git merge-base --is-ancestor` contra `origin/main`. Si una rama se fusionó por *squash*, aparece como pendiente aunque ya esté adentro: confirmar en GitHub (no hubo acceso a `gh`, credenciales vencidas).

---

## 1. Jira: lo que falta para la entrega (17-nov) y el cierre (24-nov)

**En curso**

| Clave | Resumen | Responsable |
|---|---|---|
| AUD-162 | S5-07 · ms02: scheduler líder con lock en db05 (`MercadoAbierto`/`MercadoCerrado`) | Laura |
| AUD-173 | S6-07 · ms09: volumen anómalo y estado Operaciones Restringidas en ms01 | Alejandro |

**Por hacer — desarrollo y QA**

| Clave | Resumen | Responsable |
|---|---|---|
| AUD-203 | S6-01f · Frontend (ms11): planes, checkout y estado de la suscripción | Carlos |
| AUD-205 | S5-15 · QA: punta a punta de cancelación, encolado y notificaciones | Carlos |
| AUD-190 | S7-08 · Escenario 6 (condicional): elegir comisionista, aislamiento y firma | Carlos |
| AUD-213 | S7-08f · Frontend (ms12): elegir comisionista, propuestas, aprobación y firma | Carlos |
| AUD-214 | S7-08b · ms04: consumir `OrdenFirmada` → Firmada por Comisionista | Laura |
| AUD-185 | S7-03 · Pruebas de carga: 1 500 concurrentes ≤ 2 s y 5 000 registrados | Carlos |
| AUD-186 | S7-04 · Tolerancia a fallos: caída de RabbitMQ y de Alpaca | Mateo |
| AUD-212 | S7-04b · Caída de Alpaca: reintentos, bulkhead y conciliación en ms05 | Laura |
| AUD-187 | S7-05 · Corregir observaciones del cliente y defectos abiertos | — |
| AUD-188 | S7-06 · Verificar criterios de aceptación, cobertura y SonarQube | Alejandro |
| AUD-184 | S7-02 · Versión final: release etiquetado, respaldos y URL pública | Mateo |

**Por hacer — documentación, ceremonias y entrega**

| Clave | Resumen | Responsable |
|---|---|---|
| AUD-177 | S6-11 · SAD v1.0: puntos de vista, diagramas y modelo relacional | Carlos |
| AUD-179 | S6-13 · Manual técnico v1 | — |
| AUD-180 | S6-14 · Manual de usuario v1 | Alejandro |
| AUD-181 | S6-15 · Video de máximo 10 minutos con todos los integrantes | — |
| AUD-155 | S4-13 · Review del Sprint 4 (3-nov): completar el acta en borrador (`actas/2026-11-06-review-sprint4-BORRADOR.md`) | — |
| AUD-166 | S5-11 · Review del Sprint 5 (10-nov), acta y retrospectiva | — |
| AUD-182 | S6-16 · Review interna, acta y retrospectiva del Sprint 6 | — |
| AUD-183 | S7-01 · Entrega final y demo al cliente (17-nov) con acta | — |
| AUD-191 | S7-09 · Documentación final: SAD con escenarios medidos, manuales corregidos y reporte de Jira | Carlos |
| AUD-192 | S7-10 · Cierre con el cliente, retrospectiva final y firmas (24-nov) | — |

Hay **ocho tareas sin responsable**: AUD-155, 166, 179, 181, 182, 183, 187 y 192. Además, cada tarea que se cierre debe llevar el comentario con el PR y la forma de comprobarla (regla del `CLAUDE.md`).

---

## 2. Ramas con trabajo sin merge en `main`

| Repo | Rama | Último commit | Cambio |
|---|---|---|---|
| FrontEnd | `fix/frontend/asesoria/avatar-con-foto` | 15-nov | 11 archivos |
| FrontEnd | `feat/frontend/notificaciones/vinculacion-telegram` | 06-nov | 8 archivos (¿abandonada?) |
| inf04 | `feat/inf04/mercados/ms02-planificador` | 15-nov | planificador ms02 ×2 (AUD-162) |
| inf04 | `feat/inf04/despliegue/ms12-asesoria` | 15-nov | 2 archivos |
| inf05 | `fix/inf05/nginx/hook-renovacion` | 26-oct | hook de renovación TLS (¿vigente?) |
| ms01 | `fix/ms01/asesoria/avatar-comisionistas` | 15-nov | avatar en listados |
| ms01 | `feature/habeas-data` | 06-nov | 2 archivos; rama fuera de convención |
| ms01 | `feat/ms01/mfa-whatsapp-laura` | 28-oct | 4 archivos (¿superada por el MFA por correo?) |
| ms02 | `ci/ms02/despliegue/recrear-planificador` | 15-nov | CD recrea los planificadores (AUD-162) |
| ms04 | `feat/ms04/ordenes/orden-firmada` | 15-nov | 553 líneas (AUD-214) |
| ms04 | `feature/ms04-maquina-estados-ordenes` | 05-nov | 34 archivos; probablemente superada por la saga |
| ms05 | `feat/ms05/ejecucion/comisionista-en-ejecucion` | 15-nov | escenario 6 |
| ms06 | `feat/ms06/fondo/fondo-acciones-ud` | 15-nov | 569 líneas |
| ms08 | `feat/ms08/administracion/plantillas-envios-integraciones` | 14-nov | 1 313 líneas: plantillas y envíos fallidos |
| ms09 | `feat/ms09/cumplimiento/volumen-anomalo` y `feat/ms09/auditoria/traza-orden-y-filtros` | 13–14 nov | el mismo diff (AUD-173) |
| ms11 | `fix/ms11/administracion/estado-stripe-llave` | 15-nov | 4 archivos; además hay 7 PR de Dependabot/Copilot abiertos |
| ms12 | `fix/ms12/asesoria/avatar-en-respuestas` | 15-nov | avatar |
| ms13 | `feat/ms13/administracion/conexiones` | 14-nov | `GET /admin/conexiones` |
| ms14 | `feat/ms14/tuberia/indexar-db06-y-alarmas` | 15-nov | 1 844 líneas: db06 y `AlarmaTecnica` |

**Orden de merge según el backlog global**

1. **Planificador ms02:** inf04 `ms02-planificador` → ms02 `recrear-planificador`.
2. **ms14 y alarmas:** inf05 #27 (correr el playbook con `bases_datos`) → ms14 #7 → inf04 #16 → FrontEnd #48. Luego, en la VPS:
   - comprobar que aparecen índices `logs-*` en db06;
   - comprobar que una ráfaga real llega a `ALARMAS_TECNICAS_DESTINOS` por ms08.
3. **Foto de perfil (AUD-232):** inf05 workflow con la etiqueta `secretos` → PR de ms01 → PR del FrontEnd.
4. **Watchlist y revisión (AUD-168, 170, 171):** inf04 #15 → ms02 #5 → ms04 #11 → FrontEnd #39. El backlog los marca como "en curso"; confirmar si ya entraron.

**Cambios sin commit en el árbol de trabajo**

- `inf05-Ansible`, **sobre `main`**: 7 archivos (`ansible.yml`, `Makefile`, `README.md`, backlog, `scripts/etiquetas-pr.sh`, `tests/etiquetas-pr.sh`, apunte del 8-nov). Hay que pasarlos a una rama `<tipo>/inf05/...`.
- `ms03-DatosMercado`, sobre `main`: `docs/backlog.md`.
- `ms04-Ordenes`, rama `fix/ms04/ordenes/db02-opcional`: `Db02DataSourceConfig.java`.

---

## 3. Operación de la VPS, secretos y seguridad

- [ ] **Datos de demostración de la junta (ms10):** el dashboard incluye por defecto lo sembrado (`sembrados=true`). Por eso muestra 2026-T2 y T3 aunque no hubo actividad real. Para la entrega hay que decidir entre tres opciones:
  - mantenerlos y explicarlos en la demo;
  - cambiar el valor por defecto a `false`;
  - borrarlos con `python manage.py sembrar_junta --borrar`.
- [ ] **Urgente si no entró:** inf05 `fix/inf05/observabilidad/apagar-stack` (`OBSERVABILIDAD_ACTIVA`). Mientras falte, cada ejecución de Ansible vuelve a levantar Alloy, Loki y Prometheus. El 12-nov eso llevó la VPS a una carga de 38.
- [ ] Runners self-hosted en la VPS: limitarlos o sacarlos, y correr `docker builder prune` (5,6 GB).
- [ ] Respaldos db16 → db21 Azure (AUD-184, rama inf05 `feat/inf05/respaldos/db16-azure-blob`):
  - llaves age y SAS en Infisical `/respaldos`;
  - aplicar en la VPS;
  - prueba de restauración con `scripts/verificar-respaldo.sh`.

  El SAS de respaldos se regeneró el 15-nov; verificar si el rol ya está aplicado.
- [ ] Snapshots de db06 (Elasticsearch) hacia db21, y una política de retención de `logs-*` (ILM) para no llenar db12.
- [ ] Rotar `ALPACA_CLIENT_SECRET` de `/ms05`: se mostró en una terminal el 4-nov.
- [ ] Infisical `/ms08`: `ALARMAS_TECNICAS_DESTINOS`.
- [ ] Infisical `/ms01`: `MS01_ADMIN_INICIAL_CORREO` y `MS01_ADMIN_INICIAL_TELEFONO`, si siguen faltando.
- [ ] Secreto de Mojolicious de ms14 desde `SECRET_APP` (hoy está fijo en `procesador_logs.yml`).
- [ ] Quitar el paso 3 de `inf04-Despliegue/scripts/instalar.sh` (claves aleatorias): ahora las escribe `secretos_servicios`.
- [ ] Decidir si se borra `repositorios/repos/.env`: Infisical ya es la fuente de verdad.
- [ ] Registrar las llaves SSH del equipo y desactivar el acceso por contraseña.
- [ ] Twilio Trial:
  - unir al sandbox de WhatsApp a los demás integrantes y al docente;
  - renovar la sesión de 24 h antes de la demo.
- [ ] Depositar con anticipación a los usuarios de la demo: en el sandbox, el ACH queda QUEUED un rato.
- [ ] La red de la universidad (Palo Alto) bloquea `accionesud.online` por DNS. Para la demo en el campus: datos móviles o archivo hosts.
- [ ] Protección de rama en `main` (PR + `calidad.yml` en verde) en todos los repos.
- [ ] La caché de 30 s de `auth_request` deja pasar un token revocado hasta 30 s después del logout (HU-11 CA3): aceptarlo o bajarla.
- [ ] inf01: mapear el 500 de `auth_request` (ms01 caído) a un 503 con cuerpo JSON.

---

## 4. Pendientes por servicio (de los backlogs, depurados)

### Cuenta — ms01, ms11, ms12
- **ms01**
  - Cambio de correo o teléfono con código y aviso al canal anterior (HU-13 CA3).
  - Historial de los datos personales (HU-13 CA1).
  - Corrección de los datos del bróker tras un rechazo, con el evento `DatosIdentificacionActualizados` (HU-08 CA3; requiere `PATCH /v1/accounts/{id}` en ms05).
  - Canal del MFA por usuario (HU-12 CA3; depende de que Twilio deje de ser Trial).
  - Reenvío del código por el canal alterno (HU-10 CA3).
  - Segundo factor para órdenes grandes (`umbralDobleAutUsd`, HU-10 CA4).
  - Purga de `refresh_token` e `inbox` viejos.
  - `avatar` en `/admin/usuarios`; borrar el blob al anonimizar.
  - HU-11 CA1 pide un enlace y se implementó con código: validarlo con requerimientos.
- **ms11**
  - Reembolsos y disputas de Stripe.
  - Paso a llaves `live` cuando aplique.
  - Frontend de planes y checkout (AUD-203).
- **ms12 (escenario 6, condicional)**
  - `GET /interno/asociaciones/vigente` y `avatar` en `/comisionistas` y `/asesoria/clientes`.
  - Chat por WebSocket: ms12 → db04 `usuario.{id}` → ms13. Hoy el frontend hace sondeo cada 5 s.

### Mercado — ms02, ms03, ms07
- **ms02**
  - Publicar E06 con `tipoHorario`.
  - OpenAPI con drf-spectacular en `/docs/` y su `location` en inf04.
  - Confirmar si ya existe `/admin/mercados/{codigo}/acciones/{ticker}` (AUD-170).
- **ms03**
  - Capitalización de mercado (HU-20 CA2, hoy `null`): decidir si se pide a Alpha Vantage.
  - Caché negativa para tickers desconocidos.
  - `GET /admin/proveedor/estado`.
  - Postman contra la VPS.
  - Ajustar `inf05/tests/integracion_infisical.yml`.
  - Verificar con el mercado abierto los ticks de IEX y el límite de símbolos del sandbox.
- **ms07**
  - Limitar a premium: `X-Usuario-Premium` en inf04, `ALERTAS_SOLO_PREMIUM=true` y consumir `SuscripcionCancelada`.
  - Limpieza del outbox.
  - Alertas por movimiento frente al comportamiento medio (db03).
  - `/ms07/docs/` en inf04.
  - SonarCloud: importar el proyecto.

### Trading — ms04, ms05, ms06
- **ms04**
  - Autorización de órdenes grandes.
  - Consumir `UsuarioEstadoCambiado` y leer `/interno/usuarios/{id}/preferencias/operaciones` (HU-14, HU-32).
  - Una orden a mercado encolada con un salto de precio > 2 % al abrir hoy deja un sobregiro en ms06: recalcular o rechazar al liberar.
  - Regenerar `docs/endpoints/openapi.yaml`.
  - Colección Postman (no existe `postman/`).
  - Decidir entre `OrdenExpirada` y `OrdenCancelada` con motivo `VENCIMIENTO`.
  - Revisar si el pool db02 escribe (`readOnlyMode=always` en pgJDBC).
- **ms05**
  - Flujo SSE `trade_updates`, conciliación y cancelación en el bróker.
  - Seguir el estado de la cuenta después de `SUBMITTED` y avisarlo con E15.
  - `GET /interno/cuentas/{usuarioId}`.
  - `PATCH /v1/accounts/{id}`.
  - Tolerancia a la caída de Alpaca (AUD-212).
  - Ruff + Pylint, `Makefile` y `calidad.yml`, si aún faltan.
- **ms06**
  - Conciliación con Alpaca.
  - Liquidación de comisionistas.
  - Colección Postman de la saga.
  - `/ms06/docs/` en inf04.
  - Decidir si el comisionista puede depositar o retirar por un cliente.

### Transparencia — ms08, ms09, ms10, ms14
- **ms08**
  - Webhook de estado de Twilio con firma.
  - Límite de envíos MFA por destino.
  - Correo HTML y webhook de Resend.
  - Productor de `RESUMEN_DIARIO`.
  - Texto propio para el código de operación (operación y monto).
  - Consumir `PreferenciasActualizadas` (E02) con valores predeterminados.
  - Usar `TELEGRAM` de E02.
  - Sacar `tsconfig.build.tsbuildinfo` del repo.
  - Merge de las pantallas de plantillas y envíos fallidos.
- **ms09**
  - AUD-173 (en curso): decidir cómo llegan `UsuarioRestringido` y `RestriccionLevantada` de `/soporte` a `/critico` (publicar directo o un Shovel inverso).
  - Prueba de punta a punta: restringir → orden rechazada → levantar.
  - `/auditoria/usuarios/{id}/actividad` para la ficha UI-OFC-03.
- **ms10**
  - Exportaciones (`POST /reportes/exportaciones`, PDF, en segundo plano), de las que depende UI-JUN-02.
  - P&G no realizada con cotización.
  - Reporte del comisionista (HU-56) y reporte mensual (HU-57).
  - `POST /admin/reportes/reproyectar`.
  - Lecturas en db02.
  - SonarCloud falla el análisis.
  - Decisión sobre los datos sembrados (§3).
- **ms14**
  - Primera ejecución sobre db15 real.
  - Acordar el formato de log con cada servicio.
  - `GET/PUT /admin/tuberia/filtros`.
  - `openapi.yaml` de `/estado`.
  - Retención de `logs-*`.
  - `Makefile` y `calidad.yml` en una rama `ci/ms14/...`.

### Plataforma — ms13
- Verificar `/salud/ms13` en la VPS.
- Cierre del socket por revocación (logout, cambio de `sv`, `exp`).
- Contrato definitivo de mensajes y códigos de cierre.
- Prueba de integración del WebSocket.
- `GET /admin/conexiones` (rama sin merge) y OpenAPI.
- Confirmar que la suscripción a `ticks.{ticker}` usa `SUBSCRIBE` por canal y no `PSUBSCRIBE`.

### Frontend
- **Pantallas faltantes o incompletas**
  - Suscripción (AUD-203).
  - Escenario 6 (AUD-213).
  - Exportaciones de la junta (UI-JUN-02).
  - Ficha del investigado (UI-OFC-03).
  - UI-ADM-03 editable.
  - UI-INV-03: posición, órdenes activas y capitalización.
  - UI-INV-22: editar correo y teléfono.
- **Datos y validaciones**
  - Sectores del registro desde ms02: `FINANZAS` frente a `FINANCIERO`, y sectores sin acciones.
  - Reemplazar la validación local de saldo (×1,02) por `maximoCompra` de `/api/ordenes/capacidad`.
  - `CodigoOtp` en UI-PUB-03, UI-PUB-07 y fondos.
  - Aviso en el inicio si la cuenta del custodio no está lista.
- **Calidad**
  - `make calidad DOCKER=1` no corre typecheck, lint ni pruebas: `npm run` no hace nada en `node:24-slim`.
  - `make e2e` en CI y arranque automatizado del stack local.
  - Caída intermitente de Vitest con cobertura.
  - Conservar los chunks del build anterior en la imagen.
- **Pruebas en navegador:** centro de notificaciones y estadísticas contra ms08 y ms03 desplegados; varias pestañas (Web Locks y `BroadcastChannel`).

---

## 5. Interoperabilidad y contratos

- [ ] Payload de `UsuarioRegistrado` (E01) en los `contratos.md` de ms05, ms08, ms09 y ms10. Revisar si el teléfono debe viajar por el bus.
- [ ] Contratos de `DatosIdentificacionActualizados` y del cambio de correo o teléfono, con sus bindings en inf05.
- [ ] Convención común de errores: ms01 usa RFC 9457 y ms08 el formato de NestJS.
- [ ] Guía de outbox e inbox (`docs/apuntes/AAAA-MM-DD-outbox-inbox.md`) y su versión Python.
- [ ] `X-Usuario-Premium` desde inf04 (`auth_request_set`), si no entró con inf04 #15.
- [ ] Documentación OpenAPI publicada por la IP (§10): faltan `location` para ms02, ms06, ms07 y ms13. Confirmar cuáles ya están en `acciones-ud-docs.conf`.

---

## 6. Calidad, CI y documentación de arquitectura

- [ ] `Makefile` y `calidad.yml` en los repos que no los tengan. El backlog global dice "falta en ms02–ms07 y ms09–ms14", pero está desactualizado: hay que revisar repo por repo.
- [ ] SonarCloud:
  - importar ms07;
  - revisar el fallo de ms10 e inf05.
- [ ] Postman con newman contra la VPS después de cada despliegue.
- [ ] Catálogo de arquitectura:
  - agregar inf06, db18, db19, db20, db21 y db22;
  - anotar que inf03, db07, db18 e inf06 están apagados desde el 12-nov;
  - anotar que ms14 lee solo de db15.
- [ ] Alertas de Grafana (memoria, OOM, contenedor caído, disco de db12, respaldo atrasado), aunque la observabilidad esté apagada.
- [ ] Inventario de pantallas: UI-PUB-07 con código y "Mi cuenta" de los roles internos.
- [ ] inf05:
  - acelerar `bases_datos` y `secretos_servicios`;
  - `profile_tasks`;
  - un solo inicio de sesión en Infisical.

---

## 7. Decisiones pendientes con el cliente o el equipo

- Escenario 6 (ms12): si se entrega o queda como extensión (AUD-190). Afecta a AUD-213, AUD-214 y a las ramas de ms04, ms05 y ms12 del 15-nov.
- Telegram (ext08): si el cliente lo acepta como requerimiento adicional (el enunciado pide SMS, correo y WhatsApp). Si no, `TELEGRAM_ACTIVO=false`. También: qué hacer cuando una cuenta de Telegram ya está vinculada a otro usuario (hoy 409).
- SMS real: actualizar Twilio (PV-05) o quedarse con correo y WhatsApp sandbox.
- Alertas solo para premium.
- Vencimiento de la cola: ¿se notifica distinto de la cancelación?
- Bolsas fuera de EE. UU. (LSE, TSE, ASX), RNF-06 (99,9 %) frente a una VPS, y el tiempo de retención legal: dejarlos explícitos como restricciones en el SAD y en la entrega.

---

## 8. Backlogs desactualizados (limpiar)

Jira da por **VERIFICADO** lo siguiente, pero sigue como pendiente en algún backlog:

| Tarea en Jira (verificada) | Backlog donde sigue pendiente | Qué dice el backlog |
|---|---|---|
| AUD-134 / S3-06, creación de la cuenta en Alpaca | ms05 y global | sigue abierta |
| AUD-143 y AUD-144, modelo de ms06 y depósito y retiro con OTP | ms06 y global | siguen abiertos |
| AUD-153, frontend de fondos | global | sigue abierto |
| AUD-164 / S5-09, histórico de ms03 | ms03 | sigue abierto |
| HU-23, streaming de ms03 | ms03 | "probar el WebSocket", sigue abierto |
| AUD-202, WebSocket de ms13 | ms13 | handshake, suscripciones y consumidor en "pendiente (en orden)" |
| AUD-168, watchlist de ms07 | ms07 | sigue abierta |
| AUD-189, recuperación de contraseña y cierre de sesión | global (Frontend) | sigue abierta |
| AUD-124, dominio y TLS | inf04 e inf05 | TLS con Let's Encrypt "cuando se autorice"; `accionesud.online` ya funciona |
| AUD-125, CI de calidad | global | `Makefile` y `calidad.yml` como faltantes en casi todos los repos |

`inf05-Ansible-apagar-observabilidad`, `ms04-Ordenes-reserva-al-encolar` y `ms14-ProcesadorLogs-sin-loki` son worktrees con su propia copia del backlog. Unificarlos al hacer merge.
