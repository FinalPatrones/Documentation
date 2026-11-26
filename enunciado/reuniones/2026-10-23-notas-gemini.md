# **📝 Las notas**

oct 24, 2026

## **Reunión del 23 oct 2026 a las 20:19 GMT-05:00**

Registros de la reunión [Transcripción](https://docs.google.com/document/d/1et-hlOOyoSV4HD0Rc1OsLWp32DdE79ePpN2Tw6FuDiI/edit?usp=drive_web&tab=t.9wo84fob8eki) 

### **Resumen**

Revisión de sprint con coordinación técnica y ajustes de documentación.

**Planificación y plan de pruebas**  
Coordinación de tareas y revisión del plan de pruebas según la norma IEEE 829\.

**Problemas técnicos y requerimientos**  
Discusión sobre fallos en Jira y corrección de requerimientos con herramientas de inteligencia artificial.

**Arquitectura y gestión de sprints**  
Definición de compromisos técnicos y avance en el desarrollo sin depender del cliente.

### **Decisiones**

## **Acordada**

* **División de secciones del plan de pruebas** Se acordó dividir el documento del plan de pruebas en cuatro secciones para que cada integrante del equipo asuma y desarrolle una parte.  
* **Límite de usuarios para pruebas de carga en producción** Se estableció limitar las pruebas de carga y escalabilidad para la salida a producción a un máximo de 100 usuarios.  
* **Corrección de datos en el documento de requerimientos** Se acordó corregir el documento de requerimientos para actualizar el número de usuarios y las bolsas de valores específicas contempladas.  
* **Reducción del documento de pruebas** Se acordó que Laura editará y reducirá el documento de pruebas para ajustarlo a una metodología de Scrum, buscando un punto medio entre lo general y lo específico.  
* **Continuidad del flujo de trabajo** Se acordó avanzar con el trabajo y presentar los avances en cada reunión sin depender de las reuniones con el cliente ante la ausencia de este.  
* **Manejo de la rotación de Product Owner** Se acordó mantener la rotación del Product Owner basada en las reuniones con el cliente y guiar los sprints según las fechas establecidas.

### **Próximos pasos**

- [ ] \[Laura\] Corregir requerimientos: Corregir el documento de requerimientos ajustando la cantidad de usuarios y las bolsas permitidas.  
- [ ] \[El grupo\] Organizar documentos: Montar todos los archivos en una carpeta común o repositorio para unificar la documentación.  
- [ ] \[El grupo\] Asignar tareas: Identificar y asignar las tareas concretas para el próximo sprint de forma global.  
- [ ] \[El grupo\] Revisar arquitectura: Examinar los repositorios de Ansible y los microservicios para validar la arquitectura propuesta.  
- [ ] \[El grupo\] Definir plan pruebas: Ajustar y finalizar el documento de plan de pruebas considerando las herramientas y requerimientos discutidos.  
- [ ] \[Carlos Alberto Barriga Gamez\] Investigar prueba: Investigar el concepto y la viabilidad técnica de la prueba de máquina de 10 estados para el proyecto.  
- [ ] \[El grupo\] Leer pruebas: Leer el documento de pruebas actualizado antes de la sesión de debate programada para el lunes.  
- [ ] \[El grupo\] Revisar repositorio: Analizar individualmente el repositorio, la estructura de los microservicios y las tareas definidas para el sprint actual.  
- [ ] \[daniel Mateo ballesteros molina\] Crear plan: Diseñar un plan de distribución de tareas para el equipo y presentarlo durante la reunión del lunes.  
- [ ] \[daniel Mateo ballesteros molina\] Configurar infraestructura: Implementar el DNS, realizar la inicialización de Angular y avanzar en los componentes de arquitectura necesarios para el sprint.  
- [ ] \[daniel Mateo ballesteros molina\] Enviar transcripción: Enviar la transcripción de la reunión actual al grupo para facilitar la elaboración de las actas correspondientes.

### **Detalles**

**Planificación del siguiente sprint y comunicación con Elio**: Carlos Alberto Barriga Gamez menciona que el siguiente sprint se enfocará en programación, lamentando que no se pudieron definir aspectos importantes con el cliente. Adicionalmente, Carlos Alberto Barriga Gamez discute el envío de un correo electrónico a Elio para salir del trámite con anticipación.

---

**Identificación del rol de Scrum Master y gestión en Jira**: daniel Mateo ballesteros molina pregunta quién ejerce como Scrum Master de la semana, respondiendo Alejandro Nuñez que asume dicho rol. daniel Mateo ballesteros molina propone identificar y asignar tareas en Jira tanto para el primer como para el segundo sprint, mientras que Carlos Alberto Barriga Gamez plantea dudas sobre cómo visualizar sprints pasados y asignar una tarea a múltiples personas en la plataforma.

---

**Plan de pruebas y contenidos del siguiente sprint de código**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez coordinan la revisión del plan de pruebas y la distribución de tareas. Carlos Alberto Barriga Gamez detalla que el plan de pruebas fue asignado por Elio y debe entregarse el martes, abarcando pruebas unitarias, de integración y el uso de herramientas justificadas. Asimismo, Carlos Alberto Barriga Gamez expone las características del siguiente sprint de código, que incluye el registro automático de cuentas en Alpaca, inicio de sesión multifactor, uso de usuarios internos y roles, tablero con mercados, cotizaciones reales y puerta de enlace con JSON Web Token y RabbitMQ.

---

**Estructura del documento de plan de pruebas según la norma IEEE 829**: daniel Mateo ballesteros molina detalla la estructura que debe contener el documento de pruebas basándose en la norma IEEE 829, la cual incluye identificación, introducción, alcance, elementos de prueba, estrategias (unitarias, integración, aceptación, rendimiento, seguridad, usabilidad, regresión), técnicas de caja blanca y caja negra, criterios de paso y detención de pruebas, escenarios de ejecución, cronogramas, gestión de defectos con severidad y prioridad, riesgos, contingencias, entregables y aprobaciones.

---

**Verificación de invitaciones al repositorio de GitHub y ajuste de herramientas de pruebas**: Carlos Alberto Barriga Gamez confirma si todxs les participantes han aceptado la invitación al repositorio de GitHub, a lo cual Alejandro Nuñez responde que la aceptó recientemente. Carlos Alberto Barriga Gamez propone utilizar una inteligencia artificial para generar una versión más corta y directa del documento de pruebas que contenga únicamente las pruebas a realizar, las herramientas y los momentos de ejecución.

---

**Acceso y permisos en Confluence para la gestión documental**: Carlos Alberto Barriga Gamez experimenta problemas para visualizar los documentos almacenados en Confluence y solicita ayuda a Alejandro Nuñez para revisar los permisos de acceso. Alejandro Nuñez y Carlos Alberto Barriga Gamez discuten sobre la necesidad de asegurar que todxs les integrantes del equipo posean acceso libre a los documentos compartidos en la plataforma.

---

**Propuestas de documentos con Inteligencia Artificial y corrección de requerimientos**: Laura Culma comparte un documento generado mediante Claude, incorporando contexto previo sobre métricas y el material provisto por Elio, además de mejorar la propuesta enviada por daniel Mateo ballesteros molina. Carlos Alberto Barriga Gamez señala que el documento de requerimientos contiene imprecisiones, como la estimación de 5,000 usuarios en lugar de una menor escala y la mención de múltiples bolsas cuando solo se utilizan Alpaca, Nasdaq y New York, por lo que Laura Culma se encarga de corregir dicho documento.

---

**Dificultades técnicas con la interfaz de Jira**: Alejandro Nuñez y Carlos Alberto Barriga Gamez expresan su inconformidad con la interfaz de Jira debido a la pérdida frecuente del tablero del proyecto y la necesidad constante de reconectar elementos y funciones marcadas como prémium. Laura Culma califica negativamente el funcionamiento de la plataforma.

---

**Revisión y actualización de tareas en el tablero de Jira**: Carlos Alberto Barriga Gamez y Alejandro Nuñez revisan diversas tareas en el tablero de Jira del proyecto, tales como el cronograma, la estructura de desglose de trabajo, el plan de pruebas, la revisión de calidad, los prototipos de pantallas principales, la selección de marcos de trabajo para microservicios y frontend, y la revisión de la arquitectura. Carlos Alberto Barriga Gamez traslada varias de estas tareas al estado de verificadas o en curso.

---

**Reclamos por la inasistencia del cliente y sobrecarga de la reunión**: Laura Culma, Alejandro Nuñez y Carlos Alberto Barriga Gamez manifiestan su molestia por la inasistencia de Elio a la reunión previa, señalando que representa una falta de respeto que afecta la planeación del equipo. Carlos Alberto Barriga Gamez advierte sobre la dificultad de agrupar en una única próxima reunión la revisión de prototipos, la validación de requerimientos y la presentación de avances de código.

---

**Coordinación sobre la arquitectura, lenguajes y repositorios del sistema**: daniel Mateo ballesteros molina indica que se encuentra trabajando en la arquitectura general del sistema, abordando el dominio, Node, RabbitMQ y otros componentes, y propone definir las tareas puntuales. daniel Mateo ballesteros molina menciona la utilización de Python y la necesidad de definir formalmente el marco de trabajo de frontend, instruyendo a la persona participante a revisar el repositorio, en especial Ansible y los microservicios, para validar la arquitectura propuesta.

---

**Análisis detallado del documento de plan de pruebas y costos de herramientas**: daniel Mateo ballesteros molina expresa su preocupación por la alta carga de trabajo que implican 56 pruebas unitarias y de integración derivadas de los 56 requerimientos funcionales, sugiriendo ajustar la producción a 100 usuarios en lugar de 8,500 para pruebas de escalamiento. Asimismo, daniel Mateo ballesteros molina advierte que herramientas como SAP y Whaley son costosas y carecen de versiones gratuitas o entornos de pruebas, mientras que Carlos Alberto Barriga Gamez discute el uso de tecnologías específicas como JUnit, Mockito, XUnit, Pest, Go test, TypeScript y Postman Newman, y cuestiona la inclusión de referencias a arquitectura hexagonal que difieren del modelo de microservicios planteado.

---

**Pruebas de regresión y documentación**: Se discutió la pertinencia de mantener pruebas específicas en la documentación realizada por Laura Culma, enfocándose en la sección 5.10 sobre pruebas de regresión y una técnica de prueba basada en una máquina de 10 estados, con el objetivo de reducir la carga de trabajo en comparación con las pruebas unitarias. Carlos Alberto Barriga Gamez cuestionó la importancia de dichas pruebas ([00:59:39](#00:59:39)), mientras que Laura Culma reconoció que el documento actual es demasiado específico y debe ajustarse para adaptarse mejor a la metodología Scrum y a sprints de 7 semanas, evitando repetir los problemas tenidos con los requerimientos ([01:06:33](#01:06:33)).

---

**Preparación y revisión para la sesión del lunes**: Ante la necesidad de refinar el documento de pruebas, Alejandro Nuñez propuso que quien edite el archivo envíe la nueva versión al grupo para que el documento sea leído previamente y debatido el lunes. Laura Culma se comprometió a revisar y mejorar el archivo para encontrar un punto medio entre lo general y lo específico ([01:09:29](#01:09:29)). Adicionalmente, se recordó la tarea de revisar la información sobre microservicios, programación y las tareas asignadas para el sprint en curso ([01:10:38](#01:10:38)).

---

**Arquitectura y compromisos técnicos para el Sprint 3**: Carlos Alberto Barriga Gamez señaló que el cronograma del Sprint 3 y las ideas de arquitectura se encuentran en la hoja de constitución enviada por WhatsApp ([01:11:36](#01:11:36)). Por su parte, daniel Mateo ballesteros molina enumeró sus compromisos técnicos, los cuales consisten en configurar el DNS, inicializar Angular y avanzar en tareas de arquitectura a nivel de forma (forzar la instalación de RabbitMQ y encoladores mediante Ansible desde un repositorio externo, y crear un programa básico tipo Hola Mundo en cada repositorio accesible desde un extremo para pruebas) ([01:12:36](#01:12:36)). Carlos Alberto Barriga Gamez tomó nota de estas tareas para incorporarlas en el tablero ([01:13:35](#01:13:35)).

---

**Dinámica de reuniones con el cliente y gestión de sprints**: Ante la inasistencia del cliente, daniel Mateo ballesteros molina propuso avanzar con el desarrollo semana a semana sin depender de dichas reuniones y presentar los avances en cada oportunidad, una idea respaldada por Alejandro Nuñez y Carlos Alberto Barriga Gamez debido a ausencias previas de Elio ([01:13:35](#01:13:35)). Respecto a los roles, se confirmó que Carlos Alberto Barriga Gamez continuará desempeñándose como propietario del producto (Product Owner) hasta que se lleve a cabo la próxima reunión con el cliente ([01:15:09](#01:15:09)). Asimismo, daniel Mateo ballesteros molina aclaró que, aunque la rotación del rol de propietario del producto se realiza por reunión con el cliente, la planeación de los sprints debe regirse por las fechas preestablecidas en semanas ([01:16:18](#01:16:18)).

---

**Gestión de actas, transcripciones y herramientas documentales**: Carlos Alberto Barriga Gamez solicitó a daniel Mateo ballesteros molina que comparta la transcripción de la sesión para elaborar el acta correspondiente, a lo cual Alejandro Nuñez se sumó, indicando que la transcripción de la reunión pasada se perdió y que el acta del lunes anterior debió reconstruirse de memoria ([01:17:31](#01:17:31)). Se acordó continuar subiendo las transcripciones a Google Drive por intermedio de daniel Mateo ballesteros molina. Finalmente, en cuanto a las herramientas de documentación, aunque el acuerdo principal es utilizar Jira, Carlos Alberto Barriga Gamez sugirió evaluar si la plataforma Prisma permite crear carpetas para facilitar la edición colaborativa en LaTeX ([01:18:12](#01:18:12)).

*Revisa las notas de Gemini para asegurarte de que sean precisas. [Obtén sugerencias y descubre cómo Gemini toma notas](https://support.google.com/meet/answer/14754931)*

*Cómo es la calidad de **estas notas específicas?** [Responde una breve encuesta](https://google.qualtrics.com/jfe/form/SV_5bXzKQfylMIhSXc?confid=tDdmlzLwzPjPmFuwQAjYDxIYOBEQAjIGCIoCIAAYAQg&detailLevel=standard&hasImages=False&entryPoint=footerMain&isGoogler=False&lang=es-US) para darnos tu opinión; por ejemplo, cuán útiles te resultaron las notas.*

oct 24, 2026

# **📖 Transcripción**

## **Reunión del 23 oct 2026 a las 20:19 GMT-05:00 \- Transcripción**

### **00:00:00**

**Laura Culma:** o por WhatsApp nos reunimos para ver si nos parece o si algo no nos parece y ya como que no vale la pena igual hablarlo tanto en la reunión.

**Carlos Alberto Barriga Gamez:** Perfecto.

**Laura Culma:** M.

**Carlos Alberto Barriga Gamez:** Creo que sería como eso y lo del siguiente sprint que pues lastimosamente no pudimos definir cosas con el cliente, como que eran importantes, pero bueno, o sea, pues ya porque el siguiente sprint ya es de programación, entonces es como eso. Entonces,

**Laura Culma:** ¿Qué más vamos a organizar hoy?

**Carlos Alberto Barriga Gamez:** ya cómo

**Laura Culma:** ¿Qué más vamos a organizar hoy?

**Carlos Alberto Barriga Gamez:** creo que serían solo esas,

**Laura Culma:** Yeah.

**Carlos Alberto Barriga Gamez:** o sea, esas son como las cosas importantes realmente. No sé si pues creería, bueno, otra cosa como extra, creería que no toca mandarle hoy correo de nuevo a Elio porque supongo que yo soy todavía proer, pues en fin,

**Laura Culma:** Bueno,

**Carlos Alberto Barriga Gamez:** eso eh sí,

**Laura Culma:** tampoco es que lo vaya a revisar hoy.

**Carlos Alberto Barriga Gamez:** básicamente pues es como para mandarlo ya con tiempo, salir de eso y no más, pero en fin, eso creo que son solamente son dos temas que toca tratar.

### **00:00:59**

**Carlos Alberto Barriga Gamez:** Eso, ¿alguno tiene otro? ¿Saben de algo más? Vamos

**daniel Mateo ballesteros molina:** Sí, pudieros apenas.

**Laura Culma:** No se, pero no te escucho nada. No te escuché. Yeah.

**daniel Mateo ballesteros molina:** Aló, ¿quién es el master de esta semana?

**Alejandro Nuñez:** Eh, soy yo.

**daniel Mateo ballesteros molina:** Ya. Entonces, otra tarea importante es identifiquemos gira, veamos las tareas y asignemos tareas tanto el primer como el segundo sprint. M.

**Alejandro Nuñez:** Ok.

**Carlos Alberto Barriga Gamez:** Con respecto a eso, ¿alguno sabe, alguno ha averiguado cómo de pronto uno puede ver las tareas de sprints pasados? Es que no sé si uno pueda editar sprints pasados, porque pues sí me gustaría al menos ver eh pues de antes

**Laura Culma:** Yo lo que vi y cacharrié, no, no encontré cómo devolverme al sprint, pero no sé si sepan, pero es lo Đ nào.

**Carlos Alberto Barriga Gamez:** y apegado a eso también, cómo asignar una tarea a dos personas, porque solamente me va a asignarle tarea a una persona, por ejemplo.

### **00:02:12**

**Carlos Alberto Barriga Gamez:** Entonces sería como eso.

**daniel Mateo ballesteros molina:** Sí, es que Alejandro vaya avanzando en la investigación y, o sea, en este preciso instante y vamos hablando del plan y yo creo que sería esas tres cosas. Miremos entonces el plan de pruebas y y las tareas, ¿no? y me falta

**Carlos Alberto Barriga Gamez:** solamente es el plan de pruebas, asignarle tareas a eso, o sea, pues para que arrumemos el documento e y que y pues no sé, ya lo del siguiente sprint no sé cómo cómo quiera como dividamos eso lo del código Ya son esas dos cosas. Finalmente, el plan, pues eso, o sea, el plan de pruebas es lo que nos asignó Elio, que definir las pruebas que vamos a hacer en el sistema, eh, que van a ser, bueno, de pronto algunas de unitarias de integración, eh, y otras más. eh definir esa cuáles pruebas se van a hacer, en qué momento se van a hacer, las herramientas que se van a usar y por qué esas herramientas. Esto, todo eso va en un documento y se entrega el martes.

### **00:03:27**

**Carlos Alberto Barriga Gamez:** ¿Listo? Y pues la otra semana tenemos asignado el pues en teoría el siguiente SPR prinest ya código, ¿no? Que como les mostré ahí en el WhatsApp eh viene registro cuenta automática en alpaca, inicio de sesión con multifactor, uso de su internos y roles, dashboard con mercados, copiaciones reales, gateway con JWT y Rabit MQ. Y eso vería. Esas son las dos cosas que toca pues creo que hablar hoy o en definitiva tratar para la otra semana.

**Laura Culma:** Eh, bueno, creo que en las pruebas serán como cuatro fases, entonces sería cada uno hacer una más y ya. O sea, proponer sí, el tipo de pruebas, como que cada una haga esa sección que estiman como cuatro secciones de prueba.

**Carlos Alberto Barriga Gamez:** Digamos, para definir las pruebas, las definimos sobre los requisitos, sobre la arquitectura, o sea, bueno, de pronto las unitarias son sobre requisitos, H h hente.

**Laura Culma:** Pues sería un poco de todo, pero ahí creo que ya sería como tarea de cada uno investigar sobre qué hacerla, porque cada prueba, pues, o sea, digamos, la prueba de usuario, que es sobre la experiencia de usuario, no se va a realizar sobre pues los requerimientos, sino sobre lo que quiere el usuario, digo yo.

### **00:04:53**

**Laura Culma:** Entonces ahí sería cómo dividir que pues cada uno mirará

**Carlos Alberto Barriga Gamez:** simpemente entra pues un tema de pues con la arquitectura, digamos, ya la arquitectura tiene definidas algunos lenguajes pues en los que se van a hacer cosas. Entonces, de pronto en cuanto a integración o pruebas unitarias, pues que la lección de otro lenguaje para las pruebas o alguna otra herramienta para las pruebas, pues no choque con ese lenguaje, pues es como eso en ese sentido, pues creo que sería como sobre arquitectura y algo de requisitos de pronto, algunas exceptando pues esas que comentas de pronto sobre la interfaz y ya creo

**daniel Mateo ballesteros molina:** dice IE 829, ¿qué tiene que tener un documento de prev? Identificación, introducción, alcance, ahí, ¿no? Que es como format. Hay elementos de prueba, los componentes y versiones que se van a probar, estrategias o empojes, si hay son unitarios de integración, sistemas de aceptación y tipos de funcionales de rendimiento, seguridad, usabilidad, regresión y técnicas. Caja blanca, caja negra, partición de equivalencia, valores límites.

### **00:06:07**

**daniel Mateo ballesteros molina:** Luego, ¿cuáles son los criterios para determinar que se pasó una prueba? Ah, no. ¿Cuándo se puede empezar una prueba? ¿Cuándo se determina que se pasó la prueba? ¿Y cuándo se detiene una prueba? ¿En qué luego? ¿En qué escenario se realizan las pruebas? Y en local, en servidor, en producción, en servidores específicos o en por ejemplo en Gab. H los casos de prueba que son como el entuen, eh la matriz de trazabilidad, los roles y responsabilidades que son quién diseña y ejecuta una prueba, cronogramas de cuándo se van a hacer gestión de defectos, cómo se reporta la cerebridad y la prioridad, ah, y cuál es el ciclo de vida para solucionar esas esas eh pruebas,

**Carlos Alberto Barriga Gamez:** serían

**daniel Mateo ballesteros molina:** riesgos y contingencias entregables y aprobaciones.

**Carlos Alberto Barriga Gamez:** podríamos de pronto como para orientarnos algo o hasta sí que recomiende de pronto las herramientas con la pasarle el de requerimientos, el de la arquitectura, creo yo, No sé si el acta de Constitución, eh, pero al menos esos dos primeros sí y y pues que dé una idea de más o menos qué pruebas eh cómo estructurar ese documento básicamente, pues para que no choque con lo que les digo, con lo que ya tenemos elegido en algunas cosas de lenguaje.

### **00:07:33**

**Carlos Alberto Barriga Gamez:** Yeah.

**Laura Culma:** Sí, me parece K.

**Alejandro Nuñez:** Sí, igual. Yeah.

**Laura Culma:** Bueno, ¿y qué más? Yes.

**daniel Mateo ballesteros molina:** Bien. ¿Y tú?

**Carlos Alberto Barriga Gamez:** Eh, se le escuchó respetado, parce. Pues yo le estaba preguntando un poco a la ya para subir los documentos y y pues dar una idea de de las herramientas y eso para las pruebas.

**Alejandro Nuñez:** Sí, se escucha respetado Mateo. No sé, la mayoría la mayoría de cosas que ha dicho casi no lo he entendido de mi parte porque pues escucha como muy petado, no sé.

**Carlos Alberto Barriga Gamez:** Yo no sé, a mí digamos si se me escuchaba de pronto lejos o bajito, no sé.

**Alejandro Nuñez:** No, para usted se le escucha rebén.

**Carlos Alberto Barriga Gamez:** Epa,

**Laura Culma:** No sé escucho también.

**Carlos Alberto Barriga Gamez:** bien, bien.

**Laura Culma:** Perfecto.

**Carlos Alberto Barriga Gamez:** Pero si a Mateo se le se, o sea, algunas cosas sí se le ha escuchado bien, pero otras no. Lo último sí nada. Constitución métricas.

### **00:10:48**

**Carlos Alberto Barriga Gamez:** No, esto no Ah, ya aceptaron todos la la invitación al repo.

**Alejandro Nuñez:** Eh, sí, sí, sí.

**Laura Culma:** Ok.

**Alejandro Nuñez:** Yo de mi parte lo acabo de aceptar hace como que como ahorita como a las 7 por ahí.

**Laura Culma:** M. Yeah.

**Alejandro Nuñez:** Es que no había visto el correo, no me había llegado.

**Carlos Alberto Barriga Gamez:** Epa, epa, bien, listo. por Ya sab pronto de todos esos ítems que mandó Mateo, pues podríamos recortar. Ah, bueno, ya lo genero. Sí, apenas estaba escribiéndole a la guía. em que fuera como más corto, o sea, con no tantos ítems, porque sí tiene un montón de íems, creo yo. O sea, eh,

**Alejandro Nuñez:** Pues me imagino que es como para seguir la norma y

**Carlos Alberto Barriga Gamez:** sí,

**Alejandro Nuñez:** Play.

**Carlos Alberto Barriga Gamez:** pues es como que para que no fuera tan difícil eh revisarlo, sino como fuera un poco más directo las pruebas que se van a hacer, las herramientas que se van a usar, el momento en el que se van a hacer y ya.

### **00:13:59**

**Carlos Alberto Barriga Gamez:** Pero bueno, vamos a ver este documento a ver qué tal. Yo apenas está escribiendo

**Laura Culma:** También estaba generándole y subiendo el contexto a ver qué me generaba, pero bueno. No.

**Carlos Alberto Barriga Gamez:** parcejandro e no sé si usted o no sé con ese en documentos como que no me deja ver los documentos que están. Ah, bueno, que sobrecité acceso a confluence.

**Alejandro Nuñez:** Ah, sí,

**Carlos Alberto Barriga Gamez:** Sí,

**Alejandro Nuñez:** es que está es que

**Carlos Alberto Barriga Gamez:** no no sé si eso como que se puede dejar libre acceso o como que ya los que hagan parte del ya lo tengan, pero la vez pasada o sea algo ahí,

**Alejandro Nuñez:** Creo que creo que todos tenemos acceso.

**Carlos Alberto Barriga Gamez:** ¿no?

**Alejandro Nuñez:** Si quiere comparta pantalla, a ver qué le aparece, parce, porque no sé realmente

**Carlos Alberto Barriga Gamez:** Porque yo no no sé qué era lo que iba a hacer la vez pasada, como a vea a revisar el documento para enviárselo a él y y

**Alejandro Nuñez:** M. Okay, ya reviso, parcel.

### **00:15:11**

**Alejandro Nuñez:** La verdad no sabía.

**Carlos Alberto Barriga Gamez:** toca cada uno de verdad dedicarnos un poquitico como a a revisar a cómo funciona Gira, porque sí hay varias cosas que pues yo creo que no son tan difíciles. de usar, pero si por ejemplo eso de ver el sprint pasado o al menos ver las tareas que ya hice y eso en semanas anteriores, pues me parecía chévere,

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** ¿eh?

**Alejandro Nuñez:** parce, la verdad investigar Ah.

**Carlos Alberto Barriga Gamez:** y paros, usted haya manejado lo de Prisma, digamos, ahí se pueden hacer eh Prism de este

**Alejandro Nuñez:** Ah,

**Carlos Alberto Barriga Gamez:** chapt eh ahí a sí pueden digamos

**Alejandro Nuñez:** lo pen.

**Carlos Alberto Barriga Gamez:** hacer carpetas para dejar subidos los documentos. Sí,

**Alejandro Nuñez:** Creo que sí, parce.

**Carlos Alberto Barriga Gamez:** porque me parecería chévere esa parte de pronto de de qué pues dejar todos los documentos montados como en una misma carpeta que en definitiva también va a ser de látex, o sea, todo va a ser documentos en látex y tenerlos todos ahí, aunque bueno, ahí también los tenemos en overly, pero la caga un poco eso de los permisos, ¿eh?

### **00:17:40**

**Carlos Alberto Barriga Gamez:** No sé si esto de la ya le pueda servir para eh para eso el confluence.

**Alejandro Nuñez:** A ver.

**Carlos Alberto Barriga Gamez:** Ah, a mí Okay,

**Laura Culma:** Chicos,

**Carlos Alberto Barriga Gamez:** Eh,

**Laura Culma:** ahí les compartí lo que me generó eh Cloud. Yo ya le tenía como un poco de contexto con el documento de métricas y como tal el documento que nos pasó Elio para que si algo lo revise. Pues el que me mandó y también le pasé el que envió Mateo, le pedí que lo mejorara un poco y ya. Yeah.

**daniel Mateo ballesteros molina:** A pesar de que son, o sea, que entre los intereses que el paciente 8500 usuarios, yo creo que es prudente dejar que para la salida producción solo vamos a hacer unas pruebas que 100 usuarios y vamos a hacer pruebas de escalamiento y así máximo y así necesarios en el escalamiento y eso asegurar la línea Yeah.

**Carlos Alberto Barriga Gamez:** Se le escucha como muy Sí,

**Alejandro Nuñez:** Sí, respetaba

**Carlos Alberto Barriga Gamez:** o sea, como

**Laura Culma:** Sí, pero yo le entendí a Mateo y de cambiarlo a 100 usuarios.

### **00:19:25**

**Laura Culma:** Eh, okay. Sí,

**Carlos Alberto Barriga Gamez:** eh eso en dónde en

**Laura Culma:** que el documento lo hizo, ¿no? Es que el documento de pruebas como le pase todo lo de como el contexto que tenía lo cogió con 100\. Entonces yo ya le paso que cómo va a ser nuestro proyecto real.

**Carlos Alberto Barriga Gamez:** Creo que hay otro documento que también tiene problemas como creo que es el de requerimientos este que tiene como por ahí en una parte dice eh que vamos a utilizar que van a ser 5000 usuarios y lo otro también que que vamos a utilizar todas las todas las bolsas. Aquí se puede editar. Ay, no tengo permiso. Eh, okay. Eh, que se pueden usar todas las bolsas y pues no son solamente las de alpaca, que son no más dos. Las las pasadas las mandé que era como la de Nasdaq y New

**Laura Culma:** Okay, entonces quedamos en eso de arreglar ese los requerimientos también porque igual

**Carlos Alberto Barriga Gamez:** York.

### **00:20:29**

**Laura Culma:** estamos usando mucho ese documento para contexto y pueden quedar cosas

**Carlos Alberto Barriga Gamez:** Sí.

**Laura Culma:** ya yo me encargo si algo de corregirlo. Yes.

**Carlos Alberto Barriga Gamez:** Okay, dale. Y en cualquier caso, pues si quieres también deas el acceso como abierto para por si las máscas si nos toca corregir en algún caso cosas así de rapi o algo también

**Laura Culma:** Es que solo se puede entonces Alejandro es que tiene el

**Carlos Alberto Barriga Gamez:** colaboramos. Ah,

**Laura Culma:** otro

**Carlos Alberto Barriga Gamez:** están ustedes dos. Okay, listo.

**Alejandro Nuñez:** Parce, ¿puede revisar si ya deja ver los documentos? Es que creo

**Carlos Alberto Barriga Gamez:** Le sirvió algo lo de este, lo del lo del a no sé,

**Alejandro Nuñez:** Sí, sí. Solo que no estoy seguro si ya deja porque me aparece que creo que es de pago.

**Carlos Alberto Barriga Gamez:** No, sí es más basura de verdad.

**Alejandro Nuñez:** Sí, es que aparece como probar gratis algo como una que es como premium.

**Carlos Alberto Barriga Gamez:** Y en digamos en el correo no le aparece esta solicitud

### **00:22:12**

**Alejandro Nuñez:** Eh, ya reviso, pero según yo es que no me ha llegado nada, nada de nada. Pero pues ya reviso, déjenme reviso. M.

**Carlos Alberto Barriga Gamez:** porque sí, paas. Y de hecho eso está como no sé cómo hacer para añadir a marcados. Es que siempre entro como a la interfaz de Gira y no me aparece acciones eh como que se me pierde el tablero de de este proyecto. Solamente aparece uno como inicial que hice yo.

**Alejandro Nuñez:** M.

**Carlos Alberto Barriga Gamez:** Ah, es un documento bastante corto.

**Alejandro Nuñez:** Parce, creo que ya ahora sí si me aparece en el correo. Ahora sí revisé. Eh,

**Carlos Alberto Barriga Gamez:** Así

**Alejandro Nuñez:** dele donde dice conectar un elemento contenido y ahí seleccionas acciones

**Carlos Alberto Barriga Gamez:** está. No está remo de verdad. Yo puedo creer.

**Alejandro Nuñez:** lo peor es que cada vez que cada vez que usted entra tiene que conectar eso porque digamos cuando he cerrado como

**Carlos Alberto Barriga Gamez:** Oh.

### **00:23:48**

**Alejandro Nuñez:** sesión toca volver a conectar eso como a eso. Sí, la verdad esto está remamón. La verdad no me gustó mucho eso.

**Laura Culma:** No, que porquería. No, qué porquería.

**Alejandro Nuñez:** Sí,

**Laura Culma:** Uy,

**Carlos Alberto Barriga Gamez:** ¿Qué otras?

**Laura Culma:** no.

**Alejandro Nuñez:** no me gusta mu.

**Carlos Alberto Barriga Gamez:** Eh, pues yo no sé, yo en algún momento utilicé, pero bueno, fue a lo mal hecho la de el creo que es bueno la de Git, pero solamente como para el tablero.

**Alejandro Nuñez:** Ah, sí, sí.

**Carlos Alberto Barriga Gamez:** Lo chévere de esa pues me gustaba era como que definitiva no tenían en el mismo lado pues el código y el tablero, pero sí está como feo eso. ehm documentos desde que en definitiva en algún momento queden los documentos ahí montados como para mostrarle a él,

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** pues bien,

**Alejandro Nuñez:** es que es más que todo por eso, porque pues si no tenemos nada en la parte de documentos, de pronto el va Sí.

**Carlos Alberto Barriga Gamez:** j\*\*\*\*. Esto, pues ya sabemos que van a aparecer aquí en

### **00:24:48**

**Alejandro Nuñez:** Ah, si quiere, ya que usted está compartiendo el gir, aprovechemos para mirar lo que decía Mateo de las tareas por hacer

**Carlos Alberto Barriga Gamez:** A ver,

**Alejandro Nuñez:** del Él dijo que para que es del segundo,

**Carlos Alberto Barriga Gamez:** el backdrop,

**Alejandro Nuñez:** digamos. Sí, ahí del segundo. ¿Cuál nos falta? por sprint,

**Carlos Alberto Barriga Gamez:** por ejemplo,

**Alejandro Nuñez:** pero por eso y por eso ya se hizo,

**Carlos Alberto Barriga Gamez:** esto,

**Alejandro Nuñez:** ¿no?

**Carlos Alberto Barriga Gamez:** el cronograma ya está, pero WBS, pues no es que WBS es un documento largo, o sea, creo que está bien toda mi pantalla,

**daniel Mateo ballesteros molina:** de

**Carlos Alberto Barriga Gamez:** ¿verdad? ¿Cómo

**Alejandro Nuñez:** Si puede en la pestaña de activos darle clic

**Carlos Alberto Barriga Gamez:** bien digamos incluye diagramas de classo, entonces pues no sé, pues si quieren yo lo pongo en curso hecho al menos por el cronograma y y las épicas que eso era lo otro que no

**Alejandro Nuñez:** Ay, sí, para eso es verdad que no se pue. O sea, ¿sabes que?

### **00:26:01**

**Alejandro Nuñez:** Yo creo que eso es una función premium o algo así.

**Carlos Alberto Barriga Gamez:** premium No

**Alejandro Nuñez:** Sí. Subtareas. Segunda persona como

**Carlos Alberto Barriga Gamez:** sé cuál fue la herramienta que yo utilicé la vez pasada y no sé si era un tablero como no pero pues estuviera como más breve.

**Alejandro Nuñez:** Si es que la verdad tiene como muchas cosas y como que todo premium y vainas así.

**Carlos Alberto Barriga Gamez:** ¿Cómo puedo ir? Bueno, Jacki, eh acta cronograma por Sprints Epic. Pues creo que esto lo hizo un poquito como Mateo. Lo dejamos como listo. Yo había dejado un par como listas ya,

**Alejandro Nuñez:** Hm.

**Carlos Alberto Barriga Gamez:** como lo de las plantillas. de las actas a el plan de pruebas, ¿no? Pero bueno, no sé por qué ese plan de prueba está ahí. Digéramos de queos o sea ese plan de pruebas ya

**daniel Mateo ballesteros molina:** Porque este cronograma se hizo en la primer semana.

**Carlos Alberto Barriga Gamez:** aparecía en la primera semana, o sea, nadie lo editó como con lo último que que nos dijo él, ¿cierto?

### **00:27:44**

**Carlos Alberto Barriga Gamez:** Eso ya estaba antes. Vea pues,

**daniel Mateo ballesteros molina:** que se planteó desde el principio.

**Carlos Alberto Barriga Gamez:** eh. ¿Qué otra cosa hay aquí? Revisión de calidad y firma del acta de Constitución. Pues creo que esto ya se hizo, no lo ha firmado, pero bueno. Mocap de pantas principales. Esto lo ponemos como que ya se no sé. Ah, bueno, ¿quién era que verificado?

**daniel Mateo ballesteros molina:** esta de colocarlo en verificado porque tampoco mucho que pensar.

**Alejandro Nuñez:** Ah,

**Carlos Alberto Barriga Gamez:** El Screw Master era el que pas o era el Proer, ya no me acuerdo. Sí, este master. Hm. Cambiaran algo si otra persona pone, o sea, aparecerá quién lo puso. Creo que da igual, pero bueno. Eh,

**Alejandro Nuñez:** Sí, pero pues si quieres déjenme lo más tarde coloco en verificado. No.

**Carlos Alberto Barriga Gamez:** ¿qué otras tareas hay aquí?

### **00:28:45**

**Carlos Alberto Barriga Gamez:** Es enir lengua por microservicio framewor del del fronden. Pero que esto ya se hizo también. BPS publica con do con post, dominio y TLS. Pues falta dominio, ¿no? Eh eh contratos de eventos, nombres de payload. E eso nada. Eh, mockup de pantallas principales. Lo ponemos como que ya se hice.

**Alejandro Nuñez:** Pues es que en realidad sí está, ¿no? Pues lo que hizo Mateo.

**Carlos Alberto Barriga Gamez:** Pues sí, creo que era eh yo tenía la duda de si mostrarle también algunos de los mocups. Es que era muy poco tiempo, ¿no? Pero todos los mockups en blanco de pronto algo. ajustar historias de usuario condiciones del cliente, pero ahora pues nos quedó peor porque es código más lo de este sprint ajustar con cliente y criterio de aceptación no sé hizo, o no sé pues en parte las hicimos al inicio, pero listo.

**Alejandro Nuñez:** Sí,

### **00:29:58**

**Carlos Alberto Barriga Gamez:** A ver, yo creo.

**Alejandro Nuñez:** todo listo.

**Carlos Alberto Barriga Gamez:** Veamos. Listo. Ya.

**Alejandro Nuñez:** Está listo, manito. Eh

**Carlos Alberto Barriga Gamez:** Refinamiento y Planing Poker del Sprint 3\. Uy, pero es que aquí llamo malo Sprint 3\. Bueno, no sé. SAT, por ejemplo, este documento SAT. Espera un momento. ¿Dónde está el documento de eso? Pero proyecto final es este documento es uno de los más largos que tiene todo esto. Tiene los diagramas de clase. Entonces ahí no sé qué porque pues sacar todo eso esta semana en teoría era un montón porque tiene un montón

**Alejandro Nuñez:** Sí, la harta siempre era harta.

**Carlos Alberto Barriga Gamez:** de mierdas especificación, motivadores arquitecturales, la descripción de la arquitectura, puntos de vista, o sea, aquí está casos de uso, diagrama de objetos, componentes despliegue, actividades, clases, la base de datos. Esto en definitiva, yo no sé si de un sprint a otro se queden como las las que uno no hizo, se carguen al siguiente automáticamente o se pierdan.

### **00:31:18**

**Carlos Alberto Barriga Gamez:** Eh, revisión y retrospectiva del sprint 2\. La hicimos.

**daniel Mateo ballesteros molina:** Pero no lo podemos hacer hasta que hablemos con el cliente y validemos que las cosas que se hicieron pues tienen, ¿no? Pero en general es lo que estamos haciendo en preciso instancia. Yeah.

**Carlos Alberto Barriga Gamez:** Eh,

**Alejandro Nuñez:** Ok.

**Carlos Alberto Barriga Gamez:** pues entonces digamos que la estamos desarrollando o no sé, sí. y que la el encargado de eso es, supongo que el Screwmaster, digamos que sí. Eh, pues creo que son las que aparecían. E ya hicimos todo, muchachos. Mentiras. Eh, sería ver quién sabe si esto se pueda cargar al siguiente sprint porque pues el SAT ah, bueno, SAT versión 0.1. generalidades, stakeholder, motivadores, restricciones yes de calidad. Okay. Esto era en parte esta cosita de aquí era lo que se iba a definir un poquito como creo yo que para el siguiente sprint que eran cosas que se necesitan para para el primer entregable como de código.

### **00:32:50**

**Carlos Alberto Barriga Gamez:** Bueno, Baglo, pues creo que esa revisión ya estuvo bien. En definitiva sería como mandar algunos a verificado que supongo que no sé si haya esa trazabilidad de que el scw master aparezca como en sí que que aparezca que lo mando él

**Alejandro Nuñez:** Pues sí, pues si quieres yo ahorita lo voy a comparir.

**Carlos Alberto Barriga Gamez:** eh sprint 3\. Ya pues creo que eso era. No se puede exprimo.

**Alejandro Nuñez:** No,

**Carlos Alberto Barriga Gamez:** Hai

**Alejandro Nuñez:** eso sí me pareció feo, parce.

**Laura Culma:** La verdad está real por él yo haber hecho eso. O sea, me parece una falta de respeto también. O sea,

**Alejandro Nuñez:** Sí.

**Laura Culma:** desde que regañó regaña Carlos que porque no le envía la invitación, uno le hace todo, va y le pregunta y no asiste. Nosotros también que en clase le preguntamos cosas pues para la reunión, lo que le íbamos a presentar, uno se ponía a preparar y no dice nada y no pide ni disculpas ni nada. Sí,

**Alejandro Nuñez:** Sí, la verdad.

### **00:33:50**

**Laura Culma:** de verdad que no todo el estrés del día pasado para cuadrar todo lo de la reunión, para nada.

**Alejandro Nuñez:** y paila así.

**Carlos Alberto Barriga Gamez:** por Espérenme,

**Laura Culma:** Uy, no sé si me está petando Carlos o si soy yo.

**Alejandro Nuñez:** Sí, a mí también. Carlos me está paila.

**Laura Culma:** Uy, pero repetadísimo.

**Carlos Alberto Barriga Gamez:** también lo escuché respetado. Mejor ya mejor.

**Laura Culma:** Sí, yo ya te escucho normal.

**Alejandro Nuñez:** Sí, ya,

**Laura Culma:** Yeah.

**Alejandro Nuñez:** ya mejoré.

**Carlos Alberto Barriga Gamez:** Eh, sí, fue repla y pues nos atrasa, en definitiva y mínimamente pues digan, "No, no, no alcanzo a llegar, listo." Y ya pues uno se puede hacer otras vainas.

**Alejandro Nuñez:** Sí, parece que feo.

**Carlos Alberto Barriga Gamez:** Sí, pero

**Laura Culma:** Oye, en este caso seguiría siendo el la próxima

**Alejandro Nuñez:** Sí, eso yo iba a preguntar hasta la reunión o cómo hacemos

**Laura Culma:** semana. Ah.

**Alejandro Nuñez:** ahí.

**Carlos Alberto Barriga Gamez:** supongo pues pues yo ya en teoría tengo pues como medio planeado, o sea, este es lo que me toca decir, el tema de si me toca también encimarle, ese es el problema lo que les digo, o sea, si me toca comentarle cosas de qué era de de mocaps y además todo lo que teníamos planeado y además me toque mostrarle un avance de código y hacerle preguntas.

### **00:35:13**

**Carlos Alberto Barriga Gamez:** Ese es el problema en una sola reunión.

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** Eh,

**Alejandro Nuñez:** es verdad, parce.

**Carlos Alberto Barriga Gamez:** entonces es como eso. Eh, yo no sé, yo estaba pensando si de pronto pudo haber sido por lo de cómo se llama este lenguaje que tuvo problemas PHP. No sé, pensé

**Alejandro Nuñez:** No, pero no sé.

**Carlos Alberto Barriga Gamez:** que de pronto le hubiese tocado pagar incendios o algo, no sé.

**daniel Mateo ballesteros molina:** Bueno,

**Carlos Alberto Barriga Gamez:** En fin,

**daniel Mateo ballesteros molina:** se vienen chocolatinas la otra clase y pues adelante, ¿no?

**Carlos Alberto Barriga Gamez:** no,

**daniel Mateo ballesteros molina:** Si toca, toca.

**Carlos Alberto Barriga Gamez:** pero para estas chocolatinas son una miseria.

**daniel Mateo ballesteros molina:** No.

**Carlos Alberto Barriga Gamez:** Ni siquiera fue una chocolatina.

**Alejandro Nuñez:** Sí, unos ¿Cómo se llama? Besties. ¿Cómo es? Yeah.

**Carlos Alberto Barriga Gamez:** Eh, sí, unos sufit chiquiticos, pero la c\*\*\*\*\* es para meter tanta información en un solo.

**Alejandro Nuñez:** una sola reunión.

**Carlos Alberto Barriga Gamez:** Hasta de pronto habrán preguntas que toqué omitir,

### **00:36:08**

**Laura Culma:** Ese es el problema.

**Carlos Alberto Barriga Gamez:** mockups que toqué, no sé, vainas que toqué omitir para meter bien lo del código y respondernos nosotros mismos las preguntas de que teníamos. Eh, bueno, yo creo que voy a revisar el documento porque no lo revisó. No sé, Mateo Parse, en cuanto a lo que usted quería comentar, que usted tenía como alguna idea del siguiente stream. De hecho,

**Alejandro Nuñez:** Oke.

**Carlos Alberto Barriga Gamez:** no sé si hoy nos dé tiempo para hablar de eso. Eh,

**daniel Mateo ballesteros molina:** Sí, estamos de acuerdo.

**Carlos Alberto Barriga Gamez:** sí.

**daniel Mateo ballesteros molina:** Creo que no vale. E también estoy particularmente ofendido, pero también creo que el tiempo hay que aprovecharlo. Yo estoy atrasado con la arquitectura general del sistema, entonces voy a avanzar con el tema del dominio y con Anol y con Rabit y par cositas por ahí, pero sí distribuyamos las tareas puntuales el lunes hoy no no vale la pena.

**Alejandro Nuñez:** Ok.

**Carlos Alberto Barriga Gamez:** Y voy a decir algo de pronto por WhatsApp.

### **00:37:23**

**Carlos Alberto Barriga Gamez:** podemos hablar eh sobre este documento que nos dividimos en

**daniel Mateo ballesteros molina:** que disfrutamos plan de pruebas por lo menos responsabilidad

**Carlos Alberto Barriga Gamez:** sí sería de pronto como para verificar secciones o cosas así. E y ya en debido caso también, no sé, usted había comentado, nos ha comentado Laura, mi parce que revisáramos más documentaciones de de algunos lenguajes, pero no me acuerdo cuáles eran. Eh,

**daniel Mateo ballesteros molina:** Ya ni me acuerdo, pero creo que eran y igual 90 un aplicativo está en Python y House y algo que no tenemos ni siquiera ni siquiera proyectado es el, o sea, en qué framewor no vamos a hacer.

**Carlos Alberto Barriga Gamez:** pero usted no había hecho ya como que era a ser como Angula, creo.

**daniel Mateo ballesteros molina:** Sí, no lo tengo documentado en lado. Entonces, lo que me digan,

**Carlos Alberto Barriga Gamez:** Pues por WhatsApp lo comentamos,

**daniel Mateo ballesteros molina:** yo les creo.

**Alejandro Nuñez:** Sí, creo que fue muy rápido que lo comentamos,

**Carlos Alberto Barriga Gamez:** pero porque fue por WhatsApp,

### **00:38:53**

**Alejandro Nuñez:** pero creo que sí.

**Carlos Alberto Barriga Gamez:** creo. Por ahí debe estar.

**Alejandro Nuñez:** con muy informal. Sí.

**daniel Mateo ballesteros molina:** Ah, bueno, hágale pues.

**Carlos Alberto Barriga Gamez:** Pues desde que ese desde que ese no tenga problemas con el resto de cosas, pues será, supongo.

**daniel Mateo ballesteros molina:** Ya. Nada, pues vamos a ponerlo en la full tecnológica y el servicio correspondiente para eso. También creo el repositorio y inicializo el proyector por ahí. Sí. Entonces, todos ya están en el en los repositorios que le echen un ojito en concreto al ancible. Eso tiene a lo que marca, pero ya es una forma de de ver si la arquitectura que prop, o sea, que que está sobre la mesa es la que vamos a utilizar. porfa, si le pueden echar un ojito a eso y a los microservicios también identificar las tareas en concreto del otro sprint, por lo menos globalmente. Tenemos las tareas puntuales y y los responsables para la otra semana.

### **00:39:51**

**daniel Mateo ballesteros molina:** Ah, pero sí me gustaría que que leyeran cuál es qué es lo que tenemos, o sea, pendiente para decir, "Ah, sí, yo quiero tal cosa, yo quiero tal otra." que decirle, "Bueno, este va a tener que bueno, de poder se puede decir total,

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** pero estaría chévere que cada uno eligiera eh las tareas que le parezcan importantes."

**Carlos Alberto Barriga Gamez:** de código, ¿verdad? Okay. Sí, pues sería como enterar,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** revisar más o menos y ver pues qué le llama la atención a cada uno. Igual por ahí está el documento de la arquitectura. Si no, igual esperen y ya lo mando. Y porque la arquitectura también tiene como los lenguajes, eh, sí,

**Laura Culma:** Pero sería repartirnos microservicios o qué?

**Carlos Alberto Barriga Gamez:** es buena que pues se puede hacer, pero como que sea como más la intención pues de cada uno definir pues qué quiere programar y así.

**Alejandro Nuñez:** Ok.

### **00:40:53**

**Carlos Alberto Barriga Gamez:** No sé, eso fue lo que entendí. E porque es que también no tenemos como muy cosita de lo que tenemos que hacer, de lo que aparece en el sprint 3\. Sí.

**daniel Mateo ballesteros molina:** Podríamos entonces sentarnos a hablar un poco del documento del plan de pruebas. ¿Qué les parece? ¿Qué no les parece? ¿Que sacamos? ¿Qué no sacamos?

**Carlos Alberto Barriga Gamez:** Lo ando leyendo un poco.

**Alejandro Nuñez:** Ok.

**Carlos Alberto Barriga Gamez:** No sé si alguien ya termina de leerlo.

**daniel Mateo ballesteros molina:** Entonces, démonos 10 minutos. Hablamos a las cuarto.

**Carlos Alberto Barriga Gamez:** Sí. Yeah.

**Laura Culma:** A mí me generó otro documento como un poco más específico. No sé si mando ese o solo con el que envió Mateo.

**Carlos Alberto Barriga Gamez:** ¿Quieres? mándalo.

**Laura Culma:** Vale, pues.

**daniel Mateo ballesteros molina:** Buenas.

**Alejandro Nuñez:** Buena, buena.

**daniel Mateo ballesteros molina:** Entonces, documentos lo veo particularmente bien y está como muy completo, pero a mí lo que me preocupa es que, o sea, los requerimientos funcionales que son 56 implican 56 pruebas unitarias de arranque.

### **00:52:30**

**daniel Mateo ballesteros molina:** Luego las pruebas de integración que implican todos los procesos eh completos. Creo que sí tocaría tenerlas en cuenta, pero me preocupa que que hay una carga bismal a nivel de pruebas, o sea, a este ritmo de verdad necesitaríamos que una persona se quede cua y dividir los sprints por tiempo, de modo que por lo menos las semanas que la mitad de la semana sea desarrollando y la otra mitad haciendo pruebas. Por otro lado, coloco un pool de de tecnologías que yo no tenía en la cabeza. Cre por ahí SAP y Wley, creo que SAP no tiene versión gratuita, no tiene Sbox. Ah, y es costoso, es bastante costoso. Entonces tocaría hacer una validación de ese frente. Hm. En general, bien. En general lo veo bien. A mí me pica un poco esto de que toque hacer tantas pruebas unitarias de digamos de que lo podemos incluir dentro del flujo de trabajo y también nos hace falta.

### **00:53:30**

**daniel Mateo ballesteros molina:** Bueno, siento yo que esas cuatro pruebas e pues están bien, pero hacen falta las directas, que son las de Linking y las de e esto en realidad las de Linking, que son las que uno hace en el desarrollo y luego cuando manda los PRs al servidor. Hm. Ya yo opino eso del documento.

**Carlos Alberto Barriga Gamez:** también De pronto no sé cuáles de esas pruebas pues se puedan como automatizar porque pues teniendo a una sola persona haciendo u es que es sí son hartas hartas pruebas digamos de tecnologías. A ver, por aquí nombra algunas tecnologías lo de J Unit para las unitarias. J Unit Moquito, X Unit para Cichard, Pest, Go test para go, Typecript. Hm. Containers, eso es para integración. Eh, Postman Newman. Bueno, toca. Sí, pues son varias, la verdad. Pues sería revisar cuál es como lo más importante. Además, bueno, el tema es que no se van a solucionar todos los requisitos.

### **00:54:47**

**Carlos Alberto Barriga Gamez:** Pues tengan cuenta también eso, o sea, todos los requisitos no se solucionan en el mismo sprint, en un solo sprint, sino pues algunos. Eso puede ser una de las ventas.

**daniel Mateo ballesteros molina:** Pero si si hay si hay una sección de cronograma, ¿no?

**Carlos Alberto Barriga Gamez:** Ajá. Pues sería exacto del microservicio 2,

**daniel Mateo ballesteros molina:** Creo creo que el se salió.

**Carlos Alberto Barriga Gamez:** 3 y C

**daniel Mateo ballesteros molina:** Pero por como está dividida las tareas y está dividida la arquitectura, no me queda tan claro si si los microservicios se finalicen finalicen cuando se asuma el sprint. O sea, que si hay sprints como un poco más orientados a ciertos microservicios y van a avanzar demasiado, pero si en el cuarto sprint neito tocar el primero todavía pues es algo que toca hacer.

**Carlos Alberto Barriga Gamez:** Yo tenía una duda aquí. Vea este pedazo. No entiendo por qué hablar una arquitectura axonal. Se sigue la pirámide de prueba muchos unitarias. Sigue la piramida de prueba.

### **00:55:58**

**Carlos Alberto Barriga Gamez:** Muchas unitarias sobre el dominio, menos de integración y contrato y pocas de extremo a extremo sobre los escenarios críticos, los adaptadores falsos de la arquitectura hexagonal. No sé por qué menciona eso aquí. Broer Pasarela de Paco. Canales de envío permiten probar sin gastar cuotas de los proveedores. Sí, esa parte porque es que para es que arquitectura hexagonal es muy diferente a

**Alejandro Nuñez:** lo que tenemos.

**Carlos Alberto Barriga Gamez:** pues no es tan tan diferente, pero pues que

**Alejandro Nuñez:** Pues no es tanto, pero sí siempre.

**Carlos Alberto Barriga Gamez:** es que he exagonal es más de es más modolítica, digamos Qua. fue la que revisamos con Mateo. No sé por qué está eso ahí. La que revisamos con Mateo y esa es más monolítica.

**Laura Culma:** Tal vez se se cruzaron los documentos y tomó la hexagonal, por lo que antes ya habían hecho lo de las imagen hexagonal.

**Carlos Alberto Barriga Gamez:** Eh, la hexagonal es más eh monolítica y la microservicis pues es distribuida.

### **00:57:20**

**Carlos Alberto Barriga Gamez:** Es como eso, pues sí, siento que de pronto la ventaja puede ser que sí en algunos casos toque revisar otros microservicios en no sé el microservicio เ tocara usar mucha vía para generar al tiempo, pues también las pruebas, pues mínimamente las unitarias, porque también no sé en qué punto ustedes Sé que desde el sprint, desde el sprint 4, eh, supongo que ya serían como de de integración. Pronto. por otro lado revisado con Ha.

**Laura Culma:** en mi documento hacía propuesta como de, o sea, propuso como más pruebas, eso ya quedaría muy específico y habría que eliminar, pero pues bueno, eh eso por un lado. Well,

**daniel Mateo ballesteros molina:** Mis observaciones iban orientadas al documento de Laura, que me parece que está particularmente completo, pero sí implicaría colocar en el backlock y en las tareas.

**Carlos Alberto Barriga Gamez:** Ah.

**daniel Mateo ballesteros molina:** E se me olvidó, me olvido, me olvidó como la la creación de pruebas, o sea, es que ya dejaría de ser de de incorporarse y pasaría a ser una tarea, pues son demasiados y hay unas que son particularmente difíciles porque algunas pruebas dicen cosas como, por ejemplo, simule al faca, o sea, eh monitoree el rendimiento de los points durante un tiempo, luego simulela y luego haga que se cayó y la aplicación tiene como que tener resiliencia que se caiga o identificar cómo sobrevivir a eso.

### **00:59:39** {#00:59:39}

**daniel Mateo ballesteros molina:** No.

**Carlos Alberto Barriga Gamez:** También yo había revisado, era su documento, parce, no revisé, fue el de Laura. También de pronto acotar ciertas cosas y ahí toca definir cuáles si van a ser demasiado complejas. cierto, es como por lo que realmente gente muestre es que para probar cosas de resiliencia y eso irse como por las pruebas que se ven más importantes en definitiva como de eh unitarias, integración y algo más de sistema, pero sí ver qué tan complejas son para no porque si de por si ya tenemos una carga bastante fuerte de desarrollo. Pero si yo no revisado este documento de Laura.

**Alejandro Nuñez:** Yeah.

**Carlos Alberto Barriga Gamez:** Digamos el documento de Laura del item 5.10, pruebas de regresión. No sé qué tan importantes sean.

**daniel Mateo ballesteros molina:** Disculpen, qué pena, eh, salí porque se me descargó el celular. Em, ¿qué estamos haciendo?

**Carlos Alberto Barriga Gamez:** Eh,

**Alejandro Nuñez:** Seguimos revisando los archivos de lo de las pruebas.

**Carlos Alberto Barriga Gamez:** yo andaba revisando desde Laura porque no solamente revisado de el de Mateo.

### **01:06:33** {#01:06:33}

**Carlos Alberto Barriga Gamez:** Pues sí, son varias cosas, eh, digamos lo que decía de la sección, les comenté ahorita, sección 5.10 10 pruebas de regresión. No sé qué tan importantes sean esas, eh, como para quitarle en debido caso carga a la cantidad de pruebas unitarias. También voy a averiguar que es esta qué es esta prueba de máquina de 10 estados.

**Laura Culma:** Sí, realmente en ese documento hay muchas cosas que se podrían quitar porque lo hice muy específico la vida.

**Carlos Alberto Barriga Gamez:** que dice que es una técnica de prueba basada en modelos donde se derivate que un sistema con exactamente 10 modos o situaciones posibles. ing reaccione correctamente ante los eventos y transiciones programadas. No sé si Anesa, era una máquina de 10 estados, o sea, creo que en parte también se le puede ir un poco a Right. ya de reducirle un algo teniendo en cuenta pues que son sprints eh pues que son solamente 7 semanas y adaptarlo lo que más se pueda como crew porque hasta pareciera, no sé, que esos son como unas pruebas de eh de una metodología ya como cascada o algo.

### **01:09:29** {#01:09:29}

**Carlos Alberto Barriga Gamez:** Bueno, pueden ser también, pero eh si son hartas. Sí. Bueno, no sé qué más quieran hacer en esta reunión.

**Alejandro Nuñez:** Pues que falta más

**daniel Mateo ballesteros molina:** Yo creo que por último definamos pendientes. E no, no sé.

**Alejandro Nuñez:** para el día lunes

**daniel Mateo ballesteros molina:** pruebas que lo hablamos, lo meditamos y traemos una propuesta el lunes.

**Alejandro Nuñez:** pues sí, creo que me parece bien. o si algo, si alguno de los dos como que edita más el archivo, si quieren lo pueden enviar al grupo y pues lo estudiamos para el día lunes como hablarlo ya con el archivo ya

**Laura Culma:** Vale,

**Alejandro Nuñez:** claro y pues leído.

**Laura Culma:** el de prueba. Sí,

**Alejandro Nuñez:** Sí, es de pruebas, cualquier cosa si alguno lo va a editar, pues manda la nueva versión y para el lunes lo tenemos leído y solo debatimos y ya.

**Laura Culma:** sí,

**daniel Mateo ballesteros molina:** No sé

**Laura Culma:** yo lo reviso bien y lo hago mejor porque sí está muy específico lo que les dije.

**Carlos Alberto Barriga Gamez:** Pues que este específico yo creo que sí sirve pues para saber exactamente dónde pues

### **01:10:38** {#01:10:38}

**Alejandro Nuñez:** Eh

**Carlos Alberto Barriga Gamez:** aplicarle cosas, pero si se pueden quitar algunas.

**Laura Culma:** no creo que funcione tanto específico porque pues, o sea, nos pasaría el mismo problema de los requerimientos, que los requerimientos los hicimos ya muy específico. Entonces, siento que sería como lograr un punto medio entre lo general y lo específico para que no quede tan

**Carlos Alberto Barriga Gamez:** Sí,

**Alejandro Nuñez:** Sí.

**Laura Culma:** así como lo viste ahorita, sino que quede pues bien a lo que nosotros tenemos que hacer. M.

**Carlos Alberto Barriga Gamez:** sí, reducirlo pensando en en un screw. Igual pues en cualquier caso también todos quedar como con el compromiso de de leer pues un poco más detalle ese documento de Laura y bueno,

**Alejandro Nuñez:** Sí, sí,

**Carlos Alberto Barriga Gamez:** de compromisos para el lunes, no sé qué quieran dejar además de de

**Alejandro Nuñez:** sí. Dependientes de leer el el archivo de pruebas.

**Carlos Alberto Barriga Gamez:** además de eso, no sé.

**Laura Culma:** Y creo que Mateo había dicho de leer pues lo de los microservicios y lo de

**Alejandro Nuñez:** Ah, bueno, si lo del repositorio.

### **01:11:36** {#01:11:36}

**Laura Culma:** programación

**Alejandro Nuñez:** Es lo del repositorio cada quien. Si es verdad.

**Laura Culma:** y las tareas que hay para este stream y así. M. M.

**Carlos Alberto Barriga Gamez:** Porque recuerden que eh no sé, creo que Mate a decir algo, pero pues por ahí está el cronograma. Eso está en creo que es este.

**daniel Mateo ballesteros molina:** M.

**Carlos Alberto Barriga Gamez:** ¿Dónde está? Eh, me cascta de Constitución. Ahí está el cronograma de lo que se va a hacer en teoría del igual yo lo mandé por WhatsApp también la foto que sería el sprint más o menos pues revisar en la arquitectura pues lo que tiene que ver con esto, con ese sprint 3 y pues de pronto como con ideas y y con qué cosa quiere hacer cada uno o algo. Eso entendí o algo más.

**Alejandro Nuñez:** Sí, sí, creo que yo también entendí lo mismo. Si estamos en lo correcto, Mateo.

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** Sí, todos de acuerdo.

### **01:12:36** {#01:12:36}

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** Yo entonces quedo con el compromiso otra vez del DNS, de la inicialización de Angular y avanzar un poquito con los temas de la arquitectura para arrancar a trabajar y voy a intentar, ya no lo prometo, pero entonces lo voy a intentar tener un un plan de distribución de tareas para el lunes y ya yo creo que así

**Carlos Alberto Barriga Gamez:** En cuanto a lo de la arquitectura,

**daniel Mateo ballesteros molina:** nos moveríamos.

**Carlos Alberto Barriga Gamez:** ¿qué qué le falta o sea qué le falta? ¿Qué quiere hacer? No tengo muy claro eso.

**daniel Mateo ballesteros molina:** Lo que pasa es que cosas como Rabit MQ y los encoladores y par cositas de por ahí,

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** eso todavía no está en Anibol ni instalado en el servidor. Entonces, voy a ver si lo puedo forzar la instalación desde el repositorio externo. Y lo otro que quiero hacer es por lo menos meterle uno a la mundo a cada repositorio y tener acceso desde algún point, desde el PC cada uno como para probar qué sirve.

### **01:13:35** {#01:13:35}

**daniel Mateo ballesteros molina:** Esas dos cositas.

**Carlos Alberto Barriga Gamez:** Ah, yo pensaba era como de diseño. Eh,

**daniel Mateo ballesteros molina:** Ah,

**Carlos Alberto Barriga Gamez:** es lo que se me hacía raro que yo mencionaba arquitectura.

**daniel Mateo ballesteros molina:** no,

**Carlos Alberto Barriga Gamez:** Yo decía, pues no sé si le faltaba algo de diseño, pero veo que es como más de inicializar como el reservidor, ¿no?

**daniel Mateo ballesteros molina:** sí, sí.

**Carlos Alberto Barriga Gamez:** Eh,

**daniel Mateo ballesteros molina:** es de forma, no de fondo.

**Carlos Alberto Barriga Gamez:** okay. 5000 usuarios. Bueno, en ese sentido estoy como anotando las tareas eh que pensaba ponerlas en el tablero, pero la estoy anotando en WhatsApp porque no sé ah, bueno, no sé si este sprint en qué momento se cierra, o sea, en qué momento esas tareas dejan de aparecer, ¿no? Crares Windows.

**Alejandro Nuñez:** Es que creo que no le van a terminar, ¿no? Se supone.

**daniel Mateo ballesteros molina:** Si uno le va a terminar, pero yo creo que eh lo mejor que podemos hacer es no contar con la reuniones con el cliente.

### **01:14:29**

**daniel Mateo ballesteros molina:** Avancemos y en cada reunión le presentemos lo que llevamos y más o menos sigamos el mismo flujo de trabajo que tenemos semana a semana porque Sí,

**Alejandro Nuñez:** Sí, en eso estoy de acuerdo.

**Carlos Alberto Barriga Gamez:** Es buena idea.

**Alejandro Nuñez:** Sí, porque es que la verdad,

**daniel Mateo ballesteros molina:** sí,

**Alejandro Nuñez:** Elio, pues la verdad no creo que sea la única vez que haga lo de no presentarse a la reunión, entonces pues sí estoy de acuerdo.

**daniel Mateo ballesteros molina:** sí. Y aparte si hay semanas que están como proyectadas que no que no haya reunión, ¿no? Porque en teoría toda la otra semana no debería haber reunión.

**Carlos Alberto Barriga Gamez:** Sol.

**daniel Mateo ballesteros molina:** Toca ver.

**Carlos Alberto Barriga Gamez:** la semana pasada, Alejandro, eh, que pues sí que la otra semana no iba a hacer reunión. Yo creo que tendrá que hacer la la que falta,

**Alejandro Nuñez:** Pues la que la que falta. Sí,

**Carlos Alberto Barriga Gamez:** pero no ha hecho nada de momento,

**Alejandro Nuñez:** pero pues Okay,

### **01:15:09** {#01:15:09}

**Carlos Alberto Barriga Gamez:** por ejemplo, fíjese, entonces tampoco tengo claro inocad si

**Alejandro Nuñez:** okay, okay.

**daniel Mateo ballesteros molina:** Sí.

**Alejandro Nuñez:** Listo. Creas, par.

**Carlos Alberto Barriga Gamez:** el Entonces tampoco tengo claro si el martes va a hacer reunión o no. En fin, el tema es eso, para saber en qué momento o si ya después de una fecha dejan de aparecer esas tareas de sprint, pues para yo no poderme aportar en el tablero y que queden perdidas en Espera

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** Dios.

**daniel Mateo ballesteros molina:** Y otra pregunta rara, Carlos continúa haciendo el producter hasta que tengamos la reunión con el cliente, ¿correcto?

**Carlos Alberto Barriga Gamez:** Creo me escuchan

**Alejandro Nuñez:** Sí, sí, pero pues al principio no se le escuchó muy bien,

**daniel Mateo ballesteros molina:** Ok.

**Alejandro Nuñez:** parece.

**Carlos Alberto Barriga Gamez:** a mí.

**Alejandro Nuñez:** Sí, sí, sí.

**Carlos Alberto Barriga Gamez:** Yo no le terminé de escuchar bien a Mateo, eh, que si yo seguía siendo el proer,

**Alejandro Nuñez:** Hasta que haya alguna reunión.

**Carlos Alberto Barriga Gamez:** pues sí, en definitiva, creo yo, sí,

### **01:16:18** {#01:16:18}

**Alejandro Nuñez:** Sí, pues yo también lo mismo.

**Carlos Alberto Barriga Gamez:** pues es la idea. El único problema era lo que le decía, eh, que tocaría reformular, o sea, si es el martes, pues me dio bien. Y eso que de pronto tocaría reformular que se le muestre, incluyendo cosas de ya código o algo si queda muy lejos la reunión. Em Ah, el siguiente sprint, bueno, lo he código iría desde como en teoría el martes hasta qué, hasta el sábado, domingo de la otra semana. ¿Cómo sería eso?

**Alejandro Nuñez:** Creo que sí, parce.

**daniel Mateo ballesteros molina:** Finalicemos la reuniones con el cliente. H, pero en general los sprints están pensados por semanas.

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** Movámonos así. La rotación del producto lo hacemos por reunión con el cliente, pero pues los sprints muámonos con las fechas que tenemos.

**Carlos Alberto Barriga Gamez:** Perfecto. Listo. Creo que quedamos más o menos así.

**daniel Mateo ballesteros molina:** Listo.

**Carlos Alberto Barriga Gamez:** Algo más, ¿no?

### **01:17:31** {#01:17:31}

**Carlos Alberto Barriga Gamez:** A todo, ¿no?

**Laura Culma:** Por mi parte no.

**Carlos Alberto Barriga Gamez:** ¿Cómo?

**Laura Culma:** Por mi parte no. Todo bien.

**Carlos Alberto Barriga Gamez:** Listo. Creo que sea todo,

**daniel Mateo ballesteros molina:** Opa,

**Carlos Alberto Barriga Gamez:** muchachos.

**daniel Mateo ballesteros molina:** otra reunión de 2 horas.

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** Sigamos sumando para la cuenta de cobro.

**Carlos Alberto Barriga Gamez:** al menos esta tiene transcripción. Ah, bueno, otra tarea,

**daniel Mateo ballesteros molina:** Ups.

**Carlos Alberto Barriga Gamez:** ¿no? que Mateo mande si algo transcripción para

**Alejandro Nuñez:** Ah, sí, por favor, para hacer el acta.

**daniel Mateo ballesteros molina:** Uy, pero la de la reunión. pasada se perdió. No, o sea, no no grabé un hopo.

**Alejandro Nuñez:** Ah, no, porque es que la la reunión pasada yo hice el mid, creo, y el antepasada tampoco hubo. Entonces,

**Carlos Alberto Barriga Gamez:** No,

**Alejandro Nuñez:** pues ahí yo la acta con lo que me acordé.

**Carlos Alberto Barriga Gamez:** pero pillen cómo fue.

### **01:18:12** {#01:18:12}

**Carlos Alberto Barriga Gamez:** La antepasada no hubo, que fue el lunes y Alejandro que ya la hizo, no sé en dónde está, pero la hizo el miércoles, eh, esa ahí no no entró Mateo a la reunión, pero tampoco se hizo esa. Esa no se hizo. La de lunes creo que sí se hizo.

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** La miércoles,

**Alejandro Nuñez:** la lunes yo la hice con lo que recordé.

**Carlos Alberto Barriga Gamez:** la del miércoles no hay acta por ahí,

**Alejandro Nuñez:** No, me falta me falta por hacerla así,

**Carlos Alberto Barriga Gamez:** creo.

**Alejandro Nuñez:** pero pues yo me acuerdo más o menos de lo que dijimos.

**Carlos Alberto Barriga Gamez:** breves y pues se queda la de hoy y ya, pero pues sí como bueno no sé en dónde montar esas transpciones igual las siguen montando por manteo en en el drive.

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** Sí. A ver.

**daniel Mateo ballesteros molina:** es que a mí me gustaría mucho que usáramos el Drive como unificado de documentos, pero pues está el tema con overlift, pero la conclusión es que vamos a utilizar Gira. Esa es como el acuerdo al que llegamos.

**Carlos Alberto Barriga Gamez:** Sin embargo, Gra siguió. Bueno,

**Alejandro Nuñez:** Pues yo creo

**Carlos Alberto Barriga Gamez:** podría ser una opción revisar si con Prisma podemos tener carpetas. Puede ser que Prisma pues dea como más usuarios editando en látex.

**Alejandro Nuñez:** Sí, en conjunto.

**Carlos Alberto Barriga Gamez:** ¿Qué era lo otro que iba a decir? No sé. hablando, eh,

**Alejandro Nuñez:** No, no, no, no. Nada más ya.

**Carlos Alberto Barriga Gamez:** bueno, porque eso es todo.

**Alejandro Nuñez:** Sí, pues si algo nos vemos en la próxima reunión el lunes.

**Carlos Alberto Barriga Gamez:** Listo.

**daniel Mateo ballesteros molina:** Han pues.

**Carlos Alberto Barriga Gamez:** Bueno,

**daniel Mateo ballesteros molina:** Bueno,

**Laura Culma:** Vale, chicos,

**daniel Mateo ballesteros molina:** buenas noches.

**Laura Culma:** gracias.

**Carlos Alberto Barriga Gamez:** vamos hablando.

**Alejandro Nuñez:** Chao,

**Laura Culma:** Hasta luego.

**Alejandro Nuñez:** chao.

**Carlos Alberto Barriga Gamez:** Oh.

**Alejandro Nuñez:** Feliz noche. Chao.

**daniel Mateo ballesteros molina:** Yeah.

**Alejandro Nuñez:** Chao.

### **La transcripción finalizó después de 01:20:02**

*Esta transcripción editable se generó por computadora y puede contener errores. Los usuarios también pueden cambiar el texto después de que se cree.*