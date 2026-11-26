# Acciones UD — Product Backlog: épicas e historias de usuario

> **Re-trazado el 12-oct** contra la *Especificación de Requerimientos del Sistema* oficial ([RequerimientosCasosUsoDiseño_.pdf](RequerimientosCasosUsoDiseño_.pdf): RF-01 – RF-59, RNF-01 – RNF-17, CU-01 – CU-36) y el [DoD.pdf](DoD.pdf). Las referencias RF/RNF de la versión anterior (RF-01 – RF-77 de [requerimientos.md](../obsoletos/requerimientos-borrador.md)) **ya no aplican**.
> El documento oficial no prioriza: pone todo en alcance. **La prioridad MoSCoW de este backlog es una propuesta del equipo** y se valida con el cliente el 13-oct ([priorizacion-alcance.md](../planeacion/priorizacion-alcance.md)). El cronograma está en [cronograma.md](../planeacion/cronograma.md).

## Convenciones

- **Formato:** *Como <rol>, quiero <acción>, para <beneficio>.* Los criterios de aceptación (CA) se verifican en la demo con el cliente y en la columna *Verificado* de Jira.
- **Trazabilidad:** cada historia lista sus `RF`, `CU` y `RNF` del documento oficial, y los ms# del [catálogo](../arquitectura/catalogo-arquitectura.md).
- **Prioridad (MoSCoW):**
  - **Must:** sin esto no se acepta el producto; cubre los escenarios del enunciado y lo que el DoD exige explícitamente.
  - **Should:** importante, pero el producto se puede aceptar sin ello.
  - **Could:** solo si sobra capacidad.
  - **Neg.:** está en el alcance del documento oficial, pero su inclusión depende de una decisión del cliente o de arquitectura (escenario 6, bolsas fuera de EE. UU., disparo interno de órdenes).
- **Estimación:** puntos de historia en escala Fibonacci (1, 2, 3, 5, 8). Referencia: 1 punto ≈ 1,5–2 horas de una persona, incluidas las pruebas, la revisión y la documentación que exige el DoD.
- **Historias habilitadoras** (EP-01): trabajo técnico que no ve el usuario final, pero que las demás historias necesitan.
- **Inc:** incremento (sprint) en el que se planea. `—` = no planeada en los 4 sprints.

## Definición de terminado (DoD)

La DoD oficial es [DoD.pdf](DoD.pdf). En resumen, una historia está terminada cuando:

1. Cumple todos sus CA y no deja defectos bloqueantes.
2. Pasó por *pull request* revisado por otra persona.
3. Tiene pruebas unitarias con cobertura ≥ 80 % y pruebas de integración con los adaptadores.
4. El build de CI pasa y el análisis estático (SonarQube) no reporta vulnerabilidades críticas.
5. Está desplegada automáticamente en la VPS pública (nunca localhost).
6. No tiene secretos en el código; los montos usan tipos decimales exactos.
7. Publica sus eventos por outbox, si aplica, y escribe logs en el formato acordado.
8. Está documentada en el manual técnico y, si cambia algo visible, en el manual de aplicación.
9. Está en *Finalizado* en Jira.

> El DoD encarece cada historia: la capacidad se recalcula a ~30 puntos por sprint (ver el cronograma, §4).

---

## 1. Épicas

| ID | Épica | ms# | Historias | Must | Total pts |
|---|---|---|---|---|---|
| EP-01 | Plataforma y despliegue *(habilitadora)* | inf01–inf04, ms14 | HU-01 – HU-05, HU-68 | 23 | 26 |
| EP-02 | Identidad y acceso | ms01, ms05 | HU-06 – HU-11 | 21 | 24 |
| EP-03 | Perfil y preferencias | ms01 | HU-12 – HU-15 | 3 | 10 |
| EP-04 | Mercados y horarios | ms02, ms04 | HU-16 – HU-19, HU-69 | 11 | 21 |
| EP-05 | Datos de mercado y dashboard | ms03, ms13 | HU-20 – HU-23 | 9 | 14 |
| EP-06 | Órdenes de compra y venta | ms04, ms05 | HU-24 – HU-32, HU-70 | 41 | 51 |
| EP-07 | Portafolio, fondos y comisiones | ms06 | HU-33 – HU-39 | 16 | 25 |
| EP-08 | Notificaciones | ms08 | HU-40 – HU-43 | 5 | 14 |
| EP-09 | Premium: suscripción, watchlist y alertas | ms11, ms07 | HU-44 – HU-47 | 12 | 15 |
| EP-10 | Auditoría y cumplimiento | ms09 | HU-48 – HU-53, HU-67 | 16 | 27 |
| EP-11 | Reportes y analítica | ms10 | HU-54 – HU-57 | 10 | 16 |
| EP-12 | Asesoría con comisionistas | ms12 | HU-58 – HU-66 | — | 34 |
| | **Total** | | **70 historias** | **167** | **277** |

**Por prioridad:** Must 167 · Should 43 · Could 17 · Neg. 50 (puntos).
**Frente a la versión anterior (225 pts):** +52 pts. Sube el escenario 6 completo (CU-19, CU-20, CU-25, CU-30 y CU-31), entran Limit como orden base, ejecución parcial, retiro de fondos, MFA desde el inicio, CI con calidad (DoD) y nuevas historias de alarmas, manipulación, divisas y disparo interno.

## 2. Resumen de historias

| ID | Historia | Épica | RF | CU | Prioridad | Pts | Inc |
|---|---|---|---|---|---|---|---|
| HU-01 | VPS pública con Docker Compose, dominio y TLS | EP-01 | — | — | Must | 5 | S2 |
| HU-02 | Repositorio, CI de calidad y despliegue automático | EP-01 | — | — | Must | 5 | S2 |
| HU-03 | Gateway con enrutamiento y validación de JWT | EP-01 | RF-03 | CU-01 | Must | 3 | 1 |
| HU-04 | Bus de eventos RabbitMQ con outbox | EP-01 | RF-49 | — | Must | 5 | 1 |
| HU-05 | Logs centralizados con alarmas | EP-01 | RF-52 | CU-29 | Must | 5 | 4 |
| HU-06 | Registro de usuario | EP-02 | RF-01 | CU-08 | Must | 5 | 1 |
| HU-07 | Inicio de sesión | EP-02 | RF-03 | CU-01 | Must | 3 | 1 |
| HU-08 | Cuenta en Alpaca automática | EP-02 | RF-02 | CU-08 | Must | 5 | 1 |
| HU-09 | Usuarios internos, roles y estado | EP-02 | RF-40 | CU-26 | Must | 3 | 1 |
| HU-10 | Segundo factor (MFA) por correo o SMS | EP-02 | RF-03 | CU-01 | Must | 5 | **1** |
| HU-11 | Recuperación de contraseña y cierre de sesión | EP-02 | RF-38 | CU-24 | Should | 3 | — |
| HU-12 | Preferencias de notificación | EP-03 | RF-18, RF-26 | CU-14 | Must | 3 | 3 |
| HU-13 | Edición de datos personales e intereses | EP-03 | RF-57 | CU-34 | Should | 3 | — |
| HU-14 | Preferencias de operaciones | EP-03 | RF-26 | CU-14 | Should | 2 | — |
| HU-15 | Preferencias de visualización del portafolio | EP-03 | RF-26 | CU-14 | Could | 2 | — |
| HU-16 | Mercados, acciones y estado abierto/cerrado | EP-04 | RF-50 | CU-13 | Must | 3 | 1 |
| HU-17 | Administrar horarios, feriados y contingencias | EP-04 | RF-14 | CU-05 | Must | 3 | 4 |
| HU-18 | Órdenes *En Revisión* y su resolución | EP-04 | RF-34 | CU-05 | Must | 5 | 4 |
| HU-19 | Aviso de apertura y cierre de mercados | EP-04 | RF-45 | CU-13 | Should | 2 | — |
| HU-20 | Cotización de una acción | EP-05 | RF-04 | CU-02 | Must | 3 | 1 |
| HU-21 | Histórico y estadísticas del activo | EP-05 | RF-42 | CU-27 | Must | 3 | **3** |
| HU-22 | Dashboard inicial según intereses | EP-05 | RF-04 | — | Must | 3 | 1 |
| HU-23 | Precios en tiempo real (WebSocket) | EP-05 | RF-04 | CU-15 | Should | 5 | — |
| HU-24 | Comprar con orden Market o Limit | EP-06 | RF-05, RF-49 | CU-02 | Must | 8 | 2 |
| HU-25 | Vender con orden Market o Limit | EP-06 | RF-06, RF-22 | CU-10 | Must | 5 | 2 |
| HU-26 | Resultado del broker y ejecución parcial | EP-06 | RF-15, RF-41 | CU-02, CU-10 | Must | 5 | 2 |
| HU-27 | Historial de órdenes y estados | EP-06 | RF-44 | CU-16 | Must | 5 | **3** |
| HU-28 | Previsualizar total y comisión | EP-06 | RF-08 | CU-02, CU-10 | Must | 3 | **2** |
| HU-29 | Cancelar una orden o su remanente | EP-06 | RF-07, RF-41 | CU-03 | Must | 5 | 3 |
| HU-30 | Órdenes Stop Loss y Take Profit | EP-06 | RF-23, RF-24 | CU-11 | Must | 5 | 3 |
| HU-31 | Encolar fuera de horario y procesar en la apertura | EP-06 | RF-13, RF-25 | CU-13 | Must | 5 | 3 |
| HU-32 | Límite diario y autorización doble | EP-06 | RF-43 | CU-02, CU-14 | Should | 5 | — |
| HU-33 | Depósito y retiro de fondos | EP-07 | RF-35 | CU-22 | Must | 5 | 2 |
| HU-34 | Ver el portafolio | EP-07 | RF-15, RF-28 | CU-16 | Must | 5 | 2 |
| HU-35 | Saldo y movimientos con desglose | EP-07 | RF-28 | CU-16 | Must | 3 | 2 |
| HU-36 | Cálculo de la comisión | EP-07 | RF-08, RF-09 | CU-02 | Must | 3 | 2 |
| HU-37 | Parametrizar comisiones (administrador) | EP-07 | RF-29 | CU-17 | Should | 3 | — |
| HU-38 | Ganancias y pérdidas por periodo | EP-07 | RF-30 | CU-18 | Should | 3 | — |
| HU-39 | Conciliación con el broker | EP-07 | RF-47 | CU-28 | Could | 3 | — |
| HU-40 | Notificación de toda operación | EP-08 | RF-18 | CU-02 | Must | 5 | 3 |
| HU-41 | Alertas de fluctuaciones significativas | EP-08 | RF-55 | CU-32 | Should | 3 | — |
| HU-42 | Resumen diario de operaciones | EP-08 | RF-56 | CU-33 | Could | 3 | — |
| HU-43 | Panel de notificaciones | EP-08 | RF-59 | CU-36 | Could | 3 | — |
| HU-44 | Suscribirse a premium con Stripe | EP-09 | RF-16 | CU-07 | Must | 5 | 4 |
| HU-45 | Watchlist | EP-09 | RF-17 | CU-15 | Must | 2 | 4 |
| HU-46 | Alertas de precio | EP-09 | RF-27, RF-37 | CU-15 | Must | 5 | 4 |
| HU-47 | Gestionar la suscripción | EP-09 | RF-36 | CU-07 | Should | 3 | — |
| HU-48 | Registro inmutable de operaciones | EP-10 | RF-19 | — | Must | 5 | 3 |
| HU-49 | Trazabilidad completa de una orden | EP-10 | RF-44 | CU-23 | Must | 3 | 4 |
| HU-50 | Filtros del módulo de auditoría | EP-10 | RF-58 | CU-35 | Must | 3 | 4 |
| HU-51 | Volumen anómalo, restricción y bloqueo | EP-10 | RF-20, RF-48 | CU-06 | Must | 5 | 4 |
| HU-52 | Reporte de auditoría | EP-10 | RF-58 | CU-35 | Should | 5 | — |
| HU-53 | Levantar una restricción | EP-10 | RF-33 | CU-21 | Should | 3 | — |
| HU-54 | Reporte del usuario | EP-11 | RF-30 | CU-18 | Must | 5 | 4 |
| HU-55 | Dashboard ejecutivo de la junta | EP-11 | RF-21 | CU-09 | Must | 5 | 4 |
| HU-56 | Reporte del comisionista | EP-11 | RF-30 | CU-18 | Neg. | 3 | — |
| HU-57 | Reporte mensual automático | EP-11 | RF-30 | CU-18 | Could | 3 | — |
| HU-58 | Elegir un comisionista | EP-12 | RF-10 | CU-08 | Neg. | 3 | — |
| HU-59 | El comisionista ve solo a sus clientes | EP-12 | RF-12 | CU-16 | Neg. | 3 | — |
| HU-60 | Propuesta del comisionista y aprobación con un clic | EP-12 | RF-11 | CU-04 | Neg. | 5 | — |
| HU-61 | Firma de órdenes y comisión dividida | EP-12 | RF-09, RF-11 | CU-04 | Neg. | 5 | — |
| HU-62 | Revisión y firma de la orden del cliente | EP-12 | RF-31 | CU-19 | Neg. | 5 | — |
| HU-63 | Operación por mandato | EP-12 | RF-32 | CU-20 | Neg. | 5 | — |
| HU-64 | Cambio o desvinculación de comisionista | EP-12 | RF-39 | CU-25 | Neg. | 3 | — |
| HU-65 | Perfil de inversión | EP-12 | RF-53 | CU-30 | Neg. | 2 | — |
| HU-66 | Liquidación de comisiones del comisionista | EP-12 | RF-54 | CU-31 | Neg. | 3 | — |
| HU-67 | Detección de spoofing y wash trading | EP-10 | RF-51 | CU-06 | Could | 3 | — |
| HU-68 | Panel de alarmas técnicas | EP-01 | RF-52 | CU-29 | Should | 3 | — |
| HU-69 | Bolsas fuera de EE. UU. y divisas | EP-04 | RF-14, RF-46, RF-50 | CU-05 | Neg. | 8 | — |
| HU-70 | Disparo interno de órdenes condicionales | EP-06 | RF-24 | CU-12 | Neg. | 5 | — |

En **negrita**, el incremento que cambió frente al plan anterior. Las historias en `—` entran solo si la velocidad real lo permite o si el cliente las sube de prioridad (a cambio de otras).

### Cobertura de requerimientos

Los 59 RF del documento oficial quedan cubiertos por al menos una historia:

| RF | HU | RF | HU | RF | HU |
|---|---|---|---|---|---|
| RF-01 | HU-06 | RF-21 | HU-55 | RF-41 | HU-26, HU-29 |
| RF-02 | HU-08 | RF-22 | HU-25 | RF-42 | HU-21 |
| RF-03 | HU-07, HU-10 | RF-23 | HU-30 | RF-43 | HU-32 |
| RF-04 | HU-20, HU-22 | RF-24 | HU-30 (nativa) o HU-70 | RF-44 | HU-27, HU-49 |
| RF-05 | HU-24 | RF-25 | HU-31 | RF-45 | HU-19 |
| RF-06 | HU-25 | RF-26 | HU-12, HU-14, HU-15 | RF-46 | HU-69 |
| RF-07 | HU-29 | RF-27 | HU-46 | RF-47 | HU-39 |
| RF-08 | HU-28, HU-36 | RF-28 | HU-34, HU-35 | RF-48 | HU-51 |
| RF-09 | HU-36, HU-61 | RF-29 | HU-37 | RF-49 | HU-04, HU-24 |
| RF-10 | HU-58 | RF-30 | HU-38, HU-54, HU-56, HU-57 | RF-50 | HU-16, HU-69 |
| RF-11 | HU-60, HU-61 | RF-31 | HU-62 | RF-51 | HU-67 |
| RF-12 | HU-59 | RF-32 | HU-63 | RF-52 | HU-05, HU-68 |
| RF-13 | HU-31 | RF-33 | HU-53 | RF-53 | HU-65 |
| RF-14 | HU-17, HU-69 | RF-34 | HU-18 | RF-54 | HU-66 |
| RF-15 | HU-26, HU-34 | RF-35 | HU-33 | RF-55 | HU-41 |
| RF-16 | HU-44 | RF-36 | HU-47 | RF-56 | HU-42 |
| RF-17 | HU-45 | RF-37 | HU-46 | RF-57 | HU-13 |
| RF-18 | HU-12, HU-40 | RF-38 | HU-11 | RF-58 | HU-50, HU-52 |
| RF-19 | HU-48 | RF-39 | HU-64 | RF-59 | HU-43 |
| RF-20 | HU-51 | RF-40 | HU-09 | | |

Los RNF se verifican como criterios transversales: RNF-01 y RNF-03 en las pruebas de carga de S7; RNF-02 en HU-24; RNF-04 en HU-03, HU-07 y HU-10; RNF-05 en el modelo relacional del SAD; RNF-09 en HU-05; RNF-11 en HU-36; RNF-12 en HU-08 y HU-26; RNF-13 en HU-09 y HU-59; RNF-14 en HU-17 y HU-37; RNF-15 en los adaptadores de ms05, ms03, ms08 y ms11; RNF-16 en HU-01 y HU-02.

---

## 3. Detalle de historias

### EP-01 · Plataforma y despliegue *(habilitadora)*

#### HU-01 · VPS pública con Docker Compose, dominio y TLS
*Como equipo, queremos un servidor público con los contenedores base, para que cualquier incremento quede accesible en la web desde el primer sprint.*
`RT-01 RNF-10 RNF-16` · **Must** · 5 pts · S2 · inf04, inf01
- CA1: la URL pública responde por HTTPS con un certificado válido.
- CA2: `docker compose up` levanta PostgreSQL, los dos Redis, RabbitMQ y Nginx, con las redes `edge`, `backend` y `datos`.
- CA3: los datos de PostgreSQL y RabbitMQ sobreviven a un reinicio del servidor.

#### HU-02 · Repositorio, CI de calidad y despliegue automático
*Como equipo, queremos que cada cambio pase por revisión, pruebas y análisis antes de desplegarse solo, para cumplir el DoD sin trabajo manual.*
`DoD §2.1–2.3 RNF-16` · **Must** · 5 pts · S2 · inf04
- CA1: `main` está protegida: solo entra código por PR aprobado por otra persona.
- CA2: el pipeline compila, ejecuta las pruebas, mide la cobertura (falla por debajo del 80 %) y corre SonarQube (o SonarCloud).
- CA3: un merge a `main` construye las imágenes y las despliega en la VPS; un despliegue fallido no tumba la versión que está corriendo.
- CA4: un escaneo de secretos rechaza llaves de Alpaca, Stripe o tokens en el código.

#### HU-03 · Gateway con enrutamiento y validación de JWT
*Como equipo, queremos un punto único de entrada, para enrutar `/api/*` a cada servicio y rechazar peticiones sin un token válido.*
`RF-03 RNF-04 RNF-10` · CU-01 · **Must** · 3 pts · Inc 1 · inf01
- CA1: `/api/<recurso>` llega al ms# del catálogo; `/interno/*` no es accesible desde fuera.
- CA2: una petición con un token inválido, vencido o revocado recibe 401 (mecanismo según la corrección 1 del CLAUDE.md: `auth_request`, OpenResty o JWKS por servicio).
- CA3: existe rate limit por IP en `/api/auth/*`.

#### HU-04 · Bus de eventos RabbitMQ con outbox
*Como equipo, queremos publicar eventos de forma confiable, para que ningún cambio de estado quede sin su evento.*
`RF-49 RNF-12` · **Must** · 5 pts · Inc 1 · inf02
- CA1: existen los vhosts `/critico` y `/soporte`, el exchange `acciones.eventos`, el Shovel entre vhosts y una cola con DLQ por cada consumidor.
- CA2: si se detiene RabbitMQ, los eventos esperan en la tabla `outbox` y se publican al volver.
- CA3: hay una librería o plantilla de outbox e inbox reutilizable por los servicios.

#### HU-05 · Logs centralizados con alarmas
*Como administrador, quiero que los logs técnicos de todos los servicios lleguen a un solo lugar y generen alarmas, para detectar fallos y accesos sospechosos.*
`RF-52 RNF-09` · CU-29 · **Must** · 5 pts · Inc 4 · inf03, ms14, db06, db07, db15
- CA1: cada servicio escribe un archivo diario que llega a Loki y queda consultable.
- CA2: los logs normalizados quedan indexados en Elasticsearch (`logs-*`).
- CA3: accesos no autorizados repetidos, ráfagas de errores 5xx o respuestas de más de 2 s generan `AlarmaTecnica` y una notificación al administrador.
- CA4: si el servicio de logs no responde, los eventos se conservan en el archivo local y se reenvían.

#### HU-68 · Panel de alarmas técnicas
*Como administrador, quiero ver, atender y cerrar las alarmas técnicas, para dejar registro de cómo se resolvió cada una.*
`RF-52` · CU-29 · **Should** · 3 pts · — · ms14, ms08
- CA1: el panel lista las alarmas con severidad, estado y los logs relacionados.
- CA2: el administrador registra la acción tomada y la marca como resuelta.
- CA3: las alarmas repetidas se agrupan.

### EP-02 · Identidad y acceso

#### HU-06 · Registro de usuario
*Como visitante, quiero registrarme con mis datos, intereses, perfil bursátil y canal MFA, para operar en la plataforma con un dashboard ajustado a mí.*
`RF-01 RNF-10` · CU-08 · **Must** · 5 pts · Inc 1 · ms01
- CA1: con datos válidos (incluidos los que exige el broker) y un correo nuevo, se crea el usuario con rol inversionista y se publica `UsuarioRegistrado`.
- CA2: el correo o teléfono se verifica con un código antes de activar la cuenta.
- CA3: un correo duplicado o datos incompletos se rechazan con un mensaje claro.
- CA4: la contraseña se guarda con hash; ni la contraseña ni el código aparecen en los logs.

#### HU-07 · Inicio de sesión
*Como usuario registrado, quiero iniciar sesión, para acceder a mi cuenta.*
`RF-03 RNF-04` · CU-01 · **Must** · 3 pts · Inc 1 · ms01
- CA1: con credenciales correctas se pasa al segundo factor (HU-10); los tokens solo se entregan tras validarlo.
- CA2: con credenciales incorrectas se muestra un error genérico y se suma un intento fallido.
- CA3: un usuario inactivo no entra; uno en *Operaciones Restringidas* entra, pero no opera.

#### HU-08 · Cuenta en Alpaca automática
*Como inversionista recién registrado, quiero que se me cree una cuenta en el broker, para poder fondearla y operar.*
`RF-02 RNF-12` · CU-08 · **Must** · 5 pts · Inc 1 · ms05
- CA1: al recibir `UsuarioRegistrado`, ms05 crea la cuenta en el sandbox de la Broker API y guarda el mapeo usuario ↔ cuenta.
- CA2: si Alpaca falla, el usuario queda *Pendiente de cuenta en custodio*, sin poder operar, y la creación se reintenta con backoff exponencial.
- CA3: si Alpaca rechaza los datos de identificación, el usuario puede corregirlos.
- CA4: al terminar se publica `CuentaBrokerCreada`.

#### HU-09 · Usuarios internos, roles y estado
*Como administrador, quiero crear usuarios internos, asignar roles y cambiar su estado, para habilitar a comisionistas, oficiales, directivos y otros administradores.*
`RF-40 RNF-13` · CU-26 · **Must** · 3 pts · Inc 1 · ms01
- CA1: el administrador crea, activa, desactiva o cambia el rol de un usuario interno; el cambio se refleja en el siguiente token.
- CA2: los endpoints de cada rol rechazan a quien no lo tiene (403) y el intento queda registrado.
- CA3: no se puede desactivar al último administrador. Para comisionistas se registra la certificación.

#### HU-10 · Segundo factor (MFA) por correo o SMS
*Como usuario de cualquier rol, quiero recibir un código al iniciar sesión, para que nadie entre a mi cuenta solo con mi contraseña.*
`RF-03 RNF-04 RNF-10` · CU-01 · **Must** · 5 pts · **Inc 1** · ms01, ms08
- CA1: después de la contraseña, ms01 genera un código de un solo uso y lo envía por el canal preferido (endpoint interno síncrono de ms08, nunca por el bus).
- CA2: el código vence según un tiempo parametrizable; tras tres intentos fallidos se bloquea la sesión temporalmente.
- CA3: el reenvío se permite después de 60 s o por el canal alterno.
- CA4: el mismo mecanismo queda disponible para las operaciones sensibles (retiro de fondos, orden grande, cambio de canal).

#### HU-11 · Recuperación de contraseña y cierre de sesión
*Como usuario, quiero recuperar mi contraseña y cerrar sesión, para no perder el acceso ni dejar sesiones abiertas.*
`RF-38` · CU-24 · **Should** · 3 pts · — · ms01, ms08
- CA1: la recuperación envía un enlace de un solo uso y vigencia limitada, sin revelar si el correo existe, y exige un OTP.
- CA2: al cambiar la contraseña se invalidan las sesiones activas.
- CA3: después del logout, el token anterior recibe 401 en el gateway.

### EP-03 · Perfil y preferencias

#### HU-12 · Preferencias de notificación
*Como usuario, quiero elegir qué eventos me notifican y por qué canal, para recibir solo lo que me importa.*
`RF-18 RF-26` · CU-14 · **Must** · 3 pts · Inc 3 · ms01, ms08
- CA1: el usuario activa o desactiva cada evento (órdenes, apertura y cierre, saldo, resumen diario, alertas) y canal (correo o SMS).
- CA2: el cambio se publica (`PreferenciasActualizadas`) y ms08 lo aplica en el siguiente envío.
- CA3: cambiar el canal MFA exige verificar un OTP en el canal nuevo.

#### HU-13 · Edición de datos personales e intereses
*Como usuario, quiero editar mis datos e intereses, para mantener mi perfil y mi dashboard al día.*
`RF-57` · CU-34 · **Should** · 3 pts · — · ms01, ms05
- CA1: los cambios se guardan con la versión anterior y el dashboard refleja los nuevos intereses.
- CA2: si cambia un dato que exige el broker, se actualiza en Alpaca; si Alpaca lo rechaza, no se aplica.
- CA3: un cambio de correo o teléfono se verifica con OTP y se avisa por el canal anterior.
- CA4 *(14-nov, AUD-232)*: todo usuario tiene desde su creación un avatar circular con un color propio derivado de su UUID; la foto no se pide en el registro.
- CA5 *(14-nov, AUD-232)*: el usuario sube o quita su foto (PNG, JPG/JPEG o WebP); se guarda solo el círculo que se muestra, en PNG con fondo transparente y conservando la transparencia del original.
- CA6 *(14-nov, AUD-232)*: la foto del comisionista la ven sus clientes (y el catálogo de comisionistas); la del cliente, solo su comisionista con asociación vigente y el administrador.

#### HU-14 · Preferencias de operaciones
*Como usuario, quiero definir mi tipo de orden por defecto, mi límite diario y el umbral de autorización doble, para operar a mi manera.*
`RF-26` · CU-14 · **Should** · 2 pts · — · ms01
- CA1: el formulario de orden aparece con el tipo por defecto elegido.
- CA2: los valores quedan disponibles para HU-32; los valores fuera de rango se rechazan.

#### HU-15 · Preferencias de visualización del portafolio
*Como usuario, quiero elegir cómo se ve mi portafolio, para leerlo más rápido.*
`RF-26` · CU-14 · **Could** · 2 pts · — · ms01
- CA1: se puede elegir entre gráfico o lista, el orden predeterminado y ocultar los activos de menor peso.

### EP-04 · Mercados y horarios

#### HU-16 · Mercados, acciones y estado abierto/cerrado
*Como inversionista, quiero ver los mercados y las acciones habilitadas con su estado, para saber qué y cuándo puedo operar.*
`RF-50 RNF-14` · CU-13 · **Must** · 3 pts · Inc 1 · ms02
- CA1: se listan los mercados del alcance acordado con su zona horaria, horario y estado actual (NYSE y NASDAQ de 9:30 a 16:00 ET).
- CA2: cada acción muestra su código, nombre, sector, precio, volumen y capitalización.
- CA3: el estado cambia correctamente en la hora de apertura y de cierre, incluido el horario de verano.

#### HU-17 · Administrar horarios, feriados y contingencias
*Como administrador, quiero modificar el horario de un mercado y registrar feriados o contingencias, para que las órdenes se procesen correctamente.*
`RF-14 RNF-14` · CU-05 · **Must** · 3 pts · Inc 4 · ms02
- CA1: el cambio se aplica desde el panel, sin desplegar, y reprograma la apertura y el cierre.
- CA2: se rechazan las ventanas inválidas (cierre antes de la apertura o solapadas).
- CA3: se publica `HorarioMercadoCambiado` y el cambio queda auditado.

#### HU-18 · Órdenes *En Revisión* y su resolución
*Como usuario con órdenes en un mercado, quiero enterarme si cambia su horario y decidir qué pasa con mis órdenes, para no operar en condiciones que no elegí.*
`RF-34` · CU-05 · **Must** · 5 pts · Inc 4 · ms04, ms08
- CA1: las órdenes pendientes afectadas pasan a *En Revisión* y los usuarios con posiciones, órdenes o suscripción en ese mercado reciben el aviso.
- CA2: si la orden sigue siendo ejecutable vuelve a *Pendiente*; si el mercado no operará, el usuario confirma el re-encolamiento o la cancela.
- CA3: sin respuesta antes del vencimiento, la orden pasa a *Expirada* y se liberan las reservas.

#### HU-19 · Aviso de apertura y cierre de mercados
*Como usuario, quiero que me avisen cuando abre o cierra un mercado, para operar a tiempo.*
`RF-45` · CU-13 · **Should** · 2 pts · — · ms02, ms08
- CA1: `MercadoAbierto` y `MercadoCerrado` se publican una sola vez y llegan a quien activó esa preferencia o tiene operaciones en el mercado.

#### HU-69 · Bolsas fuera de EE. UU. y divisas
*Como inversionista, quiero operar en LSE, TSE y ASX con mi saldo en USD, para diversificar fuera de EE. UU.*
`RF-14 RF-46 RF-50` · CU-05 · **Neg.** · 8 pts · — · ms02, ms03, ms05, ms06
- Depende de PV-01: Alpaca solo cubre EE. UU. Requiere otro broker (por ejemplo Saxo, con OAuth), otro proveedor de datos y conversión de divisas.
- Alternativa que RF-46 permite: restringir la operación a activos en USD y mostrar LSE, TSE y ASX solo con sus horarios. En ese caso la historia baja a ~2 pts dentro de HU-16.

### EP-05 · Datos de mercado y dashboard

#### HU-20 · Cotización de una acción
*Como inversionista, quiero ver el último precio, el bid, el ask y el spread de una acción, para decidir si compro o vendo.*
`RF-04 RNF-12` · CU-02 · **Must** · 3 pts · Inc 1 · ms03
- CA1: la cotización proviene del proveedor de datos (ext) y se sirve desde caché (db04).
- CA2: se muestran el volumen y la capitalización.
- CA3: si el proveedor no responde, se muestra el último dato con su hora y un aviso de antigüedad.

#### HU-21 · Histórico y estadísticas del activo
*Como inversionista, quiero ver el gráfico histórico de una acción, para analizar su comportamiento.*
`RF-42` · CU-27 · **Must** · 3 pts · **Inc 3** · ms03
- CA1: se puede elegir el periodo y se muestran velas con máximo, mínimo y volumen.
- CA2: si el proveedor no responde, se muestran los datos en caché con aviso de antigüedad.

#### HU-22 · Dashboard inicial según intereses
*Como trader principiante, quiero un dashboard con las acciones de los sectores que me interesan, para identificar oportunidades sin buscarlas.*
`RF-04` · **Must** · 3 pts · Inc 1 · ms03
- CA1: al entrar se muestran las acciones de los sectores de interés con precio, variación y estado del mercado.
- CA2: los precios se refrescan al menos cada 15 s.

#### HU-23 · Precios en tiempo real (WebSocket)
*Como trader, quiero ver los precios moverse en tiempo real, para reaccionar sin recargar la página.*
`RF-04` · CU-15 · **Should** · 5 pts · — · ms13, ms03
- CA1: el navegador recibe ticks por `/ws` solo de los tickers que está viendo.
- CA2: el socket solo se abre con un JWT válido y se cierra si el token se revoca.

### EP-06 · Órdenes de compra y venta

#### HU-24 · Comprar con orden Market o Limit
*Como inversionista, quiero comprar acciones al precio de mercado o a un precio límite, para aprovechar una oportunidad.*
`RF-05 RF-49 RNF-02 RNF-11` · CU-02 · **Must** · 8 pts · Inc 2 · ms04, ms06, ms05
- CA1: si el usuario está restringido o el saldo no alcanza para el total más la comisión, la orden se rechaza antes de reservar.
- CA2: si alcanza, se crea *Pendiente* con clave de idempotencia, se reserva el saldo y llega a Alpaca con `client_order_id` igual al ID interno; un reintento no la duplica.
- CA3: una orden Market se confirma al usuario en menos de 5 s.
- CA4: una Limit de compra de 10 MSFT a $330 no se ejecuta por encima de $330.
- CA5: con el mercado cerrado, no se envía (ver HU-31).

#### HU-25 · Vender con orden Market o Limit
*Como inversionista, quiero vender parte o la totalidad de mis acciones, para tomar ganancias o cortar pérdidas.*
`RF-06 RF-22` · CU-10 · **Must** · 5 pts · Inc 2 · ms04, ms06
- CA1: se rechaza vender más acciones de las disponibles o vender teniendo 0 (sin venta en corto), y se informa el máximo vendible.
- CA2: las acciones se reservan al crear la orden.
- CA3: vender 3 de 5 TSLA a $280 deja 2 TSLA y acredita $840 menos la comisión.

#### HU-26 · Resultado del broker y ejecución parcial
*Como inversionista, quiero que mi orden se actualice cuando el mercado la ejecute total o parcialmente, o la rechace, para saber qué pasó con mi dinero.*
`RF-15 RF-41 RNF-12` · CU-02, CU-10 · **Must** · 5 pts · Inc 2 · ms05, ms04, ms06
- CA1: una ejecución total publica `OrdenEjecutada`; ms06 liquida al precio real y actualiza la posición y el precio promedio, y ms04 pasa la orden a *Ejecutada*.
- CA2: una ejecución parcial liquida lo ejecutado y mantiene la reserva del remanente; la orden sigue *En Ejecución*.
- CA3: un rechazo o fallo publica `OrdenRechazada` (u `OrdenFallida`) y libera la reserva (compensación de la saga).
- CA4: un evento repetido no liquida dos veces (inbox).

#### HU-27 · Historial de órdenes y estados
*Como inversionista, quiero ver mis órdenes y cada cambio de estado, para tener claridad sobre mis operaciones.*
`RF-44` · CU-16 · **Must** · 5 pts · **Inc 3** · ms04
- CA1: el historial se puede filtrar por estado, activo y fechas, y las órdenes activas aparecen aparte.
- CA2: cada transición muestra el estado, el actor, la fecha y hora, y el motivo, con los 11 estados del modelo (§6 del documento oficial).

#### HU-28 · Previsualizar total y comisión
*Como inversionista, quiero ver el total y la comisión antes de confirmar, para no llevarme sorpresas.*
`RF-08` · CU-02, CU-10 · **Must** · 3 pts · **Inc 2** · ms04, ms06
- CA1: 10 AAPL a $175 muestra un total de $1 750, una comisión de $35 y un débito de $1 785.
- CA2: la orden solo se crea tras la confirmación explícita; si el precio de una Market varió más de la tolerancia, se pide reconfirmar.
- CA3: si el usuario tiene comisionista, se muestra la división 60/40.

#### HU-29 · Cancelar una orden o su remanente
*Como inversionista, quiero cancelar una orden que aún no se ejecuta, o lo que falta de una parcial, para reaccionar a un cambio del mercado.*
`RF-07 RF-41` · CU-03 · **Must** · 5 pts · Inc 3 · ms04, ms05, ms06
- CA1: una orden *Pendiente* (incluida la encolada) o *Enviada* pasa a *Cancelada* y libera los fondos o acciones reservados.
- CA2: en una ejecución parcial se cancela solo el remanente; la comisión se cobra sobre lo ejecutado.
- CA3: si ya se ejecutó, la cancelación se rechaza y la orden se actualiza a *Ejecutada*; si el broker no responde, se reintenta.
- CA4: el usuario recibe la notificación de la cancelación.

#### HU-30 · Órdenes Stop Loss y Take Profit
*Como trader, quiero definir sobre una posición una venta que se active sola a un precio de pérdida máxima o de ganancia objetivo, para proteger mi inversión sin vigilar el mercado.*
`RF-23 RF-24` · CU-11 · **Must** · 5 pts · Inc 3 · ms04, ms05
- CA1: el Stop Loss debe estar por debajo y el Take Profit por encima del precio actual; si no, se rechaza e indica el rango válido.
- CA2: se reservan las acciones y la orden se envía a Alpaca como orden nativa (DT-04); queda *Pendiente* hasta que el broker la ejecuta.
- CA3: si se decide el disparo interno (HU-70), esta historia solo registra la condición.

#### HU-31 · Encolar fuera de horario y procesar en la apertura
*Como inversionista, quiero dejar una orden lista con el mercado cerrado, para que se procese en la siguiente apertura.*
`RF-13 RF-25` · CU-13 · **Must** · 5 pts · Inc 3 · ms04, ms02
- CA1: con el mercado cerrado, el sistema pide confirmar el encolado e informa la próxima apertura; la confirmación queda en la trazabilidad.
- CA2: la orden queda *Pendiente* con marca de encolamiento en db01 y se libera al recibir `MercadoAbierto`, en orden de llegada.
- CA3: en la apertura se revalida cada orden: restringido → *Detenida*; sin saldo o posición → *Rechazada*; vencida → *Expirada*.

#### HU-32 · Límite diario y autorización doble
*Como usuario prudente, quiero un tope diario de operaciones y una confirmación adicional para órdenes grandes, para protegerme de errores.*
`RF-43` · CU-02, CU-14 · **Should** · 5 pts · — · ms04, ms01
- CA1: al alcanzar el límite diario, las nuevas órdenes se rechazan con el motivo.
- CA2: una orden sobre el umbral exige un OTP antes de crearse.

#### HU-70 · Disparo interno de órdenes condicionales
*Como sistema, quiero vigilar los precios y disparar las órdenes Limit, Stop Loss y Take Profit, para revalidar al usuario y sus reservas justo antes de enviarlas.*
`RF-24` · CU-12 · **Neg.** · 5 pts · — · ms04, ms03 (o servicio nuevo)
- Contradice DT-04 (órdenes nativas en Alpaca). Solo entra si se decide que la revalidación de CU-12 (paso 3) es obligatoria; en ese caso hay que asignar el motor de disparo a un ms#.

### EP-07 · Portafolio, fondos y comisiones

#### HU-33 · Depósito y retiro de fondos
*Como inversionista, quiero depositar y retirar dinero de mi cuenta de custodio, para poder comprar y disponer de mis ganancias.*
`RF-35` · CU-22 · **Must** · 5 pts · Inc 2 · ms06, ms05
- CA1: el depósito y el retiro se solicitan a Alpaca (sandbox) y exigen un OTP.
- CA2: el saldo y el libro de movimientos solo cambian tras la confirmación del broker; si falla, no se modifica el saldo.
- CA3: un retiro no puede superar el saldo disponible (sin reservas) y se bloquea si el usuario está restringido.

#### HU-34 · Ver el portafolio
*Como inversionista, quiero ver mis posiciones con su valor actual y su ganancia o pérdida, para decidir si vendo.*
`RF-15 RF-28` · CU-16 · **Must** · 5 pts · Inc 2 · ms06
- CA1: cada posición muestra la cantidad, el precio promedio de compra, el valor actual, la G/P y su porcentaje.
- CA2: tras una ejecución, el portafolio se actualiza sin intervención del usuario.
- CA3: si no hay cotización, se usa el último precio conocido con su hora.

#### HU-35 · Saldo y movimientos con desglose
*Como inversionista, quiero ver mi saldo y cada transacción desglosada, para verificar cuánto pagué de comisión.*
`RF-28` · CU-16 · **Must** · 3 pts · Inc 2 · ms06
- CA1: se muestran el saldo disponible, el reservado y el total.
- CA2: cada transacción muestra el valor, la comisión de Acciones UD y la del comisionista (si aplica), y se filtra por periodo, activo o tipo.

#### HU-36 · Cálculo de la comisión
*Como Acciones UD, quiero cobrar la comisión correcta en cada transacción, para que los ingresos sean exactos y transparentes.*
`RF-08 RF-09 RNF-11` · CU-02 · **Must** · 3 pts · Inc 2 · ms06
- CA1: se cumplen los ejemplos del enunciado: $1 750 → $35; con comisionista, $21 / $14.
- CA2: el redondeo es a 2 decimales con tipo decimal exacto, con una única regla en todo el sistema.
- CA3: el porcentaje y el reparto se leen de la versión vigente al confirmar la orden.

#### HU-37 · Parametrizar comisiones (administrador)
*Como administrador, quiero cambiar el porcentaje (por mercado) y el reparto con el comisionista con fecha de vigencia, para ajustar el modelo de ingresos sin desplegar.*
`RF-29 RNF-14` · CU-17 · **Should** · 3 pts · — · ms06
- CA1: se rechazan porcentajes fuera de rango y repartos que no suman 100 %.
- CA2: el cambio queda versionado y solo aplica a órdenes futuras.

#### HU-38 · Ganancias y pérdidas por periodo
*Como inversionista, quiero ver mis ganancias y pérdidas realizadas y no realizadas en un periodo, para medir mi desempeño.*
`RF-30` · CU-18 · **Should** · 3 pts · — · ms06, ms10
- CA1: con un rango de fechas, muestra la G/P realizada (ventas) y la no realizada (posiciones abiertas).

#### HU-39 · Conciliación con el broker
*Como administrador, quiero comparar saldos y posiciones internas con las de Alpaca, para detectar diferencias.*
`RF-47` · CU-28 · **Could** · 3 pts · — · ms06, ms05
- CA1: un proceso periódico reporta las diferencias y alerta al administrador y al oficial.
- CA2: los ajustes requieren aprobación del administrador y quedan auditados.

### EP-08 · Notificaciones

#### HU-40 · Notificación de toda operación
*Como usuario, quiero recibir una notificación de cada operación por mis canales, para estar siempre informado.*
`RF-18 RNF-12` · CU-02 · **Must** · 5 pts · Inc 3 · ms08
- CA1: la creación, ejecución, rechazo y cancelación de órdenes, y los cambios de saldo, generan un mensaje por los canales del perfil (correo o SMS).
- CA2: si el proveedor falla, se reintenta y se usa el canal alterno; tras N intentos el mensaje va a la DLQ, sin afectar las órdenes.
- CA3: el mensaje de compra incluye el detalle de la transacción (escenario 2).

#### HU-41 · Alertas de fluctuaciones significativas
*Como usuario con posiciones u órdenes en un activo, quiero que me avisen si su precio se mueve fuerte, para reaccionar.*
`RF-55` · CU-32 · **Should** · 3 pts · — · ms07, ms08, ms03
- CA1: una variación mayor al umbral parametrizable en la ventana definida avisa a los usuarios afectados que no desactivaron este aviso.
- CA2: la alerta no se repite durante el periodo de espera.

#### HU-42 · Resumen diario de operaciones
*Como usuario, quiero un resumen diario de mis operaciones, para revisarlas de un vistazo.*
`RF-56` · CU-33 · **Could** · 3 pts · — · ms10, ms08
- CA1: después del cierre se envía, solo a quien lo activó y tuvo operaciones, con órdenes, ejecuciones, comisiones y saldo final.
- CA2: el resumen queda guardado como dato consolidado para reportes.

#### HU-43 · Panel de notificaciones
*Como usuario, quiero ver las notificaciones que me enviaron y su estado, para consultarlas después; como administrador u oficial, quiero ver las de todos.*
`RF-59` · CU-36 · **Could** · 3 pts · — · ms08
- CA1: se listan con fecha, canal, tipo, destinatario, evento de origen y estado (enviada, entregada, fallida o sin confirmación), con filtros.
- CA2: el administrador puede reenviar una notificación fallida.

### EP-09 · Premium: suscripción, watchlist y alertas

#### HU-44 · Suscribirse a premium con Stripe
*Como usuario, quiero pagar la suscripción premium, en el registro o desde el perfil, para acceder a watchlist y alertas.*
`RF-16` · CU-07 · **Must** · 5 pts · Inc 4 · ms11, ms01
- CA1: el usuario elige el plan mensual (USD 12) o el anual (USD 120) y paga con Stripe en modo de prueba.
- CA2: el webhook firmado activa la suscripción (estado, no rol), registra la factura y publica `SuscripcionActivada`; las funciones premium se habilitan.
- CA3: un webhook repetido no duplica la suscripción; un pago rechazado mantiene el estado estándar.

#### HU-45 · Watchlist
*Como usuario premium, quiero agregar y quitar acciones de mi watchlist, para seguirlas de cerca.*
`RF-17` · CU-15 · **Must** · 2 pts · Inc 4 · ms07
- CA1: la watchlist muestra la cotización de cada activo; no admite duplicados ni activos no habilitados.
- CA2: un usuario no premium recibe 403 y la invitación a suscribirse.

#### HU-46 · Alertas de precio
*Como trader, quiero que me avisen cuando una acción baje o suba a un precio objetivo, para no vigilar el mercado todo el día.*
`RF-27 RF-37` · CU-15 · **Must** · 5 pts · Inc 4 · ms07, ms08
- CA1: el usuario crea una alerta con activo, dirección y umbral.
- CA2: al cruzarse el umbral, recibe una notificación por su canal en menos de 1 minuto, una sola vez, y la alerta queda disparada.
- CA3: la evaluación no recorre todas las reglas en cada tick (índice ZSET en db05).

#### HU-47 · Gestionar la suscripción
*Como usuario premium, quiero cambiar de plan o cancelar, para pagar solo lo que uso.*
`RF-36` · CU-07 · **Should** · 3 pts · — · ms11
- CA1: el usuario ve su plan, la próxima renovación y el estado, y puede cambiar de plan o cancelar al final del periodo pagado.
- CA2: tras agotar los reintentos de pago de Stripe, la cuenta se degrada a estándar, se desactivan las funciones premium (conservando los datos) y se notifica.

### EP-10 · Auditoría y cumplimiento

#### HU-48 · Registro inmutable de operaciones
*Como oficial de cumplimiento, quiero que toda operación quede registrada sin posibilidad de alterarla, para garantizar el no repudio.*
`RF-19 RNF-07` · **Must** · 5 pts · Inc 3 · ms09
- CA1: todos los eventos de negocio quedan en Elasticsearch (`auditoria-*`) en modo append-only.
- CA2: cada registro incluye el hash del anterior, y existe un endpoint que verifica la cadena.

#### HU-49 · Trazabilidad completa de una orden
*Como oficial, inversionista o comisionista, quiero ver la historia completa de una orden, para resolver disputas.*
`RF-44 RNF-13` · CU-23 · **Must** · 3 pts · Inc 4 · ms09
- CA1: la traza muestra quién la creó, validó y firmó, la confirmación de encolamiento, el envío, cada estado, las ejecuciones, las comisiones y las condiciones de mercado.
- CA2: cada rol solo ve las órdenes permitidas; el intento denegado queda registrado.
- CA3: la evidencia se exporta en un formato verificable; si el clúster no responde, la traza se arma con la fuente transaccional y se marca como parcial.

#### HU-50 · Filtros del módulo de auditoría
*Como oficial de cumplimiento, quiero filtrar las transacciones, para revisar casos sospechosos.*
`RF-58 RNF-13` · CU-35 · **Must** · 3 pts · Inc 4 · ms09
- CA1: se puede filtrar por usuario, periodo (por ejemplo, 30 días), activo, volumen, estado de la orden y comisionista.
- CA2: el resultado muestra fechas y horas, activos, volúmenes, precios, confirmaciones y estados.
- CA3: solo el rol oficial accede.

#### HU-51 · Volumen anómalo, restricción y bloqueo
*Como área de cumplimiento, quiero que el sistema detecte volúmenes anómalos y restrinja al usuario, para proteger el mercado.*
`RF-20 RF-48 RNF-14` · CU-06 · **Must** · 5 pts · Inc 4 · ms09, ms01, ms04
- CA1: la regla de volumen atípico usa un umbral parametrizable y se implementa como plugin (microkernel), para sumar reglas después.
- CA2: al detectar una anomalía se publican `AnomaliaDetectada` y `UsuarioRestringido`; el usuario pasa a *Operaciones Restringidas*, sus órdenes nuevas se rechazan y las pendientes pasan a *Detenida*.
- CA3: el oficial recibe una alerta y también puede restringir manualmente.

#### HU-52 · Reporte de auditoría
*Como oficial, quiero un reporte con el resumen del usuario frente al promedio de la plataforma, para compartirlo con cumplimiento.*
`RF-58` · CU-35 · **Should** · 5 pts · — · ms09
- CA1: el reporte incluye el resumen de actividad, la comparación con el promedio y las operaciones anómalas, y se exporta en PDF o CSV.
- CA2: queda registrado quién lo generó y cuándo.

#### HU-53 · Levantar una restricción
*Como oficial, quiero cerrar una investigación y levantar la restricción, para que el usuario vuelva a operar.*
`RF-33` · CU-21 · **Should** · 3 pts · — · ms09, ms01, ms04
- CA1: el oficial registra la justificación y decide si las órdenes *Detenidas* se reanudan (*Pendiente*) o se cancelan (liberando reservas).
- CA2: se publica `RestriccionLevantada`, el usuario vuelve a *Activo* y recibe el aviso.

#### HU-67 · Detección de spoofing y wash trading
*Como área de cumplimiento, quiero detectar patrones de manipulación, para alertar al oficial.*
`RF-51` · CU-06 · **Could** · 3 pts · — · ms09
- CA1: spoofing (muchas órdenes colocadas y canceladas en poco tiempo) y wash trading (compra y venta del mismo activo por el mismo usuario en un periodo corto) se agregan como plugins de HU-51.

### EP-11 · Reportes y analítica

#### HU-54 · Reporte del usuario
*Como inversionista, quiero un reporte de un periodo con ganancias y pérdidas, activos, transacciones y comisiones, para entender mis resultados.*
`RF-30` · CU-18 · **Must** · 5 pts · Inc 4 · ms10
- CA1: el reporte se genera bajo demanda con periodo y filtros, y se descarga en PDF o CSV.
- CA2: indica hasta qué momento están actualizados los datos; un reporte voluminoso se genera en segundo plano y se notifica.

#### HU-55 · Dashboard ejecutivo de la junta
*Como miembro de la junta, quiero un dashboard con las métricas del negocio, para evaluar la salud de la empresa.*
`RF-21` · CU-09 · **Must** · 5 pts · Inc 4 · ms10
- CA1: muestra usuarios activos y registrados, volumen y número de transacciones, comisiones por fuente y mercado, crecimiento por interés y segmentación por tipo de inversionista.
- CA2: solo el rol junta accede; el intento denegado queda registrado.

#### HU-56 · Reporte del comisionista
*Como comisionista, quiero un reporte del portafolio de cada cliente y de mis comisiones, para hacer seguimiento.*
`RF-30 RF-12` · CU-18 · **Neg.** · 3 pts · — · ms10, ms06
- CA1: solo incluye clientes asociados al comisionista. Depende de EP-12.

#### HU-57 · Reporte mensual automático
*Como inversionista, quiero recibir mi reporte cada mes si lo pedí, para no tener que generarlo.*
`RF-30` · CU-18 · **Could** · 3 pts · — · ms10, ms08
- CA1: el planificador genera el reporte mensual para quien lo activó y lo notifica.

### EP-12 · Asesoría con comisionistas

> El documento oficial pone el escenario 6 completo en alcance (ms12 deja de ser condicional en los requerimientos). Su corte se negocia con el cliente: ver las opciones en [priorizacion-alcance.md](../planeacion/priorizacion-alcance.md). **Núcleo mínimo propuesto:** HU-58, HU-59, HU-61 y HU-62 (16 pts).

#### HU-58 · Elegir un comisionista
*Como inversionista, quiero seleccionar un comisionista certificado al registrarme o desde mi perfil, para recibir asesoría.*
`RF-10` · CU-08 · **Neg.** · 3 pts · — · ms12
- CA1: se listan los comisionistas certificados; al elegir uno, se crea la asociación (`AsociacionCreada`).

#### HU-59 · El comisionista ve solo a sus clientes
*Como comisionista, quiero ver el portafolio, el saldo y las órdenes de mis clientes, para asesorarlos.*
`RF-12 RNF-13` · CU-16 · **Neg.** · 3 pts · — · ms12
- CA1: pedir datos de un usuario que no es cliente devuelve 403 y queda registrado (prueba automatizada).

#### HU-60 · Propuesta del comisionista y aprobación con un clic
*Como comisionista, quiero proponer una o varias órdenes a mi cliente, para que las apruebe con un clic.*
`RF-11` · CU-04 · **Neg.** · 5 pts · — · ms12, ms08
- CA1: el sistema valida fondos y mercado y muestra el desglose con la división 60/40.
- CA2: el cliente ve la propuesta en su panel y la aprueba o rechaza; sin respuesta en el plazo, expira.

#### HU-61 · Firma de órdenes y comisión dividida
*Como comisionista, quiero firmar las órdenes aprobadas, para que lleguen al mercado bajo mi responsabilidad.*
`RF-09 RF-11` · CU-04 · **Neg.** · 5 pts · — · ms12, ms04, ms06
- CA1: la orden pasa a *Firmada por Comisionista* y luego a *Enviada* (`OrdenFirmada`); se registra quién propuso, aprobó y firmó.
- CA2: al ejecutarse, la comisión se divide 60/40 y se notifica al cliente.

#### HU-62 · Revisión y firma de la orden del cliente
*Como comisionista, quiero revisar las órdenes que crean mis clientes antes de que lleguen al mercado, para aprobarlas o rechazarlas.*
`RF-31` · CU-19 · **Neg.** · 5 pts · — · ms12, ms04
- CA1: una orden de un cliente con comisionista queda *Pendiente* de revisión y aparece en la cola del comisionista.
- CA2: el comisionista la firma (sigue como HU-61) o la rechaza con justificación, liberando las reservas.
- CA3: sin respuesta en el plazo, la orden pasa a *Expirada*.

#### HU-63 · Operación por mandato
*Como comisionista con mandato, quiero crear órdenes a nombre de mi cliente, para actuar a tiempo dentro de los límites acordados.*
`RF-32` · CU-20 · **Neg.** · 5 pts · — · ms12, ms04
- CA1: solo se permite con un mandato vigente; una orden que excede sus límites se rechaza o exige aprobación del cliente.
- CA2: la orden queda registrada como "creada por el comisionista bajo mandato" y el cliente recibe el aviso de inmediato.

#### HU-64 · Cambio o desvinculación de comisionista
*Como inversionista, quiero cambiar o dejar a mi comisionista, para elegir quién me asesora.*
`RF-39` · CU-25 · **Neg.** · 3 pts · — · ms12
- CA1: el usuario decide qué pasa con las órdenes pendientes; el comisionista anterior pierde el acceso de inmediato y ambos reciben el aviso.

#### HU-65 · Perfil de inversión
*Como inversionista, quiero registrar mi nivel de riesgo y mis objetivos, para que mi comisionista defina su estrategia.*
`RF-53` · CU-30 · **Neg.** · 2 pts · — · ms01, ms12
- CA1: el perfil se guarda con historial de versiones y se avisa al comisionista asociado.

#### HU-66 · Liquidación de comisiones del comisionista
*Como administrador, quiero acumular y liquidar por periodo lo que corresponde a cada comisionista, para pagarle fuera de la plataforma con trazabilidad.*
`RF-54` · CU-31 · **Neg.** · 3 pts · — · ms06, ms10
- CA1: al cerrar el periodo se genera el reporte de comisiones por pagar, con detalle por cliente y orden.
- CA2: el administrador registra la liquidación con fecha y referencia; las comisiones quedan *Liquidadas* y el comisionista lo consulta.
