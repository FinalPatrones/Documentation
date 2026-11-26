# Propuesta de distribución · Sprint 3 "Ver el mercado"

> Borrador para el sprint planning, 26 oct 2026. Nada de esto está aplicado en Jira todavía: las tareas AUD-129–AUD-142 siguen **sin responsable** y en *Por hacer*.

## 1. Situación de partida

**En Jira:**

- El **Sprint 2** (id 5) sigue *activo*, aunque terminaba el 22 oct. El **Sprint 3** (id 6) está *futuro*, con fechas del 23 al 30 oct (el cronograma v3 dice 20–26 oct).
- Las 14 tareas del Sprint 3 (AUD-129–AUD-142, 38 pts) están sin asignar y sin empezar.
- Del Sprint 2 quedan cinco tareas abiertas:

| Issue | Tarea | Estado |
|---|---|---|
| AUD-124 | S2-13 · VPS pública con Docker Compose, dominio y TLS | En curso (Mateo) |
| AUD-123 | S2-12 · Contratos de eventos y modelo relacional v1 en 3FN | En curso (Mateo) |
| AUD-126 | S2-15 · Cuentas sandbox: Alpaca Broker API, SendGrid, Twilio, Stripe, SonarCloud | Por hacer |
| AUD-121 | S2-10 · SAD v0.1 | Por hacer |
| AUD-118 | S2-07 · Refinamiento y planning poker del Sprint 3 | Por hacer |

**En los repositorios** (`repositorios/repos/`) hay más avance del que muestra Jira:

| Componente | Avance real | Tareas que cubre |
|---|---|---|
| ms01 (Spring Boot) | `/auth/registro`, `/auth/login`, `/auth/mfa/verificar`, `/auth/verificar`, `/.well-known/jwks.json`, migración `V1__identidad.sql` y outbox. Ya está en `main`; la rama `feat/ms01/autenticacion/mfa-whatsapp-y-calidad` sigue abierta | S3-04, S3-05, S3-07, S3-08 (casi completas) |
| ms08 | Envío del código MFA ya en `main`; rama `whatsapp-sandbox-y-calidad` abierta | S3-08 (parte ms08) |
| inf02 (inf05-Ansible) | Vhosts, colas por consumidor, DLQ y Shovel ya en `main` | S3-02 (falta verificar en la VPS) |
| inf01 (inf04-Despliegue) | Rama `feat/inf04/inf01/auth-request-y-limites` abierta | S3-01 en curso |
| FrontEnd (Angular) | Base con layouts por rol en `main`; rama `registro-login-mfa` con cambios sin commit | S3-12 en curso |
| ms02, ms03, ms05 | Solo esqueleto y CI | S3-06, S3-10, S3-11 sin empezar |

Casi todo el avance es de Mateo. La propuesta reparte **lo que falta** y le deja a Mateo el cierre de lo que ya tiene en curso.

## 2. Distribución propuesta

La capacidad es de 9–10 pts por persona (36–38 pts por sprint). Los puntos de la tabla son los de las tareas; las tareas que ya están casi listas pesan menos en la práctica.

### Daniel Mateo Ballesteros: cerrar Identidad, inf01 y el frontend del login

| Issue | Tarea | Pts | Qué falta |
|---|---|---|---|
| AUD-129 | S3-01 · inf01: `/api/*` y `auth_request` a ms01 | 3 | Terminar la rama, configurar la caché corta de `/auth/verificar` y abrir el PR |
| AUD-130 | S3-02 · inf02: vhosts, exchange, DLQ y Shovel | 3 | Solo verificar en la VPS que el Shovel copie de `/critico` a `/soporte` y pasarla a *Listo* |
| AUD-132 | S3-04 · ms01: modelo de identidad en 3FN | 2 | Revisar la 3FN y pasarla a *Listo* |
| AUD-133 | S3-05 · ms01: registro y `UsuarioRegistrado` | 3 | Confirmar que el outbox publique en `/critico` |
| AUD-135 | S3-07 · ms01: login, JWT y JWKS | 2 | Pruebas y PR |
| AUD-136 | S3-08 · ms01 + ms08: MFA | 5 | Cerrar las ramas de WhatsApp sandbox y la calidad |
| AUD-140 | S3-12 · Frontend: registro, login con MFA y dashboard | 3 | Registro, login y MFA. El dashboard se hace en pareja con Alejandro cuando ms03 tenga cotizaciones |
| AUD-124 / AUD-123 | S2-13 y S2-12 (arrastre) | — | Cerrarlas o pasar lo que falte al Sprint 4 |

Mateo también **revisa los PR** de ms01, ms02, ms03 y ms05, porque conoce la plantilla de CI y `make calidad`.

### Carlos Barriga: Ejecución (ms05) y la mensajería reutilizable

| Issue | Tarea | Pts | Notas |
|---|---|---|---|
| AUD-126 | S2-15 · Cuentas sandbox (arrastre) | 2 | **Lo primero**: sin la Broker API aprobada no hay S3-06. Las credenciales de Alpaca son OAuth2 *client credentials* y se guardan en Infisical `/ms05` |
| AUD-134 | S3-06 · ms05: crear la cuenta en Alpaca Broker API al consumir `UsuarioRegistrado` | 5 | Python (Django y alpaca-py). Consume de `/critico` con inbox por `event_id` |
| AUD-131 | S3-03 · Outbox e inbox reutilizables | 2 | Tomar el outbox de ms01 como referencia y dejar el patrón documentado para Python (ms02, ms05) y Java (ms04, ms06). En el Sprint 4 lo usan ms04, ms05 y ms06 |

Rama sugerida: `feat/ms05/ejecucion/cuenta-alpaca-broker`. Total: 9 pts.

### Alejandro Núñez: usuarios internos y cotizaciones

| Issue | Tarea | Pts | Notas |
|---|---|---|---|
| AUD-137 | S3-09 · ms01: administración de usuarios internos, roles y estado | 3 | CU-26 · RF-40. Se apoya en el modelo y los roles que ya existen en ms01 (Spring Boot) |
| AUD-139 | S3-11 · ms03: cotización de una acción con caché en db04 | 3 | Go (Gin). Lee de db04 `redis-cache` y, si no está, va a la fuente externa. Alimenta el dashboard de S3-12 |
| AUD-118 | S2-07 · Refinamiento (arrastre) | — | Cerrarla: el refinamiento se hace en este planning |
| — | Jira al día | — | Mover las tareas según el avance real y cerrar el Sprint 2 |

Ramas sugeridas: `feat/ms01/usuarios/administracion-internos` y `feat/ms03/cotizaciones/cotizacion-con-cache`. Total: 6 pts más la gestión de Jira.

### Laura Culma: Mercados, pruebas e informe del sprint

| Issue | Tarea | Pts | Notas |
|---|---|---|---|
| AUD-138 | S3-10 · ms02: catálogo de mercados y acciones con estado abierto/cerrado | 3 | Python (Django). HU-16 · RF-50 · CU-13. Por ahora solo bolsas de EE. UU. (alcance de Alpaca) |
| AUD-141 | S3-13 · Pruebas de integración del Inc. 1 y cobertura de ms01 | 1 | Colección Postman de registro → MFA → login → `/auth/verificar` por inf01 y cobertura ≥ 80 % |
| AUD-121 | S2-10 · SAD v0.1 (arrastre) | 3 | Generalidades, stakeholders, motivadores, restricciones y escenarios de calidad, a partir de los requerimientos que ella ya maneja |
| AUD-142 | S3-14 · Review con el cliente (27 oct), acta y retrospectiva | — | Acta con la plantilla de S2-16 |

Rama sugerida: `feat/ms02/mercados/catalogo-y-estado`. Total: 7 pts.

## 3. Resumen

| Persona | Pts asignados | Pts que realmente faltan |
|---|---|---|
| Mateo | 21 | ~8 (la mayoría ya está construido) |
| Carlos | 9 | 9 |
| Alejandro | 6 | 6 + Jira |
| Laura | 7 | 7 |
| **Total** | **43** (38 del Sprint 3 + 5 de arrastre) | |

## 4. Dependencias y orden

1. **S2-15 (Carlos) bloquea S3-06.** Si la Broker API sandbox no se aprueba esta semana, S3-06 pasa al Sprint 4 y Carlos adelanta S3-03 y S4-01 (modelo de ms06).
2. **S3-11 (Alejandro) bloquea el dashboard de S3-12.** El login y el MFA del frontend no dependen de ms03.
3. **S3-01 (inf01) bloquea S3-13.** Las pruebas de integración de Laura entran por `/api/*`, así que inf01 tiene que estar desplegado.
4. ms02 y ms03 no dependen de ms01 en este sprint: se pueden empezar hoy en paralelo.

## 5. Demo del 27 oct

Con lo que ya está, en la demo se pueden mostrar el registro, el MFA por WhatsApp sandbox, el login con JWT y la base del frontend. El catálogo (ms02), la cotización (ms03) y la cuenta en Alpaca (ms05) se mostrarían en la review del Sprint 4 (3 nov), salvo que el sprint se cierre el 30 oct como dice Jira.

## 6. Acciones en Jira (con el visto bueno del equipo)

- [ ] Cerrar el Sprint 2 y pasar AUD-121, AUD-123, AUD-124 y AUD-126 al Sprint 3. Cerrar AUD-118.
- [ ] Iniciar el Sprint 3 (id 6) y meter AUD-129–AUD-142.
- [ ] Asignar los responsables según la sección 2.
- [ ] Pasar a *En curso* AUD-129, AUD-133, AUD-135, AUD-136 y AUD-140, y revisar si AUD-130 y AUD-132 van a *Listo*.
- [ ] Ponerles Story Points a las tareas del sprint (`PUT /rest/agile/1.0/issue/{key}/estimation?boardId=2`).
