# **📝 Las notas**

oct 27, 2026

## **Reunión del 26 oct 2026 a las 19:21 GMT-05:00**

Registros de la reunión [Transcripción](https://docs.google.com/document/d/1EEXcShHUD_ogWm2zPE3x9NfmMraCfUinmJBaxDo9178/edit?usp=drive_web&tab=t.rjt6u9hd3kwe) 

### **Resumen**

Revisión de planes de prueba y organización ágil de tareas en Jira mediante despliegues

**Revisión de plan de pruebas**  
Debate sobre compatibilidad con Playwright y herramientas de prueba para arquitecturas.

**Organización en Jira**  
Ajuste de tareas para el sprint y gestión de ramas en Ansible y GitHub.

**Distribución de tareas**  
Asignación de microservicios y definición de roles para el próximo ciclo de desarrollo.

### **Decisiones**

## **Acordada**

* **Implementación de pruebas de integración con Postman** Se acordó utilizar Postman para la ejecución de las pruebas de integración del sistema.  
* **Especificación de compatibilidad móvil como responsive** Se acordó especificar en el plan de pruebas que la validación móvil se limitará a verificar que la interfaz sea responsive.  
* **Establecimiento del flujo de revisión por pares** Se acordó que los cambios en main requieren pull requests aprobados por dos desarrolladores.  
* **Criterio de cierre de sprints semanal** Se estableció que el cierre de los sprints se realizará por semana en lugar de depender de las reuniones con el cliente, implementando la rotación de los roles de Product Owner y Scrum Master.

### **Próximos pasos**

- [ ] \[Laura Culma\] Corregir plan pruebas: Ajustar los detalles sobre arquitectura e integración en el documento y publicarlo en Prisma.  
- [ ] \[The group\] Registrar número: Autorizar y registrar números personales en el servicio Twilio para la ejecución del servidor.  
- [ ] \[Carlos Alberto Barriga Gamez, daniel Mateo ballesteros molina\] Revisar formato LaTeX: Identificar errores de escritura en el código del documento de pruebas.  
- [ ] \[The group\] Configurar SonarQube: Brindar apoyo técnico para integrar SonarQube en el flujo del proyecto.  
- [ ] \[daniel Mateo ballesteros molina\] Gestionar firmas: Consultar al cliente mañana para intentar obtener la firma del acta de constitución y otros documentos pendientes.  
- [ ] \[daniel Mateo ballesteros molina\] Notificar grupo: Publicar en el grupo la actualización sobre el estado de la gestión de firmas para mantener a todos informados.  
- [ ] \[Alejandro Nuñez\] Cerrar sprint: Verificar y cerrar el sprint actual en Jira, asegurando que todas las tareas estén en el estado correcto.  
- [ ] \[Laura Culma\] Redactar SAT: Desarrollar la versión 1 del documento de arquitectura y requerimientos (SAT) incluyendo stakeholders, motivadores, restricciones y escenarios de calidad.  
- [ ] \[The group\] Revisar SAT: Realizar la revisión del documento SAT una vez que sea finalizado por Laura Culma.  
- [ ] \[daniel Mateo ballesteros molina\] Configurar infraestructura: Gestionar la configuración de infraestructura del microservicio 2 y Rabbit MQ en los repositorios correspondientes.  
- [ ] \[daniel Mateo ballesteros molina\] Ampliar descripciones: Extender las descripciones de las tareas en Jira para proporcionar una orientación clara sobre los requisitos y el alcance.  
- [ ] \[daniel Mateo ballesteros molina\] Desarrollar modelo identidad: Desarrollar el modelo de identidad en tercera forma normal, integrando usuarios, roles, estados e intereses.  
- [ ] \[Alejandro Nuñez\] Integrar Alpaca: Implementar la funcionalidad de registro de usuarios y su integración con Alpaca en el microservicio 5\.  
- [ ] \[Laura Culma\] Implementar autenticación: Implementar el multifactor de autenticación con código hasheado y la notificación correspondiente.  
- [ ] \[Carlos Alberto Barriga Gamez\] Desarrollar catálogo: Desarrollar el catálogo de mercados y acciones con estados abierto y cerrado.  
- [ ] \[Alejandro Nuñez\] Implementar cotización: Implementar la cotización de acciones con soporte para caché.  
- [ ] \[Laura Culma\] Desarrollar front-end: Desarrollar el front-end de la aplicación basándose en los diseños y requerimientos actuales.  
- [ ] \[The group\] Documentar API: Documentar todos los endpoints desarrollados utilizando Swagger para facilitar la integración.  
- [ ] \[daniel Mateo ballesteros molina\] Realizar pruebas: Ejecutar pruebas de integración y verificar la cobertura del microservicio 1 y el componente de incidencia 1\.  
- [ ] \[Carlos Alberto Barriga Gamez\] Reunión cliente: Presentar los avances, el cronograma y resolver las preguntas pendientes durante la reunión con el cliente.  
- [ ] \[El grupo\] Revisar documento: Revisar el documento de pruebas subido al repositorio para el pull request correspondiente.  
- [ ] \[Alejandro Nuñez\] Configurar transcripciones: Configurar las transcripciones de las reuniones para que se guarden automáticamente en la carpeta de Drive asignada.  
- [ ] \[Carlos Alberto Barriga Gamez\] Resumir compromisos: Enviar el resumen de los compromisos del grupo a través del chat interno.  
- [ ] \[Carlos Alberto Barriga Gamez\] Sintetizar acuerdos: Sintetizar y publicar los acuerdos alcanzados durante la sesión en el chat grupal.  
- [ ] \[El grupo\] Revisar PRs: Revisar y aprobar los pull requests pendientes de los miembros del equipo.

### **Detalles**

**Revisión inicial del plan de pruebas**: Carlos Alberto Barriga Gamez señala un problema con el numeral ocho del plan de pruebas presentado por Laura Culma respecto a la compatibilidad y usabilidad en dispositivos móviles y de escritorio usando Playwright ([00:01:04](#00:01:04)). daniel Mateo ballesteros molina discute la incorporación de múltiples tecnologías de prueba como JUnit para Java, Mockito, JaCoCo, Coverage de Python, RSpec para Ruby y Coverage de Perl ([00:02:17](#00:02:17)). daniel Mateo ballesteros molina expresa preocupación sobre el uso de Testcontainers y WireMock para la arquitectura, sugiriendo pruebas de integración directas con Postman en lugar de simular entornos sandbox, y cuestiona el uso de Grafana Loki por aumentar el peso del despliegue ([00:03:40](#00:03:40)). Laura Culma sugiere consultar la opinión del profesor, Alejandro Nuñez apoya el uso de Postman, y Carlos Alberto Barriga Gamez cuestiona el alcance de las pruebas de seguridad con OWASP ([00:04:46](#00:04:46)).

---

**Definición de pruebas de integración y CI**: Carlos Alberto Barriga Gamez pregunta sobre la diferencia entre las pruebas unitarias y las pruebas de integración con Postman, a lo que daniel Mateo ballesteros molina explica que las pruebas unitarias usan mocks mientras las pruebas de integración evalúan el servicio funcionando con la base de datos, RabbitMQ y Celery en un entorno controlado ([00:06:11](#00:06:11)). daniel Mateo ballesteros molina detalla que Postman permite encadenar solicitudes HTTP secuenciales para evaluar flujos completos, y Carlos Alberto Barriga Gamez menciona el uso de GitHub Actions para la integración continua ([00:07:14](#00:07:14)). daniel Mateo ballesteros molina aclara que las pruebas de integración continua verifican la estructura de calidad del código mediante linters ([00:08:37](#00:08:37)).

---

**Decisiones sobre pruebas no funcionales y observabilidad**: daniel Mateo ballesteros molina propone someter a votación la inclusión de pruebas de compatibilidad en dispositivos móviles, mientras Laura Culma sugiere especificar textualmente que se validará si la interfaz es responsive en celular. Carlos Alberto Barriga Gamez menciona la necesidad de definir si se incluirán aspectos de seguridad y observabilidad con Grafana Loki ([00:10:07](#00:10:07)).

---

**Gestión de credenciales, secretos e Infisical**: daniel Mateo ballesteros molina comparte su experiencia configurando un registro e Infisical como gestor de secretos en el servidor utilizando una clave secreta y una clave de API de Twilio y Alpaca, advirtiendo que consume demasiada memoria RAM ([00:12:32](#00:12:32)). daniel Mateo ballesteros molina detalla que en las carpetas del servidor se encuentran las contraseñas de bases de datos, la información de Alpaca en el microservicio 5, y las credenciales de Twilio con su número registrado en el microservicio 8, ofreciendo autorizar los números de WhatsApp del equipo ([00:15:00](#00:15:00)).

---

**Estructura y flujo de trabajo en GitHub**: daniel Mateo ballesteros molina explica la metodología de trabajo con ramas en el repositorio de Ansible, donde la rama principal (main) despliega al servidor, y se deben crear ramas específicas usando prefijos como feature, fix o refactor para realizar cambios y enviar solicitudes de extracción (Pull Requests) ([00:18:07](#00:18:07)). Carlos Alberto Barriga Gamez comparte pantalla para navegar por GitHub, y daniel Mateo ballesteros molina guía paso a paso sobre cómo crear un nuevo Pull Request desde una rama hacia main, revisar los commits y observar la ejecución de acciones automatizadas de integración continua como linters y despliegues ([00:19:59](#00:19:59)).

---

**Revisión por pares y aprobación de PRs**: daniel Mateo ballesteros molina explica el proceso de revisión por pares, indicando que se debe utilizar la opción de submit review para aprobar o rechazar cambios en los commits ([00:26:00](#00:26:00)). Se establece que la revisión y aprobación de las solicitudes de extracción en main requerirá la validación conjunta de Alejandro Nuñez (líder de desarrollo) y daniel Mateo ballesteros molina, tras lo cual se puede confirmar el merge ([00:27:03](#00:27:03)). daniel Mateo ballesteros molina aclara que aunque GitHub permite la autoaprobación por no ser planes premium, el procedimiento formal exige la validación de un par ([00:29:56](#00:29:56)).

---

**Propuestas para la distribución del trabajo del equipo**: Laura Culma presenta dos propuestas generadas a través de Claude para distribuir el trabajo: una donde todas las personas participan en todos los lenguajes y microservicios, y otra más independiente dividida por dominios y semanas. Laura Culma menciona que elaboró las opciones para avanzar en tareas como el documento de arquitectura (SAT) y patrones de diseño, y daniel Mateo ballesteros molina solicita clarificación sobre las tareas puntuales para el primer sprint ([00:31:27](#00:31:27)) ([00:35:03](#00:35:03)). Laura Culma señala que las propuestas son flexibles y busca la retroalimentación del equipo ([00:36:32](#00:36:32)).

---

**Ajustes al documento del plan de pruebas en LaTeX**: El equipo conversa sobre la necesidad de actualizar el plan de pruebas y pasarlo a LaTeX, corrigiendo los aspectos de arquitectura y compatibilidad discutidos previamente ([00:36:32](#00:36:32)). Carlos Alberto Barriga Gamez comparte el documento actualizado en WhatsApp y Prisma ([00:37:47](#00:37:47)) ([00:40:32](#00:40:32)), e identifica posibles errores de sintaxis o formato en el código LaTeX relacionados con bloques de texto de pruebas o símbolos faltantes ([00:42:13](#00:42:13)). Carlos Alberto Barriga Gamez sugiere integrar el cronograma de pruebas y patrones de diseño en el cronograma general del proyecto requerido por Elio ([00:43:33](#00:43:33)).

---

**Organización de tareas en Jira para el Sprint 2**: Carlos Alberto Barriga Gamez comparte su pantalla para revisar el tablero de Jira correspondiente al sprint 2\. El equipo discute el traslado de tareas pendientes como contratos de eventos y modelos relacionales al siguiente sprint ([00:44:56](#00:44:56)). daniel Mateo ballesteros molina menciona que se avanzó en la configuración del sandbox de Alpaca y brokers, aunque presenta dificultades con SonarCloud, solicitando apoyo en ese frente ([00:47:01](#00:47:01)).

---

**Revisión del modelo relacional y actas del proyecto**: Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina discuten la ubicación de los archivos de entidad-relación y su inclusión obligatoria en el acta de constitución del proyecto ([00:48:07](#00:48:07)). Comentan sobre la falta de respuesta de Elio para la firma del acta de constitución y la primera reunión, acordando realizarle una consulta presencial al día siguiente ([00:49:18](#00:49:18)). daniel Mateo ballesteros molina solicita mover tareas como los contratos de eventos y el modelo relacional en tercera forma normal al siguiente sprint y pide al SCM master verificar el cierre del sprint actual ([00:51:19](#00:51:19)).

---

**Verificación de tareas y asignación de microservicios**: Alejandro Nuñez confirma que procederá a verificar el cierre del sprint en Jira. daniel Mateo ballesteros molina enumera las tareas planificadas para el primer sprint, incluyendo autenticación JWT en Java (INF01), definición de endpoints de mercado (INF02), outbox transaccional (INF03), modelo de identidad normalizado (INF04), registro en Alpaca (INF05, INF06), emisión de JWT (INF07), autenticación multifactor con códigos hash (INF08), administración de usuarios internos (INF09), catálogo de mercados (INF10), cotización con caché (INF11), registro y login multifactor (INF12), y pruebas de integración (INF13) ([00:52:40](#00:52:40)). daniel Mateo ballesteros molina reitera la disponibilidad para conectar los números de WhatsApp del equipo con Twilio para las pruebas de autenticación multifactor ([00:56:09](#00:56:09)).

---

**Revisión del cronograma, tareas de Jira y gestión de sprints**: daniel Mateo ballesteros molina presentó una propuesta inicial de cronograma y destacó la necesidad de ajustar las descripciones de las tareas en Jira, ya que actualmente son muy breves y poco informativas ([00:59:01](#00:59:01)). Daniel Mateo ballesteros molina propuso traer algunas tareas del siguiente sprint al desarrollo actual porque el primer sprint de desarrollo parece demasiado ligero, exceptuando la documentación. Carlos Alberto Barriga Gamez sugirió dividir las tareas del sprint tres, incorporando también la diagramación y los documentos faltantes como el documento SAT ([01:00:32](#01:00:32)). Todos acordaron mantener una trazabilidad adecuada en Jira para que refleje fielmente lo realizado ([01:01:53](#01:01:53)).

---

**Cierre de sprints anteriores y acceso a la plataforma**: Alejandro Nuñez procedió a finalizar el sprint actual en Jira, lo cual generó dudas entre los participantes sobre dónde se almacena la información de la retrospectiva ([01:03:14](#01:03:14)). Carlos Alberto Barriga Gamez y Carlos Alberto Barriga Gamez investigaron en la plataforma y lograron ubicar los sprints anteriores (sprint uno y dos) agrupándolos y filtrándolos en la sección de resumen de estados de Jira ([01:04:23](#01:04:23)). Se constató que el primer sprint sí existió con tareas como configuración de Jira, diagramas de dominios, patrones arquitectónicos, especificación de requerimientos y casos de uso ([01:06:13](#01:06:13)).

---

**Cambio en la metodología de cierre de sprints y retrospectivas**: Daniel Mateo ballesteros molina concluyó que los sprints no deben cerrarse basándose en las reuniones con el cliente por la aleatoriedad de estas, sino estructurarse semana a semana, correspondiendo este periodo a la tercera semana del tercer sprint ([01:12:30](#01:12:30)). Adicionalmente, se discutió la mención en el acta de constitución sobre reuniones de retrospectiva los sábados; Carlos Alberto Barriga Gamez propuso evaluar si se debía quitar o mantener, mientras que Alejandro Nuñez indicó que, aunque no se estén realizando, no ve la necesidad de eliminarlo al no haber un mecanismo estricto de verificación ([01:13:28](#01:13:28)).

---

**Preparación para la reunión con el cliente**: Carlos Alberto Barriga Gamez consultó si debían modificar la presentación para la reunión con el cliente del día siguiente ([01:13:28](#01:13:28)). Alejandro Nuñez propuso mostrar el enlace IP de la primera página web desarrollada para escuchar las impresiones y sugerencias del cliente. Carlos Alberto Barriga Gamez planteó usar esa página como base, mostrar los colores de las plantillas de las diapositivas para que el cliente elija, y mencionar el dominio público de la VPS y los avances logrados, manteniendo la revisión de costos, cronograma, mockups, opciones de logo, perfilamiento de riesgo y las preguntas prioritarias ([01:15:36](#01:15:36)).

---

**Distribución de tareas del nuevo sprint**: Los participantes procedieron a revisar y repartir detalladamente las tareas en Jira para el nuevo sprint ([01:18:53](#01:18:53)). Laura Culma se encargó de realizar la primera versión general del SAT ([01:22:39](#01:22:39)). Daniel Mateo ballesteros molina asumió la infraestructura de Rabbit MQ (INF02), explicando que se configura a través de Ansible (modificando tareas y defaults en roles como acciones UD, defaults y NGINX) en lugar de intervenir directamente el servidor ([01:30:31](#01:30:31)). Carlos Alberto Barriga Gamez se asignó el modelo de identidad en tercera forma normal, el catálogo de mercados de acciones (abierto o cerrado) y la gestión del outbox/inbox transaccional ([01:35:30](#01:35:30)). Alejandro Nuñez se encargó de la creación de cuentas de Alpaca Broker API, consumir el usuario registrado y la cotización de una acción en caché. Laura Culma tomó el desarrollo del frontend y el multifactor de autenticación hasheado con notificación ([01:36:41](#01:36:41)). Daniel Mateo ballesteros molina se asignó las pruebas de integración y cobertura del microservicio uno, mientras que Carlos Alberto Barriga Gamez quedó a cargo de la revisión con el cliente ([01:37:55](#01:37:55)).

---

**Ampliación de descripciones y compromisos finales**: Daniel Mateo ballesteros molina se comprometió a extender y detallar las descripciones de las tareas en Jira para mayor claridad del equipo ([01:38:53](#01:38:53)) ([01:43:19](#01:43:19)). Se acordó el cambio de roles para el próximo miércoles, donde Alejandro Nuñez asumirá como PO/Coer y Carlos Alberto Barriga Gamez como Scrum Master ([01:39:50](#01:39:50)). Asimismo, se revisaron los compromisos generados por asistencia de herramientas de IA, destacando tareas como ajustar el plan de pruebas en LaTeX por parte de Laura Culma, subir código de pruebas a Prisma, documentar modelos de entidad, compartir las transcripciones de la reunión por parte de Carlos Alberto Barriga Gamez, y estructurar las actas correspondientes ([01:43:19](#01:43:19)).

*Revisa las notas de Gemini para asegurarte de que sean precisas. [Obtén sugerencias y descubre cómo Gemini toma notas](https://support.google.com/meet/answer/14754931)*

*Cómo es la calidad de **estas notas específicas?** [Responde una breve encuesta](https://google.qualtrics.com/jfe/form/SV_5bXzKQfylMIhSXc?confid=fhS3N7ACn7zuFV2iDOhcDxIYOBEQAjIGCIoCIAAYAQg&detailLevel=standard&hasImages=False&entryPoint=footerMain&isGoogler=False&lang=es-US) para darnos tu opinión; por ejemplo, cuán útiles te resultaron las notas.*

oct 27, 2026

# **📖 Transcripción**

## **Reunión del 26 oct 2026 a las 19:21 GMT-05:00 \- Transcripción**

### **00:01:04** {#00:01:04}

**daniel Mateo ballesteros molina:** Bueno, yo creo que podemos ir arrancando, ¿sí o no? En el orden del día creo que podríamos identificar tres frentes, que es la reunión de mañana, el documento de pruebas unitarias y cómo vamos a ir con este sprint. ¿Estamos de acuerdo? Yeah.

**Carlos Alberto Barriga Gamez:** Eh, sí,

**Laura Culma:** Sí.

**Carlos Alberto Barriga Gamez:** me parece con respecto al plan de pruebas del último que mandó Laura me pareció bien. Eh, sí, me parece que está bastante bien en cuanto a fechas y todo. Me parece chévere que incluye lo del cronograma como en qué parte se va a explicar cada prueba. Lo único es como una parte que dice en el numeral ocho una cosa de compatibilidad y usabilidad que básicamente es ejecutar como dice ejecutar los fluos prioritarios en el navegador acordado con por el equipo con playght y en escritorio inmóvil y revisar que estos mensajes de R y el desclose de comisión antes de confirmar sean claros. Pues creo que nosotros no vamos a hacer pruebas así como en móvil y todo eso, ¿no?

### **00:02:17** {#00:02:17}

**Carlos Alberto Barriga Gamez:** Entonces, ¿cómo creo que esa parte? No sé qué otra cosa digamos del plan de pruebas, algún comentario. Yeah.

**daniel Mateo ballesteros molina:** Sí, yo yo vuelvo al mismo comentario de la vez pasada, eso de de incorporar tantas tecnologías. E pues bueno, si nos movemos así en general vi que están como las básicas. J Unit sí o sí toca usarlo para para Java. No sé si Mokito con Hakoco toca, eh, pero J Unit sí, ahí no, ahí no tenemos como escapatoria. Ah, el coverage de Python e no sé si si sea tan prudente utilizarlo, pero sí es prudente para los eh para los MOC. Hm. Y en general está chévere eso de RS spec, digamos, Ruby, ya es un lenguaje que conocemos poco. Ah, pero pero sí y en el test de de Level con cover de Pearl, pues bueno, tampoco es que tengamos muchas alternativas del framework, ¿cierto? en general a nivel de tecnologías, que era la observación que yo tenía para la reunión pasada, pues me parece que que podemos movernos así.

### **00:03:40** {#00:03:40}

**daniel Mateo ballesteros molina:** Sin embargo, considero yo que todo lo de arquitectura no sé si deberíamos meterle pruebas. Eso de test container y wirem eh como que me preocupa un poco. Siento que deberíamos mandar pruebas de integración directas con Postman en lugar de simular entornos que ya estamos en un modo sbox.

**Alejandro Nuñez:** Ua.

**daniel Mateo ballesteros molina:** Pero pues si lo dejamos está perfecto y podríamos incorporarlo al flujo de trabajo y de vuelta eh o WhatsApp no tengo la menor idea de cómo se utiliza. Hm. Pero en general, en general yo lo veo bien eso de Loky, que es como eh un servicio que te permite como ver muchos locks, como sí, como tener muchos microservicios y empatar los logs para poder tenerlos en un lugar unificado. No me queda tan claro si es un tema de de de de pruebas o de o de monitoreo, pero y la verdad es que yo no veía en el alcance utilizar grafano lcky, digamos de que eso sí aumenta un poco el peso de despliegue. Digamos que ya es bastante pesado.

### **00:04:46** {#00:04:46}

**daniel Mateo ballesteros molina:** Ah, pero yo creo que es un prompazo, digamos. Y y lo otro es que eh teniendo esto en cuenta, pues esto afecta el flujo de trabajo, ¿no? Pero en general en general yo lo veo bien. Me preocupa eso de testear como todo este tema de arquitectura con test containers, pero pues no es traumático.

**Laura Culma:** Sí, igual se podría preguntar al profe qué opina y respecto a eso por lo que dice es que efectivamente estamos en un entorno sandbox, pero pues sí, yo creo que en teoría ya quedaría bien sería pasarlo a látex y ya está.

**Alejandro Nuñez:** Sí, ¿verdad? Pues a mí lo personal estoy de acuerdo con Alejandrola parte podría con Postman y no con lo del

**Carlos Alberto Barriga Gamez:** digamos con Postman esa integración como Bueno, sí estoy de acuerdo con eso de pronto de reducir específicamente que me menciono me parecía interesante de la tabla 42, espérenme un momento y pues les comparto pues de pronto no sé como posibilidades de de eliminar, No sé, de esto de seguridad, no sé, precisamente por el desconocimiento que del equipo, pues no sé, o WhatsApp para lo de seguridad, no sé si de hecho si vamos a hacer pruebas de seguridad, la verdad.

### **00:06:11** {#00:06:11}

**Carlos Alberto Barriga Gamez:** Eh,

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** y lo otro eh es que es es harta cosa,

**Alejandro Nuñez:** la verdad sí lo veo con mucho alcance. M.

**Carlos Alberto Barriga Gamez:** además de pues de la carga ya que desarrolló de de los microservicios y todo y de integración los Uy, pero ¿cómo serían digamos las pruebas de integración con Postman? ¿Eso no es como más de unitarias?

**daniel Mateo ballesteros molina:** Lo que pasa es que unitarias en teoría es que tú tienes una función a la que le metes unos datos de entrada y te entrega unos datos de salida, pero en medio hace cosas con la base de datos y demás. Eso se hace con Mox, con datos simulados de la base de datos. Las pruebas de integración es como, bueno, ¿y cómo funciona el servicio con e la base de datos, con Rabit MQ, con Celerity, con digamos todos los servicios anexos que uno puede agregarle al proyecto?

**Carlos Alberto Barriga Gamez:** Ay\!

**daniel Mateo ballesteros molina:** Hm. Y eso solo se puede ver eh cuando se ejecuta el empoint en un en un entorno controlado.

### **00:07:14** {#00:07:14}

**daniel Mateo ballesteros molina:** Esas son las pruebas de integración y por eso se hacen en Postman. Ahora, Postman ofrece una cosa que se llaman flujos. Hm. Pero para mí es mucho trabajo, o sea, eh, básicamente como que uno tiene cada solicitud, ¿no? O sea, iniciar sesión y uno inicia sesión y consigue JWT. Luego uno va a su bandeja, entonces hace la solicitud de la bandeja con el JWT y luego mira, compra unos casos y luego vende unos y luego cambia no sé qué y mete una plata y quita una plata y todo eso es un flujo. Cada uno tiene su solicitud eh HTTP en Postman, pero no puede colocar como uno después de otro que se vayan ejecutando y y así poder identificar las rutas que se hacen. Eso se puede hacer con varios lenguajes, eh, pero creo que Postman es es como muy apropiado para eso. No sé si vamos a incluir esas rutas, la esas pruebas que son las en

**Carlos Alberto Barriga Gamez:** También por ahí vi algo como que pues también mencionaba el el actions, el guitad, el actions para integración, eso también sería como pruebas de integración o bueno, dice integración continua, pero pues no sé si si también se puede nominar así como integración como lo que se quería hacer con test containers en ese caso.

### **00:08:37** {#00:08:37}

**daniel Mateo ballesteros molina:** Ah, las pruebas de integración de continuous integration tiene más que ver con que el código corra y tenga estructura de calidad. Eso es uno de los principios que tenemos que asegurarle al man y eso se hace con librerías de Linking, librerías que yo todavía no he configurado. Ah. M.

**Carlos Alberto Barriga Gamez:** Sí, podría ser una buena opción ese tema de de de trabajar con Postman. Eh, pues sí, precisamente como por su dificultad y eso y lo de seguridad también eh no sé cómo pensarlo. seguridad, dijimos de descontainers y también Ah, bueno, y también esta parte de de lo que les decía, les decía acá abajo, no sé, aquí se dice que se van a hacer como pruebas no funcionales de en cuanto a a compatibilidad en diferentes tipos de dispositivos como escritor móvil. Eso lo vamos a hacer. F.

**daniel Mateo ballesteros molina:** No lo sé, porque una cosa es como abrir el celular y decir, "Sí, abre." Y otra es como hacer todas las pruebas que uno hace en PC,

### **00:10:07** {#00:10:07}

**daniel Mateo ballesteros molina:** pero en celular, pero en PC uno tiene más eh comodidad, no sé cómo decirlo. No, no sé ustedes qué opinen.

**Carlos Alberto Barriga Gamez:** como limitar de pronto, No.

**daniel Mateo ballesteros molina:** Mandémoslo a votación, creo yo.

**Laura Culma:** Yo creo que literal podríamos especificar en esa prueba, entre comillas, que se va a revisar si funciona en celular y ya como literal poner eso es lo que vamos a hacer y ya.

**daniel Mateo ballesteros molina:** que sea responsive. M.

**Laura Culma:** Sí. Ah.

**Carlos Alberto Barriga Gamez:** seguridad. Y bueno, pues aquí también estaría ese tema de la seguridad que no me esté marcando. Sí, son como esas cosas, creo yo, que me parecen como ¿Cómo importante. Ah, bueno. Y también está esa de observabilidad. son como las que tenemos que pensar. Si pues si se van a incluir o no. Respecto a la división de trabajos, ¿alguien revisó eso del documento que envió Laura? O bueno, ya pasamos a otro punto que

### **00:12:32** {#00:12:32}

**Alejandro Nuñez:** Las ve las veo tan complicadas.

**Laura Culma:** No te escuché nada, lejos tienes como mucho ruido a fondo.

**Carlos Alberto Barriga Gamez:** Sí, parce, no, no se escuchó nada.

**daniel Mateo ballesteros molina:** Entonces, yo estuve leyendo un poco al respecto. Em, yo ya me había lanzado una beta como muy chiquitita con Tulío y con y con Alpaca. Entonces, tengo un Secret Key y un y un ¿qué? y un apiqui. Entonces, en el servidor intenté montarme dos cosas, una cosa que se llama registry y otra que se llama inhysical. El problema es que registry consume demasiada RAM, pero ya demasiada. Y en physical pues le pasa un poco lo mismo. Es básicamente un gestor de secretos que lo que hace es que te permite guardar eso, secretos. Entonces, en la URL que les mandé, igual toca loguearse y demás, e está una serie de carpetas en las que se encuentran las contraseñas de todas las bases de datos. Eh, digamos esa carpeta que que compartí ahí que se llama bases de datos.

### **00:15:00** {#00:15:00}

**daniel Mateo ballesteros molina:** En la carpeta de general hay una cosa que se llama, no compartidos, hay una que se llama Secret App, que es el el secreto que se genera en las aplicaciones. Sigo sin entender muy bien para qué sirve, pero todas las aplicaciones solicitan que uno monte un secreto para eso. En el microservicio 5 tenemos toda la información de alpaca, el URL, el Alpaca, Alpaca Secret y el Credentials que es importante para poder trabajar con alpaca. Adicionalmente en el microservicio 8 tengo las credenciales de Tulío, sin embargo, solo tengo mi número registrado. Entonces, yo no sé si ustedes quieren eh registrar un número, por ejemplo, su número de WhatsApp. Eh, yo tengo la administración de Setulío, entonces si si los autorizamos de una y ya con eso ejecutamos en el servidor. Hm. Eso. Y bueno, entonces en GitHub e tenemos el Anibol y tenemos muchas cosas. Hay bastantes cosas. También me gustaría discutir un poco sobre la línea de trabajo.

### **00:16:16**

**daniel Mateo ballesteros molina:** Ya les comento un poco cómo está funcionando, cómo la estoy mandando y ya. Entonces, no veo cómo en Anibol, en el repositorio de Anibol. Lo que pasa es que no puedo compartir pantalla porque siempre que comparto pantalla se me putea el PC. A ver si puedo desordenado. No, no, no puede. Entonces, no sé si alguien de pronto está dentro del gitme colabore compartiendo pantalla un poco.

**Laura Culma:** Y yo no estoy desde el compu, así que no puedo, pero creo que ahorita Carlos está desde el compu. M.

**Alejandro Nuñez:** Sí, Sad.

**Carlos Alberto Barriga Gamez:** Voy.

**daniel Mateo ballesteros molina:** Gracias, Carlos.

**Carlos Alberto Barriga Gamez:** Eh,

**daniel Mateo ballesteros molina:** Aguante,

**Carlos Alberto Barriga Gamez:** esper un momento y cargar el y estaba intentando entrar alguien. Bueno,

**daniel Mateo ballesteros molina:** aguante, hermano, aguante.

**Carlos Alberto Barriga Gamez:** ahorita reviso eso porque apenas me estaba blogueando en esto en donde están las

**daniel Mateo ballesteros molina:** No toquear.

**Carlos Alberto Barriga Gamez:** cases, pero pues no me aparecen.

### **00:18:07** {#00:18:07}

**Carlos Alberto Barriga Gamez:** No sé si ahí me envió la invitación. Eso.

**daniel Mateo ballesteros molina:** No entiendo. Si quieres entremos al GitHub y te cuento un poco cómo funciona. arquitectura, planeación.

**Carlos Alberto Barriga Gamez:** Entonces,

**daniel Mateo ballesteros molina:** Epa. Entonces, si quieres, vámonos al repositorio de Anibol. Y entonces aquí hay algo interesante. Si miras eh la pestaña de las actions, te darás cuenta arriba que hay una serie de branches que digamos es el marco de trabajo que me gustaría que que lleváramos, que es que entonces está la branch main. Ma main despliega directamente al servidor. En este repositorio en concreto no porque el CD lo configuré malwas,

**Carlos Alberto Barriga Gamez:** Hm.

**daniel Mateo ballesteros molina:** pero la mayoría de repositorios sí están funcionando así. despliegan main sobre el servidor y lo que uno hace cuando hacer un cambio para agregar algo, arreglar algo, hace eh fit, digamos, si es feature, si es una corrección, uno coloca fix, si es una refactorización refactor, si es una tarea, dentro de una tarea uno coloca short, ah, el nombre del microservicio, eh el frente de trabajo en el que uno está trabajando y y el cambio puntual que está haciendo.

### **00:19:59** {#00:19:59}

**daniel Mateo ballesteros molina:** Mm. Uno crea esa branch hace sus cambios, pushea, o sea, bueno, hace push y luego lanza un PR. No, no sé si todos tendrán más o menos claro cómo se manda un PR.

**Carlos Alberto Barriga Gamez:** Eso sería con, o sea, uno hace el pull como y a pull request,

**Alejandro Nuñez:** de mi parte. Sí.

**Carlos Alberto Barriga Gamez:** ¿no? Creo que hace el pull y aquí se monta como aquí aparece creo que la opción para que sea un

**Laura Culma:** Sí, ya que la pruebas nuevo.

**Carlos Alberto Barriga Gamez:** pull.

**Laura Culma:** No.

**daniel Mateo ballesteros molina:** en la esquina es que uno ahí manda new request y entonces le dice que quiere cambiar los o sea quiere meter los cambios de la branch nueva que acaba de crear a a main si quieres entonces ahí creo un

**Carlos Alberto Barriga Gamez:** A ver, ¿cuál sería? a la m.

**daniel Mateo ballesteros molina:** new request Y ahí entonces quieres inyectar hacia main. Ahí está bien main. ¿Quieres inyectar la branch?

### **00:20:57**

**daniel Mateo ballesteros molina:** El de la derecha. y ahí colocas el que el que quieras. yo ya envié el PR, entonces pues estos ya ya existieron, ¿no? Entonces, por ejemplo, acá puedo mandar em tengo unos cambios pendientes, por ejemplo, tengo los cambios de despliegues y los cambios de anider.

**Carlos Alberto Barriga Gamez:** como tal, no deja, bueno, si no deja ser como el un pull request ni nada, pero entonces sería de la rama en la que se haga como la variación

**daniel Mateo ballesteros molina:** y tomó agua, ¿no?

**Carlos Alberto Barriga Gamez:** a a la main,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** ¿verdad? Okay.

**daniel Mateo ballesteros molina:** Pero entonces ahí en An acabo de crear un una branch de desde secretos de Infísical. Si quieres, entonces en la derecha eh creemos el PR desde la branchit 05, secretos, secretos desde Infísical, ese mismo. Y son iguales, no sé por qué son iguales.

**Carlos Alberto Barriga Gamez:** Creo que hizo elit como al al re completo,

### **00:22:13**

**daniel Mateo ballesteros molina:** Ya, ya está,

**Carlos Alberto Barriga Gamez:** No.

**daniel Mateo ballesteros molina:** ya está, ya está, ya está, ya está, ya está. Si quieres otra vez volvern hacer. ¡Epa\! Y ahí saldrán los comits que tienen cierta diferencia, saldrán todos los cambios y entonces ahí uno entraría a leer el código y entonces uno vería comit por comit y ta ta ta ta, ¿cierto? Ah.

**Carlos Alberto Barriga Gamez:** M.

**daniel Mateo ballesteros molina:** Entonces, listo. Y uno le dice, "Hágale pues crear PR y te pide un título y un texto." Este texto debería

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** ser como e debería tener como eh como toda la información de qué fue lo que se modificó, que se cambió, por qué lo cambió, sobre qué tarea estaba trabajando. Permítanme un momentico y si

**Carlos Alberto Barriga Gamez:** digamos,

**daniel Mateo ballesteros molina:** quieres devuélvete a la pestaña de PRs.

**Carlos Alberto Barriga Gamez:** estaba comentando como una estructura de, yo no sé, era la estructura del nombre de la rama o de lo que debía contener el PR, porque bueno, esa parte como que la funcionalidad, todo eso, creo que es como esto mismo, ¿no?

### **00:23:46**

**Carlos Alberto Barriga Gamez:** H2.

**daniel Mateo ballesteros molina:** Ese es el nombre de la rama. Listo. Entonces ahí creé el PR. Y si quieres vete a la pestaña de PR. Ahí dice de dos, ¿cierto? Porque si bajas un poco, ahí está todos los cambios que realicé hacia abajito.

**Carlos Alberto Barriga Gamez:** Ah, okay. Sí, ya.

**daniel Mateo ballesteros molina:** Esos son los actions que tienen que ejecutarse para realizar ese push. Si quieres baja, baja otro poquito.

**Carlos Alberto Barriga Gamez:** más.

**daniel Mateo ballesteros molina:** Sí, sí. Ahí.

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** Entonces, ¿ves esos dos las dos ritas que están dando vueltas?

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** Esas son las eh pruebas de CI que se realizan. Entonces, la primera es el despliegue y la segunda es el los linters. Los linters son un tema de calidad de código y demás. Entonces, ahí pasó, por ejemplo, los linters, pero el despliegue se quedó corto.

### **00:24:40**

**Carlos Alberto Barriga Gamez:** H

**daniel Mateo ballesteros molina:** Entonces, si fallase, ah, debería decirme por qué falló. Y usualmente falla por cosas de quedó mal tabulado, una variable se llama mal, no sé qué. Y esos son como los las pruebas de continuous integration que tenemos que realizar. Estas se configuran en cada repositorio en una carpeta que se llama punto GitHub, en una que se llama workflows. Y aquí es donde se ve si pasó o no pasó los los test, ¿cierto? Entonces aquí luego lo siguiente que haríamos sería eh no me acuerdo, creo que ahí. Entonces, arribita está el comit, ¿cierto? Si quieres abajo, arribita ahí, justo ahí. Ese es el comit. Si quieres entra entonces. Y en la esquina superior derecha vas a, bueno, aquí están todos los cambios, ¿no? Que había antes, que hay ahora. Entonces estará el merch status en la parte de arriba. Hm.

### **00:26:00** {#00:26:00}

**daniel Mateo ballesteros molina:** Ah, no, ese no era que

**Carlos Alberto Barriga Gamez:** Pero sí pasó también, eh,

**daniel Mateo ballesteros molina:** entonces no. Eh, si quieres cierra esa parte y entonces hay una cosa que se llama submit review.

**Carlos Alberto Barriga Gamez:** en esa misma o cuál

**daniel Mateo ballesteros molina:** Sí, ahí en todo el centro, a la derechita, arribita, epa, ahí mismo. Y ahí entonces tú tienes varias opciones. Dices como su comit me parece chévere, su comic no me parece chévere, lo apruebo o no lo apruebo si por ejemplo lo apruebas e en la parte de abajo, epa, y dices como, "Ah, listo, hágale, pues." Y entonces le das submit review. Ah, bueno, uno podría colocarle un comentario diciendo,

**Carlos Alberto Barriga Gamez:** por

**daniel Mateo ballesteros molina:** "Ah, está muy bien, está increíble, le hace falta documentación, lo voy a aceptar, pero esto y listo." Y ahí te queda aceptado el comit. Eso es lo que llamamos la revisión por pares. Yo no puedo aprobar mis propios comits, pues porque yo hice los comits, entonces necesito un par que los valide.

### **00:27:03** {#00:27:03}

**daniel Mateo ballesteros molina:** En la línea de trabajo que damos en el acta de constitución, entiendo que e dos personas van a revisar los comits, que entiendo que son Carlos y yo o ¿Quién es el líder de desarrollo?

**Carlos Alberto Barriga Gamez:** ¿Qué desarrollo es Alejandro?

**daniel Mateo ballesteros molina:** Ah, ya. Entonces, Alejandro y yo eh aceptaríamos los PRs y con ambas

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** e aprobaciones, pues ahí sí agregaríamos ahí a merge pull request.

**Carlos Alberto Barriga Gamez:** Le hago

**daniel Mateo ballesteros molina:** Yo le compré la cambiad cambiar

**Laura Culma:** En ese orden de ideas, hasta que tú o Alejandro no acepten el este, no se hace el merch de las ramas. Sí,

**Carlos Alberto Barriga Gamez:** en el main, ¿verdad?

**Alejandro Nuñez:** Sí, exacto.

**Carlos Alberto Barriga Gamez:** Sí,

**Laura Culma:** sí, en el main. Okay.

**Carlos Alberto Barriga Gamez:** confirmó el mes Oh.

**daniel Mateo ballesteros molina:** cuando llegaba y cuando entré ya y colocas como o sea y aquí ya le dirías como, "Ah, mira, se aprobó, no se aprobó, se hizo, no se hizo. Ah,

### **00:28:07**

**daniel Mateo ballesteros molina:** y confirmas el merch. ¿Me permiten un segundito? Eh, ya. Y esa es la forma en la que, o sea, digamos desde el documento dijimos que vamos a hacer el paso a main.

**Carlos Alberto Barriga Gamez:** Ese se se actualizó en dónde en qué respue. Ok.

**daniel Mateo ballesteros molina:** Eso estaba en Anibel, que es INF05 an. Y una vez que se acepta el el PR, pues entonces uno volvería al PR y le diría como, "Ah, listo, ya terminamos esta branch" y la eliminaría. Y esa debería ser, esa es como una estructura de trabajo bastante clásica, como esa es la como en general en los trabajos el cómo uno pasa cosas a producción. Aquí lo que suele pasar en realidad es que uno pasa a desarrollo, de desarrollo pasa pruebas, de pruebas pasa producción.

**Carlos Alberto Barriga Gamez:** Hm.

**daniel Mateo ballesteros molina:** Y ya y eso sería como la forma en la que eh trabajaríamos GitHub. Ah, y en realidad esto no tiene tanto que ver con los roles.

### **00:29:56** {#00:29:56}

**daniel Mateo ballesteros molina:** sino con los pares, sino con que otro desarrollador chismose dee mi código y le dé visto bueno. Como nosotros no tenemos GitHub premium e pues a GitHub le importa un hopo y le permite a uno mismo hacer el merch y aceptarse el el PR, ¿no?

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** Pero pues no es el deber ser. Eh, ¿y qué más? Entonces, eh, en el servidor se encuentran la carga de ¿Qué es esto? Espé request limits. Ah, no ha leído su mensaje antes.

**Laura Culma:** Bueno, pero como vamos a manejar la distribución del trabajo

**daniel Mateo ballesteros molina:** Ah, bueno, esa es una tarea un poco más importante, ¿sí o no?

**Laura Culma:** pues sí creo que deberíamos mirarlo y me parece muy bien la manera en que lo vamos a hacer, pero como vamos a distribuirnos o como Mateo ya está empezando a hacer cositas, él nos dice, "¿Cómo no te parece si tú haces esto, si tú haces lo otro?" Realmente estoy muy eh flexible a lo que digan,

### **00:31:27** {#00:31:27}

**Laura Culma:** pero no sé si igual también revisaron como la propuesta. Mandé como dos propuestas, una donde todos tienen que hacer de todo y otra como más independiente

**daniel Mateo ballesteros molina:** Voilà.

**Laura Culma:** para cada persona, pero no sé cómo vamos a empezar a distribuir eso para pues ir adelantando cosas también.

**Carlos Alberto Barriga Gamez:** H

**Laura Culma:** Igual también pues eh decir como digamos para el documento SAT igual que hemos encargado Alejandro y yo o cómo vamos a distribuir ese tipo de responsabilidades también porque igual en eso pues tenemos que hacer diagramas y demás o lo vamos a hacer es entre todos igual ¿Cómo vamos a manejar ese tipo de cosas? También lo de patrones de diseño,

**Carlos Alberto Barriga Gamez:** también toca.

**Laura Culma:** de qué patrones de diseño vamos a implementar. Creo que algo habían hablado ustedes, pero no recuerdo.

**daniel Mateo ballesteros molina:** Y pero Laura, la verdad, para hacerte bien sincero, no entiendo la propuesta. ¿Hay posibilidad de que la expongas?

**Laura Culma:** Pues eh básicamente yo lo que le pedí a Cloud fue en la primera propuesta, espera, hablo el doc.

### **00:32:47**

**daniel Mateo ballesteros molina:** Señora, Gracias.

**Laura Culma:** Mm.

**Carlos Alberto Barriga Gamez:** Si quieres presento, te presento lo que enviaste y va.

**Laura Culma:** Eh, sip. Sí,

**Carlos Alberto Barriga Gamez:** Yo lo estoy revisando.

**Laura Culma:** si quieres.

**Carlos Alberto Barriga Gamez:** Lo que no me gustó de pronto es que la primera propuesta como que no tiene así como en la segunda como la división de de lo que se va a hacer eh como por semana, creo.

**Laura Culma:** Sí,

**Carlos Alberto Barriga Gamez:** no me queda tan claro porque pues, o sea,

**Laura Culma:** pues sería pedirle eso.

**Carlos Alberto Barriga Gamez:** sí debe haber una prioridad semanal, eh, o sea, debería haber una prioridad en esa en ese reparto para hacer exactamente en la semana lo que correspondes en un el cronograma y no adelantarse a hacer otra cosa, eh, o sí que que no se va a entregar en ese en esa semana.

**Laura Culma:** Sí, pues básicamente yo lo que quería era plantear dos frentes, uno en donde tuviéramos literal como donde todos trabajáramos de todos, aprendiéramos de todos, porque igual hay muchos lenguajes de programación que no creo que muchos no hemos manejado.

### **00:33:50**

**Laura Culma:** Entonces, lo que le pedí a Cloud fue eso, que planteara una propuesta que es esa primera en donde cada persona va a trabajar, pues sí, diferentes microservicios y demás que mezclan cosas. Entonces, pues eso fue básicamente lo que hizo ahí. Pues bueno, planteó como las métricas de desvío de quién haría más, quién haría menos, pero no cambia mucho. Entonces, pues ahí el A, B, C y D, pues cada es una persona. Entonces, la persona A se encargaría de lo que literal dice ahí, la B de lo que dice y así sucesivamente. Y pues plantea los lenguajes que trabajaríamos como para hacerlo lo más mezclado posible. No sé si me hago entender con eso. Y abajo eh había un microservicio que eh Cloud lo partió en dos, que ahí está como el C se encargaría el dueño de su configuración y el D, el módulo interno de comisiones. Entonces los ventajas de que pues todos manejan Java, Python, la carga queda repartida y demás y pues lo el contra de que ese microservicio quedaría repartido en dos personas y habría como ahí mezclas.

### **00:35:03** {#00:35:03}

**Laura Culma:** Y la propuesta dos que le pedí fue literal que se las responsabilidades estén separadas de manera de que pues sean trabajos independientes, pero pues ahí habría el problema de que habrían personas que no tocarían tantos lenguajes de programación diferente y ya. Eso es básicamente lo que bueno, ahí sería más eh repartido por dominio en la segunda propuesta. Entonces, el A sería el núcleo de dinero, luego el de transparencias y alertas, luego el de cuenta de asesoría, luego el de mercado, ejecución y soporte y luego ahí plantea el detalle. Básicamente fue eso

**daniel Mateo ballesteros molina:** Y por ejemplo, si viéramos este primer sprint de desarrollo a una persona cualquiera, ¿qué tareas puntuales tendría en este sprint? Yeah.

**Laura Culma:** ahí para la lo que decía Carlos que para la segunda propuesta fue que lo planteó, ahí está esa tablita que fue lo que planteó como, bueno, ahí estaríamos como medio atrasados un sprint, pero pues eso sería el tema es que bueno, hay muchas cosas que no están ahí, o sea, previstas como el tema de que igual hacen falta más documentos o también el tiempo de cada persona y demás, como que fue muy repartido, literal repartido, como que sí no se tiene en cuenta tantas cosas.

### **00:36:32** {#00:36:32}

**Laura Culma:** Tal vez que igual Mateo tiene más facilidad porque él tiene pues cloud premium y así. Entonces, pues también igual quería hablar ese tipo de cosas entre todos porque igual pues bueno, Mateo también adelantado varias cosas, entonces es como que pues ajá de pues si Mateo tiene alguna propuesta o también como cómo nos dividiríamos. Realmente eso lo mandé más pues por lo que eh hablábamos. Sin embargo, yo no tengo ningún problema en hacer lo que me manden, literal, o sea, estoy dispuesta a hacer lo que digan, pero pues ahí estaban esas propuestas que pues la mandé para que revisaran y demás. M.

**daniel Mateo ballesteros molina:** les, o sea, está increíble, está como muy chévere, muy estructurado, me gusta bastante, pero em yo yo creo que pongámosle un poco de piso a a las cositas. Entiendo que ya finalizamos eh pruebas, pruebas, o sea, el plan de pruebas se va como lo tenemos, ¿cierto?

**Laura Culma:** Eh, sí,

**Carlos Alberto Barriga Gamez:** Pues

**Laura Culma:** habría que pasarlo a látex y más bien echarle una corregidita a eso que dijiste tú, bueno, que dijeron los tres de sí,

### **00:37:47** {#00:37:47}

**daniel Mateo ballesteros molina:** Sí,

**Laura Culma:** de arreglar esas pruebas como arquitectura. Entonces,

**daniel Mateo ballesteros molina:** no,

**Carlos Alberto Barriga Gamez:** les parece si les envío esto con esas cosas resaltada de pronto por el

**daniel Mateo ballesteros molina:** eso no se consigue.

**Laura Culma:** epa,

**Carlos Alberto Barriga Gamez:** WhatsApp como para que

**Laura Culma:** epa,

**daniel Mateo ballesteros molina:** Yo también por allá tienen el contacto.

**Laura Culma:** sí.

**daniel Mateo ballesteros molina:** Creo que con la fórmula se va la Cruz Roja.

**Laura Culma:** Ah, no,

**Carlos Alberto Barriga Gamez:** Eh,

**Laura Culma:** ya lo había pasado la pensé que les había mandado el el que me han mandado

**daniel Mateo ballesteros molina:** Lo que pasa es que crees que no queda tiempo

**Laura Culma:** cloud, ¿eh? No, sí, eso.

**Carlos Alberto Barriga Gamez:** y si algo Ah, bueno,

**daniel Mateo ballesteros molina:** porque ah sí lo sí lo entregan,

**Carlos Alberto Barriga Gamez:** es si algo que subas de pronto eso porfa en en qué en Prisma y y para

**Laura Culma:** Ah, al prismo.

**daniel Mateo ballesteros molina:** pero creo que este quedaron de de llevarlo allá a la casa,

### **00:38:21**

**Laura Culma:** Sí,

**Carlos Alberto Barriga Gamez:** que lo tengamos ahí cualquier cosa.

**Laura Culma:** pues igual creo que Ah, no,

**daniel Mateo ballesteros molina:** No.

**Laura Culma:** pero si no tiene el código. Sí, yo lo ahorita subo. Y no sé igual si revisaron eso también de que si les deja editar o crear cosas. Yeah.

**Carlos Alberto Barriga Gamez:** Pues me parece que sí. Pues creo que sí creo que sí. Eh,

**daniel Mateo ballesteros molina:** ¿Qué te alcanzó?

**Carlos Alberto Barriga Gamez:** creo que no tiene límite realmente,

**daniel Mateo ballesteros molina:** Ah,

**Carlos Alberto Barriga Gamez:** ¿eh?

**daniel Mateo ballesteros molina:** bueno. Te atino. Te atino.

**Carlos Alberto Barriga Gamez:** Eh, listo. He enviado como con esas cosas resaltadas.

**Laura Culma:** Vale, yo le hago las correcciones y si algo lo subo al Prince, al Prisma y y bueno, si algo ahorita les pregunto exactamente qué cambió de eso y no sé si para lo que dijimos

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** de respecto a los requerimientos no funcionales, más que todo lo del compatibilidad,

### **00:39:28**

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** lo de que sea responsive. Lo dejamos así literal que sea responsive o o lo quitamos

**daniel Mateo ballesteros molina:** Ay,

**Laura Culma:** directamente.

**daniel Mateo ballesteros molina:** puerca.

**Carlos Alberto Barriga Gamez:** Es que no sé si comprometerse en eso, la verdad creo que ya es bastante con Lo que nos vamos a comprometer siendo únicamente una una plataforma web.

**daniel Mateo ballesteros molina:** Yo por ahí compré unos balazos.

**Carlos Alberto Barriga Gamez:** No sé qué digan los demás.

**daniel Mateo ballesteros molina:** Sí, te compré un termómetro también.

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** Yo digo que si solo es response, pues en realidad no es un problema porque

**Laura Culma:** No, obviamente igual eso creo que es un requisito que pidió Elio, entonces sería como para poner ahí en el doc

**Alejandro Nuñez:** Sí,

**daniel Mateo ballesteros molina:** es que h

**Alejandro Nuñez:** es verdad.

**Laura Culma:** respecto a lo otro,

**daniel Mateo ballesteros molina:** No,

**Laura Culma:** yo lo que opino es literalmente quitarlo y poner que se va a trabajar en un

**daniel Mateo ballesteros molina:** no le entendí ahí.

**Laura Culma:** sandbox y no va a ser necesario o algo así.

### **00:40:32** {#00:40:32}

**daniel Mateo ballesteros molina:** Ah, por ahí me estaba marcando ahoritica,

**Carlos Alberto Barriga Gamez:** Sí, porque bueno,

**daniel Mateo ballesteros molina:** sino que no estaba hablando con usted,

**Carlos Alberto Barriga Gamez:** ahí está lo de seguridad con Wasp,

**daniel Mateo ballesteros molina:** no le contestó. Voy a llamarlo a ver qué me dice.

**Carlos Alberto Barriga Gamez:** eh observabilidad con Grafana, con Loky, no sé eso. Bueno, en fin. Y la integración creo que se cambiaría en ese sentido por Postman.

**daniel Mateo ballesteros molina:** Lo envió.

**Carlos Alberto Barriga Gamez:** No, ya habíamos comentado.

**daniel Mateo ballesteros molina:** Ah, listo. Qué chévere. Mejor las pruebas en tu véntices. De todas maneras, esa cita es muy importante para que le quiten eso y le Sí,

**Carlos Alberto Barriga Gamez:** Eh, me habla mi verdad.

**daniel Mateo ballesteros molina:** pero de acuerdo. Sí, creo que esos son los cambios puntuales que que que queremos corregir.

**Carlos Alberto Barriga Gamez:** Si algo ahí mande el documento en WhatsApp con con esas cosas saltadas.

### **00:41:23**

**Carlos Alberto Barriga Gamez:** Varga K6 incluyo web socket6. Ahora no me deja bloquearme en Prisma,

**daniel Mateo ballesteros molina:** Yo yo lo hago caminar.

**Carlos Alberto Barriga Gamez:** pero sí creo que dejaba evitar bien. O sea, al menos no está la hablando, perdón, de Prisma, eh, no está como esa incomodidad de de que no se pueda editar porque hay un límite de personas y esas cosas. Sí,

**daniel Mateo ballesteros molina:** Ah, no,

**Carlos Alberto Barriga Gamez:** ya si ahí me deja editar y pues está hay como

**daniel Mateo ballesteros molina:** eso sí. un show.

**Laura Culma:** No, re si No,

**daniel Mateo ballesteros molina:** Padre,

**Carlos Alberto Barriga Gamez:** conversación

**daniel Mateo ballesteros molina:** Señor mío,

**Laura Culma:** si algo den por ahí 15 20 y yo subo el código y les aviso cuando lo para que todos podamos editar.

**Carlos Alberto Barriga Gamez:** Hay otra cosita en ese documento.

**Laura Culma:** M.

**Carlos Alberto Barriga Gamez:** No sé, es que a veces esas cosas como en latex como que falla el formato.

**daniel Mateo ballesteros molina:** ella lo hacía, ¿por qué yo no?

### **00:42:13** {#00:42:13}

**Carlos Alberto Barriga Gamez:** Yo visto algo aquí raro que no sé si si sea como que así venía escrito o o sea error como de ya el código esta cosa que dice test dos puntos dos puntos mod, no sé,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** a veces esto como que son errores, no sé si si sea así o o sea un error que de pronto tenga otro texto, que tuviese otro texto ahí como metido y y se perdió por algún tipo de eh no sé, de símbolos que no se puso como el peso o así.

**daniel Mateo ballesteros molina:** Listo. Vale, vale. Listo.

**Carlos Alberto Barriga Gamez:** Entonces sí sería como de pronto revisar el código si algo nos nos lo pasas y y vemos a ver qué tal porque si a veces sueo como con ldex que uno no se da cuenta y y hay como errores de de escritura, pero creo que eso sería como todas las las los cambios y creo que se deberían hacer

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** en en eso, en el de pruebas, porque restó bien, la verdad me pareció chévere y pues incluye como también eh en qué momento se va a aplicar cada prueba.

### **00:43:33** {#00:43:33}

**Carlos Alberto Barriga Gamez:** Al final está como ese cronograma. Ahí es importante de pronto a no sé si al cronograma general o lo que sea, sí, al cronograma general agregarle eso de pruebas y también lo que comentaba un poco a la hora de agregar las cuestiones de diseño, porque digamos en en el cronograma de de que de gira pues únicamente incluimos cosas de de código Por ahí hay algunas cosas que se nombraron de pronto de de los anteriores documentos que hemos hecho de de lo de los requerimientos, pero no se mencionan como cosas algo más detallado de cómo vamos a ir desarrollando el SAT y las otras los otros documentos que pide pues el el PDFs general que envió Elio con con todas las los requisitos del del software. Pues creo que si a por ese lado del plan de pruebas creo que ya estaríamos. Ahora el tema sería la división del trabajo.

**daniel Mateo ballesteros molina:** De podríamos entonces pasar al Gira porque el Gira igual tiene una propuesta Esta es línea de trabajo que se proyectó desde el principio.

### **00:44:56** {#00:44:56}

**daniel Mateo ballesteros molina:** Entonces, por otro lado sería como asignar tareas. Identifiquemos si esto pues tiene sentido o no o qué. Y chismoseamos a ver cómo nos va. Eh, encontré una llamada perdida suya.

**Carlos Alberto Barriga Gamez:** ¿Quieren que les comparto?

**daniel Mateo ballesteros molina:** Sí. Entonces, identifiquemos un poco las tareas que están pendientes y ya.

**Carlos Alberto Barriga Gamez:** Se supone que este era el sprint 2\.

**daniel Mateo ballesteros molina:** y a las 8 y y es que está como una hora

**Carlos Alberto Barriga Gamez:** Okay. El de la semana pasada,

**daniel Mateo ballesteros molina:** antes o media hora antes,

**Carlos Alberto Barriga Gamez:** básicamente.

**daniel Mateo ballesteros molina:** algo así.

**Carlos Alberto Barriga Gamez:** Contratos de eventos,

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** nombre IP Global.

**daniel Mateo ballesteros molina:** yo creo que ese plan en poker podemos pasarlo de una hecho.

**Carlos Alberto Barriga Gamez:** ¿Quiénes

**daniel Mateo ballesteros molina:** Ah, bueno, está más enterada que yo.

**Carlos Alberto Barriga Gamez:** se ha encargado eso?

**daniel Mateo ballesteros molina:** Si quieres deja, Carlos que es el proer.

### **00:45:57**

**daniel Mateo ballesteros molina:** Ah,

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** lo del SAT defin. ¿Quién sabe quién sería?

**Carlos Alberto Barriga Gamez:** La cosa es que aquí esto no sé si si mandarlo como al siguiente sprint o o qué hacer. ejercicio se puede hacer porque eso se va a perder básicamente

**daniel Mateo ballesteros molina:** la cita para madrugada.

**Carlos Alberto Barriga Gamez:** al pasar al siguiente sprint, ¿no? esa tarea que es la el siguiente sprint es donde está todo lo de

**daniel Mateo ballesteros molina:** Claro que yo hablé con el man y dijo que era todavía fácil para eso

**Carlos Alberto Barriga Gamez:** uy de desarrollo de la primera

**daniel Mateo ballesteros molina:** es 21\. Pero hay tres autos.

**Carlos Alberto Barriga Gamez:** y entonces para

**daniel Mateo ballesteros molina:** Listo. Dale F5. Ya lo moví al siguiente sprint con el

**Carlos Alberto Barriga Gamez:** Okay. Bueno,

**daniel Mateo ballesteros molina:** suyo.

**Carlos Alberto Barriga Gamez:** se actualizó solo.

**daniel Mateo ballesteros molina:** Ah, bien.

### **00:47:01** {#00:47:01}

**Carlos Alberto Barriga Gamez:** cuenta box alpaca brokero.

**daniel Mateo ballesteros molina:** De ahí solo me falta Sonar Cloud. Ah, Sonar Cube, perdón.

**Carlos Alberto Barriga Gamez:** Ahí está que como usted creando las las cuentas para que como conectarlas con con el servidor o qué.

**daniel Mateo ballesteros molina:** Sí, sí, sí. Y sí, exacto, justo así. Y ese ya está también el de las APIs, excepto Sanar Cube, que no eh me quedó grande, la verdad. No, no sé si alguien podría apoyarme en ese frente para el se

**Carlos Alberto Barriga Gamez:** Son cloud.

**daniel Mateo ballesteros molina:** y lo mandamos a al siguiente sprint. Entonces, bueno, ¿y mi mamá cómo estuvo hoy?

**Carlos Alberto Barriga Gamez:** ¿Cómo manda una cosa al siguiente?

**daniel Mateo ballesteros molina:** Yo lo hago en la pestaña de backlock y

**Carlos Alberto Barriga Gamez:** Okay. Ah, está marica.

**daniel Mateo ballesteros molina:** me permite como arrastrarlo.

**Carlos Alberto Barriga Gamez:** lo hace, lo hago. Ah, bueno, usted ya lo está haciendo.

**daniel Mateo ballesteros molina:** Sí.

### **00:48:07** {#00:48:07}

**Carlos Alberto Barriga Gamez:** Bueno, está de listo. Sería ya con que Alejandro la pase a verificado por lo que él es el el SCM master, creo. Y BPS pública con Docker, con post. Eso ya está, ¿no?

**daniel Mateo ballesteros molina:** PPS público con Sí.

**Carlos Alberto Barriga Gamez:** contratos de evento, nombres

**daniel Mateo ballesteros molina:** Ah, sí, Carlos, ¿tú tienes acceso al Google Drive?

**Carlos Alberto Barriga Gamez:** Ah, el Google Drive de que Eh,

**daniel Mateo ballesteros molina:** Sí, el proyecto. E creo que ahí hay una carpeta que llama entidad relación, creo que llama así. Y hay algunas propuestas de alguna entidad de relación de de cómo movernos. Entonces, hay un MD explicando un SBG como con la grafiquita y hay un archivo de persistencia casi en todos que es el el cómo funciona la RAM. entiendo que esto tenía que estar en el acta de constitución. Entonces, pues ahí le metí algo de mano.

**Carlos Alberto Barriga Gamez:** Esto no creo que no.

### **00:49:18** {#00:49:18}

**Carlos Alberto Barriga Gamez:** O sea, digamos lo de

**daniel Mateo ballesteros molina:** La entidad de relación creo que sí tenía que estar en el acta de Constitución.

**Carlos Alberto Barriga Gamez:** creo que eso es como el SA. Eso está porque el acta de construción es como más de contrato, creo. 2026\. Creo que es esta parte. Eh, punto de vista debe ser eso lo del punto de vista de modelo

**daniel Mateo ballesteros molina:** muy temprano empezar a

**Carlos Alberto Barriga Gamez:** relacional de la base de datos. Esto es de

**daniel Mateo ballesteros molina:** qué rebola. ¿Y

**Carlos Alberto Barriga Gamez:** Pero bueno, no importa, igual sirve porque de hecho creo que era como tarea de pues si había aparecido si era tarea como este sprint,

**daniel Mateo ballesteros molina:** por qué doblarse?

**Carlos Alberto Barriga Gamez:** pues irlo mejorando de pronto porque pues el acta de construyo está y bueno, yo de hecho se la había enviado supuestamente para firma, pero pues en fin, más no ha respondido.

**daniel Mateo ballesteros molina:** Creo que no va a responder nada.

### **00:50:25**

**Carlos Alberto Barriga Gamez:** A usted le firmó el acta del de la primera reunión que le imprime

**daniel Mateo ballesteros molina:** No, a mí no me no me respondió un c\*\*\*\*\*. Oiga, si tiene la oportunidad entonces mañana e igual le hace una consultica ahí.

**Carlos Alberto Barriga Gamez:** de que decía firmar eso

**daniel Mateo ballesteros molina:** Ah, sí, por ahí sí que si nos la devuelve firmada, por favor.

**Carlos Alberto Barriga Gamez:** va a tocar como mandarle un poco documentos que ahí porque se supone que iba a firmar esa suya y también el acta de constitución que le

**daniel Mateo ballesteros molina:** Y así estaba así que no No te alarma. No te alarman.

**Carlos Alberto Barriga Gamez:** envié yo. No. M.

**daniel Mateo ballesteros molina:** sin consultarle la otra mañana si si nos permite la atención

**Carlos Alberto Barriga Gamez:** Listo.

**daniel Mateo ballesteros molina:** también y la coloca en el grupo para estar todos

**Carlos Alberto Barriga Gamez:** Pues en ese sentido sería como revisar esas esos

**daniel Mateo ballesteros molina:** enterados deandelas.

**Carlos Alberto Barriga Gamez:** modelos relacionales como por

### **00:51:19** {#00:51:19}

**daniel Mateo ballesteros molina:** Ahí hay una tablita en rojo que suele estar en todos los modelos, que es que va a cargar Redis, que es la RAM.

**Carlos Alberto Barriga Gamez:** Dale, dale. Igual, pues aquí está pues el sí como los archivos de

**daniel Mateo ballesteros molina:** Hay que ah unas a las 9 de la noche.

**Carlos Alberto Barriga Gamez:** descripción de todo eso. Bueno, entonces en ese sentido esa tarea que la mandamos al siguiente sprint o

**daniel Mateo ballesteros molina:** Eh, ¿qué? Perdón, ¿qué es? Contrato de eventos, nombre payat, modelo relacional versión uno en tercera forma normal. Eh, es que sí, para mí no, eso no deberíamos agarrarlo tan a la ligera. Sí, mandémoslo al siguiente sprint a ver qué nombre. Si quieres yo lo mando. S12, S212.

**Carlos Alberto Barriga Gamez:** 12\. Sí.

**daniel Mateo ballesteros molina:** Ya. Sí. Y con eso entonces, ¿quién es el SCM? Que pase listo verificado y cerramos ese sprint.

### **00:52:40** {#00:52:40}

**Carlos Alberto Barriga Gamez:** Alejandro, parece usted lo puede hacer como ahorita o o lo hago yo,

**Alejandro Nuñez:** Listo. Eh,

**Carlos Alberto Barriga Gamez:** no sé.

**Alejandro Nuñez:** sí, no, no, si quieres ya lo hago. Ya acabé de llegar. Entonces,

**Carlos Alberto Barriga Gamez:** Epa,

**Alejandro Nuñez:** ya prendo el computador y lo hago.

**Carlos Alberto Barriga Gamez:** porque es que sí creo que ahí aparece como el el flujo de todo lo que uno hace,

**daniel Mateo ballesteros molina:** Porque

**Carlos Alberto Barriga Gamez:** como quién mandó cada cosa a dónde.

**daniel Mateo ballesteros molina:** sí,

**Alejandro Nuñez:** Ah, ok. Ok. Listo.

**daniel Mateo ballesteros molina:** entonces voy voy a leer un poco las tareas que están pensadas para para este sprint, digamos, con esa primer e primer cronograma programa que se hizo alguna vez, que entonces el INF01, que es el de Java de autenticación que sea con el enrutamiento de API asterisco con la validación del JWT, esa es como una tarea del INF02, que a mí se me olvidó cuál es. j\*\*\*\*, tanto con esos hij p\*\*\*\* nombres y que se me olvide el INF02, que es todo el tema de mercados.

### **00:53:41**

**daniel Mateo ballesteros molina:** es eh la definición de los points de crítico y de soporte con las acciones y eventos, el DLQ y los Shovel. Este es todo el tema de eventos. Eh, S3 es Outbo transaccional e inbox con el evento ID

**Carlos Alberto Barriga Gamez:** M.

**daniel Mateo ballesteros molina:** reutilizables. Esto es lo de compra y venta de de acciones y que se nos vaya para para el Rabit MQ sin que se toteen las cosas. El S304 es MS01 e modelo de identidad en tercera forma normal, usuario, roles, estados e intereses. Digamos que en el S2 lo que teníamos debería ser un borrador y aquí sí, entonces deberíamos eh tener como todo el entidad de relación formal que se va a entregar. el registro de usuarios tanto para bueno, ese es el 05 para nosotros como para Alpaca. El 06 eso, la crearlo en Alpaca. El 07 inicio de sesión emisión de JWT y JWKS, que es un JWT pero encriptado con una K de seguridad.

### **00:54:52**

**daniel Mateo ballesteros molina:** Eh, el 08 es el multifactor de autenticación con código hasheado. Hm.

**Carlos Alberto Barriga Gamez:** No.

**daniel Mateo ballesteros molina:** Y eso se tiene que notificar con el microservicio número cinco, que es por el point del eh sí, por el microservicio 5, que es, ¿no?, con la base de datos 5 y el ocho es el de notificaciones. El 09 es la administración de usuarios internos, roles y estado. El 10 es el catálogo de mercados y acciones con estado abierto y cerrado. El 11 es la cotización de una acción con caché. El 12 es registro, login multifactor, dashboard por intereses. El 13 es pruebas de integración con INC01 y cobertura LMS01. Esto no sé qué es. Ah, pues las pruebas de integración y cobertura e y el review con el cliente, que entonces contábamos que fueras 27, pero pues yo creo que esa tareíta se va a archivar. Esas son como todas las tareas de este primer sprint que responden mucho al a la línea de trabajo global que tenemos y es otra propuesta de cómo movernos.

### **00:56:09** {#00:56:09}

**daniel Mateo ballesteros molina:** En general todos estaríamos tocando el microservicio uno y el microservicio dos. algo microservicio 5 que ya está bastante configurado. Quedó a la espera de que me digan si les conecto el número de celular de que tienen ahí en WhatsApp al Tulío para que hagan las pruebas. M.

**Carlos Alberto Barriga Gamez:** Sí, yo creo que es buena idea como tener todos el celular para sí que cada uno pueda probar la idea.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** Eso es como tipicación de ¿qué? Como de para la creación de cuenta o cómo es.

**daniel Mateo ballesteros molina:** Eh, el multifactor de autenticación es esto del autenticator, ¿no? que a ti te llega, o bueno, no la autenticatoritor es de otra forma, pero que a ti te llega como un código al celular o al correo y luego lo conectas al te lo inyectas a la sesión y ahí te deja entrar.

**Carlos Alberto Barriga Gamez:** Okay. Sí,

**daniel Mateo ballesteros molina:** Eso es él.

**Carlos Alberto Barriga Gamez:** creo que es buena idea meter todos los los números ahí, pues para que cada uno pueda probar y todo.

### **00:57:22**

**Carlos Alberto Barriga Gamez:** Sí, pues está interesante. Sería

**daniel Mateo ballesteros molina:** Y esta es una propuesta de cómo movernos, digamos, a partir de tareas puntuales en este periodo de tiempo. De aquí yo igual ya tengo como algunas tareas avanzadas como pues el microservicio 5co temas de notificaciones y del microservicio un creo creo creo que todo el tema de logueo e multifactor de autenticación todavía no lo tengo configurado, pero bueno.

**Carlos Alberto Barriga Gamez:** Espere, espere, espere. Ya no escuché. ¿Qué? ¿Qué?

**daniel Mateo ballesteros molina:** programando

**Carlos Alberto Barriga Gamez:** Ah, pues igual como que para asignar estas tareas, no sé si debería como irse alguna persona para solamente un microservicio o de A2. Eh, digamos estos dos S34 y 05 0708\. Bueno, en cuanto a los microservicios,

**daniel Mateo ballesteros molina:** H,

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** no lo encuentro porque aquí, digamos, lo que yo haría sería una vez finalizado el sprint empezar a darle em a asignar tareas a cada uno.

### **00:59:01** {#00:59:01}

**daniel Mateo ballesteros molina:** Y esta era una propuesta que yo hice como muy desde el principio, bien sujeta a cambios porque las cosas cambian y los frentes de trabajo van cambiando. Entonces, no sé la queé opina en concreto.

**Laura Culma:** No, pues ahí con ese cronograma que tenemos en J me parece bien lo que dices.

**Carlos Alberto Barriga Gamez:** La descripción de estas tareas está en algún lado en específico

**daniel Mateo ballesteros molina:** Creo que en Giro no las puede abrir. Mir

**Carlos Alberto Barriga Gamez:** de Picaco. Sí, como de de tarea pequeña, tarea pequeña. planeación con gran manera.

**daniel Mateo ballesteros molina:** O sea, de haber una descripción, hay una descripción, pero está bien del c\*\*\*\*\* y no dice absolutamente nada.

**Carlos Alberto Barriga Gamez:** Sí, como para orientarse un poco, eh, Eh,

**daniel Mateo ballesteros molina:** Sí, yo podría extender un poco más las descripciones, pero me gustaría saber si la visión que tenía Laura se parece a esto. Lo otro que estaba viendo era que el primer stream está el primer sprint está tal vez un poco ligero.

### **01:00:32** {#01:00:32}

**daniel Mateo ballesteros molina:** Entonces, no sé si igual podamos traernos tareas del otro sprint para que podamos trabajar un poco más en paralelo,

**Carlos Alberto Barriga Gamez:** el primer Ah.

**daniel Mateo ballesteros molina:** porque todo esto es como

**Carlos Alberto Barriga Gamez:** O sea, se refiere a este sprint que viene, o sea, a esta parte ya el primero desarrollo, ¿si? No a los de planeación.

**daniel Mateo ballesteros molina:** porque el primero desarrollo, si no fuera por la documentación que hay que hacer,

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** que se nos quedó sprint me parece un poco ligero, entonces podríamos traernos tareítas muy puntuales del siguiente sprint e para que cada uno tenga algo que hacer, porque eso de loguearse, multifactor de autenticación, el no sé qué, todo eso es como una tarea grande, ¿no? No sé si sean como tareitas o no sé qué opinen.

**Carlos Alberto Barriga Gamez:** Inicialmente sería dividir de pronto estas tareas, ver cómo dividimos estas tareas de este sprint, de este específicamente sprint tres, según lo que dice aquí, eh, y ver cómo también metemos cosas de diagramación ahí.

### **01:01:53** {#01:01:53}

**Carlos Alberto Barriga Gamez:** Bueno, aquí aparece el SAT, ya metimos aquí lo del SAT, que es como uno de los documentos que hace falta desarrollar. Sería ver, pues hacer la división específica como de tareas de de cómo vamos a irlo trabajando,

**daniel Mateo ballesteros molina:** Ok.

**Carlos Alberto Barriga Gamez:** porque son son varias varios ítems que toca desarrollar, varias vistas. dinámicas estáticas de casos de uso, bueno, de despliegue e a secuencia, actividades, clases, si no sé qué proponen de pronto para dividir esto, porque pues sí creo que es como buena idea irlo dividiendo. así por el lado del girira y precisamente como para que haya una

**Alejandro Nuñez:** Sí, yo estoy en eso te acuerdo.

**Carlos Alberto Barriga Gamez:** trazabilidad con el que gira tenga una trabilidad

**Alejandro Nuñez:** Ah.

**Carlos Alberto Barriga Gamez:** y si lo llega a preguntar pues que no sea diferente.

**daniel Mateo ballesteros molina:** Yeah.

**Carlos Alberto Barriga Gamez:** Yeah. sea a lo que hicimos. Esa cosa es dividir esto y bueno, ahí sí ver qué tareas traemos del siguiente sprint.

### **01:03:14** {#01:03:14}

**daniel Mateo ballesteros molina:** Entonces, no sé, Alejandro si ya finalizó el

**Alejandro Nuñez:** No, estoy en eso ya. Ya estoy en eso.

**daniel Mateo ballesteros molina:** Ya. Sprint.

**Alejandro Nuñez:** No me demoro ni 2 segundos. Listo, ya.

**daniel Mateo ballesteros molina:** Todo pasa verificado y cerramos sprint.

**Alejandro Nuñez:** Y cerramos experiencia correcta.

**Carlos Alberto Barriga Gamez:** Yo nunca vi como Oh, no me acuerdo, no tengo referencia al sprint No,

**daniel Mateo ballesteros molina:** Pasaron cosas.

**Carlos Alberto Barriga Gamez:** en efecto.

**Alejandro Nuñez:** Lo que me da curiosidad es que aparece como que se guarda en algún lado como una retrospectiva. Eso,

**Carlos Alberto Barriga Gamez:** Sí,

**Alejandro Nuñez:** ¿dónde se guardará?

**Carlos Alberto Barriga Gamez:** eso.

**Alejandro Nuñez:** Porque es que le acabo de cerrar el sprint y me aparece como que si quería guardar una una pues eso de retrospectiva, pero pues dónde se guardará eso?

**Carlos Alberto Barriga Gamez:** algo así como creo que es como este resumen, me parece, no sé,

**Alejandro Nuñez:** Ah,

**daniel Mateo ballesteros molina:** C

**Alejandro Nuñez:** es como

**Carlos Alberto Barriga Gamez:** pero en ese sentido no, eso también es una tarea entender bien, aprender a utilizar bien girira.

### **01:04:23** {#01:04:23}

**Carlos Alberto Barriga Gamez:** E que me da, digamos, Sprint 1, Mateo, se incluyó en este gira o o simplemente se omitió.

**daniel Mateo ballesteros molina:** O sea, el sprint 1 en teoría existió, o sea, como quien dice, hubieron tareas y y algunas se hicieron y otras se perdieron, pero no tengo la menoría de eso, ¿dónde estará? Por ejemplo, esas dos en curso, yo creo que son del sprint 1\. A ver, preguntémosle como a Gemini o a Google, no sé.

**Carlos Alberto Barriga Gamez:** Parece aquí. Espera a ver. Semana 4\. Creo que lo puedo ordenar. Bueno, las últimas que aparezcan, vean, sprint uno. Ah, bueno, todos los mandó verificar. Okay, vean. Sí, vean. Sí, sí, como que para llegar a eso, entonces uno se mete aquí a resumen, eh, se mete a e aquí aparece resumen de estados, ver todas las actividades y aquí hay como un filtro, pero bueno, espera a ver si puedo filtrar como para que se vea primero No. que quiero ver primero las como en orden porque me está mostrando solamente.

### **01:06:13** {#01:06:13}

**Carlos Alberto Barriga Gamez:** Bueno, en fin, al final de aquí de toda esta lista, bajando, bajando, bajando, aparecen los el primer sprint que si cargara reunión de arranque. Según eso está verificada configuración Gibra, diagrama dominios, patrones arquitectónicos, especificación, requerimientos, casos de uso, definición determinado. Este documento en específico, no sé, creo que eso no toca entregarlo porque me acuerdo que por ahí había una plantilla de eso. Eso no aparece como entre los entregables de de él,

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** pero bueno,

**Alejandro Nuñez:** parce si quiere colóquele donde dice agrupar, donde dice agrupar al lado del filtro y busque sprint y ahí como que se

**Carlos Alberto Barriga Gamez:** agrupar

**Alejandro Nuñez:** agrupa por sprint,

**Carlos Alberto Barriga Gamez:** parcero. Está pero manito volando.

**Alejandro Nuñez:** aunque igualmente la El sprint un y dos aparece como sprint terminado, pero pues igual como que se para de los otros, aunque sea. No.

**Carlos Alberto Barriga Gamez:** Sprint completado. Bueno, entonces ya sabemos cómo acceder a las tareas vijas y creo que se pueden, no sé si se pueden modificar.

### **01:07:30**

**Carlos Alberto Barriga Gamez:** Yo puedo pasar esto. Ah, sí, se puede modificar. Eh, bueno, especificación. Bueno, entonces sí existió un primer sprint y está como aunque no aparezca sin nada persona. Okay. Toca revisiones respectiva. ¿Quién hace eso? Eso lo hace el Screwter. Ahí fue logra cronograma versión dos. Eso es backlock.

**Laura Culma:** en ese revisión y retrospectiva que hay que hacer, o sea,

**Carlos Alberto Barriga Gamez:** No, esto eran estoy poniendo los las personas asignadas del del primer sprint. No,

**Laura Culma:** Ah,

**Carlos Alberto Barriga Gamez:** entonces no hemos definido nada de eso.

**Laura Culma:** ok.

**Carlos Alberto Barriga Gamez:** Es que aquí hasta ahora pude acceder como logramos acceder al primer sprint o

**Laura Culma:** Ş.

**daniel Mateo ballesteros molina:** Yeah.

**Carlos Alberto Barriga Gamez:** básicamente a los sprints que ya pasamos. manual de aplicación. Eso lo hicieron como con Laura y el Androis terminado también pasos de uso también se requerimientos.

### **01:08:54**

**Carlos Alberto Barriga Gamez:** Uy, se supone que aquí teníamos un documento Patrones arquitectónicos. Patrones arquitecto. Sí, se usaron, ¿no? Patrones arquitectónicos.

**Alejandro Nuñez:** No.

**Carlos Alberto Barriga Gamez:** Pues si utilizó una arquitectura, pero como tal eh arranque que soo figuración gira. Eso sexualmente Hm. Pero sí, en definitiva, es como un patrón arquitectónico, No, pues en teoría sí que es como la arquitectura. Sí. Y pues creo que ya.

**Laura Culma:** Chicos, ya puse el documento de pruebas en PRS,

**Carlos Alberto Barriga Gamez:** Gracias.

**Laura Culma:** ¿vale? M.

**Carlos Alberto Barriga Gamez:** Bueno, ya sería de irnos esto. H Divirnos

**Laura Culma:** ¿Qué más faltaría de todo? ¿Algo más?

**Carlos Alberto Barriga Gamez:** las tareas de si encontraron alguna forma de dividirnos las tareas de eso del del gira. Esp,

**Alejandro Nuñez:** Ahora sí, ¿cuándo vamos a iniciar el otro sprint?

**Carlos Alberto Barriga Gamez:** espera que rebajito. Sí,

### **01:12:30** {#01:12:30}

**daniel Mateo ballesteros molina:** Yo yo creo que la conclusión a la que llegamos es que e al principio los SPR se plantearon con reuniones con el cliente y en definitiva eso va a ser demasiado aleatorio. Vámonos semana a semana, como dice el sprint. Esta sería pues la tercer semana del tercer sprint y ya si nos reunimos con el cliente pues la putería. Pero entonces no vamos a cerrar sprint por por reunión, sino por semana. Y el product owner y el Scroll Master se van eh rotando para en función

**Alejandro Nuñez:** Okay.

**Carlos Alberto Barriga Gamez:** ¿Cuál?

**daniel Mateo ballesteros molina:** del de la reunión con el cliente,

**Alejandro Nuñez:** D sprint.

**daniel Mateo ballesteros molina:** ¿no?

**Carlos Alberto Barriga Gamez:** ¿Cuál fue la pregunta de Alejandro?

**daniel Mateo ballesteros molina:** las 30

**Alejandro Nuñez:** Ya no recuerdo, par.

**Carlos Alberto Barriga Gamez:** Acaba de preguntar algo, pero lo escuché muy bajito, parce.

**Alejandro Nuñez:** Sí, pero no no recuerdo.

**daniel Mateo ballesteros molina:** cuand empezaba, cuándo empezaba el otro sprint.

**Alejandro Nuñez:** Ah.

**daniel Mateo ballesteros molina:** Yeah.

**Alejandro Nuñez:** Eso sí.

### **01:13:28** {#01:13:28}

**Carlos Alberto Barriga Gamez:** Sí, como hacerlo con respecto a las tareas, porque yo no sé también otra cosa de pronto que les quería comentar, no sé si en el acta de Constitución quitar esto de hay una cosa que dice que vamos a reunirnos y vamos a hacer retrospectiva los sábados.

**Alejandro Nuñez:** Sí, parce,

**Carlos Alberto Barriga Gamez:** No sé.

**Alejandro Nuñez:** pues más que quitar es como pues no lo estamos haciendo, pero pues igual no entiendo para qué quitarlo. O sea, pues no tiene como forma de verificar eso o sí.

**Carlos Alberto Barriga Gamez:** Pues de pronto por el si uno menciona esto sería como que fuera otra acta de esa reunión de retrospectiva,

**Alejandro Nuñez:** Ah,

**Carlos Alberto Barriga Gamez:** pero es como por eso.

**Alejandro Nuñez:** ok. Ok.

**Carlos Alberto Barriga Gamez:** No sé si en algún momento se ponga muy fastidioso con respecto a esa parte, como que no sé, pues ahí decía que hicieran que iban a ser retrospectivas. Pero no hay no Ok. con respecto a la reunión con cliente, mañana vamos a cambiar algo o presento únicamente lo que tenía de pronto en la presentación y Y más como es que también el cómo se llama, pero no hay no tengo la Sí, también presento lo que está como ya la primera página web.

### **01:15:36** {#01:15:36}

**Alejandro Nuñez:** Ah, el IP, el link. Sí, pues yo creo que podría ser,

**Carlos Alberto Barriga Gamez:** Ah, de ahí.

**Alejandro Nuñez:** la verdad. me parecería como pues también como para escuchar al cliente y ver como si sugiere algo o algo así, digo yo.

**Carlos Alberto Barriga Gamez:** Porque eh de esa pues hay algunas que sí sirven, hay otras que no, no. O sea, digamos, esta está principal que sirve, pero si ya uno se mete, bueno, está esta y se puede iniciar sesión, se puede iniciar sesión como inversionista, pero ya si se dan cuenta acá ya hay páginas pendientes y eso

**Alejandro Nuñez:** Sí, no, pues eso es normal porque no están los paneles, pero pues, o sea, lo principal yo creo que sí le podría preguntar que qué piensa y cosas así.

**Carlos Alberto Barriga Gamez:** sería como esta la base y ya decirle como que teniendo en cuenta que esta va a ser la base, pues mostrar las los colores de las plantillas que están en la diapositiva y que elija,

**Alejandro Nuñez:** Exactamente.

**Carlos Alberto Barriga Gamez:** ¿sí o no?

### **01:16:39**

**Alejandro Nuñez:** Y también comentarle lo que acaba de enviar Mateo de que pues ya tenemos dominio también pues comentarle esa parte.

**Carlos Alberto Barriga Gamez:** Sí, de hecho, pues eh como estaba entre las tareas que que aparecían en el mm en el cronograma,

**Alejandro Nuñez:** Sí, como que en los compromisos y

**Carlos Alberto Barriga Gamez:** en el cronograma. Entonces, pues no sé, pues que aquí ya se, bueno, el SAT versión no se hizo, pero bueno, la VPS pública, eh, pues con su respectiva dirección y que ya vamos a seguir pues con este otro sprint. Sí. Y entonces, no sé, vamos a cambiar algo de todo lo que se le va a presentar a él que teníamos planteado, presentarle el cronograma, los costos, los mocaps, las opciones de logo, las propuestas de perfilamiento del nivel de riesgo. Okay. y las preguntas.

**Alejandro Nuñez:** Pues a mí en lo personal me parece que todo está bien para presentar.

**Carlos Alberto Barriga Gamez:** Ok.

**Alejandro Nuñez:** No sé si faltaría algo más.

**Carlos Alberto Barriga Gamez:** de pronto, bueno, no sé cuánto tiempo de pero

### **01:18:02**

**daniel Mateo ballesteros molina:** Voy a iniciar el sprint.

**Alejandro Nuñez:** Listo. Gracias.

**Carlos Alberto Barriga Gamez:** entonces no sé si aquí le añadamos algo más esa reunión con cliente o no. Ya, ya te,

**Alejandro Nuñez:** Pues para para mí así como está está excelente. Lo único pues es mostrar como lo que habíamos dicho de la página y ya. De resto me parece excelente.

**Carlos Alberto Barriga Gamez:** no sé,

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** los demás porque sí creo que hay que darle prioridad como a las preguntas que que queríamos

**Alejandro Nuñez:** no sé qué no.

**Carlos Alberto Barriga Gamez:** resolver.

**Alejandro Nuñez:** Y además hay que medir el tiempo porque siempre hay hartas cosas y creo que el tiempo va a ser apenas.

**Carlos Alberto Barriga Gamez:** Acá a veces siento que son muy pocas cosas. ¿Cómo? O sea, siento que el tiempo se me se va a ir muy rápido, pero no sé. Sí, o sea, en fin. Pero cuando ya uno está ahí, pues cambian las cosas y se demora más y todo.

### **01:18:53** {#01:18:53}

**Alejandro Nuñez:** Sí, sí, sí.

**Carlos Alberto Barriga Gamez:** H

**Alejandro Nuñez:** Pues no sé si les parezca que empecemos como a mirar las actividades para el chira, o sea, como lo de ya empezar a dividir los trabajos y pues ya eso sería lo último de la reunión, Yeah.

**Laura Culma:** Sí. Pip.

**Carlos Alberto Barriga Gamez:** Sí, parece Good.

**daniel Mateo ballesteros molina:** H. Entonces creo yo, Carlos, que repasemos el gira, vamos tarea por tarea y la vamos rifando. Yo estoy tomando algunas de las que por ahí he avanzado un poquito, pero nada, eso.

**Carlos Alberto Barriga Gamez:** Entonces comparto. Lo muestro que con el Ah, okay. en el backlob o en Yo creo que sí. Usí está como más incómodo verlo. Bien. ¿Cómo vivimos?

**daniel Mateo ballesteros molina:** Y si quieres ve uno por uno. Empecemos con las que se arrastraron a este sprint. Yeah.

**Carlos Alberto Barriga Gamez:** El SAT generalidad, motivadores, restricciones y escenarios de calidad. ¿Me escuchan?

### **01:22:39** {#01:22:39}

**Alejandro Nuñez:** Sí, sí.

**Carlos Alberto Barriga Gamez:** Eh, el SAT como la primera versión del SAT.

**Laura Culma:** Eh,

**Carlos Alberto Barriga Gamez:** qui yo hago eso.

**Laura Culma:** si quieren yo hago eso.

**Carlos Alberto Barriga Gamez:** Ah, okay.

**Laura Culma:** Uy, sí, pero es esa versión uno generaría es stakeholders, motivadores. Okay. Sí.

**Carlos Alberto Barriga Gamez:** Aquí el problema es como que esta versión incluye como muy poquitas cosas y en el resto de experien me parece que no se vuelve a mencionar o toca revisar. Entonces, pues

**Laura Culma:** Yo creo que más bien intentaría adelantar lo posible del SAT para no j\*\*\*\* con eso después y más bien enviárselos también para que me digan qué les parece y así. Pero si quieren yo me encargo de eso,

**Alejandro Nuñez:** Listo.

**daniel Mateo ballesteros molina:** ¿Quieres apoyo? Yeah.

**Alejandro Nuñez:** Gracias.

**Laura Culma:** ¿eh? No, no, más bien hago eso y ustedes eh miran otras cositas, pero no, no creo. más bien el apoyo es cuando yo lo termine,

**Carlos Alberto Barriga Gamez:** M.

**Laura Culma:** que me hagan un buen review de lo Sí, como siempre lo hacen, de qué les parece, de qué cosas y así.

### **01:24:10**

**Carlos Alberto Barriga Gamez:** La siguiente es infost crítico y soporte exchange. acción es esa

**Alejandro Nuñez:** Eso, ¿a qué se refiere exactamente?

**Carlos Alberto Barriga Gamez:** Mateo. ¿Se acuerda a qué se refiere esta? M.

**daniel Mateo ballesteros molina:** La verdad es que no. Permítame entonces busco el Redmi y les cuento qué son esos en points.

**Alejandro Nuñez:** Ok.

**Carlos Alberto Barriga Gamez:** Yo no sé si estoyendo eso.

**daniel Mateo ballesteros molina:** tratos. Dice,

**Carlos Alberto Barriga Gamez:** Ay.

**daniel Mateo ballesteros molina:** hay una serie de eventos publicados en Rabit MQ eventos eh con notebooks y hay como varios modos, el mercado abierto, el mercado cerrado, el horario de mercado cambiado, como todo este tipo de situaciones está en barra crítico y en barra a soporte que son eh la liberación de las órdenes encoladas. Hm. Y ya por ahí hay un temita de caché, pero tiene cara que es como toda esta gestión de de los mercados e si están abiertos o no.

### **01:26:17**

**Carlos Alberto Barriga Gamez:** Es documento lo que está leyendo, ¿en dónde lo tiene usted?

**daniel Mateo ballesteros molina:** Eso está en el Redmi del GitHub del Proyecto 2\. Sí, en la estructura de cada proyecto hay dos archivos importantes, el contratos.md y el Redmi. El Redmi te indica más o menos eh cuál es la dirección del proyecto, qué hace, cómo se hace y demás. ¿Cuál es el objetivo del microservicio concreto? Ah, y qué tecnologías utiliza. te hablo un poco de las lógicas internas que tiene y el cómo correrlo y el eh y demás elementos, ¿cierto? Eso por un lado y por otro los contratos viene con los points que es el MS02, creo. Eh, viene con los points concretos que es que creo que el MS02 está solo inicializado. Hay un proyecto de Jango y sí, está super olvidado. Y ahí hay dos archivos, el Redmi y el contratos.md. Todos los proyectos tienen el Redmi y los contratos. Los contratos están vacíos en realidad, solo sale el nombre del point y y a qué deberían hacer

### **01:27:48**

**Carlos Alberto Barriga Gamez:** ¿Qué significaba INF?

**daniel Mateo ballesteros molina:** infraestructura.

**Carlos Alberto Barriga Gamez:** Y esa es 02, o sea, tiene que ver con el microservicio,

**daniel Mateo ballesteros molina:** Mateo si

**Carlos Alberto Barriga Gamez:** o sea, infraestructura 02 sería que microservicio 2 Oh.

**daniel Mateo ballesteros molina:** infraestructura 02\. En mis cuentas infraestructura 02 será elex catálogo de arquitectura. catálogo de arquitectura, la serie de points.

**Carlos Alberto Barriga Gamez:** Second eso. Si son varias vainas como que uno no conoce realmente a qué se refiere todo y pues su alcance y todo, ¿eh? INF02.

**daniel Mateo ballesteros molina:** Está rico. Yo le echaría máscita, pero está rico. Ah, puede ser. A ver cómo queda. Bueno, a ver. Está.

**Laura Culma:** O por qué no más bien para el miércoles cada uno, bueno, ¿cuántas tareas son? Y cada uno escoge de día a dos y ya. O bueno, depende de las tareas para revisar eso porque hay que habrá que

### **01:29:33**

**Carlos Alberto Barriga Gamez:** Se pone

**Laura Culma:** revisar bien eso del documento y demás.

**Alejandro Nuñez:** Sí, estoy de acuerdo porque pues, o sea, si estamos como asignando como tareas ahí mirando así, diría que el miércoles podríamos como ya venir con eso preparado. No.

**Laura Culma:** Sí, si la miramos así no acabamos nunca la reunión.

**Carlos Alberto Barriga Gamez:** Se supone que cada,

**Laura Culma:** M.

**Carlos Alberto Barriga Gamez:** o sea, no sé, es que es inf Pres. estructura 02, pero en qué en qué repositoriría porque digamos, no sé, plateo, parece aquí tengo como abierto,

**daniel Mateo ballesteros molina:** Infraestructura 02 es el Rabit MQ.

**Carlos Alberto Barriga Gamez:** digamos, si se da cuenta, acá tengo estoy compartiendo pantalla y tengo abierto el el catálogo de la arquitectura y ahí estoy en esa sección de la infraestructura 02,

**daniel Mateo ballesteros molina:** Mm.

**Carlos Alberto Barriga Gamez:** pero bueno,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** eso iría en dónde, o sea, en qué repositorio.

**daniel Mateo ballesteros molina:** Lo que pasa es que como es infraestructura y no vamos a a manejar la infraestructura desde adentro del servidor,

**Laura Culma:** Ah.

### **01:30:31** {#01:30:31}

**daniel Mateo ballesteros molina:** digamos, lo que deberíamos hacer debería ser entrar por credenciales SSH al servidor, ver la terminal y instalar Rabit MQ y configurarle las salidas, entradas, los points y demás,

**Carlos Alberto Barriga Gamez:** Oh.

**daniel Mateo ballesteros molina:** pero eh como estamos usando Anibol, pues no hace falta y configurando el reposit itorio de de ansol de despliegue se puede configurar el el rabbit MQ. Eso es particularmente difícil, eh, como muy enredado, me preocupa. Entonces, eh, ¿les parece si lo tomo yo también?

**Carlos Alberto Barriga Gamez:** Okay. Sí, sí, digamos. Okay. Listo. Pero en el ¿Cómo se llama? En el archivo de LAN también usted puede hacer la instalación del RQ MQ, perdón,

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** o digamos primero tocaba instalarlo directamente,

**daniel Mateo ballesteros molina:** exacto.

**Carlos Alberto Barriga Gamez:** no sé, como un subt su aptal.

**daniel Mateo ballesteros molina:** No, desde el mismo ansible se puede.

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** El ansible en general tiene dos modalidades, las task y los defaults.

### **01:31:42**

**daniel Mateo ballesteros molina:** Las TAS son tareas que se ejecutan una única vez y se suele hacer todo eso. Instalación de paquetes, configuración de paquetes, estructuras de paquetes y luego los defaults son como las configuraciones puntuales que se le hace a cada frente de trabajo. Esa es como la lógica del anel dentro de roles.

**Carlos Alberto Barriga Gamez:** Ah.

**daniel Mateo ballesteros molina:** Sí. Si quieres rápidamente inventory es son las variables, no hay nada en realidad,

**Carlos Alberto Barriga Gamez:** Voy, voy, voy.

**daniel Mateo ballesteros molina:** no necesario que entres. Bueno, sí, no hay mucho. Todo lo que hay son las variables. Hm. Que hay de dos tipos, eh, la IP de producción y un poco de de variables ahí que son como e la contraseña del sudo y y cómo ejecutan localmente las pruebas y dos cositas por ahí. inventories variables. Lo importante está en roles. Los roles son e los frentes de trabajo de configuración de del servidor.

### **01:32:52**

**daniel Mateo ballesteros molina:** Entonces, por ejemplo, está eh acciones en realidad no tiene nada, creo. está particularmente vacío. Ah, no, Acciones UD lo que hace es que crea la crea las carpetas correspondientes a toda la arquitectura. Entonces, si te vas a a defaults, en defaults otra vez tienes las variables y en Task tienes eh las tareas puntuales. En Task lo que hace es que crea la carpeta configuración, certificados, logs, backups, despliegue y a cada uno le asigna un código. Esos códigos, no sé si ustedes conocen el CH, e, que es el la forma de cambiarle los permisos a un archivo en Linux, pues esa es la nomenclatura que tiene. Esto viene, o sea, todo esto que parecen variables viene o del archivo de inventario o de main. YML de acciones UD y ese está pues particularmente vacío. M hay uno que se llama, bueno, cada uno hace algo diferente, ¿no? El defaults lo que hace es que inicializa la zona horaria y agrega el archivo punto swap, que es como una forma de aumentar la RAM virtualmente, porque si sufre el servidor de algo es de RAM.

### **01:34:09**

**daniel Mateo ballesteros molina:** Ah, y no hace mucho en realidad. Esa es la base, las bases de datos. Ahí hay bastantes más cosas. Hm. De vuelta los defaults son como variables. Los archivos son como los algunos plugins que se utilizan de Rabit MQ. E los handlers son eh versiones del docker porque pues en el fondo las bases de datos están dockerizadas y así uno a uno. Entonces en general el anible tiene control absoluto sobre la máquina virtual. Toca pues leerlo despacito. Lo que si es importante es el NJ Next, la carpeta NJ Next porque tiene los creo que en los task tiene no no me acuerdo dónde es que está eso, pero está el archivo de de configuración del Enginex y eso es importante porque entonces cadapoint que uno haga en un back va a tener que eh redireccionarlo en en el NJ next y ya. Y pues eso, toca leerlo despacito, pero leerlo es básicamente un para un paso de explícame más o menos esto de qué se trata y y demás y ya

### **01:35:30** {#01:35:30}

**Carlos Alberto Barriga Gamez:** Y todos los que hablen como infraestructura sería modificar el anol,

**daniel Mateo ballesteros molina:** esto.

**Carlos Alberto Barriga Gamez:** o sea, como ese repositorio anciol básicamente.

**daniel Mateo ballesteros molina:** Correcto.

**Carlos Alberto Barriga Gamez:** Y okay.

**daniel Mateo ballesteros molina:** Todo lo que diga Docker no es en el repositorio de anible, sino en el repositorio de despliegue.

**Carlos Alberto Barriga Gamez:** Box transaccional inbox

**daniel Mateo ballesteros molina:** Hm. M.

**Carlos Alberto Barriga Gamez:** con el Nitri.

**daniel Mateo ballesteros molina:** Bueno, hágale pues. Eh, vamos ligeros. Eh, 03 S30 se va Carlos. S304 todo el modelo de identidad en tercera forma normal. Esto es un tema de documentación, pero es como muy de muy de todo el sistema de autenticación que es como todas mis tareas, me lo llevo yo. Todo el toda la creación de cuenta de alpaca broker API y al consumir usuario registrado. Eh, eso va en el microservicio 05\. Eso entonces e va para no sé si Alejandro Laura eh

### **01:36:41** {#01:36:41}

**Alejandro Nuñez:** Eh,

**daniel Mateo ballesteros molina:** Alejandro listo.

**Alejandro Nuñez:** yo yo te

**daniel Mateo ballesteros molina:** El multifactor de autenticación hasheado con la notificación se va para Laura que me gustaría tomar ese, pero para Laura. El catálogo de mercados acciones si está abierto o cerrado se va para Carlos. Ah, la cotización de una acción en el caché. Y la siguiente es e el pronen. No sé entre Alejandro y Laura quién quiere hacer pron en este sprint.

**Alejandro Nuñez:** Uy, pues ahí sí realmente a mí no me gusta el fronto, entonces no sé si lo puedas hacer,

**daniel Mateo ballesteros molina:** Laura le ganaron.

**Laura Culma:** Vale,

**Alejandro Nuñez:** por favor.

**Laura Culma:** está

**daniel Mateo ballesteros molina:** Alejandro entonces queda con la cotización de una acción en caché y Laura queda con el fronten.

**Alejandro Nuñez:** Listo.

**daniel Mateo ballesteros molina:** Es importante que todos los points que hagamos tienen que quedar documentados, ¿no? En un si no en un MD en un Ah, se me olvidó cómo se documentando SPS. Eh, e con swager, con swagers, con swagers, con swager.

### **01:37:55** {#01:37:55}

**Alejandro Nuñez:** Ah, sí, sí, en en los docs. Sí.

**daniel Mateo ballesteros molina:** Sí. Eh, los points tienen que quedar documentados con Swagger y es importante que estén documentados porque ese es el insumo de Laura para poder conectar. Eh, Laura queda responsable de Ah, no, no, no sin asignar. Entonces, pruebas de integración de eh cobertura del microservicio uno y el incidente uno. Este es mío. Y el review con el cliente pues le queda a Carlos.

**Alejandro Nuñez:** Listo. No.

**daniel Mateo ballesteros molina:** Eh, yo creo que esta distribución de trabajo es eh particularmente equilibrada. Siento, siento yo que podríamos incluir cosas del siguiente sprint, pero movámonos así, intentemos tantear porque sobre todo, digamos, yo ya me sé la arquitectura al derecho y al revés, entonces pues yo me eh muevo un poco más fácil entre ella, pero va a haber una tarea particularmente difícil que va a ser entender qué c\*\*\*\*\* es lo que hay y cómo es que funciona.

**Alejandro Nuñez:** Sí,

**daniel Mateo ballesteros molina:** Entonces,

### **01:38:53** {#01:38:53}

**Alejandro Nuñez:** es verdad.

**daniel Mateo ballesteros molina:** dejemos este sprint un poco más ligero a nivel de tareas. Hm. Okay.

**Carlos Alberto Barriga Gamez:** Yeah.

**daniel Mateo ballesteros molina:** para que todos empapen un poco de la arquitectura y de las locuras que he venido implementando. Y ya yo creo que así nos podríamos mover. Todos de acuerdo.

**Alejandro Nuñez:** Sí, me parece.

**Carlos Alberto Barriga Gamez:** Sí,

**Laura Culma:** Sí.

**Carlos Alberto Barriga Gamez:** digamos, para insumo, no sé, para saber exactamente cuál es su tarea, además de ese párrafo cortico del girira, eh, y en dónde,

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** en definitiva, va ¿En qué parte del repositorio hay eso?

**daniel Mateo ballesteros molina:** déjamelo como Sí, déjamelo como tarea a mí también. Entonces yo le e yo extiendo las descripciones para que cuando le den clic a la tarea en la parte derecha te sale la descripción e para que te indique un poco mejor qué es lo que hay que hacer por cada tarea. ¿Todos de acuerdo?

### **01:39:50** {#01:39:50}

**Alejandro Nuñez:** Sí, sí,

**Carlos Alberto Barriga Gamez:** Vale, parece sí,

**Alejandro Nuñez:** completamente de acuerdo.

**Carlos Alberto Barriga Gamez:** parce, porque sí, sí,

**daniel Mateo ballesteros molina:** Ya.

**Carlos Alberto Barriga Gamez:** creo que estamos como

**daniel Mateo ballesteros molina:** Vámonos así entonces.

**Alejandro Nuñez:** Listo. Entonces,

**Laura Culma:** Vale.

**Alejandro Nuñez:** desde mañana cambiamos los roles,

**Laura Culma:** Ev.

**Carlos Alberto Barriga Gamez:** presos.

**Alejandro Nuñez:** ¿cierto? Ya pasamos a los a los otros roles.

**daniel Mateo ballesteros molina:** Sí, el miércoles el el trabajo de empalme es difícil e decirle al otro qué se hizo, qué no se hizo y cuál es la dirección de trabajo que se quiere plantear, pero sí el próximo miércoles ya tendríamos nuevo PR o Coer que

**Alejandro Nuñez:** Ah, listo. Que sería yo.

**daniel Mateo ballesteros molina:** sería Alejandro y

**Alejandro Nuñez:** Sí, listo, listo. Entonces, así quedamos. ¿Queda algo pendiente o algo para hablar?

**daniel Mateo ballesteros molina:** ¿quién queda? Screw Master para la siguiente tanda.

**Alejandro Nuñez:** Eh, Carlos, creo,

**daniel Mateo ballesteros molina:** Carlos.

**Carlos Alberto Barriga Gamez:** Creo que sí.

**daniel Mateo ballesteros molina:** Sí,

### **01:40:38**

**Alejandro Nuñez:** creo que sí,

**daniel Mateo ballesteros molina:** Carlos.

**Alejandro Nuñez:** creo que es Carlos.

**daniel Mateo ballesteros molina:** Bueno, pues vámonos así entonces.

**Alejandro Nuñez:** Listo. Entonces, si algo nos estamos hablando. Cualquier cosa preguntamos por el grupo.

**daniel Mateo ballesteros molina:** Gracias, padre. M.

**Laura Culma:** Vale,

**Carlos Alberto Barriga Gamez:** Parce una cosita,

**Laura Culma:** chicos. Yes. S.

**Carlos Alberto Barriga Gamez:** eh, digamos con respecto a lo de las cas. Eso, perdón.

**daniel Mateo ballesteros molina:** Sí, Carlos, lo olvidé. Ven, regálame tu correo, porfa.

**Carlos Alberto Barriga Gamez:** Ah, okay.

**daniel Mateo ballesteros molina:** El que tienes logueado ahí en ese

**Carlos Alberto Barriga Gamez:** Porque digamos me aparece como ah

**daniel Mateo ballesteros molina:** Ah, es que ya lo habían mandado por el grupo. ¿Qué? Hola. No lo había visto.

**Carlos Alberto Barriga Gamez:** no había visto yo eh que ha mandado ese mensaje a usted, parce, eh porque si estaba, digamos que a mí se me creó como una organización, algo así la creé yo,

### **01:41:30**

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** pero no, si no no es como esa y creo que no sé si lo que usted envió era una enlace de invitación o no, pero bueno, si si nos puede invitar rei para tener ya las pues las cavis y todo como listos con eso. Eh, entiendo básicamente, sí, ya así quedamos, ¿no? Básicamente la reunión con el cliente vamos a dejar lo mismo de la vez pasada.

**Alejandro Nuñez:** Sí.

**daniel Mateo ballesteros molina:** Ahí les envié las las solicitudes por,

**Alejandro Nuñez:** M.

**daniel Mateo ballesteros molina:** me imagino que les llegará por correo y si No. de la misma interfaz.

**Alejandro Nuñez:** Listo. Gracias, parce.

**daniel Mateo ballesteros molina:** Háganle,

**Carlos Alberto Barriga Gamez:** Listen.

**daniel Mateo ballesteros molina:** pues. Ahí están todos los sec los secrets están en en la organización que se llama Acciones UD, Secret Management, desarrollo de acciones UD, en concreto el entorno de production. Hay tres entornos, desarrollo, staging y production. Desarrollo y staging están vacíos.

### **01:42:23**

**daniel Mateo ballesteros molina:** Solo hay variables en production por si se llegan a perder.

**Carlos Alberto Barriga Gamez:** V. Listo.

**daniel Mateo ballesteros molina:** Bueno, hganle pues.

**Carlos Alberto Barriga Gamez:** Entonces creo que quedamos esto,

**daniel Mateo ballesteros molina:** Buenas noches.

**Alejandro Nuñez:** Listo,

**Carlos Alberto Barriga Gamez:** muchachos.

**Alejandro Nuñez:** que descansen.

**Laura Culma:** Que escen,

**Carlos Alberto Barriga Gamez:** Descansen.

**Laura Culma:** chicos.

**daniel Mateo ballesteros molina:** Buenas noches.

**Carlos Alberto Barriga Gamez:** Chao.

**Alejandro Nuñez:** Chao.

**Carlos Alberto Barriga Gamez:** Chao.

**Alejandro Nuñez:** Oh.

**Carlos Alberto Barriga Gamez:** Ah, parce que eh la eh Mateo parce si el las transcripciones, porfa para hacer las actas por bien.

**daniel Mateo ballesteros molina:** Claro. No sé si podrías enviar un poco en el chat los compromisos que quedaron, no las tareas de Gira, pero sí eso de las transcripciones y y no y no me acuerdo de qué más me

**Carlos Alberto Barriga Gamez:** Pues creo que eh las transcripciones.

**daniel Mateo ballesteros molina:** comprometí.

**Carlos Alberto Barriga Gamez:** Uy, pero también no sé, yo no tampoco revisamos lo de la vez pasada, las tareas que quedaron de la anterior vez como en el WhatsApp, pero creo que todo lo todo lo hicimos, o sea, sí, ya breves voy a mandar eso.

### **01:43:19** {#01:43:19}

**Carlos Alberto Barriga Gamez:** Las transcripciones. E usted comentó que hay que iba a revisarlo y extender las descripciones de qué reuniones tan largas de tareas. Laura creo que ya subió. el documento de pruebas, revisarlo todos en pris para yo ac subirlo mañana y creo que eso es todo, ¿no? Las transcripciones, extender eso. Y Alejandro creo que haría pues las actas, digamos, para informa que quede configurado como eso esas transcripciones para que fijo se vayan a a esa carpeta del drive, como que no toquen mover nada, sino que simplemente ya se vayan para allá o algo. Ok.

**daniel Mateo ballesteros molina:** Pues me toca ver también me gustaría no aceptar a la gente, o sea, que entraran y entraran no más. Hm. Pero es que ya Le he cacharreado esta cosa.

**Carlos Alberto Barriga Gamez:** Sí, yo creo que más que nada puede haber una opción de pronto, no necesariamente que que mande eso a esa carpeta, sino pues que se comparta a todas las personas eh la transcripción para que en caso pues todos tengan acceso a eso y el que sea SCW master pues ordene la el acta.

### **01:45:19**

**Carlos Alberto Barriga Gamez:** Creo que sí quedamos transcripciones de reunión. las descripciones, ¿no? es tareas, eh.

**daniel Mateo ballesteros molina:** Dice, "Ajustar plan de pruebas en látex. Laura Culma, subir código de pruebas a Prisma. Desarrollar primera versión del SAP, implementar multifactor de autenticación. Desarrollar el pron del sprint. Daniel Mateo, configurar infraestructura de Rabit MQB. Documentar modelo de entidad. Ejecutar pruebas de integración y cobertura. Ampliar la descripción de las tareas del girira. Esto es importante y compartir las transcripciones de la reunión. Carlos Alberto Barriga Gamis. Gestión de catálogo de mercados y acciones. Eh, llevar a cabo la review con el cliente. Enviar resumen del compromisos del grupo. Sintetizar acuerdos de la reunión del chat. Alejandro Núñez. Desarrollar creación de cuentas en Alpaca, implementación, cotización de acciones en caché, revisar y aprobar PRS y todos revisar el documento de pruebas en Prisma.

### **01:46:25**

**Carlos Alberto Barriga Gamez:** ¿Qué es todo eso que está diciendo aparte?

**daniel Mateo ballesteros molina:** Eh, le pregunté a Gemini cuáles son los compromisos de esta reunión.

**Carlos Alberto Barriga Gamez:** Okay, porque no sé, ahí mencionó cosas como lo de Alpaca, que no sé si eso sí lo habamos asignado que a Alejandro le tocaba hacer algo de alpaca porque como tal esas

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** cosas

**daniel Mateo ballesteros molina:** creo que creo que es una tarea de que se asignó en el gira. Es que creo que pasamos un poco rápido por ahí. Ahí te mando lo que me dijo Gémini.

**Carlos Alberto Barriga Gamez:** quiere. Porque también dice que yo gestione catálogo de mercados y acciones. No sé que tamb bien cogió esa vaina ahí, parce, porque según yo eran como las simplemente esas tareas que yo mandé al grupo más lo que teníamos que hacer en el gira porque hay

**daniel Mateo ballesteros molina:** De acuerdo.

**Carlos Alberto Barriga Gamez:** cosas que no estoy como tan a ver si no siento que esos fueran los responsables o que eso lo hubiesemos mencionado.

### **01:47:42**

**daniel Mateo ballesteros molina:** Carlos Alberto, perdón, Carlos Alberto Barriga Gamezen el Gira dice catálogo de mercados y acciones con estado abierto y cerrado. Lo otro que tienes es la review con el cliente y lo otro que tienes es el outbox de transacciones e inbooks con eventutilizables. Eso es lo que

**Carlos Alberto Barriga Gamez:** Okay, entonces eso está como definido por el gira. Tres.

**daniel Mateo ballesteros molina:** a Laura le quedó la creación del SAT, el multifactor de autenticación, el Fronen y ya. Y a mí el resto. Ah, no. Y Alejandro.

**Carlos Alberto Barriga Gamez:** Help.

**daniel Mateo ballesteros molina:** Es que Alejandro y yo somos rojos. Entonces, a crear la cuenta de Alpaca Broker API a consumir el usuario registrado. La cotización de una acción en el caché para la base de datos 4\. Pruebas de integración del INC1 con cobertura del microservicio 1\. Ah, no, ese es mío. Es es mío. Es es ya.

### **01:48:52**

**daniel Mateo ballesteros molina:** Eso es lo que le toca a Alejandro. El resto me toca a mí.

**Carlos Alberto Barriga Gamez:** breves. Entonces, así quedamos. Supongo que el documento de pruebas pues ese no se le mostrará, o sea, sí, no es que la verdad no creo que me dé mucho tiempo porque entre otras cosas pensaba

**daniel Mateo ballesteros molina:** No, no creo.

**Carlos Alberto Barriga Gamez:** también, no sé si mostrarle todos los mocs en Draw yo, en debido caso lo pensaba como si me sobraba mucho tiempo algo como que fuera una salida por si las moscas como todos esos mockups,

**daniel Mateo ballesteros molina:** M.

**Carlos Alberto Barriga Gamez:** pero no sé por el momento pues que pues es El problema

**daniel Mateo ballesteros molina:** Pero preséntale la página.

**Carlos Alberto Barriga Gamez:** de la página es que solamente tiene como un, o sea, faltan moca, o sea, hay un par como yo creo que unas tres ventanas que sirven en la página y pues están bien. Sí,

**daniel Mateo ballesteros molina:** De acuerdo.

**Carlos Alberto Barriga Gamez:** pero eh hay unos mocups restantes que están en el Drawo.

**daniel Mateo ballesteros molina:** No,

**Carlos Alberto Barriga Gamez:** presentaré la página para decirle como,

**daniel Mateo ballesteros molina:** no sé.

**Carlos Alberto Barriga Gamez:** bueno, tenemos ya montado el servidor con su respectiva dirección y tran eso y pues eh controlar bien el tiempo, manejar bien el tiempo para como que es suficiente y darle prioridad más que nada a las preguntas que teníamos

**daniel Mateo ballesteros molina:** De acuerdo.

**Carlos Alberto Barriga Gamez:** y ya. Entonces, yo creo que así quedamos, parce.

**daniel Mateo ballesteros molina:** Vale, pues Carlos, buenas noches.

**Carlos Alberto Barriga Gamez:** Estamos hablando.

**daniel Mateo ballesteros molina:** Entonces,

### **La transcripción finalizó después de 01:50:23**

*Esta transcripción editable se generó por computadora y puede contener errores. Los usuarios también pueden cambiar el texto después de que se cree.*