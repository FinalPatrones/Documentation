# 2026-11-08 · Saldo apartado al encolar, vencimiento de la cola y margen del 2 %

Decisión de negocio del equipo que cruza ms04, ms06 y el frontend.

- **Antes:** con el mercado cerrado, ms04 validaba el saldo pero reservaba en ms06 solo al liberar la orden; se podían encolar varias órdenes contra el mismo saldo y al abrir se rechazaban. Las órdenes en cola no vencían. Margen a mercado: 5 %.
- **Ahora:**
  1. La reserva en ms06 se hace al confirmar, también en cola (el saldo queda en `reservado`).
  2. Una orden en cola vence a medianoche (zona del mercado) del 2.º día hábil siguiente (sin fines de semana ni feriados de ms02). ms04 la pasa a `EXPIRADA`, publica `OrdenCancelada` con `motivo: VENCIMIENTO` y ms06 devuelve lo apartado. Las órdenes ya enviadas siguen la vigencia `day` de Alpaca.
  3. Margen de compras a mercado: 2 % (cambio de precio entre la compra y la ejecución).
  4. `GET /api/ordenes/capacidad` (ms04) dice cuánto puede comprar y vender; el frontend lo muestra en Operar.
- **Ramas:** ms04 `feat/ms04/ordenes/reserva-al-encolar-vencimiento` · FrontEnd `feat/frontend/trading/capacidad-saldo-apartado`. ms06 sin cambios (ya separa disponible/reservado y compensa con `OrdenCancelada`).
- **Pendiente:** ms08 no distingue el vencimiento de una cancelación del usuario (mismo evento); evaluar `OrdenExpirada`. Salto de precio > 2 % al abrir: ms06 registra sobregiro.

Detalle en `repositorios/repos/ms04-Ordenes/docs/apuntes/2026-11-08-reserva-al-encolar-vencimiento.md` y `repositorios/repos/FrontEnd/docs/apuntes/2026-11-08-capacidad-saldo-apartado.md`.
