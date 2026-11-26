# **📝 Las notas**  

 nov 3, 2026

## **Reunión del 2 nov 2026 a las 19:03 GMT-05:00**

Registros de la reunión [Transcripción](https://docs.google.com/document/d/19b1VhfbtQFNYTgAbTBYcac_V1U4T-J9-yeNliwGbwDw/edit?usp=drive_web&tab=t.dqsvra85av5e) 

  
  

### **Resumen**

Revisión de planes con incorporación de tareas y análisis de mensajería  
  
**Planificación y tareas de Jira**  
Revisión del plan de pruebas en Prisma. Incorporación de actividades faltantes al tablero de Jira.  
  
**Mensajería y microservicios**  
Evaluación de la API de WhatsApp y alternativas. Detalle de avances en el microservicio 1.  
  
**Infraestructura y próximos pasos**  
Verificación de acceso a Infisical. Validación de tareas completadas por el Scrum Master.

  
  

### **Decisiones**

## **Acordada**

  - **Inclusión de colecciones de Postman en pruebas de integración** Se estableció incluir colecciones de Postman por cada microservicio dentro de la estrategia de pruebas de integración.
  - **Adición de frontend y pruebas en Jira** Se acordó conservar la estructura actual de Jira incorporando únicamente las actividades de frontend y pruebas faltantes.
  - **Uso del correo electrónico para notificaciones y verificación** Se estableció utilizar el correo electrónico como método principal para notificaciones y verificación de usuarios.
  - **Aplazamiento de la presentación del entregable** Se acordó aplazar la presentación del entregable del proyecto para la próxima semana en lugar de la actual.

  
  

### **Próximos pasos**

  - \[Carlos Alberto Barriga Gamez\] {Añadir pruebas Postman}: {Incluir colecciones de pruebas para los endpoints de cada microservicio en la estrategia de integración.}
  - \[El grupo\] {Actualizar tareas Jira}: {Extender y detallar la descripción de las tareas asignadas en Jira para cada integrante.}
  - \[Carlos Alberto Barriga Gamez\] {Incorporar nuevas tareas}: {Añadir al tablero de Jira las actividades de infraestructura, frontend y pruebas identificadas en la propuesta de la Inteligencia Artificial.}
  - \[Alejandro Nuñez\] {Informar limitaciones cliente}: {Explicar al cliente la imposibilidad de usar WhatsApp para mensajes de verificación y proponer la alternativa del asistente virtual.}
  - \[Alejandro Nuñez\] {Aceptar invitación Infisical}: {Aceptar formalmente la invitación a la organización de Infisical para gestionar secretos.}
  - \[Carlos Alberto Barriga Gamez\] {Verificar tareas finalizadas}: {Validar en el tablero de Jira que las tareas marcadas como completadas cumplan con los requisitos establecidos.}

  
  

### **Detalles**

**Revisión del Plan de Pruebas y Plan de Trabajo**: Se discutió la ubicación y el contenido del documento del plan de pruebas, generando un debate sobre si usar el compartido en el chat o el ubicado en Prisma. Carlos Alberto Barriga Gamez indicó que el documento correcto está en Prisma y realizó observaciones sobre las estrategias de integración. Alejandro Nuñez propuso agregar colecciones de pruebas de Postman para cada microservicio. daniel Mateo ballesteros molina aclaró que la integración comprende el backend, la base de datos, la caché y el encolador. Laura Culma sugirió conservar la estructura actual de Jira con modificaciones mínimas. Como consenso, se acordó revisar el documento en Prisma, integrar las subtareas de frontend y pruebas, y actualizar las descripciones en Jira tomando como base la propuesta enviada por Alejandro Nuñez.

-----

**Incorporación de Tareas de la Inteligencia Artificial al Tablero de Jira**: Se abordó el problema de las actividades faltantes en el tablero de Jira en comparación con la lista generada por la inteligencia artificial (Claude), bajo la preocupación por los plazos ajustados. daniel Mateo ballesteros molina advirtió que el cronograma es complejo y requiere laborar dos fines de semana, destacando que la distribución de tareas de la herramienta es de utilidad. Carlos Alberto Barriga Gamez propuso incorporar las actividades omitidas al Jira. daniel Mateo ballesteros molina enumeró las tareas ausentes, tales como infraestructura, cotizaciones de base de datos para el microservicio 3 (órdenes), escalamiento horizontal de RabbitMQ, estado de órdenes, notificaciones en tiempo real, planes, checkout, suscripciones desde el frontend, tubería de registros (logs), pruebas de extremo a extremo, plantillas de alertas, lista de vigilancia (watchlist), control de horarios, reportes CSV y paneles de estado. Se acordó que el Scrum Master añadirá dichas tareas faltantes a Jira.

-----

**Investigación sobre la API de WhatsApp y Alternativas de Mensajería**: Laura Culma presentó los resultados de su investigación sobre el envío de mensajes de texto y códigos de verificación, señalando que la API oficial de Meta opera como contestador automático, cobra por mensajes iniciados por el sistema, requiere tarjeta de crédito y limita las respuestas a un número reducido de contactos. Como alternativas, Laura Culma propuso implementar un asistente virtual en WhatsApp para orientación básica con derivación a correo electrónico o utilizar un bot de Telegram, el cual es gratuito. daniel Mateo ballesteros molina indicó que los mensajes SMS comerciales implican costos fijos sin opciones gratuitas, por lo que se relegaron al registro histórico. Como consenso, los participantes decidieron mantener la confirmación por correo electrónico, pedir a Alejandro Nuñez que proponga el asistente virtual a Elio, y contemplar Telegram como última opción.

-----

**Avances en el Microservicio 01**: daniel Mateo ballesteros molina detalló los avances realizados en el microservicio 01, el cual incluye creación de excepciones, autenticación multifactor con envío por correo desde el microservicio 08/05/08, incorporación de "refresh token", cierre de sesión (logout), manejo de cabeceras en lugar de cookies, actualización de versión de sesión, limitación de sesiones con caché, endpoint para reenvío de multifactor de autenticación, limitador de intentos fallidos, sistema de registros (logs), autenticación de identidad ("quién soy"), recuperación y restablecimiento de contraseña. Adicionalmente, se incluyó la gestión de usuarios (sección personal, intereses, preferencias, notificaciones, visualizaciones y operaciones) y un sistema administrativo para visualización de usuarios, actualización de información y modificación de roles. Asimismo, se agregaron reglas para inversionistas y comisionistas con certificados, eventos en RabbitMQ (usuario restringido, levantamiento de restricciones, suscripción activa o cancelada, cuenta broker creada), migraciones SQL y carga de secretos en Infisical.

-----

**Acceso a Infisical y Estado de Tareas de Infraestructura**: Se revisó el acceso a la plataforma de gestión de secretos Infisical y las dependencias entre tareas técnicas. Laura Culma confirmó la recepción del enlace de Infisical. Carlos Alberto Barriga Gamez verificó los proyectos y el entorno de desarrollo de acciones, señalando que Alejandro Nuñez tenía pendiente aceptar la invitación. Carlos Alberto Barriga Gamez informó haber completado la tarea S30 sobre la estructura Outbox e Inbox que modifica infraestructura 04 y el microservicio 5, y consultó sobre dependencias con el microservicio 2. daniel Mateo ballesteros molina explicó que la tarea pendiente abarca los puntos de mercado, estados y acciones del microservicio 2, el cual monitorea constantemente a Alpaca y sirve como fuente de verdad. Carlos Alberto Barriga Gamez identificó la tarea S304 completada como punto de partida para su trabajo.

-----

**Avances Generales de Laura Culma y Alejandro Nuñez**: Laura Culma informó que avanzó en las mejoras de la interfaz de usuario y que tiene pendiente realizar correcciones en un documento. Alejandro Nuñez indicó que finalizó su parte correspondiente en el microservicio 6 o 5 sobre la creación automática de cuentas en Alpaca, quedando pendiente la incorporación de la clave API (API key), y concluyó las tareas de datos de mercado del microservicio 3.

-----

**Planificación de la Próxima Reunión y Cierre de Actividades**: Carlos Alberto Barriga Gamez planteó dudas sobre la fecha y el contenido de la próxima presentación ante Elio, debido a que el entregable semanal requería el funcionamiento completo del mercado y esto aún no se ha verificado. daniel Mateo ballesteros molina y Alejandro Nuñez coincidieron en que no es factible realizar dicha presentación en la semana en curso y estiman que se llevará a cabo la semana siguiente. Como decisión final, se estableció que Carlos Alberto Barriga Gamez, en calidad de Scrum Master para la semana, se encargará de validar que las tareas completadas pasen a estado verificado.

  
  

*Revisa las notas de Gemini para asegurarte de que sean precisas.* [*Obtén sugerencias y descubre cómo Gemini toma notas*](https://support.google.com/meet/answer/14754931)

*Cómo es la calidad de* ***estas notas específicas?*** [*Responde una breve encuesta*](https://google.qualtrics.com/jfe/form/SV_5bXzKQfylMIhSXc?confid=Fk6blAE6HeZjHFpIKP56DxIYOBEQAjIGCIoCIAAYAQg&detailLevel=standard&hasImages=False&entryPoint=footerMain&isGoogler=False&lang=es-US) *para darnos tu opinión; por ejemplo, cuán útiles te resultaron las notas.****  
***

# **📖 Transcripción***  
*

 nov 3, 2026

## **Reunión del 2 nov 2026 a las 19:03 GMT-05:00 - Transcripción**

### **00:00:00**

  

**Alejandro Nuñez:** embargo, pues también la propuesta de Laura estaría bien. Sin embargo, a lo que ya está en el gira falta lo del fronten, la asignación del fronden por cada uno y también faltaría la parte de pruebas. Entonces, pues no sabría. Entonces, ahí sería como dejar lo que ya está, pero para añadir lo de fronten y lo de pruebas.

**daniel Mateo ballesteros molina:** Ya vamos entonces despacito. Empecemos por plan de pruebas. Tenemos luz verde para presentar el documento que está en el chat.

**Laura Culma:** No el documental que está en el chat,

**Carlos Alberto Barriga Gamez:** Pues es exactamente en

**Laura Culma:** sino el que está en Prisma.

**Carlos Alberto Barriga Gamez:** prisma. Pues creo que está bien. Únicamente tenía como una pris una cosita, no sé si espérenme rápido si modificarlo algo. Esa parte de integración. Espérenme, ya se los comparto rápido. Plan prueba. Sí, descarguélo esa parte aquí en integración.

  
  

### **00:01:10**

  

**Carlos Alberto Barriga Gamez:** No sé si deberíamos eh

**Laura Culma:** Igual no sé si ese plan de pruebas se lo pida por, o sea, el Mulle que creería que sí porque fue más como una tarea.

**Carlos Alberto Barriga Gamez:** probablemente y pues en definitiva este

**daniel Mateo ballesteros molina:** Sí. Mm.

**Laura Culma:** Yeah.

**Carlos Alberto Barriga Gamez:** en esa parte estrategias de prueba aparecen integración, servicios con su base de datos, raid rub reales. Eh, lo dejamos así. Y bueno, aquí menciona como con taste containers en el pipeline. ¿Lo dejamos así o mencionamos algo de Postman?

**Alejandro Nuñez:** Pues yo creo que sería pertinente colocar algo de Postman que por cada microservicio pues sería como una colección de pruebas de los points.

**Carlos Alberto Barriga Gamez:** algo de po que en ese sentido pues que como son de integración.

**Alejandro Nuñez:** M.

**daniel Mateo ballesteros molina:** Pero sí, exacto, ¿no? O sea, la integración es back, base de datos, caché y encolador. Esa es la integración.

**Carlos Alberto Barriga Gamez:** Okay. Por cada microservicio,

  
  

### **00:02:15**

  

**daniel Mateo ballesteros molina:** Por eso postman se hace suele hacer

**Carlos Alberto Barriga Gamez:** creo que el resto ya bueno, eso por ese lado me parece que está bien. Igual si le quieren pegar una revisada,

**daniel Mateo ballesteros molina:** ya.

**Carlos Alberto Barriga Gamez:** creo que ya se eliminaron las cosas que no no que no correspondían. Ya sería eh ver con respecto a este plan de trabajo que envió Alejandro, que entiendo que igual incluye esa parte la asignación de del fronten por cada integrante, ¿verdad? Sí. de los servici el vídeos.

**Alejandro Nuñez:** Sí, sí, exacto. Y faltaría lo de pruebas y ya pues entonces no sé si les parezca eso.

**Laura Culma:** Sí, pip.

**Carlos Alberto Barriga Gamez:** Básicamente sería que cada uno pues revisara, pero sí me parece una buena opción. Yo creo que ya sí, ¿no? Yo creo que con este ese plan de trabajo, el que envió el cloud que envió Alejandro, eh sí, de pronto faltaría lo que dice pruebas como para que quede incluido también como tareas y si algo ya con eso básicamente modificar las tareas que están en el Jiran y ya cada uno sabría qué tareas tiene que hacer por su microservicio y todo y obviamente ya las tareas de gira en el sentido pues extenderlas, o sea, hacer como inscripción opción larga que se hizo por cada tarea que Mateo hizo

  
  

### **00:03:50**

  

**Carlos Alberto Barriga Gamez:** con con Ia de la tarea y por dentro como cómo se debe hacer más claramente y y ya como para ya tener algo claro.

**Alejandro Nuñez:** Okay. Pero una pregunta es que Laura está diciendo que nos quedáramos con lo que con lo que ya estaba. Yo pensaba que si nos íbamos si nos íbamos a a ir por esa, entonces pues al fin con que nos quedamos porque

**daniel Mateo ballesteros molina:** No, no entendí. Disculpa.

**Alejandro Nuñez:** pues es que Laura había dicho que nos quedáramos con lo que está en el girira, o sea, con las tareas que ya está en el gira y entonces pues que quedaba mejor y yo también, o sea, pues como para no modificar tanto, yo estaría de acuerdo, sino que yo dije que pues añadirlo de prueba de fronten y ya quedaría. Pero pues entonces no entiendo por qué pues eh Carlos dice que nos vayamos con con lo que yo coloqué y eso.

**daniel Mateo ballesteros molina:** No, lo que yo tengo en la cabeza es que la IA alucinó bastante y nos tiene poquita fe.

  
  

### **00:04:41**

  

**daniel Mateo ballesteros molina:** Eh, y la verdad es que sí es para tenernos poquita fe. Eh, no proyecta que se complete el proyecto, los tiempos están incómodos, están complejos, toca meter dos pines de semana. Hm. Algo que sí es valioso y que creo que sí es lo que vamos a aprovechar de de lo que hizo Clude es la distribución de tareas. Esa distribución de tareas ya está en el gira. Ah, o sea, si uno entra como que puede ver sus el responsable de cada tarea, ¿no? Al final nunca investigué cómo se cómo se qué cómo se ha asignado responsables a la misma tarea. Pero eso.

**Carlos Alberto Barriga Gamez:** Creo que es con subtarea, o sea, dentro de la tarea es poniendo subtareas y y me parece que ya se ponen responsables. Pero bueno, sabes que yo decía eh pasar ese eso que está en cloud, o sea, lo que envió Alejandro, ampliar las tareas que están ahí de pronto al gira, o sea, llevarlas esas tareas al gira, por lo que eh incluye también cosas como eso del frontend, como las tareas que debería tener cada uno en el frontend, porque como tal mentira no aparece nada de eso del frontend.

  
  

### **00:05:51**

  

**Carlos Alberto Barriga Gamez:** Eh, sí, no sé. O sea, más que nada era por lo que dependiendo, o sea, dependiendo de la división de los microservicios como que aparecieran algunas tareas nuevas, o sea,

**daniel Mateo ballesteros molina:** Okay.

**Carlos Alberto Barriga Gamez:** en eso que envió Alejandro. Entonces, pues como para ponerlas y ya actualizar el todo con respecto a eso, pero pues no sé qué opines usted en ese sentido, porque entonces no sabría pues a quién a qué creerle, si a ese tablero que hizo Alejandro o al Gira, teniendo en cuenta que pues el Gira de momento no tiene esas actividades de del frontend.

**Alejandro Nuñez:** Pues por eso yo lo que estaría de acuerdo es con dejar como está, colocar las actividades del fron añadirlas, añadirlo de pruebas y ya diría yo que sería lo único.

**Laura Culma:** De acuerdo.

**Alejandro Nuñez:** Y ya eso sería como todo lo que faltaría así.

**daniel Mateo ballesteros molina:** Entre las tareas que no está, el la versión de Cloud reconoce todo el tema de infraestructura como una serie de tareas, varias tareas, hm algunos temas de unas cotizaciones en la base de datos cuatro con el MS03, que creo que eso es órdenes.

  
  

### **00:07:14**

  

**daniel Mateo ballesteros molina:** un tema de escalamiento horizontal de del Rabbit MQ. Ah, esto sí es importante y me parece incómodo que no esté, que es lo del estado de las órdenes, saldo, notificación en tiempo real. M planes, checkout, suscripción desde el fronen, esqueleto de la tubería de los locks para Pearl.

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** Ese es mío. Ay, no, este es de Carlos. Eh, pruebas de punta a punta, plantillas y envío de alerta disparada, watchlist y alertas, SLITP para el microservicio 2 y cu, que es lo de administración de horarios y órdenes en revisión, ¿no? Ah, el reporte en un CSV, dashboard para la junta. Ah, panel de estado de la tubería y alarmas. Elegir comisión comisionista y propuesta. Eh, firma del comisionista. Estado de operaciones restringidas. Esas son las tareas que estaban en el cloud, que no estaban en el girira.

**Alejandro Nuñez:** Okay, pues yo propongo que eso pues como que el Scrom Master como que añada eso al Gira y ya pues diría que ya todo estaría bien.

  
  

### **00:08:24**

  

**Alejandro Nuñez:** Solo faltaría lo que acaba de mencionar Mateo, lo del fronten y también lo del lo de pruebas ya sería eso, pero pues prácticamente ya está todo.

**Laura Culma:** De acuerdo. Chicos, quería comentarles algo. E recuerdan que yo tenía como una actividad respecto a los mensajes de WhatsApp y demás.

**Alejandro Nuñez:** Ah, sí,

**daniel Mateo ballesteros molina:** Yeah.

**Laura Culma:** Pues bueno,

**Alejandro Nuñez:** sí.

**Laura Culma:** eh mi tarea era investigar respecto a eso. Eh, en resumidas cuentas, yo no encontré ningún, o sea, ning algo como Tulo que nos ayudara a enviar los mensajes. Vi que lo que más recomendaban era WhatsApp API, que literal hay una API de WhatsApp que envía esos mensajes. ¿Qué pasa? Esos mensajes o sea pueden enviarse 200 y púntales mensajes gratis e al día. Pero eh si uno les, o sea, si uno primero escribe, me explico, si yo primero le escribo al número como hola, él responde automáticamente, pero porque yo escribí más no envía más no envía mensajes así de por si de por sí como de este es tu código de verificación, ¿no?

  
  

### **00:09:41**

  

**Alejandro Nuñez:** O sea,

**Laura Culma:** Uno tiene que meter la Dime.

**Alejandro Nuñez:** que es como que sería como un contestador automático. Es lo que yo Ah.

**Laura Culma:** Exacto. O sea,

**Alejandro Nuñez:** Ah.

**Laura Culma:** si eso API de WhatsApp que es literal de WhatsApp de meta, la usan para más que todo contestador, pero no para enviar los códigos de verificación porque para que uno inicie la conversación tienes que poner la tarjeta y o sea sé que cobran como centavos por cada mensaje que envías, pero igual pues es paga. Eh, vi otra que si ya la había mencionado Mateo que era de Telegram, esa si es gratis, no hé más en esa, la verdad, porque yo dije, "No, pues voy a buscar algo que voy a buscar que después de WhatsApp, pero pues eso fue lo que encontré básicamente.

**Alejandro Nuñez:** Okay.

**Laura Culma:** Entonces,

**Alejandro Nuñez:** De casualidad no jugaste con mensaje de texto.

**Laura Culma:** no sé, e no no con texto, la verdad no miré,

**daniel Mateo ballesteros molina:** Pero también le pedimos que no investigara porque yo hice la investigación, ¿no?

  
  

### **00:10:48**

  

**daniel Mateo ballesteros molina:** SMS,

**Alejandro Nuñez:** Ah.

**daniel Mateo ballesteros molina:** digamos, legalmente cobra, o sea, sea cual sea las condiciones,

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** no existe un SMS gratuito, ni de sbox, ni de prueba, ni absolutamente nada. Entonces, por eso se se relegó al backlog de Legacy.

**Laura Culma:** Eh, pero tenía una propuesta que podríamos decirle a Elio, que tal vez podríamos manejar algo como eso, como un contestador o como lo que hacen hoy en día de eh necesitas ayuda para orientarte, escríbenos a nuestro número de WhatsApp. Eh, a nuestro ayuda asistente de virtual. Creo que eso podría llegar a ser un poco más fácil y podría ser como te ofrecemos las ya que Mateo hizo igual la confirmación de correo, eh, ofrecerle como no no podemos enviarte los mensajes de texto de confirmación por WhatsApp, pero pues sí te podemos ofrecer un asistente virtual que te da la información básica, que tal vez los costos, eh, y así tal vez o si te da nuestro o si agregarle tal vez como si quieres, no sé, más información,

**Alejandro Nuñez:** Ok.

  
  

### **00:11:59**

  

**Laura Culma:** uno de nuestros asistentes te escribirá por correo y o alguna cosa así podría llegar a ser, porque si eso es básicamente como un contestador, si no envía alguien el primer mensaje al chat, no, no cobra. Tam.

**daniel Mateo ballesteros molina:** De acuerdo. Creo que es un drama. Digamos de que esa es una alternativa válida, pero yo me inclinaría más un poco más al bot de Telegram. Cúbrela el requerimiento, por lo menos discursivamente hablando. Te llegan notificaciones al celular, pero pero pues no tan cómodo. Igual contamos con que Elio tenga Telegram. Creo que esa debería ser la respuesta. No sé ustedes qué opinan.

**Laura Culma:** Yo opino por dejarlo full, ya como lo tenemos eh con el correo, yo diría con eso.

**Alejandro Nuñez:** Sí, ya.

**Carlos Alberto Barriga Gamez:** también. Sí.

**Alejandro Nuñez:** Yo también creo que por lo del correo pues estaría bien cómo hablarle. Igualmente pues no es que vaya a aceptar, ¿no?, sino que tal diga como no me buscan una forma o algo así.

  
  

### **00:13:03**

  

**Laura Culma:** Eh, pero yo creo que, o sea, sería bueno que Alejo le dijera eso y si te dice que no, ahí proponle lo del asistente virtual o algo así como para meterle algo o o si no

**Alejandro Nuñez:** Okay.

**Laura Culma:** en última sí sería lo de Telegram.

**Alejandro Nuñez:** Lo del Telegram.

**Laura Culma:** Ajá, exacto,

**Alejandro Nuñez:** Okay. Bueno, pues sí.

**Laura Culma:** porque ese sí lo miré y decía que era gratis y pues sí, Alejo, Alejo Mateo ya lo había revisado, pero sí, lastimosamente no encontré algo así que que lo hiciera y de hecho para los mensajes que daba gratis respondiendo, uno tenía que loguearse, o sea, si tendríamos que comprar nuestra SIM y para registrarlo porque solo daba como cinco a cinco números para responder nada más. Entonces, pues no,

**Alejandro Nuñez:** Ok.

**Laura Culma:** yo creo que sí, eso es un punto importante que le diga a Alejo, lo voy a anotar para que le digas a la en la reunión le coment eso. Ah, bueno, igual ya también le puedes ya mostrar como que hicimos la página, como él ya le había dicho, creo que era Carlos con más movimientos.

  
  

### **00:14:13**

  

**Laura Culma:** si le gustaría agregar algo más para igual yo trabajar en eso como si agregarle más cositas si quiere o así está bien por

**Alejandro Nuñez:** Okay,

**Laura Culma:** un y ya no sé si habrá algo más que hablar en la

**Alejandro Nuñez:** listo. Pues de mi parte creo que ya todo está claro, o sea, pues ya el plan de trabajo ya lo acordamos ya pues esto este tema de los mensajes también. Yo pues yo de mi parte ya le envié el correo, entonces esperar a ver cuándo si le da la gana hacer la reunión y ya pues creo que eso sería todo. No.

**daniel Mateo ballesteros molina:** Y por mi parte yo avancé con el microservicio 01 e ya está de una lita, Yeah. Mm, ya les digo exactamente qué tiene. Ah,

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** creación de excepción,

**Carlos Alberto Barriga Gamez:** M.

**daniel Mateo ballesteros molina:** multifactor de autenticación en verificación. Lo envía por correo a partir del microservicio 08 05 08 creo y lo envía por correo.

  
  

### **00:15:17**

  

**daniel Mateo ballesteros molina:** Ah, antes pues no le había incorporado todo el refresh token. Ya lo tiene el logout ya lo tiene. Ahorita estamos trabajando con headers, no con cookies. Mm. La versión de la sesión pues ya subió. Eh, se limitan sesiones con caché. Se agregue el point de reenviar multifactor de autenticación. Ah, coloqué un eh, ¿cómo llama esta cosa? Un un limitador de intentos fallidos para para eso. M para el sistema de log y demás. Ah, el sistema de out eh que es como quién soy y esas cosas. contraseña, recuperación, eh eh restablecer contraseña, em y poco más. Ah, de la parte de usuarios, la parte de mí, la parte de intereses, preferencias, eh pero notificaciones, visualizaciones y operaciones. Hm. Y en la parte de administración, pues agregué todo este sistema de de que los administradores pudieran ver los usuarios, pudieras pudieran ver uno concreto, actualizar información, pudieran modificarle roles y esto solo está para el rol de administrador.

  
  

### **00:16:26**

  

**daniel Mateo ballesteros molina:** Hm. Y algunos temas de unas reglitas por ahí de inversionista y comisionista con el certificado de comisionista. Ah, y y y agregué algunos eventos en el Rabit MQ, que son los de eh el usuario restringido y restricción levantada, que es como esto de la Blacklist y y parte más de de esta situación de una suscripción activa, cancelada. Ah, y la cuenta broker creada. Eso lo lanza a los diferentes microservicios, aunque ahorita están lanzando 403, creo, ¿no? Eso es una 415, que creo que es que no existe esa cosa. Hay un tema de un ciframiento. Por ahí se hicieron unas migraciones SQL, se cargaron arriba, hm, se cargaron los secretos al Inhysical. Me gustaría que me confirmaran si todos tienen acceso al inhysical. El make file tiene estructura de calidad, de integración y de gestión de URL. Y ya eso es todo lo que yo hice. No sé quién más quiere decir qué hizo, qué fallas tiene o qué limitaciones tiene.

  
  

### **00:17:42**

  

**daniel Mateo ballesteros molina:** Si no,

**Laura Culma:** Eh,

**daniel Mateo ballesteros molina:** cerramos acá. ¿Cierto?

**Laura Culma:** lo del link physical es el link que habías enviado el otro día, ¿verdad? Donde uno ve así como las apiquíis y demás.

**daniel Mateo ballesteros molina:** Justo así eso. M.

**Laura Culma:** Ok.

**Carlos Alberto Barriga Gamez:** Eh,

**Laura Culma:** Eh,

**Carlos Alberto Barriga Gamez:** con respecto a eso de infísical, perdón. Ah, bueno, en cuanto infisical no sé. Bueno, a mí me llegó la invitación y todo, pero me parece que después de entrar uno a la organización, no sé si me confirma si esas son las únicas que hay, tocaba darle como a al project y tocaba como eh unirse a esto. Creo que desarrollo acciones V. Y estas son, ¿me puede confirmar? Esas son como todas las las que hay de momento. O sea, bueno, es si es aquí o hay en otra sección algo más.

**daniel Mateo ballesteros molina:** Sí, no tengo más.

  
  

### **00:18:29**

  

**daniel Mateo ballesteros molina:** No, esas son todas.

**Carlos Alberto Barriga Gamez:** Okay, vale, vale, listo. Eh, sí, sí. Algo que pues sería que todos aceptáramos la invitación a eso, a lo del in physical. Creo que por ahí Alejandro, no sé, me pareció y creo que Alejandro no ha aceptado la

**Alejandro Nuñez:** Sí, yo estaba Sí, yo todavía no lo aceptado. Me toc.

**Carlos Alberto Barriga Gamez:** la invitación.

**Alejandro Nuñez:** Gracias, parce.

**Carlos Alberto Barriga Gamez:** breves, parce, e pues yo hice mi tarea, o sea, hice la tarea, la, o sea, les digo cuál era la S30, que era con como la estructura de Outbox e inbox y eso modificaba los repos. Eh, el creo que el cinco

**daniel Mateo ballesteros molina:** probablemente en física 05, infraestructura Per

**Carlos Alberto Barriga Gamez:** ese modificado el la infraestructura 04 y el microservicio 5, me parece. Y bueno, me toca desarrollar la otra la otra tarea, la que me falta. Eh, con respecto a eso, ah, bueno, no sé, Mateo Parse, en cuanto a eso, eh, qué dependencias pueda tener yo en esa otra tarea eh, con respecto a alguna que usted le de las perias que tenía usted, creo que A ver,

  
  

### **00:20:03**

  

**daniel Mateo ballesteros molina:** La verdad es que me un poco me quedó una tarea por hacer, pero sí.

**Carlos Alberto Barriga Gamez:** ¿cómo? ¿Cómo? Espérate

**daniel Mateo ballesteros molina:** Sí. No. ¿De qué tarea me hablas?

**Carlos Alberto Barriga Gamez:** esta S310

**daniel Mateo ballesteros molina:** ¿Y cuál era la pregunta? Qué pena. Yeah.

**Carlos Alberto Barriga Gamez:** porque me parece que tiene dependencias con la Tread. Bueno, después si algo le comento eso Bien.

**daniel Mateo ballesteros molina:** Sí, esa tarea es particularmente importante. Habla de los points de mercados, estados y acciones. Y es de el microservicio dos, que es el que tiene el el monitoreo constante a al PACA. Hm. Y el cho. es que él es una tarea particularmente importante porque es la fuente de verdad de todo lo que va a salir de aquí en adelante, las conexiones de mercado, las conexiones de cositas,

**Carlos Alberto Barriga Gamez:** S304 ya la encontré, parce, eh, no sé si esa la completó usted o bueno, según dice que ya está lista, que ya la hizo, pues que antes no aparecía, pero pues en ese sentido pues si ya está como lo que debo tener como punto de partida del del microservicio uno, me parece, entonces pues ya para empezar a hacer el mío,

  
  

### **00:21:37**

  

**daniel Mateo ballesteros molina:** Ok.

**Alejandro Nuñez:** Listo.

**Carlos Alberto Barriga Gamez:** bre, no sé los demás de avances o Yeah.

**Laura Culma:** Eh, no, chicos, yo los mis avances ya se los envié ahí, pues hice un poquito lo de la interfaz, mejorarla y ya por mi parte pues ahí me falta revisar, hacer unas correcciones en el documento que lo había hecho, pero hay como unos cambiecitos ahí, pero ya eso por mi parte. Tomal.

**Alejandro Nuñez:** Okay, de mi parte pues ya hice lo que me correspondía el microficio seis o cinco creo que era, que era como crear automáticamente la cuenta de alpaca. Lo único que me falta pues es colocarle la PQ y pues ya estaría solucionado ese esa tarea. Y también pues hoy era como algo de datos del mercado que era como del el microservicio número tres y pues ya también quedó finalizado. M.

**Carlos Alberto Barriga Gamez:** breves en no sé, digamos, a integración porque no sé qué se le va a presentar en la próxima reunión al man y que todo funcione o lo que sea o lo que sea que se les vaya a mostrar porque como entiendo que

  
  

### **00:22:56**

  

**daniel Mateo ballesteros molina:** Pero mañana hay reunión

**Carlos Alberto Barriga Gamez:** el entregable esta semana era como no no pues de momento no no creo que la haga

**Alejandro Nuñez:** No, no, no.

**Carlos Alberto Barriga Gamez:** Y pues tampoco ha definido cuándo es. Sí, tampoco dice a ser esta semana o no.

**daniel Mateo ballesteros molina:** y y yo creo que está que presentemos la otra semana.

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** Esta no no no.

**Alejandro Nuñez:** Y yo tampoco la veo tan factible que presentemos esta semana.

**Carlos Alberto Barriga Gamez:** pues sí, ojalá, pero pues ojalá no sea el juez, ¿no? Porque si no el entregarle, digamos, a semana era como que se viera lo de mercados completo y pues de momento eso no se ha verificado.

**Alejandro Nuñez:** No.

**Carlos Alberto Barriga Gamez:** O sea,

**daniel Mateo ballesteros molina:** Em,

**Carlos Alberto Barriga Gamez:** más que nada eso porque pues digamos interface tiene ya lo que hizo la obra y eso. No.

**daniel Mateo ballesteros molina:** okay. Yo creo que eso sería todo, ¿sí o no? E quedaríamos entonces con el pendiente de quién es el scrw master de esta semana. que entre a validar si las tareas efectivamente se completaron. y pasen de completado a verificado. Yo tengo una tarea todavía pendiente en curso de Rabit MQ y ya.

**Alejandro Nuñez:** Okay. Sí, pues el scroll master es Carlos, entonces Carlos tendría que verificar esa parte y ya

**Carlos Alberto Barriga Gamez:** Okay, vale, vale. Listo. Pues así quedamos, yo creo.

**Alejandro Nuñez:** sí, así quedamos, diría yo.

**daniel Mateo ballesteros molina:** Bueno, háganle pues. Buena noche. Nos vemos mañana.

**Alejandro Nuñez:** Este,

**Laura Culma:** Gracias.

**Alejandro Nuñez:** hasta luego.

**Laura Culma:** Buenas noches,

**daniel Mateo ballesteros molina:** Yeah.

**Alejandro Nuñez:** Ciao ciao ciao ciao.

**Laura Culma:** chicos.

**Carlos Alberto Barriga Gamez:** Muchachos. M.

  
  

### **La transcripción finalizó después de 00:24:45**

  

*Esta transcripción editable se generó por computadora y puede contener errores. Los usuarios también pueden cambiar el texto después de que se
