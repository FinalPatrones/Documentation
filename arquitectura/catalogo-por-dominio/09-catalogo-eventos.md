# 9. Catálogo de eventos

*Acciones UD — Catálogo de Arquitectura · Documento 09 · Versión 1.0*

La solución usa dos canales de comunicación asíncrona:

| Canal | Uso | Garantías |
|---|---|---|
| RabbitMQ (inf02) | Eventos de negocio. | Durables, con outbox en el publicador, DLQ y publisher confirms. |
| Redis Pub/Sub (db04) | Datos efímeros en tiempo real (precios y reparto por usuario). | Sin persistencia: un mensaje perdido lo reemplaza el siguiente. |

Los precios en tiempo real nunca viajan por RabbitMQ. Los eventos publicados en el vhost `/critico` se copian al vhost `/soporte` mediante el plugin Shovel (ver documento 06, sección 6.3).

## 9.1 Eventos por dominio publicador

| Evento | Publicador | Consumidores | Canal |
|---|---|---|---|
| `UsuarioRegistrado` | ms01 | ms05, ms08, ms09, ms10 | `/critico` → `/soporte` |
| `PreferenciasActualizadas` | ms01 | ms08, ms10 | `/soporte` |
| `UsuarioEstadoCambiado` | ms01 | ms04, ms09, ms13 | `/critico` → `/soporte` |
| `MercadoAbierto`, `MercadoCerrado` | ms02 | ms04, ms08 | `/critico` → `/soporte` |
| `HorarioMercadoCambiado` | ms02 | ms04, ms08, ms09 | `/critico` → `/soporte` |
| `ticks.{ticker}` | ms03 | ms07, ms13 | Redis Pub/Sub (db04) |
| `FluctuacionSignificativa` | ms03 | ms08 | `/soporte` |
| `OrdenCreada` | ms04 | ms09, ms12 | `/critico` → `/soporte` |
| `OrdenLista` | ms04 | ms05 | `/critico` |
| `OrdenEstadoCambiado` | ms04 | ms08, ms09, ms10, ms13 | `/critico` → `/soporte` |
| `OrdenCancelada` | ms04 | ms06, ms08, ms09 | `/critico` → `/soporte` |
| `OrdenEjecutada`, `OrdenEjecucionParcial` | ms05 | ms04, ms06, ms08, ms09, ms10 | `/critico` → `/soporte` |
| `OrdenRechazada` | ms05 | ms04, ms06, ms08, ms09 | `/critico` → `/soporte` |
| `CuentaBrokerCreada` | ms05 | ms01, ms08 | `/critico` → `/soporte` |
| `SaldoActualizado`, `PortafolioActualizado` | ms06 | ms08, ms10, ms13 | `/critico` → `/soporte` |
| `ComisionLiquidada` | ms06 | ms09, ms10 | `/critico` → `/soporte` |
| `AlertaDisparada` | ms07 | ms08, ms13 | `/soporte` |
| `SuscripcionActivada`, `SuscripcionCancelada`, `PagoFallido` | ms11 | ms01, ms07, ms08, ms10 | `/critico` → `/soporte` |
| `AsociacionCreada`, `PropuestaCreada`, `PropuestaAprobada` | ms12 | ms08, ms09 | `/soporte` |
| `OrdenFirmada` | ms12 | ms04, ms09 | `/critico` → `/soporte` |
| `AnomaliaDetectada` | ms09 | ms08 | `/soporte` |
| `UsuarioRestringido`, `RestriccionLevantada` | ms09 | ms01, ms04, ms08 | `/critico` → `/soporte` |
| `AlarmaTecnica` | ms14 | ms08 | `/soporte` |
| `usuario.{id}` | ms13 | ms13 (otras instancias) | Redis Pub/Sub (db04) |

## 9.2 Flujo principal: saga de una orden

La saga es orquestada por ms04 y combina una llamada síncrona con eventos:

| Paso | Actor | Acción | Mecanismo |
|---|---|---|---|
| 1 | ms04 | Valida la orden y solicita la reserva de saldo o de acciones. | Llamada síncrona a `/interno/reservas` de ms06. |
| 2 | ms04 | Publica la orden lista para ejecución. | Evento `OrdenLista` (`/critico`). |
| 3 | ms05 | Envía la orden al broker y recibe su resultado. | ext01 Alpaca Broker API. |
| 4a | ms05 | Informa la ejecución; ms06 liquida y ms04 actualiza el estado. | Evento `OrdenEjecutada`. |
| 4b | ms05 | Informa el rechazo; ms06 libera la reserva (compensación) y ms04 actualiza el estado. | Evento `OrdenRechazada`. |

Si el mercado está cerrado, la orden se guarda como encolada en db01 y el paso 1 se inicia al recibir `MercadoAbierto`; la orden no espera dentro de RabbitMQ.

## 9.3 Comunicación síncrona excluida del bus

| Origen | Destino | Interfaz | Motivo |
|---|---|---|---|
| ms01 | ms08 | `POST /interno/envios/mfa` | El código MFA es un dato sensible y urgente; no debe quedar en colas, DLQ ni auditoría. |
| ms04 | ms06 | `/interno/fondos/validar`, `/interno/comisiones/calcular`, `/interno/reservas` | La reserva requiere respuesta inmediata y consistente antes de continuar la saga. |
| ms04 | ms05 | `/interno/ordenes/{id}/estado-externo`, `/interno/ordenes/{id}/cancelar` | La cancelación requiere confirmar el estado en el broker. |
