# 10. Decisiones transversales y pendientes

*Acciones UD — Catálogo de Arquitectura · Documento 10 · Versión 1.0*

## 10.1 Decisiones transversales

| ID | Decisión | Descripción | Componentes afectados |
|---|---|---|---|
| DT-01 | Outbox transaccional | Todo microservicio que publica guarda el evento en su tabla `outbox` en la misma transacción que el cambio de estado; un proceso independiente lo publica en inf02. Si RabbitMQ no está disponible, los eventos esperan en la base y no se pierden. | Todos los publicadores |
| DT-02 | Inbox e idempotencia | Los consumidores que mueven dinero o estados registran el `event_id` procesado en una tabla `inbox` de su base, de modo que un evento duplicado no se aplica dos veces. | ms04, ms05, ms06 |
| DT-03 | Saga orquestada | ms04 orquesta: reserva síncrona en ms06, evento `OrdenLista` hacia ms05, y liquidación ante `OrdenEjecutada` o compensación (liberación de la reserva) ante `OrdenRechazada`. | ms04, ms05, ms06 |
| DT-04 | Órdenes condicionales en el broker | Las órdenes limit y stop se envían como órdenes nativas a Alpaca cuando el tipo lo permite; no se disparan internamente. ms07 solo notifica alertas. | ms05, ms07 |
| DT-05 | Órdenes fuera de horario | La orden se guarda en db01 como encolada y se libera al recibir `MercadoAbierto`; no espera dentro de RabbitMQ. | ms02, ms04 |
| DT-06 | Dos instancias de Redis | db04 volátil (caché y Pub/Sub) y db05 persistente (MFA, revocación, locks, índice de alertas), porque sus políticas de memoria son incompatibles. | db04, db05 |
| DT-07 | Separación de lecturas y escrituras | Escrituras y lecturas inmediatas al primario (db01); lecturas pesadas a la réplica (db02). | db01, db02, ms04, ms06, ms10 |
| DT-08 | Un nodo de RabbitMQ con dos vhosts | Riesgo aceptado, mitigado con outbox, límites por cola, DLQ y Shovel de `/critico` a `/soporte`. Evolución prevista: clúster de tres nodos con quorum queues. | inf02 |
| DT-09 | Canales separados por tipo de dato | Eventos de negocio por RabbitMQ con outbox; datos efímeros (precios, reparto por usuario) por Redis Pub/Sub. | inf02, db04 |
| DT-10 | Base de datos por servicio | Una base lógica y un usuario por servicio dentro de una instancia PostgreSQL, normalizada en tercera forma normal. | db01 |

## 10.2 Riesgos aceptados

| Riesgo | Mitigación |
|---|---|
| RabbitMQ en un solo nodo es un punto único de falla. | Outbox en publicadores, colas durables, volumen persistente (db14) y `hostname` fijo. |
| Datos de mercado gratuitos limitados a IEX. | Puerto `ProveedorCotizaciones` en ms03 que permite cambiar de proveedor. |
| Despliegue en una sola VPS. | Respaldos diarios en db16 con copia fuera de la VPS. |

## 10.3 Pendientes por verificar

| ID | Tema | Componentes afectados |
|---|---|---|
| PV-01 | Alcance de bolsas: con Alpaca solo se cubren bolsas de EE. UU.; LSE, TSE y ASX requieren otro proveedor o quedar fuera del alcance (acta de constitución). | ms02, ms03, ext02 |
| PV-02 | Cobertura de la Broker API de Alpaca en los SDK de Go y .NET. | ms05 |
| PV-03 | Tipos de orden nativos en Alpaca: confirmar cuáles se envían directamente (limit, stop, take profit, trailing stop). | ms04, ms05 |
| PV-04 | Estado de soporte de Promtail frente a Grafana Alloy. | inf03 |
| PV-05 | Cuotas vigentes de los planes gratuitos de Alpha Vantage, Polygon.io y Twilio. | ms03, ms08 |
| PV-06 | Mecanismo de validación del JWT: `auth_request`, OpenResty o validación en cada servicio. | inf01, ms01 |
| PV-07 | Tiempo de retención legal del histórico. | db06, db07, db16 |
| PV-08 | Alcance del escenario 6 tras la negociación con el cliente (nivel de acceso del comisionista y tipo de acuerdo continuo o puntual). | ms12 |
