# 2026-11-05 · Sprint 4 · Comprar y vender (CU-02, CU-10, CU-16, CU-22)

## Flujo de punta a punta
1. **Fondos (ms06 + ms01):** el usuario pide un código (`POST /api/fondos/otp`), ms01 lo envía por
   el canal del MFA atado a la operación y al monto; con el código, ms06 acredita el saldo y publica
   `FondosDepositados` → ms05 crea la transferencia ACH en su cuenta de Alpaca.
2. **Orden (ms04):** previsualización (ms02 acción y horario, ms03 precio, ms06 comisión y saldo) →
   confirmación → reserva síncrona en ms06 → `OrdenLista`. Con el mercado cerrado queda en cola
   (confirmación explícita) y se libera al abrir.
3. **Ejecución (ms05):** envía a Alpaca con `client_order_id` = `ordenId`, consulta cada segundo y
   publica `OrdenEjecucionParcial`/`OrdenEjecutada` por porción, u `OrdenRechazada`.
4. **Liquidación (ms06) y estado (ms04):** cada porción mueve saldo, posición y comisión (inbox +
   referencia única); ms04 pasa la orden a EN_EJECUCION/EJECUTADA. Rechazo → ms06 libera la reserva.
5. **Frontend:** Operar, confirmación, Mis órdenes, detalle con seguimiento, Portafolio y Fondos.

## Correcciones de interoperabilidad encontradas
- ms05 exigía el sobre anidado (`datos`) y descartaba los eventos reales (planos) de ms01.
- `CuentaBrokerCreada` de ms05 no traía `cuentaExternaId`/`estado`, que es lo que lee ms01.
- En la VPS no corrían ni el publicador del outbox ni el trabajador de cuentas de ms05: el sandbox
  tenía 0 cuentas. Nuevo servicio `ms05-trabajador` en inf04.
- Contrato E18: la división es 60 % plataforma / 40 % comisionista (decía 40/60).
- Eventos nuevos E30 `FondosDepositados` y E31 `FondosRetirados` (ms06 → ms05), enlazados en inf05.

## Calidad
| Repo | Pruebas | Cobertura | Linters |
|---|---|---|---|
| ms04 | 40 (PostgreSQL real) | 88 % | javac -Werror, Checkstyle, PMD |
| ms05 | 62 | 83 % | compileall, Ruff, Pylint |
| ms06 | 48 (PostgreSQL real) | 96,6 % | javac -Werror, Checkstyle, PMD |
| ms01 | verify completo | ≥ 80 % | javac -Werror, Checkstyle, PMD |
| FrontEnd | 230 | 87 % | tsc, ESLint, Prettier, build |

No se probó todavía la cadena completa contra RabbitMQ y Alpaca juntos: queda para la VPS (S4-12).
