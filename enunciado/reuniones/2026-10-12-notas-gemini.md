# **📝 Las notas**

oct 13, 2026

## **Reunión del 12 oct 2026 a las 19:45 GMT-05:00**

Registros de la reunión [Transcripción](https://docs.google.com/document/d/1nhXVXwnkv8l3hxlPhB2XUVjT0IWlmisLo2LfD1yH14w/edit?usp=drive_web&tab=t.gverepnr7yhj) 

### **Resumen**

Planificación de proyecto con definición de cronograma y adquisición de dominio web.

**Constitución y Cronograma**  
Definición del acta de constitución y el cronograma de 7 semanas.

**Estrategia y Roles**  
Acuerdos sobre repositorios separados y estandarización de roles Scrum.

**Adquisición de Dominio**  
Compra aprobada del dominio web y distribución equitativa de costos por 1000 por integrante.

### **Decisiones**

## Requiere más debate

* **Definición de la estructura de repositorios** El equipo aplazó la decisión sobre si utilizar múltiples repositorios por microservicio o un repositorio único para evaluar la propuesta de unificación.

## Acordada

* **Limitación del alcance a bolsa estadounidense** El equipo acordó limitar el alcance técnico del proyecto integrando únicamente a Alpaca con una bolsa de valores estadounidense.

* **Designación del Product Owner como interlocutor** El grupo acordó que el Product Owner sea el único interlocutor formal con el cliente para la gestión de cambios en el alcance.

* **Aprobación obligatoria de dos revisores por pull request** Se acordó que cada pull request requerirá la revisión y autorización de dos revisores técnicos antes de su aprobación.

* **Estructura de tres ramas para control de versiones** Se estableció el uso de tres ramas (producción, pruebas y desarrollo) donde pruebas y producción solo se actualizan mediante pull requests autorizados.

* **Enfoque de escalabilidad horizontal para el sistema** Se acordó proyectar la arquitectura de manera modular para permitir una escalabilidad horizontal futura de hasta 5000 usuarios con un prototipo limitado en VPS.

* **Inclusión de roles de Scrum en el documento** Se acordó documentar y estructurar formalmente los roles de Scrum dentro de la documentación del proyecto.

* **Sustitución de WBS por épicas en el acta** Se acordó utilizar épicas en lugar de WBS dentro del acta de constitución del proyecto.

* **Adquisición colaborativa del dominio web** Se acordó comprar el dominio web mediante un aporte económico equitativo de mil por parte de cada integrante.

### **Próximos pasos**

- [ ] \[Laura Culma\] Preguntar metas cliente: Consultar al cliente sobre sus expectativas de ganancias y frecuencia de compra semanal.

- [ ] \[El grupo\] Validar objetivos roles: Revisar y confirmar los objetivos definidos para cada rol en el documento de acta.

- [ ] \[daniel Mateo ballesteros molina\] Mostrar sugerencias arquitectura: Presentar al equipo las sugerencias de arquitectura obtenidas de la herramienta Cloud.

- [ ] \[daniel Mateo ballesteros molina\] Compartir credenciales VPS: Enviar las credenciales de acceso administrativo al servidor virtual una vez obtenidas.

- [ ] \[El grupo\] Listar microservicios: Incluir la relación detallada de los microservicios en el acta de constitución para asegurar concordancia documental.

- [ ] \[daniel Mateo ballesteros molina\] Presentar arquitectura cliente: Validar la propuesta de arquitectura con el cliente durante la reunión programada.

- [ ] \[Carlos Alberto Barriga Gamez\] Redactar acta constitución: Crear el bosquejo inicial del documento legal que incluirá los compromisos acordados.

- [ ] \[El grupo\] Justificar metodología: Agregar la descripción y justificación de la metodología ágil seleccionada dentro del acta.

- [ ] \[Carlos Alberto Barriga Gamez\] Actualizar cronograma: Integrar la planificación detallada de fases y reuniones en el documento de constitución.

- [ ] \[daniel Mateo ballesteros molina\] Ajustar reuniones diarias: Actualizar la programación de reuniones diarias en el acta para reflejar la frecuencia lunes, miércoles y viernes.

- [ ] \[daniel Mateo ballesteros molina\] Actualizar cronograma: Subir el cronograma actualizado al tablero de Jira y generar el archivo Markdown para incluirlo en el documento de planeación.

- [ ] \[The group\] Finalizar acta: Finalizar la estructura de las metas del proyecto y la sección de roles de Scrum en el acta de constitución.

- [ ] \[The group\] Estandarizar métricas: Unificar los objetivos y métricas de los líderes de calidad y planeación para mantener la coherencia en el documento.

- [ ] \[The group\] Definir disponibilidad: Definir y documentar la disponibilidad horaria de cada integrante del equipo.

- [ ] \[The group\] Actualizar estructura: Reemplazar la estructura del desglose de trabajo por épicas dentro del acta de constitución.

- [ ] \[Alejandro Nuñez, daniel Mateo ballesteros molina\] {Registrar disponibilidad}: Incluir la disponibilidad horaria laboral en el documento compartido de trabajo.

- [ ] \[El grupo\] {Revisar documento}: Realizar una revisión general del documento y verificar las funciones asignadas a cada integrante.

- [ ] \[daniel Mateo ballesteros molina\] {Añadir épicas}: Incorporar la información de las épicas en el documento de trabajo.

- [ ] \[daniel Mateo ballesteros molina\] {Confirmar WS}: Confirmar la fecha y los detalles para la inclusión del contenido relacionado con el WS.

- [ ] \[Alejandro Nuñez, Laura Culma\] {Migrar a LaTeX}: Transcribir el contenido final del documento al formato LaTeX.

### **Detalles**

**Acta de Constitución y Estructura del Documento**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez discuten el uso de la plantilla subida por el profesor para la elaboración del acta de constitución, abarcando la portada, la tabla de contenido, la descripción del documento, el propósito y la audiencia. daniel Mateo ballesteros molina señala que cada integrante debe llenar los objetivos correspondientes a sus roles definidos previamente, los cuales pueden ser optimizados ([00:01:21](#00:01:21)).

---

**Cronograma y Planificación de Siete Semanas**: daniel Mateo ballesteros molina proyecta el cronograma general de siete semanas para el proyecto, donde la primera semana incluye el catálogo de arquitectura, el diagrama por dominios y los requisitos funcionales y no funcionales, mientras que la segunda semana contempla la firma del acta de constitución, el backlog estimado en Jira, los mockups y la configuración inicial de la Virtual Private Server (VPS) ([00:02:33](#00:02:33)). Las semanas siguientes abarcan desde la autenticación y la integración con la API de Alpaca para una bolsa estadounidense hasta microservicios específicos, pasarelas de pago con Stripe y el despliegue final ([00:04:51](#00:04:51)) ([00:07:14](#00:07:14)).

---

**Estrategia de Repositorios y Elección de Lenguajes de Programación**: Alejandro Nuñez plantea la disyuntiva sobre si utilizar un único repositorio para todos los microservicios o un repositorio por cada microservicio, respaldado por la experiencia compartida por un compañero, mientras daniel Mateo ballesteros molina argumenta que se prefieren repositorios separados por microservicio o dominio para facilitar el despliegue individual a pesar de la complejidad de desarrollo ([00:11:04](#00:11:04)) ([00:18:40](#00:18:40)). Asimismo, se evalúan los lenguajes de programación requeridos como Go, Elixir, Python, Java y Perl para el procesamiento de registros, reconociendo las curvas de aprendizaje asociadas ([00:12:14](#00:12:14)).

---

**Enfoque y Alcance del Primer Sprint**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez detallan que el primer sprint se enfoca fuertemente en el sistema de autenticación de inicio de sesión, la integración con RabbitMQ y la primera integración con la bolsa estadounidense Alpaca para los paneles de mercado, cotizaciones e históricos reales ([00:15:54](#00:15:54)). Adicionalmente, se prioriza la configuración de servidores de infraestructura DevOps, incluyendo ejecutores de GitHub, Nginx, direcciones IP públicas y contenedores en Docker ([00:17:16](#00:17:16)).

---

**Configuración y Demostración de la Herramienta Jira Premium**: Alejandro Nuñez comparte pantalla y demuestra las funcionalidades de Jira Premium, incluyendo el tablero Scrum, la gestión de sprints, la configuración de fechas en el calendario, la integración con GitHub y Cloud, y la sección de documentos tipo Confluence ([00:24:58](#00:24:58)). Debido a que Carlos Alberto Barriga Gamez reporta problemas para visualizar el tablero compartido, Alejandro Nuñez facilita el enlace de acceso directo a través del chat grupal ([00:22:21](#00:22:21)) ([00:29:09](#00:29:09)).

---

**Revisión de Objetivos por Rol y Metodología Ágil**: Carlos Alberto Barriga Gamez y Laura Culma revisan los objetivos asignados a cada rol estático en el documento del acta de constitución, acordando ajustarlos con los roles de Scrum como Scrum Master y Product Owner ([00:33:17](#00:33:17)). Además, Laura Culma consulta sobre la actualización de la tabla de contenido en el procesador de documentos, recibiendo orientación de Carlos Alberto Barriga Gamez sobre el uso de encabezados ([00:47:38](#00:47:38)).

---

**Calendario de Reuniones y Normas de Resolución de Conflictos**: daniel Mateo ballesteros molina establece las reuniones sincrónicas recurrentes los lunes, miércoles y viernes a las 7:00 de la noche, con una duración de 10 a 15 minutos para las reuniones diarias, complementadas con seguimiento asincrónico si surge algún día festivo ([00:42:47](#00:42:47)) ([00:45:45](#00:45:45)). Finalmente, se debaten las cláusulas de resolución de conflictos y los protocolos de comunicación con el cliente, acordando que el Product Owner posea la facultad para definir requerimientos y gestionar cambios de alcance ([00:52:51](#00:52:51)).

---

**Proceso de revisión de solicitudes de extracción y estrategia de ramas en Git**: Se discutió cómo manejar las solicitudes de extracción (\*pull requests\*) y la estrategia de ramas en Git para evitar conflictos en el código principal del proyecto. daniel Mateo ballesteros molina propuso utilizar tres ramas principales: producción, pruebas y desarrollo, configurando un despliegue automático hacia la red privada virtual en la rama de pruebas ([00:57:00](#00:57:00)) ([01:01:41](#01:01:41)). Respecto a las aprobaciones, Alejandro Nuñez solicitó que cada solicitud de extracción cuente con la revisión y autorización obligatoria de dos personas: Carlos Alberto Barriga Gamez (líder de desarrollo) y Alejandro Nuñez ([01:00:51](#01:00:51)). Debido a que la versión gratuita de GitHub no permite bloquear ramas directamente, se acordó proteger las ramas de pruebas y producción permitiendo actualizaciones únicamente mediante solicitudes de extracción autorizadas y validadas por el pipeline de integración continua ([01:01:41](#01:01:41)).

---

**Actualización del cronograma y gestión en Jira**: Ante el avance de la reunión, Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina abordaron la estructuración de las tareas pendientes ([01:02:39](#01:02:39)). daniel Mateo ballesteros molina se comprometió a subir el cronograma formal y las historias de usuario a la plataforma Jira, así como a generar el archivo en formato Markdown correspondiente para incluirlo en la carpeta de planeación de Google Drive (específicamente en el archivo de resumen de incremento) ([01:09:27](#01:09:27)) ([01:26:06](#01:26:06)). El equipo acordó priorizar esta documentación sobre la configuración de la red privada virtual para la sesión programada del día siguiente ([01:06:53](#01:06:53)).

---

**Definición de metas del proyecto y restricciones técnicas**: El equipo revisó la redacción de las metas del proyecto y las restricciones operativas que deben documentarse en el acta de constitución ([01:10:38](#01:10:38)). Laura Culma propuso enfocar las metas hacia una estructura modular y escalable horizontalmente en la nube ([01:14:17](#01:14:17)). daniel Mateo ballesteros molina redactó formalmente que el aplicativo estará proyectado para soportar en un futuro hasta 5,000 usuarios y 15 usuarios concurrentes sin degradar los tiempos de respuesta por encima de 2 segundos, aclarando que el prototipo inicial entregado en la red privada virtual tendrá capacidad limitada de usuarios ([01:12:00](#01:12:00)). Asimismo, se ratificó como limitación técnica que el sistema utilizará exclusivamente la plataforma Alpaca y operará en Estados Unidos ([01:10:38](#01:10:38)).

---

**Estandarización de roles y objetivos SCRUM**: Laura Culma y Carlos Alberto Barriga Gamez revisaron la inclusión de los roles metodológicos de SCRUM y la estructura de sus objetivos dentro del documento constitutivo ([01:15:55](#01:15:55)). Laura Culma solicitó estandarizar los objetivos y métricas de los roles de calidad y planeación bajo un formato consistente (como objetivo uno y objetivo dos con sus respectivas métricas) ([01:17:14](#01:17:14)). Carlos Alberto Barriga Gamez colaboró formateando las secciones y encabezados correspondientes para organizar adecuadamente los conjuntos de roles en el documento ([01:15:55](#01:15:55)) ([01:18:42](#01:18:42)).

---

**Validación del cronograma e historias de usuario en Jira**: Durante la revisión de las tareas en la plataforma Jira, Laura Culma intentó visualizar el calendario y las historias de usuario compartidas por daniel Mateo ballesteros molina, pero experimentó problemas para localizarlas. daniel Mateo ballesteros molina reconoció que había subido la información en un espacio incorrecto ("desarrollo aplicativo"), por lo que se comprometió a reubicar los archivos en el espacio correcto para que el equipo pudiera validarlos ([01:26:06](#01:26:06)).

---

**Planificación de reuniones institucionales y reemplazo de Amazon Web Services por épicas**: Carlos Alberto Barriga Gamez planteó dudas sobre cómo completar la tabla de reuniones en el documento constitutivo, debatiendo si debía reflejar las reuniones planificadas de todo el proyecto o el historial de encuentros ([01:29:23](#01:29:23)). daniel Mateo ballesteros molina detalló la periodicidad de los espacios clave, mencionando las reuniones con el cliente los martes y las sesiones de refinamiento de la pila de trabajo (\*backlog\*) los miércoles ([01:33:11](#01:33:11)). Adicionalmente, Laura Culma indicó que las referencias a Amazon Web Services en el acta debían sustituirse por épicas ([01:36:22](#01:36:22)).

---

**Definición de disponibilidad horaria del equipo y asignación de tareas finales**: El equipo discutió el llenado de la tabla de disponibilidad horaria por persona en el documento de constitución, aclarando por sugerencia de Laura Culma que esta representa el horario de trabajo colaborativo, desarrollo técnico y disponibilidad general para sincronizarse y realizar entregables (donde Laura Culma estimó 10 horas semanales o 2 horas diarias), debiendo actualizarla Carlos Alberto Barriga Gamez, Alejandro Nuñez y daniel Mateo ballesteros molina ([01:47:03](#01:47:03)). Para finalizar, se asignaron las tareas de cierre: daniel Mateo ballesteros molina enviará los detalles de las épicas, mientras que Alejandro Nuñez y Laura Culma se encargarán de pasar el documento completo a formato LaTeX para la revisión general y presentación del día siguiente ([01:53:37](#01:53:37)).

---

**Discusión sobre estimaciones de precios y costos**: Durante la reunión se aborda el problema de la falta de definición en cuanto a los precios y los costos pendientes del proyecto. Laura Culma plantea la duda sobre cómo calcular los precios y si se deben solicitar estimaciones a otra persona, ante lo cual Carlos Alberto Barriga Gamez responde que no sabe. Alejandro Nuñez expresa su perspectiva de que es mejor evitar inventar costos y esperar hasta contar con información real. No se establece una decisión final sobre este punto, manteniendo la postura de no especular con las cifras ([01:57:34](#01:57:34)).

---

**Adquisición del dominio web y distribución de costos**: Se discute la necesidad de adquirir un dominio web para el proyecto y la forma de financiarlo. daniel Mateo ballesteros molina informa que encontró un dominio llamado acciones punto online con un costo de cuatro mil que incluye una cuenta de correo electrónico. Alejandro Nuñez y daniel Mateo ballesteros molina muestran su aprobación ante la opción presentada. Como decisión y consenso final, Alejandro Nuñez propone que cada persona participante aporte mil para cubrir el valor total, lo cual cuenta con la aceptación de Laura Culma ([01:57:34](#01:57:34)).

*Revisa las notas de Gemini para asegurarte de que sean precisas. [Obtén sugerencias y descubre cómo Gemini toma notas](https://support.google.com/meet/answer/14754931)*

*Cómo es la calidad de **estas notas específicas?** [Responde una breve encuesta](https://google.qualtrics.com/jfe/form/SV_5bXzKQfylMIhSXc?confid=Tmpzonr2mmiE0YrxeqwpDxIYOBEQAjIGCIoCIAAYAQg&detailLevel=standard&hasImages=False&entryPoint=footerMain&isGoogler=False&lang=es-US) para darnos tu opinión; por ejemplo, cuán útiles te resultaron las notas.*

# **📖 Transcripción**

oct 13, 2026

## **Reunión del 12 oct 2026 a las 19:45 GMT-05:00 \- Transcripción**

### **00:00:00**

**Laura Culma:** Creo que es más de eso, pero sí estaría bien preguntarle, pero creo que sería algo así lo de personalización de tal vez cuál es el alcance que quiere obtener en ganancias, cuánto quisiera comprar, no sé, semanalmente, algo así tal vez. M.

**Carlos Alberto Barriga Gamez:** Lo hem definido como una pregunta para él. es que entre tantas cosas cuenta este escenario uno era que

**daniel Mateo ballesteros molina:** Qué pena. E entonces, acta de constitución portada, ya la tenemos. Tabla de contenido, bueno, lista de figuras, bueno, lista de tablas, bueno, descripción del documento, propósito y audiencia, eso ya lo tenemos. organización del documento convenciones, termoología y definiciones.

**Carlos Alberto Barriga Gamez:** no pues, o sea, ahí Aquí sí,

**daniel Mateo ballesteros molina:** Nos faltó un tema de formato, entonces

**Carlos Alberto Barriga Gamez:** pues, o sea, más que nada es que pues eh yo utilicé la plantilla esa que subió y no no le añadí más cosas

**daniel Mateo ballesteros molina:** compromisos global.

**Carlos Alberto Barriga Gamez:** porque esta sí era como una plantilla de él.

### **00:01:21** {#00:01:21}

**daniel Mateo ballesteros molina:** Y esa la mandó él o la sacamos de ya.

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** Objetivos, objetivos de equipo, objetivos de los roles. De los objetivos de los roles, cada quien ya ya llenó su parte. Yo no he llenado la mía.

**Carlos Alberto Barriga Gamez:** Eh, pues yo llené como, o sea, yo llené todos los objetivos como un poco como ayudándome algo de la pero pueden haber mejoras de pronto.

**Laura Culma:** Sí, de lo que vi Carlos hizo esa parte.

**daniel Mateo ballesteros molina:** Ya, como cada uno ya tiene como un rol definido, agarran su parte y lo leen y determinan si entra o no entra

**Laura Culma:** Epa,

**daniel Mateo ballesteros molina:** y eso quedan los pendientes.

**Laura Culma:** eh,

**daniel Mateo ballesteros molina:** Gracias.

**Laura Culma:** no sé si para lo del cronograma,

**Alejandro Nuñez:** Listo. Listo. Ok.

**Laura Culma:** eh, Mateo, usas lo que te tiró creo que Cloud y nos los muestras para si algo poner eso con lo de las épicas.

**Carlos Alberto Barriga Gamez:** Sí, hasta pensaba como, o sea, tenerlo como en un documento o algo, o sea, como unía algunas cosas deo la acta de constitución va separada, pero ah, no, mentira, no también el cronograma del acta de constitución,

### **00:02:33** {#00:02:33}

**Laura Culma:** Sí, sí,

**Carlos Alberto Barriga Gamez:** eso sí,

**Laura Culma:** ahí va el cronograma también.

**Carlos Alberto Barriga Gamez:** porque tenemos como algunas cosas hechas cona, entonces no sé pues como para unir y mostrarle fácil mañana. M.

**Laura Culma:** Sí, igual ahorita cuando pongamos todo el cronograma todos echar una revisada, incluso también mandárselo ahí a ver qué opina del documento, del acta, a ver si hay Hay que hacer modificación.

**daniel Mateo ballesteros molina:** U

**daniel Mateo ballesteros molina:** u. Hola.

**Carlos Alberto Barriga Gamez:** Ahí se escucha. M.

**daniel Mateo ballesteros molina:** Ya. Entonces, en resumidas cuentas está proyectado para siete semanas. La primer semana es el catálogo de de arquitectura, diagrama por dominios y borrador de los eh requisitos funcionales, eh requisitos no funcionales y las historias de usuario. Esto es la reunión de mañana, ¿cierto? En la segunda semana,

**Laura Culma:** en teoría,

**daniel Mateo ballesteros molina:** en la segunda semana queremos tener el acta de constitución firmada, el backlock estimado en gira, mocup gráfico, el SAT, la primera versión, la BPS con la configuración del Docker e y ya es esa es la segunda semana.

### **00:04:51** {#00:04:51}

**Laura Culma:** una pregunta y qué pena Eso fue lo que tú dijiste, que si alguien quería ver y la verdad lo de la configuración.

**daniel Mateo ballesteros molina:** Sí,

**Laura Culma:** Ah, yo quiero estar ahí. Cualquier cosa,

**daniel Mateo ballesteros molina:** sí.

**Laura Culma:** cuando lo vayas a hacer me avisas.

**daniel Mateo ballesteros molina:** Yo en teoría yo pagué eso antier, pero decía que, o sea, ya en teoría ya tengo acceso, pero desde la terminal gráfica no veo cómo acceder al a la, o sea, por ese sh. Voy a encontrarlo y apenas lo encuentro mando las credenciales de de sudo de la BPS y nos ponemos a hacer eso.

**Laura Culma:** E

**daniel Mateo ballesteros molina:** Ya. Entonces, la semana tres es todo este tema de autenticación tanto de nuestra parte como de parte de Alpaca. Entonces, el registro, la cuenta automática en alpaca, el inicio de sesión, la definición de roles, dashboards con mercados, cotización, históricos reales, gateway con JWUT, Rabbit y EMQ. Aquí hay como un peso importante, pero pues aquí en serio, en serio no hay mucha dificultad.

### **00:05:56**

**daniel Mateo ballesteros molina:** Hm. Y esto está orientado al microservicio 1, 2, 3 y 5, que son

**Laura Culma:** Sería bueno ahí en esa en el acta de Constitución poner la lista de los microservicios, ¿no? Para que haya una concordancia con todo.

**daniel Mateo ballesteros molina:** prudente.

**Laura Culma:** Mm, yo creo que sí, ¿no?

**daniel Mateo ballesteros molina:** Es que yo no sé si comprometernos en este momento con esta arquitectura, porque a mí me gustaría pasarle esta arquitectura a Elio y que nos digamos, puede ser,

**Laura Culma:** Ah, okay.

**daniel Mateo ballesteros molina:** no puede ser.

**Laura Culma:** ¿Quieres escuchar un veredicto de él de que nos aconseja?

**daniel Mateo ballesteros molina:** Sí, justo.

**Carlos Alberto Barriga Gamez:** Pues al menosía poner como Sí,

**Laura Culma:** M.

**Carlos Alberto Barriga Gamez:** es cierto, de pronto poner el cronograma sin los servicios, mostrarle en definitiva, yo creo que las dos será como mostrar a ver qué opina y con respecto a lo de la reunión pues hacerle modificaciones eh a todo creo tanto no sé la arquitectura, algo de del cronograma del acta.

**daniel Mateo ballesteros molina:** M.

### **00:07:14** {#00:07:14}

**Carlos Alberto Barriga Gamez:** Yeah.

**daniel Mateo ballesteros molina:** Sí, la segunda semana eh voy a exponer esto rápidamente, está más explicado en en este otro cronograma, pero bueno, eso la primer semana es todo este tema de seguridad y cuentas, ¿no? La segunda semana, ah, bueno, y también visualización de mercados, que es importante, es como solo está Ah, bueno, eso es un una limitación importante que que me gustaría definir. Solo nos vamos con alpaca, por tanto, solo nos vamos con una bolsa gringa, con una bolsa estadounidense dos.

**Carlos Alberto Barriga Gamez:** Pues sí, yo creo que sí.

**daniel Mateo ballesteros molina:** Y ya lleguemos hasta ahí al alcance. Digámosle eso luego. Ah, compra y venta de órdenes de mercado, fondeo, saga completa, resultado del broker, historial, portafolio, saldo, comisiones, ah, y la los servicios sin notificaciones. Hm. Y ya. Eso, este es particularmente importante porque este es el core del negocio. El tres es el multifactor de autenticación, todo el tema de notificaciones, el registro inmutable, la previsualización, cancelación, órdenes condicionales y orden y encolamiento fuera de horario.

### **00:08:49**

**daniel Mateo ballesteros molina:** Ese es el el objetivo. La sexta semana y última semana eh la integración con Stripe, la watchlist y las alertas. las alertas, que es un tema largo y complejo, ¿no? Eh, horarios administrables, la auditoría con filtros, anomalía, anomalía con restricción automática, que es todo el componente estadístico, y los reportes de usuario de la junta. Y por último, eh, toda la entrega de documentación, pruebas de carga y pues determinar cuánto de los requerimientos que dejamos pendientes los incluimos al final. Esa es un poco la lógica que queremos lanzar. Aquí se explica un poco mejor semana a semana qué es lo que se quiere. Hm. de las cuatro semanas de desarrollo, las dos semanas de planeación y la semana de estabilización y despliegue. Ese es el objetivo. Hm. ya. Eso es un poco el cronograma que he proyectado.

**Laura Culma:** A mí me parece bien y sí me parece buena idea lo que dijeron de no poner ahí en todos los microservicios y preguntarle como, "Ey, ¿te parece bien?" Y así.

### **00:10:00**

**Laura Culma:** M.

**daniel Mateo ballesteros molina:** Hm.

**Carlos Alberto Barriga Gamez:** También pensaba de pronto que no sé, es que está chévere todo eso y la la distribución por carpetas que se tiene. Entonces, no sé si eso también dejarlo en un repo que sea como de documentación o algo, o sea,

**daniel Mateo ballesteros molina:** de guitar.

**Carlos Alberto Barriga Gamez:** que sí para el cronograma y eso porque pues es como la forma fácil de de ver bien bonito pues el cronograma, todo eso por lo que son MD. Yeah.

**daniel Mateo ballesteros molina:** Pero creo que Google Drive tiene lector de MD integrado, o sea, si uno abre un MD lo compila.

**Alejandro Nuñez:** Ah, bueno, para revient.

**daniel Mateo ballesteros molina:** Mentí el que lo tienes OneDrive. Ah, no, sí, sí, sí, sí. Ahí lo compila.

**Alejandro Nuñez:** ¡Epa\! ¡Epa\! Una pregunta, digamos, ya que Carlos toca la parte del repositorio, al fin, ¿vamos a hacer cada microservio en un repositorio o en un repositorio? En un repositorio de todos los microservicios por carpetas.

### **00:11:04** {#00:11:04}

**daniel Mateo ballesteros molina:** Yo creo que cada repositorio tiene que tener su propio ¿Qué? Cada microservicio tiene que tener su repositorio. Tampoco hemos hablado ni de colores, ni de formas, ni de logos, ni de que se vea bonito, ni de que sirva en PC y en celular. No, de eso no hemos hablado absolutamente nada. de todo el arte específico.

**Laura Culma:** Yo opino que haya un un repositorio por cada funcionalidad.

**daniel Mateo ballesteros molina:** Visual.

**Laura Culma:** ¿Recuerdas que Mateo habías como en el Excel separado como por

**Alejandro Nuñez:** M.

**Laura Culma:** funcionalidades unos microservicios que se unían y hacían una funcionalidad?

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** Yo creo que estaría mejor hacerlo así.

**daniel Mateo ballesteros molina:** Sí, porque aparte nos conviene a la hora de del despliegue, porque la arquitectura está pensada para aumentar la dificultad de despliegue, pero disminuir la dificultad de desarrollo. Ese es el objetivo entre el documento que yo

**Alejandro Nuñez:** Ja.

**daniel Mateo ballesteros molina:** envié. Ay, perdón. E est por acá.

### **00:12:14** {#00:12:14}

**daniel Mateo ballesteros molina:** Esta es como globalmente la arquitectura.

**Laura Culma:** Bueno,

**daniel Mateo ballesteros molina:** Nos vamos con cinco dominios que son cuenta, mercado, trading, transparencia y externos. Esos son los cinco dominios. Hm. Yo utilicé un una nomenclatura que me inventé un poco del c\*\*\*\*\*. MS número es el microservicio tal. Ah. Ah. Bueno, acá está. MS número es el microservicio tal. DB número es la base de datos tal en concreto relacional, no relacional, caché, motor de búsqueda, almacenamiento de logs o volumen. Todos estos son bases de datos para mí. infraestructura, que es una una pieza de infraestructura que no tiene código. Hablemos del NJ Next, de cubernetes, del Docker Compost, de Y el external, que son eh APIs que vamos a consumir por fuera. Mm, aquí hay una Ah, bueno, y ese es el otro tema. Creo que en general todo se puede, menos datos del mercado, pues la I ha recomendado hacerlo en go y otro lo recomendaba en elixir y el gateway en tiempo real, que es uno de los cores del negocio también.

### **00:13:25**

**daniel Mateo ballesteros molina:** Este está en elixir y en go y son particularmente difíciles. Es negociable, podríamos usar Python, pero eso sería clavarle un lenguaje que no está diseñado para eso. Es una solución. Ah, pero si si es muy complejo, digamos, si alguien se quiere poner la camisa por el equipo, pues que lo vot en Goixir y si no, pues yo los desarrollo. El que no es negociable es Pearl. Pearl sí o sí lo tenemos que utilizar para procesamientos de locks. A pesar de que podríamos hacerlo en Python o en Java. E en definitiva, no son lenguajes que están diseñados para procesamiento de lenguaje natural. Per lo borra, lo borra mal. Ah, entonces tenemos Java, Java, go, Python, Java go, Python, Python,

**Laura Culma:** ¿Cómo es la curva de aprendizaje?

**daniel Mateo ballesteros molina:** Python

**Laura Culma:** Porque yo la verdad jamás en la vida utilizado eso. Ni go.

**Carlos Alberto Barriga Gamez:** Hitos.

**daniel Mateo ballesteros molina:** de Pearl es normal.

### **00:14:25**

**Laura Culma:** Okay. O sea, normal, fácil.

**daniel Mateo ballesteros molina:** Hm. Pues es que es otro lenguaje, es creo que es declarativo, entonces eh puede pasar el código y fallar más adelante. es débil, entonces uno puede cambiar los tipos de variables, las librerías se inyectan extraño, los módulos se inyectan de forma extraña, es una lógica diferente de programación, pero en general no es difícil. No es difícil eso, es echarse media hora una leidita a la documentación, media hora con la y sale. No, no, no es tan complicado, ni pe ni go.

**Laura Culma:** Está No.

**daniel Mateo ballesteros molina:** Y entramos a evaluar cuando llegue el momento, ¿cierto? Eso lo determinará el Scrom Master del momento. Ja Python Ruby Go. Y se me Ah, bueno, ya me acordé por qué fue que abrí este documento. Porque los microservicios e del 1 al 14 pues cubren todos los requerimientos funcionales y todos los requerimientos no funcionales hasta cierto punto hablan sobre las funcionalidades puntuales que tiene cada microservicio y y demás que hacen.

### **00:15:54** {#00:15:54}

**daniel Mateo ballesteros molina:** Este es este es ¿qué? El primer microservicio de autenticación, ¿no? Todo el sistema de out de registro, logueo, multifactor de autenticación de verificación y reenvío, la refrescación del token, el logout, la verificación, hm las llaves públicas para validar los JWTs. tiene que ver con que los diferentes backends e pues van a tener que validar en algún punto el JWT, entonces necesitan la llave privada y ellos no deberían tenerla. Entonces se la solicitan al login para para hacerlo. Ah.

**Carlos Alberto Barriga Gamez:** Vengan en el sprint no incluye solamente cosas de de login o incluye más cosas. Es que yo me acuerdo que algún momento he dicho en una clase como que no dijéramos que como que empezaríamos solamente con eso que porque pues era bueno una huevonada por lo que no era como la lógica así fuerte negocio.

**daniel Mateo ballesteros molina:** Sí, el de hecho sí, el primer sprint está pensado para el sistema de logueo. El verdadero fuerte del primer sprint está en todo el sistema de Rabit MQ y la primera integración con Alpaca, que son los dashboards de mercado.

### **00:17:16** {#00:17:16}

**daniel Mateo ballesteros molina:** M,

**Carlos Alberto Barriga Gamez:** También cotizaciones históricos reales.

**daniel Mateo ballesteros molina:** sí,

**Carlos Alberto Barriga Gamez:** Sí. Bien, bien,

**daniel Mateo ballesteros molina:** aquí radica un poco el fuerte de primer sprint,

**Carlos Alberto Barriga Gamez:** bien.

**daniel Mateo ballesteros molina:** que tiene más que ver con que nos demos en la ja con la IPI y definamos qué tan usable o no usable es e al pack. Y ya.

**Carlos Alberto Barriga Gamez:** está M.

**daniel Mateo ballesteros molina:** Hm. Y lo el otro eh el otro frente que es particularmente pesado es la configuración de servidores, que es hm M definir los runers de GitHub, el Ninex, la IP pública, el servidor y toda esta situación que es, o sea, en teoría, en teoría viene en teoría del bobs cada vez que hay un proyecto nuevo, eh, lo configura, ¿no? configura el C, configura el CD, configura M eh los contenedores, el Docker Compost, el Docker F, digamos, todo este tipo de situaciones, los servicios de la nube, el despliegue, el HPA, eso es a lo que se dedica el el de BOBS, pero resulta que eso se hace como la primer semana, o sea, uno necesita eso para empezar a trabajar.

### **00:18:40** {#00:18:40}

**daniel Mateo ballesteros molina:** Entonces, si en esta primer semana por debajo tenemos toda la configuración de desarrollo, es decir, son 12 microservicios, 13, eh los 12 repositorios con el repositorio de Fronen, con el NJ Next y con las conexiones y con los MOC y con el C, con el CD y toda esta situación, ¿no? Si logramos tener toda esta situación la primer semana que la arquitectura está un poco pensada en darle la carga a ese frente, pues si ese es el objetivo esta semana. De lejos si se ve como sistema de logueo más cerca es un poquito más difícil. M.

**Carlos Alberto Barriga Gamez:** Pues mínimamente lo bueno es que se tiene ese tema delbard con con mercado, las compaciones, o sea, lo el tema del de la API y y con respecto a eso de los 12 repos de git, pues no sé, también como que eso podía ser bueno que es complejo de unificar al final,

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** Pero

**Alejandro Nuñez:** es que digamos unos compañeros, digamos un compañero en específico que hizo el proyecto hace un año me dijo eso que él en lo personal me recomendaba solo un repositorio y pues con el Docker ya se puede alzar casi la mayoría de servicios, pero pues realmente ahí sí es como queda decisión de todo el grupo.

### **00:20:06**

**Alejandro Nuñez:** Ah.

**daniel Mateo ballesteros molina:** Sí, pero eso pasa. al al escalamiento horizontal o o sea, eso digamos si yo despliego de los 12 repositorios una funcionalidad de los logs,

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** tengo que tumbar todo el aplicativo solo para levantar la funcionalidad de logs. O sea, que si es más fácil, sí es más fácil, pero pero qué pero uno pierde maniobrabilidad. Igual sí, no, no sé qué opinen si nos movemos así.

**Laura Culma:** Eh, yo creo que estaría bien también, como dice Alejandro.

**daniel Mateo ballesteros molina:** Un solo repo de back.

**Laura Culma:** Sí, pues realmente igual nunca he manejado como realmente nunca he manejado más de de un repo, así que no sé que igual tan difícil sea y pues igual también me da vaina pues sí de que tan difícil sea unificar todo y más en microservicios.

**Carlos Alberto Barriga Gamez:** Yep. Yeah.

**Alejandro Nuñez:** O Pues podríamos dejar eso en standby y si algo pues me gustaría como saber más exactamente cómo Mateo piensa unificar los repositorios y todo eso y si para mí si o sea se puede, ¿no?

### **00:21:21**

**Alejandro Nuñez:** Pues lo hacemos. O sea, yo no digo que no solo un repo, sino pues es que la verdad no sé cómo y un compañero me dijo que era complicado.

**Laura Culma:** Sí, igual yo opino lo mismo que Alejandro. Igual yo tampoco sé. Es más como el miedo por el desconocimiento que cualquier otra cosa.

**Carlos Alberto Barriga Gamez:** Porque sí un poco como que se de una manera se levantaría una sola cosa, o sea, una sola cosa que incluye todo, mientras que de la otra forma como que son 12 cosas que se levantan en momentos diferentes.

**Alejandro Nuñez:** A la vez.

**Carlos Alberto Barriga Gamez:** Pues pues sí tienes es como no esperar a ver qué

**Laura Culma:** Yo siento que igual lo que les dije ahorita, si lo vamos a hacer en diferentes hacer diferentes repost por funcionalidad más no por microservicio.

**Carlos Alberto Barriga Gamez:** por funcionalidad. Es que en teoría como que los microservicios son las funcionalidades un poco. Co?

**Laura Culma:** Eh, pues es que me refería a lo que hizo Mateo la otra vez de que agrupaba los microservicios literal por funcionalidad.

### **00:22:21** {#00:22:21}

**Laura Culma:** A eso me refiero o no sé qué opinan.

**daniel Mateo ballesteros molina:** Es es por dominio.

**Laura Culma:** Exacto.

**daniel Mateo ballesteros molina:** Pero vean que no, oigan, nosotros tenemos giri premium.

**Carlos Alberto Barriga Gamez:** Parce, hablando de eso, eh, a mí ya no me aparece su gira, no sé si pueden mandarme el link o algo, porque le acepté la la invitación ayer y ya no me aparece, ya no me logueo y no.

**Alejandro Nuñez:** Qué raro, parce. Ya,

**Carlos Alberto Barriga Gamez:** Y de hecho también otra cosa,

**Alejandro Nuñez:** ya reviso.

**Carlos Alberto Barriga Gamez:** no sé si deberíamos ir anotando cosas de lo que hemos hecho, como la asignación de tareas que hemos hecho y así

**daniel Mateo ballesteros molina:** Sí, yo entiendo, yo no he usado gira jamás, pero entiendo que debe haber una sección de documentación en la que uno suba la documentación como tal.

**Alejandro Nuñez:** Pues si quieres les comparto y les explico un poquitico.

**daniel Mateo ballesteros molina:** porfa. Sí, sí,

**Alejandro Nuñez:** Listo,

**daniel Mateo ballesteros molina:** mientras voy chismoseando una cosita de la máquina virtual.

**Alejandro Nuñez:** listo, listo,

### **00:23:24**

**Carlos Alberto Barriga Gamez:** algo parce,

**Alejandro Nuñez:** listo.

**Carlos Alberto Barriga Gamez:** yo no sé si tengamos permiso de de compartir.

**Alejandro Nuñez:** Eh, de compartir.

**Carlos Alberto Barriga Gamez:** o pantalla.

**Alejandro Nuñez:** ¿Cómo así? Ah, sí, sí, sí,

**Carlos Alberto Barriga Gamez:** Es que la vez pasada yo creo que yo puedo compartir y creo que no me iba a dejar.

**Alejandro Nuñez:** sí, sí, sí.

**Carlos Alberto Barriga Gamez:** No, no, no,

**Alejandro Nuñez:** No, sí,

**Carlos Alberto Barriga Gamez:** no estoy seguro.

**Alejandro Nuñez:** ahí sí me aparece.

**Carlos Alberto Barriga Gamez:** Pues de pronto mientras ir subiendo ese cronograma al al acta de constitución podría ser. Ay, de la institución. Y yo creo que también podríamos como ordenar exactamente eh, o sea, como mercho, dar el orden de lo que le vamos a mostrar mañana

**Alejandro Nuñez:** Sí, como la el orden de la reunión podría ser.

**Carlos Alberto Barriga Gamez:** y podría ser lo que les comenté, como hacer un bosquejo del del acta con un cliente que se va a firmar con los compromisos a los que se llega de pronto.

**Alejandro Nuñez:** Aló, aló, ¿me escuchan?

### **00:24:58** {#00:24:58}

**Alejandro Nuñez:** Ah, sí,

**Laura Culma:** Sí,

**Alejandro Nuñez:** ya.

**Laura Culma:** ahí se ahí se escucha.

**Alejandro Nuñez:** Dale, dale, dale, dale. Gracias. Eh, sí, es que como que se me fue el internet, pero bueno. Entonces, sí, lo que decía Mateo es muy cierto, digamos, eh, aquí este es como un espacio de trabajo y ahí está creado con SCROM. Entonces, pues ya por sí nos bota todo el tablero. Aquí en cronograma uno puede como cuadar las fechas y en base a las tareas que uno vaya colocando en el backlock, uno puede ir como colocando. Uy, espera que el internet está repelado. Ah, ya. Ahí se puede como colocar cosas, se pueden como colocar los sprint. Estaba el sprint. La verdad es muy completo. Aquí en sprint activo pues aparecen los sprint activos, pero pues hay que colocar en el backdock para que aparezca aquí. Aquí. Y les coloqué pues por hacer en curso listo y verificado porque pues yo me acuerdo que la primera vez que Carlos creó el grupo dijo que tenía que tener una columna de verificado.

### **00:25:54**

**Alejandro Nuñez:** Eh, aquí pues se colocan los sprint, aquí no hay aquí se añaden fechas, actividades de cada sprint y ya. Y aquí en calendario lo mismo. Es es muy parecido a cronograma. Aquí en lista la verdad no le he cacharreado qué es. Creo que son la lista. Ah, son las la lista de actividades. Y aquí en la parte de desarrollo está lo de Anclara GitHub, que era lo que también decía Carlospara reunión, digamos. Aquí ya lo tengo conectado al mío. Y en la parte de cloud también se podía como anclar a cloud. Eso la verdad no lo sabía, pero pues a mí me apareció. Entonces, digamos, aquí uno puede comoclar repositorios y todo eso. Ok.

**Laura Culma:** Está reché. O sea, que igual ese cronograma que nos pasó Mateohabrá que ponerlo ahí, ¿no?

**Carlos Alberto Barriga Gamez:** No sé si se respeto como internet Android, pero sí.

**Laura Culma:** Val.

**Alejandro Nuñez:** Listo, creo que volví. Ese internet está remalo, pero bueno, en la parte de documentos está lo que decía Mateo.

### **00:27:20**

**Alejandro Nuñez:** Efectivamente, uno aquí puede colocar todos los documentos y esto está creado como en tipo una página, o sea, algo así. Entonces, con algo que se como confluence y ahí uno puede como colocar los documentos y eso, digamos, acá le dan crear. Ah. dice como página página en vivo, documento en vivo y así, digamos, para colocar

**Laura Culma:** Se petó otra vez.

**Alejandro Nuñez:** Creo que está relento. Aló, aló, ¿me escuchan?

**Laura Culma:** Sí. M.

**Carlos Alberto Barriga Gamez:** Sí, parece.

**Alejandro Nuñez:** Ah, listo, listo. No, es que estaba relent, pero el caso es que aquí uno puede colocar todos los documentos, digamos, aquí uno le da acá

**Carlos Alberto Barriga Gamez:** Y pero digamos se pueden subir como los documentos o como las ya

**Alejandro Nuñez:** en como sí,

**Carlos Alberto Barriga Gamez:** tenemos.

**Alejandro Nuñez:** en PDF se puede construir, en PDF, en Word, solo que no me abre, debe ser por el internet, pero sí se puede subir los documentos.

**Carlos Alberto Barriga Gamez:** Yo ya era de pronto que si ya poner como porque en teoría creo que acabamos de hacer como un backlock, bueno, un sprint o algo ahí medio malcho.

### **00:29:09** {#00:29:09}

**Carlos Alberto Barriga Gamez:** Eh, si poner en el backlock como las tareas que ya hicimos, eh, pues algo de esa documentación, no sé.

**Alejandro Nuñez:** Ah, okay, okay. No sé, pues ahí sería como cuadrarlo entre todos y pues si todos decidimos sería colocarlo. No, pero pille que usted todavía está Carlos ahí todavía aparece.

**Carlos Alberto Barriga Gamez:** ¿Ves?

**Alejandro Nuñez:** Qué rara. Le voy a colocar otra vez como para añadir Listo.

**Carlos Alberto Barriga Gamez:** parece. Y si algo de pronto yo no sé si usted pueda compartir como un link del

**Alejandro Nuñez:** dela.

**Carlos Alberto Barriga Gamez:** del un link del Gira.

**Alejandro Nuñez:** Ah, cop enlace.

**Carlos Alberto Barriga Gamez:** A ver si compartir ya hasta tenerlo por si las moscas

**Alejandro Nuñez:** Sí, sí, sí. Se me dio una opción. Ya se lo mando todavía. Ya.

**Carlos Alberto Barriga Gamez:** porque no sé, o sea, solamente parecía cuando creé la cuenta como un tablero que hice yo ya.

**Alejandro Nuñez:** Qué raro. Ya, ya, ya se lo mandó todavía.

**Carlos Alberto Barriga Gamez:** Gracias, parece.

### **00:30:15**

**Carlos Alberto Barriga Gamez:** Yeah.

**Alejandro Nuñez:** Ah, listo. Creo que ya cargó. Entonces, creo que uno le va a insertar elementos y uno le va aquí como PDF y ya uno ahí como que le añade el PDF y queda ahí en en el ¿qué? En el en los documentos. Y lo que dice Mateo es verdad, ¿no?

**Carlos Alberto Barriga Gamez:** Se pecó. M.

**Alejandro Nuñez:** Listo, parce, ahí ya en el grupo coloqué el link del Gra cualquier

**Carlos Alberto Barriga Gamez:** Gracias,

**Alejandro Nuñez:** cosa.

**Carlos Alberto Barriga Gamez:** parce. No sé, al final se le petó como cuando iba a hablar, no sé, como que lo que decía Mateo era cierto y se petó,

**Alejandro Nuñez:** Ah,

**Carlos Alberto Barriga Gamez:** se cortó.

**Alejandro Nuñez:** de que se podía colocar,

**Carlos Alberto Barriga Gamez:** M.

**Alejandro Nuñez:** ah, no, de lo del Gira Premium, que, o sea, no sé por qué, pero me dieron como 10 días de Gira Premium cuando me registré. Entonces, por eso es que tenemos eso de Gira Premium. Igualmente, la verdad no sé qué tiene diferente con la versión normal.

### **00:32:07**

**Alejandro Nuñez:** M.

**Carlos Alberto Barriga Gamez:** Pues que por si Jira entendía, yo que era como prim, yo pensaba que no podíamos usar Jira, pero creo que es como está disponible gratis hasta cierta cantidad de personas.

**Alejandro Nuñez:** Mm. Okay. La verdad no sabía. Pues ojalá no haya problema por por qué porque seamos cuatro. Pues ojalá no no creería.

**Carlos Alberto Barriga Gamez:** No creo que es como un límite de parse por ahí unas 10 personas, algo así.

**Alejandro Nuñez:** Ah, no,

**Carlos Alberto Barriga Gamez:** Yo pensaba que eran cinco,

**Alejandro Nuñez:** no.

**Carlos Alberto Barriga Gamez:** algo así me han dicho como que eran cinco, pero no. Pues veo más medio revisión que hice yo en otro momento. Hacía que eran como por unos 10\.

**Alejandro Nuñez:** Ah, no, estamos en rev Ok.

**Carlos Alberto Barriga Gamez:** Sí, parce. A ver si quieren mientras a ver a ver en cuanto entregables habíamos dicho que vamos a la lista de preguntas que minuto creo que ya está la arquitectura, la acta de constitución. Si quieren vamos revisando un poquito de la fe Constitución.

### **00:33:17** {#00:33:17}

**Carlos Alberto Barriga Gamez:** fue un poco difícil desarrollarla por lo que pues si bueno, no todas las secciones eran sobre los requisitos o sobre como el cronograma, pero en las que sí pues hacía falta por lo que no habamos como definido algo ya claro,

**Alejandro Nuñez:** Eh, sí,

**Carlos Alberto Barriga Gamez:** como completo de todo.

**daniel Mateo ballesteros molina:** ¿Alguien ya creó un repositorio de algo en

**Carlos Alberto Barriga Gamez:** Entonces, pues si

**daniel Mateo ballesteros molina:** GitHub?

**Alejandro Nuñez:** eh, no, todavía no.

**Carlos Alberto Barriga Gamez:** entonces si quieren vamos de pronto revisando un poco eh como todo y si les parece eh como modificar e los objetivos por por rol. Eh, esto queda faltando, pero no sé si hacerlo. Es que digamos los aparecen el documento objetivos de los roles y dice que se ajuste según implique la metodología que propongan en su solución. Si se acuerdan, digamos, de este documento del acta de la Constitución de Constitución, eh tenían como cinco roles, líder del equipo,

**Alejandro Nuñez:** Eh,

**Carlos Alberto Barriga Gamez:** de procesos, todo eso y pues yo los hice sobre esos eh los objetivos.

### **00:34:38**

**Carlos Alberto Barriga Gamez:** Pero entonces de hecho pues ya le se los ha preguntado antes a ellos si también incluir, o sea, esos esos roles de como estáticos y también los que van a ser dinámicos de Screw. Ya tocaría revisarlo.

**Laura Culma:** Yo digo que sí, o sea, incluir eso que incluiste y luego como lo de Screw Master y Product Owner, bueno, las cosas los estos de SCROM. M.

**Carlos Alberto Barriga Gamez:** Vale. Sí. Entonces sería ir modificando que cada uno en su en su rol el de los estáticos de los que sorteamos la vez pasada como en una encuesta de WhatsApp. eh modificar, añadir objetivos, ver qué tal

**daniel Mateo ballesteros molina:** Disculpen, ¿me facilitarían sus correos de GitHub?

**Alejandro Nuñez:** Eh, listo. Sí, ya.

**Carlos Alberto Barriga Gamez:** por WhatsApp.

**Laura Culma:** Voy. Oi.

**daniel Mateo ballesteros molina:** Sí, gracias.

**Carlos Alberto Barriga Gamez:** Entonces, si algo peguémosle como un paneo rápido así al documento también de del acta de constitución y si ven cosas que se van a modificar algo mal y así eh Sí,

### **00:37:04**

**daniel Mateo ballesteros molina:** Igual quedan los compromisos,

**Carlos Alberto Barriga Gamez:** muy

**daniel Mateo ballesteros molina:** que cada quien revise el el frente de liderazgo que le tocó, No,

**Carlos Alberto Barriga Gamez:** sí. Pues más que nada es por lo que ya mañana pues tocaría mostrar o no sé. Sí, sí, porque ya mañana hab reuniones y

**daniel Mateo ballesteros molina:** sí, de acuerdo.

**Laura Culma:** Eh, ¿cuáles son los roles en Scrom?

**Carlos Alberto Barriga Gamez:** creo que son tres,

**Alejandro Nuñez:** el

**Carlos Alberto Barriga Gamez:** ¿no? O sea, creo que tenía más, ¿no? Pero por el momento pues eran el screwmaster, el proer y

**Alejandro Nuñez:** y el equipo de rayo. Ah.

**Carlos Alberto Barriga Gamez:** pero me refiero más era a los estáticos, los que sí me refiero a eso,

**Laura Culma:** No, sí, sí, sí,

**Carlos Alberto Barriga Gamez:** porque son los que ya está

**Laura Culma:** sí, pero igual era pregunta, pregunta, pero sí, ya ahorita yo igual reviso lo mío. M.

**Carlos Alberto Barriga Gamez:** E

**daniel Mateo ballesteros molina:** Bueno, me falta uno, pero luego lo agrego.

### **00:38:07**

**Carlos Alberto Barriga Gamez:** al respecto eh Mateo Par digamos a eso es si pues yo poco sí no no domino nada eso digamos de pronto de automatizar no sé despliegues o cosas

**daniel Mateo ballesteros molina:** Ah, es es superfácil.

**Carlos Alberto Barriga Gamez:** así y se

**daniel Mateo ballesteros molina:** Y y en serio creo que es el tipo de cosas que uno tiene que saber en esta vida. S superfácil.

**Carlos Alberto Barriga Gamez:** necesit para ser es rencesario y pues más perfecto para eso, o sea, no sea autoación de eso de pruebas, supongo. Eh, sí. M.

**daniel Mateo ballesteros molina:** Mhm. Listo, invitamos gente e entonces les voy a mostrar un poco Eh, como no, mentira, mentira, mentira, mentira. Sí, centramos la reunión. Eh, en el documento que nos envió el profe, que está como la lista de los elementos que tiene que tener el acta de Constitución. Validemos uno a uno si están de acuerdo o cómo quieres que hagamos esa validación.

**Carlos Alberto Barriga Gamez:** Eh, pues si quieres menciónos y y yo reviso con la tabla de contenido.

### **00:39:44**

**daniel Mateo ballesteros molina:** Ya, de acuerdo. Entonces,

**Laura Culma:** O por no comparten pantalla ya entre todos lo revisamos.

**Carlos Alberto Barriga Gamez:** Eh, buena idea y voy. Pantalla completa. Bien. Supongo que la verdad. Sí.

**Laura Culma:** Chip. Yeah.

**Carlos Alberto Barriga Gamez:** Y era esta acta de constitución. Bueno, esto falta descripción justificación de la metodología kill seleccionada. Si de pronto alguien puede ir anotando eso, porfa. Eh,

**Laura Culma:** Eso es lo que falta.

**Carlos Alberto Barriga Gamez:** sí, de la descripción y justificación hasta

**Laura Culma:** Yo voy a

**Carlos Alberto Barriga Gamez:** esto.

**daniel Mateo ballesteros molina:** Batalla coina.

**Carlos Alberto Barriga Gamez:** Especificación de taller cronograma. Pues en teoría toca hacerlo, pero sí está en la sección de eso. El WS objetivos sin metas

**Laura Culma:** Pásalo.

**daniel Mateo ballesteros molina:** M.

**Laura Culma:** Y si ahorita te echas tú el que tengo cosas que hacer.

**Carlos Alberto Barriga Gamez:** alcanzables y medibles.

### **00:41:18**

**Carlos Alberto Barriga Gamez:** Bueno, metas no están, o sea, no está hecho, mejor dicho. Sí podríamos incluir que también eso no no está hecho entre las cosas que no tenemos.

**daniel Mateo ballesteros molina:** alcanzables y metas. Oye, ¿dónde estás leyendo este documento? en la carpeta entregables

**Carlos Alberto Barriga Gamez:** Eh, sí, sí, parce, ya lo subí ahí. Cronograma. V el cronograma dice que toca incluir fases, reuniones, etcétera. Puede ser de pronto que eso de las reuniones, no sé si ya está incluido,

**Laura Culma:** Yeah.

**Carlos Alberto Barriga Gamez:** pero eh los roles asignados de reuniones por fase definidas con antelación de justificación con el cronograma diseñado.

**Laura Culma:** Creo que en el cronograma que nos mostró Mateo no está lo de reuniones, entonces sería como añadir en el cronograma reuniones.

**Carlos Alberto Barriga Gamez:** Eh, sí, sí, sí, sí. Y también añadir el cronograma en el en el acta de Constitución. El WS.

**Alejandro Nuñez:** Al fin que al fin que recib

**daniel Mateo ballesteros molina:** Yo yo estoy empezando a meterle mano a cosas.

### **00:42:47** {#00:42:47}

**daniel Mateo ballesteros molina:** Dice e reuniones, reunión diaria, duración 10 a 15 minutos, de lunes a viernes a las 7 de la noche. Nosotros quedamos lunes, miércoles y viernes a las 7, ¿cierto?

**Laura Culma:** Sí.

**daniel Mateo ballesteros molina:** Lo acabo de cambiar.

**Laura Culma:** Sí. Ahí te acuerdas.

**daniel Mateo ballesteros molina:** Lo dejo así.

**Laura Culma:** Sí.

**daniel Mateo ballesteros molina:** Ya, perdón. sigan.

**Carlos Alberto Barriga Gamez:** Fe parse, digamos, en esta tabla, no sé, esta tabla para qué era debajo de todos,

**daniel Mateo ballesteros molina:** Toma.

**Carlos Alberto Barriga Gamez:** eh, De todas esas tipos de reuniones está esa tabla. Yo no sé si esa tabla la idea es llenarla con las reuniones que hemos hecho o que vamos haciendo o definir en esa tabla las reuniones que vamos a hacer, o sea, como programarlas en teoría, algo así, porque si es programarlas no no hice eso. y como las que habíamos hecho porque dice que Salad seleccionada. Sí, siento que esa tabla de pronto uf, no sé. No sé cuál es el objetivo esa tabla, la verdad.

### **00:44:45**

**daniel Mateo ballesteros molina:** la de disponibilidad con el cliente. Sí.

**Carlos Alberto Barriga Gamez:** Eh, aquí estoy resaltando la parte abajito de, o sea, un poquito más abajo.

**Alejandro Nuñez:** M.

**Carlos Alberto Barriga Gamez:** Yeah. ¿Dónde está usted?

**daniel Mateo ballesteros molina:** Ya.

**Carlos Alberto Barriga Gamez:** Esa tabla venía en ese documento. Entonces, no sé si en esa tabla eh no creo que sea una tabla que sea para que vayamos llenando eh sino más bien como una tabla en donde definamos las reuniones que se van a hacer. Podría ser en general,

**daniel Mateo ballesteros molina:** el profesor.

**Carlos Alberto Barriga Gamez:** creo, como las fechas, porque fíce que tiene el tipo. Se me hace raro esa cuestión de los asistentes, pero bueno, en fin,

**daniel Mateo ballesteros molina:** Claro. Si si ve.

**Carlos Alberto Barriga Gamez:** cómo generar las reuniones porque lo que yo estaba haciendo

**Alejandro Nuñez:** Sí.

**Carlos Alberto Barriga Gamez:** era eh poner las reuniones que habíamos hecho hasta el momento,

**Alejandro Nuñez:** M.

**Carlos Alberto Barriga Gamez:** pero me quedaba esa duda.

### **00:45:45** {#00:45:45}

**Carlos Alberto Barriga Gamez:** Este documento tiene un montón de cosas también. Eso.

**daniel Mateo ballesteros molina:** Éamos

**Carlos Alberto Barriga Gamez:** Ah.

**daniel Mateo ballesteros molina:** con el daily asincrónico al final.

**Carlos Alberto Barriga Gamez:** No sé. Eh, pues yo lo pensaba por si alguna cosa, no sé que los demás, o sea, en esa o esperen,

**daniel Mateo ballesteros molina:** como que por ejemplo caiga un lunes festivo,

**Carlos Alberto Barriga Gamez:** les sigo compartiendo.

**daniel Mateo ballesteros molina:** dices.

**Carlos Alberto Barriga Gamez:** Más que nada de pronto que no tengamos disponibilidad como de la reunión es eso, o sea, que no se puede hacer la reunión sincrónica, pues sería sincrónico escribiendo en el chat de WhatsApp algo así como eh si qué pues qué hice ayer, qué voy a hacer hoy, qué bloqueos tengo, alguna cosa así.

**daniel Mateo ballesteros molina:** Ah, ya, ya, ya. en sesiones sincrónicas Google Meet o Teams para la ceremonia ceremonias de SCROM y reuniones con el cliente.

**Carlos Alberto Barriga Gamez:** Digamos, Teams podría ser. Es que no sé en definitiva cómo quede mañana, ese es el problema, porque pues sería más que nada para las reuniones con el cliente.

### **00:47:38** {#00:47:38}

**Carlos Alberto Barriga Gamez:** Sí. Eh, porque pues si se da cuenta no ha defendido nada él, o sea, no respondió nada. ¿En

**daniel Mateo ballesteros molina:** Hm.

**Laura Culma:** Una pregunta un poco fuera de lugar, ¿alguien sabe cómo actualizar la tabla de contenido? Que estoy agregando lo de definición, bueno, descripción y justificación de metodología ágil, pero no sé cómo no hay en el

**Alejandro Nuñez:** En latex o en dónde?

**Laura Culma:** doc de en

**Carlos Alberto Barriga Gamez:** dónde dónde tienes el título? O sea, ya creaste el título abajo.

**Laura Culma:** literal lo puse. Sí, literal lo puse de primeras.

**Carlos Alberto Barriga Gamez:** Okay. Y esto es que eso toca desde aquí. Esto es con formación equipos. Es que en Word local es más fácil porque uno dice como ah es encabezado, encabezado uno. Entonces, espérame. Encabezado uno. Toca poner por encabezados, o sea, ya comparto. Espero que eso sirva, eh, porque así es en, digamos, se coge este mismo como ese texto de descripción y justificación de la metodología ágil va a ser como igual a este.

### **00:49:06**

**Carlos Alberto Barriga Gamez:** Entonces uno ve qué tipo de texto es. Y acá dice que es encabezado uno. Entonces uno le pone encabezado uno aquí y creería que si uno ya actualiza esa lista ya aparece en Entonces

**Laura Culma:** Oh, sí. Okay, vale. Muchas gracias.

**Carlos Alberto Barriga Gamez:** pues ahí ahí para abajo toca revisar eh cómo cómo se denomina este

**Laura Culma:** Sí.

**Carlos Alberto Barriga Gamez:** otro. Digamos este otro es encabeza dos y toca modificar la fuente, o sea, déjame ya reviso si acá se puede modificar como asnas son las desventajas un poco de este dox. Eh, porque pues hay una forma de formatear esos encabezados, o sea, ya decir encabezado uno va a tener va a ser en negrilla, va a tener eh tamaño 12 eh y

**daniel Mateo ballesteros molina:** No, acá también se puede,

**Carlos Alberto Barriga Gamez:** así,

**daniel Mateo ballesteros molina:** pero yo creo que preocupémonos de la forma. del fondo y luego nos preocupamos de la forma. Sí,

**Carlos Alberto Barriga Gamez:** ¿vale?

### **00:50:00**

**daniel Mateo ballesteros molina:** preocupémonos del contenido y y luego yo creo que descargamos esto, botamos un GPetazo y que lo formate lindo en en látex y entregamos esto.

**Alejandro Nuñez:** Sí, estoy de acuerdo. Ah.

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** Sí, es más importante el contenido.

**Laura Culma:** Sí, sí, sí. Qué pena ahí.

**Carlos Alberto Barriga Gamez:** No, bien.

**daniel Mateo ballesteros molina:** Sí, igual era necesario la obra 48 horas siguientes al conflicto, Non. Se escala el docente.

**Carlos Alberto Barriga Gamez:** Es toca definirlo también. Pues no sé.

**daniel Mateo ballesteros molina:** El líder de equipo es el único interlocutor formal con el cliente para los cambios de alcance. O sea, que si el profesor solicita una adición, ustedes no están en la capacidad de de decir que sí. Tienen que agendar una reunión en la que yo asista. Es lo que está diciendo ese párrafo.

**Laura Culma:** ¿De cuál párrafo están hablando? Que no tengo ni idea de qué.

**daniel Mateo ballesteros molina:** 2 3 5 solución de conflictos con el cliente.

### **00:52:51** {#00:52:51}

**daniel Mateo ballesteros molina:** Está chévere. dice, eh, si estamos paila con el cliente, eh, la otra semana nos vemos, pero le traemos la documentación de las histerias de usuario, los casos de uso y las actas que usted nos firmó diciendo el por qué lo que usted dice no es cierto. Ah, todo cambio se registra en el backlock. Ah, y si tiene un impacto muy áspero, entonces le dejamos por escrito hm por qué se puede hacer y cuáles son las implicaciones que se hagan. Pero el último número dice, "El líder de equipo es el único interlocutor formal con el cliente para cambios en el alcance.

**Laura Culma:** Según lo que entiendes, lo que acabas de decir,

**daniel Mateo ballesteros molina:** Pero, o sea, nos movemos así ¿Por qué?

**Laura Culma:** no creo que sea congruente.

**Carlos Alberto Barriga Gamez:** No sé si Bueno, se podría quitar o también el tema es que en sí eso está adaptado como a los roles que hay en el documento, más No.

**Alejandro Nuñez:** M.

**Carlos Alberto Barriga Gamez:** los de SCR. Si me están escuchando.

### **00:54:00**

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** Ha.

**Carlos Alberto Barriga Gamez:** Eh, pero eh en este caso en Scrom podría ser como el proer porque pues él sí ha dicho algo así como que el único que iba a hablar con él era el Proer,

**daniel Mateo ballesteros molina:** Sí, ahí estamos de acuerdo,

**Carlos Alberto Barriga Gamez:** pero no sé o si simplemente quitarlo o algo así.

**daniel Mateo ballesteros molina:** ¿no? Sí, el producter.

**Carlos Alberto Barriga Gamez:** Y ya en ese caso, Eh,

**daniel Mateo ballesteros molina:** Si cada producter tiene la capacidad de definir los requisitos y requerimientos adicionales en su semana. Para mí tiene más sentido. ¿Todos de acuerdo?

**Laura Culma:** Sí.

**Alejandro Nuñez:** Sí.

**Laura Culma:** No ni idea.

**daniel Mateo ballesteros molina:** Eso de disponibilidad de de los de los participantes, ¿qué?

**Carlos Alberto Barriga Gamez:** Ah, eso que vaido también.

**Laura Culma:** los horarios que tiene,

**Carlos Alberto Barriga Gamez:** Si era,

**Laura Culma:** No.

**Carlos Alberto Barriga Gamez:** sí, efectivamente. Y la disponibilidad, pero pues nada,

**Alejandro Nuñez:** Yeah.

**daniel Mateo ballesteros molina:** Pero es pero es disponibilidad para el cliente,

### **00:55:20**

**Carlos Alberto Barriga Gamez:** eso lo llené.

**daniel Mateo ballesteros molina:** o sea, es es la hora que el cliente me puede llamar o o es la hora en la que

**Carlos Alberto Barriga Gamez:** Yo diría que es como la del trabajo, no sé.

**daniel Mateo ballesteros molina:** pero me da como vergüenza colocar de 12 de la noche a 12:55.

**Alejandro Nuñez:** H

**Carlos Alberto Barriga Gamez:** Oh.

**Laura Culma:** Ah, okay.

**daniel Mateo ballesteros molina:** Sí, pero esta disponibilidad será más para que el cliente nos llame cuando se le ocurra y a quién llamar o Y luego hay dos columnas. Esas columnas, ¿qué significan?

**Carlos Alberto Barriga Gamez:** La ¿Verdad?

**daniel Mateo ballesteros molina:** Ahora inicio y ahora final de un día.

**Carlos Alberto Barriga Gamez:** Eh, supongo. Si esa esa sección también toca marcarla, toca resaltarla como que falta la de la disponibilidad horaria porque pues también no sé si eso lo define cada uno. Ok.

**daniel Mateo ballesteros molina:** Sí, sí, porque lo otro que podría ¿Qué vamos a hacer? es como ponernos de acuerdo que, o sea,

### **00:57:00** {#00:57:00}

**Carlos Alberto Barriga Gamez:** Más que nada siento yo que podría ser como ponerse de acuerdo.

**daniel Mateo ballesteros molina:** si pero o sea, yo digo,

**Carlos Alberto Barriga Gamez:** ¿Qué es?

**daniel Mateo ballesteros molina:** si el cliente nos quiere llamar que el martes alguien se ocupe, o sea, el martes toca estar pendiente o el jueves o no sé

**Alejandro Nuñez:** Sí.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** Es que no sé si se retire como al momento en que nos pueda llamar, sino o o si como la disponibilidad horaria de trabajo, o sea, ¿cómo voy a trabajar yo, de qué hora, qué obra? Y así, no sé. Ok. También falta falta horarios. antes.

**daniel Mateo ballesteros molina:** Ha. M. Mm. Bueno,

**Carlos Alberto Barriga Gamez:** Vean nà.

**daniel Mateo ballesteros molina:** acá entre las cosas que entre las cosas que dice dice métrica, el 100% de los pull request cuentan con la revisión y aprobación del equipo técnico. Los entregables superan una revisión previa mediante la lista de chequeo y se corrige al menos el 75% de los hallazgos u observaciones detectadas antes de su entrega oficial al cliente.

### **01:00:51** {#01:00:51}

**daniel Mateo ballesteros molina:** Entonces, eso implica que los PRs van a tener que que qué tener la autorización del líder de desarrollo y del líder del líder líder. ¿Quién es el líder de desarrollo?

**Alejandro Nuñez:** Eh,

**daniel Mateo ballesteros molina:** Carlos,

**Alejandro Nuñez:** soy yo. No, no soy yo.

**daniel Mateo ballesteros molina:** Alejandro. Entonces, todo PR pues va a tener su autorización y mi autorización.

**Alejandro Nuñez:** Okay.

**daniel Mateo ballesteros molina:** ¿Lo votamos aquí o solo con la suya?

**Alejandro Nuñez:** Okay. No,

**daniel Mateo ballesteros molina:** Okay,

**Alejandro Nuñez:** con los dos me gustaría una revisión de los dos realmente.

**daniel Mateo ballesteros molina:** ya dale.

**Alejandro Nuñez:** Eh,

**daniel Mateo ballesteros molina:** Es que el resto de trabajo no

**Alejandro Nuñez:** sí, sí, yo, pero igual si es mejor como dos revisores. para una pregunta, ¿vamos a manejar algo con tema de ramas en Git o algo así o eso no? Es que una vez hice un proyecto y pues era como que cada uno iba desarrollando como una parte en una rama y después uno hacía el pull y todo eso, pero ¿cómo vamos a manejar esa como ese tema de las ramas?

### **01:01:41** {#01:01:41}

**daniel Mateo ballesteros molina:** sí, sí, sí. Tengamos tres ramas. Producción,

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** pruebas y desarrollo. Ah, como tenemos la BPS, e dejamos el despliegue automático a pruebas. Hm, se me olvidó el resto. Trabajamos en desarrollo y el paso a producción pues es el paso a producción del entregable al cliente.

**Carlos Alberto Barriga Gamez:** Y ahí como para no dañar, o sea, que alguien no dañe como en la principal todo o algo así. O va a ser así.

**Alejandro Nuñez:** Es con el pull request.

**daniel Mateo ballesteros molina:** Sí, lo que pasa es que ho toca confiar porque GitHub gratuito no permite bloquear

**Carlos Alberto Barriga Gamez:** Yeah.

**daniel Mateo ballesteros molina:** branches. Lo que se hace, o sea, en general lo que se hace es que pruebas y producción tú no puedes e pasarte a esas branches y hacer push. La única forma de que esas branches se actualicen es a partir de un PR. Entonces, y todos los PRs tienen autorización.

### **01:02:39** {#01:02:39}

**daniel Mateo ballesteros molina:** Aparte antes de desplegar se se ejecuta el pipeline DCI, que es continu integration. Ah, y esa es la forma en la que usualmente nos aseguramos de que el trabajo de uno no se tire al trabajo del otro, pero eso en realidad nadie lo asegura, eso siempre puede pasar. Luego. como una lógica de pruebas unitarias y demás, pero sí, eso esa es la forma.

**Alejandro Nuñez:** Okay.

**daniel Mateo ballesteros molina:** Si quieren, no sé si tengan tiempo. Ah, es que ya son las 9:30, se va para 2 horas esta reunión.

**Alejandro Nuñez:** Sí, todas las reuniones están yendo de 2 horas.

**daniel Mateo ballesteros molina:** Sí. Eh, sí, voy a terminar de leer y y si nos da algo de tiempito y miramos lo de la VPS y lo de GitHub. ¿Les parece?

**Laura Culma:** Eh, chicos, eh, ya puse medio fusilo de metodología ágil y eso. No sé si les parece bien.

**daniel Mateo ballesteros molina:** ¿Qué numeral?

**Laura Culma:** El primero literal

**daniel Mateo ballesteros molina:** Numeral. Ya.

### **01:03:49**

**Laura Culma:** literal fue le puse un problema a la realmente

**Carlos Alberto Barriga Gamez:** parce,

**Laura Culma:** El tema es Bien.

**Carlos Alberto Barriga Gamez:** no sé si de carle tiempo hoy a lo de la VPS o o como de pronto poner el ya eh ponerlo de cronograma y eso y dejar listo como el cronograma para mostrárselo también mañana.

**daniel Mateo ballesteros molina:** Yo no soy del cronograma. Tienes toda la razón.

**Carlos Alberto Barriga Gamez:** Sí, porque falta el cronograma de,

**Laura Culma:** No.

**Carlos Alberto Barriga Gamez:** o sea, eso no sé si ya sí se va a dejar lo de la arquitectura y o sea, al menos el cronograma en en el acta de constitución con WS. Ah, también faltan costos. cos y ah está eh

**daniel Mateo ballesteros molina:** Pero es que mi costos me parece demasiado difícil como de estimar sin saber.

**Carlos Alberto Barriga Gamez:** eso siempre esas cosas siempre son así al a lo maldita sea. Pero al menos el cronograma y y WS podría ser y como ya orden tener como ordenado lo que se va a mostrar mañana preguntas, no sé si esta parte como usted eso es virtual, ¿no?

### **01:05:23**

**Carlos Alberto Barriga Gamez:** Pero bueno, si de pronto usted entraba a la llamada y compartía por otro lado de nosotros o algo así o por si necesitaba alguna ayuda o algo, no sé.

**daniel Mateo ballesteros molina:** Sí, de acuerdo.

**Alejandro Nuñez:** O sea,

**daniel Mateo ballesteros molina:** Bien.

**Alejandro Nuñez:** mañana, ¿cómo va a hacer la metodología? O sea, hay clase y la llamada, o sea, la reunión es virtual.

**Carlos Alberto Barriga Gamez:** También no lo tengo claro. Creería que no tenemos que ir, ¿verdad? O no sé.

**Alejandro Nuñez:** Es que eso es raro, ¿no? Porque si vamos todos en el salón y una llamada virtual, no sé, no sé.

**Carlos Alberto Barriga Gamez:** pues él dijo que lo de esa reunión era virtual, o sea,

**Laura Culma:** Sí,

**Carlos Alberto Barriga Gamez:** Eh,

**Laura Culma:** creo que por si no hay clase y se lo Yes. la reunión virtual mañana.

**Alejandro Nuñez:** Okay,

**Carlos Alberto Barriga Gamez:** si es que sería una culada ir,

**Alejandro Nuñez:** okay, gracias.

**Carlos Alberto Barriga Gamez:** ¿no? Sí,

**Alejandro Nuñez:** Sí,

### **01:06:01**

**Carlos Alberto Barriga Gamez:** creo que creo yo también tenía la misma duda,

**Alejandro Nuñez:** la verdad un poquito. Sí, sí,

**Carlos Alberto Barriga Gamez:** así como Ah,

**Alejandro Nuñez:** sí, sí, parce.

**Carlos Alberto Barriga Gamez:** bueno, y con respecto a lo otro, no sé con qué podríamos hacer eso. Usted tiene uno. Eh,

**daniel Mateo ballesteros molina:** ¿Qué tiene? ¿Cuál es el problema?

**Carlos Alberto Barriga Gamez:** eh, pues si de pronto quería como compartir la reunión a nosotros porque como nosotros no podemos estar en la reunión con mi hermán eh,

**daniel Mateo ballesteros molina:** Ya,

**Carlos Alberto Barriga Gamez:** por si necesita ayuda o algo

**daniel Mateo ballesteros molina:** pero yo les marco por WhatsApp,

**Carlos Alberto Barriga Gamez:** y también como para que no se vea mientras comparte, aunque la ventaja es que usted puede compartir solamente ciertas cositas,

**daniel Mateo ballesteros molina:** pero o sea, yo les marco por WhatsApp, o sea, yo apago, o sea, quito el volumen del celular y ustedes escuchan. Si me necesitan, me escriben, pero eso y la la reunión la tengo en el PC.

### **01:06:53** {#01:06:53}

**Carlos Alberto Barriga Gamez:** Okay,

**Laura Culma:** Sí.

**Carlos Alberto Barriga Gamez:** pues más que nada de pronto por si necesitaba que investigáramos algo, alguna cosa,

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** pero si es incómodirse una re solamente así uno teniendo en cuenta que pero bueno H

**Laura Culma:** No sé si más bien te que fácil, Mateo, mostrarnos lo de la lo que nos querías mostrar mañana.

**daniel Mateo ballesteros molina:** Lo de la BPS.

**Laura Culma:** Sí,

**daniel Mateo ballesteros molina:** el cronograma.

**Laura Culma:** lo del PS, no, lo del cronog tiene que quedar hoy.

**Alejandro Nuñez:** Sí, es verdad.

**daniel Mateo ballesteros molina:** ¿Quieren ver el la VP?

**Carlos Alberto Barriga Gamez:** Pues ch parce, pero sí ves.

**daniel Mateo ballesteros molina:** Sí, en términos de prioridades siento que es más importante el resto.

**Laura Culma:** Sí,

**daniel Mateo ballesteros molina:** Tam.

**Laura Culma:** sí. Terminaré eso hoy para mañana y si algo mañana nos conectamos. Eh, no sé si puedan y revisamos eso.

**daniel Mateo ballesteros molina:** Ok.

**Laura Culma:** No sé si puedan antes de la clase. Lo que pasa es que yo tengo clase las 4 y pues me toca salir de la casa como a las 3\.

### **01:08:28**

**Carlos Alberto Barriga Gamez:** Yo tengo clase a las 10, o sea, pero antes reunirnos antes de

**Laura Culma:** Pues lo digo más para revisarlo de la VPS o no sé si puedan por la noche,

**daniel Mateo ballesteros molina:** Encima

**Alejandro Nuñez:** Eh,

**Laura Culma:** así que más cada noche dos horas.

**Alejandro Nuñez:** sí, siempre es un poquito desgastante, ¿no?

**Laura Culma:** Sí,

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** son 2 horas. Si es que no no se nos ha ido menos.

**Laura Culma:** es que Dios mío,

**Carlos Alberto Barriga Gamez:** es que sí es ha sido difícil.

**Alejandro Nuñez:** Ha,

**Laura Culma:** yo siempre pienso,

**Carlos Alberto Barriga Gamez:** Yeah.

**Laura Culma:** ¿cómo no? Sí. Chicos, organicémonos. Una hora sale todo. Vamos que se puede. Y siempre termina haciendo. Oh, qué bonito ese gato.

**Carlos Alberto Barriga Gamez:** Es que es difícil. Es difícil.

**Laura Culma:** Ay, qué bonito. ¿Cómo se llama?

**Alejandro Nuñez:** Es una niña, mira, se llama Morita.

**Laura Culma:** Ay, qué bonito. De la nada la llamada.

### **01:09:27** {#01:09:27}

**Laura Culma:** Bueno,

**Alejandro Nuñez:** Es que una pausa activa, ¿no? Pues entonces faltaría lo el cronograma.

**daniel Mateo ballesteros molina:** Sí. Entonces, permítanme, voy subiendo el cronograma al gira y y genero el el MD para

**Alejandro Nuñez:** Epa, epa, gracias.

**Laura Culma:** Eso.

**daniel Mateo ballesteros molina:** subirlo al documento,

**Laura Culma:** Eh,

**Carlos Alberto Barriga Gamez:** Espérate.

**daniel Mateo ballesteros molina:** aunque yo

**Laura Culma:** no sé si podrías enviarme el texto y si algo en un promito se le pone que en el mismo cronograma este en contemplar las reuniones o no sé si puedas pedirle eso a Cloud ya que lo tienes ahí. Ok.

**daniel Mateo ballesteros molina:** sí se puede. Pues yo eso ya lo subí.

**Carlos Alberto Barriga Gamez:** Tak.

**daniel Mateo ballesteros molina:** Eso está dentro de la carpeta de requerimientos de Google Drive. Hay dos archivos importantes.

**Laura Culma:** Ok.

**daniel Mateo ballesteros molina:** El Ah, no, en la carpeta de planeación de Sí, de planeación está incremento de resumen, que es un resumen. M y el cronograma, que es como toda la definición del cronograma formal por semana, por tareas, por historias de usuario, pero creo que el que voy a subir va a ser la tabla que está en incremento resumen.

### **01:10:38** {#01:10:38}

**Laura Culma:** pregunta es que estoy revisando lo de metas, entonces pongo una meta como crear un prototipo para que se pueda llegar a escalar y demás, ¿sí? en vez de literalmente ponerlo de soportar un volumen hasta 5,000 usuarios y eso lo pongo así para en el en lo de metas.

**Carlos Alberto Barriga Gamez:** Pues no sé si si orientarlo de pronto un poco hacia hacia lo que se consiga en cada sprint. Podría ser está pensando como en porque bueno, lo que sí es que deben ser objetivos y las las metas deben ser alcanzables, inmedibles.

**Laura Culma:** Mhm.

**Carlos Alberto Barriga Gamez:** Pues sí, como tú dices, sí, dale.

**Laura Culma:** Dale, pues, ya hago eso

**Carlos Alberto Barriga Gamez:** Esto tratando de orientarlo como al al ¿qué? Al cronograma podría ser.

**daniel Mateo ballesteros molina:** En las limitaciones sí tenemos que solo vamos a utilizar alpaca y Estados Unidos, ¿cierto?

**Carlos Alberto Barriga Gamez:** Sí, es momento,

**daniel Mateo ballesteros molina:** hasta el final.

**Carlos Alberto Barriga Gamez:** parce, o sea, mi Yeah. Me causa un poco de duda eso, digamos,

### **01:12:00** {#01:12:00}

**daniel Mateo ballesteros molina:** Pero,

**Carlos Alberto Barriga Gamez:** la un poco de como que cómo

**daniel Mateo ballesteros molina:** pero digo escrito, escrito está escrito está

**Carlos Alberto Barriga Gamez:** ah es que no sé, no tenemos limitaciones. Objetivo, restricciones y sus posiciones. Eh, ay, qué asco esto. Ya reviso. Creo que no.

**daniel Mateo ballesteros molina:** página 15 44 cu.

**Carlos Alberto Barriga Gamez:** U, qué petada.

**daniel Mateo ballesteros molina:** Ah, no, eso lo tenemos sobre la mesa, Pero

**Laura Culma:** Y es importante que esté documentado para tener soporte en caso de cualquier cosa.

**Carlos Alberto Barriga Gamez:** Ah.

**daniel Mateo ballesteros molina:** no sé si St.

**Carlos Alberto Barriga Gamez:** ese que está revisando ahí, parce usuarios. Eso yo no sé si lo decía en algún documento o que, pero es de las otras cosas que sí si supongo que tocaba hablar y definirlas con él porque dice bueno en el documento dice se espera que el sistema pueda soportar hasta 5000 usuarios teniendo como objetivo la atención de 15 usuarios concurrentes sin sin degradar los tiempos de respuesta por encima de los 2 segundos.

### **01:14:17** {#01:14:17}

**Carlos Alberto Barriga Gamez:** Eso decía el documento, pero hasta siento como que ese pedacito puede ser como como las las eh los objetivos a futuro, más no como lo que Bueno, en fin, eso nombrarlo creo que No.

**Laura Culma:** Pues ya ahí en la en las metas del proyecto puse lo del prototipado y que en un futuro se pueda Sí, que el objetivo es que en un futuro se pueda lograr lo de 5000 usuarios, pero que ahora mismo no.

**daniel Mateo ballesteros molina:** Ya, de acuerdo. Yo lo reacté así.

**Laura Culma:** Ya.

**daniel Mateo ballesteros molina:** El aplicativo estará proyectado para escalar horizontalmente en los procesos de nube para llegar a 5000 usuarios esperados. Sin embargo, el prototipo de entrega limitado a una BPS tendrá capacidad tendrá capacidad de usuarios limitada.

**Laura Culma:** Pam. Acá yo lo puse en lo de las estas,

**Carlos Alberto Barriga Gamez:** Bien.

**Laura Culma:** eh, que una de las metas es estructurar el sistema modularmente, de modo que la infraestructura permita escalar horizontalmente en el futuro hasta soportar un volumen objetivo hasta de 5000 usuarios registrados y 15 usuarios concurrentes sin necesidad de reescribir el núcleo del código fuente.

### **01:15:55** {#01:15:55}

**daniel Mateo ballesteros molina:** Cool. Ahí foi.

**Laura Culma:** ¡Epa\! ¿Qué más falta? Eh, que espera eh, ya tengo lo de las igual échenle una revisada eso de las metas, por favor. Y a lo que les dije el primero, ya está las metas, está lo de, bueno, la justificación. ¿Qué más falta?

**Carlos Alberto Barriga Gamez:** M.

**Laura Culma:** Ah, lo de los objetivos de los roles, eh,

**Carlos Alberto Barriga Gamez:** Sí,

**Laura Culma:** al fin vamos a poner como uno de los roles de los de SCROM,

**Carlos Alberto Barriga Gamez:** SC.

**Laura Culma:** así,

**Carlos Alberto Barriga Gamez:** Sí,

**Laura Culma:** ¿verdad?

**Carlos Alberto Barriga Gamez:** me parece como buena práctica. Sí, por lo que

**Laura Culma:** Eh, ¿cómo lo separamos? O sea, ¿cómo separamos los roles? Tipo, habría que poner como

**Carlos Alberto Barriga Gamez:** si quieres esperarlo e eh velos generando y yo trato de como formatear esto como para dividirlos en dos conjuntos.

**Laura Culma:** ya le pido a esto que lo haga.

**Carlos Alberto Barriga Gamez:** Eh, todo que supongo que tocaría estas cositas.

### **01:17:14** {#01:17:14}

**Laura Culma:** Y chicos,

**daniel Mateo ballesteros molina:** Le voy a pedir el favor a un amigo aquí.

**Laura Culma:** es que es que los leres tienen objetivos y métricas O bueno, al menos así está el de ah es que

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** el digamos el líder de proceso, o sea, tiene como el texto como tal, pero los demás tienen como objetivo número uno, métrica, objetivo número dos métrica, a ver si pueden el de calidad y el de planeación para que quede como igual todo.

**daniel Mateo ballesteros molina:** quitarle objetivo número. M.

**Laura Culma:** No, literal ponerle más bien objetivo número. M. que qué igual.

**daniel Mateo ballesteros molina:** Ya, pero me me entonces me molesta la N.

**Laura Culma:** Vaya.

**daniel Mateo ballesteros molina:** Objetivo uno, objetivo dos.

**Laura Culma:** Okay. Vale.

**Carlos Alberto Barriga Gamez:** Sí, sí, es que yo dejé eso. Bueno, así venía el formato de de helio. Sí,

**Laura Culma:** Dele.

**Carlos Alberto Barriga Gamez:** sí.

**Laura Culma:** Sí. ¿Dónde está mi novia? No, mi amor, estoy ocupada. Luisa de hecho tiene mi moña, no me la ha dada.

### **01:18:42** {#01:18:42}

**Laura Culma:** Sí, ya te la dado ¿Dónde me la diste? Ya te la di. Mentiroso. En serio, no me la has dado. ¿Dónde está? No. Déjame en mi cuarto, porfa. No, que te lo dejo. Ay, qué casación. Me encantar. Oh. Carlos te envió eso por WhatsApp o por dónde?

**Carlos Alberto Barriga Gamez:** Eh, si quieres ponlo en el pedazo de eh en el documento. Ya dejé en los objetivos de los roles,

**Laura Culma:** Ah, no.

**Carlos Alberto Barriga Gamez:** una sección que llama roles screw y estoy tratando de modificar por

**Laura Culma:** Okay.

**Carlos Alberto Barriga Gamez:** debajo e lo lo siguiente. Esto es un encabezado dos,

**Laura Culma:** Pongo.

**Carlos Alberto Barriga Gamez:** esto es un encabezado tres. Esto es encabeza tres también. Tres. Esto encabezado. Cuatro.

**Laura Culma:** H hm. Bueno, igual después esto se le va a pasar que a chat para que lo haga en la text.

### **01:23:22**

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** Sí, me parece queda más bonito. Bueno, ¿qué más falta? Ya está esto.

**daniel Mateo ballesteros molina:** p\*\*\*.

**Laura Culma:** Una pregunta así, un poco salía. Si ustedes fueran mujeres, ¿se pintarían las uñas? O sea, siempre tendrían sus uñas pintadas.

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** Okay.

**daniel Mateo ballesteros molina:** Y las de los pies también.

**Laura Culma:** Y las de los pies también, aún así no vayas a playa o así, o sea, siempre los tendrías. Okay. Y te harías diseños de muñecos o te los pintarías tú misma de un color.

**daniel Mateo ballesteros molina:** Depende. Es que uno no se puede dedicar tanto tiempo como siempre. A veces va a tocar como cosas más ligeras.

**Laura Culma:** Okay. Pero, ¿crees que, o sea, digamos trabajando ahí? O sea, sacarías de tu dinero para mandártelas a pintar si tuvieras el tiempo.

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** Okay. Y ustedes, Carlos y Alejandro.

**Alejandro Nuñez:** Pues yo creo que sí, pues no tendría nada mal hacerse como diseños chéveres.

### **01:24:56**

**Laura Culma:** Okay.

**Alejandro Nuñez:** Sí, sí, sí. la de los pies y no creo porque eso es muy desgastante.

**Laura Culma:** ¿Y tú, Carlos?

**Carlos Alberto Barriga Gamez:** Eh, sí, yo creo que también.

**Laura Culma:** Okay. ¿Y ustedes como hombres ven importante que digamos su novia tenga las uñas pintadas siempre o les da igual?

**Alejandro Nuñez:** No, a mí en lo personal me da igual, pero pues cuando la tiene, o sea, como que se hace un un un manicure bonito o algo así, pues uno va tan chorill ya,

**Laura Culma:** Okay,

**Alejandro Nuñez:** pero no es como primordial, la verdad.

**Laura Culma:** okay, okay.

**Carlos Alberto Barriga Gamez:** lo mismo. No.

**Laura Culma:** Y los demás.

**Alejandro Nuñez:** O sea, pues desde que estén arregladas, o sea, no es que sean ahí todas negras.

**Laura Culma:** Okay. y los demás.

**Carlos Alberto Barriga Gamez:** Sí, igual opin lo mismo. Eh, a ver,

**Laura Culma:** Ok.

**Carlos Alberto Barriga Gamez:** tratando de modificar a estos índices

**daniel Mateo ballesteros molina:** A mí me da igual.

**Carlos Alberto Barriga Gamez:** 3.2.2.1

**Laura Culma:** Ok.

### **01:26:06** {#01:26:06}

**Carlos Alberto Barriga Gamez:** Ay,

**Laura Culma:** ¿Qué más falta del documento para terminar e irnos?

**daniel Mateo ballesteros molina:** todo el cronograma. ¿Podrían por fa validarme en el gira si estamos de acuerdo con esas historias de usuario y con la eh y con el cronograma en la pestaña de calendario en el backlock? También

**Laura Culma:** Voy. Bien.

**daniel Mateo ballesteros molina:** mi abuelito me decí h M.

**Laura Culma:** tablero. Pero

**daniel Mateo ballesteros molina:** ¿Qué numeral es el cronograma? No hay.

**Carlos Alberto Barriga Gamez:** Todo eso está en la parte numeral 4 que incluye lo de costos, cronograma y WS. Si,

**Laura Culma:** ¿Dónde es que aparece el cronograma en Gira?

**Carlos Alberto Barriga Gamez:** se retire

**Laura Culma:** Que vi que Alejandro lo buscó en una pestaña, pero no la veo en mi

**daniel Mateo ballesteros molina:** A la izquierda está desarrollo aplicativo, que creo que es como un coala.

**Laura Culma:** desarrollo aplicativo. Voy a compartir pantalla.

**daniel Mateo ballesteros molina:** Ja.

**Laura Culma:** E no sé si estoy.

### **01:28:09**

**daniel Mateo ballesteros molina:** Hop.

**Laura Culma:** Ah, no, es que estoy donde no estoy. Uy, qué estúpida. No, ya, pero no me aparece nada en el calendario. Okay. Dijiste que revisáramos.

**daniel Mateo ballesteros molina:** Sí, debería ser, o sea, pero yo estoy en la pestaña de desarrollo aplicativo, no en la pestaña de Scrombard.

**Laura Culma:** desarrollo aplicativo

**daniel Mateo ballesteros molina:** Sí que es un coala. A ver, dale en más espacios a la izquierda. Ojo de recientes.

**Laura Culma:** abajo de ¿dónde?

**daniel Mateo ballesteros molina:** Eh, ahí donde dice a Ward a la izquierda más espacios. Ay, hijo de p\*\*\*. No, ya vi,

**Laura Culma:** No te entiendo.

**daniel Mateo ballesteros molina:** ya vi, ya vi, ya vi, ya vi, ya vi, ya vi. Lo subí donde no era. A Marica. A Mariano. Ay, Mariano. Ay,

**Laura Culma:** H

**daniel Mateo ballesteros molina:** ay, Mariano, permítanme, ya lo vuelvo a subir.

### **01:29:23** {#01:29:23}

**daniel Mateo ballesteros molina:** Pido perdón. Yeah.

**Carlos Alberto Barriga Gamez:** Eh, parece final. Bueno, creo que ya medio arreglé lo de los índices, pues creo que era Sí, era igual importante para que de pronto ya al al hacerlo en látex quedara bien claro todo. E lo de la tabla esa de las reuniones de ese documento del acta de constitución, ¿qué ponemos al fin en esa tabla? como las reuniones que tenemos planificadas o las reuniones que vamos haciendo y también

**daniel Mateo ballesteros molina:** mandem. Es que no sé porque luego está como las reuniones del cliente, ¿no? Que no tienen fecha específica.

**Carlos Alberto Barriga Gamez:** y eso es lo que esto porque nos lo que la duda que me causaba. Si quieren esperen y les comparto para que todos se contextualicen y y pues definamos porque es que yo estaba llenando, vean ya yo creo que en mi pantalla y acá hay una sección que se llama reuniones y decimos como básicamente las reuniones que vamos a hacer con la metodología que es el daily, el backlock con el cliente, el refinamiento del badlock, eh la retrospectiva y debajo había una tabla que es esta.

### **01:31:38**

**Carlos Alberto Barriga Gamez:** Entonces, pues yo lo que estaba haciendo era llenarla con las reuniones que íbamos haciendo nosotros, pero como por la naturaleza de ese documento, siento que es más como para eh poner las reuniones que tenemos planificadas en todo el proyecto y ya. Entonces, no sé.

**Laura Culma:** Sí.

**Carlos Alberto Barriga Gamez:** ¿Qué dicen ustedes el resto, muchachos?

**Laura Culma:** Eh, no sé, es que siento que sería igual un poco redundante porque eso lo vamos a poner en el cronograma. No sé qué tan necesario sea esa tabla. M.

**Carlos Alberto Barriga Gamez:** estaba ahí en el en el formato que subió Elio M.

**daniel Mateo ballesteros molina:** Yo por ahí estaba leyendo que tenemos dos reuniones importantes, ¿no? Tenemos una el lunes de 6 a 8, que es la de como alistar todas las pruebas unitarias, validar que con el cliente todo esté Yeah. Y el miércoles de 6 a 8 también e el arranque de sprint que que es como que dijo el cliente, "¿Hasta dónde nos fue bien? ¿Hasta dónde nos fue mal? ¿Qué pasó?

### **01:33:11** {#01:33:11}

**daniel Mateo ballesteros molina:** ¿No pasó? Ta ta ta ta y ta. Mm.

**Carlos Alberto Barriga Gamez:** Qué feo que le arranqué la sprint sea como el miércoles, ¿no? Que no sea el lunes o no sé.

**daniel Mateo ballesteros molina:** La la finalización del sprint es que se supone que justo antes de entregarle al cliente uno debería validar que todo esté, o sea, todo lo que se le va a presentar sí esté. Y para eso es esa reunión.

**Carlos Alberto Barriga Gamez:** Porque, o sea, a ver, la reunión, o sea, bueno, no, pero la del backlock, el backlock sería el martes.

**daniel Mateo ballesteros molina:** Esa es

**Carlos Alberto Barriga Gamez:** La del backlog es el martes que hace se hace después de la reunión con el cliente y después hay una reunión según esto el

**daniel Mateo ballesteros molina:** a ver.

**Carlos Alberto Barriga Gamez:** miércoles que es como retiramiento del backlog, pero no sé si esa sea, no sé si esa reunión del refinamiento del backlock porque o sea piense que digamos la reunión del backlock después de la reunión con el cliente, o sea, el mismo día, o sea, el martes, el martes tenemos tanto la reunión con el cliente como supuestamente la reunión del backlog y ese refinamiento sería el miércoles como para mejorar, o sea, como esa es de refinamiento.

### **01:34:48**

**Carlos Alberto Barriga Gamez:** Y bueno, en teoría la metodología SCR está y nuestro cierre sprint va a ser el sábado o el domingo, no sé,

**daniel Mateo ballesteros molina:** El lunes en la Sí,

**Carlos Alberto Barriga Gamez:** el lunes.

**daniel Mateo ballesteros molina:** ¿no?

**Carlos Alberto Barriga Gamez:** Entonces, pongo eso aquí abajo cierre. Bueno, revisión introspectiva y retrospectiva del sprint. Acá dice que es sábado de 7 a 8 pm, entonces la pongo el lunes.

**daniel Mateo ballesteros molina:** Es que no sé, porque según yo el cierre, el que marca el cierre es la reunión con el cliente.

**Carlos Alberto Barriga Gamez:** Aquí la c\*\*\*\*\* es que nosotros no tenemos como una reunión. Espere, tenemos la reunión del cierre del anterior, pero también está esa retrospectiva que la hace el equipo para verificar But determinar qué se hizo bien, qué no y qué se puede mejorar.

**daniel Mateo ballesteros molina:** Sí. Es que según el que según yo el que nos dice eso es el cliente.

**Carlos Alberto Barriga Gamez:** No sé para qué día la dejamos. Entonces, esa de la retrospectiva estaba para el sábado de 7 pm, 8 pm.

### **01:36:22** {#01:36:22}

**daniel Mateo ballesteros molina:** Es que sería dejar todas las reuniones para el martes y eso sería muy chistoso.

**Carlos Alberto Barriga Gamez:** Sí, es cierto. Pues podría ser como tipo, pues el sábado no está tan malo, sería de pronto el viernes porque si le presentamos el martes, no es que todo es reloco. No sé dónde ubicar esa porque el martes tenemos reunión con él y definimos el backlock. Ahí continuamos y nos volvemos a reunir el siguiente martes con él.

**Laura Culma:** Una pregunta, al fin el WS lo vamos a cambiar por épicas en el acta.

**Carlos Alberto Barriga Gamez:** Sí, supongo deamos el inicio, no creo que Ah. Ah. Yeah.

**Laura Culma:** Eh, chicos, ya puse Sé. Bueno, ya hice revisé lo mío. No sé eh si falta algo más ya. Eh, bueno, está sí lo de metas, eso, lo de disponibilidad y ¿qué más? Bueno, faltaría lo de WS que son las épicas.

**Carlos Alberto Barriga Gamez:** La verdad no sé qué poner en eso de la disponibilidad horaria por persona.

### **01:47:03** {#01:47:03}

**Carlos Alberto Barriga Gamez:** Ah.

**Laura Culma:** Yo puse literal como un horario en que estoy disponible como para atender al usu al cliente y serían, o sea, yo lo pronté como tal vez 2 horas diarias en caso de pues puse 10 horas.

**Carlos Alberto Barriga Gamez:** Si es que la verdad no sé si eso se refiere a eso o como el tiempo de desarrollo que yo voy a a dedicar.

**Laura Culma:** Okay.

**Carlos Alberto Barriga Gamez:** La verdad no sé.

**Laura Culma:** Si no,

**Carlos Alberto Barriga Gamez:** M.

**Laura Culma:** eso está como muy inconcluso. Espera le pregunto esa. Ça. dice en atención al cliente. Ah, no. Esa tabla representa laá disponibilidad el horario de trabajo colaborativo, desarrollo técnico y disponibilidad general del equipo para sincronizarse, programar, realizar reuniones o de los entregables. Entonces, tu disponibilidad como tal, ya lo corrijo igual el mío.

**Carlos Alberto Barriga Gamez:** O sea, incluyendo desarrollo y eso.

**Laura Culma:** Sí, Pip.

**Carlos Alberto Barriga Gamez:** Okay. Vale, vale.

**Laura Culma:** sábado y no sé 2 3 \* 8 3 18 más

### **01:50:46**

**Alejandro Nuñez:** Eh, Epa Mateo acaba de enviar el el primer y segundo sprint.

**Carlos Alberto Barriga Gamez:** Eh, para decir algo si puede poner en esta tabla en el documento eh su disponibilidad horaria área de la de Constitución

**Alejandro Nuñez:** Ah, listo, listo, listo,

**Carlos Alberto Barriga Gamez:** y Mateo también. Sí,

**Alejandro Nuñez:** listo. Parece una pregunta aparte de eso que más falta porque pues la verdad es que ya está como tarde.

**Carlos Alberto Barriga Gamez:** no sé por qué. es el WS en el se revisar respecto a lo que enviamos en el WhatsApp también.

**daniel Mateo ballesteros molina:** Ok.

**Alejandro Nuñez:** Ok.

**Carlos Alberto Barriga Gamez:** Creo que pasa también lo de lo de la tabla esa que les dije, de los horarios que horarios, ¿no? Sí, de las reuniones que no sabía que cómo llenar esa tablada.

**Alejandro Nuñez:** Ok.

**Carlos Alberto Barriga Gamez:** y pues en definitiva ya teniendo eso último, eh pegarle una revisada el documento y supongo que ya después de tener todo ese documento completo, pues e pasarlo a látex para mostraros como queda el mañana.

### **01:53:37** {#01:53:37}

**Alejandro Nuñez:** Okay,

**Carlos Alberto Barriga Gamez:** Yeah.

**Alejandro Nuñez:** listo. Entonces, o sea, la reunión quedaría como pendiente, que quedaría pendiente lo de pasar el revisar el documento cada uno, revisar la parte las funciones de cada uno, echarle una una revisión Yeah. a todo en general.

**Laura Culma:** Y Mateo, no sé si puedas ponerlo de las épicas ahí, porfa, que creo que eso te lo mandó Cloud.

**daniel Mateo ballesteros molina:** Corriendo, corriendo.

**Laura Culma:** Tranqui, no cuando te dé chance.

**daniel Mateo ballesteros molina:** Uy, voy a ver cuánto vale un dominio.

**Alejandro Nuñez:** deben estar caros.

**daniel Mateo ballesteros molina:** Sí, yo no sé por qué jugar recara.

**Carlos Alberto Barriga Gamez:** Eh, lo de la arquitectura la vamos a, o sea, pues sí, yo creo que se la puede mostrar ahí desde el eh desde lo que tiene en el en el visual, ¿no? Se si era visual. No, sí que

**Alejandro Nuñez:** Sí, sí.

**daniel Mateo ballesteros molina:** Sí, era visual. Igual ahí tengo el PDF del compilado de los contratos y la arquitectura y los diagramas.

### **01:55:50**

**Alejandro Nuñez:** Listo. Entonces, una pregunta, ¿ya nos podemos desconectar y dejamos como tareas? Si cada uno tiene por hacer, o sea, si a mí me colocan una tarea, pues me me avisan y la hago mañana en la mañana.

**daniel Mateo ballesteros molina:** Vale.

**Laura Culma:** Pues igual creo que ya no faltaría nada más pues, o sea, el cronograma, lo de las épicas creo que igual lo tiene Mateo. Ah, bueno, pues qué haría lo de lo Ay, lo de los precios, pero eso sí.

**Alejandro Nuñez:** Ah, esas sí son estimaciones que toca esperar.

**Laura Culma:** Y ya creo que no falta nada o no sé si me corregirá alguno. sería luego pasar todo a a la

**daniel Mateo ballesteros molina:** ¿Quién

**Alejandro Nuñez:** al látex.

**Carlos Alberto Barriga Gamez:** Sí, eso creo. Si no, yo creo que ya podemos finalizar la reunión.

**Alejandro Nuñez:** Listo.

**Carlos Alberto Barriga Gamez:** Sí, no sé.

**Alejandro Nuñez:** Entonces,

**Carlos Alberto Barriga Gamez:** Ya,

**Alejandro Nuñez:** si algo mañana estamos hablando en el grupo a ver que cómo va la reunión.

**Laura Culma:** igual que mañana en la mañana también ando pendiente.

### **01:56:51**

**Laura Culma:** Tengo.

**Alejandro Nuñez:** Listo. Yo también yo tengo disponibilidad. M.

**Carlos Alberto Barriga Gamez:** yo sé.

**daniel Mateo ballesteros molina:** queda de de pasar?

**Carlos Alberto Barriga Gamez:** Yeah.

**daniel Mateo ballesteros molina:** Yeah. Látex.

**Alejandro Nuñez:** Si quieren yo,

**daniel Mateo ballesteros molina:** Voy ya.

**Alejandro Nuñez:** si quieren yo, yo les ayudo.

**Laura Culma:** Vale, si algo yo te apoyo ahí con eso,

**Alejandro Nuñez:** Epa, epa.

**Laura Culma:** me lo pasas y yo le he hecho una revisada eso que a veces los promitos se saltan, no se comen cosas. Me lo envía.

**Carlos Alberto Barriga Gamez:** Ahí toca eh pues si algo ya de pronto Mateo ya confirme cuándo incluir lo del WS. Bueno, las épicas las que falta y creo que ya

**Alejandro Nuñez:** Listo, parce. Entonces, si algo con con Laura lo pasamos a LX y así quedamos.

**Carlos Alberto Barriga Gamez:** ahora igual ahí parece

**Laura Culma:** Epa.

**Carlos Alberto Barriga Gamez:** que estamos hablando

**Alejandro Nuñez:** Listo,

**Laura Culma:** Entonces,

**Alejandro Nuñez:** ahí nos estamos hablando.

**Laura Culma:** Alejandro y yo eso y si algo,

### **01:57:34** {#01:57:34}

**Alejandro Nuñez:** Ah.

**Laura Culma:** ¿cómo cuadramos lo de los precios? Las estimaciones se lo pedimos también a ella o algo. Mientras tanto, lo del costo o cómo que eso es lo que falta.

**Carlos Alberto Barriga Gamez:** No sé.

**Alejandro Nuñez:** Sí, pues la verdad no sé, es que yo la verdad en lo personal sí me gustaría, o sea, pues yo creo que es mejor no dejar eso, o sea, como en vez de ponerse pues uno a inventar costos y Sí, hasta no tener como una realidad.

**daniel Mateo ballesteros molina:** Uy, vean que el dominio me sale en cuatro lucas y me viene con un correo.

**Alejandro Nuñez:** ¡Epa\! ¡Epa\! ¿Y cuál es el dominio? Acciones EPA.

**daniel Mateo ballesteros molina:** Acciones puntoon online.

**Alejandro Nuñez:** Epa. Est, está melo. No, pues de una no.

**daniel Mateo ballesteros molina:** Y eso suenaador.

**Alejandro Nuñez:** Cada uno pone cada uno pone a 1000\.

**Laura Culma:** Bueno, entonces quedamos así,

**Alejandro Nuñez:** Sí, sí, sí. Que descansen. Hasta mañana.

**Laura Culma:** ¿vale? Chao, chicos.

**Alejandro Nuñez:** Ciao.

**Laura Culma:** Yeah.

**Alejandro Nuñez:** Ciao chao.

**daniel Mateo ballesteros molina:** Bueno, háganle pues. Buenas noche.

### **La transcripción finalizó después de 01:59:05**

*Esta transcripción editable se generó por computadora y puede contener errores. Los usuarios también pueden cambiar el texto después de que se cree.*