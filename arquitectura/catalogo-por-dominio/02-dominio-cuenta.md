# 2. Dominio Cuenta

*Acciones UD — Catálogo de Arquitectura · Documento 02 · Versión 1.0*

El dominio Cuenta responde quién es el usuario, qué puede hacer y qué contrató. Agrupa tres microservicios:

| ID | Microservicio | Sección |
|---|---|---|
| ms01 | Identidad y Perfil | 2.1 |
| ms11 | Suscripciones | 2.2 |
| ms12 | Asesoría (condicional) | 2.3 |

---

## 2.1 ms01 — Identidad y Perfil

| Campo | Valor |
|---|---|
| Dominio | Cuenta |
| Lenguaje recomendado | Java ≈ C# |
| Requerimientos relacionados (preliminar) | RF-01, RF-02, RF-03, RF-04 (parcial), RF-06, RF-07, RF-08, RF-09 a RF-13, RF-14 (parcial); dispara RF-05 |

### 2.1.1 Propósito

Es el único dueño del agregado *usuario*: credenciales, segundo factor, tokens, roles, estado y perfil (datos personales, intereses, nivel y preferencias). Fusiona los servicios de autenticación y de usuarios definidos en versiones anteriores de la arquitectura.

### 2.1.2 Funcionalidades

- Registro con datos personales, intereses (mercados y sectores) y nivel (principiante o experimentado).
- Inicio de sesión con contraseña y código de verificación por correo o SMS (MFA).
- Generación del código MFA, almacenado como hash con tiempo de expiración, y bloqueo tras N intentos fallidos.
- Emisión de access token y refresh token (JWT firmado) y rotación del refresh token.
- Revocación de tokens (cierre de sesión, usuario restringido) mediante una lista de revocación con expiración.
- Verificación de tokens para el gateway (subpetición `auth_request`) y publicación de las llaves públicas (JWKS).
- Gestión de roles: inversionista, comisionista, administrador, legal/cumplimiento y junta directiva.
- Estado del usuario: activo u *Operaciones Restringidas*; reacciona al evento `UsuarioRestringido`.
- Perfil: preferencias de notificación (eventos y canales), de visualización del portafolio y de operaciones (tipo de orden por defecto, límite diario, doble autorización).
- Marca de usuario premium en el token al recibir `SuscripcionActivada`.
- Publicación de los cambios del usuario para que otros servicios mantengan su propia copia.

### 2.1.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/auth/registro` | Crea el usuario con su perfil inicial, intereses y nivel; publica `UsuarioRegistrado`. |
| POST | `/auth/login` | Valida credenciales y solicita el envío del código MFA. |
| POST | `/auth/mfa/verificar` | Valida el código y entrega access token y refresh token. |
| POST | `/auth/mfa/reenviar` | Reenvía el código, con límite de intentos. |
| POST | `/auth/token/refrescar` | Rota el refresh token y entrega un access token nuevo. |
| POST | `/auth/logout` | Revoca el token actual. |
| GET | `/auth/verificar` | Subpetición del gateway: valida firma, expiración y revocación del token. |
| GET | `/.well-known/jwks.json` | Llaves públicas para validar los JWT. |
| GET, PATCH | `/usuarios/me` | Consulta o actualiza los datos personales. |
| GET, PUT | `/usuarios/me/intereses` | Intereses de mercado y sector. |
| GET, PUT | `/usuarios/me/preferencias/notificaciones` | Eventos a notificar y canales (SMS, correo, WhatsApp). |
| GET, PUT | `/usuarios/me/preferencias/visualizacion` | Tipo de vista, orden y ocultamiento de activos de menor peso. |
| GET, PUT | `/usuarios/me/preferencias/operaciones` | Tipo de orden por defecto, límite diario y doble autorización. |
| GET | `/admin/usuarios` | Listado de usuarios con filtros (administrador). |
| PATCH | `/admin/usuarios/{id}/roles` | Asigna o retira roles. |
| PATCH | `/admin/usuarios/{id}/estado` | Cambia el estado: activo u Operaciones Restringidas. |

### 2.1.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db01 · `bd_identidad`: usuarios, credenciales (hash), roles, perfil, intereses, preferencias, outbox. |
| Almacenamiento | db05 · `mfa:{userId}`, `mfa:intentos:{userId}`, `jwt:deny:{jti}`. |
| Publica | `UsuarioRegistrado`, `PreferenciasActualizadas`, `UsuarioEstadoCambiado`. |
| Consume | `UsuarioRestringido` y `RestriccionLevantada` (ms09); `SuscripcionActivada` y `SuscripcionCancelada` (ms11); `CuentaBrokerCreada` (ms05). |
| Integraciones | El código MFA se entrega a través de ms08 mediante un endpoint interno síncrono; nunca viaja por el bus de eventos. |

### 2.1.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Java (empate con C#) | Es el servicio con mayor superficie de ataque, por lo que conviene el ecosistema con más controles de seguridad listos y auditados. Spring Security cubre autenticación, autorización por rol y por método, codificadores de contraseña (bcrypt, argon2) y protección ante ataques comunes. Spring Authorization Server emite tokens estándar (OAuth2/OIDC) con su JWKS, de modo que cualquier servicio, en cualquier lenguaje, valida el token sin consultar a ms01. La integración con PostgreSQL (JPA) y Redis es madura, y el rendimiento de la JVM soporta estar en el camino crítico de `auth_request`. |
| 2 | C# (empate con Java) | ASP.NET Core Identity incluye gestión de usuarios y roles, bloqueo por intentos fallidos y doble factor; es tan completo como Spring Security. Queda en segundo lugar solo porque ambos son equivalentes y Java cuenta con más material para la emisión de tokens OIDC propios. |
| 3 | Python | Django ofrece modelo de usuarios, hashing seguro y panel de administración (útil para roles y estados); `djangorestframework-simplejwt` y `django-otp` cubren JWT y MFA. No es la mejor opción porque emitir tokens estándar con JWKS y rotación exige ensamblar varias librerías de terceros, y su rendimiento por proceso es menor en un servicio que se consulta en cada petición (mitigable con caché en el gateway). |

### 2.1.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Alta cohesión / responsabilidad única | Identidad y perfil forman el mismo agregado *usuario*: el registro es una sola transacción local, sin coordinar dos servicios. |
| Mínimo privilegio | Cada rol recibe en el token solo los permisos que necesita; los demás servicios autorizan con esos claims. |
| Defensa en profundidad | Contraseña, MFA, revocación y límite de peticiones en el gateway: si una capa falla, las otras se mantienen. |
| Diseño sin estado | Con JWT no hay sesión compartida y se pueden levantar réplicas. Solo la lista de revocación vive en db05. |
| Minimización de datos sensibles | El código MFA no pasa por RabbitMQ: no queda en colas, DLQ ni auditoría. Se guarda como hash y expira. |
| Comunicación por eventos | Los demás servicios reciben `PreferenciasActualizadas` y guardan su copia; no consultan a ms01 en cada envío. |

### 2.1.7 Observaciones

Como alternativa de no construir, se puede usar Keycloak (Java) como proveedor de identidad (MFA, roles, OIDC), dejando en ms01 únicamente la gestión del perfil.

---

## 2.2 ms11 — Suscripciones

| Campo | Valor |
|---|---|
| Dominio | Cuenta |
| Lenguaje recomendado | Ruby ≈ Python ≈ TypeScript (Node.js) |
| Requerimientos relacionados (preliminar) | RF-04 y RF-14 (parcial), RF-61, RF-62 |

### 2.2.1 Propósito

Gestiona el plan premium del usuario: cobro mediante Stripe, estado de la suscripción y habilitación de las funciones premium.

### 2.2.2 Funcionalidades

- Catálogo de planes: mensual (USD 12) y anual (USD 120).
- Creación de la sesión de pago en Stripe Checkout (modo de prueba).
- Recepción de webhooks de Stripe con verificación de firma.
- Estado de la suscripción: activa, cancelada, vencida o con pago fallido.
- Publicación de eventos para habilitar o deshabilitar las funciones premium.
- Cancelación y acceso al portal de cliente de Stripe.
- Historial de pagos.

### 2.2.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/suscripciones/planes` | Planes disponibles. |
| POST | `/suscripciones/checkout` | Crea la sesión de pago y devuelve la URL. |
| GET | `/suscripciones/me` | Estado actual de la suscripción. |
| POST | `/suscripciones/me/cancelar` | Cancela la renovación. |
| POST | `/suscripciones/portal` | URL del portal de cliente de Stripe. |
| GET | `/suscripciones/me/pagos` | Historial de pagos. |
| POST | `/webhooks/stripe` | Eventos de Stripe (verificados por firma, sin JWT). |

### 2.2.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db01 · `bd_suscripciones`: suscripciones, pagos y eventos de Stripe procesados. |
| Publica | `SuscripcionActivada`, `SuscripcionCancelada`, `PagoFallido`. |
| Integraciones | ext07 Stripe. |

### 2.2.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Ruby (empate con Python y TypeScript) | Stripe ofrece SDK oficial equivalente en los tres lenguajes y el servicio es pequeño (checkout, webhooks y estado), por lo que ninguno es claramente superior. Ruby tiene una ventaja práctica: Stripe construyó su plataforma principalmente en Ruby y la gema `pay` de Rails resuelve suscripciones y webhooks con muy poco código propio. |
| 2 | Python (empate) | `stripe-python` oficial y un framework liviano (FastAPI o Django) son suficientes. Igualmente adecuado. |
| 3 | TypeScript (Node.js) (empate) | `stripe-node` incluye tipos de toda la API, útiles para validar los payloads de los webhooks. Igualmente adecuado. |

### 2.2.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Puerto/adaptador (`PasarelaPago`) | Permite cambiar de pasarela o simularla en pruebas sin tocar la lógica de planes. |
| Idempotencia en webhooks | Stripe reenvía eventos; cada uno se procesa una sola vez por su identificador. |
| Autenticidad por firma | Solo se aceptan webhooks firmados por Stripe; la ruta no usa JWT. |
| Fuente de verdad externa | Stripe determina el estado del pago; el servicio refleja ese estado. |

---

## 2.3 ms12 — Asesoría (condicional)

| Campo | Valor |
|---|---|
| Dominio | Cuenta |
| Lenguaje recomendado | Python ≈ Ruby |
| Requerimientos relacionados (preliminar) | RF-50 a RF-57 |
| Condición | Su alcance depende de la negociación del escenario 6 con el cliente. |

### 2.3.1 Propósito

Gestiona la relación entre inversionistas y comisionistas: asociación, propuestas de estrategia, aprobación del cliente y firma de órdenes.

### 2.3.2 Funcionalidades

- Catálogo de comisionistas certificados.
- Asociación cliente–comisionista en el registro o desde el perfil; tipo de acuerdo continuo o puntual (por negociar).
- Autorización por objeto: cada comisionista ve únicamente a sus clientes.
- Consulta del perfil de inversión del cliente (riesgo y objetivos).
- Propuestas de estrategia compuestas por varias órdenes.
- Aprobación de la propuesta con un clic por parte del cliente.
- Firma de las órdenes por el comisionista y envío a ms04 mediante `OrdenFirmada`.
- Revisión de las órdenes que el cliente envía antes de su ejecución.
- Generación de órdenes a nombre del cliente cuando este lo autorizó.

### 2.3.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/comisionistas` | Catálogo de comisionistas certificados. |
| POST, DELETE | `/asesoria/asociaciones` | Crea o termina la asociación con un comisionista. |
| GET | `/asesoria/clientes` | Cartera del comisionista. |
| GET | `/asesoria/clientes/{id}/perfil-inversion` | Perfil de riesgo y objetivos del cliente. |
| GET, POST | `/asesoria/propuestas` | Lista o crea propuestas de estrategia. |
| POST | `/asesoria/propuestas/{id}/aprobar` | Aprobación con un clic (cliente). |
| POST | `/asesoria/propuestas/{id}/rechazar` | Rechazo de la propuesta (cliente). |
| GET | `/asesoria/ordenes/por-revisar` | Órdenes de clientes pendientes de revisión. |
| POST | `/asesoria/ordenes/{id}/firmar` | Firma del comisionista; publica `OrdenFirmada`. |

### 2.3.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db01 · `bd_asesoria`: asociaciones, perfiles de inversión, propuestas y firmas. |
| Publica | `AsociacionCreada`, `PropuestaCreada`, `PropuestaAprobada`, `OrdenFirmada`. |
| Consume | `OrdenCreada` (ms04), para las órdenes por revisar. |

### 2.3.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Python (empate con Ruby) | Es un servicio de flujo de trabajo con reglas de autorización por objeto. Django REST Framework incluye permisos por objeto y extensiones como `django-guardian` o `rules` para expresar "este comisionista solo ve a sus clientes" en un solo lugar. |
| 2 | Ruby (empate con Python) | Rails con Pundit o CanCanCan es el estándar para políticas de autorización por objeto; igualmente adecuado. |
| 3 | Java | Spring Security con `@PreAuthorize` por objeto es muy robusto. No es la mejor opción porque agrega bastante ceremonia para un servicio de CRUD con flujo. |

### 2.3.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Autorización a nivel de objeto (mínimo privilegio) | Implementa RF-51 de forma centralizada, no repartida en cada endpoint. |
| Separación de funciones | El comisionista propone y firma; el cliente aprueba. Ninguno puede hacer ambas cosas, lo que soporta el no repudio. |
| Desacoplamiento del núcleo | ms04 no conoce las reglas de asesoría; solo recibe `OrdenFirmada`. |
| Aislamiento del alcance | Si el escenario 6 se recorta, el servicio se retira sin modificar el núcleo de órdenes. |
