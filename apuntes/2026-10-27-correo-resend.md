# 27-oct-2026 · ext06: Resend en lugar de SendGrid

- **Decisión:** el correo transaccional de ms08 va por **Resend**. El dominio `accionesud.online` está verificado y el remitente es `no-reply@accionesud.online`. El catálogo de arquitectura (ext06) se actualizó.
- **Por qué:** el equipo ya creó la cuenta y verificó el dominio. Un envío por API (`POST https://api.resend.com/emails`) respondió 200 el 27-oct.
- **Secretos:** `RESEND_API_KEY` y `RESEND_FROM` en Infisical prod `/ms08`, con `docs/despliegue/infisical-resend.sh` (lee la llave de `repositorios/repos/.env` sin imprimirla). Pendiente de ejecutar con sesión de Infisical.
- **Código:** rama `feat/ms08/notificaciones/envio-correo-y-whatsapp`. Detalle en `repositorios/repos/ms08-Notificaciones/docs/apuntes/2026-10-27-correo-resend-y-envio-bajo-demanda.md`.
- **Nota:** con `onboarding@resend.dev` solo se puede enviar al dueño de la cuenta. Con el dominio verificado se puede enviar a cualquier destinatario.
