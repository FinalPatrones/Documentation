# 27-oct-2026 · El código de verificación y el MFA van por correo

## Problema

El 27-oct, en producción, `POST /auth/registro/reenviar` respondía 503. ms01 pedía el código por `sms` porque `MS01_MFA_CANAL` no estaba en `ms01.env` y su valor por defecto era `sms`. ms08 no tiene remitente de SMS, y respondía "falta TWILIO_SMS_FROM".

## Estado de Twilio

Consulta a su API, solo lectura:
- cuenta Trial, sin números propios ni verificados, y saldo 0;
- SMS: imposible sin pasar la cuenta a pago y comprar un número (PV-05);
- WhatsApp sandbox: solo si el usuario escribió al sandbox en las últimas 24 h. Sirve para demos, no para usuarios reales.

## Decisión

- El código va **por correo**, con Resend (ext06) y el dominio `accionesud.online`.
- `MS01_MFA_CANAL=correo` es el valor por defecto de ms01. `infisical-valores.sh` ya no fija `whatsapp`.
- Con el correo se verifica el correo y el teléfono queda registrado sin verificar. Cumple HU-06 CA2 ("correo o teléfono") y HU-10 ("MFA por correo o SMS").

## Ramas

Todas sin commit:

| Repo | Rama | Qué hace |
|---|---|---|
| ms08 | `feat/ms08/notificaciones/envio-correo-y-whatsapp` | Canal `correo` |
| ms01 | `feat/ms01/autenticacion/mfa-por-correo` | Destino según el canal |
| FrontEnd | `feat/frontend/autenticacion/codigo-por-correo` | Muestra el canal `correo` |

## Despliegue

1. Infisical: `infisical-resend.sh` y `MS01_MFA_CANAL=correo`, o borrar esa variable.
2. ms08.
3. ms01.
4. FrontEnd.

Si ms01 sale antes que ms08, ms08 rechaza `canal: "correo"` con 400.

## Verificación

Detalle en los apuntes de cada repositorio.
- **ms01:** 93 pruebas; Postman 34/37 contra ms08 simulado, con los 3 códigos por correo.
- **ms08:** 56 pruebas unitarias y 24 e2e.
- **FrontEnd:** 83 pruebas.
