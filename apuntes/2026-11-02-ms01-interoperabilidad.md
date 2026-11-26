# 2026-11-02 · ms01 completo: lo que cambia para los demás repositorios

El detalle está en `repositorios/repos/ms01-IdentidadPerfil/docs/apuntes/2026-11-02-sesion-perfil-administracion-eventos.md`. Aquí solo lo que cruza repositorios.

## FrontEnd

- El refresh token llega en la cookie `ud_refresh` (HttpOnly, Secure, SameSite=Strict, `Path=/api/auth`, 7 días). Las llamadas a `/api/auth/token/refrescar` y `/api/auth/logout` deben ir con `credentials: 'include'`; el access token sigue en memoria.
- Ante un 401 en cualquier `/api/*`, refrescar una vez y repetir. Un 401 del refresco es sesión terminada (también si ms01 detectó reuso del refresh).
- Tras cambiar la contraseña, o si un administrador cambia el rol o el estado, los access tokens vigentes dejan de valer: el refresco trae los claims nuevos (`roles`, `estado`, `premium`).
- Los 429 traen `Retry-After`: login bloqueado, reenvío antes de 60 s, recuperación repetida.
- Endpoints nuevos: `/auth/mfa/reenviar`, `/auth/contrasena/{recuperar,restablecer}`, `/usuarios/me`, `/usuarios/me/{intereses,contrasena}`, `/usuarios/me/preferencias/{notificaciones,visualizacion,operaciones}` y `/admin/usuarios…`. Contrato en `contratos.md` de ms01.

## inf01 (inf04)

- ms01 devuelve `X-Usuario-Premium` en `/auth/verificar`; falta `auth_request_set` y reenviarla.
- La revocación (logout, versión de sesión) se consulta en `/auth/verificar`, pero la caché de 30 s de `auth_request` deja pasar el token revocado hasta 30 s.
- Las rutas `/api/auth/`, `/api/usuarios` y `/api/admin/usuarios` ya estaban; no hay que agregar nada más.

## inf02 (inf05)

- Sin cambios: ms01 usa la cola `ms01.eventos` y el permiso de publicar en `/soporte` que ya declara el rol `bases_datos`.
- Cuando existan `DatosIdentificacionActualizados` y el evento de cambio de contacto (pendientes), habrá que enlazarlos a `ms05.eventos`.

## ms04, ms05, ms08

- **ms04:** `GET /interno/usuarios/{id}/preferencias/operaciones` (tipo de orden por defecto, límite diario, doble autorización); `UsuarioEstadoCambiado` ahora sí se publica.
- **ms05:** ms01 consume `CuentaBrokerCreada` (guarda `cuentaExternaId` y `estado`). `estado` debe cumplir `^[A-Z_]{2,30}$`; si no, el mensaje va a la DLQ.
- **ms08:** consumir E02 (catálogo y predeterminadas en `contratos-eventos.md`). ms01 también envía por `POST /interno/envios/mfa` el código de recuperación de contraseña.

## Secretos

- `SECRET_APP` pasa a ser obligatorio para ms01 (llaves del cifrado del número de documento). Rotarlo exige recifrar los documentos.
- `MS01_ADMIN_INICIAL_CORREO` y `MS01_ADMIN_INICIAL_TELEFONO` en Infisical `/ms01` para crear el primer administrador.
