# 26-oct-2026 · Datos mínimos del registro para abrir la cuenta en Alpaca

Tareas: S3-04 (AUD-132), S3-05 (AUD-133), S3-06 (AUD-134), S3-12 (AUD-140) · HU-06 CA1, HU-08 · RF-01, RF-02 · CU-08.
Repos afectados: ms01, ms05, FrontEnd. inf01 no cambia: ya reenvía `X-Real-IP` (`inf04-Despliegue/nginx/acciones-ud.conf`).
Apuntes por repositorio:
- `ms01-IdentidadPerfil/docs/apuntes/2026-10-26-datos-minimos-registro.md`
- `ms05-Ejecucion/docs/apuntes/2026-10-26-datos-minimos-alpaca.md`
- `FrontEnd/docs/apuntes/2026-10-26-datos-minimos-registro.md`

## Hallazgo

Hoy el registro pide nombre, apellido, correo, teléfono (E.164), contraseña y una casilla "Acepto los términos". La casilla solo se valida en el navegador: no se envía ni se guarda.

Con esos datos **ms05 no puede abrir la cuenta** en la Broker API: `POST /v1/accounts` exige identificación, dirección, declaraciones regulatorias y la firma del acuerdo de cliente. Así no se cumple HU-06 CA1 ("datos válidos, incluidos los que exige el broker") y HU-08 falla siempre.

## Lo que pide Alpaca (verificar contra la documentación vigente)

Según *Broker API → Accounts → Create an account*. **Antes de implementar, confirmar los nombres y los valores permitidos en docs.alpaca.markets.**

| Bloque | Campos | ¿Lo pide hoy el registro? |
|---|---|---|
| `contact` | `email_address`, `phone_number`, `street_address` (lista), `city`, `state`, `postal_code` | Solo correo y teléfono |
| `identity` | `given_name`, `family_name`, `date_of_birth`, `tax_id`, `tax_id_type`, `country_of_citizenship`, `country_of_birth`, `country_of_tax_residence`, `funding_source` (lista) | Solo nombre y apellido |
| `disclosures` | `is_control_person`, `is_affiliated_exchange_or_finra`, `is_politically_exposed`, `immediate_family_exposed` (sí/no) | No |
| `agreements` | `customer_agreement` (y los demás según el tipo de cuenta), cada uno con `signed_at` e `ip_address` | No (la casilla no se envía) |
| `documents`, `trusted_contact` | Opcionales en el sandbox; para no residentes en EE. UU. podría pedirse un documento de identidad | No |

Formatos que hay que confirmar:
- Los países van en ISO 3166-1 alfa-3 (`COL`, `USA`).
- Hay que saber qué `tax_id_type` acepta Alpaca para una cédula colombiana.
- `funding_source` tiene valores fijos (`employment_income`, `investments`, `savings`…).

## Propuesta de datos mínimos

**A. Obligatorios en el registro (sin ellos no hay cuenta en el bróker):**
1. Fecha de nacimiento (mayor de 18 años).
2. Tipo y número de documento.
3. País de ciudadanía, de nacimiento y de residencia fiscal (por defecto `COL`).
4. Dirección: línea, ciudad, departamento o estado y código postal.
5. Origen de los fondos (uno o varios).
6. Las cuatro declaraciones (sí/no), con su texto explicativo.
7. Aceptación del acuerdo de cliente de Alpaca, con enlace al texto. **El servidor** registra la fecha y la IP; no se confía en lo que mande el navegador.

**B. Obligatorios para la plataforma (no los pide Alpaca):**
- Sectores de interés: el dashboard de HU-22 depende de ellos.
- Perfil bursátil y nivel de riesgo (UI-PUB-02, paso 2).

**C. Ya están:** nombre, apellido, correo, teléfono, contraseña y el canal del MFA (hoy global, por `MS01_MFA_CANAL`).

## Decisiones propuestas (pendientes de aprobación de arquitectura)

1. **ms01 es el dueño de estos datos** (dominio Cuenta, "Identidad y Perfil"). Se guardan en `bd_identidad` en tablas aparte, en 3FN:
   - identificación;
   - dirección;
   - declaraciones;
   - aceptación de acuerdos, con versión, fecha e IP.
2. **`UsuarioRegistrado` no lleva estos datos.** El evento se copia a `/soporte` con el Shovel y llega a ms08, ms09 y ms10, que no los necesitan (minimización de datos personales). Entonces:
   - ms05 los pide a ms01 por un endpoint **nuevo**, `GET /interno/usuarios/{id}/datos-broker`, solo en la red `backend` y nunca publicado en inf01;
   - el evento sigue con `{ eventId, tipo, ocurridoEn, usuarioId, correo, nombre, apellido, telefono, roles }`.
3. **Corrección de datos rechazados (HU-08 CA3):**
   - Si Alpaca rechaza (4xx), ms05 deja la cuenta en RECHAZADA con el motivo por campo.
   - El usuario corrige en ms01 y ms01 publica un evento **nuevo**, `DatosIdentificacionActualizados` (`/critico`, lo consume ms05), que reabre la creación.
   - Hay que agregar este evento al catálogo de arquitectura (§7) si se aprueba.
4. **IP de la firma:** ms01 toma la IP de `X-Real-IP`, que pone inf01 con `$remote_addr`. Solo se confía en esa cabecera porque ms01 no se expone fuera de la red `backend`.
5. **Protección:**
   - El número de documento, la fecha de nacimiento y la dirección **nunca** van a los logs, a los eventos ni a las respuestas públicas (enmascarados si se muestran).
   - Pendiente evaluar el cifrado en reposo del documento (`pgcrypto` o cifrado en la aplicación con llave en Infisical).
   - Marco: Ley 1581 de 2012 (protección de datos personales).
6. **Pruebas:** en el sandbox se usan solo **datos ficticios**, nunca documentos reales del equipo.

## Alternativa considerada

**Registro corto + "completar datos para operar".** El registro queda como hoy y, antes de la primera operación, se pide un paso "Completar perfil para operar". ms05 crearía la cuenta al recibir un evento `PerfilBrokerCompletado` y no con `UsuarioRegistrado`.

- **A favor:** un formulario de entrada más corto.
- **En contra:**
  - cambia el disparador de HU-08 y el contrato de ms05;
  - hace falta un estado "perfil incompleto";
  - la demo de mañana no mostraría la cuenta creada.

**Recomendación:** datos completos en el registro (propuesta principal), con el formulario por pasos de UI-PUB-02.

## Pendiente de decidir

- [x] 27-oct · Decisiones 1, 2, 4 y 5 aprobadas tal cual (Mateo). La 3 (`DatosIdentificacionActualizados`) queda para después. ms01 implementado en `feat/ms01/registro/datos-broker-y-verificacion`; además la cuenta queda PENDIENTE_VERIFICACION hasta validar el teléfono y `UsuarioRegistrado` sale en ese momento.
- [ ] Confirmar los campos y formatos con la documentación de Alpaca y probar un `POST /v1/accounts` en el sandbox con datos ficticios colombianos (S3-06).
- [ ] Preguntar al cliente si se aceptan usuarios no residentes en Colombia y si se piden datos de empleo.
- [x] 27-oct · `GET /interno/usuarios/{id}/datos-broker` en `ms01/contratos.md`.
- [ ] `DatosIdentificacionActualizados` al catálogo (§7) cuando se implemente.
