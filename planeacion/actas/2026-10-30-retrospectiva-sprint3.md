**Acta Interna** \| Retrospectiva y Velocidad del Sprint 3 · Ver el mercado — 30 de Octubre, 2026

# **Acta de Reunión de Proyecto**

**Sistema de Trading, Simulación y Auditoría**  
---

> Acta interna de **AUD-142 (S3-14)**. Se arma con las notas de Gemini de las reuniones del 30-oct (la retrospectiva), 2-nov y 4-nov (cierre del Sprint 3 en Jira), y con los datos de Jira del 8-nov. Las tres preguntas de la retrospectiva se responden solo con lo que dijo el equipo en esas reuniones.

**Fecha:** 30 de octubre, 2026    **Hora de inicio:** 19:10 GMT-05:00  
**Asistentes:** Daniel Mateo Ballesteros Molina, Carlos Alberto Barriga Gámez, Alejandro Nuñez, Laura Culma

## **1\. Velocidad real del Sprint 3**

Sprint 3 en Jira (id 6): del 27 al 30 de octubre, **cerrado**. Las fechas del cronograma v3 eran del 20 al 26 de octubre. Solo cuentan las tareas en *Listo* o *VERIFICADO* al cierre (DoD).

| Concepto | Puntos |
| :---- | :---- |
| Planeado en el cronograma v3 (S3-01 a S3-13) | **38** |
| Terminado del plan del Sprint 3 (12 de 13 tareas) | **33** |
| No terminado: S3-08 · AUD-136, MFA por WhatsApp (5 pts). Se reabrió el 4-nov y pasó al Sprint 4 por el bloqueo de WhatsApp y Twilio Trial | 5 |
| Arrastre del Sprint 2 cerrado en este sprint: AUD-121 SAD v0.1 (3), AUD-123 contratos y modelo 3FN (3), AUD-126 cuentas *sandbox* (2) | 8 |
| **Total entregado en el sprint** | **41** |

**Lectura:**
- Del plan propio se cumplió el 87 % (33 de 38). Contando el arrastre se entregaron 41 puntos, por encima de los 36–38 de capacidad del cronograma (§1).
- No se activa la línea de corte de la §8 del cronograma, porque la velocidad no quedó por debajo de 36.
- El riesgo no fue de capacidad sino de dependencias externas: WhatsApp exige pago y Twilio Trial está limitado.

## **2\. Retrospectiva**

### **¿Qué salió bien?**

> * Se entregó todo el Incremento 1 salvo el MFA por WhatsApp: registro, cuenta automática en Alpaca, login con JWT, roles, catálogo de mercados, cotizaciones y la integración con el frontend (4-nov).
> * El frontend de Laura gustó al equipo: *"me pareció bonito y está bien… quedó chévere"* (Alejandro, 30-oct). El 5-nov el cliente elogió la paleta y la traducción.
> * Documentar con OpenAPI/Swagger desde el código en vez de Markdown tuvo el respaldo de todos (30-oct).

### **¿Qué salió mal o nos frenó?**

> * **Fechas del cronograma:** el calendario de Jira no coincidía con el avance real; los sprints iban una semana adelantados respecto al trabajo (Carlos y Alejandro, 30-oct; Carlos lo volvió a señalar el 4-nov).
> * **Carga y tiempos:** el cronograma *"queda muy pesado"* (Alejandro, 30-oct) y obliga a trabajar dos fines de semana (Mateo, 2-nov).
> * **Revisión por pares lenta:** revisar el PR de otra persona tomaba casi lo mismo que escribirlo (Mateo, 30-oct). Esto frenaba los merges.
> * **Faltaban tareas en Jira:** no había actividades de frontend ni de pruebas, ni varias de infraestructura (2-nov).
> * **Dependencia externa:** S3-08 no se cerró porque WhatsApp exige pago y tarjeta, y SMS no tiene opción gratuita (2-nov).

### **¿Qué vamos a cambiar en el Sprint 4? (máximo 3 acciones)**

| # | Acción | Responsable | Origen | Estado (8-nov) |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Correr una semana las fechas de los sprints en Jira y contar fines de semana y uso de IA en el cronograma. | Carlos Alberto Barriga | 30-oct | Hecho: Jira tiene hoy el Sprint 4 del 5 al 8-nov, el Sprint 5 del 6 al 10-nov, el Sprint 6 del 10 al 17-nov y el Sprint 7 del 17 al 25-nov. |
| 2 | Agregar a Jira las tareas que faltaban de frontend, pruebas e infraestructura, con descripción ampliada. | Carlos Alberto Barriga (Scrum Master) | 2-nov | Hecho: AUD-193 a AUD-224 se crearon el 2-nov y AUD-225 el 3-nov. |
| 3 | Avisar con anticipación las tareas que no se van a terminar, para pedir apoyo o pasarlas al siguiente sprint. | El grupo | 4-nov | Vigente. |

## **3\. Otras decisiones del 30-oct**

> * **Merge directo:** cada desarrollador puede mergear sus propios cambios sin revisión obligatoria. Si tiene dudas, pide revisión a un compañero. Esto revierte la regla de dos aprobaciones del acta del 26-oct.
> * **Documentación de APIs:** OpenAPI/Swagger como estándar (§10 de `repositorios/CLAUDE.md`).
> * **Revisión bibliográfica:** el grupo documental es Laura y Alejandro, con una sola base de datos académica y una sola cadena de búsqueda. La entrega documental fue el martes 3-nov antes de las 2 p. m.

## **4\. Cierre del sprint en Jira**

> * El Sprint 3 está cerrado. S3-08 (AUD-136) pasó al Sprint 4 el 4-nov y se verificó el 5-nov.
> * S3-14 (AUD-142), esta tarea, queda con el acta con el cliente (`2026-10-27.md`), esta acta interna y la de la demostración (`2026-11-05.md`).

## **5\. Compromisos**

| Responsable | Compromiso | Estado |
| :---- | :---- | :---- |
| Alejandro Nuñez | Publicar la documentación Swagger de su microservicio. | Sin verificar en esta acta. |
| Alejandro Nuñez | Enviar al chat el recordatorio de las tareas del Sprint 3. | Sin evidencia en el repositorio. |
| Alejandro Nuñez | Completar y subir las 2 actas pendientes de cuando fue Scrum Master. | Actas del cliente #2 y #3 en Drive. |
| Carlos Alberto Barriga | Correr una semana las fechas de los sprints en Jira. | Hecho. |
| Laura Culma | Enviar el PR del frontend para integrarlo a `main`. | Hecho: FrontEnd PR #4, mergeado el 31-oct. |
| El grupo | Reunirse el lunes 2-nov a las 7 p. m. para revisar avances y repartir el frontend. | Hecho (reunión del 2-nov). |
