# 25-oct-2026 · Infisical, primer bloque de autenticación y reglas de trabajo

## Secretos en Infisical

- El `.env` estaba en `repositorios/repos/.env` (fuera de cualquier repositorio git) con credenciales de Alpaca y Twilio.
- Se cargaron en el proyecto de Infisical `fd44ab58-…` siguiendo la convención de inf05 (una carpeta por componente):
  - `/ms05`: `ALPACA_BASE_URL`, `ALPACA_CLIENT_ID`, `ALPACA_CLIENT_SECRET`, `ALPACA_CREDENTIALS_NAME` (Alpaca es ext01 y lo usa ms05).
  - `/ms08`: `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN` (Twilio es ext05 y lo usa ms08).
  - En Production (`prod`). Se verificó que los valores quedaron sin comillas.
  - **Corrección (mismo día):** también se habían cargado en `dev`; se borraron porque el proyecto DesarrolloAccionesUd usa un solo entorno, Production, al haber un único servidor.
- Las copias temporales para la carga se borraron con `shred`.

## Hallazgos al verificar las credenciales (solo lectura)

- **Twilio:** cuenta Trial activa, **sin número propio ni números verificados**. No se puede enviar un SMS real hasta tener `TWILIO_SMS_FROM` y verificar destinos.
- **Alpaca:** las credenciales son de **OAuth2 client credentials** (token en `authx.sandbox.alpaca.markets`, luego `Bearer`). Con Basic Auth la Broker API responde 401; con el token responde 200. Esto cambia el diseño del cliente de ms05.

## Primer bloque de código

- ms08 (`feat/ms08/notificaciones/envio-mfa-y-prueba`): `POST /interno/envios/mfa`, `POST /interno/envios/prueba`, buzón del modo simulado. Detalle en `repositorios/repos/ms08-Notificaciones/docs/apuntes/2026-10-25-envio-mfa-y-prueba.md`.
- ms01 (`feat/ms01/autenticacion/registro-login-mfa-jwt`): registro, login con MFA, JWT RS256, JWKS y `/auth/verificar`. Detalle en `repositorios/repos/ms01-IdentidadPerfil/docs/apuntes/2026-10-25-registro-login-mfa-jwt.md`.
- Integración verificada de punta a punta con Postman: ms01 + PostgreSQL 17 + Redis 7 (contenedores temporales, ya detenidos) + ms08 simulado.
- Decisión de interoperabilidad: ms08 en modo simulado guarda los mensajes en un buzón en memoria (`GET /interno/envios/simulados`) para que las pruebas de integración lean el código MFA. No existe en modo Twilio.

## Reglas de trabajo adoptadas

En `repositorios/CLAUDE.md`: rama `<tipo>/<ms#>/<frente>/<cambio>` en kebab-case; los commits los hacen personas; borrador del PR en `docs/pr/` (ignorada); chequeo del lenguaje + 2 linters antes de dar algo por listo; apuntes con fecha en `docs/apuntes/`; pruebas unitarias e integración en Postman; backlog por repositorio y `backlog.md` global en la raíz.

## Segunda parte (misma fecha)

- **Proyecto y entorno:** *DesarrolloAccionesUd*, solo **Production** (`prod`): hay un único servidor. Se borraron las copias en `dev`.
- **`SECRET_APP`** (nuevo en el `.env`) se cargó en `prod` `/compartidos` y es el secreto de todas las aplicaciones: Django lo recibe como `DJANGO_SECRET_KEY`, Rails como `SECRET_KEY_BASE` y ms01 como pimienta del código MFA. No sirve para firmar JWT (ms01 usa RSA).
- **Hasta hoy los `msNN.env` no venían de Infisical:** solo `/bases-datos` → `msNN.datos.env`. Se creó el rol `secretos_servicios` en inf05 (rama `feat/inf05/secretos/servicios-desde-infisical`); detalle en sus apuntes.
- **Linters:** corren en local con `Makefile` (`make calidad`) y en GitHub Actions (`calidad.yml`, runner de GitHub) en cada PR hacia `main`. Agregado en ms01, ms08 e inf05.
