# **📝 Las notas**  

 nov 5, 2026

## **Reunión del 4 nov 2026 a las 19:02 GMT-05:00**

Registros de la reunión [Transcripción](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit?usp=drive_web&tab=t.luavji3cdk2x) 

  
  

### **Resumen**

Revisión de sprint con ajustes técnicos y planificación de entregables para el cliente.  
  
**Evaluación del sprint actual**  
Análisis de tareas en Jira y validación de microservicios y autenticación. Traslado de la tarea de notificaciones al siguiente ciclo.  
  
**Demostración y ajustes**  
Exhibición de la plataforma con datos de mercado y corrección de fechas en el cronograma. Integración de puntos de entrega en el acta de reunión.  
  
**Planificación con cliente**  
Estructuración de preguntas para la reunión y definición de entregables. Solicitud de elementos visuales institucionales.

  
  

### **Decisiones**

## **Requiere más debate**

  - **Propuesta de códigos por correo y Telegram** Se propuso implementar el envío de códigos mediante correo electrónico y Telegram, quedando sujeto a la aprobación del cliente.

  

## **Acordada**

  - **Aplazamiento de la tarea de notificaciones** Se acordó mover la tarea de notificaciones del microservicio al siguiente sprint hasta obtener la autorización correspondiente.
  - **Migración de documentación hacia el repositorio** Se acordó migrar y subir toda la documentación existente en Google Drive directamente al repositorio de documentación.
  - **Directriz para la gestión de tareas incompletas** Se estableció la norma de avisar anticipadamente sobre tareas incompletas o sobrecarga para buscar apoyo o reprogramarlas para el siguiente sprint.
  - **Unificación del acta de entrega en reunión** Se acordó presentar los detalles del acta de entrega dentro del acta de reunión en lugar de un documento separado.

  
  

### **Próximos pasos**

  - \[Alejandro Nuñez\] Conectar claves API: Conectar las claves API en el entorno fiscal para finalizar el punto de conexión.
  - \[daniel Mateo ballesteros molina\] Subir documentos repositorio: Subir todos los archivos almacenados en Google Drive al repositorio de documentación.
  - \[Alejandro Nuñez\] Conectar frontend dashboard: Realizar la conexión del frontend con las funcionalidades del tablero de acciones.
  - \[Alejandro Nuñez\] Notificar estado conexión: Enviar una confirmación al grupo sobre el estado de la conexión si no se logra realizar antes de las 9:00 de la mañana.
  - \[Laura Culma\] Ajustar logo: Modificar la visualización del logotipo para que se vea más grande o completo en la interfaz.
  - \[Alejandro Nuñez, Carlos Alberto Barriga Gamez\] Unir microservicios: Unir las partes de detalle de accion y el inicio para completar el flujo de la aplicacion.
  - \[Carlos Alberto Barriga Gamez\] Crear cuestionario: Crear un documento en el Drive con las preguntas para la tercera reunion con el cliente.
  - \[Carlos Alberto Barriga Gamez\] Subir actas: Subir las actas de reunion anteriores al Drive para consultar los compromisos adquiridos.
  - \[Laura Culma\] Implementar favicon: Investigar e implementar el favicon en la pestaña del navegador para el proyecto.
  - \[Alejandro Nuñez\] Presentar avances: Presentar el programa, el dashboard, el perfil de usuario y las funcionalidades dinamicas durante la reunion con el cliente.

  
  

### **Detalles**

**Revisión de tareas del sprint en Jira**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez evalúan las tareas en Jira correspondientes al microservicio 1, abarcando el sistema de logueo, roles, la configuración de Outbox para RabbitMQ y los puntos de registro. Alejandro Nuñez expone la implementación de los endpoints de datos de mercado en Go, mencionando que falta la integración con la interfaz de usuario ([00:03:16](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.o5pegssj7xtd)).

-----

**Autenticación, control de accesos y análisis con SonarCloud**: daniel Mateo ballesteros molina detalla que el proceso de inicio de sesión y obtención de tokens en S307 está operativo, incorporando un bloqueo tras tres errores de acceso (S301) y la restricción sobre la ruta de la API (S212) ([00:04:17](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.2aetcsevjz5b)). Conversan sobre las limitaciones de la versión gratuita de SonarCloud para examinar detalles específicos de errores de seguridad y la autenticación mediante GitHub ([00:05:43](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.eliqp3134ff3)). Laura Culma se une para confirmar que las generalidades de stakeholders, motivadores y escenarios se encuentran completas ([00:14:27](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.rmp6shnqniir)).

-----

**Configuración de eventos, infraestructura y base de datos**: Laura Culma y Carlos Alberto Barriga Gamez debaten sobre la dificultad de probar componentes conectados a la interfaz sin datos reales de Alpaca, acordando apoyarse en colecciones de Postman ([00:15:54](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.8ft58k7lqkul)). daniel Mateo ballesteros molina presenta el modelado de la base de datos para usuarios, roles, estados e intereses (S304), mientras Alejandro Nuñez confirma la creación automática de cuentas en Alpaca a la espera de configurar las claves de API ([00:18:31](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.8izbj4gzbxki)).

-----

**Evaluación de tareas aplazadas y validaciones**: Se analiza la tarea de notificaciones S0108, decidiendo trasladarla al siguiente ciclo debido a que requiere una revisión previa con Elio ([00:19:57](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.btlzznh6jsqn)). Acuerdan archivar o reasignar los elementos no completados para mantener la precisión en el seguimiento ([00:21:16](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.5nwyuxtgy8cw)).

-----

**Organización del repositorio de documentación y manejo de carga de trabajo**: Carlos Alberto Barriga Gamez propone migrar los documentos de Google Drive al repositorio del proyecto para que sirvan de contexto a herramientas de inteligencia artificial y facilitar su lectura ([00:23:23](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.szrqee54l8v0)). daniel Mateo ballesteros molina asume el compromiso de subir dichos archivos ([00:24:46](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.hc4uqugbs7nv)). Laura Culma plantea preocupaciones sobre la carga laboral, estableciendo con daniel Mateo ballesteros molina que la responsabilidad exige reportar retrasos con anticipación para gestionar apoyo o posponer tareas ([00:27:19](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.thv24la47yit)).

-----

**Verificación de entregables del sprint según el cronograma**: Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina revisan la planeación de la semana 3 del acta de constitución, centrada en el registro automático de cuentas en Alpaca con multifactor, usuarios internos, roles y un tablero de mercados con cotizaciones reales mediante JSON Web Token y RabbitMQ ([00:31:34](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.veji8tr5utf6)). Alejandro Nuñez se compromete a efectuar la conexión con la interfaz durante la noche ([00:32:50](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.uaf86hfwpvr1)).

-----

**Ajustes en las fechas del cronograma de sprints en Jira**: Carlos Alberto Barriga Gamez identifica inconsistencias en los plazos configurados en Jira, los cuales no concuerdan con la duración estimada hasta el mes de noviembre. daniel Mateo ballesteros molina acuerda gestionar las modificaciones necesarias en las proyecciones de finalización ([00:34:47](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.yzsm3cjotyt2)).

-----

**Demostración de la plataforma y visualización de datos de mercado**: daniel Mateo ballesteros molina comparte pantalla para exhibir el inicio de sesión con credenciales específicas y la obtención de datos reales desde la API de Alpaca con un desfase aproximado de 5 minutos ([00:38:16](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.nrs9b17bog1s)) ([00:41:27](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.u6rynpuyefc3)). Analizan la visualización del detalle de acciones, historiales con valores promedio, mínimos y máximos, así como la sincronización entre los desarrollos de Alejandro Nuñez y Carlos Alberto Barriga Gamez ([00:44:28](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.y0syy1kmwcrh)) ([00:48:43](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.ekyp9hw92z67)).

-----

**Revisión de horarios de reuniones con el cliente**: Carlos Alberto Barriga Gamez advierte que las franjas horarias asignadas para los encuentros con el cliente coinciden con horarios de clases, cuestionando si se trata de un error o una asignación intencional. Laura Culma y Alejandro Nuñez evalúan el impacto y la viabilidad de asistencia ante estas restricciones ([00:50:00](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.wn9hfjk1qulz)).

-----

**Formulación de preguntas sobre reglas de negocio para el cliente**: daniel Mateo ballesteros molina expone una serie de interrogantes destinadas al cliente acerca de la lógica operativa, incluyendo los factores que activan el estado en revisión por variaciones de precios o umbrales, el manejo de órdenes de mercado ejecutadas por encima del valor previsualizado, la vigencia de una orden límite no ejecutada fijada en una semana, los montos para depósitos y retiros con dinero simulado, y la operación exclusiva con la bolsa de Nueva York y NASDAQ en dólares ([00:51:32](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.m17lgg60yf2j)).

-----

**Escenarios de compra y venta de acciones**: Carlos Alberto Barriga Gamez expone que encontró en la documentación dos escenarios relacionados con la transacción de acciones: uno sin comisionista y otro con comisionista, especificando que ambos casos incluyen una comisión parametrizable. Les participantes revisan estos escenarios directamente a partir del documento analizado ([00:58:42](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.p581eqhixtkj)).

-----

**Gestión del acta de entrega y actas de reunión**: daniel Mateo ballesteros molina plantea la necesidad de presentar un acta de entrega formal a la parte cliente, mientras que Carlos Alberto Barriga Gamez señala que este documento no figura como un entregable obligatorio en la descripción del proyecto redactada por Alejandro Nuñez, sino que se requiere un acta de reunión por cada sprint ([01:00:27](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.hmdhmrjjdi52)). Tras discutir el riesgo de generar inconvenientes con la persona cliente, les integrantes acuerdan integrar los puntos del acta de entrega dentro del acta de reunión que se remitirá posteriormente ([01:01:44](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.d9pgqbe6gn6n)).

-----

**Progreso del tablero de control y configuración de perfiles**: Carlos Alberto Barriga Gamez, daniel Mateo ballesteros molina y Alejandro Nuñez evalúan los avances actuales del tablero de control, el cual incluye inicio de sesión, registro y cotizaciones de acciones reales ([01:03:01](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.fq469c428nzo)). daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez detallan la funcionalidad del perfil de usuario, donde se gestionan los mercados accesibles (como NASDAQ) y sectores de interés (finanzas, tecnología, energía, salud, comunicaciones, inmobiliario, entre otros), los cuales se actualizan de manera dinámica en la página de inicio al guardar las modificaciones ([01:04:22](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.2hptmgo214ll)).

-----

**Despliegue en repositorio y solución de problemas de caché**: Carlos Alberto Barriga Gamez y Laura Culma manifiestan inquietud porque las actualizaciones realizadas mediante solicitudes de extracción (\*pull requests\*) hacia la rama principal (\*main\*) no se reflejaban de inmediato en la interfaz. daniel Mateo ballesteros molina explica que el proceso en la pestaña de acciones (\*actions\*) debe completarse y mostrarse en verde, y que se debe limpiar la caché del navegador utilizando los atajos de teclado \`Ctrl+R\` o \`Ctrl+F5\` para visualizar los cambios correctamente ([01:08:43](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.vymj1co2opih)).

-----

**Desarrollo de vistas HTML para inversionistas**: Laura Culma aclara que el material dinámico presentado previamente corresponde a vistas de desarrollo y no a maquetas estáticas (\*mockups\*), y anuncia que está adelantando nuevas carpetas con vistas HTML específicas para la sección de inversionistas y el estado de sus inversiones. Alejandro Nuñez y Carlos Alberto Barriga Gamez discuten la exhibición de estos elementos dinámicos solicitados por la parte cliente, decidiendo validar directamente con dicha parte si el resultado se ajusta a sus expectativas ([01:11:07](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.kd99jzu87hvj)) ([01:13:22](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.x4qoy3jg8dwi)).

-----

**Registro de actas anteriores y asignación de microservicios**: Carlos Alberto Barriga Gamez propone almacenar las actas de reunión con clientes en una unidad de Google Drive para mantener trazabilidad de los compromisos adquiridos. Durante la revisión de tareas, daniel Mateo ballesteros molina pregunta sobre la asignación del microservicio 06, el cual Alejandro Nuñez confirma haber tomado, acordando que no existen impedimentos para que se realicen modificaciones sobre este ([01:14:31](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.o3yy15dhim4g)).

-----

**Preparación de preguntas y agenda para la reunión con el cliente**: Alejandro Nuñez, Carlos Alberto Barriga Gamez, daniel Mateo ballesteros molina y Laura Culma estructuran la agenda y revisan un listado de 22 preguntas propuestas por daniel Mateo ballesteros molina para la tercera reunión con el cliente. El equipo selecciona interrogantes clave sobre el mantenimiento, el manejo de cuatro decimales, conceptos \*premium\* y alternativas de códigos de verificación mediante correo electrónico y Telegram, descartando el uso de WhatsApp debido a restricciones operativas de la plataforma ([01:17:31](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.p1axmijp89w7)) ([01:21:12](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.7yqf2yjir3nj)).

-----

**Planificación de entregables del sprint y ajustes de interfaz**: Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina discuten la complejidad de los entregables dobles programados para el 2 de noviembre, los cuales comprenden la previsualización de comisiones, ejecución parcial, portafolio y saldo ([01:25:16](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.535q7nzede2r)). Para concluir, Alejandro Nuñez y daniel Mateo ballesteros molina solicitan a Laura Culma colocar el logotipo institucional en formato PNG con fondo transparente y configurar el icono de pestaña (\*favicon\*) en la aplicación ([01:26:38](https://docs.google.com/document/d/1gQs79WWQKw5Jz3IIkQfZJUE2mBnEsjv7seCX1Fi4Vy4/edit#heading=h.4rus68japc86)).

  
  

*Revisa las notas de Gemini para asegurarte de que sean precisas.* [*Obtén sugerencias y descubre cómo Gemini toma notas*](https://support.google.com/meet/answer/14754931)

*Cómo es la calidad de* ***estas notas específicas?*** [*Responde una breve encuesta*](https://google.qualtrics.com/jfe/form/SV_5bXzKQfylMIhSXc?confid=SuAq0UWSjzGU0-GtuCroDxIYOBEQAjIGCIoCIAAYAQg&detailLevel=standard&hasImages=False&entryPoint=footerMain&isGoogler=False&lang=es-US) *para darnos tu opinión; por ejemplo, cuán útiles te resultaron las notas.****  
***

# **📖 Transcripción***  
*

 nov 5, 2026

## **Reunión del 4 nov 2026 a las 19:02 GMT-05:00 - Transcripción**

### **00:00:00**

  

**Alejandro Nuñez:** está tomando.

**daniel Mateo ballesteros molina:** Esto ya está.

**Carlos Alberto Barriga Gamez:** que ser uno de los micros, ¿eh?

**Alejandro Nuñez:** Listo, pues empecemos. Entonces, lo primero sería como mirarles el sprint y que falta por completar y como ya puedes completarlo y ya sería mirar la retrospectiva y ya pues estuvo bien eso de crear.

**daniel Mateo ballesteros molina:** Pero entonces si quieres comparte pantalla y evaluemos tarea por tarea

**Alejandro Nuñez:** Okay.

**daniel Mateo ballesteros molina:** como para hacer la otra retrospectiva si cumplimos con todo efectivamente. Ok.

**Alejandro Nuñez:** Eh, Carlos, de casualidad, ¿puede compartir pantalla porfa, parce

**Carlos Alberto Barriga Gamez:** que comparta pantalla que ela

**Alejandro Nuñez:** del Gira y revisamos como las tareas? Sí, como la retrospectiva de por favor. Sí,

**Carlos Alberto Barriga Gamez:** bre.

**Alejandro Nuñez:** gracias, parce.

**Carlos Alberto Barriga Gamez:** Entonces yo creo que dejémoslo así de pronto, ¿eh? Y la otra sería esta.

**daniel Mateo ballesteros molina:** Pero así no más, más bien e miremos solo el girira y no verifiquemos con código,

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** sino que el responsable eh diga si se hizo, si no se hizo, si se y que comente un poco.

  
  

### **00:01:34**

  

**daniel Mateo ballesteros molina:** Hm. Si quieres vamos a Sprens Activos y nos vamos por Sprendo o como quieras.

**Carlos Alberto Barriga Gamez:** Esto.

**daniel Mateo ballesteros molina:** Entonces S305, identidad del microservicio del microservicio 1. En general, yo creé el sistema de logueo y eso pues encaja para inversionista, administrador y demás. Eh, y luego el sistema de roles del administrador también está por ahí. Eso responde al micro al S305 y 09.

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** Hm. También configuré lo del Outbox, que lo que hace es que lo publica en el Rabit MQ. Uy, qué pena. Mm. Y eso pues permite que quede encolado y asegura que la transacción se haga. Ah, y ya no hay pierde. Creé el point de registro y par cositas por ahí. clases de usuario registrado de eh unos daticos por ahí del broker y ya. Y eso es del 0305, del 03 del 021. ¿Qué me da?

  
  

### **00:03:16**

  

**daniel Mateo ballesteros molina:** No, es que yo estaba también leyendo. Permítem busco. O si quieres dar tú la batuta de qué microservicio miramos.

**Carlos Alberto Barriga Gamez:** Eh, yo creo que que en orden.

**daniel Mateo ballesteros molina:** o cualquier tarefa.

**Carlos Alberto Barriga Gamez:** Ah, bueno, ese ese 309 ya creo que ya también lo mencionó, ¿no? Junto con el 05. Eh, en teoría es ese 210 que era el SAT versión 0.1. La verdad no lo revisé, pero eso era de Laura. Eh,

**daniel Mateo ballesteros molina:** Ah, ya. archivo.

**Carlos Alberto Barriga Gamez:** creo que ella sí hizo por ahí algo de eso, exactamente. No sé qué, pero por ahí está en el en el Prisma.

**daniel Mateo ballesteros molina:** Ya, ahorita le consultamos entonces.

**Carlos Alberto Barriga Gamez:** Datos de mercado S311.

**daniel Mateo ballesteros molina:** Ah.

**Alejandro Nuñez:** Eh, pues ese yo lo hice, ese lo hice, eso tocaba en go y pues ya tiene los end points funcionando. Eh, sin embargo, pues faltaría lo que la parte pues de anclaridad del frontend y ya.

  
  

### **00:04:17**

  

**Carlos Alberto Barriga Gamez:** Eh, S307, identidad microservicio 1, iniciar sesión.

**daniel Mateo ballesteros molina:** ya se puede loguear y obtiene el token. Hm. También le metí una cosa de que si te permite tres accesos e como tres errores eh se totea y no te deja pasar más. Eso es lo del eh S301. Mm. Y también el bloqueo a a barra API. ah del212, que es lo de contratos y eventos, que era como la actualización de los documentos de contrato que están en cada repositorio y la actualización de las observaciones de cada tarea, ¿no? Pero ahí dice el modelo relación versión uno en tercera forma normal. Eso no lo hice. Ah, bueno, tengo una entidad relación por ahí de algunos microservicios en el Google Drive, pero pues no lo publiqué y creo que llega como hasta el 9, ¿no? No tiene los 14, era bastante. Y ya de la S215, Alpaca, Broker, Apis, Engrio, Tulio Strive y Sonar Cloud e Sonar para los PR, pues está funcionando.

  
  

### **00:05:43**

  

**daniel Mateo ballesteros molina:** Yo no sé si estará funcionando únicamente para mis PRs o para todos los PRs.

**Alejandro Nuñez:** Eh, no para todos Parce.

**Carlos Alberto Barriga Gamez:** para todos la c\*\*\*\*\* que de pronto que, o sea, no sé, no es como que muestre el error completo, creo yo. O sea, no sé, me parece que no muestra el error completo porque para mostrarlo así completo, eh, uno le da un botón y lo redirige, pero como que le pide pago. Entonces, no sé, o sea, como que sí muestra algo cortico, pero a veces son como cosas de de seguridad, como de dejar codeo, algo así me sucedió a mí y pues ese error como que en teoría se corrigió, pero a veces sí eso, no sé premium o bueno, la versión gratuita cómo se vea de pronto con mejor con el código exacto de pronto error o algo.

**daniel Mateo ballesteros molina:** Sí, porque a mí igual sí me las muestra, o sea, me dice como el archivo y el valor o no, no sé si estamos hablando como de lo mismo.

**Carlos Alberto Barriga Gamez:** de las que aparecen en el repo, creo.

  
  

### **00:06:47**

  

**Carlos Alberto Barriga Gamez:** O sea, cuando uno hace un pull request y le hace la verificación,

**daniel Mateo ballesteros molina:** Sí, o sea, me toca igual de entrar,

**Carlos Alberto Barriga Gamez:** que primero básicamente es una

**daniel Mateo ballesteros molina:** No.

**Carlos Alberto Barriga Gamez:** verificación de espera a ver si primero es una verificación como de eh de CICD y después creo que hace eso.

**daniel Mateo ballesteros molina:** Sí. Y ahí me muestra como los errores concretos, cuál es el archivo y cómo solucionarlo. No sé si todos podemos ver eso.

**Carlos Alberto Barriga Gamez:** Es que no me acuerdo yo en cuál modifiqué porque no es que apareciera mucho, siento yo. O sea, como para ver algo más completo. Entonces dice, ¿cuál era? 05. Pero yo de pronto quiero revisar es Se pueden ver por requests anteriores, o sea, como

**daniel Mateo ballesteros molina:** Sí, en resueltos creo.

**Carlos Alberto Barriga Gamez:** vos dónde aparece los vueltas.

**daniel Mateo ballesteros molina:** V compartiendo en closet. Si quieres en la barra quítale state open.

**Carlos Alberto Barriga Gamez:** La barra open.

  
  

### **00:08:17**

  

**daniel Mateo ballesteros molina:** En si en la barra de búsqueda como queda un campo para escribir arribita. Eso.

**Carlos Alberto Barriga Gamez:** Okay, eso sí.

**daniel Mateo ballesteros molina:** Hm. Y esos son los que dan vida.

**Carlos Alberto Barriga Gamez:** Esto es que quiero revisar. Bueno, aparecía como a ver si acá aparece exactamente eso.

**daniel Mateo ballesteros molina:** No, pero o sea, yo puedo revisar desde Sonar Cloud. Uy, yo no sé cuánto tiempo dejé a Laura en la sala.

**Alejandro Nuñez:** Sí, acabo de decir que si lo aceptan.

**Carlos Alberto Barriga Gamez:** Pero yo creo que hace poco,

**daniel Mateo ballesteros molina:** Voy a fingir de mención.

**Carlos Alberto Barriga Gamez:** ¿no?

**Alejandro Nuñez:** No.

**Carlos Alberto Barriga Gamez:** Es que no aparecía mucho. Quiero revisar exactamente porque yo viía era acá, o sea, chequeo.

**Laura Culma:** Hola, chicos.

**Carlos Alberto Barriga Gamez:** Vale, vale. Eh, vea, par, esto es lo que aparece, digamos. Esto era lo que me parecía a mí. No sé si se le parece algo más, o sea, porque digamos de la línea, pero es exactamente eso lo que aparece y le aparece más información

  
  

### **00:09:34**

  

**daniel Mateo ballesteros molina:** No, en general me sale eso y uno ya entra a Sonar Cloud y a Sonar Cube y puede ver. Yo no sé si yo los puedo invitar aquí.

**Carlos Alberto Barriga Gamez:** porque es que digamos sonar cube a mí como que yo le digo que quiero revisar como más profundamente lo que pasó y y me dice como que es si analysis details son cube cloud. Ya aquí le doy aquí y vea esto eso es lo que me parecía. El proyecto requerido no existe o no tengo autenticación con zon cube cloud y creo que yo me logue aquí con con git acceso. No sé si aquí, o sea, sea como loguearme con GID, supongo, ¿cierto? Sí, no,

**daniel Mateo ballesteros molina:** M.

**Carlos Alberto Barriga Gamez:** en sonar cube, el mismo kit en el que yo estoy haciendo el comit, porque ve eso es lo que me aparece definitiva cuando yo me meto al sonar cloud para revisar bien el el

**daniel Mateo ballesteros molina:** ¿Cómo es tu correo,

  
  

### **00:10:49**

  

**Carlos Alberto Barriga Gamez:** error que no tengo acceso.

**daniel Mateo ballesteros molina:** Carlos?

**Carlos Alberto Barriga Gamez:** Eh, sea barriga 27, si quiere felice lo escriba. Ah, bueno, mandó los cordas. Es que ya no, como estaba compartiendo pantalla, no había visto que usted pedido esto.

**daniel Mateo ballesteros molina:** Listo. Dale F5

**Carlos Alberto Barriga Gamez:** Creo que

**daniel Mateo ballesteros molina:** a Sonar Cloud.

**Carlos Alberto Barriga Gamez:** Ahora aparece esto.

**daniel Mateo ballesteros molina:** Sí. intenta reacceder con el hipervínculo. A ver que, o sea, vuelve a Ghub y accede por el hipervínculo.

**Carlos Alberto Barriga Gamez:** Eso porque no lo abrí en otra ventana sin Ah, bueno, aquí como que no porque esa también le no vea todavía parece lo mismo y eso que estoy logue Mi organización felatico. Tout

**daniel Mateo ballesteros molina:** issues dice que hay un error persistente de MS01, creo. No,

**Carlos Alberto Barriga Gamez:** Eh, ¿a qué se refiere que de qué me está hablando?

**daniel Mateo ballesteros molina:** sí, no estaba chismoseando

  
  

### **00:13:04**

  

**Carlos Alberto Barriga Gamez:** Porque como tal, o sea, ese en teoría ya lo corregí ese ese error que me aparecía, pero si digamos que no puedo ver los detalles, si no no me deja ver los detalles, básicamente.

**daniel Mateo ballesteros molina:** Sí, no, pero en general es eso, o sea, te sale el texto y la ubicación del archivo que tiene el error.

**Carlos Alberto Barriga Gamez:** Eso es lo que me apareció.

**daniel Mateo ballesteros molina:** Ya miró. Sí, en general es eso. O sea, a mí me sale exactamente lo mismo, pero en otra interfaz.

**Carlos Alberto Barriga Gamez:** Y esto por ahí vi que había, o sea, también descargué una una extensión en el ID de zona Cube, pero bueno, no supe si de pronto ya aparecía o el error. Pues entonces en ese sentido si es eso y si con eso se pueden hacer los arreglos que al menos es que a veces como que la guía decía que no era tan claro el error, de pronto como que podía hacer algo muy general y no comprendía bien, o sea, si de pronto había otra cosa además de eso, igual lo resolucionaba, pero en fin, ya.

  
  

### **00:14:27**

  

**Carlos Alberto Barriga Gamez:** Pero si digamos creo que ya aparezco como en su organización, pero no sé si cuando vuelvan a existir un error aparezca como el error o algo. Allados, ¿por qué no aparece nada? Allados. Bueno, pues entonces sigamos. Yo creo con lo de la revisión de esto, ¿no?

**Alejandro Nuñez:** Eh, sí,

**Carlos Alberto Barriga Gamez:** Y vamos

**Alejandro Nuñez:** pues aprovechemos aprovechemos de que llegó la hora para preguntarle la del chat, la que no vemos eso.

**Carlos Alberto Barriga Gamez:** eh la verdad estamos haciendo como una verificación, o sea, preguntando las tareas que hicieron, qué hicieron, si la hicieron y así basado en el gira.

**Laura Culma:** Okay, pues de eso eh lo único que falta que igual se va a expandir después es que al inicio hay como una un diccionario de imágenes y de tablas, pero pues no lo puse de una, por lo que eso ya después vamos a vamos a tener que poner los diagramas y demás, pero en instancia lo que pide ahí esa actividad en específico está completo. las generalidades stakeholders, motivadores, restricciones y escenarios.

  
  

### **00:15:54**

  

**Carlos Alberto Barriga Gamez:** Vale, vale. Igual de pronto para no sé si eso de motivadores y escenarios nos toque usar algún una plantilla porque se acuerdan que la había subido una plantilla de de esos de esos cuadros. Puede ser que toque modificarlo basado en eso, pero bueno, ser toca revisar eso. Eh, ¿qué sigue? ¿Qué sigue? ¿Qué sigue? Ya comentó este cuenta sandbox alpaca brokeri. Creo que también lo hizo ya lo hablamos, ¿verdad? Sí. S30 eventos confiables. Ese tenía que ver con lo del inbox, eh plataforma estándar para publicar y consumir los eventos sin que se perdieran ni que se procesaran dos veces. Y eso afectaba el microservicio 5

**Laura Culma:** Chicos,

**Carlos Alberto Barriga Gamez:** y también dice infraestructura.

**Laura Culma:** tengo una pregunta en general.

**Carlos Alberto Barriga Gamez:** Eh, sí.

**Laura Culma:** Es que lo que pasa es que pues sí habíamos quedado en de una vez vincular el frontend con lo que cada uno estaba haciendo.

  
  

### **00:17:11**

  

**Laura Culma:** Sin embargo, e respecto a lo que yo estaba revisando esta mañana, pues eh en instancia eh ya está lo de órdenes, lo de sí que pase pendiente y así eso que les mandé. Sin embargo, no sé, o sea, lo dejo igual conectado al frontend porque es que igual como tal no puedo verificar si lo que estoy haciendo está bien, porque igual no hay nada aún con alpaca y demás como para agregar una orden y realmente que funcione lo que se me asignó. Entonces, pues ahí que igual intento dejarlo conectado al frontend o cómo porque es que igual si es bastante complicado probar que funcionen las cosas igual eh ahí yo intenté hacer unas pruebas respecto a la base de datos y demás, bueno, no sé si leyeron mi mensaje, pero pues sí, ahí intenté desarrollar unas pruebas para confirmar que funcionaba, pero es que igual me da un poco desconfianza no saber realmente que funcione o si intento conectarlo al frontend que realmente funcione. Entonces ahí como como es igual lo dejo medio conectado.

**daniel Mateo ballesteros molina:** Sí, sí, un poco.

  
  

### **00:18:31**

  

**daniel Mateo ballesteros molina:** Parte de la lógica también es si no se puede verificar desde el fronten porque es un empo en concreto, el Postman Collection debería estar sirviendo y debería servir con los casos de prueba que uno plantee hasta que llegue el momento de conectarlo correctamente. Okay.

**Carlos Alberto Barriga Gamez:** Vale, entonces sí, básicamente esto era como la estructura para para hacer eso, que publicar y consumir eventos sin que se perdieran con Outbox e inbox.

**Laura Culma:** Okay, okay. Perdón, se me salió. Okay, Mateo, entonces revisaré eso igual.

**Carlos Alberto Barriga Gamez:** Eso eh pues no sé si esto tenga implementación como fronten. Si la tiene pues toca verificarla. S304 y entidad MC01, base de datos de usuario, roles, estados e intereses. de Mateo.

**daniel Mateo ballesteros molina:** Yo modelé en la base de datos la estructura para que esté sirviendo y demás, eh, pero creo creo creo que no está conectado, pero ese está, sobre todo porque eso hay que cargarlo como de del MS0 4 que es compras y ventas.

  
  

### **00:19:57**

  

**daniel Mateo ballesteros molina:** Pero pues por ahí un modelamiento.

**Alejandro Nuñez:** Ese

**Carlos Alberto Barriga Gamez:** Hand.

**Alejandro Nuñez:** pues ya está terminado, ya pues abré automáticamente la cuenta broker en alpaca. Eh, sin embargo, la parte de las API KIS me falta porque pues todavía no estaba eh logueado en infiscal, entonces eso tengo que corregirlo, pero pues en general ya está el el end point. Ya, de hecho acabo de aceptar ahí en fiscal, entonces ahorita hago eso en un momentico.

**Carlos Alberto Barriga Gamez:** Y en notificaciones microservio 0108.

**Alejandro Nuñez:** Ah, eso es eso es algo.

**Carlos Alberto Barriga Gamez:** Ese me causado dudas.

**Alejandro Nuñez:** Eso hay que hablarlo mañana con Elio. Es una de las cosas que toca hablar.

**Carlos Alberto Barriga Gamez:** Porque pues en definitiva aquí esto estaba marcado como que se había hecho, pero no es solamente el hecho de la verificación de sií vamos a usar segundo factor con WhatsApp con SMS o no, sino pues también tenía como algo de código que tocaba hacer. Entonces este que lo qué hacemos con este bueno se le ha tocado a Laura,

  
  

### **00:21:16**

  

**daniel Mateo ballesteros molina:** Es

**Carlos Alberto Barriga Gamez:** pero no sé

**Alejandro Nuñez:** Pues ese ese creo que lo planteamos como que investigará cómo hacerlo,

**Laura Culma:** Yeah.

**Alejandro Nuñez:** o sea, como qué opciones habían y eso, o sea, en vez de hacer como eh la activas.

**Carlos Alberto Barriga Gamez:** pero como tal la tarea no dice eso. Entonces,

**Alejandro Nuñez:** Sí, faltó editarla,

**daniel Mateo ballesteros molina:** Y de acuerdo sí,

**Alejandro Nuñez:** pero pues

**daniel Mateo ballesteros molina:** porque de acuerdo si fue. E si fue qué, si fue archivar esto hasta que nos den luz verde.

**Carlos Alberto Barriga Gamez:** entonces yo creo que de pronto esta tarea más bien dejarla como por hacer y la mandamos para el siguiente sprint.

**Alejandro Nuñez:** exacto. Sí,

**daniel Mateo ballesteros molina:** Ya, ya.

**Alejandro Nuñez:** estoy de acuerdo.

**daniel Mateo ballesteros molina:** Yeah.

**Laura Culma:** De acuerdo.

**Carlos Alberto Barriga Gamez:** Perfecto.

**Laura Culma:** Yeah.

**Carlos Alberto Barriga Gamez:** Listo. Sí, porque pues lo mejor es que no queden así tarea sin sin tener en

**Alejandro Nuñez:** que en realidad no se hayan cumplido.

  
  

### **00:21:57**

  

**Carlos Alberto Barriga Gamez:** cuenta. Eh, ese tres mercados es automáticamente. Ese ya lo planteó usted siempre. Listo. Este era del microservicio dos para consultar voas secciones y saber si el mercado está abierto. Acá hice como en teoría de la estructura eh la base con algunos casos de prueba, sin embargo también me falta lo de la PQ para verificar bien eso y eh frontend. Esa tarea era mía. y de pronto verificar, o sea, en teoría, no sé, creo que ya había una una qué unas estructura que habían hecho en el ah bueno, el modelo en tercera forma normal tampoco lo hice, eh, pero eh aquí brinda como algunos eh si era aquí como algunos nombres base que utilizaba otro microservicio, me parece porque el microservicio uno ya lo definía. Esto, acordar con quién se hace el S304, los códigos de sector, por ejemplo, tecnología, salud, financiero, energía de consumo. Ese creo que lo tenía Mateo, me parece.

  
  

### **00:23:23**

  

**Carlos Alberto Barriga Gamez:** Sí, pues creo que yo tomé básicamente yo tomé los que estaban ya ahí esas esos códigos de sector, pero no verifiqué sí estaban descritos de otra manera en en la vía alpaca. Eh, bus de eventos infraestructurados, montar rabit con canal crítico y de soporte.

**daniel Mateo ballesteros molina:** Sí, de este en concreto. cree un documento que que pues está sirviendo y y cómo sirve y cómo se utiliza. está en el Google Drive, creo que en documentos, no me acuerdo dónde.

**Carlos Alberto Barriga Gamez:** Creo que es prudente si algo. Y además ya que usted genera USMD eh puede ser empezar a subir todos esos documentos más bien en la en el repositorio documentation, me parece. que creo que lo podemos leer más rápido, más más chimba desde el editor, el desde el IB y usarlo como contexto también para la IA y lo que sea. Me parece una buena opción como lo que hice la semana pasada de de subir el de la arquitectura y también el de requerimientos que teníamos al momento.

  
  

### **00:24:46**

  

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** No sé si les parece.

**daniel Mateo ballesteros molina:** de acuerdo. Entonces, yo me comprometo a subir todo lo que está en el drive al repo de documentación. M.

**Carlos Alberto Barriga Gamez:** Vale, vale. Eh, listo. Tareas que siguen. Laura, ¿cuálen es 31?

**Laura Culma:** Ese está ya fino también.

**Carlos Alberto Barriga Gamez:** Okay. Vale, vale. pruebas, flujo, registro, código de punta punta y cobertura de 80% en el microservicio 01 de Mateo.

**daniel Mateo ballesteros molina:** Qué pena. Estaba viendo otra cosita. Claro. A ver, de hacer yo lo hizo, pero yo lo archivaría a la siguiente sesión porque lo que no tengo es un programa que lo pruebe. Entonces, o sea, el deber ser es entregar un Postman Collection que que valide estos tres elementos porque, o sea, la ruta yo la probé y está sirviendo. Hm. Ah, pero está el Postman Collection en el repositorio con toda esa información.

  
  

### **00:26:23**

  

**daniel Mateo ballesteros molina:** Sí, sí, sí, sí, sí, sí, sí, sí, sí. No, mentira. Dejarla hecha. Sí, no, pues ahí está hecha y está el Postman Collection que para replicarlo.

**Carlos Alberto Barriga Gamez:** Vale, pues esas eran las tareas. Ah, bueno, quedó esta.

**daniel Mateo ballesteros molina:** Vamos pasarla al siguiente,

**Carlos Alberto Barriga Gamez:** No, esta. Ah, no, ya, perdón. el siguiente

**daniel Mateo ballesteros molina:** pasarla al siguiente stream y cerremos stream y vuelvo a empezar,

**Alejandro Nuñez:** y cerrarla.

**daniel Mateo ballesteros molina:** ¿sí o no? Yeah.

**Laura Culma:** Eh, chicos,

**Alejandro Nuñez:** H. Yeah.

**Laura Culma:** pregunta No.

**Carlos Alberto Barriga Gamez:** y en definitiva toca tener en cuenta pues esas tareas que eso de las APIs, lo que nos sucede y eso y lo de los frontend,

**Laura Culma:** Sí.

**Carlos Alberto Barriga Gamez:** básicamente la verificación de de que sí funcione de los tareas de la semana pasada. Eh, sprint 3. Entonces, ¿cuál fue la que quedó pendiente? Eh, no la veo.

  
  

### **00:27:19**

  

**Carlos Alberto Barriga Gamez:** Ah, bueno, esp. Verificado, verificado, verificado. Acá está y notificativas. Y aquí vamos a ver. Listo. La hora que aquí hablan.

**Laura Culma:** Sí, pues digamos ahí cómo vamos a manejar el tema e si alguien está muy recargado con las cosas, porque genuinamente pues ahorita me siento medio recargada, pero creo que alcanzo a terminar las tareas. Bueno, intentaré hacerlo, pero cómo vamos a manejar eso sea de que si digamos me siento recargada con las cosas y siento que no había terminado las tareas para un sprint, aviso con tiempo de que en definitiva no alcanzo o al final de sprint, así como hoy lo estamos hablando, pues lo hablamos o Có.

**daniel Mateo ballesteros molina:** Sí,

**Laura Culma:** Sí, Ok.

**daniel Mateo ballesteros molina:** bien. ¿Y tú? No, no meí. Claro. Em, o sea, sí, ese debería ser el objetivo. En el fondo, e lo que dice el Gira un poco más que que uno tenga que hacer las cosas es que uno es responsable de esas cosas y esas cosas pueden e materializarse o no, sea por las razones que sean.

  
  

### **00:28:52**

  

**daniel Mateo ballesteros molina:** Pero entonces sí necesitamos como como un feedba, como un apunte de por qué no se no se cumplió. Y si uno pues se ve muy recargado, pues avisar desde antes y ver si alguien le puede tender la mano y si

**Laura Culma:** Vale, pues Me parece bien.

**daniel Mateo ballesteros molina:** no archivar y va para arriba, para el siguiente split. Yeah.

**Carlos Alberto Barriga Gamez:** También otra cosa, eh, según bueno, lo que el documento ese que hizo Alejandro, también desde el sprint 4 aparecen como tareas con responsable. Si se lo si se pan, acá aparece como la tarea. Por ejemplo, esta S402 aparece que responsabilidad de Alejandro Núñez, pero acá aparece como esta cosita y aparece como apoyó Mateo. O sea, si eso fue como la planeación que hizo básicamente la IA y es que se terminó pasando aquí en en el gira. Acá, por ejemplo, me pone como apoyo para a que está haciendo Laura.

**Laura Culma:** Okay, sí, había visto eso, pero pues, o sea, siento que igual hay cosas que, o sea, sí van variando, pero okay.

  
  

### **00:30:02**

  

**Carlos Alberto Barriga Gamez:** Sí. Y también puede ser difícil un poco brindar apoyo sin entender todo, pero en fin. Sí, yo creo que habla comentar con tiempo y todo.

**Laura Culma:** Sí,

**Carlos Alberto Barriga Gamez:** No.

**Laura Culma:** sí, igual yo ando preguntando mucho, entonces igual eso es de gran ayuda de si siempre pueden responderme o algo, porque pues si hay cosas que realmente no sé. Entonces, pues eso igual. Gracias. Eh, vamos a hablar de algo más hoy. Creo que es particularmente importante que mañana Alejo le muestre, bueno, le pregunte lo del WhatsApp y así, pero creo que momentáneamente sí, no tenemos ninguna otra cosa que comentarle, Ho.

**daniel Mateo ballesteros molina:** Cerramos este sprint, vemos las tareas del otro sprint, el intentarnos identificar qué cosas no tenemos tanta claridad o con qué podemos avanzar. Yeah.

**Carlos Alberto Barriga Gamez:** Pero y en ese sentido, digamos, eh como para las pues según el cronograma de los entregables Básicamente el sprint que estamos cerrando ya debería verse como con un pronten y o sea debería funcionar en teoría. O sea, mañana se le debería haber mostrado eso ahí como eh o o pues usted ha comentado que alguna parte digamos de lo suyo del login servía, pero pues el del resto no.

  
  

### **00:31:34**

  

**daniel Mateo ballesteros molina:** Sí, podemos hacer un barrido puntual de qué son los improvements que tenemos, que como que tiene que tener el planel. Yeah.

**Carlos Alberto Barriga Gamez:** creería que eh pues eso sería como de pronto basado en el calendario del del cronograma del acta de Constitución, yo creo

**daniel Mateo ballesteros molina:** Ya.

**Carlos Alberto Barriga Gamez:** que eh,

**daniel Mateo ballesteros molina:** Okay.

**Carlos Alberto Barriga Gamez:** ¿dónde está eso? Acta de Constitución.

**daniel Mateo ballesteros molina:** O sea, muy globalmente lo que dice este primer sprint es eh autenticación y visualización de de scopes, pero entonces hay como un poco de tareas por ahí que también deberían estar materializadas, que entiendo que se hicieron. M.

**Carlos Alberto Barriga Gamez:** Creo que más que nada es Sí, exacto. Es eso, como el login y la visualización como de de las acciones. Pero, a ver. Eh, bueno, recuerden que ese calendario está este es del acta de constitución. Esto sería lo de la semana 3. Registro cuenta automática en alpacación con multifactor, usuarios internos y roles y un dashboard con mercados y cotizaciones reales.

  
  

### **00:32:50**

  

**Carlos Alberto Barriga Gamez:** que con JWT y Rid MQ más outbox sería el tema del dashboard de pronto lo que o sea creo yo, lo que sería interfaz puede ser. Bueno, en fin,

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** eso era el compromiso de esa semana.

**Alejandro Nuñez:** pues creo que eso creo que eso me corresponde a mí.

**daniel Mateo ballesteros molina:** Ah, Alejandro adelantó.

**Alejandro Nuñez:** Sí, pero si quieren yo lo pues yo intento conectarlo en la noche y sería pues mañana la reunión está como hasta la 1.

**daniel Mateo ballesteros molina:** Es que yo tengo un amigo que que es bueno en eso.

**Carlos Alberto Barriga Gamez:** De eso estaba comentando Mateo,

**daniel Mateo ballesteros molina:** M.

**Carlos Alberto Barriga Gamez:** que en caso en debido caso pues preguntarle a la IA y ya que básicamente implementara los y ya, pero en fin, con lo que ya había y que verificara con esas tareas, supongo.

**Alejandro Nuñez:** ¿Quieren de intento conectarlo.

**daniel Mateo ballesteros molina:** ¿Qué hace entonces?

**Alejandro Nuñez:** Listo. Sí.

**daniel Mateo ballesteros molina:** Si no puedes de si no puedes mañana a las 9 de la mañana de me tomado yo y me mandas confirmación en el

  
  

### **00:33:53**

  

**Alejandro Nuñez:** Okay. Listo. Yo estoy listo,

**daniel Mateo ballesteros molina:** grupo.

**Alejandro Nuñez:** listo, listo. Eh,

**daniel Mateo ballesteros molina:** Ya de una.

**Alejandro Nuñez:** cualquier cosa, una pregunta. Entonces, se le presentaría como eso. ¿Y qué más? La pregunta del WhatsApp. ¿Ya tenemos alguna otra pregunta o algo así?

**Carlos Alberto Barriga Gamez:** La pregunta. Cer millón.

**Alejandro Nuñez:** ¿Qué preguntas tenemos?

**daniel Mateo ballesteros molina:** Sí, hagamos entonces lo que proponía. Cerramos el sprint. Ya se movió el backlock, ¿cierto, Carlos?

**Carlos Alberto Barriga Gamez:** Eh, le doy completar sprint y ya. Eso supongo.

**daniel Mateo ballesteros molina:** Sí, la tarea.

**Carlos Alberto Barriga Gamez:** ¿Cierto?

**daniel Mateo ballesteros molina:** Sí, la tarea del backlock ya quedó, ¿cierto?

**Carlos Alberto Barriga Gamez:** Sí. O sea, la que quedado faltando de la semana pasada. Sí, ya completar sprint.

**daniel Mateo ballesteros molina:** Epa,

**Carlos Alberto Barriga Gamez:** Esp.

**daniel Mateo ballesteros molina:** uy, no puede ser. Qué tristeza. Y el siguiente sprint ya vamos atrasados.

  
  

### **00:34:47**

  

**daniel Mateo ballesteros molina:** Va hasta el dos.

**Carlos Alberto Barriga Gamez:** Pero fíjese que ese era el error que yo le comentaba,

**daniel Mateo ballesteros molina:** Bueno,

**Carlos Alberto Barriga Gamez:** porque este sprint no iba hasta el dos, ese sprint iba como hasta la otra semana, o sea,

**Alejandro Nuñez:** Hay que revisar fechas.

**Carlos Alberto Barriga Gamez:** o o sea,

**Alejandro Nuñez:** Sí, creo que hay que revisar fechas.

**Carlos Alberto Barriga Gamez:** o iba básicamente ente o si no era hasta el, no sé, eh, 10 de noviembre iba hasta el 8 de noviembre, que es el domingo. O sea, era lo que yo les comentaba, lo que recomendaba, les comentaba la vez pasada, que tocaba correrlo una semana básicamente porque este Sprint 4 lo estaba asignando para la semana pasada, o sea, en donde nosotros estábamos siendo el el sprint

**daniel Mateo ballesteros molina:** De acuerdo. Le a pedir el favor entonces a un amigo. Esto está proyectado para terminarse el 24. Le voy a decir que lo termine todo el 27. M.

**Laura Culma:** Ahorita me confundí que realmente genuinamente pensé que tenías un amigo que era bueno en lo que le tocaba hacer Alejandro, pero ahita lo volviste a decir y caí en cuenta que era Claud,

  
  

### **00:35:53**

  

**Carlos Alberto Barriga Gamez:** era cloud.

**Laura Culma:** pero se me pasa. No caigo en cuenta.

**daniel Mateo ballesteros molina:** este amigazo, o sea, cercano padrino de mis hijos oyó. Yeah.

**Carlos Alberto Barriga Gamez:** Yo no sé si eso solamente tenga que si

**Laura Culma:** pasó durísimo y yo dije, "Wow,

**Alejandro Nuñez:** Eh, una pregunta,

**Carlos Alberto Barriga Gamez:** solamente parte parceo que también puede tener con mi tener que ver con mi

**Alejandro Nuñez:** una pregunta con

**Carlos Alberto Barriga Gamez:** parte y el tema es que ya unificar esas dos no lo sé.

**Alejandro Nuñez:** No, creo que como tal solo tiene que ver con con la actividad que yo hice, creería yo.

**Carlos Alberto Barriga Gamez:** Porque la era como también relacionado como como que traer. Espera a ver. Ya busco esa catara.

**Laura Culma:** Ese dashboard es traer como si como actualmente cómo están las inversiones, las ese tipo de cosas.

**Alejandro Nuñez:** Ah, no, entonces es mía, creo. Ah.

**Carlos Alberto Barriga Gamez:** Pero creo que es que es sabe cuál es el problema que es que hay dos microservidos.

  
  

### **00:36:50**

  

**Carlos Alberto Barriga Gamez:** como que hay uno que lo recibe desde alpaca y creo que hay otro que coge esa información del otro microservicio, o sea, lo coge la información desde el primero y lo muestra. O sea, sí funcionan como dos microservicios separados es el problema. Eh, bueno, ¿por qué el mío? H

**daniel Mateo ballesteros molina:** El detalle de la acción, ¿eso qué microservicio es?

**Laura Culma:** Eh, yo el que en el que estoy actualmente es el de órdenes, pero no sé si es es el mismo. Creo que no.

**Carlos Alberto Barriga Gamez:** de la acción. Esp. A ver, porque es que estoy buscando mi tarea también. Eh,

**Laura Culma:** Eh,

**Carlos Alberto Barriga Gamez:** resum

**Laura Culma:** no sé si yo creo que hace parte de órdenes de lo que yo tengo asignado. No.

**Carlos Alberto Barriga Gamez:** es que a qué se refiere con acción, o sea, exactamente Gente,

**daniel Mateo ballesteros molina:** Ya materialicé. En este momento está conectado en eh e las acciones, o sea, si se loguean, ¿no?

  
  

### **00:38:16**

  

**daniel Mateo ballesteros molina:** No sé si Carlos podría compartir pantalla y loguearse.

**Carlos Alberto Barriga Gamez:** Voy. Pero que tiene un me va a pasar unos datos,

**daniel Mateo ballesteros molina:** Su mercó.

**Carlos Alberto Barriga Gamez:** ¿no?

**daniel Mateo ballesteros molina:** Pues si te quieres registrar o si quieres te paso mis credenciales,

**Laura Culma:** Sí, mejor porque ese registro es larguito.

**Carlos Alberto Barriga Gamez:** Pues si quieres,

**Laura Culma:** Ho.

**Carlos Alberto Barriga Gamez:** eh, sí, es que me las pase.

**daniel Mateo ballesteros molina:** pero no la vayan a compartir con nadie.

**Carlos Alberto Barriga Gamez:** Pues no es nada si no es nada.

**daniel Mateo ballesteros molina:** Ahí los mandé por WhatsApp. M.

**Carlos Alberto Barriga Gamez:** Parce, de verdad, esa cont está muy cabrona.

**daniel Mateo ballesteros molina:** La voy a compartir, hombre.

**Laura Culma:** SAR ponía de contraseña.

**Carlos Alberto Barriga Gamez:** Espera

**daniel Mateo ballesteros molina:** Elio es otro, ¿no? Empanadas. Uy, no me diga que no es.

**Carlos Alberto Barriga Gamez:** a ver.

**daniel Mateo ballesteros molina:** Uy, no me la va a creer.

  
  

### **00:39:40**

  

**daniel Mateo ballesteros molina:** Si era en español es contraseña con C mayúscula.

**Alejandro Nuñez:** Una pregunta,

**Carlos Alberto Barriga Gamez:** Ya. Un, dos,

**Alejandro Nuñez:** digamos,

**Carlos Alberto Barriga Gamez:** tres.

**Alejandro Nuñez:** para mañana se podría, digamos,

**Carlos Alberto Barriga Gamez:** Tampoco.

**Alejandro Nuñez:** cambiar cambiar esa parte del logo también.

**daniel Mateo ballesteros molina:** Piensa a veces que sigo.

**Carlos Alberto Barriga Gamez:** ¿Y por qué podría ser una buena opción?

**Laura Culma:** que se vea más grande o a qué te refieres.

**daniel Mateo ballesteros molina:** Ya

**Alejandro Nuñez:** Sí, como que se va completo o más grande.

**Carlos Alberto Barriga Gamez:** Venga, tú estás en qué está pensando si de pronto eh o me

**Laura Culma:** Yo hago eso entonces. M.

**Alejandro Nuñez:** Epa, epa, gracias. Sí.

**Carlos Alberto Barriga Gamez:** está hm si de pronto hacíamos lo del si no era muy difícil lo del cambio de idioma o no sé.

**Alejandro Nuñez:** Uy, pero para esta

**Laura Culma:** No,

**daniel Mateo ballesteros molina:** es

**Laura Culma:** Carlos,

**Carlos Alberto Barriga Gamez:** Bueno,

**Laura Culma:** a ver,

**Carlos Alberto Barriga Gamez:** pues este como han dicho que era una librería.

  
  

### **00:40:24**

  

**Laura Culma:** Carlitos, mañana tengo un parcialito a las 6:30 de la mañana.

**Alejandro Nuñez:** es una librería.

**Laura Culma:** No me Pero sí es eso.

**Carlos Alberto Barriga Gamez:** Sí, pues como han dicho que era una librería, pero entonces no sé, o sea,

**Alejandro Nuñez:** Pues estaría chévere,

**Carlos Alberto Barriga Gamez:** como que fuera un algo más para mostrarle porque precisamente no tenemos mucho para mostrarle,

**Alejandro Nuñez:** pero pues

**Carlos Alberto Barriga Gamez:** creo. Entonces solamente una propuesta lo que sea en

**Alejandro Nuñez:** estaría chévere, pero ¿quién se pone la 10?

**daniel Mateo ballesteros molina:** Un amigo mío es bueno en eso.

**Carlos Alberto Barriga Gamez:** eh parceo de verificación porfa.

**Laura Culma:** todos los toques.

**daniel Mateo ballesteros molina:** Lo mandé por el chat.

**Alejandro Nuñez:** Pues la verdad estaría chévere que esa función está activa, la verdad, con la ayuda del amigo.

**Carlos Alberto Barriga Gamez:** 2474.

**daniel Mateo ballesteros molina:** Oiga,

**Carlos Alberto Barriga Gamez:** techo.

**daniel Mateo ballesteros molina:** si vieron que el correo se envía desde @accionesonline.

**Alejandro Nuñez:** Sí, quedó re bien, parce. Está rebonito.

**daniel Mateo ballesteros molina:** O sea, el correo está feo como el sodo, ¿no?

  
  

### **00:41:27**

  

**Alejandro Nuñez:** Pero pues

**Laura Culma:** Y puedes personalizar el correo.

**daniel Mateo ballesteros molina:** Y si se puede, pero es que me he dado tanta hueva hacer eso.

**Laura Culma:** Okay, solo pregunto Tam.

**daniel Mateo ballesteros molina:** Sí, pero tengo un amigo que es bueno haciendo eso. ¿Cómo? Eh,

**Carlos Alberto Barriga Gamez:** Bueno, ya me lo

**daniel Mateo ballesteros molina:** ah, perdón. Sí, efectivamente, si a es control shift in, todos ya saben cómo desarrollar en web, ¿no? Claro.

**Alejandro Nuñez:** sí, sí.

**Carlos Alberto Barriga Gamez:** chique. M.

**Alejandro Nuñez:** He.

**daniel Mateo ballesteros molina:** y latina en la pestaña de

**Carlos Alberto Barriga Gamez:** Sí, listo.

**daniel Mateo ballesteros molina:** network.

**Alejandro Nuñez:** R.

**daniel Mateo ballesteros molina:** Ah, perd.

**Carlos Alberto Barriga Gamez:** Sí, perdón.

**daniel Mateo ballesteros molina:** Y y si le das F5 táctico. Si quieres conceder algo, ahí están los intereses. El empo de intereses, el empe de al final, el empe de intereses, el empe de mercados. En mercados ya se pueden ver como las diferentes bolsas y esos que están ahí son el precio actual real.

  
  

### **00:42:46**

  

**daniel Mateo ballesteros molina:** Ahora falta un socket que cada cierto tiempo pues lo actualice, ¿no? Mm, eso por un lado y por otro si uno le Sí,

**Laura Culma:** Okay. O sea, esos datos son reales.

**daniel Mateo ballesteros molina:** eso es lo que bota la API al pack,

**Carlos Alberto Barriga Gamez:** Es real.

**Laura Culma:** Okay. Okay. Wow. M.

**daniel Mateo ballesteros molina:** o sea, están retrasados, digamos, a las acciones del mundo real. Están retrasados como 5 minutos. ponle que es porque legalmente el sbox no puede presentar eso y si uno, epa, si uno entra y lo abre, eh, pues te dice como que aquí están las trazas, que entiendo qué es lo que dice Laura, qué es lo que está implementando, pero entonces no sé dónde lo estará implementando. M.

**Laura Culma:** No, no, eso no, no es lo mío. mío era que cuando compras una acción, o sea, si está pendiente o o movida, pero no como tal de la acción acción Señor.

  
  

### **00:43:45**

  

**daniel Mateo ballesteros molina:** Ah, ya. Y Alejandro, ¿qué fue lo que hizo?

**Alejandro Nuñez:** Eh, es que creo que lo mío sí es de traer como tal eh toda la información.

**daniel Mateo ballesteros molina:** Ah,

**Alejandro Nuñez:** Entonces,

**daniel Mateo ballesteros molina:** ya.

**Alejandro Nuñez:** sí, sí,

**daniel Mateo ballesteros molina:** Aquí tienes para conectarlo,

**Alejandro Nuñez:** soy yo. Es que soy yo.

**daniel Mateo ballesteros molina:** entonces.

**Alejandro Nuñez:** Epa, sí, eso soy yo. Sí, por eso yo decía que soy yo. Es que la verdad no entiendo por qué Carlos decía que era él, o sea, que como que se conectaba lo mío con lo suyo, parce.

**Carlos Alberto Barriga Gamez:** SK

**Alejandro Nuñez:** Pero es que realmente creo que soy sola solamente yo, pero pues no entiendo,

**Carlos Alberto Barriga Gamez:** Es que sprint

**Alejandro Nuñez:** Carlos, que

**daniel Mateo ballesteros molina:** Carlos igual creo que tiene el microservicio 13, eh, que es el de Web Socket.

**Laura Culma:** ¿Cuál?

**daniel Mateo ballesteros molina:** Ah, eh,

**Alejandro Nuñez:** lo dices gritando,

**daniel Mateo ballesteros molina:** sí. Eh, pero eso más tarde,

  
  

### **00:44:28**

  

**Alejandro Nuñez:** mujeres.

**daniel Mateo ballesteros molina:** ¿no? Por lo pronto suframos con los incrementos.

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** Eh,

**Alejandro Nuñez:** pues yo creo que con con que muestre pues el detalle de la acción para mí ya está bien.

**Carlos Alberto Barriga Gamez:** eh.

**Alejandro Nuñez:** Ahora se le podría mostrar el login,

**daniel Mateo ballesteros molina:** Ojo,

**Alejandro Nuñez:** el la las bolsas,

**daniel Mateo ballesteros molina:** porque el detalle de la acción también es un poco como la gráfica.

**Laura Culma:** No, pero si hay cosas que mostrarle como profe,

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** pasé su correí tiki tu ve que funciona.

**daniel Mateo ballesteros molina:** Lo que es acá, metapasswor

**Laura Culma:** Mire esa interfaz tan bonita que tenemos,

**Carlos Alberto Barriga Gamez:** Cómpremme esta acción y listo.

**Alejandro Nuñez:** profe, si si quieres meter Yeah.

**Laura Culma:** No.

**Alejandro Nuñez:** tarjeta y si algo y si

**Carlos Alberto Barriga Gamez:** Y a por favor m mándeme su código, su CBB y ya.

**daniel Mateo ballesteros molina:** m\*\*\*\*\*.

**Laura Culma:** Uy, no.

**Alejandro Nuñez:** y Ja.

**Laura Culma:** Gracias, Mateo, por eso. Yo no tenía ni idea que esos eran datos reales.

  
  

### **00:45:12**

  

**Laura Culma:** Wow.

**Carlos Alberto Barriga Gamez:** Eso era a lo que me refería parce que construir el catálogo de mercados y acciones en el microservicio 2. ¿Qué bolsas hay? Su zona horaria y horario, qué acciones se pueden operar en cada una. código empresa sector y si el mercado está abierto ahora junto con la próxima apertura. Esa era mi tarea,

**Alejandro Nuñez:** el catalogo.

**Carlos Alberto Barriga Gamez:** por eso lo decía, eh,

**daniel Mateo ballesteros molina:** Bien.

**Carlos Alberto Barriga Gamez:** pero pues obviamente no tiene implementación en frontend y creo que también de la P.

**Alejandro Nuñez:** Sí, sí. No, pero eso se puede hacer rápido, o sea, yo, pues no rápido, pero sí se puede hacer. Entonces, yo creo que se va a implementar eso y ya y pues ya tendríamos, digamos, el inicio con con eso y pues con el detalle de la acción.

**Carlos Alberto Barriga Gamez:** Al menos lo la ventaja es que se pueden ver las acciones que se están actualmente, o sea, las acciones, eso sí aparece si está cerrado o no el mercado, creo, o mercados, no, mentiras, no.

  
  

### **00:46:19**

  

**Carlos Alberto Barriga Gamez:** Sí, aparece datos de demostración. No, sí, no, esto era que básicamente la zonoraria que si está abierto o

**daniel Mateo ballesteros molina:** que

**Carlos Alberto Barriga Gamez:** no.

**Alejandro Nuñez:** O sea, eso como tal es lo suyo.

**Carlos Alberto Barriga Gamez:** Esto es lo mío.

**Alejandro Nuñez:** Okay, pues no sé si intentamos,

**Carlos Alberto Barriga Gamez:** Creo

**Alejandro Nuñez:** no sé si no no sé si los dos intentamos esta noche de pronto unirlo de nosotros y ya quedaría más completo porque quedaría el inicio, sería el detalle y la acción y usted sería esa parte,

**Carlos Alberto Barriga Gamez:** creo, parce,

**Alejandro Nuñez:** pues sería intentar

**Carlos Alberto Barriga Gamez:** me parece que sí estas porque son muchos microservicios y no puedo identificar si efectivamente eso que dice va acá, pero creo que sí. O sea, según la descripción del de la tarea, sigue pues sí sería intentar. Al menos la ventaja es que eh pues se ven las acciones de momento, ¿no?

**Alejandro Nuñez:** Sí, sí.

**Carlos Alberto Barriga Gamez:** Algo más que haya por aquí.

**Alejandro Nuñez:** No, creo que no.

  
  

### **00:47:20**

  

**daniel Mateo ballesteros molina:** Yo creo que hagamos pues los box, creo.

**Alejandro Nuñez:** Oh.

**daniel Mateo ballesteros molina:** Hagamos un barrio sobre las tareas que tenemos pendientes. Intentemos como hacer una lista de preguntas para el cliente y a ver cómo nos va, ¿no? A ver qué onda.

**Carlos Alberto Barriga Gamez:** Acá también sirve esta de los datos personales.

**Laura Culma:** Igual yo creo que está bastante bien como están, o sea, sí está bastante bien como que pensé, o sea, si no si hay cositas por mostrarle. M.

**Carlos Alberto Barriga Gamez:** Pues al menos de todo lo configuración del del usuario se da registro el perfil acá verlo, preferencias Seguridad y sesión operaciones. Apenas estoy explorando cómo lo que funciona. Mercados.

**Alejandro Nuñez:** Mateo me está diciendo que la parte de de talla acción, que era lo que tenía como un gráfico de qué.

**daniel Mateo ballesteros molina:** Ah, que es como el histórico de la acción y eso hay que tenerle mucho cuidado porque ahí hay tres valores

**Carlos Alberto Barriga Gamez:** Gracias.

**daniel Mateo ballesteros molina:** importantes: la media de la acción, el mínimo de la acción y el máximo de la acción, o sea, un promedio por lo mínimo que se ha vendido y por lo máximo que se ha vendido en un periodo de tiempo de n segundos.

  
  

### **00:48:43**

  

**daniel Mateo ballesteros molina:** Y esas son las gráficas de banderas que uno ve en estos de los cryptoos. Y ya y eso implica, o sea, eso te da como una visión más o menos del mercado, cuánto está proyectando, cuánto está planteando,

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** cuánto está diciendo, pero no te está diciendo e el precio real de las acciones. El precio real de las acciones es como es tal persona está vendiendo tal acción en tanta y absolutamente nadie se la va a comprar porque es absurdamente cara, entonces pues eso no entra dentro del promedio, ¿no? Y hay que tener como cuidado con esas cosas. Eso es lo que se refiere esa sección.

**Carlos Alberto Barriga Gamez:** Vengan,

**daniel Mateo ballesteros molina:** Ok.

**Carlos Alberto Barriga Gamez:** me manda me mandan esto básicamente pues las mismas personas que que me avisaron que este man iba a hacer reunión con cliente, que pues efectivamente el mandó mandó los horarios asignados por cada persona, pero también están igual,

**daniel Mateo ballesteros molina:** Ok.

**Carlos Alberto Barriga Gamez:** o sea, de a las 12 y así, o sea, fuera de clase.

  
  

### **00:50:00**

  

**Alejandro Nuñez:** Sí.

**Carlos Alberto Barriga Gamez:** Entonces, no sé si sea prudente consultarle al man.

**Alejandro Nuñez:** Se qué clase Ah,

**Carlos Alberto Barriga Gamez:** No, no, pues a qué hora la reunión porque pues siento que tampoco él no puede entrar a Es que

**Alejandro Nuñez:** no, ya

**Carlos Alberto Barriga Gamez:** vean lo que mandó, o sea,

**Alejandro Nuñez:** sí.

**Carlos Alberto Barriga Gamez:** o a ustedes les mandó eso arreglado. Bueno, en fin.

**Alejandro Nuñez:** No nos mandó así. Pues quién sabe si de pronto es cuando él puede. No sé. Ay, no sabría.

**daniel Mateo ballesteros molina:** Es que sí,

**Carlos Alberto Barriga Gamez:** Porque es que siento que igual también se está metiendo en otro horario,

**daniel Mateo ballesteros molina:** el mane tiene todas para justificarse, ¿no? Y decir, "Es que yo soy muy mal cliente." Y se van a dar cuenta que Ah.

**Alejandro Nuñez:** No, y pues además porque le porque le enviamos el correo tarde.

**Laura Culma:** No,

**Carlos Alberto Barriga Gamez:** pero pero siento que

**Laura Culma:** pero igual eso no está bien. O sea, uno tiene clases, uno tiene cosas, o sea,

  
  

### **00:50:40**

  

**Carlos Alberto Barriga Gamez:** eh el man no está lámpara para hacer eso,

**Laura Culma:** no da. M. Yeah.

**Carlos Alberto Barriga Gamez:** o sea, simplemente no nos hubiese programado, pero es que hasta la persona que bueno, o sea, la única que envió si lo Si la puso de 2:30 a 255. No sé si Uf.

**Alejandro Nuñez:** Creo que eso tiene que ver, ¿sabes? como que no se está castigando

**Carlos Alberto Barriga Gamez:** Ay, si no sé, parce, pues quisiera preguntaros si fue error de él.

**Alejandro Nuñez:** por porque ella la puso de 3:30 a 3:55 la hora de clase y el resto a los demás nos puso. No, eso eso obviamente es a propósito.

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** Sí, no, no vale la pena preguntarle si es error o no.

**Alejandro Nuñez:** Sí,

**Laura Culma:** Se nota.

**Alejandro Nuñez:** se notan que es a propósito porque Paula fue la que envió el correo bien de tiempo,

**Carlos Alberto Barriga Gamez:** Pues igual no sé,

**Alejandro Nuñez:** entonces como un tipo castigo.

**Carlos Alberto Barriga Gamez:** no porque no sé, no falta que sea, no sé, que sea error de pronto pienso yo

  
  

### **00:51:32**

  

**Alejandro Nuñez:** No, yo creo que no,

**Laura Culma:** No,

**Alejandro Nuñez:** parce.

**Laura Culma:** no, no. Imposible que escriba tres grupos en esa hora por error.

**Alejandro Nuñez:** Sí. Pues nada,

**daniel Mateo ballesteros molina:** Yep.

**Alejandro Nuñez:** si quieren pues hagamos lo que dijo daniel Mateo ballesteros molina, como un barrido como de las actividades de este sprint y a ver qué salen de preguntas.

**daniel Mateo ballesteros molina:** eso, pero si manejam tiqui tiki nada, hagamos entonces una lectura rapidita de las tareas de este sprint y identifiquemos qué preguntas podemos hacerle al cliente.

**Alejandro Nuñez:** Sí, sí.

**daniel Mateo ballesteros molina:** Este man me está diciendo, eh, ¿qué dispara el estado en revisión? ¿Un cambio de precio o de horario? ¿Y si es el precio con qué umbral? Ah, ¿qué pasa si una orden market se ejecuta más cara de lo previsualizado? Ah, bueno, esto era el 3%, ¿no?

**Alejandro Nuñez:** Sim.

**daniel Mateo ballesteros molina:** Eh, ¿a qué se refiere con cuatro decimales? Okay. La comisión del 2% se cobra siempre.

  
  

### **00:52:48**

  

**daniel Mateo ballesteros molina:** ¿Qué vigencia tiene una order, una orden limit no ejecutada? ¿Cuánto puede seguir pendiente antes de cancelarse solo? Ese era de una semana, ¿no?

**Alejandro Nuñez:** Sí.

**daniel Mateo ballesteros molina:** Los 5 segundos del del requisito requerimiento no funcional dos se miden desde la confirmación del usuario está la respuesta del broker. Ah, basta con dinero simulado en depósitos y retiros. ¿Qué montín y máximos? Ah, bueno, esto es importante. ¿Qué montos mínimos y máximos aplican? Hm. Y eh se confirma que solo trabajamos con eh la bolsa de New York y con la NASDAQ en dólares. Ah,

**Carlos Alberto Barriga Gamez:** Eso si quieren puede mandar de esas cosas,

**daniel Mateo ballesteros molina:** pero Carlos Alberto Barriga Gamez, aquí preguntas no hay.

**Carlos Alberto Barriga Gamez:** parce. Sí, qui voy a mandar eso que leyó, pero al menos esa última y lo del porcentaje ya estaba resuelto. No sé,

**daniel Mateo ballesteros molina:** Si es que para todo está resuelto, o sea,

  
  

### **00:53:45**

  

**Carlos Alberto Barriga Gamez:** no escuché tamban bien, no puse mucha, o sea, sí, pues a todas estas ¿Estás?

**daniel Mateo ballesteros molina:** o sea, ¿qué lo manda en revisión? el el cambio de precio de más del 3%, H, ¿qué pasa si una orden del market se ejecuta más cara de lo previsualizado? Pues pasa a en revisión si supera el 3% y si está por debajo del 3% pues se lanza. Los cuatro decimales es eh dinero, la comisión del 2%. Creo que eso es importante. O sea, nosotros solo ganamos plata cuando solo se gana plata cuando el el accionista contacta con el broker o el acceder a la aplicación ya te da ya te da acceso.

**Carlos Alberto Barriga Gamez:** No sé, o sea, creo que la comisión era la comisión la recibía el comisionista cuando

**daniel Mateo ballesteros molina:** para completar cuando están todos.

**Carlos Alberto Barriga Gamez:** efectivamente hacían una compra de una acción, pero puede ser una pregunta también si cuando contrata ya sus servicios

**daniel Mateo ballesteros molina:** Pero te acuerdas que era 60 40, o sea, acciones solo gana plata cuando se contrata

  
  

### **00:55:00**

  

**Carlos Alberto Barriga Gamez:** No,

**Alejandro Nuñez:** el comisionista.

**Carlos Alberto Barriga Gamez:** también acciones, pero eh cuando cuando el accionista no contrataba a un comisionista, igual acciones su también recibía una parte, o sea, recibía más plata básicamente. Sí. O sea, como que la comisión es, no me acuerdo cuánto era, no sé. Espera a verco, pero no sé, pongámosle que la comisión es el 10% de lo que compró, no sé, 20% eh de la acción. Entonces, no sé, si la acción valió 1,000 pes, entonces la comisión sería de 200 pesos. En ese caso, si la compró eh sin comisionista, esos 200es irían completos a acciones si la compró con comisionista, eh, esos 200 pes se dividían un 60% para acciones su decreo y un 40% para el comisionista. Así entendía yo que funcionaba, pero no sé si también al podía ser una duda si yo al a al contratar al comisionista también ya él recibe algo de plata o si es solamente cuando se hace la compra de una acción. Pero más o menos así era lo que yo entendía.

  
  

### **00:56:18**

  

**Carlos Alberto Barriga Gamez:** No sé los demás si entendían eso de de las eh de los porcentajes en comisiones, dependiendo de si se contrata comision y no sé si Alejandro está hablando porque no se escucha nada.

**Alejandro Nuñez:** Eh, no parece, no, no se A \!

**Carlos Alberto Barriga Gamez:** Vale, vale.

**daniel Mateo ballesteros molina:** Pero Carl, entonces tú tienes suficiente claridad como para como para que no sea una pregunta. ¿Qué hacerle al cliente?

**Carlos Alberto Barriga Gamez:** to Acaba revisar el documento del proyecto, pero me parece que eso funcionaba así,

**daniel Mateo ballesteros molina:** Ah, listo. Entonces, sí tiene suficiente claridad,

**Carlos Alberto Barriga Gamez:** ¿eh?

**daniel Mateo ballesteros molina:** entonces no es una pregunta que hacerle. ¿Qué más se le puede preguntar a este man? dice,

**Carlos Alberto Barriga Gamez:** Por ahí creo que otra persona le va a preguntar esa parte de perdón escuchar de eso de los horarios. por Telegram. En fin,

**Alejandro Nuñez:** ¿Cómo así? La parte de ¿Qué?

**Carlos Alberto Barriga Gamez:** de los horarios de la reunion de las reuniones de mañana.

  
  

### **00:57:44**

  

**Alejandro Nuñez:** Ah, yo pensaba que algo con con el software, bueno, con el producto.

**Carlos Alberto Barriga Gamez:** No, no, no. Sí,

**Alejandro Nuñez:** Ah.

**Carlos Alberto Barriga Gamez:** por eso decía que era una cosa diferente, pero ya. M.

**Alejandro Nuñez:** No, pues el man va a decir como ustedes cómo enviarán el correo tarde, pues si quieren entrar, ahí está y ya. Yo creo que voy a decir algo así.

**Laura Culma:** Alejo, y si puedes ingresar.

**Alejandro Nuñez:** Eh, sí, pues yo tengo antes eh, pero si pero pues con el mano siempre acabo como una hora antes, 40 minutos. Entonces, sí, tranquilo,

**Laura Culma:** Ah,

**Alejandro Nuñez:** no,

**Laura Culma:** no.

**Alejandro Nuñez:** sí me sí me queda super bien.

**Laura Culma:** Oke.

**Alejandro Nuñez:** No, tranquilo. Sí,

**daniel Mateo ballesteros molina:** Me quiero disculpar. La verdad es que ni por un segundo se me ocurrió preguntarle a Alejandro si podía o no. Yo yo solo lo asumí.

**Alejandro Nuñez:** no. Sí. No, pero igualmente sí, tranquilos. Pero pues toca colocar a colocar una alarma o

  
  

### **00:58:42**

  

**Laura Culma:** Malditos explotadores.

**daniel Mateo ballesteros molina:** Te lo juro.

**Alejandro Nuñez:** algo de que todos los viernes hay que pedir reunión antes de las

**Laura Culma:** Explotadores. Mateo explotador y Carlitos también.

**Carlos Alberto Barriga Gamez:** Tailas, nosotros a nosotros cl nos explotó a punta de trabajo, nos Pues 80,000 tareas semanales.

**daniel Mateo ballesteros molina:** Es que yo igual si no es a ese ritmo, eso no, o sea, no se cumple. Qué horror.

**Carlos Alberto Barriga Gamez:** Es que es muy heavy la cantidad de no de cosas, lenguajes, cositas. Mucho, mucho. Vean, aquí ya creo que encontré. Espere, ya les mando la foto de lo que les comentaba. Acá hay dos escenarios, uno escenario de compra de acciones y venta de acciones, pero este sin comisionista. Y eso lo dice el documento. Y por acá abajo hay un escenario con comisionista que básicamente en ambos casos hay un una comisión parametrizable. M. Eh, vean, si quieren lo pueden leer. Y aquí está el otro escenario.

  
  

### **01:00:27**

  

**daniel Mateo ballesteros molina:** Yo tengo un problema porque se supone que la, o sea, nosotros deberíamos llegarle con un acta de entrega, o sea, un un documento que diga como nosotros le entregamos esto, esto, esto y esto y usted está de acuerdo con lo que le entregamos. Ah, deberíamos redactar ese documento. Es que yo siento que es muy poquito para para presentar. M.

**Laura Culma:** Sí, de acuerdo. Yo digo que esperar tal vez hasta el próximo sprint.

**Carlos Alberto Barriga Gamez:** Es que digamos esa acta de entrega, no sé si me parece que no aparece entre los entregables del básicamente del hm de la descripción del proyecto. Sí, no aparece que es un entregable. Lo el entregable es el acta de la reunión. que en teoría creo que ahí se hace un poco lo que usted comenta de mencionar eh la justificación de que registrada la justificación de la reunión entregables, participantes, puntos considerados y decisiones tomadas negocio y técnico. Debe haber mido una reunión por cada spirito.

  
  

### **01:01:44**

  

**Carlos Alberto Barriga Gamez:** Creo que eso es como parte del acta de reunión. No, mentiras, no, perdón. Acta de reuno con ya te mando el pantallazo. Esto aparece en el documento de la descripción del proyecto que nos puso Alejandro Nuñez al inicio.

**daniel Mateo ballesteros molina:** Yo creo que vale la pena que que lo nombremos, o sea, nosotros íbamos a presentar el acta de entrega, pero pues vamos a dejarlo dentro del acta de reunión.

**Laura Culma:** De acuerdo. St.

**Carlos Alberto Barriga Gamez:** Oye, eso no es como pegarse un tío en el pie de pronto, no sé, o sea, que sea para problemas,

**daniel Mateo ballesteros molina:** Pues pues si el man dice que sí, pues entonces nosotros se lo mandamos por correo el otro día y si dice que No.

**Carlos Alberto Barriga Gamez:** porque en definitiva eh eh eso se va a hacer es con el acta de reunión. El acta de reunión se le vamos a dar el otro día con los compromisos y lo que se trató. En definitiv, ¿Qué le vamos a mostrar?

  
  

### **01:03:01**

  

**Carlos Alberto Barriga Gamez:** Eh, creo que bueno, o sea, en teoría, al menos de lo que le vamos a mostrar, ya hay dos cosas principales, o sea, ya están hechas el inicio de sesión en el registro y que se vean las acciones. No sé si se ve de momento el Bueno, no es que es un dashboard con mercados y cotizaciones reales, pero bueno, eso sí es un dashbard, ¿no? Sí, creo que está Sí. O sea, no debe verse la gráfica o o sí

**Alejandro Nuñez:** He. M.

**daniel Mateo ballesteros molina:** Perdón,

**Carlos Alberto Barriga Gamez:** pues mínimamente creo que Mobor es un tablero como

**daniel Mateo ballesteros molina:** un dashboard.

**Carlos Alberto Barriga Gamez:** con gráfica

**daniel Mateo ballesteros molina:** No, no, pero si me confundí. ¿Qué te refieres que es un dashb? O sea, que el dash por qué representa

**Carlos Alberto Barriga Gamez:** es que digamos de las entregas que habíamos planteado hacer para este stream está un dashboard con mercados y cotizaciones reales. Ah, bueno, faltan los mercados, pero sí están las cotizaciones de las acciones y un dashboard, pues sí, es un tablero con datos y gráficas y así.

  
  

### **01:04:22**

  

**Carlos Alberto Barriga Gamez:** Yeah.

**daniel Mateo ballesteros molina:** Su merced sigue loado en acciones. ¿Podrías

**Carlos Alberto Barriga Gamez:** Ya. Eh, sí, con su cuenta. Sí, sí,

**daniel Mateo ballesteros molina:** entrar un momentico? Compartir pantalla igual. Yeah.

**Carlos Alberto Barriga Gamez:** espera a ver por No entiendo ahora por qué bloqueado temporalmente. Ya no sé por qué me bloqueó el compartir pantalla. Permitir. Listo.

**daniel Mateo ballesteros molina:** en la parte de la izquierda, en la barra lateral, perfil al puro final en al puro final.

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** Ahí, bueno, ahí sale como mi información y más e aparecen los mercados a los que uno puede acceder, que entonces quedamos que son este y NASDAQ h y los sectores de interés.

**Carlos Alberto Barriga Gamez:** Ah,

**daniel Mateo ballesteros molina:** Si ahí los active todos, ¿no? Si desactivas alguno y das guardar interés e

**Carlos Alberto Barriga Gamez:** pues se guard

**daniel Mateo ballesteros molina:** luego en la pestaña sí, en la pestaña de inicio a la izquierda, al puro inicio, pues dejará de salirte ese en concreto y te saldrán todos los demás.

  
  

### **01:06:29**

  

**daniel Mateo ballesteros molina:** que es algo importante para que presente Alejandro.

**Laura Culma:** Es está rebueno para que Alejo también se lo presente. Alejo, si alcanzaste a ver que es que Alejo justo se salió.

**Alejandro Nuñez:** Eh, sí, es que es que es que no me deja ver la pantalla. ¿Me pueden repetir esa parte? Qué pena con ustedes.

**Laura Culma:** No,

**Carlos Alberto Barriga Gamez:** Bueno,

**Laura Culma:** no te perdonamos porque eres así.

**Carlos Alberto Barriga Gamez:** perfil

**Laura Culma:** Desde que nos demoramos reartito otra vez repetir,

**Alejandro Nuñez:** Ah,

**Carlos Alberto Barriga Gamez:** también se le puede dar aquí arriba en el perfil, pero bueno, eh, aquí dándole al perfil, o sea, bueno, mejor está en inicio, le puede dar o aquí arriba donde aparece el nombre o aquí el perfil y aquí están los datos,

**Alejandro Nuñez:** ok.

**Carlos Alberto Barriga Gamez:** intereses también. Ah, pero esto de preferencias. Okay. Acá está también puede modificar esto, pero lo que nos referíamos era que aquí bajaba un poquito y estaban los intereses de de las de los mercados que le interesaban y los sectores y que si usted digamos

  
  

### **01:07:23**

  

**Alejandro Nuñez:** Okay. Ah, está re bien.

**Carlos Alberto Barriga Gamez:** eh desmarca uno, no sé, digamos finanzas y guarda al inicio ya le van a aparecer todos menos ese.

**Alejandro Nuñez:** Ah,

**Carlos Alberto Barriga Gamez:** Bueno, aquí aparecen menos aquí,

**Alejandro Nuñez:** no sé.

**Carlos Alberto Barriga Gamez:** ¿no? Energía, salud, porque aquí aparecen un montón. Tecnología, consumo, industria, salud, comunicaciones, energía inmobiliario. Pero acá aparece más.

**daniel Mateo ballesteros molina:** Son siete.

**Carlos Alberto Barriga Gamez:** Te voy a cancelarme.

**daniel Mateo ballesteros molina:** Si quieres en inicio cuenta si

**Carlos Alberto Barriga Gamez:** Un, dos, tres, cuat.

**Laura Culma:** Falta el de comunicaciones.

**Carlos Alberto Barriga Gamez:** Falta.

**daniel Mateo ballesteros molina:** falta comunicaciones.

**Carlos Alberto Barriga Gamez:** comunicaciones, creo que inmobiliario.

**Laura Culma:** Inmobiliario. Creo que tampoco lo vi.

**daniel Mateo ballesteros molina:** Sí. M.

**Carlos Alberto Barriga Gamez:** Parece una pregunta también, no sé, es que yo veía que nosotros pues hacíamos igual los commits en el repo o por lo menos la hora hacía los de interfaz y efectivamente se hacía el pull request y ya quedaba en el main, pero no se actualizaba de una vez.

  
  

### **01:08:43**

  

**Carlos Alberto Barriga Gamez:** Eh, o sea, uno di acciones y no aparecía actualizada la interfaz con la última que ya había puesto.

**Laura Culma:** Es que eso se demora,

**daniel Mateo ballesteros molina:** Ahí hay dos cosas.

**Laura Culma:** creo. O bueno,

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** yo también me paniqueé apenas yo hice el pull request. Yo dije, j\*\*\*\*, hice el merch. Yeah. Yo me pariqué reduro porque eso no se actualizaba.

**daniel Mateo ballesteros molina:** Sí, en la parte de arriba, en la pestaña de actions, eh pues se activa la action y hasta que se ponga en verde e se está desplegando y una vez que se despliega, pues si sigues en la página pues te va a seguir mostrando lo mismo. Tienes que borrar caché, pero la forma fácil de hacerlo es con control R o con control F5. Con eso eh vuelve a hacer la consulta en lugar de preguntar qué es lo que tiene Nilcaché.

**Carlos Alberto Barriga Gamez:** La

**Laura Culma:** Yo no sabía eso y yo les juro que apenas hice eso, yo dije, dañé, dañé el proyecto, no funciona.

  
  

### **01:09:41**

  

**Laura Culma:** Y así yo, Dios mío.

**Carlos Alberto Barriga Gamez:** que aparezca que esto en verde o cómo elim.

**daniel Mateo ballesteros molina:** Si si quieres, un momentico, tú estás en 05, o sea, lo que pasa es que un oco de workflows,

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** si quieres yo te muestro.

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** 05.

**Carlos Alberto Barriga Gamez:** Para compartir.

**daniel Mateo ballesteros molina:** No, si quieres comparte y ya le hago la magia y y te haces.

**Carlos Alberto Barriga Gamez:** Ay, espere que tengo que cargar el PC.

**daniel Mateo ballesteros molina:** ¿Cuáles microservicios se adelantaron en concreto?

**Carlos Alberto Barriga Gamez:** pues varios, creo, el cinco, el tres, el dos, el fronten, por ejemplo, eh,

**daniel Mateo ballesteros molina:** Pero permíteme, permíteme, dime esposito. E espera, si quieres ver, estás en acción, ¿cierto?

**Carlos Alberto Barriga Gamez:** pero un momento que estoy conectando el PC.

**Alejandro Nuñez:** Mientras tanto,

**Carlos Alberto Barriga Gamez:** Listo.

**Alejandro Nuñez:** una pregunta. El video que envió Laura como de todo dinámico, ¿eso es un mocap? ¿Cierto? Y sería mostrárselo también o no.

  
  

### **01:11:07**

  

**daniel Mateo ballesteros molina:** Y ahora,

**Laura Culma:** Eh,

**daniel Mateo ballesteros molina:** ¿qué opinas? M.

**Laura Culma:** pues el video que yo envié todo dinámico fue, o sea, fue más por lo que dijo Carlos que en la reunión que él tuvo con Alejandro Nuñez, e que él quería algo más dinámico. O sea, yo hice eso, no era tarea de nadie, pero pues yo dije, bueno, pues a mí me gusta hacer eso y lo hice, pero o sea, no sé si eso responde tu pregunta o algo.

**Alejandro Nuñez:** O sea, como tal si es un

**Carlos Alberto Barriga Gamez:** Pues entonces es que eso es como un dinamismo.

**daniel Mateo ballesteros molina:** Poderían etiquetarnos,

**Laura Culma:** Yo no lo contaría como un mo porque mo era como estaba antes la página

**daniel Mateo ballesteros molina:** por favor. M.

**Laura Culma:** toda simple con los mocaps que efectivamente envió Mateo.

**Carlos Alberto Barriga Gamez:** Y en definitiva, como tal, mocup, mocupo, porque mocup si es como esto,

**Laura Culma:** Bueno,

**Carlos Alberto Barriga Gamez:** eso es lo que entiendo yo como mocup. Yeah. Eh, pues algo así como una imagen ahí plasmada, pero eh pues estas siguen en blanco.

  
  

### **01:12:07**

  

**Carlos Alberto Barriga Gamez:** Yo pensaba, tenía pensaba que de pronto si nos quedábamos sin mucho que mostrarle mostrarle esto, pero con los colores corregidos o no sé o igual.

**Laura Culma:** no creo que ya vale la pena igual.

**Carlos Alberto Barriga Gamez:** En fin.

**Laura Culma:** Yo en este momento estoy adelantando otras otro HTML, o sea, si más vistas por si alejos se queda más por si si alejos se queda con mucho tiempo. Sigo adelantando unas vistas y espero subirlas ahorita que son vistas igual relacionadas, o sea, es de inversionista. La segunda carpeta literal toda la la estoy haciendo para subirla toda esa carpeta.

**daniel Mateo ballesteros molina:** es compra y venta, ¿correcto?

**Laura Culma:** Eso es, no es la literal la Sí, bueno, sí, compra y venta, como que el inversionista vea sus eh inversiones, el estado de las inversiones y demás. Entonces,

**Alejandro Nuñez:** Ok.

**Laura Culma:** esas horitas las subo, que justo estoy en eso para que Alejandro capaz tenga algo más por mostrar, pero lo que dice Carlos, yo no los contaría como moca, pues, o sea, como tal. El mo es eso que tenemos ahí, o sea, esos son mockups.

  
  

### **01:13:22**

  

**Laura Culma:** Ya pues lo otro es, no sé, trabajo, ponerlo bonito, eh, movimiento, que es, pues sí, es básicamente lo que le pide Elia a Carlos en la reunión.

**Alejandro Nuñez:** Ok.

**Carlos Alberto Barriga Gamez:** El movimiento

**Laura Culma:** Igual también preguntarle como, "Ey, así está bien, ¿te gusta? ¿Te gusta lo que ves o quieres algo más?" Porque quién sabe, tal vez elo quiere que emita sonido o algo así, no sé.

**daniel Mateo ballesteros molina:** Uy,

**Laura Culma:** Tal vez,

**daniel Mateo ballesteros molina:** eso no como todo regalado,

**Laura Culma:** no sé.

**daniel Mateo ballesteros molina:** todo cual fierona.

**Laura Culma:** Pues no sé.

**daniel Mateo ballesteros molina:** Esto es lo que hay. Sírvase y perdón poquito.

**Laura Culma:** Pues a mí me gustó mucho cómo quedó, pero quién sabe Elio que diga. Tal vez Elio diga, "Qué basura. Quiero más imágenes. No sé, o sea, también preguntarle eso como e respecto a la reunión anterior. Es que igual la verdad el como la presentación de la vez pasada, esos mocups y como estaba de verde estaba horrible, horrible. Pero pues sí, capaz dice que quiere algo más o de más.

  
  

### **01:14:31**

  

**Laura Culma:** Igual lo que hablamos, Alejo de que si pide mucho como, "Ey, calma, calma un poco.

**Alejandro Nuñez:** Sí, sí. Listo, listo.

**Laura Culma:** Mhm.

**Alejandro Nuñez:** Gracias.

**Carlos Alberto Barriga Gamez:** Voy a subir rápidamente a una cosa que me faltaba y que creo que es bueno que todos lo hagamos eh cuando seamos pro dejar las actas de reunión eh con este señor. Voy a subir las que tenemos que sería la de Mateo y la mía, las actas de reunión con clientes en este drive para que en debido caso pues sepamos a qué nos comprometimos en la anterior reunión y pues llegar con eso.

**Laura Culma:** Super De acuerdo.

**Carlos Alberto Barriga Gamez:** En teoría pues de la anterior reunión era pues las tareas para este sprint. Bueno, está el compromiso de lo de añadirle eso de de eso del idioma,

**daniel Mateo ballesteros molina:** Disculpen,

**Carlos Alberto Barriga Gamez:** pero pues no sé cuándo lo vamos a implementar y No me acuerdo

**daniel Mateo ballesteros molina:** ¿quién tiene el microservicio 06?

**Carlos Alberto Barriga Gamez:** quién.

**daniel Mateo ballesteros molina:** Disculpen. El servicio 06.

  
  

### **01:15:54**

  

**Laura Culma:** Eh,

**daniel Mateo ballesteros molina:** Qué horror.

**Laura Culma:** creo que Carlos,

**Alejandro Nuñez:** Creo que es Carlos o yo creo.

**Laura Culma:** estoy viendo la lista y en la lista que había enviado,

**Carlos Alberto Barriga Gamez:** Pero

**Laura Culma:** Alejo tiene 7, nu y cree, pero no sé si habrá cambiado por lo que alguno de ustedes dijo Ok.

**Alejandro Nuñez:** No hay.

**Carlos Alberto Barriga Gamez:** no

**Alejandro Nuñez:** Sí, hay uno más. Es que creo que hay uno más que quedó colgando y creo que será el seis y creo que yo lo Sí, sí, si es si es el mío.

**Carlos Alberto Barriga Gamez:** que lo cogió Alejandro,

**Alejandro Nuñez:** Sí.

**Carlos Alberto Barriga Gamez:** Pero,

**daniel Mateo ballesteros molina:** E entonces,

**Carlos Alberto Barriga Gamez:** o sea, está hablando de la asignación de ahora en adelante,

**daniel Mateo ballesteros molina:** Alejandro,

**Carlos Alberto Barriga Gamez:** ¿sí? No de lo de la semana pasada.

**daniel Mateo ballesteros molina:** sí, exacto. Tengo una tarea que involucra ese microservicio. Problema si le meto mano.

**Alejandro Nuñez:** No, no, no hay problema.

  
  

### **01:16:34**

  

**Laura Culma:** Creo que nadie tendría problemas, ¿sabes?

**Carlos Alberto Barriga Gamez:** que Claud le meta mano todo y ya cabe y ya

**Laura Culma:** Sí, que Mateo haga todo. Molest que el amigo de Mateo,

**Carlos Alberto Barriga Gamez:** que Claud haga todo y ya mentira.

**Laura Culma:** que es muy amable haga todo, por favor.

**daniel Mateo ballesteros molina:** El padrino de mis hijos. Padrino de mis hijos no se van a estar metiendo aquí. Padre,

**Carlos Alberto Barriga Gamez:** El parcelo.

**daniel Mateo ballesteros molina:** espera, yo voy a terminar. ¿Me esperas? Vamos. ¿A dónde vas? ¿Me esperas? Y vamos. Eh, bueno, vámonos así entonces. ¿Algo más?

**Laura Culma:** Bueno,

**Alejandro Nuñez:** Muy bien.

**Laura Culma:** por mi parte no descansen herman có

**Carlos Alberto Barriga Gamez:** ¿Cómo definimos qué se iba a hacer la reunión de mañana? Básicamente

**Alejandro Nuñez:** Pues sería como preguntarlo del código WhatsApp, como hablar sobre eso,

**Carlos Alberto Barriga Gamez:** eso toca anotarlo.

  
  

### **01:17:31**

  

**Alejandro Nuñez:** eh mostrar el programa con sí, con inicio de registro, inicio de sesión, registro, acciones reales, dar eh como el perfil, los datos, los intereses, que si pues uno desmarca se guarda y la parte que pues voy a hacer que es la detalleacción y presentar el vídeo pues de la hora del trabajo pues dinámico. Sin embargo, pues también las preguntas que dijo Mateo, ¿cuáles les parecen como interesantes para hacer?

**Laura Culma:** Oye,

**Alejandro Nuñez:** ¿Todas o?

**Laura Culma:** pero el video, pero no le muestres Yeah. video. Muéstrale la página porque el video es lo mismo que

**Carlos Alberto Barriga Gamez:** Es que el dinamismo lo que se refiere, él se refería era básicamente que algo se moviera, o sea, como lo que sí que aparece al inicio como que se mueven unas cositas como las eso de las acciones,

**Laura Culma:** sí apagse.

**Alejandro Nuñez:** Ah, ah,

**Carlos Alberto Barriga Gamez:** pero igual eso se ve en en ¿qué?

**Alejandro Nuñez:** okay, okay,

**Carlos Alberto Barriga Gamez:** en no era como eso se ve en la

**Laura Culma:** Apenas abres acudí se ve.

**Alejandro Nuñez:** ah, dale, dale, dale.

  
  

### **01:18:21**

  

**Carlos Alberto Barriga Gamez:** página breves.

**Alejandro Nuñez:** Listo, listo.

**Laura Culma:** Sí,

**Alejandro Nuñez:** Yo le le nombro.

**Laura Culma:** sí,

**Alejandro Nuñez:** Listo.

**Laura Culma:** sí.

**Carlos Alberto Barriga Gamez:** Entonces sería eso.

**Laura Culma:** ¿Cómo recibimos tus eh sugerencias de la página eh y hicimos esto, si te pareció o si no te parece así, pero pues eso ya como tal ya está ya está en la página, no le muestres

**Alejandro Nuñez:** Ah, okay, okay, okay.

**Carlos Alberto Barriga Gamez:** Ando creando un documento en el Drive que sería preguntas. Reunión tres. Reunión tres. Tres con cliente.

**Alejandro Nuñez:** Y pues creo que

**Carlos Alberto Barriga Gamez:** Y no sé si usted quiera poner las que mencioné ahorita porque se me olvidaron.

**Alejandro Nuñez:** sí, ya coloco como más o menos el orden y con las preguntas que mandó Mateo, ¿cuáles les parecen como interesantes de hacer o ninguna o todas? Porque digamos la parte del del de la comisión pues esa la respondió Carlos, entonces no sé cuáles de esas les parece interesante preguntar o no sé.

**Carlos Alberto Barriga Gamez:** La primera no la entiendo, la verdad.

  
  

### **01:19:27**

  

**Carlos Alberto Barriga Gamez:** Reémoslas todos ratito.

**Alejandro Nuñez:** 22 preguntas.

**Carlos Alberto Barriga Gamez:** ¿Qué pasa la Ah, yo estaba viendo la imagen?

**Alejandro Nuñez:** Ya estoy viendo.

**daniel Mateo ballesteros molina:** Creo que esa pregunta de quién se queda con la BPS, si el mantenimiento lo subimos nosotros o ellos es importante.

**Alejandro Nuñez:** Okay,

**daniel Mateo ballesteros molina:** Cuatro no se puede hacer.

**Alejandro Nuñez:** claramente

**daniel Mateo ballesteros molina:** A Claude le quedó como rayando mal lo de los cuatro decimales.

**Alejandro Nuñez:** sí.

**daniel Mateo ballesteros molina:** Esas cinco no se puede hacer.

**Carlos Alberto Barriga Gamez:** la primera alcance y entrega.

**daniel Mateo ballesteros molina:** La seis ya está resuelta.

**Carlos Alberto Barriga Gamez:** No sé, no sé si eso se lo dejamos hablar a él, porque finalmente nosotros fuimos los que presentamos como ese cronograma. Entonces, no sé,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** los cuatro décimales Yeah. para que qué le dijo él que

**daniel Mateo ballesteros molina:** Eso es de cuánto dinero, o sea, el dinero, ¿cómo lo tenemos que tratar?

**Carlos Alberto Barriga Gamez:** sí, porque no tiene nada que ver con las acciones.

  
  

### **01:21:12**

  

**Carlos Alberto Barriga Gamez:** No puedo comprar o sí, bueno, no, no creo que no puedoar comprar 0.2 de acción. Bueno, en otras, en teoría eso sí se puede hacer. H

**daniel Mateo ballesteros molina:** con este le sigue rayando que chuchas es el premium. que en la demo que buen que acciones y sectores se expresan. Sí, creo que la 12 es importante. La 13 es importante.

**Carlos Alberto Barriga Gamez:** Es cos es una m\*\*\*\*\*.

**daniel Mateo ballesteros molina:** 14 es importante. El 15. El 15. 4 minutitos. El 16, el 17. El 18, el 19, el 20. el 21 y el 22. Yo creo que estas son las preguntas que podemos hacer.

**Alejandro Nuñez:** Ok. Yeah. Y aparte esa sería la de la del código de WhatsApp, pues que tu lo como que no se puede utilizar y si eso no que si acepta pues que los códigos se van mediante correo, ¿correcto?

  
  

### **01:24:10**

  

**daniel Mateo ballesteros molina:** Correo y Telegram.

**Alejandro Nuñez:** Correo y Telegram. Okay.

**Carlos Alberto Barriga Gamez:** Telegram, ¿cómo lo piensas eso hacer parte?

**daniel Mateo ballesteros molina:** Es como muy breve. Uno le ser un bot, te entrega una piqui y lo conectas con Python y

**Alejandro Nuñez:** Si es que Telegram es como más accesible porque pues es como más,

**Carlos Alberto Barriga Gamez:** Okay.

**Alejandro Nuñez:** sin embargo, ahí como que el problema es que los clientes tengan Telegram, ¿no? Porque pues no todas las personas tienen Telegram.

**daniel Mateo ballesteros molina:** c\*\*\*\*\*.

**Carlos Alberto Barriga Gamez:** Sí.

**Alejandro Nuñez:** Listo.

**Carlos Alberto Barriga Gamez:** correo.

**Alejandro Nuñez:** Entonces yo le pregunto eso. ¿Hay algo más? digamos, ¿no? Yo creo que ahí estaría todo, la verdad. Eh, una pregunta, ¿en qué parte uno dice como los entregables para la próxima reunión serían tales y tales? Tipo, como los acuerdos. ¿Ustedes cómo hicieron eso? ¿Cómo le preguntaron? ¿Cómo qué quedaba para la siguiente reunión?

**Carlos Alberto Barriga Gamez:** Yo leí eso al final, parce, pues toca tener mucho cuidado con el tiempo, aunque yo como tal no leí al final los acuerdos, sino solamente leí que básicamente acordábamos que yo le enviaba el acta de Constitución de nuevo y las dos actas de las reuniones para que las firmara y ya.

  
  

### **01:25:16**

  

**Carlos Alberto Barriga Gamez:** Pero al inicio me pues leí que el cronograma era tal y básicamente para cada semana estos eran los entregables, pero pues si quiere lo del compromiso, pues iniciar básicamente con los compromisos a los que ya nos comprometimos la semana pasada y

**daniel Mateo ballesteros molina:** J.

**Carlos Alberto Barriga Gamez:** que se están mostrando mañana y pues ya al final serían los compromisos de la siguiente semana, que sería ver pues a si nos vamos a comprometer con esas tareas que aparecen ahí en en ese cronograma que es esto.

**Alejandro Nuñez:** ¿Cuáles son?

**daniel Mateo ballesteros molina:** Es que este sprint se viene doble,

**Carlos Alberto Barriga Gamez:** Eso es compromiso.

**Alejandro Nuñez:** Así como para

**daniel Mateo ballesteros molina:** No.

**Carlos Alberto Barriga Gamez:** Ya les mando. Bueno, eso es lo del cronograma del cronograma de la Constitución.

**Alejandro Nuñez:** relargo,

**daniel Mateo ballesteros molina:** 2 de noviembre y nosotros le presentamos eso de seman y limit con previsualización de comisión ejecución parcial portafolio y saldo. Está redifícil.

**Carlos Alberto Barriga Gamez:** No,

**daniel Mateo ballesteros molina:** Y este le pesado a Laura.

**Carlos Alberto Barriga Gamez:** y nosotros enviamos esa acta de Constitución así.

  
  

### **01:26:38**

  

**Carlos Alberto Barriga Gamez:** Bueno, o sea, él igual no ha no ha no Ah.

**daniel Mateo ballesteros molina:** Laura, ¿qué en qué es que está avanzando el pron?

**Laura Culma:** Y nada más estoy agregando HTML de inversionista un poco, algunos mocups de inversionista lo estoy agregando.

**daniel Mateo ballesteros molina:** Ah, pero no funcionalidad.

**Laura Culma:** No, no funcionalidades por ahora. Bueno, y mirando lo de lo que mencioné antes del estado de las inversiones, pero no nada de funcionalidad. Yeah.

**daniel Mateo ballesteros molina:** Ya una grosería que diga bueno pues creo que así quedamos, ¿cierto? Yeah.

**Alejandro Nuñez:** Sí, Pues sí, así quedamos.

**Carlos Alberto Barriga Gamez:** se supone, bueno, en ese sentido, los compromisos de la siguiente reunión con él, eso se le va a mencionar lo que aparece ahí, o sea,

**Alejandro Nuñez:** Eh,

**Carlos Alberto Barriga Gamez:** Ah,

**Alejandro Nuñez:** pues de mi parte yo creo que es mejor no mencionarlo. Toca esperar a que alcanzamos de eso y ya. Eso es lo que yo pienso, porque pues la verdad sí es mucho.

**Carlos Alberto Barriga Gamez:** vale. Pues igual en cualquier caso e pues si quiera al final ya como para el error le puede decir que básicamente tendrá en cuenta las recomendaciones que le haga y que serían los compromisos y e y el envío del acta del con de reunión. Y ya con eso yo creo que cierra.

**Alejandro Nuñez:** Listo.

**Carlos Alberto Barriga Gamez:** Pero que así quedamos,

**Alejandro Nuñez:** Y así quedamos entonces algo. cualquier cosa, Laura, puedes colocar el logo como PNG, o sea,

**Laura Culma:** Sí,

**Alejandro Nuñez:** como fondo transparente.

**Laura Culma:** sí, como te expen. Dale, pues.

**daniel Mateo ballesteros molina:** Y lo otro es que coloques el Fabicon, que es como el icono que se angular todo maluquito.

**Laura Culma:** Eh, ¿cómo así? ¿Cómo así? Ah,

**daniel Mateo ballesteros molina:** Si quieres investiga un poco cómo se hace

**Laura Culma:** en el Okay. En que aparezca en la pestañ.

**Alejandro Nuñez:** Bien, el de Exacto. La pestaña. Así.

**Laura Culma:** Okay.

**Alejandro Nuñez:** Listo.

**daniel Mateo ballesteros molina:** y quedamos así,

**Alejandro Nuñez:** Entonces así nos nos quedamos.

**daniel Mateo ballesteros molina:** ¿cierto?

**Alejandro Nuñez:** Sí, así nos quedamos.

**Laura Culma:** Bueno,

**daniel Mateo ballesteros molina:** Bueno,

**Laura Culma:** chao, chicos. Voilà.

**Carlos Alberto Barriga Gamez:** Co? Yeah.

  
  

### **La transcripción finalizó después de 01:29:07**

  

*Esta transcripción editable se generó por computadora y puede contener errores. Los usuarios también pueden cambiar el texto después de que se
