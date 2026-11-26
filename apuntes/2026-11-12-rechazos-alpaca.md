# Rechazos de Alpaca: corrección de datos y sincronización de montos — 12 nov 2026

## Hallazgo en producción (revisión de bd_ejecucion, bd_portafolio y la Broker API)

- **Cuentas:** 3 rechazadas, 4 activas y 1 de prueba creada directamente en Alpaca.
  - `invalid agreement: habeas_datos`: desde el 11-nov, **todo registro nuevo** falla, porque ms05 enviaba a Alpaca el acuerdo de la política de datos.
  - `state must contain only alphanumeric…`: "Bogotá D.C.".
- **Transferencias:** de 8 depósitos, solo 2 llegaron a Alpaca.
  - 4 fallaron por cuenta rechazada (revertidos).
  - 2 fallaron por los límites del sandbox: USD 50.000 por día y 1 ACH por día hábil. Fueron **anteriores a la compensación del 9-nov y nunca se revirtieron**: ms06 muestra USD 1.010.000 que no existen en Alpaca.
- **Órdenes:**
  - 5 rechazadas por `insufficient buying power` (consecuencia del punto anterior);
  - 4 limit vencidas (`expired`), que ms05 guarda como RECHAZADA;
  - 1 fallida por cuenta rechazada.
- **Ningún aviso al usuario:** ms01 no se enteraba del rechazo de la cuenta y no había forma de corregir los datos.

## Decisiones

1. **ms05 no envía acuerdos que Alpaca no conoce** y deja `state` sin puntuación.
2. **Rechazo de cuenta = E15 `CuentaBrokerCreada` con `estado: REJECTED`.**
   - `campos` (campos del formulario de ms01 que Alpaca objetó) e `interno` (lo corrige el equipo).
   - No es un evento nuevo: el contrato ya preveía `REJECTED` y `motivo`, y ms01 ya consumía E15.
3. **E34 `DatosBrokerActualizados` `{ usuarioId }`.**
   - ms01 lo publica cuando el usuario corrige sus datos en `PUT /usuarios/me/datos-broker`.
   - ms05 lo consume y reintenta la cuenta, leyendo los datos de nuevo por la red interna.
   - Binding nuevo en inf05.
4. **Sincronización de montos sin intervención (ms05):**
   - el trabajador publica sola la compensación de todo rechazo pendiente (`rechazo_publicado`);
   - sigue las transferencias aceptadas hasta `COMPLETE` y compensa las que Alpaca devuelve, rechaza o cancela después.
5. **Aviso al usuario (ms08):**
   - siempre por correo (más los canales de saldo), con los campos a corregir y el enlace a `/app/perfil/datos-broker`;
   - si es interno, "en revisión".
6. **Frontend:** pantalla de corrección con los campos objetados marcados y aviso en el perfil.

## Efecto esperado al desplegar

- **Laura (`9fdefe00`):**
  - se revierte USD 1.000.000;
  - su disponible queda en -40,80 mientras siga reservada la orden `bab75bc4`;
  - cuando Alpaca rechace esa orden, queda en 0, igual que en Alpaca.
- **Mateo Molina (`762be3e0`):** se revierte USD 10.000 y queda en 6.565,80 (Alpaca: 6.635,09; la diferencia es la comisión interna).
- **Mateo, Carlos y "Michael Scott":** sus cuentas se reintentan solas, sin que tengan que corregir nada. Deben volver a depositar.

## Pendientes

- Corregir datos con la cuenta ya ACTIVA: requiere `PATCH /v1/accounts` en ms05.
- Seguir los cambios de estado de la cuenta después de `SUBMITTED`.
- ms05 guarda las órdenes `expired` como RECHAZADA; los estados del enunciado las distinguen.
- `make calidad DOCKER=1` del FrontEnd no corre typecheck, lint ni pruebas.
