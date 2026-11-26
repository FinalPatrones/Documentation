# 1. Convenciones y visión general

*Acciones UD — Catálogo de Arquitectura · Documento 01 · Versión 1.0*

---

## 1.1 Nomenclatura de componentes

Todos los componentes se identifican con un prefijo y un número de dos dígitos. Estos identificadores se usan en todos los artefactos del proyecto.

| Prefijo | Qué identifica |
|---|---|
| `ms#` | Microservicio: lógica de negocio desplegada como contenedor propio. |
| `db#` | Cualquier almacenamiento: base relacional o no relacional, caché, motor de búsqueda, almacén de logs o volumen. |
| `inf#` | Pieza de infraestructura sin lógica de negocio. |
| `ext#` | API externa consumida por la solución. |

## 1.2 Dominios funcionales

Los microservicios se agrupan en cinco dominios. Cada dominio tiene un color propio en el diagrama de referencia (documento 00, Figura 1).

| Dominio | Microservicios | Responsabilidad |
|---|---|---|
| Cuenta | ms01, ms11, ms12 | Quién es el usuario, qué puede hacer y qué contrató: identidad, perfil, suscripción y asesoría. |
| Mercado | ms02, ms03, ms07 | Qué se puede operar, cuándo y a qué precio: mercados, cotizaciones y alertas. |
| Trading | ms04, ms05, ms06 | El dinero y las órdenes: creación, ejecución en el broker, portafolio, fondos y comisiones. |
| Transparencia | ms08, ms09, ms10, ms14 | Que todo quede informado, registrado y medible: notificaciones, auditoría, reportes y logs. |
| Plataforma | ms13 | Piezas transversales sin dominio de negocio: tiempo real, entrada, mensajería y contenedores. |

## 1.3 Tecnologías consideradas

| Categoría | Tecnologías |
|---|---|
| Lenguajes | Python, Java, C#, Go, TypeScript (Node.js), Ruby, Perl, Elixir |
| Datos | PostgreSQL, MongoDB, Redis, Elasticsearch, Loki, volúmenes con nombre, carpetas del host (bind mounts) |
| Infraestructura | Nginx, RabbitMQ, Docker y Docker Compose, Grafana Alloy, WebSocket |
| Servicios externos | Alpaca, Alpha Vantage, Polygon.io, Twilio, SendGrid, Stripe |

En las recomendaciones de lenguaje, el símbolo **≈** indica empate técnico: cualquiera de las opciones es la mejor alternativa y la diferencia la definirá el contexto del equipo.

## 1.4 Convención de rutas

| Prefijo de ruta | Exposición | Autenticación |
|---|---|---|
| `/api/<ruta>` | Pública, a través del gateway inf01. | JWT emitido por ms01. |
| `/interno/*` | Solo red `backend`; nunca se publica en inf01. | Red interna. |
| `/webhooks/*` | Pública, a través de inf01. | Sin JWT; validada por la firma del proveedor. |

En los documentos de cada dominio las rutas se listan sin el prefijo `/api`.

## 1.5 Mapa general de microservicios

| ID | Microservicio | Dominio | Lenguaje recomendado | Almacenamiento | Externos |
|---|---|---|---|---|---|
| ms01 | Identidad y Perfil | Cuenta | Java ≈ C# | db01 (`bd_identidad`), db05 | — |
| ms02 | Mercados | Mercado | Python ≈ Ruby | db01 (`bd_mercados`), db04, db05 | — |
| ms03 | Datos de Mercado | Mercado | Go | db03 (`mdb_mercado`), db04 | ext02, ext03, ext04 |
| ms04 | Órdenes | Trading | Java ≈ C# | db01 (`bd_ordenes`), db02 | — |
| ms05 | Ejecución | Trading | Python | db01 (`bd_ejecucion`) | ext01 |
| ms06 | Portafolio y Fondos | Trading | Java ≈ C# | db01 (`bd_portafolio`), db02, db04 | — |
| ms07 | Alertas y Watchlist | Mercado | Go | db01 (`bd_alertas`), db04, db05 | — |
| ms08 | Notificaciones | Transparencia | TypeScript (Node.js) ≈ Python | db03 (`mdb_notificaciones`) | ext05, ext06 |
| ms09 | Auditoría y Cumplimiento | Transparencia | Python | db06, db01 (`bd_cumplimiento`) | — |
| ms10 | Reportes y Analítica | Transparencia | Python | db01 (`bd_reportes`), db02 | — |
| ms11 | Suscripciones | Cuenta | Ruby ≈ Python ≈ TypeScript (Node.js) | db01 (`bd_suscripciones`) | ext07 |
| ms12 | Asesoría (condicional) | Cuenta | Python ≈ Ruby | db01 (`bd_asesoria`) | — |
| ms13 | Gateway tiempo real | Plataforma | Go ≈ Elixir | db04, db05 | — |
| ms14 | Procesador de logs | Transparencia | Perl | db15, db07, db06 | — |

## 1.6 Resumen de componentes no funcionales

| Grupo | Componentes | Documento |
|---|---|---|
| Almacenamiento | db01–db07 (motores) y db08–db17 (volúmenes y carpetas del host) | 07 |
| Infraestructura | inf01 Nginx, inf02 RabbitMQ, inf03 Grafana Alloy, inf04 Docker Engine y Compose | 06 |
| Integraciones externas | ext01–ext07 | 08 |

## 1.7 Estructura de las fichas de microservicio

Cada microservicio de los documentos 02 a 06 se describe con la misma estructura:

1. **Ficha:** dominio, lenguaje recomendado y requerimientos relacionados.
2. **Propósito:** responsabilidad principal del servicio.
3. **Funcionalidades.**
4. **Interfaces (endpoints).**
5. **Datos, eventos e integraciones.**
6. **Alternativas tecnológicas:** lenguajes en orden de recomendación con su justificación.
7. **Principios de diseño:** qué facilita cada principio en el servicio.
8. **Observaciones**, cuando aplica.
