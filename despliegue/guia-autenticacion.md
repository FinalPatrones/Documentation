# Guía de despliegue · Autenticación de punta a punta (26-oct-2026)

Lleva a la VPS (`51.161.102.40`, por ahora sin dominio) el registro, el login con MFA por WhatsApp, la validación del JWT en Nginx y las pantallas del frontend. Todo está en ramas **sin commit**; los commits, PR y merges los hace el equipo. Cada push a `main` despliega solo ese repo.

## 0. Antes de empezar

| Qué | Cómo | Por qué |
|---|---|---|
| Valores en Infisical | `bash docs/despliegue/infisical-valores.sh` (desde `ProyectoFinal`, con sesión de `infisical login`) | Carga `DOMINIO_PUBLICO`, la configuración de Twilio sandbox en `/ms08`, `MS01_MFA_CANAL=correo` y genera la llave RSA del JWT en `/ms01` (solo si no existe). |
| Sesión del sandbox de WhatsApp | Desde el celular que recibirá el código (+573192075462), enviar al **+1 415 523 8886** el mensaje `join <palabra>` que muestra la consola de Twilio (Messaging ▸ Try it out ▸ WhatsApp). | Twilio Trial solo entrega texto propio por WhatsApp dentro de las 24 h siguientes a ese mensaje. Repetirlo antes de cada demo. |

## 1. Orden de los merges

| # | Repo · rama | Al hacer merge a `main` | Verificación |
|---|---|---|---|
| 1 | **inf05-Ansible** · `feat/inf05/secretos/servicios-desde-infisical` | El workflow de Ansible aplica: `server_name 51.161.102.40 _`, escribe `/srv/acciones-ud/config/msNN.env` desde Infisical y recrea ms01, ms08 y los servicios Django/Rails con imagen. En el PR, revisar el `--check --diff`. | En la VPS: `sudo grep -c = /srv/acciones-ud/config/ms08.env` (> 0) · `curl -s localhost:8108/interno/envios/simulados` → 404 (modo Twilio). |
| 2 | **ms08-Notificaciones** · `feat/ms08/notificaciones/whatsapp-sandbox-y-calidad` | CD de ms08 (sin cambios de código; CI, cobertura y docs). | `curl http://51.161.102.40/salud/ms08` → 200. |
| 3 | **ms01-IdentidadPerfil** · `feat/ms01/autenticacion/mfa-whatsapp-y-calidad` | CD de ms01: canal WhatsApp y claim `nombre`; usa la llave RSA de Infisical (los tokens sobreviven reinicios). | `curl http://51.161.102.40/salud/ms01` → 200. |
| 4 | **inf04-Despliegue** · `feat/inf04/inf01/auth-request-y-limites` | `instalar.sh`: Nginx con `auth_request`; si `nginx -t` falla, restaura la configuración anterior y el job falla. | `curl -s -o /dev/null -w '%{http_code}' http://51.161.102.40/api/usuarios/me` → **401** · `/api/auth/verificar` → **404**. |
| 5 | **FrontEnd** · `feat/frontend/autenticacion/registro-login-mfa` | CD del frontend. | Abrir `http://51.161.102.40/registro`. |

Entre los pasos 1 y 3 el login puede responder 503. ms08 ya queda en modo Twilio, pero el ms01 desplegado todavía pide el código por SMS, que Twilio Trial no permite. Conviene hacer los merges seguidos.

El orden importa en dos puntos:
- **inf05 va antes que ms01 y ms08.** Así esos servicios arrancan ya con `ms01.env` (canal y llave) y `ms08.env` (Twilio).
- **inf04 va antes que el frontend.** Así las rutas protegidas ya se validan en el gateway. Si se invierte, el frontend funciona igual.

## 2. Prueba de humo en la VPS

1. En `http://51.161.102.40/registro`, crear una cuenta con el teléfono **+573192075462**, que es el único número en el sandbox.
2. Iniciar sesión: debe llegar el código por WhatsApp; ingresarlo y ver "Hola, <nombre>" en `/app/inicio`.
3. Desde un equipo con el repo inf04, recorrer el gateway completo con el código que llegó:

   ```bash
   make integracion BASE_URL=http://51.161.102.40 CODIGO=NNNNNN
   ```

   La colección registra su propio usuario. El `telefono` del entorno de Postman debe ser el número del sandbox, y el código debe ser el de ese login.

## 3. Si algo falla

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| Login responde 503 "No pudimos enviar el código" | La sesión del sandbox venció (más de 24 h) o el número no está unido. En los logs de ms08 aparece `código 21654` o `63016`. | Reenviar `join <palabra>` y repetir. |
| Toda ruta `/api/*` responde 500 | ms01 caído (auth_request no tiene a quién preguntar). | `docker compose -f /srv/acciones-ud/despliegue/docker-compose.yml logs ms01`. |
| El CD de inf04 falla en `nginx -t` | Módulo `auth_request` ausente u otro error. | Nada que revertir: el script restauró la configuración anterior. Revisar el log del job. |
| Tras cada reinicio de ms01 los usuarios pierden la sesión | No llegó `MS01_JWT_LLAVE_PRIVADA` a `ms01.env`. | Correr `infisical-valores.sh` y el workflow de Ansible (tag `secretos`). |
| El navegador pide login al recargar | Es lo esperado: el token vive solo en memoria hasta que exista refresh token. | — |

## 4. Cuando se autorice el dominio

1. En Infisical (`prod` `/compartidos`), cambiar `DOMINIO_PUBLICO` por el dominio.
2. Correr el workflow de Ansible para que el `server_name` tome el valor nuevo.
3. Agregar TLS con Let's Encrypt (pendiente en inf04/inf05).

El frontend no cambia: usa rutas relativas.
