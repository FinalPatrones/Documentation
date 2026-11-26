**Acta de Reunión** \| Review y Retrospectiva del Sprint 4 · Comprar y vender — BORRADOR

> **Borrador preparado a partir del repositorio, los PR y Jira (6-nov-2026).** Lo que dependa de
> la reunión (asistentes, hora, comentarios y aceptación del cliente, firmas) está marcado con
> `[COMPLETAR]` y debe llenarlo quien asista. No se ha inventado ningún comentario del cliente.

# **Acta de Reunión de Proyecto**

**Sistema de Trading, Simulación y Auditoría**
---

**Fecha:** `[COMPLETAR]`    **Hora de Inicio:** `[COMPLETAR]`    **Duración:** `[COMPLETAR]`
**Asistentes:** `[COMPLETAR]`

## **1\. Orden del Día**

> * Demostración del incremento del Sprint 4: depósito y retiro, compra y venta Market y Limit con previsualización de comisión, ejecución parcial, portafolio y saldo (CU-02, CU-10, CU-16, CU-22; escenario 2 parcial y escenario 4).
> * Resultados de calidad y de la prueba de punta a punta.
> * Riesgos y pendientes.
> * Retrospectiva del equipo.

## **2\. Incremento Entregado (para la demo)**

| Historia / tarea | Qué se muestra | Dónde |
| :---- | :---- | :---- |
| S4-02 · HU-33 · CU-22 | Depósito y retiro con código de un solo uso (correo) y libro de movimientos con desglose de comisión. | Fondos (`/app/fondos`) |
| S4-05 · HU-28 · RF-08 | Previsualización: valor, comisión del 2 %, total y monto a reservar antes de confirmar. | Operar → Revisar orden |
| S4-06 · S4-09 · CU-02 · CU-10 | Compra y venta MARKET y LIMIT; con el mercado cerrado, confirmación explícita y orden en cola hasta la apertura. | Operar, Mis órdenes |
| S4-04 · S4-07 · HU-26 | Seguimiento en vivo de la orden por los 11 estados, ejecución parcial e historial de transiciones. | Detalle de la orden |
| S4-03 · HU-36 | Comisión parametrizable por mercado y división 60/40 con comisionista. | Admin → Comisiones |
| S4-10 · HU-34 · RF-28 · CU-16 | Portafolio valorizado, saldo disponible/reservado y ganancias o pérdidas. | Portafolio, Portafolio → PyG |
| AUD-225 | Estado de las integraciones (Alpaca Broker y Market Data) sin mostrar credenciales. | Admin → Integraciones |

**Guion sugerido:** depositar USD 1 000 con código → previsualizar una compra MARKET de AAPL → confirmar → ver la orden pasar a EJECUTADA → portafolio y saldo → vender una parte → PyG. Con el mercado cerrado, mostrar el encolado. La compra real contra Alpaca requiere el mercado abierto (9:30–16:00 hora de Colombia) y la cuenta del bróker ya fondeada.

## **3\. Calidad y Pruebas**

| Componente | Pruebas | Cobertura | Linters |
| :---- | :---- | :---- | :---- |
| ms04 Órdenes | 44 (saga sobre PostgreSQL real; matriz completa de 121 transiciones) | 88 % | javac -Werror, Checkstyle, PMD |
| ms05 Ejecución | 75 + Postman (4 peticiones, 5 aserciones) | 85 % | compileall, Ruff, Pylint 10/10 |
| ms06 Portafolio y Fondos | 55 (incluye ventas y compras concurrentes) | 96 % | javac -Werror, Checkstyle, PMD |
| FrontEnd | 237 | 89,7 % | tsc, ESLint, Prettier, build |

**Prueba de punta a punta (S4-12, `make saga` en inf04):** `SAGA OK`. Confirmación MARKET con el sistema en marcha: máximo **1,56 s** (RNF-02 pide < 5 s). Liquidación, venta y rechazo por fondos verificados.

## **4\. Hallazgos y Correcciones del Sprint**

> * ms05 no creaba las cuentas de Alpaca: el evento `UsuarioRegistrado` no trae identidad ni dirección; ahora se piden a ms01 (`/interno/usuarios/{id}/datos-broker`). El sandbox tenía 0 cuentas.
> * ms05 descartaba los eventos reales de ms01 por esperar otro formato de sobre; se unificó al sobre plano del contrato.
> * En la VPS no corría el proceso que publica eventos y crea cuentas de ms05; se agregó `ms05-trabajador`.
> * Operar quedaba vacío al entrar desde el menú (parámetro de ruta `undefined`).
> * El commit "Actualización de lenguaje formal" entró a `main` sin PR y dejó 26 pruebas del frontend rotas; se corrigieron.
> * La red de la universidad (firewall Palo Alto) bloquea `accionesud.online` por DNS; la aplicación funciona desde otras redes o con el archivo hosts.

## **5\. Comentarios y Aceptación del Cliente**

> `[COMPLETAR]` Observaciones del cliente, cambios pedidos e historias aceptadas o rechazadas.

## **6\. Retrospectiva del Equipo** (propuesta para discutir)

**Qué funcionó**
> * Contratos de eventos y modelo entidad-relación hechos antes del código: ms04, ms05 y ms06 encajaron con pocos ajustes.
> * Pruebas sobre PostgreSQL real (Testcontainers) y la prueba de punta a punta encontraron errores que los *mocks* no mostraban.

**Qué no funcionó**
> * Cambios directos a `main` sin PR ni pruebas (lenguaje formal) y PR mergeados con el workflow de calidad fallando (ms05).
> * La integración entre servicios se probó tarde en la VPS: los errores de interoperabilidad (sobre de eventos, datos del bróker) aparecieron en producción.
> * Varias sesiones trabajando en el mismo directorio de un repositorio mezclaron cambios entre ramas.

**Acciones propuestas**
> * Protección de rama en `main` en todos los repos: PR obligatorio y `calidad.yml` en verde.
> * Correr `make saga` antes de mergear cambios de ms04, ms05 o ms06.
> * Un `git worktree` por persona o sesión cuando se trabaja en paralelo en el mismo repo.
> * `[COMPLETAR]` acuerdos del equipo.

## **7\. Responsabilidades y Compromisos**

| Responsable | Compromiso / Tarea Asignada | Estado |
| :---- | :---- | :---- |
| `[COMPLETAR]` | Mergear y desplegar ms05 PR #4, ms04 PR #4, ms06 PR #2, inf04 PR #9 y FrontEnd PR #15. | Pendiente |
| `[COMPLETAR]` | Repetir la saga contra la VPS con el mercado abierto y Alpaca sandbox. | Pendiente |
| `[COMPLETAR]` | Rotar el secreto de Alpaca en Infisical `/ms05`. | Pendiente |
| `[COMPLETAR]` | Solicitar la recategorización de `accionesud.online` en Palo Alto o el desbloqueo en la red de la universidad. | Pendiente |

**Firmas:** `[COMPLETAR]`
