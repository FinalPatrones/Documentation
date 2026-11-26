# 8. Integraciones externas

*Acciones UD — Catálogo de Arquitectura · Documento 08 · Versión 1.0*

El prefijo `ext#` identifica las API externas que consume la solución. Cada integración está encapsulada en un único microservicio, que actúa como capa anticorrupción frente al resto del sistema.

| ID | API | Consumidor | Propósito | Observaciones |
|---|---|---|---|---|
| ext01 | Alpaca Broker API | ms05 | Creación de cuentas para usuarios finales, envío y cancelación de órdenes por cuenta y flujo de eventos de operaciones. Cuenta con entorno sandbox. | Es la API adecuada para crear una cuenta por usuario registrado; la Trading API opera una sola cuenta propia. |
| ext02 | Alpaca Market Data | ms03 | Cotizaciones, barras históricas y streaming por WebSocket de acciones de EE. UU. | El plan gratuito entrega datos en tiempo real de IEX; el consolidado de todas las bolsas (SIP) es de pago. |
| ext03 | Alpha Vantage | ms03 (alternativa) | API REST de cotizaciones, histórico e indicadores, con cobertura de algunas bolsas fuera de EE. UU. | Cuota gratuita muy limitada; útil como respaldo o para histórico, no para streaming. |
| ext04 | Polygon.io | ms03 (alternativa) | REST y WebSocket del mercado de EE. UU. | El plan gratuito es limitado y con datos diferidos; deben verificarse las condiciones vigentes. |
| ext05 | Twilio | ms08 | Envío de SMS y WhatsApp; callbacks de estado de entrega. | Plan gratuito con números verificados (los cuatro integrantes y el docente). Twilio Verify es una alternativa para el MFA. |
| ext06 | SendGrid | ms08 | Envío de correo transaccional (resúmenes, confirmaciones y reportes). | Pertenece a Twilio. |
| ext07 | Stripe | ms11 | Checkout, suscripciones (Billing), portal de cliente y webhooks. | Modo de prueba (sandbox) acordado en reunión; los webhooks ingresan por inf01 hacia ms11. |

## 8.1 Restricciones derivadas

- **Cobertura de mercados.** Alpaca en su plan gratuito solo cubre bolsas de EE. UU. La inclusión de LSE, TSE y ASX queda pendiente de definir en el acta de constitución; se evaluó Saxo Open API como alternativa, que requiere OAuth.
- **Calidad de datos.** Los datos en tiempo real gratuitos provienen de una sola bolsa (IEX).
- **Cuotas.** Los planes gratuitos de Alpha Vantage, Polygon.io y Twilio imponen límites que ms03 y ms08 deben controlar.
