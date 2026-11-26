# Acciones UD — Contratos de eventos v1

S2-12 (AUD-123) · 26 oct 2026 · Complementa la sección 7 de [`catalogo-arquitectura.md`](catalogo-arquitectura.md): el catálogo dice **quién** publica y consume; este documento fija **qué viaja** (nombre, sobre y payload). El modelo relacional v1 en 3FN que respalda cada evento está en [`docs/EntidadRelación/`](../EntidadRelación/README.md).

Las suscripciones listadas salen de la topología desplegada (`inf05-Ansible`, `roles/bases_datos/defaults/main.yml`, variables `inf02_publicadores` e `inf02_consumidores`). Si se agrega un consumidor, se cambia allá y aquí.

---

## 1. Reglas comunes

### 1.1 Mensaje AMQP (inf02)

| Propiedad | Valor |
|---|---|
| Exchange | `acciones.eventos` (topic) del vhost del publicador |
| Clave de enrutamiento | el nombre del evento, tal cual (`UsuarioRegistrado`) |
| `message_id` | igual a `eventId` |
| `type` | igual a `tipo` |
| `content_type` | `application/json` · UTF-8 |
| `delivery_mode` | 2 (persistente) · publisher confirms obligatorios |
| `correlation_id` | `ordenId` en los eventos de la saga; ausente en los demás |

### 1.2 Sobre (campos de primer nivel en todo evento)

El cuerpo es un JSON **plano**: el sobre y los datos van en el mismo nivel, igual que el `UsuarioRegistrado` que ya publica ms01 (`RegistroServicio.eventoRegistrado`).

| Campo | Tipo | Obligatorio | Descripción |
|---|---|---|---|
| `eventId` | UUID | sí | Identificador único. Es el `id` de la fila de `outbox`, la clave de `inbox` y el `_id` en `auditoria-*` (ms09). |
| `tipo` | string | sí | Nombre del evento (= clave de enrutamiento). |
| `version` | entero | sí | Versión del contrato; empieza en `1`. |
| `productor` | string | sí | `ms01` … `ms14`. |
| `ocurridoEn` | fecha ISO-8601 UTC | sí | Cuándo ocurrió el hecho (no cuándo se publicó). |

> **ms01** arma este sobre con `FabricaEventos` (rama `feat/ms01/registro/datos-broker-y-verificacion`, 27 oct): es la referencia para los demás publicadores.

### 1.3 Convenciones de los datos

- Nombres en `camelCase` y en español, como en ms01.
- **Dinero, precios y cantidades como string decimal** (`"1520.35"`), nunca como número JSON: los consumidores lo leen a `BigDecimal`, `Decimal` o `NUMERIC` sin perder precisión. Moneda en `moneda` (ISO 4217, `USD` por ahora).
- IDs de agregado en UUID. Los catálogos viajan como el `codigo` de su tabla de códigos (`EJECUTADA`, `COMPRA`, `NYSE`).
- Los eventos llevan **hechos**, no órdenes a otros servicios, salvo `OrdenLista` (paso de la saga).
- **Nunca** viajan por el bus: contraseñas o hashes, códigos MFA, tokens, ni credenciales de Alpaca o Stripe. Los datos personales que viajan (correo, teléfono) quedan en ms09, que es append-only.

### 1.4 Evolución

- Un campo **opcional** nuevo no cambia la versión; los consumidores ignoran los campos que no conocen.
- Quitar o renombrar un campo, o cambiar su tipo o significado, sube `version` y, mientras haya consumidores viejos, se publican las dos versiones.

### 1.5 Entrega e idempotencia

- Publicación desde `outbox` (al menos una vez): un consumidor puede recibir el mismo `eventId` dos veces.
- ms04, ms05 y ms06 registran el `eventId` en `inbox` en la misma transacción que el efecto. Los demás deben ser idempotentes por diseño (ms09 escribe con `_id = eventId` y `op_type=create`).
- No se garantiza el orden entre eventos distintos. Si un consumidor recibe un estado viejo, lo descarta comparando la `secuencia` (eventos de orden) o la fecha `ocurridoEn`.
- Si el procesamiento falla tras los reintentos, el mensaje va a `msNN.eventos.dlq`.
- ms08 y ms09 enlazan `#` en `/soporte` y, por el Shovel, también reciben `OrdenLista`. ms08 lo ignora y ms09 lo audita.

---

## 2. Índice

| # | Evento | Productor | Vhost | Consumidores (inf02) |
|---|---|---|---|---|
| E01 | `UsuarioRegistrado` | ms01 | /critico | ms05 · ms08 · ms09 · ms10 |
| E02 | `PreferenciasActualizadas` | ms01 | /soporte | ms08 · ms09 · ms10 |
| E03 | `UsuarioEstadoCambiado` | ms01 | /critico | ms04 · ms08 · ms09 · ms13 |
| E04 | `MercadoAbierto` | ms02 | /critico | ms04 · ms08 · ms09 |
| E05 | `MercadoCerrado` | ms02 | /critico | ms04 · ms08 · ms09 |
| E06 | `HorarioMercadoCambiado` | ms02 | /critico | ms04 · ms08 · ms09 |
| E07 | `FluctuacionSignificativa` | ms03 | /soporte | ms08 · ms09 |
| E08 | `OrdenCreada` | ms04 | /critico | ms08 · ms09 · ms12 |
| E09 | `OrdenLista` | ms04 | /critico | ms05 (y ms09 por el Shovel) |
| E10 | `OrdenEstadoCambiado` | ms04 | /critico | ms08 · ms09 · ms10 · ms13 |
| E11 | `OrdenCancelada` | ms04 | /critico | ms06 · ms08 · ms09 |
| E12 | `OrdenEjecutada` | ms05 | /critico | ms04 · ms06 · ms08 · ms09 · ms10 |
| E13 | `OrdenEjecucionParcial` | ms05 | /critico | ms04 · ms06 · ms08 · ms09 · ms10 |
| E14 | `OrdenRechazada` | ms05 | /critico | ms04 · ms06 · ms08 · ms09 |
| E15 | `CuentaBrokerCreada` | ms05 | /critico | ms01 · ms08 · ms09 |
| E16 | `SaldoActualizado` | ms06 | /critico | ms08 · ms09 · ms10 · ms13 |
| E17 | `PortafolioActualizado` | ms06 | /critico | ms08 · ms09 · ms10 |
| E18 | `ComisionLiquidada` | ms06 | /critico | ms08 · ms09 · ms10 |
| E19 | `AlertaDisparada` | ms07 | /soporte | ms08 · ms09 · ms13 |
| E20 | `SuscripcionActivada` | ms11 | /critico | ms01 · ms07 · ms08 · ms09 · ms10 |
| E21 | `SuscripcionCancelada` | ms11 | /critico | ms01 · ms07 · ms08 · ms09 · ms10 |
| E22 | `PagoFallido` | ms11 | /critico | ms08 · ms09 · ms10 |
| E23 | `AsociacionCreada` | ms12 | /soporte | ms08 · ms09 |
| E24 | `PropuestaCreada` | ms12 | /soporte | ms08 · ms09 |
| E25 | `PropuestaAprobada` | ms12 | /soporte | ms08 · ms09 |
| E26 | `OrdenFirmada` | ms12 | /critico | ms04 · ms08 · ms09 |
| E27 | `AnomaliaDetectada` | ms09 | /soporte | ms08 |
| E28 | `UsuarioRestringido` | ms09 | /critico | ms01 · ms04 · ms08 |
| E29 | `RestriccionLevantada` | ms09 | /critico | ms01 · ms04 · ms08 |
| E30 | `AlarmaTecnica` | ms14 | /soporte | ms08 · ms09 |
| E31 | `FondosDepositados` | ms06 | /critico | ms05 (y ms08 · ms09 por el Shovel) |
| E32 | `FondosRetirados` | ms06 | /critico | ms05 (y ms08 · ms09 por el Shovel) |
| E33 | `TransferenciaRechazada` | ms05 | /critico | ms06 (y ms08 · ms09 por el Shovel) |
| E34 | `DatosBrokerActualizados` | ms01 | /critico | ms05 (y ms08 · ms09 por el Shovel) |

En los ejemplos de la sección 3 se omite el sobre (`eventId`, `tipo`, `version`, `productor`, `ocurridoEn`), salvo en E01. Los campos marcados con `?` pueden ser `null`.

---

## 3. Contratos

### Cuenta (ms01)

#### E01 · `UsuarioRegistrado`
Un inversionista completó el registro y **verificó su teléfono** (RF-01 · CU-08 · HU-06 CA2): ms01 lo escribe en el outbox al pasar la cuenta de PENDIENTE_VERIFICACION a ACTIVO. ms05 abre la cuenta en Alpaca Broker API (los datos personales los pide a `GET /interno/usuarios/{id}/datos-broker` de ms01), ms08 envía la bienvenida y ms10 crea la fila del usuario en sus modelos de lectura.

| Campo | Tipo | Descripción |
|---|---|---|
| `usuarioId` | UUID | `usuario.id` |
| `correo` | string | normalizado en minúsculas |
| `nombre`, `apellido` | string | |
| `telefono` | string | E.164 (`+573001234567`) |
| `roles` | string[] | códigos de `rol`, ordenados |

```json
{
  "eventId": "6f1c9a2e-3b7d-4e0a-9c55-0b8f1e2d4a11",
  "tipo": "UsuarioRegistrado",
  "version": 1,
  "productor": "ms01",
  "ocurridoEn": "2026-10-26T21:05:12.418Z",
  "usuarioId": "0b6e2f7c-5a1d-4c3e-8f90-2d7a6b1c9e34",
  "correo": "ana.perez@correo.com",
  "nombre": "Ana",
  "apellido": "Pérez",
  "telefono": "+573001234567",
  "roles": ["INVERSIONISTA"]
}
```

#### E02 · `PreferenciasActualizadas`
El usuario cambió sus preferencias de notificación (`preferencia_notificacion`) o sus intereses. Lleva la **foto completa**, no la diferencia, para que ms08 reemplace su réplica sin reconstruirla. Implementado en ms01 el 2 nov: va directo a `/soporte` y `notificaciones` trae siempre los 8 eventos del catálogo (`canales: []` = no se notifica). Eventos: `ORDEN_EJECUTADA`, `ORDEN_RECHAZADA`, `ORDEN_CANCELADA`, `MERCADO_APERTURA`, `MERCADO_CIERRE`, `SALDO_ACTUALIZADO`, `RESUMEN_DIARIO`, `ALERTA_PRECIO`; canales: `EMAIL`, `SMS`, `WHATSAPP`. Mientras un usuario no lo haya publicado nunca, ms08 aplica las predeterminadas: todos los eventos por `EMAIL`.

| Campo | Tipo | Descripción |
|---|---|---|
| `usuarioId` | UUID | |
| `notificaciones` | objeto[] | `{ "evento": <evento_notificable.codigo>, "canales": [<canal_notificacion.codigo>] }` |
| `interesesMercado` | string[] | códigos de mercado (ms02) |
| `interesesSector` | string[] | códigos de sector (ms02) |

```json
{ "usuarioId": "0b6e2f7c-…", "notificaciones": [
    { "evento": "ORDEN_EJECUTADA", "canales": ["EMAIL", "WHATSAPP"] },
    { "evento": "ALERTA_PRECIO", "canales": ["WHATSAPP"] } ],
  "interesesMercado": ["NYSE", "NASDAQ"], "interesesSector": ["TECNOLOGIA"] }
```

#### E03 · `UsuarioEstadoCambiado`
Cambió `usuario.estado` por cualquier causa (administración, restricción de ms09). Implementado en ms01 el 2 nov; los estados posibles son `ACTIVO`, `OPERACIONES_RESTRINGIDAS` e `INACTIVO` (nuevo: desactivado por un administrador). ms04 bloquea órdenes nuevas y ms13 cierra los sockets si el usuario queda restringido.

| Campo | Tipo | Descripción |
|---|---|---|
| `usuarioId` | UUID | |
| `estadoAnterior`, `estadoNuevo` | string | códigos de `estado_usuario` |
| `motivo` | string? | |
| `actorId` | UUID? | administrador; `null` si el cambio viene de un evento |

### Mercado (ms02, ms03)

#### E04 · `MercadoAbierto` · E05 · `MercadoCerrado`
Los publica el scheduler líder (`lock:scheduler-mercados`). Con `MercadoAbierto`, ms04 libera las órdenes de `orden_encolada` de ese mercado.

| Campo | Tipo | Descripción |
|---|---|---|
| `mercadoCodigo` | string | `mercado.codigo` |
| `zonaHoraria` | string | IANA (`America/New_York`) |
| `abreEn` / `cierraEn` | fecha UTC | la sesión que empieza o termina |
| `proximaApertura` | fecha UTC | solo en `MercadoCerrado` |
| `especial` | string? | `tipo_horario_especial.codigo` si la sesión es especial |

#### E06 · `HorarioMercadoCambiado`
Se registró un `cambio_horario` o un `horario_especial` (escenario 7). ms04 recalcula `orden_encolada.liberar_en` y ms08 avisa a los afectados.

| Campo | Tipo | Descripción |
|---|---|---|
| `mercadoCodigo` | string | |
| `fecha` | fecha (día) | día afectado, hora local del mercado |
| `tipoHorario` | string | `tipo_horario_especial.codigo` o `REGULAR`. **8-nov:** se llamaba `tipo`, que choca con el `tipo` del sobre (el nombre del evento) en el JSON plano; ms08 lo lee como `tipoHorario`. ms02 aún no publica E06. |
| `abreAnterior`, `cierraAnterior`, `abreNuevo`, `cierraNuevo` | hora local? | `null` = cerrado todo el día |
| `motivo` | string? | |

#### E07 · `FluctuacionSignificativa`
ms03 detectó una variación mayor que el umbral en una ventana corta. Es un hecho de mercado, no la alerta personal de un usuario (esa es E19).

| Campo | Tipo | Descripción |
|---|---|---|
| `ticker`, `mercadoCodigo` | string | |
| `precioReferencia`, `precioActual` | decimal | |
| `variacionPct` | decimal | con signo (`"-7.42"`) |
| `ventanaSegundos` | entero | |

### Trading (ms04, ms05, ms06)

Campos que se repiten en los eventos de orden: `ordenId` (UUID), `usuarioId` (UUID), `comisionistaId` (UUID?), `mercadoCodigo`, `ticker`, `lado` (`COMPRA`·`VENTA`), `tipoOrden` (`MARKET`·`LIMIT`·`STOP_LOSS`·`TAKE_PROFIT`), `cantidad` (decimal), `moneda`. Estados posibles (`estado_orden`): PENDIENTE · FIRMADA_COMISIONISTA · ENVIADA · EN_EJECUCION · EJECUTADA · CANCELADA · RECHAZADA · EXPIRADA · EN_REVISION · FALLIDA · DETENIDA.

#### E08 · `OrdenCreada`
El usuario confirmó la orden y quedó PENDIENTE. ms12 crea su `orden_por_revisar` cuando hay comisionista.

| Campo | Tipo | Descripción |
|---|---|---|
| campos comunes | | |
| `vigencia` | string | `DIA` · `GTC` · `FECHA` |
| `expiraEn` | fecha? | |
| `precioLimite`, `precioStop` | decimal? | según el tipo |
| `montoEstimado`, `comisionEstimada` | decimal | lo que el usuario vio al confirmar |
| `encolada` | booleano | `true` si el mercado estaba cerrado |
| `requiereFirma` | booleano | si espera la firma del comisionista |

#### E09 · `OrdenLista`
Paso de la saga: la reserva en ms06 ya se hizo y ms05 debe enviar la orden a Alpaca. `correlation_id` = `ordenId`.

| Campo | Tipo | Descripción |
|---|---|---|
| campos comunes | | |
| `vigencia`, `expiraEn?`, `precioLimite?`, `precioStop?` | | igual que E08 |
| `reservaId` | UUID | reserva de ms06 |
| `clientOrderId` | string | = `ordenId`; ms05 lo usa como `client_order_id` en Alpaca (idempotencia) |

ms05 obtiene la cuenta de Alpaca de su propia `cuenta_broker` usando el `usuarioId`. El evento no lleva credenciales.

#### E10 · `OrdenEstadoCambiado`
Cada fila nueva de `transicion_estado`. Es el evento que alimenta el tiempo real (ms13) y el historial (ms10).

| Campo | Tipo | Descripción |
|---|---|---|
| `ordenId`, `usuarioId`, `ticker`, `lado` | | |
| `estadoAnterior` | string? | `null` en la creación |
| `estadoNuevo` | string | |
| `actorTipo` | string | `USUARIO` · `COMISIONISTA` · `SISTEMA` · `BROKER` · `CUMPLIMIENTO` |
| `actorId` | UUID? | |
| `motivo` | string? | |
| `secuencia` | entero | `orden.version` tras el cambio; sirve para descartar estados viejos |

#### E11 · `OrdenCancelada`
La orden quedó CANCELADA (por el usuario, por vigencia o por el broker). ms06 libera la reserva.

| Campo | Tipo | Descripción |
|---|---|---|
| `ordenId`, `usuarioId`, `ticker`, `lado` | | |
| `reservaId` | UUID? | `null` si la orden no alcanzó a reservar |
| `cantidadEjecutada` | decimal | lo que alcanzó a ejecutarse antes de cancelar (`"0"` si nada) |
| `motivo` | string | `USUARIO` · `EXPIRADA` · `BROKER` · `CUMPLIMIENTO` |

#### E12 · `OrdenEjecutada` · E13 · `OrdenEjecucionParcial`
ms05 recibió un `fill` o `partial_fill` de `trade_updates`. Cada evento corresponde a **una** ejecución (fila de `ejecucion_orden` en ms04). ms06 liquida exactamente esa porción.

| Campo | Tipo | Descripción |
|---|---|---|
| campos comunes | | |
| `reservaId` | UUID | |
| `ejecucionId` | string | ID de la ejecución en Alpaca (idempotencia adicional) |
| `cantidadEjecutada` | decimal | en esta ejecución |
| `precioEjecucion` | decimal | |
| `cantidadAcumulada` | decimal | total ejecutado hasta ahora |
| `cantidadPendiente` | decimal | `"0"` en `OrdenEjecutada` |
| `ejecutadaEn` | fecha UTC | hora del broker |
| `ordenExternaId` | string | ID de la orden en Alpaca |

```json
{ "ordenId": "c3a1…", "usuarioId": "0b6e…", "comisionistaId": null, "mercadoCodigo": "NASDAQ",
  "ticker": "AAPL", "lado": "COMPRA", "tipoOrden": "LIMIT", "cantidad": "10", "moneda": "USD",
  "reservaId": "9d2f…", "ejecucionId": "a7e…", "cantidadEjecutada": "10", "precioEjecucion": "228.41",
  "cantidadAcumulada": "10", "cantidadPendiente": "0", "ejecutadaEn": "2026-10-27T14:31:02Z",
  "ordenExternaId": "61e6…" }
```

#### E14 · `OrdenRechazada`
El broker rechazó la orden o ms05 no pudo enviarla tras los reintentos. ms06 compensa (libera la reserva) y ms04 la pasa a RECHAZADA o FALLIDA.

| Campo | Tipo | Descripción |
|---|---|---|
| `ordenId`, `usuarioId`, `ticker`, `lado` | | |
| `reservaId` | UUID | |
| `origen` | string | `BROKER` (rechazo de Alpaca) · `ENVIO` (falla técnica → FALLIDA) |
| `codigo` | string? | código de Alpaca |
| `motivo` | string | texto que puede ver el usuario |

#### E15 · `CuentaBrokerCreada`
Alpaca respondió la solicitud de cuenta. ms01 guarda la referencia en `perfil`.

| Campo | Tipo | Descripción |
|---|---|---|
| `usuarioId` | UUID | |
| `cuentaExternaId` | string | ID de la cuenta en Alpaca |
| `estado` | string | `estado_cuenta_broker.codigo` (`SUBMITTED`, `ACTIVE`, `REJECTED`…) |
| `motivo` | string? | si fue rechazada |
| `campos` | string[]? | 12-nov, solo con `REJECTED`: campos del formulario de ms01 que Alpaca objetó (`direccion.departamento`, `numeroDocumento`…) |
| `interno` | boolean? | 12-nov, solo con `REJECTED`: el rechazo no depende del usuario (acuerdos o mapeo de ms05); lo corrige el equipo |

**Rechazo (12-nov).** Con `estado: REJECTED`, `cuentaExternaId` es `null`. ms01 guarda `motivo`, `campos` e `interno` y habilita `PUT /usuarios/me/datos-broker`. ms08 avisa siempre por correo.

#### E16 · `SaldoActualizado`
Se insertó un `movimiento` que cambia `cuenta_saldo`.

| Campo | Tipo | Descripción |
|---|---|---|
| `usuarioId` | UUID | |
| `disponible`, `reservado` | decimal | saldo **después** del movimiento |
| `moneda` | string | |
| `movimientoId` | UUID | |
| `tipoMovimiento` | string | `tipo_movimiento.codigo` |
| `monto` | decimal | con signo |
| `ordenId` | UUID? | |

#### E17 · `PortafolioActualizado`
Cambió una `posicion`. No lleva el valor de mercado: se calcula con `cot:{ticker}` (db04).

| Campo | Tipo | Descripción |
|---|---|---|
| `usuarioId`, `ticker`, `mercadoCodigo` | | |
| `cantidad` | decimal | después del cambio (`"0"` = posición cerrada) |
| `costoPromedio` | decimal | |
| `ordenId` | UUID | |
| `pygRealizada` | decimal? | solo en ventas |

#### E18 · `ComisionLiquidada`
Se cobró la comisión de una ejecución (redondeada a 2 decimales).

| Campo | Tipo | Descripción |
|---|---|---|
| `ordenId`, `usuarioId` | UUID | |
| `comisionistaId` | UUID? | |
| `base` | decimal | monto ejecutado |
| `porcentaje` | decimal | `parametro_comision` vigente (`"2.00"`) |
| `total` | decimal | |
| `partePlataforma`, `parteComisionista` | decimal | 60 % plataforma / 40 % comisionista si hay comisionista (corregido el 5-nov: decía 40/60); si no, todo a la plataforma |

#### E31 · `FondosDepositados` · E32 · `FondosRetirados` (5-nov)
ms06 registró un depósito o un retiro validado con OTP. ms05 crea la transferencia ACH en la
cuenta del usuario en Alpaca (sandbox) para que tenga poder de compra.

| Campo | Tipo | Descripción |
|---|---|---|
| `usuarioId` | UUID | |
| `movimientoId` | UUID | fila de `movimiento` en ms06 (idempotencia en ms05) |
| `monto` | decimal | positivo |
| `moneda` | string | `USD` |

#### E33 · `TransferenciaRechazada` (9-nov)
Alpaca rechazó la transferencia ACH de un depósito o retiro (límite diario, una ACH por día
hábil y sentido…) o la cuenta del usuario en el broker fue rechazada. Es la compensación de
la saga de fondos: ms06 registra el movimiento inverso (`REVERSO_DEPOSITO` o
`REVERSO_RETIRO`, referencia `REVERSO:<movimientoId>`, una sola vez) y publica
`SaldoActualizado`; ms08 avisa al usuario por el canal de `SALDO_ACTUALIZADO`. Las fallas
temporales (red, 429, 5xx) no lo publican: ms05 reintenta.

| Campo | Tipo | Descripción |
|---|---|---|
| `movimientoId` | UUID | el de E31/E32 |
| `usuarioId` | UUID | |
| `operacion` | string | `DEPOSITO` · `RETIRO` |
| `monto` | decimal | positivo |
| `moneda` | string | `USD` |
| `codigo` | string? | código HTTP de Alpaca, `CUENTA_RECHAZADA`, `RECHAZO_PREVIO` (compensación de rechazos anteriores al 9-nov) o, desde el 12-nov, `RETURNED` · `REJECTED` · `CANCELED` (Alpaca la devolvió después de aceptarla) |
| `motivo` | string | mensaje de Alpaca |

#### E34 · `DatosBrokerActualizados` (12-nov)
El usuario corrigió en ms01 los datos que Alpaca rechazó (`PUT /usuarios/me/datos-broker`, HU-08 CA3). ms05 devuelve su cuenta RECHAZADA o PENDIENTE a PENDIENTE y la vuelve a pedir con los datos de `GET /interno/usuarios/{id}/datos-broker`. No lleva datos personales.

| Campo | Tipo | Descripción |
|---|---|---|
| `usuarioId` | UUID | |

### Mercado: alertas (ms07)

#### E19 · `AlertaDisparada`
Una `regla_alerta` se cumplió (fila en `disparo_alerta`). Solo notifica: no crea órdenes.

| Campo | Tipo | Descripción |
|---|---|---|
| `reglaId`, `usuarioId` | UUID | |
| `ticker` | string | |
| `direccion` | string | `SOBRE` · `BAJO` |
| `umbral`, `precio` | decimal | |
| `recurrente` | booleano | |

### Cuenta: suscripciones y asesoría (ms11, ms12)

#### E20 · `SuscripcionActivada` · E21 · `SuscripcionCancelada`
Salen de los webhooks de Stripe ya verificados (`evento_stripe`). ms01 actualiza `perfil.premium_hasta` y ms07 actualiza `usuario_premium`.

| Campo | Tipo | Descripción |
|---|---|---|
| `usuarioId`, `suscripcionId` | UUID | |
| `plan` | string | `MENSUAL` · `ANUAL` |
| `periodoFin` | fecha UTC | hasta cuándo sigue siendo premium |
| `cancelarAlFinal` | booleano | solo en `SuscripcionCancelada`: `true` = sigue activa hasta `periodoFin` |
| `motivo` | string? | solo en `SuscripcionCancelada` |

#### E22 · `PagoFallido`
| Campo | Tipo | Descripción |
|---|---|---|
| `usuarioId`, `suscripcionId`, `pagoId` | UUID | |
| `monto`, `moneda` | | |
| `intento` | entero | |
| `proximoIntento` | fecha? | |

#### E23 · `AsociacionCreada` · E24 · `PropuestaCreada` · E25 · `PropuestaAprobada`
Escenario 6 (condicional). Solo informan; no cambian estado en otros servicios.

| Evento | Campos |
|---|---|
| `AsociacionCreada` | `asociacionId`, `clienteId`, `comisionistaId`, `tipoAcuerdo` (`CONTINUO`·`PUNTUAL`) |
| `PropuestaCreada` | `propuestaId`, `asociacionId`, `clienteId`, `comisionistaId`, `venceEn`, `ordenes` (n.º de órdenes) |
| `PropuestaAprobada` | `propuestaId`, `clienteId`, `comisionistaId`, `aprobadaEn` |

#### E26 · `OrdenFirmada`
El comisionista firmó la orden (`firma`). ms04 la pasa a FIRMADA_COMISIONISTA y continúa la saga.

| Campo | Tipo | Descripción |
|---|---|---|
| `ordenId`, `clienteId`, `comisionistaId`, `firmaId` | UUID | |
| `firmadaEn` | fecha UTC | |

### Transparencia (ms09, ms14)

#### E27 · `AnomaliaDetectada`
| Campo | Tipo | Descripción |
|---|---|---|
| `alertaId` | UUID | `alerta_anomalia.id` |
| `regla` | string | `regla_anomalia.codigo` (spoofing, wash trading…) |
| `severidad` | string | `BAJA` · `MEDIA` · `ALTA` |
| `usuarioId` | UUID? | |
| `evidencias` | entero | n.º de documentos en `evidencia_alerta` |

ms08 la envía solo a los usuarios con rol `OFICIAL_CUMPLIMIENTO`.

#### E28 · `UsuarioRestringido` · E29 · `RestriccionLevantada`
Origen: `restriccion_usuario`. ms01 cambia el estado (y publica E03), ms04 bloquea o desbloquea las órdenes nuevas.

| Campo | Tipo | Descripción |
|---|---|---|
| `restriccionId`, `usuarioId` | UUID | |
| `investigacionId` | UUID? | |
| `motivo` | string | |
| `hasta` | fecha? | solo en `UsuarioRestringido`; `null` = indefinida |
| `actorId` | UUID | oficial de cumplimiento |

#### E30 · `AlarmaTecnica`
ms14 encontró un patrón técnico grave en los logs.

| Campo | Tipo | Descripción |
|---|---|---|
| `componente` | string | `ms#` / `inf#` / `db#` |
| `nivel` | string | `ADVERTENCIA` · `CRITICA` |
| `regla` | string | qué filtro la disparó |
| `mensaje` | string | |
| `ocurrencias` | entero | en la ventana |
| `ventanaSegundos` | entero | |

---

## 4. Mensajes de Redis Pub/Sub (db04)

No son eventos de negocio: no tienen outbox, ni `eventId`, ni se auditan. Si uno se pierde, el siguiente lo reemplaza.

| Canal | Publica | Cuerpo |
|---|---|---|
| `ticks.{ticker}` | ms03 | `{ "ticker": "AAPL", "precio": "228.41", "bid": "228.40", "ask": "228.43", "volumen": "1200", "en": "2026-10-27T14:31:02.118Z" }` |
| `usuario.{id}` | ms13 | `{ "tipo": "OrdenEstadoCambiado", "datos": { … } }`: reenvío del evento ya recibido de RabbitMQ a las otras instancias de ms13 |

---

## 5. Diferencias con el catálogo detectadas al escribir los contratos

| # | Diferencia | Qué se tomó |
|---|---|---|
| 1 | El catálogo (§7) pone `PagoFallido` entre lo que consumen ms01 y ms07; inf02 no lo enlaza a esos servicios. | inf02: ms01 y ms07 no lo necesitan (el estado premium cambia con `SuscripcionCancelada`). |
| 2 | El catálogo dice que ms04 consume `MercadoAbierto` y `HorarioMercadoCambiado`; inf02 además le enlaza `MercadoCerrado`, `OrdenFirmada`, `UsuarioRestringido` y `RestriccionLevantada`. | inf02 (es más completo). |
| 3 | `OrdenLista` figura solo en `/critico`, pero el Shovel copia `#` y ms08/ms09 lo reciben en `/soporte`. | Se acepta: ms08 lo ignora y ms09 lo audita. |
| 4 | El catálogo pone a ms13 como consumidor de `PortafolioActualizado`; inf02 solo le enlaza `SaldoActualizado`. | inf02. Si el portafolio en tiempo real lo necesita, se agrega `PortafolioActualizado` a ms13 en inf05. |
| 5 | El `UsuarioRegistrado` implementado en ms01 no tenía `version` ni `productor`. | Resuelto el 27 oct (AUD-133). |
