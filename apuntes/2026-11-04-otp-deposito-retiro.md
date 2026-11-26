# 2026-11-04 · Código de un solo uso de depósitos y retiros (ms01 ↔ ms06)

Tareas AUD-195 (ms01 + ms08) y AUD-218 (apoyo de AUD-144). Detalle en los apuntes de cada repositorio:

- `repositorios/repos/ms01-IdentidadPerfil/docs/apuntes/2026-11-04-otp-operaciones.md`
- `repositorios/repos/ms06-PortafolioFondos/docs/apuntes/2026-11-04-otp-deposito-retiro.md`

## Flujo

```
frontend ──POST /api/fondos/otp {operacion, monto}──▶ inf01 ──(auth_request ms01, X-Usuario-*)──▶ ms06
ms06 ──POST /interno/usuarios/{id}/otp {operacion, referencia: "USD:150.50"}──▶ ms01 ──POST /interno/envios/mfa──▶ ms08 ──▶ correo
frontend ──POST /api/fondos/{depositos|retiros} {monto, codigoOtp} + Idempotency-Key──▶ ms06   (AUD-144, pendiente)
ms06 ──POST /interno/usuarios/{id}/otp/verificar {operacion, referencia, codigo}──▶ ms01 (204 y lo consume)
ms06 ──▶ ms05 (transferencia, AUD-194) ──▶ libro + SaldoActualizado por outbox
```

## Decisiones que cruzan repositorios

- **Nada viaja por RabbitMQ.** El código va por llamadas síncronas en la red backend, como el MFA (decisión del catálogo para los códigos).
- **ms01 es dueño del código.** Lo genera, guarda el hash con TTL en db05 (`otp:{operacion}:{userId}`), cuenta los intentos, aplica la espera y lo consume. ms06 nunca ve el código salvo en tránsito (lo recibe del usuario y lo reenvía), y no lo guarda ni lo registra.
- **El código queda atado al monto.** ms06 arma la referencia `USD:<monto con 2 decimales>` igual al pedir y al validar; ms01 la mezcla en el HMAC.
- **Solo un inversionista ACTIVO** mueve dinero. ms06 lo revisa con las cabeceras de inf01 y ms01 con el estado actual de la base. Los restringidos quedan fuera (HU-07 CA3).
- **Responsabilidades sin cambios.** ms06 sigue siendo el único que mueve saldo; ms01 solo da el segundo factor (HU-10 CA4, que ya era suyo en el backlog de ms01).
