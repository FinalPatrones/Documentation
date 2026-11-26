# Acciones UD — Inventario de interfaces gráficas (frontend)

> Inventario de **todas las pantallas** que tendría la aplicación web, agrupadas por división (zona pública, cada rol y componentes transversales). Cada pantalla se traza a sus historias (HU), requerimientos oficiales (RF/RNF), casos de uso (CU), los endpoints públicos `/api/*` que consume y el ms# que los atiende según el [catálogo](../arquitectura/catalogo-arquitectura.md).
>
> **Fuentes:** [RequerimientosCasosUsoDiseño_.pdf](../requerimientos/RequerimientosCasosUsoDiseño_.pdf) (RF-01–RF-59, CU-01–CU-36), [backlog.md](../requerimientos/backlog.md) (HU-01–HU-70, MoSCoW), [cronograma.md](../planeacion/cronograma.md) (v3) y [priorizacion-alcance.md](../planeacion/priorizacion-alcance.md).
>
> **No decidido todavía:** el framework del frontend (tarea S2-11). Este documento es independiente de la tecnología.

## 0. Convenciones

- **ID de pantalla:** `UI-<división>-<nn>`. Divisiones: `PUB` pública · `INV` inversionista · `COM` comisionista · `ADM` administrador · `OFC` oficial de cumplimiento · `JUN` junta directiva · `SIS` pantallas de sistema. Los componentes compartidos usan `CMP-nn`.
- **Ruta:** ruta del navegador propuesta (SPA). No confundir con las rutas `/api/*` del backend.
- **Prioridad:** la del backlog (Must · Should · Could · Neg.). Una pantalla hereda la prioridad más alta de sus historias.
- **Sprint:** en qué sprint del cronograma v3 se construye su versión mínima (S3 = Inc. 1, S4 = Inc. 2, S5 = Inc. 3, S6 = Inc. 4, S7 = extensión). `—` = sin sprint asignado.
- **Requisitos transversales de UI:**
  - **RNF-08:** interfaz responsiva, usable en computador y celular (mínimo 360 px de ancho).
  - **RNF-04 / RNF-13:** cada ruta valida rol en el cliente (solo para navegación); la autorización real la hace el backend. Un 403 se muestra con `UI-SIS-02`.
  - **RNF-11:** los montos se muestran siempre con 2 decimales y su moneda (USD); el frontend **no** calcula comisiones, las pide a `/api/ordenes/previsualizar`.
  - **RNF-10:** nunca mostrar ni registrar en consola contraseñas, códigos OTP o tokens.
  - Precios en tiempo real por `/ws` (ms13). Si el socket no está disponible, se cae a sondeo cada 15 s (HU-22 CA2).

## 1. Mapa general

```
                               ┌───────────────────────────┐
                               │  ZONA PÚBLICA (sin sesión) │
                               │  inicio · registro · login │
                               │  MFA · recuperar acceso    │
                               └─────────────┬─────────────┘
                                             │ JWT con rol
     ┌───────────────┬───────────────┬───────┴───────┬──────────────────┬───────────────┐
     ▼               ▼               ▼               ▼                  ▼               ▼
 Inversionista   Comisionista   Administrador   Oficial de         Junta           (Premium =
 (estándar)      (escenario 6)                  cumplimiento       directiva       estado del
 /app/*          /asesor/*      /admin/*        /cumplimiento/*    /junta/*        inversionista,
                                                                                  no un rol)
```

Cada rol tiene su **layout** (barra superior + menú lateral, que en celular se vuelve menú inferior o hamburguesa). Al iniciar sesión, CU-01 paso 6 redirige al dashboard del rol.

| Rol | Ruta inicial | Menú principal |
|---|---|---|
| Inversionista | `/app/inicio` | Inicio · Mercados · Operar · Órdenes · Portafolio · Fondos · Premium · Reportes · Notificaciones · Perfil |
| Comisionista | `/asesor/clientes` | Clientes · Por revisar · Propuestas · Mandatos · Comisiones · Notificaciones · Perfil |
| Administrador | `/admin/inicio` | Usuarios · Mercados · Comisiones · Liquidaciones · Notificaciones · Alarmas · Integraciones · Perfil |
| Oficial de cumplimiento | `/cumplimiento/alertas` | Alertas · Investigaciones · Búsqueda · Trazabilidad · Reportes · Notificaciones · Perfil |
| Junta directiva | `/junta/dashboard` | Dashboard · Reportes · Perfil |

---

## 2. División pública (sin sesión)

### UI-PUB-01 · Inicio (landing)
- **Ruta:** `/` · **Prioridad:** Must · **Sprint:** S3
- **Propósito:** presentar la plataforma y llevar a registro o login.
- **Contenido:** propuesta de valor, mercados disponibles con su estado abierto/cerrado, planes Premium (USD 12/mes, USD 120/año) y botones *Crear cuenta* / *Iniciar sesión*.
- **API:** `GET /api/mercados` (ms02), `GET /api/suscripciones/planes` (ms11).
- **Trazas:** RF-50, RF-16.

### UI-PUB-02 · Registro de usuario (asistente por pasos)
- **Ruta:** `/registro` · **Prioridad:** Must · **Sprint:** S3
- **Pasos:**
  1. **Datos personales y de identificación** exigidos por el broker (nombre, documento, fecha de nacimiento, dirección, teléfono, correo, contraseña).
  2. **Intereses y perfil:** sectores de interés, perfil bursátil (principiante/experimentado), nivel de riesgo y objetivos (RF-53).
  3. **Notificaciones y MFA:** canal preferido (correo o SMS) y eventos a notificar.
  4. **Opcionales:** elegir comisionista (HU-58, Neg.) y contratar Premium (HU-44).
  5. **Términos** y confirmación.
- **Validaciones visibles:** correo duplicado, datos incompletos, contraseña débil (HU-06 CA3).
- **API:** `POST /api/auth/registro` (ms01); opcional `GET /api/comisionistas` (ms12), `POST /api/suscripciones/checkout` (ms11).
- **Trazas:** HU-06, RF-01, RF-10, RF-16, CU-08.

### UI-PUB-03 · Verificación de correo o teléfono
- **Ruta:** `/registro/verificar` · **Prioridad:** Must · **Sprint:** S3
- **Contenido:** campo del código, contador de reenvío (60 s), cambio a canal alterno.
- **Trazas:** HU-06 CA2.

### UI-PUB-04 · Estado de la cuenta en custodio
- **Ruta:** `/registro/estado` · **Prioridad:** Must · **Sprint:** S3
- **Contenido:** “Creando tu cuenta en el broker…” mientras ms05 consume `UsuarioRegistrado`. Estados: *Pendiente de cuenta en custodio* (reintentando), *Lista* (ir al inicio) o *Datos rechazados* (enlace a corregir datos, HU-08 CA3).
- **API:** `GET /api/usuarios/me` (ms01, estado de la cuenta).
- **Trazas:** HU-08, RF-02, CU-08.

### UI-PUB-05 · Inicio de sesión
- **Ruta:** `/login` · **Prioridad:** Must · **Sprint:** S3
- **Contenido:** correo, contraseña, enlace a recuperación. Error genérico ante credenciales inválidas; mensaje de usuario inactivo; aviso de bloqueo temporal.
- **API:** `POST /api/auth/login` (ms01).
- **Trazas:** HU-07, RF-03, CU-01.

### UI-PUB-06 · Segundo factor (MFA)
- **Ruta:** `/login/mfa` · **Prioridad:** Must · **Sprint:** S3
- **Contenido:** código OTP de 6 dígitos, canal por el que se envió (enmascarado), reenvío tras 60 s o por canal alterno, contador de intentos (3 → bloqueo temporal).
- **Al validar:** guarda la sesión (cookie HttpOnly o token según RNF-04) y redirige al dashboard del rol.
- **API:** `POST /api/auth/mfa/verificar`, `POST /api/auth/mfa/reenviar` (ms01; el envío lo hace ms08 por endpoint interno).
- **Trazas:** HU-10, RF-03, RNF-04, CU-01.

### UI-PUB-07 · Recuperar contraseña
- **Ruta:** `/recuperar` y `/recuperar/:token` · **Prioridad:** Should · **Sprint:** S7 (extensión)
- **Contenido:** (1) pedir enlace por correo, con mensaje neutro que no revela si el correo existe; (2) desde el enlace de un solo uso: OTP + nueva contraseña.
- **Trazas:** HU-11, RF-38, CU-24.

---

## 3. División del inversionista (`/app/*`)

### 3.1 Inicio y mercado

#### UI-INV-01 · Dashboard inicial según intereses
- **Ruta:** `/app/inicio` · **Prioridad:** Must · **Sprint:** S3
- **Contenido:**
  - Tarjetas de acciones de los sectores de interés: precio, variación, bid, ask, spread, volumen, capitalización.
  - Estado de cada mercado (abierto/cerrado, próxima apertura).
  - Resumen rápido: saldo disponible y valor del portafolio (desde S4).
  - Accesos directos: *Comprar*, *Vender*, *Watchlist* (si es Premium).
- **Tiempo real:** suscripción `/ws` a los tickers visibles; respaldo de sondeo cada 15 s.
- **API:** `GET /api/usuarios/me/intereses` (ms01), `GET /api/cotizaciones?tickers=` (ms03), `GET /api/mercados` (ms02), `/ws` (ms13).
- **Trazas:** HU-22, HU-20, HU-23, RF-04, escenario 1.
- **Simplificación por línea de corte:** lista filtrada por sector en vez de tarjetas.

#### UI-INV-02 · Mercados y catálogo de acciones
- **Ruta:** `/app/mercados` · **Prioridad:** Must · **Sprint:** S3
- **Contenido:** pestañas por mercado (NYSE, NASDAQ; LSE/TSE/ASX según decisión D1) con zona horaria, horario, estado y calendario de feriados. Tabla de acciones habilitadas con código, nombre, sector, precio, volumen y capitalización; buscador y filtro por sector.
- **API:** `GET /api/mercados`, `/api/mercados/{codigo}`, `/api/mercados/{codigo}/acciones`, `/api/mercados/{codigo}/calendario` (ms02).
- **Trazas:** HU-16, RF-50, CU-13.

#### UI-INV-03 · Detalle de la acción
- **Ruta:** `/app/acciones/:ticker` · **Prioridad:** Must · **Sprint:** S3 (cotización) · S5 (histórico)
- **Contenido:**
  - Encabezado con cotización en vivo: último precio, bid, ask, spread, volumen, capitalización y estado del mercado.
  - **Gráfico histórico** de velas (OHLC) con volumen y selector de periodo (1D, 1S, 1M, 6M, 1A); máximos y mínimos del periodo.
  - Mi posición en el activo (si existe) y mis órdenes activas sobre él.
  - Botones *Comprar*, *Vender*, *Stop Loss / Take Profit* (si hay posición), *Agregar a watchlist* y *Crear alerta* (Premium).
  - Aviso de antigüedad cuando el proveedor no responde (“dato de las 10:42”).
- **API:** `GET /api/cotizaciones/{ticker}`, `/api/historico/{ticker}`, `/api/acciones/{ticker}/indicadores` (ms03), `GET /api/acciones/{ticker}` (ms02), `/ws` (ms13).
- **Trazas:** HU-20, HU-21, RF-04, RF-42, CU-27.
- **Simplificación por línea de corte:** gráfico de línea de cierre en vez de velas.

### 3.2 Operar (órdenes)

#### UI-INV-04 · Ticket de orden (compra / venta)
- **Ruta:** `/app/operar?ticker=&lado=` (también como panel lateral desde UI-INV-03) · **Prioridad:** Must · **Sprint:** S4
- **Campos:** activo, lado (compra/venta), tipo (Market/Limit; el predeterminado viene de las preferencias, HU-14), cantidad, precio límite si aplica.
- **Ayudas:** saldo disponible (compra) o acciones disponibles y máximo vendible (venta); botón *Vender todo*.
- **Validaciones visibles:** saldo insuficiente, más acciones de las disponibles, venta en corto, usuario restringido, límite diario superado (HU-32).
- **Acción:** *Revisar orden* → UI-INV-05.
- **API:** `GET /api/fondos/saldo`, `GET /api/portafolio/posiciones/{ticker}` (ms06), `GET /api/cotizaciones/{ticker}` (ms03).
- **Trazas:** HU-24, HU-25, RF-05, RF-06, RF-22, CU-02, CU-10, escenarios 2 y 4.

#### UI-INV-05 · Confirmación con desglose
- **Ruta:** modal/paso del ticket · **Prioridad:** Must · **Sprint:** S4
- **Contenido:** precio estimado, cantidad, subtotal, comisión (2 %), total a debitar o neto a acreditar. Si el usuario tiene comisionista, división 60 % Acciones UD / 40 % comisionista. Ejemplo de referencia: 10 AAPL a $175 → subtotal $1 750,00, comisión $35,00, total $1 785,00.
- **Casos especiales:**
  - **Mercado cerrado:** aviso con la próxima apertura y casilla “Confirmo encolar esta orden hasta la apertura” (RF-13). Ver UI-INV-06.
  - **Precio movido:** si una Market varió más de la tolerancia, pide reconfirmar (CU-02 7a).
  - **Orden grande:** si supera el umbral del perfil, pide OTP con `CMP-03` (RF-43, Should).
  - **Con comisionista:** aviso “La orden quedará pendiente de revisión de tu comisionista” (CU-19).
- **API:** `POST /api/ordenes/previsualizar`, `POST /api/ordenes`, `POST /api/ordenes/{id}/autorizar` (ms04).
- **Trazas:** HU-28, HU-36, HU-32, RF-08, RF-09, RF-43, CU-02.

#### UI-INV-06 · Resultado de la orden
- **Ruta:** `/app/ordenes/:id` en modo “recién creada” · **Prioridad:** Must · **Sprint:** S4
- **Contenido:** estado en vivo (Pendiente → Enviada → En Ejecución → Ejecutada / Rechazada / Fallida) recibido por `/ws` (`orden.estado`), precio real, cantidad ejecutada (parcial o total) y comisión liquidada. Para órdenes encoladas: “Encolada para la apertura de NYSE el lunes 9:30 ET”.
- **Trazas:** HU-26, HU-31, RF-15, RF-41, RNF-02 (Market < 5 s).

#### UI-INV-07 · Stop Loss / Take Profit
- **Ruta:** `/app/operar/condicional?ticker=` · **Prioridad:** Must · **Sprint:** S5
- **Contenido:** posición elegida (cantidad disponible), precio actual, tipo (Stop Loss / Take Profit), precio de activación y cantidad. Indica el rango válido (SL por debajo, TP por encima del precio actual) y muestra el desglose estimado.
- **API:** `POST /api/ordenes/previsualizar`, `POST /api/ordenes` (ms04; se envía como orden nativa a Alpaca, DT-04).
- **Trazas:** HU-30, RF-23, RF-24, CU-11.

#### UI-INV-08 · Mis órdenes (activas e historial)
- **Ruta:** `/app/ordenes` · **Prioridad:** Must · **Sprint:** S5
- **Contenido:** dos pestañas: **Activas** (Pendiente, encoladas, Enviada, En Ejecución, En Revisión, Detenida, pendientes de comisionista) e **Historial**. Filtros por estado, activo y fechas. Cada fila: activo, lado, tipo, cantidad, precio, estado (`CMP-05`), fecha, acción *Cancelar* cuando aplica.
- **API:** `GET /api/ordenes`, `GET /api/ordenes/pendientes` (ms04, lectura en db02).
- **Trazas:** HU-27, RF-44, CU-16.

#### UI-INV-09 · Detalle de la orden y trazabilidad
- **Ruta:** `/app/ordenes/:id` · **Prioridad:** Must · **Sprint:** S5 (estados) · S6 (traza completa)
- **Contenido:** datos de la orden, ejecuciones (parciales), comisiones, y **línea de tiempo** de transiciones con estado, actor, fecha/hora y motivo; confirmación de encolado; quién propuso/aprobó/firmó si hubo comisionista. Botón *Exportar evidencia*.
- **Acciones:** *Cancelar orden* o *Cancelar remanente* (UI-INV-10).
- **API:** `GET /api/ordenes/{id}`, `/api/ordenes/{id}/estados` (ms04), `GET /api/auditoria/ordenes/{id}/traza` (ms09).
- **Trazas:** HU-27, HU-49, RF-44, CU-23.

#### UI-INV-10 · Cancelar orden (modal)
- **Prioridad:** Must · **Sprint:** S5
- **Contenido:** resumen de la orden, qué se libera (fondos o acciones), y en ejecución parcial: “Se cancelarán 7 de 10 acciones; las 3 ejecutadas se conservan”. Mensajes de resultado: cancelada, ya ejecutada, broker sin respuesta (se reintentará).
- **API:** `POST /api/ordenes/{id}/cancelar` (ms04).
- **Trazas:** HU-29, RF-07, RF-41, CU-03, escenario 10.

#### UI-INV-11 · Órdenes en revisión por cambio de horario
- **Ruta:** `/app/ordenes/revision` (también como banner `CMP-04`) · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** órdenes afectadas por un cambio de horario o contingencia, explicación del cambio y vencimiento de la decisión. Acciones por orden: *Re-encolar para la próxima apertura* o *Cancelar*.
- **API:** `GET /api/ordenes?estado=EN_REVISION`, `POST /api/ordenes/{id}/cancelar` (ms04). La acción de re-encolar requiere un endpoint en ms04 que el catálogo aún no lista (ver §11).
- **Trazas:** HU-18, RF-34, CU-05, escenario 7.

### 3.3 Portafolio y fondos

#### UI-INV-12 · Portafolio
- **Ruta:** `/app/portafolio` · **Prioridad:** Must · **Sprint:** S4
- **Contenido:** valor total, G/P total; por posición: cantidad, precio promedio de compra, precio actual, valor actual, G/P y %. Vista gráfico (distribución) o lista, orden y “ocultar activos de menor peso” según preferencias (HU-15, Could). Se actualiza sola tras una ejecución (`/ws` → `saldo`, `orden.estado`).
- **API:** `GET /api/portafolio`, `GET /api/portafolio/posiciones/{ticker}` (ms06), `GET /api/usuarios/me/preferencias/visualizacion` (ms01).
- **Trazas:** HU-34, HU-15, RF-15, RF-28, CU-16.

#### UI-INV-13 · Saldo y movimientos
- **Ruta:** `/app/fondos` · **Prioridad:** Must · **Sprint:** S4
- **Contenido:** saldo disponible, reservado y total; libro de movimientos (depósitos, retiros, compras, ventas, comisiones) con filtros por periodo, activo y tipo. Detalle de un movimiento: valor, comisión Acciones UD y comisión del comisionista.
- **API:** `GET /api/fondos/saldo`, `/api/fondos/movimientos`, `/api/fondos/movimientos/{id}` (ms06).
- **Trazas:** HU-35, RF-28, CU-16.

#### UI-INV-14 · Depositar / retirar fondos
- **Ruta:** `/app/fondos/depositar` y `/app/fondos/retirar` · **Prioridad:** Must · **Sprint:** S4 (retiro puede pasar a S7 por la línea de corte)
- **Contenido:** monto, cuenta de origen/destino (simulada en el sandbox, decisión D6), máximo retirable (saldo sin reservas), OTP con `CMP-03`, estado “En proceso” hasta que el broker confirma.
- **Bloqueos:** retiro deshabilitado si el usuario está restringido.
- **Trazas:** HU-33, RF-35, CU-22.

#### UI-INV-15 · Ganancias y pérdidas por periodo
- **Ruta:** `/app/portafolio/pyg` · **Prioridad:** Should · **Sprint:** —
- **Contenido:** rango de fechas, G/P realizada (ventas) y no realizada (posiciones abiertas), gráfico por día o mes.
- **API:** `GET /api/pyg?desde=&hasta=` (ms06).
- **Trazas:** HU-38, RF-30.

### 3.4 Premium (watchlist, alertas y suscripción)

#### UI-INV-16 · Planes y suscripción
- **Ruta:** `/app/premium` · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** comparación estándar vs. Premium, plan mensual (USD 12) y anual (USD 120), botón que redirige al checkout de Stripe. Páginas de retorno `/app/premium/exito` y `/app/premium/cancelado` que esperan la activación por webhook (“Activando tu suscripción…”).
- **API:** `GET /api/suscripciones/planes`, `POST /api/suscripciones/checkout`, `GET /api/suscripciones/me` (ms11).
- **Trazas:** HU-44, RF-16, CU-07.

#### UI-INV-17 · Gestionar suscripción
- **Ruta:** `/app/perfil/suscripcion` · **Prioridad:** Should · **Sprint:** —
- **Contenido:** plan actual, estado, próxima renovación, historial de pagos, *Cambiar plan*, *Cancelar al final del periodo*, enlace al portal de Stripe. Aviso de degradación por fallo de pago.
- **API:** `GET /api/suscripciones/me`, `/api/suscripciones/me/pagos`, `POST /api/suscripciones/me/cancelar`, `POST /api/suscripciones/portal` (ms11).
- **Trazas:** HU-47, RF-36, CU-07.

#### UI-INV-18 · Watchlist
- **Ruta:** `/app/watchlist` · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** tabla de acciones seguidas con cotización en vivo, variación y acceso a alertas; agregar por buscador; quitar. Sin Premium muestra `CMP-06` (invitación a suscribirse).
- **API:** `GET /api/watchlist`, `POST · DELETE /api/watchlist/{ticker}` (ms07), `/ws` (ms13).
- **Trazas:** HU-45, RF-17, CU-15, escenario 1.

#### UI-INV-19 · Alertas de precio
- **Ruta:** `/app/alertas` · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** lista de alertas (activo, dirección por encima/por debajo, umbral, estado activa/pausada/disparada), formulario de creación, edición, pausa, eliminación e historial de disparos.
- **API:** `GET · POST /api/alertas`, `PATCH · DELETE /api/alertas/{id}`, `GET /api/alertas/{id}/historial` (ms07).
- **Trazas:** HU-46, RF-27, RF-37, CU-15, escenarios 1 y 3.

### 3.5 Notificaciones, reportes y perfil

#### UI-INV-20 · Centro de notificaciones
- **Ruta:** `/app/notificaciones` (más campana `CMP-02` en la barra superior) · **Prioridad:** Could (panel) · **Sprint:** —
- **Contenido:** historial con fecha, tipo, canal y estado de entrega; filtros.
- **API:** `GET /api/notificaciones`, `/api/notificaciones/{id}` (ms08).
- **Trazas:** HU-43, RF-59, CU-36.

#### UI-INV-21 · Reportes
- **Ruta:** `/app/reportes` · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** periodo y filtros; resumen de G/P, activos, transacciones y comisiones pagadas; “datos actualizados hasta…”; *Exportar CSV/PDF* (los grandes se generan en segundo plano y se notifican). Opción de reporte mensual automático (HU-57, Could).
- **API:** `GET /api/reportes/usuario/resumen`, `/api/reportes/usuario/comisiones`, `POST /api/reportes/exportaciones`, `GET /api/reportes/exportaciones/{id}` (ms10).
- **Trazas:** HU-54, HU-57, RF-30, CU-18.

#### UI-INV-22 · Perfil: datos personales e intereses
- **Ruta:** `/app/perfil` · **Prioridad:** Should · **Sprint:** —
- **Contenido:** datos personales y de contacto, sectores de interés; un cambio de correo o teléfono pide OTP (`CMP-03`); los datos del broker muestran “se actualizará también en el custodio”.
- **API:** `GET · PATCH /api/usuarios/me`, `GET · PUT /api/usuarios/me/intereses` (ms01).
- **Trazas:** HU-13, RF-57, CU-34.

#### UI-INV-23 · Perfil: preferencias
- **Ruta:** `/app/perfil/preferencias` (pestañas) · **Sprint:** S5 (notificaciones)
- **Pestañas:**
  - **Notificaciones** (Must): matriz evento × canal (órdenes, apertura/cierre, saldo, resumen diario, alertas, fluctuaciones). Cambiar el canal MFA exige OTP en el canal nuevo.
  - **Operaciones** (Should): tipo de orden por defecto, límite diario de operaciones, umbral de autorización doble.
  - **Visualización del portafolio** (Could): gráfico/lista, orden, ocultar activos de menor peso.
  - **Reportes automáticos** (Could): resumen diario y reporte mensual.
- **API:** `GET · PUT /api/usuarios/me/preferencias/{notificaciones|operaciones|visualizacion}` (ms01).
- **Trazas:** HU-12, HU-14, HU-15, HU-42, RF-18, RF-26, RF-56, CU-14.

#### UI-INV-24 · Perfil de inversión
- **Ruta:** `/app/perfil/inversion` · **Prioridad:** Neg. · **Sprint:** —
- **Contenido:** nivel de riesgo, objetivos financieros, historial de versiones.
- **Trazas:** HU-65, RF-53, CU-30.

#### UI-INV-25 · Seguridad y sesión
- **Ruta:** `/app/perfil/seguridad` · **Prioridad:** Should · **Sprint:** S7 (extensión)
- **Contenido:** cambiar contraseña, canal MFA, *Cerrar sesión*.
- **API:** `POST /api/auth/logout` (ms01).
- **Trazas:** HU-11, RF-38, CU-24.

### 3.6 Asesoría vista por el inversionista (escenario 6, Neg.)

#### UI-INV-26 · Mi comisionista
- **Ruta:** `/app/comisionista` · **Prioridad:** Neg. · **Sprint:** S7 (extensión condicional, D3)
- **Contenido:** catálogo de comisionistas certificados para elegir; comisionista actual, mandato vigente y sus límites; *Cambiar* o *Desvincular* decidiendo el destino de las órdenes pendientes.
- **API:** `GET /api/comisionistas`, `POST · DELETE /api/asesoria/asociaciones` (ms12).
- **Trazas:** HU-58, HU-64, RF-10, RF-39, CU-25.

#### UI-INV-27 · Propuestas recibidas
- **Ruta:** `/app/comisionista/propuestas` · **Prioridad:** Neg. · **Sprint:** —
- **Contenido:** propuestas del comisionista con sus órdenes, desglose y división 60/40, plazo de respuesta; *Aprobar* (un clic) o *Rechazar*.
- **API:** `GET /api/asesoria/propuestas`, `POST /api/asesoria/propuestas/{id}/aprobar | rechazar` (ms12).
- **Trazas:** HU-60, RF-11, CU-04.

---

## 4. División del comisionista (`/asesor/*`, escenario 6, Neg.)

> Toda esta división depende de la decisión D3 con el cliente. Núcleo mínimo propuesto (16 pts): UI-COM-01, UI-COM-02 y UI-COM-03 más UI-INV-26.

### UI-COM-01 · Cartera de clientes
- **Ruta:** `/asesor/clientes` · **Contenido:** solo clientes asociados, con valor del portafolio, saldo, órdenes pendientes y estado del mandato.
- **API:** `GET /api/asesoria/clientes` (ms12). **Trazas:** HU-59, RF-12, RNF-13.

### UI-COM-02 · Ficha del cliente
- **Ruta:** `/asesor/clientes/:id` · **Contenido:** portafolio, saldo, órdenes y perfil de inversión del cliente (solo lectura); accesos a *Nueva propuesta* y *Operar por mandato*.
- **API:** `GET /api/asesoria/clientes/{id}/perfil-inversion` (ms12) y vistas de ms06/ms04 filtradas por asociación. **Trazas:** HU-59, HU-65, RF-12, RF-53, CU-04.

### UI-COM-03 · Órdenes por revisar
- **Ruta:** `/asesor/revision` · **Contenido:** cola de órdenes creadas por clientes; detalle con desglose 60/40; *Firmar* (firma o credencial de autorización) o *Rechazar con justificación*; plazo antes de expirar.
- **API:** `GET /api/asesoria/ordenes/por-revisar`, `POST /api/asesoria/ordenes/{id}/firmar` (ms12). **Trazas:** HU-61, HU-62, RF-31, CU-19.

### UI-COM-04 · Propuestas
- **Ruta:** `/asesor/propuestas` y `/asesor/propuestas/nueva` · **Contenido:** armar propuesta con una o varias órdenes (activo, tipo, cantidad, precio), validación de fondos y mercado, desglose; seguimiento de estado (enviada, aprobada, rechazada, expirada) y firma tras la aprobación.
- **API:** `GET · POST /api/asesoria/propuestas` (ms12). **Trazas:** HU-60, HU-61, RF-11, CU-04.

### UI-COM-05 · Operación por mandato
- **Ruta:** `/asesor/clientes/:id/operar` · **Contenido:** ticket de orden (reutiliza UI-INV-04/05) con los límites del mandato visibles; la orden queda marcada “creada por el comisionista bajo mandato”.
- **Trazas:** HU-63, RF-32, CU-20.

### UI-COM-06 · Mis comisiones y reportes
- **Ruta:** `/asesor/comisiones` · **Contenido:** comisiones acumuladas por periodo, estado (por liquidar / liquidada), reporte por cliente exportable.
- **API:** `GET /api/comisionistas/me/liquidaciones` (ms06), `GET /api/reportes/comisionista/{clientes|comisiones}` (ms10). **Trazas:** HU-56, HU-66, RF-30, RF-54, CU-31.

---

## 5. División del administrador (`/admin/*`)

### UI-ADM-01 · Inicio del administrador
- **Ruta:** `/admin/inicio` · **Prioridad:** Must · **Sprint:** S3
- **Contenido:** accesos rápidos, estado de mercados, alarmas abiertas, envíos fallidos y salud de integraciones (resúmenes de UI-ADM-07/08/09).

### UI-ADM-02 · Usuarios internos y roles
- **Ruta:** `/admin/usuarios` y `/admin/usuarios/nuevo` · **Prioridad:** Must · **Sprint:** S3
- **Contenido:** listado con filtros (rol, estado), alta de comisionistas (con certificación), oficiales, directivos y administradores; cambiar rol; activar/desactivar. Aviso si se intenta desactivar al último administrador.
- **API:** `GET /api/admin/usuarios`, `PATCH /api/admin/usuarios/{id}/roles`, `PATCH /api/admin/usuarios/{id}/estado` (ms01).
- **Trazas:** HU-09, RF-40, CU-26.

### UI-ADM-03 · Configuración de mercados
- **Ruta:** `/admin/mercados/:codigo` · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** horario de apertura/cierre con zona horaria, calendario de feriados y horarios especiales, contingencias/restricciones temporales, acciones habilitadas. Validación de ventanas (cierre antes de apertura, solapes) y **modal de confirmación** que advierte cuántas órdenes pasarán a *En Revisión* y cuántos usuarios serán notificados.
- **API:** `PUT /api/admin/mercados/{codigo}/horario`, `POST /api/admin/mercados/{codigo}/feriados`, `POST · DELETE /api/admin/mercados/{codigo}/restricciones`, `POST · DELETE /api/admin/mercados/{codigo}/acciones/{ticker}` (ms02).
- **Trazas:** HU-17, RF-14, RNF-14, CU-05, escenario 7.

### UI-ADM-04 · Parámetros de comisión
- **Ruta:** `/admin/comisiones` · **Prioridad:** Should · **Sprint:** —
- **Contenido:** porcentaje por mercado, reparto plataforma/comisionista (debe sumar 100 %), fecha de vigencia e historial de versiones.
- **API:** `GET · PUT /api/admin/comisiones/parametros` (ms06).
- **Trazas:** HU-37, RF-29, CU-17.

### UI-ADM-05 · Liquidación de comisionistas
- **Ruta:** `/admin/liquidaciones` · **Prioridad:** Neg. · **Sprint:** —
- **Contenido:** cierre de periodo, comisiones por pagar por comisionista con detalle por cliente y orden, registrar liquidación (fecha y referencia).
- **Trazas:** HU-66, RF-54, CU-31.

### UI-ADM-06 · Notificaciones y plantillas
- **Ruta:** `/admin/notificaciones` · **Prioridad:** Could · **Sprint:** —
- **Contenido:** panel de todas las notificaciones (canal, tipo, destinatario, estado), envíos fallidos/DLQ con *Reintentar*, edición de plantillas.
- **API:** `GET /api/admin/envios/fallidos`, `POST /api/admin/envios/{id}/reintentar`, `GET · PUT /api/admin/plantillas/{id}` (ms08).
- **Trazas:** HU-43, RF-59, CU-36.

### UI-ADM-07 · Alarmas técnicas
- **Ruta:** `/admin/alarmas` · **Prioridad:** Should (Must el envío de la alarma, HU-05) · **Sprint:** —
- **Contenido:** alarmas agrupadas con severidad, estado y logs relacionados; registrar acción tomada y cerrar. Estado de la tubería de logs (última ejecución, errores, filtros).
- **API:** `GET /api/admin/tuberia/estado`, `GET · PUT /api/admin/tuberia/filtros`, `POST /api/admin/tuberia/ejecutar` (ms14). El listado/cierre de alarmas no tiene endpoint en el catálogo (ver §11). Los logs detallados se consultan en Grafana, fuera de la app.
- **Trazas:** HU-68, HU-05, RF-52, CU-29.

### UI-ADM-08 · Integraciones y salud
- **Ruta:** `/admin/integraciones` · **Prioridad:** Could · **Sprint:** —
- **Contenido:** estado del broker y del proveedor de datos (cuota consumida), conexiones WebSocket activas, conciliación con el broker (disparar y ver diferencias; ajustes con aprobación), reconstrucción de índices y modelos de lectura.
- **API:** `GET /api/admin/broker/estado`, `POST /api/admin/conciliacion` (ms05), `GET /api/admin/proveedor/estado` (ms03), `GET /api/admin/conexiones` (ms13), `POST /api/admin/alertas/reindexar` (ms07), `POST /api/admin/reportes/reproyectar` (ms10).
- **Trazas:** HU-39, RF-47, CU-28.

### UI-ADM-09 · Reglas de anomalía
- **Ruta:** `/admin/reglas-anomalia` · **Prioridad:** Must (umbral) · **Sprint:** S6
- **Contenido:** reglas activas (volumen atípico; spoofing y wash trading si entran), umbrales y ventanas parametrizables; umbral de fluctuaciones significativas (RF-55).
- **API:** `GET · PUT /api/admin/reglas-anomalia` (ms09).
- **Trazas:** HU-51, HU-67, HU-41, RF-20, RF-51, RF-55, RNF-14.
- **Nota:** el catálogo pone este endpoint en ms09 bajo `/admin`; si el oficial también lo administra, se comparte la pantalla con UI-OFC.

---

## 6. División del oficial de cumplimiento (`/cumplimiento/*`)

### UI-OFC-01 · Alertas de cumplimiento
- **Ruta:** `/cumplimiento/alertas` · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** anomalías detectadas (usuario, regla, fecha, severidad, restricción automática aplicada), acceso a investigación.
- **API:** `GET /api/cumplimiento/alertas` (ms09).
- **Trazas:** HU-51, RF-20, CU-06, escenario 8.

### UI-OFC-02 · Búsqueda de auditoría
- **Ruta:** `/cumplimiento/busqueda` · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** filtros por usuario, periodo (p. ej. 30 días), activo, volumen, estado de orden y comisionista; resultados con fecha/hora, activo, volumen, precio, confirmaciones y estado; acceso a la traza de cada orden.
- **API:** `GET /api/auditoria/eventos` (ms09).
- **Trazas:** HU-50, RF-58, CU-35.

### UI-OFC-03 · Ficha del usuario investigado
- **Ruta:** `/cumplimiento/usuarios/:id` · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** estado (Activo / Operaciones Restringidas), actividad de los últimos N días frente al promedio de la plataforma, órdenes detenidas; acciones *Restringir manualmente*, *Abrir investigación*, *Levantar restricción* (con justificación y destino de las órdenes detenidas: reanudar o cancelar).
- **API:** `GET /api/auditoria/usuarios/{id}/actividad`, `POST /api/cumplimiento/usuarios/{id}/restringir | levantar-restriccion`, `POST · PATCH /api/cumplimiento/investigaciones` (ms09).
- **Trazas:** HU-51, HU-53, RF-20, RF-33, RF-48, CU-06, CU-21.

### UI-OFC-04 · Trazabilidad de una orden
- **Ruta:** `/cumplimiento/ordenes/:id` · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** igual que UI-INV-09 pero con acceso a cualquier orden: creación, validación, firma, confirmación de encolado, envío, estados, ejecuciones, comisiones y condiciones de mercado; verificación de la cadena de hashes; *Exportar evidencia*. Marca “traza parcial” si Elasticsearch no responde.
- **API:** `GET /api/auditoria/ordenes/{id}/traza` (ms09).
- **Trazas:** HU-49, HU-48, RF-19, RF-44, CU-23.

### UI-OFC-05 · Reportes de auditoría
- **Ruta:** `/cumplimiento/reportes` · **Prioridad:** Should · **Sprint:** —
- **Contenido:** generar reporte (resumen de actividad, comparación con el promedio, operaciones anómalas), descargar PDF/CSV, historial de quién lo generó y cuándo.
- **API:** `POST /api/auditoria/reportes`, `GET /api/auditoria/reportes/{id}` (ms09).
- **Trazas:** HU-52, RF-58, CU-35.

### UI-OFC-06 · Panel de notificaciones
- **Ruta:** `/cumplimiento/notificaciones` · **Prioridad:** Could · **Sprint:** —
- **Contenido:** misma vista que UI-ADM-06, solo lectura.
- **Trazas:** HU-43, RF-59, CU-36.

---

## 7. División de la junta directiva (`/junta/*`)

### UI-JUN-01 · Dashboard ejecutivo
- **Ruta:** `/junta/dashboard` · **Prioridad:** Must · **Sprint:** S6
- **Contenido:** indicadores (usuarios registrados y activos, volumen y número de transacciones, ingresos por comisiones por fuente y por mercado), gráficos de crecimiento por interés y segmentación por tipo de inversionista, selector de trimestres.
- **API:** `GET /api/reportes/junta/dashboard?trimestres=` (ms10).
- **Trazas:** HU-55, RF-21, CU-09, escenario 9.
- **Simplificación por línea de corte:** tres métricas.

### UI-JUN-02 · Exportaciones
- **Ruta:** `/junta/reportes` · **Prioridad:** Could · **Sprint:** —
- **Contenido:** exportar las métricas a PDF/CSV.
- **API:** `POST /api/reportes/exportaciones` (ms10).

---

## 8. Pantallas de sistema

| ID | Pantalla | Cuándo aparece |
|---|---|---|
| UI-SIS-01 | 404 · Página no encontrada | Ruta inexistente. |
| UI-SIS-02 | 403 · Acceso denegado | El backend responde 403 (rol u objeto, RNF-13). Para funciones Premium se usa `CMP-06`. |
| UI-SIS-03 | Sesión expirada | Token vencido o revocado (401); vuelve a `/login` conservando la ruta de destino. |
| UI-SIS-04 | Error inesperado / servicio no disponible | 5xx o caída de un servicio; muestra un identificador de correlación para soporte. |
| UI-SIS-05 | Cuenta restringida | Página informativa para el usuario en *Operaciones Restringidas*: puede consultar, no operar (CU-01). |

---

## 9. Componentes transversales

| ID | Componente | Dónde se usa | Detalle |
|---|---|---|---|
| CMP-01 | Barra superior del rol | Todas las divisiones con sesión | Logo, menú, estado de mercados (reloj con zona horaria), campana, usuario, cerrar sesión. |
| CMP-02 | Campana y toasts en tiempo real | Inversionista, comisionista | Recibe por `/ws` los mensajes `orden.estado`, `saldo` y `alerta`; muestra un toast y actualiza el contador. |
| CMP-03 | Modal de OTP | Retiro, orden grande, cambio de canal o contacto, recuperación | Reutiliza el mecanismo MFA de ms01 (HU-10 CA4). Reenvío a los 60 s. |
| CMP-04 | Banners de estado de cuenta | Layout del inversionista | *Pendiente de cuenta en custodio*, *Operaciones Restringidas*, *Órdenes en revisión*, *Premium vencido*. |
| CMP-05 | Insignia de estado de orden | Listas y detalles de órdenes | Los 11 estados con color y tooltip: Pendiente (con marca encolada), Firmada por Comisionista, Enviada, En Ejecución, Ejecutada, Cancelada, Rechazada, Expirada, En Revisión, Fallida, Detenida. |
| CMP-06 | Muro Premium | Watchlist, alertas | Ante un 403 de función Premium: explica el beneficio y lleva a UI-INV-16. |
| CMP-07 | Cotización en vivo | Dashboard, detalle, watchlist, ticket | Precio con parpadeo de subida/bajada, bid/ask/spread y aviso de antigüedad del dato. |
| CMP-08 | Selector de periodo y exportación | Reportes, auditoría, P y G, movimientos | Rango de fechas, atajos (7 d, 30 d, trimestre) y botón CSV/PDF. |
| CMP-09 | Tabla con filtros y paginación | Todas las listas | Filtros en la URL para compartir vistas; versión en tarjetas en celular. |
| CMP-10 | Diálogo de confirmación | Acciones destructivas o con efecto | Cancelar orden, cambiar horario, restringir/levantar, desactivar usuario. |

---

## 10. Resumen por sprint

| Sprint | Pantallas | Tarea del cronograma |
|---|---|---|
| S3 · Ver el mercado | UI-PUB-01–06, UI-INV-01–03 (cotización), UI-ADM-01–02, CMP-01, CMP-07, UI-SIS-01–04 | S3-12 |
| S4 · Comprar y vender | UI-INV-04–06, UI-INV-12–14, CMP-03, CMP-05 | S4-11 |
| S5 · Operar informado | UI-INV-03 (histórico), UI-INV-07–10, UI-INV-23 (notificaciones), CMP-02 | S5-10 |
| S6 · Premium y cumplimiento | UI-INV-11, UI-INV-16, UI-INV-18–19, UI-INV-21, UI-INV-09 (traza), UI-ADM-03, UI-ADM-09, UI-OFC-01–04, UI-JUN-01, CMP-04, CMP-06, UI-SIS-05 | Sin tarea de frontend propia en el cronograma (ver pendientes) |
| S7 · Extensión | UI-PUB-07, UI-INV-25; si D3 lo aprueba: UI-INV-26, UI-COM-01–03 | S7-07, S7-08 |
| Sin sprint (Should/Could/Neg.) | UI-INV-15, 17, 20, 22, 24, 27; UI-COM-04–06; UI-ADM-04–08; UI-OFC-05–06; UI-JUN-02 | — |

**Conteo:** 7 públicas · 27 de inversionista · 6 de comisionista · 9 de administrador · 6 de oficial · 2 de junta · 5 de sistema · 10 componentes.

## 11. Pendientes y huecos detectados

1. **Sprint 6 no tiene tarea de frontend.** S3-12, S4-11 y S5-10 cubren el frontend de sus sprints, pero S6 trae 13 pantallas (premium, cumplimiento, junta, horarios) sin una tarea S6-xx que las construya. Conviene agregarla al cronograma y a Jira.
2. **Endpoints faltantes en el catálogo:** re-encolar una orden *En Revisión* (UI-INV-11, ms04); listar y cerrar alarmas técnicas (UI-ADM-07, ms14 o ms08); vistas del comisionista sobre portafolio y órdenes del cliente (UI-COM-02: ms06/ms04 deben filtrar por asociación con ms12).
3. **Canales de notificación:** el catálogo de ms01 y S5-01 mencionan WhatsApp; el RF-18 oficial solo habla de correo y SMS. Definir antes de diseñar UI-INV-23.
4. **Mercados visibles:** UI-INV-02 y UI-ADM-03 dependen de D1 (solo NYSE/NASDAQ o también LSE/TSE/ASX en modo informativo).
5. **Framework y librería de gráficos** (velas en UI-INV-03, dashboard en UI-JUN-01): se deciden en S2-11.
6. **Sesión en el navegador:** cookie HttpOnly/SameSite o token en memoria (RNF-04); afecta UI-PUB-06 y UI-SIS-03, y debe alinearse con la opción de validación JWT en inf01 (corrección 1 del CLAUDE.md).
