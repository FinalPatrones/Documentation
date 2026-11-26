# 26-oct-2026 · Nginx, frontend y despliegue de la autenticación

## Pedido

Configurar Nginx, llevar al frontend todo lo de autenticación, dejar el dominio como variable de Infisical (hoy la IP) y preparar el despliegue. Twilio está en sandbox y el único número registrado es +573192075462.

## Decisiones globales

- **MFA por WhatsApp sandbox.** En Trial, Twilio solo envía por SMS sus plantillas predefinidas (error 572006), no nuestro texto; WhatsApp sandbox sí, dentro de la sesión de 24 h que abre el usuario. `MS01_MFA_CANAL=whatsapp` en ms01 (variable nueva) y modo `twilio` en ms08.
- **`DOMINIO_PUBLICO`** en Infisical `/compartidos` (= `51.161.102.40`): lo usa el `server_name` de Nginx (inf05) y lo reciben todos los servicios. El frontend no lo necesita (mismo origen).
- **inf01 valida el JWT con `auth_request`** contra ms01 y entrega `X-Usuario-*` a los servicios (PV-06 resuelto).
- **Sesión del frontend: token solo en memoria** (RNF-04, decisión 6 del inventario).
- **Llave RSA del JWT estable** en Infisical `/ms01`, para que los tokens sobrevivan reinicios.
- Las ramas de ms01 y ms08 del 25-oct ya estaban en `main`; lo que quedó sin commit (CI, Makefile, docs) pasó a ramas nuevas desde `main`.

## Correcciones

- El teléfono del entorno de Postman de ms08 tenía un dígito errado (…065462 → …075462).
- La escritura en Infisical desde el asistente fue bloqueada por permisos: los valores quedaron en `docs/despliegue/infisical-valores.sh` para que los cargue el equipo.

## Verificación

Entorno local equivalente a la VPS: Nginx 1.28 con la configuración de inf04, ms01 (8101), ms08 simulado (8108), PostgreSQL 17, Redis 7 y la imagen de producción del frontend (8100).

- Postman: gateway 15/15 · ms01 22/22 · ms08 14/14.
- Navegador (Playwright): registro → login → MFA incorrecto/correcto → inicio → recarga sin sesión, almacenamiento vacío; formulario sin desborde en 390 px.
- Cabeceras `X-Usuario-*`: llegan las del token; las que manda el cliente se descartan.
- `make calidad` en ms01, ms08, inf04, inf05 y FrontEnd: OK.

Guía: `docs/despliegue/guia-autenticacion.md`.
