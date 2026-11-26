# 5. Dominio Transparencia

*Acciones UD — Catálogo de Arquitectura · Documento 05 · Versión 1.0*

El dominio Transparencia garantiza que todo quede informado, registrado y medible. Agrupa cuatro microservicios:

| ID | Microservicio | Sección |
|---|---|---|
| ms08 | Notificaciones | 5.1 |
| ms09 | Auditoría y Cumplimiento | 5.2 |
| ms10 | Reportes y Analítica | 5.3 |
| ms14 | Procesador de logs | 5.4 |

---

## 5.1 ms08 — Notificaciones

| Campo | Valor |
|---|---|
| Dominio | Transparencia |
| Lenguaje recomendado | TypeScript (Node.js) ≈ Python |
| Requerimientos relacionados (preliminar) | RF-11, RF-19, RF-57, RF-60 (envío), RF-63 a RF-66 |

### 5.1.1 Propósito

Convierte los eventos de negocio en mensajes para el usuario por el canal que este eligió, y guarda la evidencia de cada envío.

### 5.1.2 Funcionalidades

- Consumo de eventos: órdenes, saldo, alertas, apertura y cierre de mercados, cambios de horario, cancelaciones, suscripción y anomalías.
- Copia local de las preferencias de cada usuario (a partir de `PreferenciasActualizadas`).
- Resolución de destinatarios: el usuario, los suscritos a un mercado, el comisionista o el área de cumplimiento.
- Plantillas por evento y por canal.
- Envío por SMS y WhatsApp (Twilio) y por correo (SendGrid).
- Envío inmediato del código MFA por endpoint interno, sin pasar por el bus.
- Resumen diario de operaciones programado para quien lo solicitó.
- Reintentos con espera, cola de mensajes muertos y deduplicación.
- Historial de envíos con su estado de entrega.
- Control de cuotas de los proveedores (plan gratuito).

### 5.1.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/notificaciones` | Historial de notificaciones del usuario. |
| GET | `/notificaciones/{id}` | Detalle y estado de entrega. |
| POST | `/interno/envios/mfa` | Envío inmediato del código MFA (solo ms01, red interna). |
| POST | `/interno/envios` | Envío bajo demanda (reportes, administración). |
| GET, PUT | `/admin/plantillas/{id}` | Consulta o edita una plantilla. |
| GET | `/admin/envios/fallidos` | Envíos fallidos o en cola de mensajes muertos. |
| POST | `/admin/envios/{id}/reintentar` | Reintenta un envío. |
| POST | `/webhooks/twilio/estado` | Callback de estado de entrega del proveedor. |

### 5.1.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db03 · `mdb_notificaciones`: plantillas, preferencias replicadas e historial de envíos. |
| Consume | Prácticamente todos los eventos de negocio (vhost `/soporte`). |
| Integraciones | ext05 Twilio (SMS y WhatsApp); ext06 SendGrid (correo). |

### 5.1.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | TypeScript (Node.js) (empate con Python) | El servicio es I/O puro: consumir de la cola, renderizar una plantilla y llamar a una API externa. El event loop de Node maneja muchas llamadas HTTP concurrentes con pocos recursos; Twilio y SendGrid tienen SDK oficial para Node, y existen motores de plantillas maduros para correo (Handlebars, MJML). |
| 2 | Python (empate con TypeScript) | SDK oficiales de Twilio y SendGrid, Jinja2 para plantillas y clientes maduros de RabbitMQ. Igualmente adecuado; queda en segundo lugar solo por empate. |
| 3 | Ruby | SDK oficiales de Twilio y SendGrid y ActionMailer para plantillas de correo. No es la mejor opción por su menor rendimiento por proceso en I/O concurrente y una comunidad más pequeña de consumidores de RabbitMQ. |

### 5.1.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Consumidor reactivo (orientado a eventos) | Ningún servicio invoca a Notificaciones: publican eventos y este servicio reacciona. Cumple RF-63 sin acoplar a nadie. |
| Abierto/cerrado (canales como plugins) | Agregar un canal (por ejemplo, notificaciones push) consiste en agregar un adaptador, sin tocar el núcleo. |
| Idempotencia y deduplicación | Un reintento no envía dos SMS iguales. |
| Aislamiento de fallos | Opera en `/soporte` con DLQ y límite de cola: si Twilio falla, las órdenes siguen fluyendo. |
| Minimización de datos | El código MFA llega por un endpoint interno y no queda en colas ni en la auditoría. |

---

## 5.2 ms09 — Auditoría y Cumplimiento

| Campo | Valor |
|---|---|
| Dominio | Transparencia |
| Lenguaje recomendado | Python |
| Requerimientos relacionados (preliminar) | RF-67 a RF-72, RF-73 (consulta) |

### 5.2.1 Propósito

Mantiene el registro inmutable de todo lo que ocurre en el negocio, la trazabilidad completa de cada orden y la detección de comportamientos que requieren revisión regulatoria.

### 5.2.2 Funcionalidades

- Consumo de todos los eventos de negocio y almacenamiento append-only en Elasticsearch.
- Encadenamiento por hash de los registros (cada uno incluye el hash del anterior) para evidenciar cualquier manipulación.
- Trazabilidad de cada orden: quién la creó, quién la validó, qué comisionista la firmó, cuándo se envió al mercado, cómo se ejecutó y bajo qué condiciones de mercado.
- Búsqueda con filtros por usuario, periodo, activo, tipo de evento y estado.
- Reporte de auditoría: resumen de actividad, comparación con el promedio de la plataforma y operaciones anómalas.
- Motor de reglas de anomalías como plugins: spoofing, wash trading y volumen atípico en ventana corta.
- Alerta al área de cumplimiento y restricción automática del usuario (`UsuarioRestringido`).
- Gestión de investigaciones: abrir, documentar, cerrar y levantar la restricción.
- Política de retención según la normativa.

### 5.2.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/auditoria/eventos` | Búsqueda con filtros (usuario, fechas, tipo, activo). |
| GET | `/auditoria/ordenes/{id}/traza` | Trazabilidad completa de una orden. |
| GET | `/auditoria/usuarios/{id}/actividad?dias=30` | Actividad del usuario y métricas frente al promedio. |
| POST | `/auditoria/reportes` | Genera un reporte de auditoría. |
| GET | `/auditoria/reportes/{id}` | Descarga el reporte. |
| GET | `/cumplimiento/alertas` | Anomalías detectadas. |
| POST, PATCH | `/cumplimiento/investigaciones` | Abre o actualiza una investigación. |
| POST | `/cumplimiento/usuarios/{id}/restringir` | Restricción manual. |
| POST | `/cumplimiento/usuarios/{id}/levantar-restriccion` | Levanta la restricción al cerrar la investigación. |
| GET, PUT | `/admin/reglas-anomalia` | Activa y parametriza las reglas. |

### 5.2.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db06 · índices `auditoria-*` (append-only). |
| Almacenamiento | db01 · `bd_cumplimiento`: investigaciones y parámetros de reglas. |
| Publica | `AnomaliaDetectada`, `UsuarioRestringido`, `RestriccionLevantada`. |
| Consume | Todos los eventos de negocio (vhost `/soporte`). |

### 5.2.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Python | La parte difícil es analizar comportamiento: comparar a un usuario contra el promedio, trabajar con ventanas de tiempo y estadísticas. pandas y NumPy lo resuelven directamente, scikit-learn permite pasar de reglas a modelos de detección si se necesita, el cliente oficial de Elasticsearch es maduro y cargar reglas como plugins es trivial en un lenguaje dinámico. |
| 2 | Java | Elasticsearch está escrito en Java y su cliente oficial es de primer nivel; Drools es un motor de reglas maduro que encaja con el enfoque de reglas como plugins. No es la mejor opción porque el análisis estadístico exploratorio es bastante más verboso y lento de iterar que en Python. |

Solo se presentan dos alternativas: no existe una tercera opción que aporte un beneficio real para esta necesidad.

### 5.2.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Inmutabilidad (append-only) | Nada se edita ni se borra: es la evidencia del no repudio. |
| Separación de funciones | Legal y cumplimiento consultan e investigan, pero no pueden modificar el registro. |
| Abierto/cerrado (reglas como plugins) | Una nueva regla de manipulación de mercado se agrega sin tocar el núcleo. |
| Consistencia eventual aceptada | La auditoría nunca frena una transacción; el registro ocurre milisegundos después. |
| Mínimo privilegio | Solo el rol legal ve trazas completas con datos personales. |

### 5.2.7 Observaciones

ms09 divide el trabajo con ms14: ms09 analiza el comportamiento de negocio (eventos), mientras que ms14 procesa los logs técnicos.

---

## 5.3 ms10 — Reportes y Analítica

| Campo | Valor |
|---|---|
| Dominio | Transparencia |
| Lenguaje recomendado | Python |
| Requerimientos relacionados (preliminar) | RF-48, RF-74, RF-75, RF-76 |

### 5.3.1 Propósito

Atiende todas las consultas de lectura pesada (reportes de usuario y de comisionista, dashboard de la junta directiva) sin cargar a los servicios transaccionales.

### 5.3.2 Funcionalidades

- Modelos de lectura (CQRS) alimentados por eventos: transacciones, comisiones, usuarios, por mercado y por sector.
- Reporte del usuario: ganancias y pérdidas en el periodo, resumen de activos, transacciones y comisiones pagadas.
- Reporte del comisionista: portafolio por cliente y comisiones.
- Reporte mensual automático para quien lo solicitó (con comisiones del comisionista y de Acciones UD).
- Dashboard de la junta: usuarios activos y registrados en tres trimestres, ingresos por fuente y mercado, volumen operado, tendencias por mercado y sector, y tipos de usuario.
- Exportación a PDF y CSV, programada o bajo demanda.
- Reconstrucción de un modelo de lectura reprocesando eventos.

### 5.3.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/reportes/usuario/resumen?desde=&hasta=` | Ganancias y pérdidas, activos y transacciones. |
| GET | `/reportes/usuario/comisiones` | Comisiones pagadas con desglose. |
| GET | `/reportes/comisionista/clientes` | Portafolio por cliente (rol comisionista). |
| GET | `/reportes/comisionista/comisiones` | Comisiones del comisionista. |
| GET | `/reportes/junta/dashboard?trimestres=3` | Métricas de negocio para la junta. |
| POST | `/reportes/exportaciones` | Genera un PDF o CSV. |
| GET | `/reportes/exportaciones/{id}` | Descarga la exportación. |
| POST | `/admin/reportes/reproyectar` | Reconstruye un modelo de lectura. |

### 5.3.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db01 · `bd_reportes`: modelos de lectura desnormalizados. |
| Almacenamiento | db02 · consultas pesadas sobre la réplica. |
| Consume | `OrdenEjecutada`, `ComisionLiquidada`, `SaldoActualizado`, `UsuarioRegistrado`, `SuscripcionActivada`, entre otros (vhost `/soporte`). |

### 5.3.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Python | Es un servicio de agregación y presentación de datos, no de alta concurrencia. pandas realiza las agregaciones por trimestre, mercado y sector en pocas líneas; WeasyPrint o ReportLab generan los PDF y matplotlib o Plotly los gráficos, todo en el mismo ecosistema. |
| 2 | Java | JasperReports es un motor de reportes empresarial maduro (plantillas, agrupaciones, PDF). No es la mejor opción porque iterar sobre agregaciones nuevas es más lento que en Python. |

Solo se presentan dos alternativas: no existe una tercera opción que aporte un beneficio real para esta necesidad.

### 5.3.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| CQRS (separación de lectura y escritura) | Un reporte trimestral pesado no bloquea ni ralentiza la creación de órdenes. |
| Modelos desnormalizados por caso de uso | El dashboard de la junta no requiere joins entre bases de otros servicios. |
| Consistencia eventual explícita | Cada reporte indica hasta qué momento está actualizado. |
| Reconstrucción desde eventos | Si cambia la definición de un reporte, se reproyecta a partir de los eventos. |

---

## 5.4 ms14 — Procesador de logs

| Campo | Valor |
|---|---|
| Dominio | Transparencia |
| Lenguaje recomendado | Perl |
| Requerimientos relacionados (preliminar) | RF-73; RNF-09 y RNF-17 |

### 5.4.1 Propósito

Implementa el patrón tubería y filtro sobre los logs técnicos: los toma de Loki (o de los archivos diarios), los transforma por etapas y los indexa en Elasticsearch para monitoreo, optimización y prevención de fraude técnico.

### 5.4.2 Funcionalidades

- Lectura de los logs del día desde Loki o directamente desde los archivos planos de db15.
- Filtro *parsear*: expresiones regulares según el formato de cada servicio.
- Filtro *normalizar*: esquema común (hora, servicio, nivel, usuario, traceId, evento).
- Filtro *enriquecer*: rol, mercado, sector y datos de contexto.
- Filtro *clasificar*: errores, accesos y rendimiento.
- Detección de patrones técnicos (accesos no autorizados repetidos, latencias altas, errores en ráfaga) y publicación de `AlarmaTecnica`.
- Indexación en Elasticsearch (`logs-*`) con identificador determinista por línea.
- Ejecución diaria por lotes y reproceso de un día puntual.

### 5.4.3 Interfaces

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/admin/tuberia/ejecutar?fecha=` | Procesa o reprocesa un día. |
| GET | `/admin/tuberia/estado` | Última ejecución, líneas procesadas y errores. |
| GET, PUT | `/admin/tuberia/filtros` | Activa, desactiva u ordena filtros. |

### 5.4.4 Datos, eventos e integraciones

| Aspecto | Detalle |
|---|---|
| Almacenamiento | db15 · archivos planos diarios (lectura). |
| Almacenamiento | db07 · Loki (lectura mediante LogQL). |
| Almacenamiento | db06 · índices `logs-*` (escritura). |
| Publica | `AlarmaTecnica`. |

### 5.4.5 Alternativas tecnológicas

| Orden | Lenguaje | Justificación |
|---|---|---|
| 1 | Perl | El trabajo central es transformar texto línea a línea con expresiones regulares sobre formatos heterogéneos, que es el caso para el que Perl fue diseñado: las expresiones regulares son parte del lenguaje, los filtros quedan cortos y CPAN ofrece módulos para JSON y HTTP. Para el volumen de logs de esta plataforma, la expresividad pesa más que el throughput. |
| 2 | Go | Si el volumen crece, Go ofrece mucho más throughput y permite una tubería y filtro literal: una goroutine por filtro conectadas por canales. No es la mejor opción hoy porque escribir y ajustar parsers de texto es más verboso que en Perl. |
| 3 | Python | Buen soporte de expresiones regulares y de librerías de datos para la detección de patrones. No es la mejor opción porque es más lento que Go en parseo masivo y menos expresivo que Perl para expresiones regulares. |

### 5.4.6 Principios de diseño

| Principio | Qué facilita en este servicio |
|---|---|
| Tubería y filtro | Cada etapa es independiente, reemplazable y se prueba por separado. |
| Composición sobre modificación | Un formato nuevo es un filtro nuevo en la cadena, no un cambio en los existentes. |
| Procesamiento por lotes idempotente | Reprocesar un día no duplica documentos gracias al identificador determinista. |
| Observabilidad separada de la evidencia de negocio | Los logs sirven para operar y optimizar; la evidencia legal proviene de los eventos de ms09. |

### 5.4.7 Observaciones

Como alternativa de no construir, Logstash o Vector implementan tuberías de filtros listas para usar. Un ms14 propio se justifica si se busca mostrar el patrón de forma explícita.
