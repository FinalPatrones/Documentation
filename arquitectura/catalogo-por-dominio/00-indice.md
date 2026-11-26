# Acciones UD — Catálogo de Arquitectura

| Campo | Valor |
|---|---|
| Proyecto | Acciones UD — Plataforma web de day trading |
| Asignatura | Diseño Arquitectural de Software y Patrones |
| Institución | Universidad Distrital Francisco José de Caldas |
| Docente | Ing. Helio Ramírez |
| Frente de arquitectura | Daniel Mateo Ballesteros Molina, Carlos Alberto Barriga Gamez |
| Frente de requerimientos | Laura Culma, Alejandro Nuñez |
| Versión | 1.0 |
| Fecha | 12 de octubre de 2026 |
| Estado | Borrador para revisión |

---

## Control de versiones

| Versión | Fecha | Descripción |
|---|---|---|
| 1.0 | 12/10/2026 | Primera versión entregable, derivada del catálogo de trabajo del equipo de arquitectura. |

---

## 1. Propósito del documento

Este catálogo describe de forma numerada todos los componentes de la solución Acciones UD: microservicios, almacenamientos, infraestructura, integraciones externas y eventos de negocio. La numeración (ms#, db#, inf#, ext#) es la referencia común para los requerimientos, los casos de uso, el tablero de Jira y el documento de arquitectura de software (SAD).

## 2. Alcance y consideraciones

- El catálogo presenta el panorama técnico recomendado para cada componente. Los lenguajes indicados corresponden a la mejor opción técnica para cada servicio y no constituyen todavía una decisión de equipo; la selección final considerará las capacidades del equipo.
- Las referencias a requerimientos (RF-xx, RNF-xx) provienen de un barrido preliminar. Se ajustarán cuando el frente de requerimientos entregue la versión oficial de requerimientos y casos de uso.
- El microservicio ms12 (Asesoría) es condicional a la negociación del escenario 6 con el cliente.
- Este catálogo prevalece sobre los diagramas previos (vertical, componentes y despliegue), que usan nombres anteriores a la numeración actual.

## 3. Estructura del documento

| N.º | Documento | Contenido |
|---|---|---|
| 00 | [Índice](00-indice.md) | Portada, propósito, alcance y estructura. |
| 01 | [Convenciones y visión general](01-convenciones-vision-general.md) | Nomenclatura, dominios funcionales, tecnologías y mapa general de componentes. |
| 02 | [Dominio Cuenta](02-dominio-cuenta.md) | ms01 Identidad y Perfil, ms11 Suscripciones, ms12 Asesoría. |
| 03 | [Dominio Mercado](03-dominio-mercado.md) | ms02 Mercados, ms03 Datos de Mercado, ms07 Alertas y Watchlist. |
| 04 | [Dominio Trading](04-dominio-trading.md) | ms04 Órdenes, ms05 Ejecución, ms06 Portafolio y Fondos. |
| 05 | [Dominio Transparencia](05-dominio-transparencia.md) | ms08 Notificaciones, ms09 Auditoría y Cumplimiento, ms10 Reportes y Analítica, ms14 Procesador de logs. |
| 06 | [Plataforma e infraestructura](06-plataforma-infraestructura.md) | ms13 Gateway tiempo real e inf01–inf04. |
| 07 | [Almacenamiento y volúmenes](07-almacenamiento.md) | db01–db17. |
| 08 | [Integraciones externas](08-integraciones-externas.md) | ext01–ext07. |
| 09 | [Catálogo de eventos](09-catalogo-eventos.md) | Eventos de negocio, publicadores, consumidores y canal. |
| 10 | [Decisiones transversales y pendientes](10-decisiones-pendientes.md) | Decisiones que afectan a varios componentes y temas por verificar. |

## 4. Diagrama de referencia

La Figura 1 presenta la arquitectura agrupada por dominios, con la misma numeración usada en este catálogo.

![Figura 1. Arquitectura de Acciones UD por dominios](../diagrama-dominios.png)

*Figura 1. Arquitectura de Acciones UD por dominios.*

## 5. Documentos relacionados

| Documento | Ubicación |
|---|---|
| Patrones arquitectónicos | `docs/arquitectura/patrones-arquitectonicos.md` |
| Requerimientos | `docs/requerimientos/requerimientos.md` |
| Cronograma | `docs/planeacion/cronograma.md` |
| Diagramas previos | `docs/arquitectura/diagramas-previos/` |
