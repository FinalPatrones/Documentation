# Despliegue del canal de Telegram (ext08)

Bot: **@AccionesUDbot**. Interruptor único: **`TELEGRAM_ACTIVO`** en Infisical `prod` `/compartidos`.

## Secretos (ya cargados el 5-nov con `infisical-telegram.sh`)

| Carpeta | Nombre | Quién lo usa |
|---|---|---|
| `/ms08` | `TELEGRAM_BOT_TOKEN` | ms08 |
| `/compartidos` | `TELEGRAM_BOT_USUARIO` | ms01 (arma el enlace) |
| `/compartidos` | `TELEGRAM_ACTIVO` (hoy `true`) | ms01, ms08 y frontend |

## Estado del despliegue (6-nov)

| Pieza | Estado |
|---|---|
| ms01 #5 | Fusionado |
| ms08 #3 | Fusionado. El bot exige `MS01_URL`, que define el compose de inf04 |
| inf04 #8 | Fusionado. Define `MS01_URL` y carga `frontend.env`, que es opcional: sin el archivo, apagado |
| FrontEnd #16 | Fusionado |
| inf05 #13 `feat/inf05/secretos/telegram-frontend` | **Falta fusionarlo.** Escribe `frontend.env` |
| Workflow de Ansible | **Falta correrlo, después de inf05 #13.** Lleva las variables nuevas a la VPS |

Mientras falten los dos últimos, producción sigue con Telegram apagado (`{"telegramActivo":"false"}`).

**Workflow — *Actions ▸ Ansible ▸ Run workflow*, modo `aplicar`, rol `secretos_servicios`.**
Como `TELEGRAM_*` está en `/compartidos`, cambia el `.env` de **todos** los servicios y el rol **recrea todos los contenedores con imagen**: hay un corte breve. Hacerlo fuera de una demo.

## Comprobar en producción

1. `curl https://accionesud.online/config.json` → `{"telegramActivo":"true"}`.
2. Log de ms08: `Bot de Telegram activo (long polling)`, sin `Lectura de Telegram falló`.
3. En la aplicación: **Preferencias ▸ Notificaciones ▸ Vincular Telegram ▸ Abrir Telegram ▸ Iniciar**. El bot confirma; al pulsar "Ya lo pulsé", Telegram se habilita en la tabla.

## Apagar (o volver a prender)

1. `TELEGRAM_ACTIVO=false` en Infisical `/compartidos`.
2. Correr el workflow de Ansible (`aplicar`, rol `secretos_servicios`).

Resultado: el frontend oculta todo lo de Telegram, ms01 responde 404 a los enlaces y no muestra el canal, y ms08 deja de leer el bot y rechaza envíos con 503. Los vínculos y las preferencias guardadas se conservan. Si un usuario guarda sus preferencias con el canal apagado, Telegram se borra de las suyas.

## Problemas conocidos

- **`Lectura de Telegram falló: HTTP 409`:** otra instancia lee el mismo bot (por ejemplo, un ms08 local). Telegram admite un solo lector; hay que apagar el otro. Por lo mismo, ms08 no puede tener más de una réplica sin pasar a webhook.
- **Token filtrado:** `/revoke` en BotFather, actualizar `TELEGRAM_BOT_TOKEN` en Infisical y correr el workflow.
