# Acciones UD — Patrones de diseño: qué problema resuelve cada uno

> Complemento de `patrones-arquitectonicos.md`. Aquel documento trabaja el nivel macro (cómo se comunican los servicios, cómo se estructura el sistema). Este baja al nivel de **clases y objetos dentro de cada servicio**: los patrones de diseño clásicos (GoF) y los patrones de aplicación habituales (Repository, Specification, etc.).
> Regla del documento: **ningún patrón entra "porque sí"**. Cada uno se justifica contra un problema concreto que ya está en el catálogo (una funcionalidad, una regla, un evento o una restricción). Si un servicio no tiene un problema que lo justifique, se dice explícitamente.

---

## 0. Antes de empezar: patrones de diseño y programación orientada a objetos

Los 23 patrones GoF se formularon sobre la base de POO: herencia, polimorfismo e interfaces. Eso importa aquí porque el stack de Acciones UD es mixto, y un patrón que es natural en Java puede ser forzado en Go o irrelevante en Perl.

| Grupo de servicios | Lenguaje | Encaje con GoF |
|---|---|---|
| ms01, ms04, ms06 | ☕ Java / 🟪 C# | **POO plena.** Los 23 patrones aplican con naturalidad; es el terreno para el que se diseñaron. |
| ms02, ms11, ms12 | 💎 Ruby / 🐍 Python | **POO plena** (dinámica). Aplican igual; el tipado dinámico incluso ahorra código en varios (Strategy, Factory). |
| ms05, ms09, ms10 | 🐍 Python | **POO plena.** Igual que arriba. |
| ms08 | 🟦 TypeScript | **POO plena.** Clases e interfaces completas. |
| ms03, ms07, ms13 | 🐹 Go | **POO parcial.** No hay herencia ni clases: los patrones se expresan con **interfaces + composición** y **funciones de orden superior**. Varios GoF cambian de forma; otros no aplican. Se marca caso por caso. |
| ms14 | 🐪 Perl | **Procedural / orientado a texto.** Los GoF clásicos tienen poca tracción; el valor real está en el patrón arquitectónico (tubería y filtro) ya documentado. Se analiza con honestidad, sin inventar aplicaciones. |

**Cómo leer la viabilidad en Go.** Go reemplaza "herencia + clase abstracta" por "interfaz pequeña + struct que la implementa". Por eso patrones como Strategy, Adapter, State o Observer **sí aplican** en Go, pero escritos como interfaces y composición, no como jerarquías de clases. Patrones que dependen de herencia profunda (Template Method clásico, por ejemplo) se vuelven composición de funciones. Lo marco como *idiomático en Go* cuando cambia la forma.

**Convención de este documento**

| Marca | Significado |
|---|---|
| ✅ **Resuelve** | Hay un problema real en el catálogo y el patrón es la respuesta natural. |
| 🟡 **Útil con medida** | Aporta, pero solo si el problema crece; meterlo de entrada puede ser sobrediseño. |
| ⛔ **No forzar** | El lenguaje o el servicio no lo justifican; documentarlo sería adorno. |

---

## 1. Resumen rápido (patrón ↔ servicio ↔ problema)

| Patrón de diseño | Servicios donde resuelve algo | Problema concreto que ataca |
|---|---|---|
| **State** (máquina de estados) | ms04, (ms05 traducción) | Los 10 estados de la orden y sus transiciones válidas (RF-30 a RF-35) |
| **Strategy** | ms04, ms06, ms08, ms09, ms03, ms07 | Tipos de orden, cálculo de comisión por mercado, canal de envío, reglas de anomalía, selección de proveedor |
| **Chain of Responsibility** | ms04 | Cadena de validación de la orden (abierto → no restringido → límite → fondos → doble autorización) |
| **Adapter** | ms03, ms05, ms08, ms11 | Traducir API externa (Alpaca, Twilio, SendGrid, Stripe) al modelo interno |
| **Facade** | ms05, ms03 | Una cara interna estable frente a un SDK externo complejo |
| **Observer** | ms07, ms13 | Reaccionar a cada tick / empujar cambios al socket del usuario |
| **Factory Method / Abstract Factory** | ms04, ms08, ms09, ms03 | Crear la estrategia/plantilla/adaptador correcto según tipo o configuración |
| **Template Method** | ms14, ms09 | Esqueleto fijo de una etapa de filtro con pasos variables |
| **Builder** | ms04, ms10 | Construir una orden válida paso a paso; construir un reporte con secciones |
| **Repository** | ms01, ms02, ms04, ms06, ms11, ms12 | Aislar el dominio de la persistencia (y poder probarlo sin BD) |
| **Specification** | ms04, ms09 | Expresar reglas de negocio combinables (validaciones, filtros de anomalía) |
| **Value Object (Money)** | ms04, ms06 | Dinero correcto: evitar mezclar montos con números sueltos (RF-44 a RF-46) |
| **Decorator** | ms05, ms08 | Añadir reintentos/idempotencia/rate-limit alrededor de una llamada sin tocarla |
| **Singleton / Object Pool** | ms03, ms13 | Una sola conexión/pool al proveedor o a Redis |
| **Command** | ms04, ms12 | Representar la operación (orden, propuesta) como objeto para historial y re-ejecución |
| **Memento / Event Sourcing ligero** | ms06, ms09 | Reconstruir saldo/trazabilidad desde el libro inmutable |

---

## 2. Servicio por servicio

### ms01 · Identidad y Perfil — ☕ Java ≈ 🟪 C#

Servicio de dominio rico en seguridad, pero más CRUD de lo que parece. Los patrones que aplican son de aplicación, no de los más "vistosos".

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Repository** | ✅ Resuelve | El dominio (usuario, roles, preferencias) no debe saber de JPA/EF. Permite probar el registro y la lógica de MFA sin PostgreSQL. |
| **Strategy** | ✅ Resuelve | El código MFA se entrega por SMS **o** correo (y el perfil elige canal). Una estrategia por canal de verificación evita un `if canal == ...` repartido. Se apoya en que ms08 hace el envío real. |
| **State** (ligero) | 🟡 Útil con medida | El estado del usuario (`activo` / `Operaciones Restringidas`) tiene solo dos valores y transiciones simples disparadas por `UsuarioRestringido`. Un enum + guardas basta; una máquina de estados completa sería sobrediseño aquí. |
| **Builder** | 🟡 Útil con medida | El registro arma un agregado grande (credenciales + perfil + intereses + preferencias). Un builder lo hace legible, pero no es imprescindible. |
| **Factory Method** | 🟡 Útil con medida | Emisión de tokens (access/refresh) con claims distintos. Spring Authorization Server ya resuelve gran parte; el patrón aplica solo si se construyen tokens a mano. |

**Viabilidad:** Java/C# son POO plenas; todo lo anterior es idiomático. Spring Security / ASP.NET Identity ya implementan varios de estos patrones por dentro, así que no hay que reimplementarlos: conviene documentar que **se reutilizan**, no que se construyen.

---

### ms02 · Mercados — 🐍 Python ≈ 💎 Ruby

Servicio de configuración (CRUD + scheduler). Pocos patrones GoF reales; el valor está en lo arquitectónico (líder único) que ya está documentado.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Repository** | ✅ Resuelve | Separar el catálogo de mercados/horarios de Django ORM / ActiveRecord para poder probar el cálculo de "¿está abierto?" sin BD. |
| **Strategy** | 🟡 Útil con medida | El cálculo de "próxima apertura" varía por mercado (zona horaria, feriados, horario especial). Si son pocos mercados, una función con `zoneinfo` basta; si crecen las reglas por bolsa, una estrategia por mercado ordena el código. |
| **Observer** interno | ⛔ No forzar | La notificación de `MercadoAbierto`/`MercadoCerrado` ya es Pub/Sub entre servicios (arquitectónico). Replicarlo como Observer intra-proceso no aporta. |

**Viabilidad:** Python/Ruby plenas. Honestamente, este servicio se sostiene con Django Admin y un scheduler; no hay que meterle patrones GoF para quedar bien.

---

### ms03 · Datos de Mercado — 🐹 Go

Servicio de ingesta en Go. Aquí los patrones **sí aplican**, pero escritos a la manera de Go (interfaces + composición).

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Adapter** | ✅ Resuelve | El puerto `ProveedorCotizaciones` con adaptadores Alpaca / Alpha Vantage / Polygon es literalmente el patrón Adapter: traducir cada SDK al modelo interno (ticker, bid, ask, spread…). *Idiomático en Go:* es una `interface` + un struct por proveedor. |
| **Strategy** | ✅ Resuelve | Elegir proveedor en tiempo de ejecución (principal vs. alternativa) es intercambiar la estrategia detrás del mismo puerto. En Go, la misma interfaz sirve de Adapter y de Strategy. |
| **Facade** | ✅ Resuelve | El resto del sistema ve una cara simple (`cotizacion(ticker)`, `historico(...)`) y no el detalle del SDK, la reconexión WebSocket ni el control de cuota. |
| **Observer / Pub-Sub** | ✅ Resuelve | Publicar cada tick en `ticks.{ticker}` sin saber quién escucha (ms07, ms13). *Idiomático en Go:* goroutines + canales por dentro, Redis Pub/Sub por fuera. |
| **Object Pool / Singleton** | 🟡 Útil con medida | Una sola conexión WebSocket viva al proveedor y un cliente Redis compartido. En Go se resuelve con una instancia inyectada, no con el Singleton clásico (que en Go se desaconseja por estado global). |
| **Factory** | 🟡 Útil con medida | Construir el adaptador correcto según configuración. En Go suele ser una función `NuevoProveedor(cfg)` que devuelve la interfaz; patrón, no clase. |

**Viabilidad Go:** Adapter, Strategy, Facade y Observer son naturales vía interfaces. Evitar Singleton con estado global (antipatrón en Go); preferir inyección por constructor.

---

### ms04 · Órdenes — ☕ Java ≈ 🟪 C#

El servicio con el dominio más rico. Es el que más patrones de diseño justifica, y todos resuelven algo del catálogo.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **State (máquina de estados)** | ✅ Resuelve | Los 10 estados (Pendiente, Enviada, Firmada, En Ejecución, Cancelada, Rechazada, Expirada, En Revisión, Fallida, Detenida) con transiciones válidas. El patrón impide dejar la orden en un estado imposible. Spring Statemachine / MassTransit lo dan hecho. |
| **Chain of Responsibility** | ✅ Resuelve | La cadena de validación: mercado abierto → usuario no restringido → límite diario → fondos/acciones → doble autorización. Cada paso es un eslabón; agregar una regla es agregar un eslabón (abierto/cerrado), no tocar los demás. |
| **Strategy** | ✅ Resuelve | Los tipos de orden (Market, Limit, Stop Loss, Take Profit) tienen lógica de previsualización/validación distinta. Una estrategia por tipo evita el `switch` gigante. |
| **Specification** | ✅ Resuelve | Cada regla de la cadena ("tiene fondos", "no restringido") como objeto combinable con AND/OR. Encaja con la Chain y hace las reglas testeables una por una. |
| **Value Object — Money** | ✅ Resuelve | Total y comisión en previsualización (RF). Un objeto `Dinero` con `BigDecimal`/`decimal` evita mezclar montos con cantidades y errores de punto flotante. |
| **Command** | ✅ Resuelve | Representar cada transición/acción como objeto da el historial "quién, cuándo, por qué" (trazabilidad, RF-68) y habilita reintentos. |
| **Builder** | 🟡 Útil con medida | Construir una orden válida paso a paso en la previsualización. Útil por la cantidad de campos; no imprescindible. |
| **Memento** | 🟡 Útil con medida | El historial de transiciones es casi un event-sourcing ligero; si se formaliza, Memento/snapshots ayudan. Hoy el outbox + tabla de transiciones ya cubre. |

**Viabilidad:** Java/C# plenas. Aquí los patrones no son adorno: el enunciado pide explícitamente estados, validaciones encadenadas y trazabilidad. Es el núcleo del documento.

---

### ms05 · Ejecución — 🐍 Python

Única pieza que habla con Alpaca. Patrones de aislamiento, no de dominio.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Adapter** | ✅ Resuelve | El puerto `BrokerEjecucion` con adaptador Alpaca traduce los estados del broker a los 10 internos (anticorrupción en forma de Adapter). Si Alpaca cambia, cambia solo ms05. |
| **Facade** | ✅ Resuelve | Esconder el SDK `alpaca-py` (Broker API + streaming) tras una cara simple (`enviar(orden)`, `cancelar(id)`, `estado(id)`). |
| **Decorator** | ✅ Resuelve | Envolver la llamada al broker con reintentos + backoff + respeto del rate limit + idempotencia por client_id, sin ensuciar la lógica de traducción. Cada preocupación es una capa. |
| **State (traducción)** | 🟡 Útil con medida | Mapear estados del broker → internos. Puede ser una tabla/diccionario; el patrón State completo vive en ms04, aquí solo se traduce. |
| **Strategy** | 🟡 Útil con medida | Broker real vs. broker simulado en pruebas detrás del mismo puerto. Es Strategy, pero con dos implementaciones basta. |

**Viabilidad:** Python plena. Decorator es idiomático (decoradores de función); ojo con no esconder errores del broker al apilar capas.

---

### ms06 · Portafolio y Fondos — ☕ Java ≈ 🟪 C#

Dinero y concurrencia. Los patrones que aplican protegen la corrección contable.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Value Object — Money** | ✅ Resuelve | Saldo, reserva, comisión, división 60/40 con redondeo a 2 decimales (RF-44 a RF-46). `BigDecimal`/`decimal` encapsulado evita el error de float y de mezclar montos. |
| **Strategy** | ✅ Resuelve | El porcentaje de comisión es parametrizable **por mercado** y la división cambia si hay comisionista. Una estrategia de comisión por configuración evita condicionales dispersos. |
| **Repository** | ✅ Resuelve | Aislar el libro de movimientos y las cuentas de saldo del ORM; permite probar reserva/liberación sin BD. |
| **Memento / libro append-only** | ✅ Resuelve | El saldo se reconstruye sumando movimientos inmutables (no repudio). Es event-sourcing ligero sobre el libro; el patrón respalda "reconstruir estado desde eventos". |
| **Command** | 🟡 Útil con medida | Reserva/liberación/liquidación como objetos para el inbox idempotente. El `event_id` en tabla inbox ya cubre; el patrón ayuda si se formaliza. |

**Viabilidad:** Java/C# plenas; Value Object de Money es casi obligatorio dado que es dinero. No sobrecargar con Command si el inbox ya resuelve la idempotencia.

---

### ms07 · Alertas y Watchlist — 🐹 Go

Consumidor de alta frecuencia en Go. Patrones de comportamiento, en forma idiomática.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Observer** | ✅ Resuelve | Reaccionar a cada tick de `ticks.*` y evaluar reglas. *Idiomático en Go:* goroutine suscrita + canal; no jerarquía de clases. |
| **Strategy** | 🟡 Útil con medida | Tipo de alerta: "por encima", "por debajo", "por movimiento". Hoy son comparaciones simples contra un sorted set; una estrategia por tipo solo se justifica si las reglas dejan de ser rangos simples. |
| **Flyweight / índice compartido** | 🟡 Útil con medida | El índice de reglas en Redis (sorted sets) ya es la estructura eficiente; no hace falta Flyweight en memoria salvo que se mueva el índice al proceso. |
| **Factory** | ⛔ No forzar | Con dos o tres tipos de regla, una función de construcción basta; una fábrica formal sería adorno. |

**Viabilidad Go:** Observer natural con canales. El trabajo pesado lo hace Redis (sorted sets), así que **conscientemente hay menos patrones de objeto**: eso es correcto, no una carencia.

---

### ms08 · Notificaciones — 🟦 TypeScript ≈ 🐍 Python

Convierte eventos en mensajes. Es el ejemplo de libro de varios patrones de comportamiento.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Strategy** (canal) | ✅ Resuelve | Enviar por SMS, WhatsApp (Twilio) o correo (SendGrid) según la preferencia del usuario. Una estrategia por canal; agregar "push" es una estrategia nueva (abierto/cerrado). |
| **Adapter** | ✅ Resuelve | Cada proveedor (Twilio, SendGrid) tras el puerto `CanalEnvio`, traducido al modelo interno de envío. |
| **Template Method / Template** (plantillas) | ✅ Resuelve | Plantilla por evento y por canal: el esqueleto del mensaje es fijo, el contenido varía. Encaja con motores tipo Handlebars/Jinja2. |
| **Factory Method** | ✅ Resuelve | Elegir la estrategia de canal + plantilla correcta según evento y preferencia. Centraliza el "qué construyo" en un solo lugar. |
| **Decorator** | 🟡 Útil con medida | Reintentos + deduplicación + control de cuota alrededor del envío. Útil, pero parte ya lo da la cola (DLQ). |
| **Observer / consumidor reactivo** | ✅ Resuelve | Reacciona a casi todos los eventos sin que nadie lo llame. Es arquitectónico, pero por dentro el *router* evento→handler es Observer/Strategy. |

**Viabilidad:** TS/Python plenas. Es el servicio con la combinación Strategy + Factory + Adapter más clara del sistema; buen candidato para mostrar los patrones en la sustentación.

---

### ms09 · Auditoría y Cumplimiento — 🐍 Python

Registro inmutable + detección de anomalías. Patrones alrededor del "motor de reglas".

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Strategy (reglas como plugins)** | ✅ Resuelve | Spoofing, wash trading, volumen atípico: cada regla es una estrategia `evaluar(ventana) → hallazgos`. Agregar una regla es una estrategia nueva, no tocar el núcleo (microkernel visto desde el código). |
| **Specification** | ✅ Resuelve | Componer condiciones de anomalía (ventana + umbral + comparación con promedio) como objetos combinables. |
| **Factory** | ✅ Resuelve | Registrar y crear la regla activa según parámetros de `/admin/reglas-anomalia`. |
| **Chain of Responsibility** | 🟡 Útil con medida | Evaluar reglas en cadena hasta disparar. Útil si hay orden/prioridad; si todas se evalúan siempre, un bucle sobre estrategias basta. |
| **Template Method** | ✅ Resuelve | El encadenamiento por hash y el append-only tienen un esqueleto fijo (tomar evento → calcular hash con el anterior → indexar); las variaciones por tipo de evento son los pasos. |
| **Memento / cadena por hash** | ✅ Resuelve | Reconstruir la traza completa de una orden desde registros encadenados (no repudio, RF-67/68). |

**Viabilidad:** Python plena; reglas como plugins es trivial en lenguaje dinámico. Aquí Strategy + Factory + Specification resuelven directamente "reglas que el cliente puede pedir después".

---

### ms10 · Reportes y Analítica — 🐍 Python

Lectura pesada (CQRS). Pocos patrones GoF; los que hay son de construcción de reportes.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Builder** | ✅ Resuelve | Un reporte (usuario, comisionista, junta) se arma por secciones (P&L, activos, comisiones, tendencias). Builder hace legible la composición y permite PDF/CSV desde el mismo modelo. |
| **Strategy (formato de salida)** | ✅ Resuelve | Exportar a PDF **o** CSV: una estrategia por formato sobre el mismo modelo de reporte. |
| **Template Method** | 🟡 Útil con medida | Cada reporte comparte esqueleto (cargar modelo de lectura → agregar → render). Útil si hay muchos reportes con pasos iguales. |
| **Observer / proyector** | ✅ Resuelve | Los modelos de lectura se alimentan de eventos; cada evento actualiza una proyección. Es CQRS, pero el proyector evento→vista es Observer por dentro. |

**Viabilidad:** Python plena. El grueso del trabajo es pandas + un motor de PDF; Builder y Strategy de formato son los que de verdad ordenan el código.

---

### ms11 · Suscripciones — 💎 Ruby ≈ 🐍 Python ≈ 🟦 TypeScript

Pequeño, alrededor de Stripe.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Adapter** | ✅ Resuelve | Puerto `PasarelaPago` con adaptador Stripe; traduce checkout/webhook/estado al modelo interno. Permite simular la pasarela en pruebas. |
| **State** (ligero) | 🟡 Útil con medida | Estado de la suscripción (activa, cancelada, vencida, pago fallido). Son pocos estados dirigidos por webhooks de Stripe; un enum con transiciones basta. |
| **Strategy** | ⛔ No forzar | Solo hay una pasarela (Stripe). Preparar el puerto es bueno (Adapter); hacer Strategy de "varias pasarelas" sin una segunda real es adorno. |
| **Repository** | ✅ Resuelve | Aislar suscripciones/pagos del ORM; la fuente de verdad del pago es Stripe, el repo guarda el reflejo. |

**Viabilidad:** los tres lenguajes son POO plenas. Gema `pay` (Ruby) ya trae varios de estos patrones; documentar reutilización.

---

### ms12 · Asesoría (condicional) — 🐍 Python ≈ 💎 Ruby

Flujo de trabajo con autorización por objeto.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Specification / Policy** | ✅ Resuelve | "Este comisionista solo ve a sus clientes" (RF-51) como una política de autorización por objeto, en un solo lugar (django-guardian / Pundit). Es Specification aplicada a permisos. |
| **State** | ✅ Resuelve | Ciclo de la propuesta (creada → aprobada/rechazada → firmada → enviada a ms04). Estados y transiciones con actor, que además dan separación de funciones (propone/firma vs. aprueba). |
| **Command** | ✅ Resuelve | La propuesta con varias órdenes es un objeto que se aprueba de un clic y se re-ejecuta al firmar; Command captura "la acción" para diferirla. |
| **Repository** | ✅ Resuelve | Aislar asociaciones/propuestas del ORM. |

**Viabilidad:** Python/Ruby plenas; las librerías de policy ya implementan Specification. Recordar que el servicio es condicional al escenario 6.

---

### ms13 · Gateway tiempo real — 🐹 Go ≈ 💧 Elixir

Pass-through de WebSocket. Casi sin lógica de negocio: pocos patrones, y eso es correcto.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Observer / Pub-Sub** | ✅ Resuelve | Suscribirse a `ticks.*` y `usuario.{id}` y empujar al socket correcto. *Idiomático en Go:* goroutine por conexión + canal; en Elixir, Phoenix Channels/PubSub ya es el patrón. |
| **Mediator** | 🟡 Útil con medida | El reparto "qué instancia tiene el socket" podría verse como Mediator; en la práctica lo resuelve Redis (`usuario.{id}`), no un objeto mediador. |
| **Strategy / Factory / State** | ⛔ No forzar | No hay dominio aquí: solo autentica, enruta y entrega. Meter patrones de objeto sería adorno; el servicio debe quedarse delgado a propósito. |

**Viabilidad Go/Elixir:** el patrón dominante es Observer, y ambos runtimes lo dan de forma nativa. La ausencia de patrones de dominio es una decisión de diseño (pass-through), no una falta.

---

### ms14 · Procesador de logs — 🐪 Perl

Tubería y filtro sobre texto. Aquí hay que ser honesto: los GoF clásicos aportan poco.

| Patrón | ¿? | Problema del catálogo que resuelve |
|---|---|---|
| **Pipeline / tubería y filtro** | ✅ Resuelve | Parsear → normalizar → enriquecer → clasificar. Es el patrón central y ya está en el documento arquitectónico; a nivel código, cada filtro es una unidad reemplazable. |
| **Template Method** (de la etapa) | 🟡 Útil con medida | Cada filtro comparte esqueleto (recibe línea → transforma → pasa a la siguiente). En Perl se expresa como una subrutina con un hook, no como clase abstracta. |
| **Strategy (parser por servicio)** | 🟡 Útil con medida | Una regex/parser por formato de servicio. En Perl son referencias a subrutina en una tabla, no jerarquía de clases: patrón sí, POO no. |
| **Chain of Responsibility** | 🟡 Útil con medida | La cadena de filtros es, conceptualmente, Chain of Responsibility; pero en Perl se escribe como lista de subrutinas aplicadas en orden. |
| **GoF de POO (Factory, Observer, etc.)** | ⛔ No forzar | Perl aquí es procedural y orientado a texto. Forzar una jerarquía de objetos iría contra el espíritu del servicio y del lenguaje. |

**Viabilidad Perl:** el patrón arquitectónico (tubería y filtro) es el que manda; a nivel código se expresa con subrutinas y tablas de dispatch, no con clases. **No inventar POO** solo para poder listar patrones.

---

## 3. Patrones que cruzan varios microservicios (transversales)

Estos no viven dentro de un servicio: son acuerdos de diseño que se repiten en varios, o que coordinan a varios. Son los más valiosos para el SAD porque explican la coherencia del sistema.

| Patrón transversal | Dónde se repite | Problema que resuelve de forma uniforme |
|---|---|---|
| **Adapter + Puerto/Adaptador (hexagonal)** | ms03, ms05, ms08, ms11 | Todo proveedor externo (datos, broker, SMS/email, pagos) entra por un puerto y un adaptador. **Un mismo patrón, misma forma en todos**: así el equipo aprende una vez y lo aplica en cuatro servicios. |
| **Repository** | ms01, ms02, ms04, ms06, ms11, ms12 | Todos los servicios con PostgreSQL aíslan el dominio del ORM igual, para poder probar sin BD. Es una convención de equipo, no una decisión por servicio. |
| **Value Object — Money** | ms04, ms06 (y previsualización cruzada) | El concepto "Dinero" debe ser idéntico donde haya montos: mismo redondeo, misma base decimal. Si cada servicio lo modela distinto, las comisiones no cuadran entre previsualización (ms04) y liquidación (ms06). |
| **Strategy de proveedor/canal** | ms03 (proveedor), ms08 (canal), ms11 (pasarela) | El mismo patrón resuelve "elegir implementación externa en runtime" en tres dominios distintos. Documentarlo una vez evita tres diseños distintos. |
| **State (ciclo de vida)** | ms04 (orden), ms12 (propuesta), ms11 (suscripción), ms01 (usuario) | Varios agregados tienen ciclo de vida con transiciones válidas. Conviene **un criterio común**: máquina de estados formal donde hay muchos estados (ms04), enum con guardas donde son pocos (ms01, ms11). Evita que cada quien reinvente el manejo de estados. |
| **Specification / Policy** | ms04 (validaciones), ms09 (anomalías), ms12 (autorización) | "Regla de negocio como objeto combinable" aparece en validación, detección y permisos. Un estilo común de escribir reglas hace que se lean igual en los tres. |
| **Observer / proyector de eventos** | ms06, ms07, ms08, ms09, ms10, ms13 | Todos los consumidores de eventos siguen la misma forma: suscribir → mapear evento a handler → actualizar estado/proyección. Es el "lado de adentro" del event-driven; unificarlo evita routers de eventos distintos por servicio. |
| **Idempotent Receiver (inbox) + Transactional Outbox** | ms01, ms04, ms05, ms06, … (todos los que publican/consumen) | Patrón de mensajería, no GoF, pero transversal y crítico: garantiza "un evento, un efecto". Ya está en `patrones-arquitectonicos.md`; se menciona aquí porque a nivel código cada servicio implementa el mismo par de tablas y el mismo guardado idempotente. |

**Lectura clave:** la mayoría del valor transversal viene de **Adapter**, **Repository**, **Value Object (Money)**, **State** y **Specification** usados con la *misma forma* en varios servicios. Esa uniformidad —no la variedad— es lo que baja el costo de un equipo de 4 personas manteniendo 14 servicios.

---

## 4. Lo que conscientemente NO se usa (y por qué)

Para cerrar la tentación de "meter más patrones":

| Patrón | Por qué no | Dónde se creería que aplica |
|---|---|---|
| **Singleton (clásico)** | Estado global, difícil de probar; en Go es antipatrón. Se reemplaza por inyección de dependencias. | Conexiones/clientes compartidos (ms03, ms13) |
| **Abstract Factory completo** | Solo hay una familia de productos por eje (un broker, una pasarela). Factory Method simple basta. | ms05, ms11 |
| **Visitor** | Añade mucha ceremonia; los "recorridos" aquí (reglas, filtros) se resuelven mejor con Strategy/Chain. | ms09, ms14 |
| **Prototype** | No hay necesidad de clonar objetos costosos; los agregados se construyen desde BD. | — |
| **Interpreter** | No hay un lenguaje de reglas propio; las reglas son código o configuración, no una gramática. | ms09 (reglas de anomalía) |
| **GoF de POO en Perl** | ms14 es procedural/texto; forzar objetos va contra el lenguaje y el patrón arquitectónico. | ms14 |

---

## 5. Prioridad sugerida (qué implementar primero y por qué)

No todos valen lo mismo. Si hay que elegir dónde invertir esfuerzo de diseño:

1. **ms04 — State + Chain of Responsibility + Value Object (Money).** Es el núcleo; aquí un patrón mal puesto se paga en bugs de dinero y estados. Máxima prioridad.
2. **ms06 — Value Object (Money) + Strategy de comisión.** Corrección contable; comparte el `Dinero` con ms04.
3. **ms03 / ms05 / ms08 / ms11 — Adapter + Puerto.** Aíslan proveedores no decididos; cuanto antes, menos reescritura si cambia Alpaca/Stripe/Twilio.
4. **ms09 — Strategy (reglas) + Specification.** Permite que el cliente pida reglas nuevas sin tocar el núcleo.
5. **ms08 — Strategy de canal + Factory.** Ejemplo más claro para la sustentación.
6. El resto, **solo cuando el problema aparezca** (las marcas 🟡), para no sobrediseñar con un equipo pequeño.

> Nota de alcance: este documento se ajusta cuando se cierren requerimientos y casos de uso (igual que los otros dos). Las marcas 🟡/⛔ son recordatorios de no adelantar diseño que el alcance todavía no exige.
