# Protocolo de foto de perfil y avatar predeterminado (14-nov-2026)

**Tarea:** AUD-232 (S6-23, Sprint 6) · **Historia:** HU-13 CA4–CA6 · **Épica:** EP-03 (AUD-90).
**Estado (15-nov):** implementado en ms01 (`feat/ms01/perfil/foto-perfil-avatar`) y FrontEnd (`feat/frontend/perfil/subir-foto`); contenedor `avatares` y secretos de Infisical creados. Pendiente en ms12: `GET /interno/asociaciones/vigente`.

> **Cambio del 15-nov — reparto del procesamiento.** Para no cargar a ms01, que valida el token de cada petición (`auth_request`), el **navegador** recorta, escala y aplica el círculo (canvas → PNG 256 × 256 con transparencia) a partir de PNG, JPG o WebP; **ms01** solo acepta ese PNG, comprueba tamaño y esquinas transparentes, vuelve a aplicar la máscara y lo escribe de nuevo sin metadatos, con como mucho dos fotos a la vez. Sin TwelveMonkeys ni decodificación de fotos grandes en el servidor. La §6.2 describe la versión final.
**Dueño:** ms01 Identidad y Perfil (el avatar es parte del agregado *usuario*). **Almacenamiento:** db21 Azure Blob Storage (cuenta `accionesudpatrones`), contenedor nuevo `avatares`. **Consumidor:** FrontEnd (barra superior, perfil, administración, catálogo de comisionistas y cartera del comisionista). **Apoyo:** ms12 (asociación comisionista–cliente).

No mueve responsabilidades entre ms#: ms01 ya es dueño del perfil y ms12 de las asociaciones. db21 deja de ser solo de respaldos (ficha actualizada en el catálogo).

---

## 1. Reglas

1. Todo usuario tiene **siempre** una imagen de perfil: su foto si la subió, o un avatar predeterminado.
2. La foto **no** se pide en el registro (`POST /auth/registro` no cambia su contrato de entrada).
3. El avatar predeterminado es un **ícono de persona blanco sobre un círculo de color propio**, derivado de forma determinista del UUID del usuario. Se genera al crear el usuario y se guarda en db21.
4. La foto también se guarda en db21, **ya recortada en círculo**: PNG 256 × 256 con todo lo que queda fuera del círculo transparente. Nunca se guarda el original. Nunca en db01 ni en disco de la VPS.
5. El contenedor es **privado**. El navegador nunca habla con Azure: todo pasa por ms01 (valida, limpia, recorta y autoriza).
6. Los blobs son **inmutables**: cada foto nueva es un blob nuevo con versión; nunca se sobrescribe uno existente (caché segura).

---

## 2. Color propio a partir del UUID

Paleta fija de 16 colores (OKLCH L = 0,52, C = 0,12, tonos cada 22,5°). Todos dan contraste ≥ 4,9:1 con blanco (WCAG AA), así el ícono siempre se ve.

| # | Color | # | Color | # | Color | # | Color |
|---|---|---|---|---|---|---|---|
| 0 | `#A3484B` | 4 | `#6E6E00` | 8 | `#007C84` | 12 | `#695BA9` |
| 1 | `#A04E2B` | 5 | `#4D7726` | 9 | `#00769A` | 13 | `#80529A` |
| 2 | `#975800` | 6 | `#187C49` | 10 | `#196EA9` | 14 | `#924B84` |
| 3 | `#866300` | 7 | `#007E68` | 11 | `#4A64AE` | 15 | `#9E4869` |

**Algoritmo (versión 1):**

```
indice = primerByte( SHA-256( UTF-8( uuid.toString() en minúsculas ) ) ) mod 16
color  = PALETA_V1[indice]
```

- Se usa SHA-256 y no los bytes del UUID directamente porque los UUID v4 tienen bits fijos (versión/variante) y se reparten peor.
- Es reproducible en cualquier lenguaje y en SQL (`get_byte(sha256(convert_to(id::text,'UTF8')),0) % 16`), lo que permite el *backfill* de usuarios existentes en la migración (§5).
- Si la paleta cambia algún día, se crea `PALETA_V2` y la columna `paleta` dice con cuál se generó; no se recolorea a nadie sin querer.

Java (ms01):

```java
static String colorAvatar(UUID id) {
    byte[] h = MessageDigest.getInstance("SHA-256")
            .digest(id.toString().getBytes(StandardCharsets.UTF_8));
    return PALETA_V1[(h[0] & 0xFF) % PALETA_V1.length];
}
```

---

## 3. Avatar predeterminado (SVG circular)

Generado por ms01 con una plantilla fija; el único valor variable es el color (validado contra la paleta, así que no hay inyección posible). Igual que la foto, solo existe el círculo: las esquinas son transparentes.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">
  <clipPath id="c"><circle cx="128" cy="128" r="128"/></clipPath>
  <g clip-path="url(#c)">
    <rect width="256" height="256" fill="{COLOR}"/>
    <circle cx="128" cy="100" r="48" fill="#FFFFFF"/>
    <path d="M40 232c0-48.6 39.4-88 88-88s88 39.4 88 88z" fill="#FFFFFF"/>
  </g>
</svg>
```

- Pesa < 500 B. Se sirve con `Content-Type: image/svg+xml`.
- Los usuarios **no** pueden subir SVG (§6.2): el único SVG que existe es este, generado por el sistema.

---

## 4. Estructura en db21

Contenedor `avatares`, acceso **privado** (sin acceso anónimo), nivel Hot. Separado de `respaldos`: credencial y ciclo de vida distintos.

```
avatares/
└── usuarios/{uuid}/
    ├── predeterminado-v1.svg     ← generado al registrarse (v = versión de paleta)
    ├── foto-v1.png               ← primera foto (círculo, fondo transparente)
    └── foto-v2.png               ← la vigente tras reemplazar; v1 se borra
```

- Metadatos del blob: `x-ms-meta-usuario`, `x-ms-meta-sha256`, `Content-Type`, `Cache-Control: private, max-age=31536000, immutable`.
- **Versiones viejas:** las políticas de ciclo de vida de Azure no saben cuál foto es la vigente, así que no sirven aquí. ms01 borra la versión anterior al reemplazar (§6.2) y un barrido semanal (§7) limpia lo que quede huérfano.
- **Credencial:** SAS de **contenedor** ligada a una *stored access policy* `ms01-avatares` (permite revocarla sin rotar la llave de la cuenta), permisos `rcwdl`, vigencia hasta el cierre del proyecto, restringida a la IP de producción (`sip=172.195.105.49`). Ojo: la SAS de `respaldos` todavía tiene la IP de OVH; no reutilizarla.

---

## 5. Datos en db01 (`bd_identidad`)

Migración `V10__avatar.sql` en ms01 (V9 ya la usaba la exención de MFA). `color` y `sha256` son `VARCHAR` (Hibernate valida `varchar` para `String`). Tabla 1:1 aparte (3FN: todos los atributos dependen solo del usuario, y `usuario` no crece con datos de presentación):

```sql
CREATE TABLE usuario_avatar (
    usuario_id      UUID PRIMARY KEY REFERENCES usuario(id) ON DELETE CASCADE,
    color           VARCHAR(7)   NOT NULL,                 -- '#A3484B'
    paleta          SMALLINT     NOT NULL DEFAULT 1,
    tipo            VARCHAR(14)  NOT NULL DEFAULT 'PREDETERMINADO'
                    CHECK (tipo IN ('PREDETERMINADO','FOTO')),
    version_foto    INT          NOT NULL DEFAULT 0,       -- 0 = nunca subió foto
    blob_vigente    VARCHAR(120),                          -- 'usuarios/{uuid}/foto-v2.png'
    sha256          VARCHAR(64),
    subido_a_blob   BOOLEAN      NOT NULL DEFAULT FALSE,   -- el predeterminado ya está en db21
    actualizado_en  TIMESTAMPTZ  NOT NULL DEFAULT now()
);

-- Backfill de usuarios existentes (mismo algoritmo que Java)
INSERT INTO usuario_avatar (usuario_id, color)
SELECT id,
       (ARRAY['#A3484B','#A04E2B','#975800','#866300','#6E6E00','#4D7726','#187C49','#007E68',
              '#007C84','#00769A','#196EA9','#4A64AE','#695BA9','#80529A','#924B84','#9E4869'])
       [get_byte(sha256(convert_to(id::text,'UTF8')), 0) % 16 + 1]
FROM usuario;
```

`subido_a_blob = FALSE` en el backfill: el reconciliador (§7) sube los SVG de los usuarios existentes al arrancar.

---

## 6. Flujos

### 6.1 Registro (`POST /auth/registro`)

```
FrontEnd ──POST /api/auth/registro──▶ ms01
  ms01 [transacción db01]
     ├─ INSERT usuario
     ├─ INSERT usuario_avatar (color = colorAvatar(id), tipo PREDETERMINADO, subido_a_blob = false)
     └─ (al verificar) INSERT outbox (UsuarioRegistrado)   ← sin cambios en el contrato del evento
  commit
  ms01 [después del commit, asíncrono]
     └─ PUT db21 usuarios/{id}/predeterminado-v1.svg  → UPDATE subido_a_blob = true
```

- **La subida a Azure va después del commit** (`@TransactionalEventListener(phase = AFTER_COMMIT)` + `@Async`). Si Azure falla, el registro **no** falla: el reconciliador lo reintenta.
- Mientras el blob no exista, `GET …/avatar` genera el SVG al vuelo (es determinista), así el usuario nunca ve un hueco.
- Los usuarios internos creados por `POST /admin/usuarios` (comisionistas incluidos) siguen el mismo camino.

### 6.2 Subir o reemplazar foto (`PUT /api/usuarios/me/avatar`)

**En el navegador** (`core/avatar.ts`, `recortarEnCirculo`):

| # | Paso | Si falla |
|---|---|---|
| 1 | Solo PNG, JPG/JPEG o WebP (`type` del archivo) y ≤ 15 MB antes de decodificar | "Usa una imagen PNG, JPG o WebP" / "demasiado grande" |
| 2 | `createImageBitmap(archivo, { imageOrientation: 'from-image' })`: respeta la orientación EXIF de las fotos de celular | "No se pudo leer la imagen" |
| 3 | Cuadrado central → canvas de 256 × 256 con `arc` + `clip`: fuera del círculo queda transparente y la transparencia del original (PNG, WebP) se conserva | — |
| 4 | `canvas.toBlob('image/png')`; ≤ 256 KB | "demasiado grande" |
| 5 | Vista previa circular; se sube solo al pulsar **Guardar foto** | — |

**En ms01** (`ProcesadorFoto`), en este orden:

| # | Validación / acción | Si falla |
|---|---|---|
| 1 | Límite de tasa: 10 cambios/hora por usuario (`avatar:subidas:{id}` en db05) | `429` + `Retry-After` |
| 2 | Tamaño ≤ 256 KB (Spring corta el multipart a 512 KB) | `413` |
| 3 | Firma PNG (bytes mágicos), no extensión ni `Content-Type` | `415` |
| 4 | Lee solo la cabecera: exactamente 256 × 256 px, si no, no decodifica | `422` |
| 5 | Las cuatro esquinas con alfa 0 (llegó recortada en círculo) | `422` |
| 6 | Copia los píxeles a un lienzo ARGB nuevo, vuelve a aplicar la máscara circular (antialias) y escribe un PNG nuevo: no pasa ningún bloque del original (tEXt, EXIF, perfiles) | — |
| 7 | Como mucho 2 fotos a la vez (semáforo); si no hay turno en 2 s | `503` |
| 8 | `PUT` a db21 `usuarios/{id}/foto-v{n+1}.png` (`If-None-Match: *`) | `503` |
| 9 | Transacción db01: `tipo = FOTO`, `version_foto = n+1`, `blob_vigente`, `sha256` | — |
| 10 | Después del commit: `DELETE` de `foto-v{n}.png` (mejor esfuerzo) | se loguea |

Respuesta `200 { tipo, color, url }`.

### 6.3 Quitar foto (`DELETE /api/usuarios/me/avatar`)

`tipo = PREDETERMINADO`, `blob_vigente = NULL`; después del commit se borra el blob de la foto. El predeterminado nunca se borra mientras exista el usuario. `204`.

### 6.4 Ver avatar (`GET /api/usuarios/{id}/avatar?v={version}`)

Devuelve la foto vigente (`image/png`, leída de db21) o el SVG predeterminado, que ms01 genera al vuelo porque es determinista (no hace falta pedirlo a db21; la copia de db21 queda como respaldo y para otros clientes).

**Quién puede ver la imagen de quién:**

| Quien pide | Puede ver | Cómo lo decide ms01 |
|---|---|---|
| Cualquier usuario | La suya | `sub` del JWT = `{id}` |
| Administrador | La de cualquiera | rol en el JWT |
| Cualquier usuario autenticado | La de un **comisionista** (catálogo `/comisionistas` de ms12, para elegir con quién asociarse; y sus clientes la ven en su panel) | rol `COMISIONISTA` del dueño, en db01 |
| Comisionista | La de **sus clientes** con asociación vigente | `GET /interno/asociaciones/vigente` de ms12 (§6.5) |
| Cualquier otro caso | — | `404` (no revela que el usuario existe) |

Cabeceras: `Cache-Control: private, max-age=31536000, immutable`, `ETag: "{sha256}"`, `X-Content-Type-Options: nosniff`, y para el SVG `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'`. El parámetro `v` (`f{version_foto}` o `p1`) cambia cuando cambia la imagen, por eso se puede cachear un año. Al terminar una asociación, el navegador del comisionista puede conservar en caché la última foto del cliente: aceptado (no da acceso a imágenes nuevas).

### 6.5 Consulta a ms12 (comisionista → cliente)

`GET /interno/asociaciones/vigente?comisionistaId={c}&clienteId={u}` en ms12, red backend → `200 { vigente: true|false }`.

- ms01 guarda la respuesta 60 s **en memoria** (ms01 no tiene conexión a db04 y el dato es barato de repetir) para no consultar en cada imagen de una cartera.
- **Falla cerrado:** si ms12 no responde, no existe (escenario 6 recortado) o tarda más de 500 ms, ms01 responde `404`. El comisionista ve el círculo de color que ya trae el listado; nunca se muestra una foto sin asociación comprobada.
- Se prefirió la consulta síncrona a copiar asociaciones por eventos porque hoy solo existe E23 `AsociacionCreada` (en `/soporte`) y no hay evento de terminación; si ms12 llega a publicar `AsociacionTerminada`, ms01 puede pasar a una copia local.

### 6.6 Baja del usuario / habeas data

Al anonimizar o eliminar al usuario (flujo de `V6__habeas_datos`), ms01 borra `usuarios/{id}/` completo en db21 y la fila de `usuario_avatar`. La foto es dato personal.

---

## 7. Reconciliador

Tarea programada en ms01 (`@Scheduled`, cada 5 min; con varias réplicas, candado `lock:ms01-avatares` en db05):

- Sube el SVG de los `usuario_avatar` con `subido_a_blob = false` (registros con Azure caído y backfill de la migración). Lotes de 50, reintento con espera exponencial.
- **Semanal:** lista `usuarios/` en db21 y borra blobs `foto-v*` que no sean el `blob_vigente` y carpetas de usuarios que ya no existen.

---

## 8. Contrato para el frontend

`GET /api/usuarios/me`, `RespuestaUsuarioAdmin` (`/admin/usuarios`) y la respuesta de `PUT /usuarios/me/avatar` llevan:

```json
"avatar": {
  "tipo": "FOTO",
  "color": "#196EA9",
  "url": "/api/usuarios/6f1c…/avatar?v=f2"
}
```

ms12 incluye `avatar.color` y `avatar.url` (armada como arriba, con `v` que le da ms01) en `/comisionistas` y `/asesoria/clientes` cuando se implementen; mientras tanto el frontend usa la URL sin `v` (`?v=p1`).

Componente `aud-avatar` en el FrontEnd:

1. Pinta de inmediato un círculo con `color` (sin red).
2. Pide `url` con `HttpClient` (el interceptor añade el JWT; una etiqueta `<img src>` no lo enviaría), crea un `objectURL` y lo muestra; lo libera con `URL.revokeObjectURL` al destruirse.
3. La imagen ya es circular y transparente: **no** hace falta `border-radius` ni fondo; sobre fondo oscuro o claro se ve igual.
4. Si la petición falla (incluido el 404 por permisos), se queda con el círculo de color e ícono local.

Reemplaza las iniciales de `compartido/barra-superior.ts`. En la pantalla de perfil: "Cambiar foto" (`accept="image/png,image/jpeg,image/webp"`, vista previa circular en el cliente; la validación real la hace ms01) y "Quitar foto".

---

## 9. Cambios por componente

| Componente | Cambio |
|---|---|
| **ms01** | `V10__avatar.sql`; `PaletaAvatar` (color + SVG); `ProcesadorFoto` (§6.2); `AlmacenAvatares` con `AzureBlobAlmacenAvatares` (REST + SAS, sin SDK); `AsociacionesMs12`; `AvatarServicio` (evento de dominio `UsuarioCreado`, subida tras el commit en hilo propio, reconciliador); `AvatarControlador` con 3 endpoints; campo `avatar` en `/usuarios/me`. |
| **ms12** | `GET /interno/asociaciones/vigente` (§6.5); `avatar` en `/comisionistas` y `/asesoria/clientes`. Si el escenario 6 se recorta, no se hace y ms01 falla cerrado. |
| **db21** | **Creados el 15-nov:** contenedor privado `avatares` y *stored access policy* `ms01-avatares`. |
| **db01** | Tabla `usuario_avatar` en `bd_identidad`. |
| **db05** | `avatar:subidas:{id}` (ventana de 1 h). |
| **inf01** | Sin cambios: `/api/usuarios` ya va a ms01 y el PNG recortado (≤ 256 KB) cabe en el `client_max_body_size` por defecto (1 MB). |
| **Infisical** (`prod`, `/ms01`) | **Creadas el 15-nov:** `AZURE_BLOB_CUENTA=accionesudpatrones`, `AZURE_BLOB_AVATARES_CONTENEDOR=avatares`, `AZURE_BLOB_AVATARES_SAS` (política `ms01-avatares`, `racwdl`, hasta el 30-jun-2027, solo HTTPS y desde `172.195.105.49`). |
| **inf05** | Sin cambios de código: `secretos_servicios` ya copia todo `/ms01` a `ms01.env`. Hay que **correr el workflow de Ansible con la etiqueta `secretos`** antes de desplegar ms01. |
| **FrontEnd** | `aud-avatar` (barra, perfil), `recortarEnCirculo` (canvas), estado compartido `AvatarActual` y `aud-editor-avatar` con "Cambiar foto" / "Quitar foto" en Perfil y Mi cuenta. |
| **Documentación** | `catalogo-arquitectura.md` (ms01 y db21), `ms01/contratos.md`, `ms12/contratos.md`, HU-13 en `docs/requerimientos/backlog.md`, backlogs. Sin eventos nuevos. |

---

## 10. Pruebas (DoD: cobertura ≥ 80 %)

**Unitarias (ms01):**
- `colorAvatar` da el mismo color que el SQL del backfill para 1 000 UUID aleatorios (integración con Testcontainers) y siempre uno de la paleta.
- El SVG generado es XML válido, solo contiene un color de la paleta y tiene `clipPath` circular.
- Validaciones: archivo de 6 MB → 413; PDF renombrado `.png` → 415; GIF y SVG → 415; PNG de 10 000 × 10 000 → 422 sin decodificarlo; 32 × 32 → 422.
- Salida: siempre PNG 256 × 256 ARGB; píxel (0,0) y (255,255) con alfa 0; píxel central opaco en un JPEG; píxel central transparente si el PNG de entrada lo era ahí; JPEG con orientación EXIF 6 → la salida queda derecha; JPEG con GPS → la salida no tiene metadatos.
- Autorización de `GET …/avatar`: propio, admin, comisionista visto por inversionista, cliente visto por su comisionista (ms12 simulado `vigente: true`), cliente de otro comisionista (`false`) → 404, ms12 caído → 404.
- Registro con `AlmacenAvatares` que lanza excepción → el usuario se crea y queda `subido_a_blob = false`.

**Postman (`postman/`):** registro → `GET /usuarios/me` trae `avatar.tipo = PREDETERMINADO` → `GET avatar` devuelve SVG → `PUT` JPEG → `tipo = FOTO`, `v=f1`, `Content-Type: image/png` → `PUT` PNG transparente → `v=f2` y `f1` ya no está → `PUT` WebP → `v=f3` → `DELETE` → vuelve al SVG → inversionista pide el avatar de un comisionista → 200 → inversionista pide el de otro inversionista → 404.

**Comprobar en producción:** entrar en `https://accionesud.online` → Perfil → Cambiar foto; en Azure Portal, contenedor `avatares/usuarios/{uuid}/`.

---

## 11. Decisiones y alternativas descartadas

| Decisión | Alternativa descartada | Por qué |
|---|---|---|
| Proxy por ms01 | Subida directa del navegador a Azure con SAS por usuario | Sin ms01 en medio no se pueden validar bytes mágicos, quitar metadatos ni recortar; 5 MB por subida no pesan en la VPS. |
| Guardar solo el círculo en PNG | Guardar el original y recortar con CSS | Lo pidió el equipo; además no se conserva información de la foto que nunca se muestra (minimización de datos) y la imagen sirve igual en correos o cualquier cliente. PNG porque conserva la transparencia que JPEG no tiene. |
| Contenedor privado | Contenedor con acceso público de lectura | La foto es dato personal (habeas data); un UUID en una URL pública es enumerable por quien lo conozca. |
| Comisionista visible para todo autenticado | Solo para sus clientes | Es un perfil profesional que aparece en el catálogo de `/comisionistas` para elegir asesor. |
| Consulta síncrona a ms12 con caché de 60 s, falla cerrado | Copia local por eventos | No existe evento de terminación de la asociación. |
| Paleta fija de 16 | Tono HSL libre derivado del hash | Con HSL libre algunos tonos (amarillos, cian) no dan contraste con el ícono blanco. |
| SVG guardado en db21 | Solo pintar el color en el frontend | El avatar existe como imagen desde el registro; el frontend igual usa `color` como respaldo instantáneo. |
| REST + SAS | SDK `azure-storage-blob` | Evita Netty/Reactor en ms01; inf05 ya usa REST con SAS en `respaldos`. |
| Subida post-commit + reconciliador | Subir dentro de la transacción de registro | Azure caído no debe impedir registrarse. |

## Pendientes

- [x] 15-nov · Contenedor `avatares`, política `ms01-avatares`, SAS y secretos en Infisical `/ms01`.
- [x] 15-nov · ms01 y FrontEnd implementados (ver backlogs de cada repositorio).
- [ ] Despliegue: workflow de Ansible de inf05 con la etiqueta `secretos` (modo aplicar) → merge de ms01 → merge del FrontEnd.
- [ ] ms12: `GET /interno/asociaciones/vigente` y `avatar` en `/comisionistas` y `/asesoria/clientes` (condicional al escenario 6). Mientras no exista, el comisionista ve el ícono de color de sus clientes.
- [ ] ms01: `avatar` en `/admin/usuarios`, borrar `usuarios/{id}/` en db21 al anonimizar (habeas data) y barrido semanal de huérfanos.
