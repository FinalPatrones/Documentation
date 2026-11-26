# 2026-11-08 · Tiempo real: ms03 → `ticks.{ticker}` → ms13

Decisiones que cruzan repositorios para HU-23 (precios en tiempo real). Detalle en los apuntes de cada repositorio.

## Ramas (sin commit)

| Repositorio | Rama | Qué hace |
|---|---|---|
| ms03 | `feat/ms03/streaming/ticks-redis` (worktree `repositorios/worktrees/ms03-streaming`) | Streaming de Alpaca → `ticks.{ticker}` en db04 según la demanda. |
| ms06 | `docs/ms06/eventos/payload-saldo-portafolio` | Payloads de `SaldoActualizado` y `PortafolioActualizado` en `contratos.md` (ya se publicaban). |
| inf05 | `fix/inf05/bases-datos/ms13-portafolio-actualizado` | Enlaza `PortafolioActualizado` a `ms13.eventos`. |
| ms13 | `chore/ms13/calidad/base-configuracion` | `Makefile`, linters, CI, backlog y `/salud` con db04, db05, inf02 y el JWKS de ms01. |

## Decisiones

1. **Alpaca streaming con Bearer.** El token OAuth2 (*client credentials*, credenciales de la Broker API) funciona en la cabecera `Authorization: Bearer` del handshake; el mensaje `{"action":"auth"}` responde 402. Una sola conexión de streaming por cuenta: ms03 en local con las mismas credenciales choca con la VPS (406).
2. **Demanda por `PUBSUB CHANNELS`.** ms03 se suscribe en Alpaca solo a los tickers cuyo canal `ticks.{ticker}` tiene suscriptores en db04 (tope 30, IEX gratis). No hay contrato extra entre ms13/ms07 y ms03: basta con `SUBSCRIBE ticks.{ticker}`. **Un `PSUBSCRIBE ticks.*` no cuenta como demanda.**
3. **Mensaje `ticks.{ticker}` versión 1:** `ticker`, `precio`, `tamano`, `bid`, `ask`, `precioEn`, `en`, `fuente`, montos como texto decimal; como máximo uno por ticker cada 250 ms. Contrato en `ms03-DatosMercado/contratos.md`.
4. **ms13 sin carpeta en Infisical.** Sus conexiones llegan en `ms13.datos.env` (inf05 ya lo tenía configurado) y el JWKS de ms01 es público.
5. **ms06 ya cumplía:** `SaldoActualizado` sale en todo cambio de saldo y `PortafolioActualizado` al liquidar, ambos con `usuarioId`. Solo faltaba documentarlos.

## Verificación

- ms03: `make calidad` (94,5 %), Postman 17/17 y de punta a punta contra el sandbox de Alpaca (feed `test`) con Redis real.
- ms13: `make calidad` (92,4 %) e `make integracion` con Redis, RabbitMQ y JWKS de prueba (4/4).
- inf05: `make calidad` (sintaxis, yamllint, ansible-lint *production*, unitarias).
