# **📝 Las notas**

oct 17, 2026

## **Reunión del 16 oct 2026 a las 19:19 GMT-05:00**

Registros de la reunión [Transcripción](https://docs.google.com/document/d/1AyHVGOr0jm96PVa4nTk8JeeqKaTw9ddLKNZyq6O5l9g/edit?usp=drive_web&tab=t.7lvs4vvm2jbl) 

### **Resumen**

Revisión de arquitectura y configuración de servidores con despliegue continuo mediante GitHub Actions

**Revisión de arquitectura**  
Discusión sobre la documentación y los requerimientos entregados al docente.

**Configuración de servidores**  
Demostración práctica del acceso remoto mediante SSH y gestión de repositorios.

**Automatización y despliegue**  
Implementación de integración y despliegue continuo con Docker.

### **Decisiones**

## Requiere más debate

* **Consulta sobre la presentación de costos de arquitecturas alternativas** Se acordó consultar al profesor Elio para definir si se deben presentar estimaciones de costos para todas las arquitecturas propuestas o enfocarse únicamente en la híbrida aprobada.

* **Evaluación del cambio de nombre de la comunidad** Se acordó evaluar la posibilidad de cambiar el nombre de la comunidad de GitHub para evitar confusiones.

* **Aplazamiento de la configuración de DNS** La configuración de los DNS del proyecto se aplazó para ser tratada en la próxima reunión del lunes.

* **Definición sobre las retrospectivas sabatinas** La programación de las retrospectivas los sábados quedó pendiente de ser definida formalmente en la reunión del lunes.

## Acordada

* **Distribución del trabajo en parejas para estimaciones y arquitecturas** Se acordó dividir al equipo en parejas para realizar las estimaciones por casos de uso, puntos de función y el planteamiento de arquitecturas alternativas.

* **Selección del nombre de la empresa mediante encuesta** Se acordó que Laura enviará opciones de nombres para realizar una encuesta y seleccionar el ganador por votación.

### **Próximos pasos**

- [ ] \[daniel Mateo ballesteros molina\] Enviar requerimientos: Descargar la última versión del documento de requerimientos desde Overleaf y realizar el envío por correo electrónico.

- [ ] \[Laura Culma\] Definir nombre empresa: Proponer y someter a votación nombres para la empresa del proyecto.

- [ ] \[daniel Mateo ballesteros molina, Carlos Alberto Barriga Gamez\] Estimar costos por función: Realizar la estimación de costos basada en puntos de función para la arquitectura híbrida definida.

- [ ] \[Laura Culma, Alejandro Nuñez\] Estimar costos por casos de uso: Realizar la estimación de costos basada en casos de uso para la arquitectura híbrida definida.

- [ ] \[The group\] Proponer arquitecturas alternativas: Desarrollar y documentar dos propuestas de arquitectura adicionales incluyendo estimaciones, ventajas y desventajas.

- [ ] \[Laura Culma\] Actualizar Jira: Corregir el cronograma en Jira moviendo las tareas existentes del cronograma al backlog y asegurando que aparezcan correctamente en los sprints.

- [ ] \[daniel Mateo ballesteros molina\] Configurar servidor: Configurar el servidor de la aplicación.

- [ ] \[The group\] Consultar proceso arquitecturas: Preguntar al profesor Elio el martes sobre el procedimiento para presentar las propuestas de arquitectura adicionales.

- [ ] \[El grupo\] Preparar presentación: Elaborar la presentación con las arquitecturas y costos. Incluir el portafolio y las soluciones propuestas para el cliente.

- [ ] \[El grupo\] Calcular estimaciones: Listar las estimaciones de costos para las tres arquitecturas. Registrar los valores en el documento compartido de Drive antes del martes.

- [ ] \[El grupo\] Configurar acceso GitHub: Generar y configurar los tokens de acceso personal en GitHub. Almacenar las credenciales de forma segura para evitar pérdidas.

- [ ] \[El grupo\] Evaluar organización GitHub: Analizar la pertinencia de renombrar la organización en GitHub. Determinar si el cambio ayuda a mejorar la claridad del proyecto.

- [ ] \[The group\] Definir retrospectivas: Definir si se mantendrán las retrospectivas programadas para los sábados durante la reunión del próximo lunes.

- [ ] \[The group\] Configurar DNS: Programar y ejecutar la configuración del DNS en la próxima reunión.

- [ ] \[Carlos Alberto Barriga Gamez\] Enviar actas: Redactar y enviar al grupo las transcripciones y actas generadas por la herramienta de inteligencia artificial.

- [ ] \[The group\] Votar nombres: Participar en la encuesta enviada por Laura Culma para elegir los nombres de las empresas o proponer alternativas.

### **Detalles**

**Revisión y envío de correos sobre arquitectura y requerimientos**: Carlos Alberto Barriga Gamez señaló que inicialmente solo visualizó un correo con la arquitectura y el acta de constitución. daniel Mateo ballesteros molina respondió que envió dos correos, uno con el documento de requerimientos y casos de uso en el mismo archivo, y otro con la arquitectura completa ([00:04:02](#00:04:02)). Laura Culma advirtió que el documento de requerimientos enviado no correspondía a la última versión corregida en Overleaf de la noche anterior, por lo que daniel Mateo ballesteros molina procedió a reenviar la versión correcta ([00:05:27](#00:05:27)).

---

**Discusión sobre la documentación interna de Scrum y los entregables**: Laura Culma aclaró que documentos como el manual de aplicación, el manual técnico ligero y el Definition of Done (DOD) eran herramientas internas de Scrum y no debían enviarse al docente Elio ([00:07:15](#00:07:15)) ([00:13:09](#00:13:09)). Carlos Alberto Barriga Gamez y Laura Culma discutieron las confusiones entre el documento de arquitectura (SAD), el DOD y las plantillas de Scrum, concluyendo que aunque enviarlos por error no genera penalizaciones graves, dichos documentos no forman parte de los entregables formales exigidos, a excepción del acta de constitución ([00:08:38](#00:08:38)).

---

**Retroalimentación de Elio sobre la propuesta arquitectónica**: daniel Mateo ballesteros molina compartió la retroalimentación recibida por parte de Elio al finalizar una clase, indicando que dio el visto bueno a la arquitectura y al cronograma, pero solicitó revisar el acta de constitución y los requerimientos ([00:17:36](#00:17:36)). Asimismo, daniel Mateo ballesteros molina indicó que la propuesta presentada fue catalogada por Elio como una arquitectura híbrida entre eventos y microservicios, argumentando que ambos conceptos son interdependientes ([00:20:07](#00:20:07)).

---

**Coordinación sobre el reenvío de documentos y métricas**: Laura Culma propuso adjuntar los requerimientos y casos de uso actualizados junto con las métricas de puntos de función para evitar saturar el correo del docente con múltiples mensajes ([00:21:07](#00:21:07)). Por su parte, Carlos Alberto Barriga Gamez indicó que la estimación de costos debe integrarse en la sección 5.1 del acta de constitución y subirse de forma completa al aula virtual ([00:22:33](#00:22:33)).

---

**Definición de actividades y selección del nombre de la empresa**: El equipo acordó que Laura Culma enviará opciones de nombres para la empresa a través de WhatsApp para realizar una votación mediante encuesta. Asimismo, se distribuyó el trabajo de estimación de costos, asignando la evaluación por casos de uso a Laura Culma y Alejandro Nuñez, y la evaluación por puntos de función a daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez, enfocándose inicialmente en la arquitectura híbrida ([00:26:09](#00:26:09)) ([00:38:46](#00:38:46)).

---

**Gestión y actualización de tareas en Gira**: Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina detectaron que las tareas de planificación y requerimientos no aparecían correctamente reflejadas en el tablero de Gira ([00:29:50](#00:29:50)) ([00:42:42](#00:42:42)). Alejandro Nuñez y Laura Culma explicaron que las tareas deben crearse primero en el backlog y luego arrastrarse al cronograma del sprint activo para su correcta visualización ([00:41:24](#00:41:24)).

---

**Evaluación de la necesidad de múltiples arquitecturas y costos**: Se debatió si era obligatorio realizar estimaciones de costos para tres arquitecturas distintas ([00:17:36](#00:17:36)) ([00:25:01](#00:25:01)). daniel Mateo ballesteros molina sugirió que el costo podría ser similar dado que las bases de datos y las historias de usuario son las mismas, mientras que Laura Culma propuso consultar directamente al docente el martes sobre si dichas propuestas adicionales deben presentarse formalmente o enviarse previamente por correo ([00:33:04](#00:33:04)) ([00:36:31](#00:36:31)).

---

**Reparto de responsabilidades para arquitecturas adicionales**: El grupo acordó organizarse en parejas, conformadas por Alejandro Nuñez con Laura Culma, y Carlos Alberto Barriga Gamez con daniel Mateo ballesteros molina, para desarrollar las dos propuestas de arquitectura adicionales solicitadas por Elio como parte del portafolio de soluciones ([00:35:29](#00:35:29)) ([00:38:46](#00:38:46)). Carlos Alberto Barriga Gamez destacó que estas propuestas deben incluir tecnologías y cotizaciones aproximadas en dólares ([00:40:01](#00:40:01)).

---

**Preparación para la segunda reunión con el cliente**: Se estableció que la segunda reunión con Elio se orientará a la firma del acta de constitución, la revisión de criterios de aceptación y la resolución de dudas del primer sprint, el cual está enfocado en la autenticación con Alpaca y la configuración inicial de servidores, fijando el martes como fecha límite para tener listas las estimaciones de costos ([00:49:22](#00:49:22)) ([00:55:39](#00:55:39)).

---

**Configuración técnica del servidor remoto mediante SSH**: daniel Mateo ballesteros molina realizó una demostración práctica compartiendo pantalla sobre el acceso a un servidor remoto Ubuntu 21 mediante el protocolo Secure Shell (SSH) utilizando las credenciales proporcionadas por el proveedor ([00:59:33](#00:59:33)) ([01:02:57](#01:02:57)). Durante la sesión, explicó el uso de comandos de monitoreo de recursos como top y hop (específicamente el uso de memoria RAM, memoria Swap, núcleos de CPU y el filtrado de procesos con shift M), así como el acceso al modo de superusuario (sudo su) y el manejo básico de paquetes ([01:00:47](#01:00:47)).

---

**Administración básica de servidores y gestión de archivos**: daniel Mateo ballesteros molina explicó cómo utilizar comandos de superusuario con \`sudo\` para instalar utilidades como \`tree\` mediante el gestor de paquetes \`apt\` ([01:03:56](#01:03:56)). Asimismo, se detalló la estructura de directorios en sistemas operativos Linux, destacando que \`/etc\` almacena configuraciones de software como PostgreSQL, Postman y Docker; \`/home\` contiene a las personas usuarias; \`/boot\` resguarda configuraciones del sistema; y \`/tmp\` funciona como directorio temporal para registros y transferencia de archivos ([01:05:12](#01:05:12)). Para mover archivos entre el computador personal y el servidor, se indicó el uso del protocolo seguro de copia (\`scp\`) especificando las rutas correspondientes ([01:06:27](#01:06:27)).

---

**Creación de repositorios y generación de tokens de acceso en GitHub**: daniel Mateo ballesteros molina demostró la creación de un nuevo repositorio vacío en la organización de GitHub denominada "Final Patrones". Para autenticar las operaciones, se indicó que cada participante debe generar un token de acceso personal clásico desde la sección de configuración de desarrolladores (\`developer settings\`), otorgando los permisos necesarios y guardándolo de inmediato debido a que el sistema no lo vuelve a mostrar ([01:10:04](#01:10:04)). Laura Culma comentó que perder el token obliga a eliminarlo y generar uno nuevo ([01:11:51](#01:11:51)).

---

**Evaluación del nombre de la organización en GitHub**: Carlos Alberto Barriga Gamez propuso evaluar el cambio de nombre de la comunidad en GitHub para evitar confusiones con el nombre de materias universitarias pasadas, sugerencia que daniel Mateo ballesteros molina acordó revisar ([01:13:18](#01:13:18)).

---

**Clonación de repositorios de manera local y remota**: daniel Mateo ballesteros molina indicó que el repositorio creado se clona primero en el computador personal utilizando la dirección HTTPS y el token de acceso personal como contraseña ([01:14:21](#01:14:21)). Posteriormente, se crea una carpeta específica de repositorios (\`server gits\`) dentro del servidor para clonar allí el mismo repositorio de forma manual, evitando trasladar todo el proyecto desde el computador personal y permitiendo realizar \`pull\` directamente en el servidor ([01:16:25](#01:16:25)).

---

**Ejecución de operaciones de confirmación y actualización en Git**: daniel Mateo ballesteros molina explicó el uso del comando \`git commit \-a \-m\` para agregar y confirmar todos los cambios simultáneamente omitiendo el paso de \`git add\` ([01:20:39](#01:20:39)). Luego, se realiza la actualización del repositorio remoto en el servidor mediante \`git pull\`, requiriendo el nombre de usuario y el token de acceso ([01:21:39](#01:21:39)).

---

**Instalación de Docker y uso de Docker Compose**: daniel Mateo ballesteros molina detalló el proceso de instalación de Docker en DigitalOcean utilizando repositorios \`apt\`, claves y certificados para configurar el cliente ([01:21:39](#01:21:39)). Para verificar y gestionar los servicios en segundo plano, se utiliza la utilidad \`systemctl\`, y para levantar los contenedores se ejecuta el comando \`sudo docker compose up\`. Se identificó que el servicio expone el puerto 8000 tanto internamente como en la configuración de Docker Compose ([01:23:39](#01:23:39)).

---

**Configuración de imágenes de Docker y archivos de ignorados**: daniel Mateo ballesteros molina explicó que el archivo \`.dockerignore\` sirve para excluir carpetas locales como \`data\` (que contiene registros e imágenes temporales) de la imagen construida ([01:25:39](#01:25:39)). Para el archivo de configuración de Docker (\`Dockerfile\`), se recomienda descargar imágenes base oficiales como \`python:3.12-slim\` para optimizar el tamaño, señalando que las diferencias entre sistemas operativos como Windows y Ubuntu o Linux en librerías de geolocalización o generación de archivos PDF pueden generar inconvenientes técnicos ([01:26:44](#01:26:44)). Asimismo, se configuran variables de entorno para mejorar la compilación de Python, se define el directorio de trabajo \`/app\`, se añade un usuario sin privilegios (\`uuser\`) y se implementa una verificación de estado (\`health check\`) ([01:28:13](#01:28:13)).

---

**Configuración de volúmenes y redes internas en Docker Compose**: daniel Mateo ballesteros molina explicó que mientras el archivo de Docker crea una imagen de código comprimido, Docker Compose gestiona la instancia en el servidor definiendo volúmenes para asegurar la persistencia de datos (mapeando carpetas internas del contenedor con rutas del computador personal como \`/tmp/logs/app\`) y creando redes internas (\`network\`) aisladas para que los servicios se comuniquen mediante direcciones IP internas sin exponerse directamente a internet ([01:29:29](#01:29:29)) ([01:32:17](#01:32:17)).

---

**Configuración del servidor web NGINX y puertos de red**: daniel Mateo ballesteros molina explicó que NGINX opera como un gestor de redirección de localizadores uniformes de recursos (URLs) con carpetas como \`sites-available\` y \`sites-enabled\` ([01:05:12](#01:05:12)) ([01:35:46](#01:35:46)). Se destacó el uso del puerto 80 para solicitudes en protocolo de transferencia de hipertexto (HTTP) sin especificar puertos explícitos y del puerto 443 para comunicaciones cifradas mediante la capa de sockets seguros (SSL) ([01:37:01](#01:37:01)).

---

**Implementación de proxy inverso en NGINX para enrutamiento de interfaces de programación de aplicaciones**: daniel Mateo ballesteros molina demostró cómo configurar el archivo de NGINX para redirigir solicitudes mediante \`proxy\_pass\` hacia el puerto 8000 donde corre el servicio interno, truncando las barras iniciales para que las rutas de la interfaz de programación de aplicaciones (API) respondan correctamente ([01:44:39](#01:44:39)). Tras modificar el archivo, se ejecuta \`systemctl reload nginx\` para recargar la nueva configuración y verificar que los puntos de acceso funcionen correctamente ([01:46:16](#01:46:16)).

---

**Configuración del despliegue continuo mediante acciones de GitHub**: daniel Mateo ballesteros molina explicó la creación de ejecutores (\`runners\`) autoalojados en el servidor para Linux de 64 bits y la creación de un archivo de flujo de trabajo ubicado en \`.github/workflows/cd.yml\` ([01:47:28](#01:47:28)). Este flujo automatiza la ejecución de Docker Compose en segundo plano (\`detach\`), reconstruye las imágenes desde cero, elimina contenedores huérfanos, verifica el estado de salud del servidor y limpia imágenes obsoletas con \`prune\` cada vez que se realiza un envío (\`push\`) a la rama principal (\`main\`) ([01:53:24](#01:53:24)).

---

**Coordinación de parejas para las arquitecturas del curso**: Laura Culma interrumpió brevemente la sesión para consultar la distribución de las parejas de trabajo, confirmando Carlos Alberto Barriga Gamez que los equipos estaban formados por daniel Mateo ballesteros molina junto a Carlos Alberto Barriga Gamez, y Alejandro Nuñez junto a Laura Culma ([01:54:48](#01:54:48)).

---

**Configuración de integración continua y herramientas de calidad de código**: daniel Mateo ballesteros molina explicó la implementación de un archivo de integración continua (\`ci.yml\`) que se ejecuta en las ramas \`main\` o \`develop\` ante eventos de envío (\`push\`) o solicitudes de extracción (\`pull request\`). Este flujo configura Python, instala dependencias y ejecuta pruebas unitarias junto con herramientas de revisión de código y análisis estático (como Ruff, Flake8, Pylint, Black y MyPy), las cuales fallan el proceso de ejecución si detectan errores de calidad en el código fuente ([01:59:56](#01:59:56)).

---

**Configuración de Despliegue Continuo e Integración Continua**: daniel Mateo ballesteros molina explicó la implementación del despliegue continuo y la integración continua utilizando GitHub, detallando que se configuran las ramas (como main) para prohibir los push directos y exigir pull requests aprobados por el líder técnico tras la ejecución exitosa del runner ([02:03:27](#02:03:27)). Asimismo, daniel Mateo ballesteros molina especificó las convenciones de servicio para los repositorios, indicando que el servicio de pagos consulta el puerto 8000 y el de autenticación el puerto 8001 mediante Docker y Docker Compose para permitir la comunicación interna en la red ([02:05:01](#02:05:01)).

---

**Estructura de Archivos y Seguridad para Múltiples Repositorios**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez abordaron la gestión de múltiples repositorios (aproximadamente 14), señalando que se utiliza el mismo archivo de configuración \`.yml\` para cada uno con el fin de realizar un pull automático y compilar con Docker mientras Nginx apunta al puerto respectivo ([02:07:30](#02:07:30)). Adicionalmente, daniel Mateo ballesteros molina advirtió sobre el problema de seguridad de otorgar permisos generales a todos los colaboradores en el archivo YAML principal, sugiriendo el uso de un script de punto de entrada (\`entrypoint.sh\`) para limitar las acciones automáticas exclusivamente a la actualización de código y despliegue ([02:08:53](#02:08:53)).

---

**Acceso y Gestión del Servidor por Terminal**: Carlos Alberto Barriga Gamez planteó dudas sobre la forma de conectarse al servidor desde una carpeta local mediante la consola, a lo que daniel Mateo ballesteros molina respondió que se emplea el comando SSH con usuario e dirección IP, aclarando que el ingreso directo al servidor es poco frecuente una vez configurados los despliegues continuos y runners, limitándose a revisar registros de actividad o modificar configuraciones de Nginx ([02:10:07](#02:10:07)).

---

**Planificación de Horarios y Continuidad de la Reunión**: Ante el cansancio manifestado por Laura Culma, el grupo evaluó suspender la sesión, acordando posponer la configuración del dominio DNS para la próxima reunión programada para el lunes con la participación de Alejandro Nuñez, Carlos Alberto Barriga Gamez, daniel Mateo ballesteros molina y Laura Culma ([02:12:48](#02:12:48)).

---

**Funcionamiento de Runners y Automatización de Servicios**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez revisaron los componentes técnicos de GitHub Actions, diferenciando entre el uso del archivo temporal \`run.sh\` que bloquea la terminal y el sistema automatizado de servicios \`SBC\`, el cual permite instalar y arrancar el runner en un segundo plano para mantener la escucha activa sin consumir la consola ([02:15:04](#02:15:04)).

---

**Resolución de Credenciales y Protocolo de Actualización en el Servidor**: daniel Mateo ballesteros molina identificó y solucionó un inconveniente con la autenticación de Git en el servidor durante el git pull mediante la configuración global del ayudante de credenciales con un token ([02:19:19](#02:19:19)). Con esto, daniel Mateo ballesteros molina detalló que el flujo del CD ejecuta en orden los comandos de git fetch, git pull, Docker Compose app, verificación de salud y limpieza de imágenes huérfanas ([02:24:42](#02:24:42)).

---

**Registros de Docker y Cierre de Actividades Administrativas**: daniel Mateo ballesteros molina explicó las opciones de almacenamiento de imágenes mediante DockerHub o un registro privado local, comentando las diferencias de instalación entre Windows y Linux ([02:27:07](#02:27:07)). Finalmente, Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina conversaron sobre la asignación de responsabilidades para enviar actas y transcripciones de Gemini, la revisión pendiente de las retrospectivas de los sábados para definir el lunes, y la encuesta sobre nombres empresariales compartida por Laura Culma ([02:28:15](#02:28:15)).

*Revisa las notas de Gemini para asegurarte de que sean precisas. [Obtén sugerencias y descubre cómo Gemini toma notas](https://support.google.com/meet/answer/14754931)*

*Cómo es la calidad de **estas notas específicas?** [Responde una breve encuesta](https://google.qualtrics.com/jfe/form/SV_5bXzKQfylMIhSXc?confid=1DA3l5aq2HV2CZOTdywXDxIYOBEQAjIGCIoCIAAYAQg&detailLevel=standard&hasImages=False&entryPoint=footerMain&isGoogler=False&lang=es-US) para darnos tu opinión; por ejemplo, cuán útiles te resultaron las notas.*

# **📖 Transcripción**

oct 17, 2026

## **Reunión del 16 oct 2026 a las 19:19 GMT-05:00 \- Transcripción**

### **00:04:02** {#00:04:02}

**Carlos Alberto Barriga Gamez:** Eh, ¿cómo falta

**Laura Culma:** Hola chicos.

**Carlos Alberto Barriga Gamez:** todavía? Alejandro e Mateo, parece una pregunta, no sé, es que bueno, la lo que le íbamos a mandar a a Elio, habíamos quedado de era la arquitectura, eh el documento de la acta de Constitución y creo que lo que lo de requerimientos, pero creo que únicamente en el correo mandó la arquitectura, ¿no? O sea, bueno, sí, también el documento ese. Entonces, no sé.

**daniel Mateo ballesteros molina:** Eh, sí, Carlos, yo envié dos correos, uno con con todo, incluyendo el DD, eh, los requerimientos, los casos de uso que eran el mismo archivo, eh el documento que envió creo que Laura de la arquitectura reducida o digerible, no me acuerdo, se me olvidó el nombre y aparte envié otro correo que era el de la arquitectura completa de desarrollo. que pues ahí lo terminé de perpilar. Ese recibió algunos cambios según lo que hablé con él el web. Ah, si lo pudiéramos hablar igual, pero sí fueron dos correos.

### **00:05:27** {#00:05:27}

**Laura Culma:** pregunta.

**Carlos Alberto Barriga Gamez:** Porque es que digamos a mí solamente me aparecen los correos,

**Laura Culma:** Eh,

**Carlos Alberto Barriga Gamez:** o sea, el del acta de de la reunión con él y el de la arquitectura. El otro que me dice, "No me aparece, me aparece que solamente un documento, perdón, un correo con el la arquitectura, no, ningún otro documento adjunto,

**Laura Culma:** sí, amig,

**daniel Mateo ballesteros molina:** permite, permítame, válido. Qué penas.

**Laura Culma:** tranqui.

**Carlos Alberto Barriga Gamez:** eh,

**Laura Culma:** Y te iba a preguntar,

**Carlos Alberto Barriga Gamez:** tranquil Ok.

**Laura Culma:** Mateo, el documento que enviaste fue el de los requerimientos y bueno, y si sí si lo enviaste, enviaste, o sea, lo descargaste directamente el overlift, es que hicimos unas correcciones con Alejo eh de lo de los casos de uso, entonces no sé si habrás enviado uno, literal. Bueno, el último cambio que hice fue creo que ayer en la noche.

**daniel Mateo ballesteros molina:** No, yo envié la última versión que estaba por el WhatsApp. No, no envié la la versión del overlift.

### **00:06:29**

**daniel Mateo ballesteros molina:** Creo que vale la pena entonces que lo descarguemos y lo enviemos. O bueno, ya lo envío. Pero perdón, la verdad no se me olvidó.

**Laura Culma:** No, no,

**daniel Mateo ballesteros molina:** No caí en la cuenta.

**Laura Culma:** no hay lío, pero igual, o sea, entonces no lo enviaste.

**daniel Mateo ballesteros molina:** No, sí, sí lo envié.

**Laura Culma:** Ah.

**daniel Mateo ballesteros molina:** Sí lo envié,

**Laura Culma:** Ah. Okay.

**daniel Mateo ballesteros molina:** pero parece que solo se lo envié a permítanme entonces.

**Laura Culma:** Oh,

**daniel Mateo ballesteros molina:** Ya se lo reenvió.

**Carlos Alberto Barriga Gamez:** Sí, sí, sí. Y ah, ¿y qué qué cambiaste en esa Bueno, ¿qué cambiaron en esa última versión?

**Laura Culma:** no.

**Carlos Alberto Barriga Gamez:** 72 páginas.

**Laura Culma:** Literal,

**Carlos Alberto Barriga Gamez:** Ok.

**Laura Culma:** es que hablé con Alejo y me dijo como una modularización dentro de los casos de uso, pero no es mucho. O sea, igual si Mateo envió ese no hay lío, yo creo, porque igual después va a tocar volverle a enviar ese con los diagramas de clases y todo lo demás, así que no no hay no hay mucho lío.

### **00:07:15** {#00:07:15}

**Laura Culma:** O sea, es un cambio pequeño en los casos de uso que yo hice y ya.

**Carlos Alberto Barriga Gamez:** Oh.

**Laura Culma:** Aunque no sé si Mateo le haya envado el que tenía los gráficos de caso de uso.

**daniel Mateo ballesteros molina:** Ahí reenv el correo. ¿Podrías validar qué versión envié? No sé si env la última última última.

**Laura Culma:** Sí. No, no, ya reviso, ya reviso.

**Carlos Alberto Barriga Gamez:** Okay.

**Laura Culma:** Acta de OD, manual técnico ligero. Requerimiento. Bueno, aunque eso es del el manual técnico era de Scrom como tal, no creo que no no la que le enviaste no era la última versión.

**daniel Mateo ballesteros molina:** Enviemos una un enmendaje. Permíteme entonces descargo del overl y lo enviamos.

**Laura Culma:** Aunque sí, aunque no debiste haber enviado lo de manual de aplicación y eso porque eso pues se envía, o sea, se construye mientras se va haciendo las cosas. O sea, esos documentos del de, o sea, los documentos de Scrom eran nuestros, no era necesario enviárselos a a Elio. Lo mismo el de era solo la plantilla, porque eso se construye.

### **00:08:38** {#00:08:38}

**Laura Culma:** Dios,

**Carlos Alberto Barriga Gamez:** Pero digamos tiene como cosas malas, o sea, como cosas de o algo así.

**Laura Culma:** si digamos el DOD, o sea, ese DOD no está no tiene nada, no tiene nada. era una plantilla nada más porque el DOD es el definition of y eso está, o sea, eso es el documento de requerimientos con diagramas de clase y todo bien construido.

**Carlos Alberto Barriga Gamez:** Pues la ventaja es como que no hice como nada malo,

**Laura Culma:** que

**Carlos Alberto Barriga Gamez:** creo. O sea, es como la plantilla base, pero no pues no nos embala,

**Laura Culma:** sí, si no da pena haberlo enviado,

**Carlos Alberto Barriga Gamez:** creo. O sea,

**Laura Culma:** pero no hay lío. Y lo mismo con el manual de,

**Carlos Alberto Barriga Gamez:** entonces

**Laura Culma:** o sea, si el manual de aplicación, el manual técnico ligero, esos eran documentos nuestros de Scrom, que fue el listado que envió Mateo, que me envió Mateo cuando estábamos hablando de ello.

**Carlos Alberto Barriga Gamez:** digamos, ese DOD, ese documento DOD, yo nunca supe de dónde salió, o sea, ¿Por qué lo agregamos?

### **00:09:45**

**Carlos Alberto Barriga Gamez:** Porque yo no recuerdo haberlo visto como en la documentación.

**Laura Culma:** No, sí está la documentada en lo que envió Elio. El DOD básicamente es, o sea, literal, todo con requerimientos, diagrama de clases, casos de uso, todo, todo, todo. Es el definition of de, déjame un segundo,

**Carlos Alberto Barriga Gamez:** Okay, ese es el que,

**Laura Culma:** ya lo busco.

**Carlos Alberto Barriga Gamez:** o sea, es el que se llama, no es el SAT. Bueno,

**Laura Culma:** Ah,

**Carlos Alberto Barriga Gamez:** es que en el documento se llama SAT.

**Laura Culma:** sí, no, sí, tiene razón. Estoy confundiendo cosas.

**Carlos Alberto Barriga Gamez:** Porque o sea,

**Laura Culma:** Estoy como digo cosas.

**Carlos Alberto Barriga Gamez:** es que

**Laura Culma:** Sí, sí, sí. El SAD es el que tiene todo. Este DOD es de Scrom.

**Carlos Alberto Barriga Gamez:** te jode. Uy,

**Laura Culma:** Ah, sí.

**Carlos Alberto Barriga Gamez:** pero sé la verdad yo no lo

**Laura Culma:** Criterios estándar y cierres de sprint. Calidad de código. No, si no nos envala para nada.

### **00:10:34**

**Laura Culma:** Estaba confundida con otra cosa. Gracias, Carlos. estaba confundida con el.

**Carlos Alberto Barriga Gamez:** porque es que pero igual todavía me queda todavía la duda porque se hace de la verdad yo no sé, o sea, dices que descrumes o en dónde aparece o que por Ok.

**Laura Culma:** Bueno, de lo que yo investigué es básicamente cómo explicarlo, o sea,

**daniel Mateo ballesteros molina:** Lo que pasa es que el DOD es,

**Laura Culma:** que evidencias de los sprints y así.

**daniel Mateo ballesteros molina:** no, el DOD es un documento

**Carlos Alberto Barriga Gamez:** Se le fue el internet. Bueno,

**daniel Mateo ballesteros molina:** que tiene que llenar el cliente para que a partir de los que nosotros entregamos esos requerimientos A

**Carlos Alberto Barriga Gamez:** parece tiene un poco mal el internet.

**daniel Mateo ballesteros molina:** permítanme un momentico, entonces ya lo mejor.

**Carlos Alberto Barriga Gamez:** Ah,

**Laura Culma:** Seguro,

**Carlos Alberto Barriga Gamez:** ya está escribiendo por WhatsApp.

**daniel Mateo ballesteros molina:** Pero el DOD es es con lo que nos firman,

**Laura Culma:** porque de lo que yo investigué del DOD,

**daniel Mateo ballesteros molina:** es decir, que se considera que es para que nos paguen.

### **00:11:49**

**Laura Culma:** de hecho el DOD no sé porque cuando yo

**daniel Mateo ballesteros molina:** Yeah.

**Laura Culma:** investigué el definition Don, eso era un tablero de Scrom que creo que yo se los dije en el grupo, o sea, cuando yo lo investigué, el definition of ya les muestro, era un tablero de Scrom iban como completando los sprints. Según yo no tiene nada que ver con con eso, con lo que dice Mateo,

**Carlos Alberto Barriga Gamez:** Pero y entonces se documentó

**Laura Culma:** o sea, yo lo puse en un documento para como tenerlo ahí en un documento. Sí, en un documento, pero o sea, es, no sé si ven la tabla, la última tabla que hay ahí, o sea, así es más o menos como se como lo puse. O sea, ahí es como el cada sprint se firma el responsable y digamos eh para el resultado de evidencia se pone una evidencia de lo que se hizo.

**Carlos Alberto Barriga Gamez:** ¿Por

**Laura Culma:** Entonces ahí era como el elemento del definition of historia de usuario, revisión de código, el buil, validación de normas, despliegue, demostración y así.

### **00:13:09** {#00:13:09}

**Laura Culma:** Pero ya les muestro lo que yo había encontrado en internet porque yo tampoco había entendido que era ese definition of y en el

**Carlos Alberto Barriga Gamez:** qué usa?

**Laura Culma:** grupo les envió, pero porque eso es propiamente algo de Scrom, es como un checklist. más no eso no. O sea, ninguno de esos tres documentos se le envía a Elio. Bueno, solo diría que el manual de aplicación, que es como se usa la si la aplicación.

**Carlos Alberto Barriga Gamez:** Es que sí, de hecho, o sea, era una pregunta que tenía hace mucho tiempo, pero pues no sé, como que se había pasado entre tantas cosas porque no encontraba eso entre los entregables que aparecen en el en el PS del enunciado.

**Laura Culma:** Sí, no, eso eso no es un ente legable, ni el manual técnico ligero,

**Carlos Alberto Barriga Gamez:** Bueno,

**Laura Culma:** ni el definition.

**Carlos Alberto Barriga Gamez:** el el manual sí es un entregable, pero no sé ligero. No, no sé qué diferencia hay con el ligero.

**Laura Culma:** No, no, no. el ligero. Bueno, el manual técnico era es literal como el paso a paso de cómo funciona la aplicación, que eso lo vamos a tener que hacer ya cuando la aplicación esté lista, eso es un prom y que la haga literal el paso a paso de cómo funciona.

### **00:14:23**

**Laura Culma:** Y el técnico ligero era, si no estoy mal, el eh como si la explicación de la arquitectura, el propósito, los componentes, que eso de hecho no tendría que haberse tenido listo según la lógica de Elio, porque o sea, nosotros escogimos a machetazos la solución de microservicios. Ese manual técnico ligero es como un brochetazo de como lo que queremos hacer.

**Carlos Alberto Barriga Gamez:** Ah, se salió Mateo. Espera a ver.

**Laura Culma:** Ya,

**Carlos Alberto Barriga Gamez:** Pero entonces eh sí,

**Laura Culma:** pero sí ese,

**Carlos Alberto Barriga Gamez:** Bueno,

**Laura Culma:** o sea, bueno, no nos embala para nada, pero es como que lo va a mirar y va a ver eso hacíido y va a decir, "Bueno, ¿y eso qué? ¿Por qué nada de O sea, si eso como es de Scrom es propiamente nuestro? Elio no tiene nada que ver ahí en esos documentos. No, otra no. A ver,

**Carlos Alberto Barriga Gamez:** Lástima que se haya eso, pero bueno. esta constitución, eh

**Laura Culma:** el único que se firma, se hace firmar por Helio es en efecto de la acta de Constitución.

### **00:15:50**

**Carlos Alberto Barriga Gamez:** y y aquí te puedo,

**Laura Culma:** Bueno, ¿cómo es el Ya llegó Alejandro? Así como es el día.

**Carlos Alberto Barriga Gamez:** pero ahora salió.

**Laura Culma:** Sí. Eh,

**Carlos Alberto Barriga Gamez:** que es importante que Mateo dijera,

**Laura Culma:** Alejo.

**Carlos Alberto Barriga Gamez:** "Ah, ¿cómo va, Alejandro?" No sé,

**Laura Culma:** Hola, Alejo.

**Carlos Alberto Barriga Gamez:** no.

**Laura Culma:** Sí.

**Carlos Alberto Barriga Gamez:** Pues en primer lugar sería importante era hablar de lo que Pedelio le dijo en la reunión a a Mateo. No, en ese momentico al final de la clase.

**Laura Culma:** Pues creo que solo fue lo de que nosotros no. Bueno, ese sería uno que Mateo nos dijera eso. ¿Qué más vamos a distribuir hoy?

**Carlos Alberto Barriga Gamez:** A ver, en teoría, eh, ya tenemos, bueno, dividido eso sería eh que ustedes iba el son, por eso que también me causa dudas es eh finalmente si hacemos eh la evaluación de costos para todas las tres arquitecturas propuestas, porque tocaría proponer más arquitecturas.

**Laura Culma:** Pues no sé si sea necesario, teniendo en cuenta que Elio le dijo eso a Mateo.

### **00:17:36** {#00:17:36}

**Laura Culma:** Mateo, una pregunta. Hola, de nuevo, ¿nos escuchas?

**daniel Mateo ballesteros molina:** Yo sí parte claro. Yeah.

**Laura Culma:** Okay. Bueno, teníamos la duda con Carlos de si es necesario hacer una estimación igual de costos de otras arquitecturas, teniendo en cuenta que pues según lo que tendí es que Elio te dijo que nosotros No.

**Carlos Alberto Barriga Gamez:** M.

**Laura Culma:** que le hagamos con microservicios de una.

**Carlos Alberto Barriga Gamez:** Y si algo si puede comentar también lo que más o menos le dijo Elio para ordenar la reunión de hoy.

**daniel Mateo ballesteros molina:** Aló.

**Carlos Alberto Barriga Gamez:** Eh, ya ahora sí se escucha, parce.

**daniel Mateo ballesteros molina:** Ya.

**Carlos Alberto Barriga Gamez:** No sé si

**daniel Mateo ballesteros molina:** Ah, sí. Eh, entonces, hm, a mí lo que me estaba comentando era que eh todo, o sea, ningún grupo le comentó sobre el acta de Constitución, sobre los requerimientos y sobre los anexos. Entonces, que todos van a tener que llegar con una propuesta el jueves, ¿cierto? Y y ya empezar a a desarrollar.

### **00:19:08**

**daniel Mateo ballesteros molina:** Lo que él me dijo fue, "Envíeme por correo lo que ya acordamos." É, le estuve echando un ojo a a la arquitectura, a nuestro diagrama de tiempo, a a par cositas por ahí y el man en general le ha visto bueno a a todo. Hm. Pero que eh se sienta a ver los el acta de constitución, el borrador que tenemos la primer versión. Hm. Y ya. y eso y entonces pues nosotros no empezaríamos el desarrollo una semana tarde, sino que la empezaríamos en la otra semana. Ah, entonces yo le envié todo por correo para que nos dé el feedback y firmemos eso el jueves. Esa es la lógica que tenemos. Sin embargo, nosotros igual tenemos que hacer la los estudios de costos y y los planteamientos de las tres arquitecturas. Eso es lo que yo le entendí.

**Laura Culma:** Okay,

**daniel Mateo ballesteros molina:** M.

**Laura Culma:** pues igual siento que Ah, bueno, es que ahí meto en el este Carlos.

### **00:20:07** {#00:20:07}

**Laura Culma:** Bueno, yo creo que como ya Mateo hizo la de microservicios, que nosotros hagamos otras estim o bueno, otras dos estimaciones y ya no.

**Carlos Alberto Barriga Gamez:** Pues qué te tocaría hacer las estimaciones de todo.

**daniel Mateo ballesteros molina:** Yo yo hablando con él,

**Carlos Alberto Barriga Gamez:** No.

**daniel Mateo ballesteros molina:** por otra por otro lado, yo le estaba comentando cuál era la arquitectura que que nosotros proponíamos y me dijo que eso no es microservicios, que nosotros en realidad tenemos una, o sea, que la la propuesta que le pasé no es microservicios sino híbrida entre eventos y microservicios porque lo que Él me decía era que,

**Laura Culma:** Sí.

**daniel Mateo ballesteros molina:** digamos, microservicios no tiene ningún sentido si si uno no habla de eventos y eventos no tiene ningún sentido si uno no habla de microservicios. Entonces que que por la fuerte acoplación que tenemos como en la distribución nosotros tenemos una híbrida. Entonces, una solución completa en microservicios, una completa en eventos, una completa en diferentes frentes eh pues digamos creo que todavía sería válida.

**Laura Culma:** Okay, podría ser.

### **00:21:07** {#00:21:07}

**Carlos Alberto Barriga Gamez:** A ver, eh, aparece algo en cualquier momento cuando pueda en pues nos manda, sí, nos manda reenviado el el correo ya con eso que escribí en WhatsApp, que sería solamente el acta de constitución, eh los requerimientos, casos de uso, que ya es arreglado con la última versión de overly y e lo último era la arquitectura, que supongo que toca reenviárseela a Helio. de esas tres cosas en ese sentido, eh,

**Laura Culma:** Eh, bueno, yo siento que igual no le reenviemos

**daniel Mateo ballesteros molina:** Qué pena. Un paréntesis, un paréntesis. Antes podrían colocarle un puntico a la URL del overl. M.

**Laura Culma:** eh no iba a hablar justo de eso. Pues más bien enviemos ese documento junto con las métricas, porque siento que igualio va a tener muchos documentos volados. Eh, después de todo, igual ahí lo único que faltó de ese documento que envió Mateo fue literal los gráficos de casos de uso. Entonces, no creo que sea tan necesario enviarlo en un correo aparte, sino más bien cuando enviemos lo de métricas y todo eso, lo enviamos, enviamos los requerimientos de caso de uso actualizado con los diagramas y pues como igual vamos a enviar las métricas de casos de uso y lo demás, pues ahí se complementa.

### **00:22:33** {#00:22:33}

**Carlos Alberto Barriga Gamez:** Eh,

**Laura Culma:** Siento yo opino yo,

**Carlos Alberto Barriga Gamez:** con métricas, ¿a qué te refieres?

**Laura Culma:** eh con literal lo que nos dejó, lo que explicó de los puntos y el ejemplo que envié yo.

**Carlos Alberto Barriga Gamez:** Eh, sería eso estimación. Sí,

**daniel Mateo ballesteros molina:** Pero en mis cuentas eso no se envía por correo,

**Laura Culma:** Esas métricas al

**daniel Mateo ballesteros molina:** eso se sube al aula. M.

**Carlos Alberto Barriga Gamez:** no, pero porque vean, vean, vean. Eh, bueno, entre cosas de lo que de lo que nos toca hacer, eh, eh, eso de costos, esa estimación de costos se añade al acta de constitución. Entonces, pues ya enviamos un acta de Constitución, sería ya enviar la reglada con, supongo que también el otro documento de requerimientos, pero bueno, el acta de Constitución sería añadirle eh la estimación de costos, eh arreglarle el tema de eh las reuniones que se van a hacer y ah bueno, y lo que se sube en Mol, o sea, en el documento del eh del acta de Constitución se sube como la estimación como reducida a lo que es eh de costos tanto por puntos de función como por casos de uso y en el en el aula virtual se sube como un documento como más completo.

### **00:23:53**

**Carlos Alberto Barriga Gamez:** Eso lo entendí. Ah. Entonces, e

**Laura Culma:** Eh, sí, puede ser. Pues igual no hay lo en que no nuevamente, repito, no haya no haya enviado Mateo la última versión de esto. Solo igual no quiero que tampoco el se llene de correos, o sea, desde que ya le llegan muchos correos de pues los demás grupos y nosotros enviándole enviándole correo, pues nada tampoco, ¿eh?

**Carlos Alberto Barriga Gamez:** quería mandarse el arreglado con pues con lo otro que

**Laura Culma:** ¿no? O ya después cuando se vaya evolucionando y írsela enviándola.

**Carlos Alberto Barriga Gamez:** dar,

**Laura Culma:** Igual solo son los gráficos de caso de uso literal. Lo único que agregamos con Alejo fue lo único.

**Carlos Alberto Barriga Gamez:** o sea,

**Laura Culma:** Entonces,

**Carlos Alberto Barriga Gamez:** bueno, eh, pero para el siguiente correo que le vamos a enviar sería enviarle el el acta de constitución con eso de costos,

**Laura Culma:** Ajá.

**Carlos Alberto Barriga Gamez:** supongo. O sea,

**Laura Culma:** Sí.

**Carlos Alberto Barriga Gamez:** listo. Ahí el tema es toca meterle costos, pero le ponemos de las tres arquitecturas, supongo.

### **00:25:01** {#00:25:01}

**Carlos Alberto Barriga Gamez:** Es que ese es el problema que tocaría Oh.

**Laura Culma:** No creo que a la acta de constitución, como ya igual Elio le dio el visto bueno a Mateo,

**daniel Mateo ballesteros molina:** No.

**Laura Culma:** solo ponerle la micro, bueno, la híbrida, pero como por formalidad enviarle pues también las otras propuestas que vamos a construir, pero pues de una ya como Elio le dio el visto bueno a Mateo, pues no perder el tiempo de como bueno, te las enviamos y luego te enviamos otra con costos, ¿no? Pues ya pues opino eso, yo creo.

**Carlos Alberto Barriga Gamez:** Y las otras propuestas de arquitectura, eh, ¿dónde las ponemos?

**Laura Culma:** Eh, esa según lo que le entendí a Elio, no sé si se le presenten en la próxima reunión, pues sería como, mira, eh, o sea, no sé cómo será ahí eso con Elio, ya que le dio el punto visto a Mateo, o sea, yo hubiera dicho no hacer ninguna otra propuesta,

**daniel Mateo ballesteros molina:** Ok.

**Laura Culma:** pero supongo que Elio quiere ese ejercicio de analizar propuestas, así que esto pues sería preguntarle el martes esa propuesta, ¿dónde se le envía?

### **00:26:09** {#00:26:09}

**Laura Culma:** O si se le presenta en la reunión, teniendo en cuenta eso de Mateo, no sé.

**Carlos Alberto Barriga Gamez:** Bueno, entre las cosas que nos tocaría hacer, eh, está eso. Bueno, en una parte nos toca actualizar el gira, nos toca ponerle el nombre a la empresa, necesitamos ideas. Yo creo que a partir de eso han pensado en ideas para el nombre.

**Laura Culma:** No, eso no sé, o sea, sí es importante, pero en cualquier momentico lo hacemos. ¿Qué vamos a repartir de actividades hoy? ¿Como qué es lo que hay que hacer?

**Carlos Alberto Barriga Gamez:** sería eso.

**Laura Culma:** M.

**Carlos Alberto Barriga Gamez:** Ya dividimos la estimación de por casos de uso y por función. función. O sea, ustedes dos, o sea, Alejandro y Laura van en casos de uso y con Mateo vamos en porción, eh, que sería solamente, supongo que para la arquitectura mezclada, la de eh la hibridad,

**Laura Culma:** La híbrida. Sí,

**Carlos Alberto Barriga Gamez:** la de microservicios y y eventos.

**Laura Culma:** sí.

**Carlos Alberto Barriga Gamez:** Nos tocaría definir eso en pues sería en otro documento.

### **00:27:24**

**Carlos Alberto Barriga Gamez:** Que vamos poniéndolo aquí. Eh, Eh

**Laura Culma:** Sí, sería eso. Eh, también igual creo que igual no es muy difícil hacer una estimación de otra arquitectura, se hace rapidito. Entonces sería como también que dividieras quiénes hacen las otras dos estimaciones de lo que quieran, de la arquitectura que quieran para pues igual tener eso por si Elio lo pide, pues si no lo pide pues no, pero creo que tal vez sí lo pediría porque él quiere pues sí que miremos varios frentes. Eh, ¿qué más quedaría pendiente?

**Carlos Alberto Barriga Gamez:** Bueno, esa estimación en teoría la de microservicios tocaría añadirla acá en este documento del acta de constitución. Eh, toca poner las arquitecturas, las nuevas.

**Laura Culma:** Bueno, uno,

**Carlos Alberto Barriga Gamez:** Esas arquitecturas nuevas toca toca ponerlas.

**Laura Culma:** yo creo que el

**Carlos Alberto Barriga Gamez:** Bueno, eh yo creo que le dijo que sería bueno que hubiésemos llevado una presentación o mejor dicho llevar como una presentación al momento de de hablarle a él para

**Laura Culma:** Me parece una super idea y con, o sea, lo que dijo él de hablarle es sencillo, como si realmente fuera un cliente y no supiera nada.

### **00:28:46**

**Laura Culma:** Me parece una buena idea llevarle una presentación. Bueno, entonces yo creo que primer punto ahí de pendiente sería el nombre de la empresa. Ese es un pendiente que pues sí, o sea, sacarlo de una vez en estos días, no complicarnos más con eso y sacarlo.

**Carlos Alberto Barriga Gamez:** ese nos tocó ponerlo en el acta de Constitución,

**Laura Culma:** Ajá.

**Carlos Alberto Barriga Gamez:** creo, y en las próximas eh actas de reuniones. Eh, ¿qué otra cosa?

**Laura Culma:** Bueno, eso pendiente. Luego, pues bueno, lo de métricas también está pendiente. Las estimaciones de arquitecturas, ¿qué más está pendiente? Creo que nada más por el momento.

**Carlos Alberto Barriga Gamez:** A ver, sí, me estoy tratando de acordar. A ver, ¿qué más? Bueno,

**daniel Mateo ballesteros molina:** Y si me regalan un si me regalan un campito para la configuración del

**Carlos Alberto Barriga Gamez:** en el gira que ir parcer

**daniel Mateo ballesteros molina:** servidor,

**Laura Culma:** Ah,

**Carlos Alberto Barriga Gamez:** así

**Laura Culma:** sí. ¡Uf\! Mateo, inclúyeme a eso, por favor, que a mí me interesa saber cómo lo haces.

### **00:29:50** {#00:29:50}

**Laura Culma:** O sea, me dices cuándo tú lo vas a hacer

**daniel Mateo ballesteros molina:** pero o sea, si alcanzamos ahorita en una de esas

**Carlos Alberto Barriga Gamez:** y en el girano Yeah. nos toca pues eh actualizar las cosas. Por ejemplo, en el Gira, me parece que tú no pusiste la actividad esa de pues que ustedes estaban encargados de requerimientos y casos de uso o sí.

**Laura Culma:** Yo lo puse, sí, yo lo puse en cronogramas, si no esto es que no sabía dónde ponerlo. Yo lo puse ahí. Ahí está Laura Culma, historias de usuario, diagramas, casos de uso, acta de constitución con o sin costos o dónde tengo que ponerla.

**Carlos Alberto Barriga Gamez:** Ok. Bueno, si no.

**Laura Culma:** Pues yo la puse ahí porque realmente no sabía dónde

**Carlos Alberto Barriga Gamez:** Okay, ahí está.

**daniel Mateo ballesteros molina:** y que entiendo de pronto Alejandro nos puede dar un poco más de luz,

**Carlos Alberto Barriga Gamez:** El tema es que no aparece aquí.

**daniel Mateo ballesteros molina:** pero creo que uno lo coloca en el backlock y del backlock lo saca al cronograma y a las y al tablero de Yeah.

### **00:30:43**

**Laura Culma:** Oh,

**Carlos Alberto Barriga Gamez:** Es que preciso se salió,

**Laura Culma:** creo que sí,

**Carlos Alberto Barriga Gamez:** parce, creo.

**Laura Culma:** pero tienes razón,

**Carlos Alberto Barriga Gamez:** Ah.

**Laura Culma:** Mateo, porque yo directamente lo puse ahí en el cronograma. Sprint 1, sprint. Ahí debería yo añadir crear y de ahí lo paso al cronograma, ¿verdad? Porque eso hace parte del sprint. Sí, tienes razón. Si quieren yo corrijo eso, no me demoro nada. Agregar esos ahí.

**Carlos Alberto Barriga Gamez:** dijimos que vamos a la estimación de costo vamos a hacerla también para las otras dos opciones de arquitectura porque eso sería bastante trabajo, ¿no? pues solamente vamos a hacer las otras dos opciones de arquitectura sin costos, o sea,

**Laura Culma:** Eh, pues yo no sé, yo no creo que sea necesario meterle tanto a eso, o sea, hacer la la propuesta y si algo como tú ya hiciste una estimación de los trabajadores y demás, eso queda igual. sería como investigar un poco de los recursos tecnológicos que implican otras arquitecturas, pero no creo que sea muy tedioso igual tampoco meterle mucho a eso porque pues ya sabemos la arquitectura con la que vamos a trabajar, pienso yo.

### **00:32:08**

**Carlos Alberto Barriga Gamez:** Es que igual ahí me causa dudas porque porque entonces no sé hasta qué punto le debo hablar yo en la próxima reunión con él, o sea,

**Laura Culma:** Pues si quieres le preguntamos el martes,

**Carlos Alberto Barriga Gamez:** para que sí sea si sea de provecho la la

**Laura Culma:** o sea, el martes igual vamos a tener clase.

**Carlos Alberto Barriga Gamez:** reunión y no vayamos a hablar como de de una arquitectura que, o sea, cuando ya en definitiva nos dio la mal de una, Yo pondré a hablarle otras arquitecturas y que eso no sé que por alguna razón él diga que

**daniel Mateo ballesteros molina:** No, no, pero ojo,

**Carlos Alberto Barriga Gamez:** entonces quiere arquitectura.

**daniel Mateo ballesteros molina:** ojo, porque nosotros tenemos el bypass del correo, entonces nosotros podemos enviarle por correo e las propuestas que tengamos y preguntarle qué le cambiaría, qué opina, qué agrega, qué no agrega. Igual no sé hasta qué punto sí sea necesario hacer el planteamiento de costos de los diferentes. arquitecturas, porque en mi cabeza eh las bases de datos son las mismas.

**Carlos Alberto Barriga Gamez:** Esto

### **00:33:04** {#00:33:04}

**daniel Mateo ballesteros molina:** Organizamos los servicios y organizamos las ideas y y de pronto las ideas, pero siempre vamos a tener como una consulta de no sé qué, una consulta de si sé cuántas y en los puntos de de evaluación que nos toca con Carlos, hm, pues nos va a dar el mismo estimado para las tres arquitecturas. Las historias de usuario también son las mismas. Entonces, me imagino que eh las tres arquitecturas nos van a entregar el mismo coste, asumo yo.

**Carlos Alberto Barriga Gamez:** Es que de pronto y puede cambiar como por lo de los valores. de carga, digamos, de microservicios o cosas así. Bueno,

**Laura Culma:** Eh,

**Carlos Alberto Barriga Gamez:** de las cosas que toca hacer sería

**Laura Culma:** igual si quieres para salir de la duda de eso directamente le preguntamos el martes y ya para porque la reunión tengo entendido que es jueves,

**daniel Mateo ballesteros molina:** Ya, de acuerdo. Doct.

**Laura Culma:** entonces no, o sea, igual tenerlo hecho, si hay que hacerlo de costos, igual lo que te digo, no meterle tanto a eso porque pues ya Elio le dijo algo a Mateo, seguir y ligarnos con eso, pero igual eh no es solo como trabajo de lo que él nos mandó a hacer del proyecto, sino sino él lo que quiere es también involucrarlo de la academia, que eso es mirar y abrir y mirar todas las opciones, que es todo lo que él nos ha enseñado.

### **00:34:19**

**Laura Culma:** Entonces, igual para sacarnos de dudas de eso como, "Profe, ven, ya tú nos dijiste lo del aval, pero igual nosotros eh hicimos lo que dijiste de mirar otras arquitecturas, pero queríamos preguntarte si en la reunión también te presentamos eso ya de una empezamos a hablar en materia de lo que le dijo a Mateo y ya no hay lío.

**daniel Mateo ballesteros molina:** Igual si el tema es muy urgente, escribamosle mañana. Yo le escribo.

**Laura Culma:** No, no, para qué tenemos clase el martes. Dejémoslo reposar.

**daniel Mateo ballesteros molina:** Bueno, listo. Pues vámonos así.

**Laura Culma:** ¿Por qué dos correos hoy y escribirle un sábado?

**daniel Mateo ballesteros molina:** Carlos está de acuerdo.

**Carlos Alberto Barriga Gamez:** Es que no sé lo que pues

**Laura Culma:** Ali o no le va a gustar que le escriba uno un sábado.

**Carlos Alberto Barriga Gamez:** es que yo me acordé esa parte que dice en el mall que que si lo hacen trabajar un fin de semana, bueno, como que no. A ver, eso dice aquí, eh, esto que sí dice si me hacen la hora un fin de semana como bueno, hay tabla, lo que sea, si no no quería enfocarnos en dejar desde ya hoy dividido quién hace como la estimación de una arquitectura y cuáles son las dos arquitecturas extra que vamos a proponer.

### **00:35:29** {#00:35:29}

**Carlos Alberto Barriga Gamez:** O sea, Mateo dijo como que las arquitecturas por separado, o sea, eh microservicios y y la otra que sea eventos o eso fue lo que le entendí o porque al

**daniel Mateo ballesteros molina:** Yo digo que que yo creo que está habilitado. Yo creo que por otro lado la las, o sea, la naturaleza de este aplicativo nos fuerza que no podamos usar una única arquitectura, es decir, no podemos enviar notificaciones sin eventos y no podemos monitorear el el mercado sin sin esto, sin microservicios. Pero yo creo que ese es ese es el discurso que yo me hice a mí mismo. Yo creo que no se trata de delimitarse a una arquitectura, sino una recomendación de una estructura y entonces según la el que sea el responsable que que presente una arquitectura y ya. O sea, que no no se limite,

**Carlos Alberto Barriga Gamez:** Pues sería

**daniel Mateo ballesteros molina:** o sea, que asuma el frente de trabajo y diga como, "Ah, esto puede ser, esto puede ser, esto puede ser.

### **00:36:31** {#00:36:31}

**Carlos Alberto Barriga Gamez:** pues sería también dividirnos de dos y dos, ¿no? O sea, dos personas hacen una arquitectura y dos otra.

**Laura Culma:** Pues delega tú que eres el líder de esta semana, ordena.

**Carlos Alberto Barriga Gamez:** No, no sé. Pues díganme porque no se trata.

**Laura Culma:** No, yo la verdad cualquier cosa que ustedes digan estoy bien. Desde que pues si trabajemos todos si hagamos cualquier cosa estoy bien. Igual pues sí, o sea, preguntar el martes si hay que presentarle. En caso de que haya que presentarle en la reunión, ahí sí le tocaría a Carlos presentar todas las arquitecturas porque en la reunión solo va Carlos. Pero si no y si hay que presentarle como en clases las arquitecturas, pues sí que cada uno las presente así. Eso quedó como muy concluso por parte de Elio, pero pues tener las listas el martes, preguntarle y ya dependiendo de lo del martes ahí miramos cómo cómo se presenta o si hay que presentarlas al menos o solo enviarlas por correo.

**Alejandro Nuñez:** Sí, es verdad.

**Laura Culma:** Pero el de hacerlas si o sea, Carlos, toma la batuta cualquier yo con cualquiera si de dos a dos o si me toca hacer una y alguien más hac otra cosa, cualquier cosa estoy viendo.

### **00:37:45**

**Laura Culma:** M.

**Alejandro Nuñez:** Muchachos, buenas noches. Es que se me fue el internet, pero ya estoy. ¿Me escuchan bien?

**Carlos Alberto Barriga Gamez:** Eh, sí, parce.

**Alejandro Nuñez:** ¡Epa\! ¡Epa\! Qué pena. Es que hasta que reiniciar el mod.

**Carlos Alberto Barriga Gamez:** Dale, tranqui. Eh, pues ahí estamos hablando, eh, bueno, no ya el WhatsApp. Las cosas que nos toca hacer sería el nombre de la empresa,

**Alejandro Nuñez:** Listo.

**Carlos Alberto Barriga Gamez:** eh básicamente las estimaciones de costos eh de

**Alejandro Nuñez:** Sí, lo que habamos quedado

**Carlos Alberto Barriga Gamez:** costo y e por función y por pero sería esa es

**Alejandro Nuñez:** y por casas de usos.

**Carlos Alberto Barriga Gamez:** solamente para eh para la arquitectura que Ya definimos y también nos toca

**Alejandro Nuñez:** Listo, listo. ¿Ya definimos el nombre o todavía no?

**Carlos Alberto Barriga Gamez:** dividirnos, ¿no? No hemos definido el nombre.

**Alejandro Nuñez:** Ah, okay,

**Carlos Alberto Barriga Gamez:** Es de si tiene.

**Alejandro Nuñez:** okay. Toca definirlo ho

**Carlos Alberto Barriga Gamez:** Sí,

### **00:38:46** {#00:38:46}

**Laura Culma:** ¿Quieren?

**Carlos Alberto Barriga Gamez:** es que eso es lo que estaba diciendo.

**Laura Culma:** Yo envío, yo envío unas opciones,

**Carlos Alberto Barriga Gamez:** tienen ideas

**Laura Culma:** hago una encuesta y el que tenga más votos, ese es el nombre, ¿les parece?

**Carlos Alberto Barriga Gamez:** y ah,

**Laura Culma:** Yeah.

**Alejandro Nuñez:** listo.

**Carlos Alberto Barriga Gamez:** bueno.

**Laura Culma:** Yeah.

**Alejandro Nuñez:** Pues Listo,

**Carlos Alberto Barriga Gamez:** y también eh nos toca hacer pues dos arquitecturas

**Alejandro Nuñez:** listo.

**Carlos Alberto Barriga Gamez:** extras, supongo, o sea, no sé si más, pero pues pensaba que fueran también así eh dos personas hagan una arquitectura diferente y y otras dos otra diferente. Mateo dice que pues también es opción e que sea mezclada, o sea, como híbridas como la que tenemos ahorita, porque eso fue algo de lo que dijo Elio en cuando habló con Mateo, que no era como tal microservicios puro la que habíamos mostrado, porque es como microservicios y eventos. Entonces, no sé, pues si quieren vamos eh de a dos personas haciendo sí nos dimos a la mitad y en lo mismo en los que ya definimos, o sea, Alejandro y Laura y y Mateo y yo para hacer dos arquitecturas diferentes las agregamos, no sé en dónde, en nuestro bot.

### **00:40:01** {#00:40:01}

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** y sería dos arquitecturas diferentes

**Alejandro Nuñez:** sería Yeah.

**Carlos Alberto Barriga Gamez:** y pues a esas dos arquitecturas supongo que hacerles también una estimación. Igual eso no lo tenemos tan claro, pero sí siento que sí de pronto toca hacer la estimación porque eh pues en lo que él habló ayer eh dijo que la idea era que Luisemos entregaba un portafolio de posibles soluciones e que esperan tres soluciones posibles con ventajas, desventajas y cosas. Estoy leyendo aquí pasos de lo que les anoté ayer en el chat de WhatsApp. eh que fueran soluciones o tecnologías eh y que pues tuviesen como la cotización de cuánto valían en dólares. E entonces sí porque teníamos esa duda, pero eh sí sería hacerlo así. ¿Qué otra cosa nos falta por definir? Nos toca actualizar el gira con lo que extra que hagamos, o sea, con las asignaciones de tareas. Entonces, no sé quién se encargar de esa parte Sí.

**daniel Mateo ballesteros molina:** Sí, pero aparte ahí teníamos una duda para Alejandro, no sé si nos puede colaborar, eh, ¿cómo se agregan tareas al gira?

### **00:41:24** {#00:41:24}

**daniel Mateo ballesteros molina:** se agregan al backlock y del backlock se jalan a al cronograma de los sprints o o cuál debería ser la línea de acción. M.

**Laura Culma:** Eh, chicos, Alejandro me dijo que está sin internet, entonces.

**Alejandro Nuñez:** Ya llegué, ya llegué.

**Laura Culma:** Ok.

**Alejandro Nuñez:** Ya se me va por ratos.

**Laura Culma:** Ok. Yeah.

**Alejandro Nuñez:** Perdón, perdón. Perdón, ¿qué estaban diciendo o qué preguntaron? Yeah.

**daniel Mateo ballesteros molina:** ¿Cuál es la línea para agregar tareas al girira?

**Alejandro Nuñez:** ¿Cuál es la línea? ¿Cómo así la línea?

**daniel Mateo ballesteros molina:** Look, no.

**Laura Culma:** ¿Cómo agregas tareas al gira?

**Alejandro Nuñez:** Ah, okay.

**Laura Culma:** Básicamente lo agregas al backlock y luego del backlock lo

**Alejandro Nuñez:** Creo que es en el backlock.

**Laura Culma:** jalas al cronograma.

**Alejandro Nuñez:** Sí,

**Laura Culma:** Ok.

**Alejandro Nuñez:** tú puedes en el cronograma puedes como elegir las tareas que ya están. Por eso, digamos, cuando no había nada en el backlock, pues no aparecía nada en el en el cronograma.

**Carlos Alberto Barriga Gamez:** Lo que también es que fíjense, les comparto todavía aparecen sprints activos y no aparece.

### **00:42:42** {#00:42:42}

**Carlos Alberto Barriga Gamez:** Es que creo que ya en el sprint activo aparece como lo que debíamos hacer después. repositorio si hay calidad y automático. Sií, es que aquí en el

**daniel Mateo ballesteros molina:** Si quieren le damos a completar sprint porque estamos atrasados y vemos los de esta semana. M.

**Carlos Alberto Barriga Gamez:** porque sí, o sea, digamos que en el spin activo no aparece lo que ya hicimos, o sea, digamos lo de la división de que Laura y hacían el los requerimientos y y con Mateo hacíamos lo de la arquitectura y eso del acta de Constitución, ¿no? Parece como tal en esa parte de los sprints, okay si aparece en lo del Ah, ya sé. Sí, en el backlock creo que no. Tú añadiste fue el cronograma. Sí, sí. Es que creo que que no lo añadiste, fue en el en el backlock para que se aparezca en

**Laura Culma:** Sí, sí, yo lo añadí al cronograma,

### **00:43:44**

**Carlos Alberto Barriga Gamez:** el

**Laura Culma:** pero no al backlock. Entonces, yo corrijo eso y ahorita si algo lo añado al backlock.

**Carlos Alberto Barriga Gamez:** Listo.

**Laura Culma:** Y una pregunta ahí, ¿Yo cubro la semana también de Carlos o ya mi trabajo terminó con la de Mateo? Es que igual siento que no hice nada. Entonces, no sé,

**Carlos Alberto Barriga Gamez:** ¿Te refieres al de Screwmaster?

**Laura Culma:** también sí

**Carlos Alberto Barriga Gamez:** Pues no sé cómo hemos quedado para creo que era al revés, no sé quién era el siguiente SCM Master y desde cuando toma el rol.

**Alejandro Nuñez:** Uy,

**Laura Culma:** es que no hice nada,

**Alejandro Nuñez:** creo que era lo mismo al revés.

**Laura Culma:** solo añadí dos dos tareas y ya. M.

**Carlos Alberto Barriga Gamez:** M.

**daniel Mateo ballesteros molina:** Entiendo que esta semana el producter sería Carlos y el screw master sería Alejandro,

**Alejandro Nuñez:** Ah, listo.

**daniel Mateo ballesteros molina:** pero pues no no sé si entonces Laura hace un compendio de todo lo que nos faltó el primer

**Alejandro Nuñez:** Ah.

**daniel Mateo ballesteros molina:** sprint y definimos como todos estos entregablesitos que hicimos como la creación de los

### **00:44:44**

**Alejandro Nuñez:** He.

**daniel Mateo ballesteros molina:** requerimientos en todas las historias de usuario, planteamiento de arquitectura, ah no, el planteamiento de arquitecturas quea para el primer sprint. Ah, y pero en general todas las tareas que hicimos agregarlas a al primer sprint y definir pues que ya están terminadas, aunque esta semana sí ojalá pasemos como como bien, aunque a pesar de eso el cronograma de esta semana ya está orientado a desarrollo, ¿no? O sea, son cosas como preparar docker compost, preparar no sé qué y eso es como ya un poco más técnico. Permítanme, voy a e porque acaba de finalizar el sprint del cronograma para ver. Ah, no, ya está. No, no, permítanme de fino el primer sprint.

**Carlos Alberto Barriga Gamez:** Pero el sprint dos no era como ya no era también como de planeación.

**daniel Mateo ballesteros molina:** Sí. M.

**Carlos Alberto Barriga Gamez:** Porque este spring no habla más de cosas ya técnicas, ¿no? Pues como de código, si es que en este sprint no aparecen vainas más de plataforma y despliegue, portafolio, fondos, órdenes de compra.

### **00:46:35**

**Carlos Alberto Barriga Gamez:** Ah, bueno, esto fue lo que en teoría se hizo, pero backlock de contraseña. Sí, sí. No, tampoco. Sí, es que no encuentro las tareas pues eh al menos de planeación que aparecían en el backlock al inicio. y han subido todo el digamos todas las tareas así las épicas al gira y digamos en esas no aparecían al

**daniel Mateo ballesteros molina:** Yo fui yo monté el cronograma,

**Carlos Alberto Barriga Gamez:** inicio,

**daniel Mateo ballesteros molina:** se lo clavé a Claudia y Claude lo subió. No lo leí muy bien. La verdad es que fue mi culpa otra vez.

**Carlos Alberto Barriga Gamez:** porque veo que no aparecen como cosas de, o sea, pues lo único que aparece así de planeación es lo de lo que subió Laura. Pero creo que habían más cosas, pues, o sea,

**daniel Mateo ballesteros molina:** Permíteme.

**Carlos Alberto Barriga Gamez:** en en el acta de Constitución,

**daniel Mateo ballesteros molina:** Ya tienes toda la razón. Como puedo moverla.

### **00:47:52**

**daniel Mateo ballesteros molina:** Yeah.

**Carlos Alberto Barriga Gamez:** ¿dónde fue que se definió? Yo creo que había un cronograma más completo que estaba como un COVID.

**daniel Mateo ballesteros molina:** Ese es.

**Carlos Alberto Barriga Gamez:** Bueno, ya conce es este catálogo de arquitectura, especificación requerimientos manual bueno esto no va no manual versión cer no iría y vaglo retrasado priorizado con el cliente vean por ejemplo la segunda la segunda sprint iría también con cosa de planeación alcance priorizado con el cliente acá firmada para Globen Gira. Bueno, el SAT, bueno, el SAT supongo que se les ahí se incluiría. Es como lo que tenemos de los requerimientos y casos de uso. La BPS lo que quiere hacer ahorita Mateo, pues no sé, creo que al menos en esa división lo que ya mandé de tareas, creo que ahí está lo que deíamos ir haciendo. Me recuerda si falta algo más, porque a ver, aquí el mensaje, voy a leer las correcciones de la primera reunión, que se debe usar cámara, se debe presentar como empresa, hablar con el vocabulario del accidente.

### **00:49:22** {#00:49:22}

**Carlos Alberto Barriga Gamez:** En ese sentido, deberíamos hacer una presentación como con lo próximo que se le vaya a mostrar. Próximo les muestre lo primero que se entrega el acta de constitución, el precio vamos a hacer básicamente los deben en las estimaciones estar los precios eh se le mostrar el portafolio. Es eso. de hablar de solucion tecnologías, eh cotización lo más cercano a la vida real, que la mayor parte de herramientas sean libre. Bien, pues para el próximo para la próxima reunión con el cliente va a notar también eso, pues debe ser como una presentación digamos es las arquitecturas o lo que sea. ¿En qué hemos quedado? Mateo, parece lo que se le iba a entregar eh en la segunda reunión con el cliente ¿Qué?

**daniel Mateo ballesteros molina:** Segunda reunión con el cliente es para que nos firme el acta de constitución y y los criterios de aceptación Ye. sobre todo para hacer las preguntas correspondientes al primer sprint.

### **00:51:01**

**Carlos Alberto Barriga Gamez:** Criterio,

**daniel Mateo ballesteros molina:** En eso se tiene que ir como un porcentaje importante de tiempo.

**Carlos Alberto Barriga Gamez:** criterios de aceptación. Eh, pero esos criterios de aceptación, ¿en dónde va o qué?

**daniel Mateo ballesteros molina:** Eso que eso tocaría entregarlo, pero no está dentro de ningún documento, ¿cierto?

**Carlos Alberto Barriga Gamez:** Sí. O sea,

**daniel Mateo ballesteros molina:** Eso es básicamente un documento que diga como usted considera que que estamos bien, o sea, que lo que le entregamos es lo que le sirve, eh, si cumple con estas cosas y usualmente esos son las historias de usuario y requerimientos.

**Carlos Alberto Barriga Gamez:** sí, sería en definitiva también como el acta de constitución que es como si él está de acuerdo con ese ese alcance que le estamos dando pues es esa acta de constitución breves

**daniel Mateo ballesteros molina:** Ya. Listo. Entonces,

**Carlos Alberto Barriga Gamez:** Es

**daniel Mateo ballesteros molina:** solo el acta de Constitución y digamos ponerle particular esfuerzo al primer sprint que se viene, que es todo este tema de autenticación y autenticación con alpaca y toda la creación de la arquitectura, servidores, planteamiento y demás.

### **00:52:00**

**daniel Mateo ballesteros molina:** Hm. Y y ¿qué es lo que hay que preguntarle como en reglas de negocio frente a los a las puntualidades que pueda tener el primer sprint? Porque la fecha de entrega, la primera entrega va a ser el jueves en 8 en mis cuentas.

**Carlos Alberto Barriga Gamez:** del siguiente jueves en 8 o del que ya pasó.

**daniel Mateo ballesteros molina:** Claro, debería el jueves en 8 y si no el martes, pero sí, por ahí va.

**Carlos Alberto Barriga Gamez:** No estoy no tengo muy claro. A ver, en qué vamos en el sprint que porque o sea, digamos el lo de la semana pasada también era sprint. Sí,

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** no lo del

**daniel Mateo ballesteros molina:** estaba proyectado dentro de los sprints. Este sería el segundo sprint,

**Carlos Alberto Barriga Gamez:** hermano. Ese sería el segundo.

**daniel Mateo ballesteros molina:** que en el documento aparece como la semana pasada como sprint certa semana como el sprint un.

**Carlos Alberto Barriga Gamez:** Bueno, entonces en ese sentido, si tengamos claro entonces que vamos en el sprint uno, supongo, teniendo cuenta que el cero fue el la semana anterior en donde apenas leímos como el enunciado.

### **00:53:09**

**Carlos Alberto Barriga Gamez:** Si si están todos, sí, como para que nos quede claro, ¿sí les parece? Porque creo que nos estamos confundiendo un poco con eso. Eh, arquitectura con estimación, firma del acta de Constitución. Eh, ¿qué fue lo otro que me dijo? Bueno, tenemos las arquitecturas, la firma del acta, o sea, lo que se le presentar en la segunda en el segundo sprint que estoy, bueno, la segunda reunión con él que estoy anotando en el grupo de WhatsApp sería la arquitectura, la firma del acta Ok.

**daniel Mateo ballesteros molina:** la los costos y las preguntas de eso iría en un correo,

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** ¿no? Y la reunión debería estar orientada a que la firme y a hacer las preguntas del primer sprint. en distribución de trabajo. Entonces, estaríamos, ¿no?

**Carlos Alberto Barriga Gamez:** Sí, pues no sé si en debido caso debamos eh elegir ahorita ya las arquitecturas, o sea, las otras dos, ya comentarlas o o las pensamos y y cada uno puede

### **00:54:33**

**daniel Mateo ballesteros molina:** Es que para mí,

**Laura Culma:** Al fin vamos a hacer ya parejas,

**Carlos Alberto Barriga Gamez:** separarlas.

**Laura Culma:** ¿no?

**Carlos Alberto Barriga Gamez:** Sí, sí, sí.

**daniel Mateo ballesteros molina:** sí,

**Carlos Alberto Barriga Gamez:** Pues podría ser una

**daniel Mateo ballesteros molina:** yo estoy de acuerdo porque pensarte una arquitectura es como en serio difícil, entonces no es como tan de gratis.

**Carlos Alberto Barriga Gamez:** listo.

**daniel Mateo ballesteros molina:** Yeah.

**Carlos Alberto Barriga Gamez:** Entonces, quedamos así y pues tocaría comentarla, ¿no? Para que no hagamos la misma combinación de cosas o lo que sea, o sea, entre las dos parejas. Yo igual ya ya anoté eso de que toca hacer las dos arquitecturas con estimación las dos, pero igual démosle prioridad es la estimación del costo de la que ya nos aceptó de que es microservicios con con eventos, mezclar con eventos, eh porque esa es la que en definitiva va en pues nuestra acta de constitución en esta sección de los costos. Ya les muestro esta sección de los costos, la 5.1. Esa es la más importante.

### **00:55:39** {#00:55:39}

**Carlos Alberto Barriga Gamez:** Entonces es la que va así con casos de uso y puntos de función. Supongo que seguimos trabajando sobre este mismo documento. Sí. Para cuándo definimos como las entregas de eso? O sea, porque igual Mateo está diciendo queíamos

**daniel Mateo ballesteros molina:** que entrega el martes o eso tiene fecha de entrega el jueves. Yeah.

**Carlos Alberto Barriga Gamez:** se refiere a

**Laura Culma:** Creo que la estimaciones es para el martes. Lo entendí Elio. de es que lo de no

**Alejandro Nuñez:** Sí, se sube el aula virtual. Sí. Y se suba el aula virtual.

**Carlos Alberto Barriga Gamez:** igual, como dice Mateo, pues la idea en ese caso sería mandarle esas estimaciones. antes de la próxima reunión, que sería el jueves, o sea, van de hacer por correo para hablar de eso en la reunión y hacerle preguntas. Entonces, pues sí, yo creo que el martes estaría bien para porque tampoco hay un link de de entrega, o sea, por lo que estoy viendo aquí, por lo que les estoy mostrando, no hay un link de entrega todavía de eso.

### **00:56:54**

**Carlos Alberto Barriga Gamez:** Creo que quedaríamos así. Entonces, pues más o menos para el martes. tener listadas las estimaciones. Yo creé por acá un documento también en la carpeta entregables en el Drive que ya había mandado antes Mateo. Lo de la estimación de costos sea de estimación de costos por casos de uso y puntos de función. Y les parece ahí ponemos, supongo que las tres estimes, ¿no? O sea, la de la arquitectura nuestra más las de las otras dos arquitecturas. Y pues eso toca ponerlo en el acta de constitución finalmente la la nuestra. Creo que por ese lado está bien. No sé, perdón si falta algo más. Ya para actualizar el gira. Ya definimos los encargados de las arquitecturas, los encargados de cada estimación. sería para el martes, no sé, creo que ya todavía me causa un poco de duda. En definitiva, es eh pues para la próxima reunión si no mostrarle algo más porque bueno, es que tampoco se va ser mucho más porque veces es como haber perdido ya dos semanas en como planeación, siento yo.

### **00:58:19**

**Alejandro Nuñez:** Sí,

**Carlos Alberto Barriga Gamez:** otra vez acta de constitución.

**Alejandro Nuñez:** yo creo que no pues que con lo que tenemos.

**Carlos Alberto Barriga Gamez:** No sé qué decir, parece

**Alejandro Nuñez:** Yo creo que para el mar está muy bien. Es que no hay nada para

**Carlos Alberto Barriga Gamez:** los requerimientos y casos de uso. No, no creío, no. Eso no cambian en nada por lo de la arquitectura, creo yo, como cosas que cambian, ¿no? Sí, creo que de momento nada de las otras cosas que tenemos hechas cambiar cambiarían como por el lacción de la arquitectura. Pues en sentido, sí, si están de acuerdo, pues ya sería hacerlo de la la BPS porque no me viene la memoria. Creo que ya hablamos de todo lo que de las divisiones de cosas. Igual pues sí se acuerdan de algo más, no sé. Entonces sí, pues no sé, Mateo si quiere que configuremos eso o lo quiere hacer usted

**daniel Mateo ballesteros molina:** Alo. Gracias.

### **00:59:33** {#00:59:33}

**Carlos Alberto Barriga Gamez:** o

**daniel Mateo ballesteros molina:** Y permítame, e, o sea, lo que pasa es que hay un peso importante en la carga del despliegue. Me gustaría que todos conociéramos el cómo se hace para que si algo se llega a romper o si entramos en un drama e pues no sea el fin del mundo cre. caigan mis hombros y estoy ocupado, estoy enfermo, cualquier cosa. Entonces, no sé si ven mi pantalla.

**Carlos Alberto Barriga Gamez:** Eh, sí, ya aparece.

**daniel Mateo ballesteros molina:** Entonces, lo que yo les pasé por el grupo son unas credenciales SSH, que es básicamente un protocolo. Ah, ya entré, pero es un protocolo para ingresar a servidores remotos. Hm. Entonces, uno en la terminal, sea PowerShell bash. Si ustedes tienen Git en el PC, pues tienen bash, pero pues lo que quieran está bien porque van a pasar al Linux de cualquier forma. Utilizan el comando que les mandé de SSH, Ubuntu @511611240. Esta IP nos la entregó el proveedor y este usuario pues está un poquito configurado.

### **01:00:47** {#01:00:47}

**daniel Mateo ballesteros molina:** La verdad es que no lo toqué porque quería que hiciéramos esto juntos. Ah, y está expuesto a internet, así que cualquier persona puede entrar en cualquier momento desde su PC, ¿no? Una vez que se accede a ese, te va a pedir una contraseña que es la que envía inmediatamente después y uno entraría al servidor. Entre las cosas que uno tiene que saber del servidor muy rápidamente stop, que es eh información del servidor, lo presenta feita, pero es útil. Hm. y ya es pero es un poco mejor utilizar otro comando que se llama Hop, que lo que hace es que te indica qué procesos están consumiendo la mayor cantidad de recursos y cuál es el comando que lo está haciendo. Ah, la hora es la que empezó a ejecutarse, la cantidad de memoria porcentual, la cantidad de CPU y otras estadísticas preimportantes. Tenemos dos tipos de memoria RAM, la RAM y la Swap, que es básicamente disco duro que funciona como RAM. Hm.

### **01:01:50**

**daniel Mateo ballesteros molina:** Que no tenemos configurado, pero apenas se llene la memoria RAM, pues empieza a ocupar de la swap. Eso es para, por ejemplo, si tengo en mi computador, si tengo Opera abierto, pero no lo he usado en una hora e pues determina que sí eso tiene que estar en RAM, pero hay cosas que tienen mayor prioridad y se van para el disco duro y cuando lo necesite lo pasó el disco duro a la RAM. Este tiene dos núcleos, como dice acá, y aquí te va a indicar el porcentaje de consumo de esos núcleos. Para ver el orden de las tareas con shift M, uno ordena por memoria RAM y creo que es shift N, no, L, no lo sé, pero si le damos aquí en la CPU, pues entonces filtra por CPU, en tiempo filtra por tiempo y en memoria filtra por memoria. es de las pocas interacciones que se pueden hacer con clic en la terminal, pero es particularmente útil. Si alguna vez han utilizado un se acordarán que existen los gestores de paquetes, que son eh repositorios públicos Yeah.

### **01:02:57** {#01:02:57}

**daniel Mateo ballesteros molina:** los que están los programas y uno los descarga. Este servidor tiene Ubuntu 21, creo, entonces descarga cosas desde el repositorio de apt. Eh, no, no sé si ya tendrán conocimiento en Ubuntu y me salgo me salta un poco esto.

**Carlos Alberto Barriga Gamez:** Yo no sé apt que yo utilizaba,

**daniel Mateo ballesteros molina:** Ya,

**Carlos Alberto Barriga Gamez:** pero no creo que

**daniel Mateo ballesteros molina:** ya. Entonces sí me va a quedar acá con un poco. Hay dos tipos de usuario. El usuario con el que estoy, que se llama Ubuntu, que tiene permisos reducidos, y el superusuario. Para entrar al superusuario uno usa sudosu de superusuario. Ah, bueno. Y aquí usualmente te pide la contraseña de Ubuntu. Uno se la coloca y entra este otro modo que es de superusuario. Aquí hay cosas que también están restringidas. Clona repositorios de git, todo este tipo de cosas se pueden hacer, pero es un dolor de cabeza.

### **01:03:56** {#01:03:56}

**daniel Mateo ballesteros molina:** Hm. Ya. Eso. Para salir del modo superusuario uno hace exit y para hacer un único comando con superusuario, pues le dice sudo y el comando. Entonces este eco que es para imprimir por terminal te sale con superusuario. Ah, y ya. Pues para instalar cosas en el aplicativo, en el servidor, necesitas superusuario. Entonces uno hace su aptala que uno necesita. Usualmente no vienen, por ejemplo, con tri, que es un comando muy útil. Entonces uno le puede decir, por ejemplo, subo aptal tri y él instala el comando tri. Una vez instalado, pues con uno puede ver como la lista de directorias, como por ejemplo aquí. Entonces ahora tenemos hola y dentro de hola tenemos e eh así, ¿no? Y cuando hacemos tri podemos ver que existe en el root hola y dentro de hola existe la carpeta Dios. Hm. Se crean carpetas con MKADIR y se eliminan con RM- RF y así.

### **01:05:12** {#01:05:12}

**daniel Mateo ballesteros molina:** Entonces queda vacía la carpeta. Entonces voy a instalar un servicio que se llama NJNEX. No, que es un gestor de URLs. Y este gestor de URLs va a crear en la carpeta ETC. Ah, bueno, hay una serie de carpetas clásicas que es básicamente Linux. Está boot, dev, etc, home, cada uno sirve para una cosa diferente y en la medida en la que uno se va metiendo más va sabiendo para qué sirve cada carpeta en concreto, etc. Yeah. contiene configuraciones del sistema, como por ejemplo la configuración que uno pueda tener de Postgress, de Postman, de Docker, todas esas configuraciones se guardan en ETC. En home se guardan los usuarios. En boot es una carpeta mejor no tocar que se guarda toda la configuración de Ubuntu. Ah, y ya. Y y hay demás carpetas que sirven para cosas concretas. En concreto TMP, que no la veo.

### **01:06:27** {#01:06:27}

**daniel Mateo ballesteros molina:** Ah, TMP. TMP es la carpeta de temporales que se suele utilizar mucho para cargar locks y eso y para mover archivos desde el computador de uno hacia el hacia el hacia el servidor. Si por ejemplo yo llego y creo aquí un archivo que se llame eh hola.txt, TXT, por ejemplo, y está en el servidor. En este momento debería estar vacío. Hm. Ahora tiene hola dentro. Eh, me lo puedo pasar desde el servidor de la siguiente forma. Entonces uno hace SSP, que es otro comando como SSH, pero entonces SCP desde el PCD1 funciona tanto en Power Shell como en bash. Y le dice aquí, por ejemplo, Ubuntu @ la IP así luego la ubicación que sería hola. TXT y a dónde lo quiere tirar, ¿no? Y entonces te va a pedir la contraseña y así uno puede pasar archivos de su PC a al servidor, tanto del servidor al PC como del PC al servidor.

### **01:08:03**

**daniel Mateo ballesteros molina:** Y está el contenido dentro, ¿no?

**Carlos Alberto Barriga Gamez:** Ahí pasó fue de su PC. No, mentira, no del servidor a su PC, ¿verdad?

**daniel Mateo ballesteros molina:** Correcto. Del servidor a mi PC funciona similar,

**Carlos Alberto Barriga Gamez:** y del PC al servidor.

**daniel Mateo ballesteros molina:** pero lo que uno hace es que aquí ya no hay un punto, sino que está la ruta y creo que tiene un un parámetro de de devolver, creo que es menos D. Locaría ver la documentación del SCP, pero sí, eso ahora tenemos en JNEX, ¿no? Por lo pronto, entonces creemos un repositorio a y hablamos de de todo lo que es importante del CCD y de la creación de del proyecto, ¿no? Entonces, este es mi perfil. donde hay una serie de eh comunidades. No la veo, no lo veo. ¿Dónde estarán las comunidades? Me olvidó.

**Carlos Alberto Barriga Gamez:** No sé si están en proyectos, espér No sé, no sé porque si alguna vez lo usé, pero No.

### **01:10:04** {#01:10:04}

**daniel Mateo ballesteros molina:** Aquí está organizaciones. Entonces, aquí está Final Patrones en la que me imagino que ya todos aceptaron la la invitación y aquí están los repositorios que en este momento debería estar vacío. Uno crea un nuevo repositorio, digamos vacío, por ejemplo, que sea hola mundo. Mo, no tiene git, no tiene licencia, no tiene Redmi, no lo creo. Y aquí entonces tiene las la solicitud HTTP, pero algo que es importante que saquemos es esto que es en settings. Al final aquí hay una cosa que se llama eh developer, developer settings. Esto lo tenemos que hacer todos. Y aquí en personal access token, token clásico, aquí nos van a salir los tokens que tengamos. Ah, aquí uno crea un nuevo token clásico. Si no tienen la autenticación, creo que se las va a pedir. Ah, pero es que no me toca con autenticitor. Ghubsh was. Y ya.

### **01:11:51** {#01:11:51}

**daniel Mateo ballesteros molina:** Y con esto entonces aquí podemos decir eh final patrones y le damos acceso a toda la información que necesite. Aquí hay como muchas cosas interesantes, ah, pero es recomendable solo darle los permisos necesarios. Yo no lo voy a hacer porque soy muy responsable. Déjenme decirles. Esto es todo lo que se puede hacer con GitHub, porque GitHub es más que solo repositorios, es workflows, es tareas, apuntes, como demasiadas cosas. todo el sistema de IA y esto nos va a generar un token. Es importante que lo copien rápido porque eh se pierde. Entonces si no

**Laura Culma:** y guardarlo en notas, porque a mí se me perdió y sí me tocó volver a eliminar y volver a crear otro y un montón de

**daniel Mateo ballesteros molina:** s justo así es bien chistoso,

**Laura Culma:** cosas.

**daniel Mateo ballesteros molina:** bien fastidioso también ese tema no sé dónde estará

**Carlos Alberto Barriga Gamez:** Se le perdió el token. ¿Y qué se hace con ese token?

### **01:13:18** {#01:13:18}

**daniel Mateo ballesteros molina:** Ya le cuento.

**Carlos Alberto Barriga Gamez:** Ah. Ah, no sé si de pronto, bueno, es que son estupideces. Pero de pronto no sé si cambiar el nombre de esa eh comunidad. Es una comunidad de pues a diseño.

**daniel Mateo ballesteros molina:** de la organización.

**Carlos Alberto Barriga Gamez:** Sí, se a diseño porque veo que usa patrones creo que es por lo que antes llamaba patrones la matriana, pero bueno.

**daniel Mateo ballesteros molina:** Sí, pues de evaluemos si se puede cambiar.

**Carlos Alberto Barriga Gamez:** Sí, sí.

**daniel Mateo ballesteros molina:** Entonces,

**Carlos Alberto Barriga Gamez:** Y como a lo que tengamos porque siento que de pronto después nos terminamos confundiendo con cosas. Dicimos patrones, pero pues no sabemos qué materia patrones. De pronto. No.

**daniel Mateo ballesteros molina:** ya de acuerdo. Entonces, con este token que ya se guardó, entonces vamos a hacer gitan y vamos a buscar la el repositorio que acabamos de crear. Debe estar por acá. Lo juro.

### **01:14:21** {#01:14:21}

**daniel Mateo ballesteros molina:** Y no está. Y acá tendremos las credenciales, el el https, lo pegaremos acá y el token nos lo copiamos. Entiendo yo que Windowsa esto automáticamente, pero en el servidor es necesario hacerlo manual. Yeah. Porque cuando uno pulea o pushea, bueno, hace push, eh, te pide este esta clave en concreto y ya. Entonces, aquí se me va a crear la carpeta de la mundo. Mm. Creo que tuve que haber tenido esto preparado antes. y lo utilizaría para acelerar esto Porque

**Carlos Alberto Barriga Gamez:** Lo que no entiendo es que, o sea, bueno, Peri, me acuerdo, o sea, usted creó la ese repositorio, o sea, ya tenía como vinculado el GitHub a al servidor,

**daniel Mateo ballesteros molina:** no, yo aquí estoy todavía en mi PC.

**Carlos Alberto Barriga Gamez:** pero la carpeta esa ola la cree, no me acuerdo. Esa esa, perdón, ese repositorio usted lo creó en en el Pero se lo creó en

**daniel Mateo ballesteros molina:** Sí, lo acabo de crear.

### **01:16:25** {#01:16:25}

**Carlos Alberto Barriga Gamez:** el gitub de de pues interface o de internet.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** Okay, listo. Y lo que no es que usted está haciendo como la clonación eh del repositorio, pero directamente a su a su PC, ¿no?

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** al servidor.

**daniel Mateo ballesteros molina:** Alf. No, al servidor aún. Correcto. Ya le cuento porque eso es importante. Sí, sí. Y ya en lo que este van piensa, entonces vamos a hacer la configuración de servidor. Ahora sí, este es mi PC, ¿no? Donde tengo clonado el repositorio. Aquí podemos entrar, por ejemplo, a ¿Dónde lo tengo? Acá. Acá lo perdí. Entonces, dentro del servidor, aquí voy a crear un una carpeta que se llame repositorios. Por ejemplo, server gits. Y dentro de esta carpeta, dentro del servidor, también voy a clonar el repositorio, ¿no?

### **01:18:48**

**daniel Mateo ballesteros molina:** Esto es ya es dentro del servidor. Ah, bueno. Qué bueno. ¿Qué hacemos? Gitc. Ah, bueno, esto es lo que les decía. Entonces, les va a pedir el usuario y les va a pedir el token por cada push que se haga, ¿no? A menos de que configuremos el a que configuremos el remote, ¿cierto? Y ya y así se clona un repositorio allá en el servidor. Hm. Entonces, en lugar de pasar archivos de mi PC y pasar todo el proyecto desde mi PC al servidor, lo que se hace es que se pulea el proyecto completo en el servidor y allá se construye la imagen. Aquí este después de varias semanas de trabajo, entonces llegamos a este proyecto en el que e en el que eh pues digamos ya tengo todos mis cambios listos para subir y voy a hacer un git push, perdón, gitat Git commit men a \- m init y

### **01:20:39** {#01:20:39}

**Laura Culma:** Porque menos a menos m

**daniel Mateo ballesteros molina:** el menos a agrega todos los archivos que yo tenga en el en el en el este, o sea, hace exactamente lo mismo que el punto y el No teme.

**Laura Culma:** No, pero o sea, es que yo siempre, o sea, sí, el el \- m de con men M. Pero el menos a nunca lo había visto.

**daniel Mateo ballesteros molina:** H el menos y es es para agregar todo lo que uno tiene aquí colgado. Si por ejemplo e ¿dónde está el Redmi?

**Alejandro Nuñez:** O sea,

**daniel Mateo ballesteros molina:** agregar agregar un valor.

**Alejandro Nuñez:** o se ha de cuenta que es más o menos como para hacerlo toda a la vez, o sea, es como para no colocar AD puntos, sino de una vez hacerlo todo.

**daniel Mateo ballesteros molina:** Exacto. Yo podría mandar aquí esto y esto incluiría el Redmi dentro del

**Laura Culma:** Okay,

**daniel Mateo ballesteros molina:** stage a dentro del commit. M,

**Laura Culma:** okay.

**daniel Mateo ballesteros molina:** pero si es para saltarse el adp.

**Laura Culma:** O sea, ahí fue reinecesario lo que hiciste de poner.

### **01:21:39** {#01:21:39}

**Laura Culma:** Okay, ya gracias. Yeah.

**daniel Mateo ballesteros molina:** Sí, pero es un tema de costumbre. Es que usualmente no hago el ad punto en el trabajo. E y entonces este repositorio que está vacío, pues lo vamos a hacer un git pull y me va a pedir usuario y contraseña. Realmente el nombre que uno le ponga da igual. Lo que es realmente importante es que en la contraseña uno coloque el token y aquí quedaría puleado el repositorio. Aquí. Entonces también podemos hacer instalar Docker.

**Alejandro Nuñez:** No.

**daniel Mateo ballesteros molina:** Digital Ocean es un es similar a WS. también te ofrece eh servicios en la nube, máquinas virtuales y este man lo instala diferente. Installation methods apt repositorio. Es así. Aptate, instala los certificados del CURL, instala los Kings, entra a la página de Docker y descarga el repositorio, cambia los permisos, escribe en el archivo de Docker. Instala y ya.

### **01:23:39** {#01:23:39}

**daniel Mateo ballesteros molina:** y ahí se vaya instalando Docker. ¿Por qué no quiso? ¿Por qué no quiso? Ah, ya aquí está. Y luego se instala el click. System CTL es particularmente importante de saber para qué sirve, porque eh todos los servicios en segundo plano se consultan con System CTL, como por ejemplo NJ Next, por ejemplo, que es el que acabamos de instalar. e y nos va a decir que está corriendo y este nos permite hacer una serie de cosas como por ejemplo reload y restart y status. También con System CTL podemos ver los logs de sistemas en segundo plano, aunque no se suele hacer porque tenemos todo doquerizado. Ah, creo que ya podemos hacer esto. Ay, qué horror. Quedó en en el grupo de usuarios de sudo, pero bueno, aquí ya podemos hacer sudo docker compose app. Y esto nos va a levantar el contenedor con el servicio, probablemente en el puerto 8000\. Pues aquí ya uno como desarrollador responsable debería identificar cuál es el puerto que está exponiendo.

### **01:25:39** {#01:25:39}

**daniel Mateo ballesteros molina:** Este van expone el puerto 8000 y el Docker Compost expone el 8000\. También es diferente el puerto interno del Docker al puerto externo, ¿no? No sé si ustedes tendrán conocimiento en Docker.

**Carlos Alberto Barriga Gamez:** La verdad me acuerdo de pocas cosas, parce. Hm.

**daniel Mateo ballesteros molina:** Mm. Ya hay tres archivos importantes en Docker, el Docker File, el Docker Compose y el Docker ignore. Si por ejemplo yo tengo una carpeta que se llama data, aquí voy a guardar cosas como logs, imágenes, cosas temporales que eh en desarrollo local pues voy a llenar, pero que en el servidor no me interesa que estén. Entonces, cuando monte la imagen, aquí agregamos el data, por ejemplo, y con esto esta carpeta no va a quedar dentro de la imagen. El Docker file nos permite montar una imagen. Esto toca estudiarlo despacito, pero muy rápidamente. Siempre uno descarga una imagen de DockerHub, que es la comunidad más grande de imágenes de Docker.

### **01:26:44** {#01:26:44}

**daniel Mateo ballesteros molina:** Por ejemplo, Python 3.12 y de los diferentes 3.12, Entonces, la Slim, que es una versión comprimida de Python. Hay otros. Bulai es de Red, que es útil porque viene con Redhat. Ah, entonces viene con las librerías de Arch y Fedora, que si en el desarrollo de uno encuentra una librería muy áspera, pero solo está para Arch, uno doqueriza con Bulay y ya. Aunque también existe 3.2 el solito, pero el Slim es como el más famoso de todos.

**Laura Culma:** Pero igual esa Slim es como para lo más básico, ¿no? Para, o sea, bueno, yo tengo entendido que esa slim es como la más comprimida con las funciones más básicas. 20 segundos.

**daniel Mateo ballesteros molina:** Sí. Entonces sí es muy raro que uno lo cambie. Usualmente ya los de OPS con mucha experiencia e saben identificar la diferencia entre ellos y sobre todo también los desarrolladores ya con bastante más recorrido eh saben aprovechar las diferentes versiones de Python dockerizadas. H, este Python es importante porque está en eh en Ubuntu, en Linux, lo que significa que todas estas librerías, como por ejemplo Geolocalización, todo este tipo de cosas que solo para Windows, pues no van a correr acá y eso siempre ha sido un dolor de cabeza.

### **01:28:13** {#01:28:13}

**daniel Mateo ballesteros molina:** Ah, por ejemplo, toda la generación de PDFs, las librerías de Linux son diferentes a las de Windows. Entonces, eh, pues es bien fastidioso, bien fastidioso. Entonces, lo que uno hace es que monta una imagen en Windows, instala lo que tiene que instalar y el código lo corre en una imagen de Ubuntu y es bien fastidiosito, pero se puede. Estos dos comandos son porque Python e es es un lenguaje muy poco eficiente, pero esto es un tema más de de BOs. Eh, Python a nivel de compilación es muy malo. Entonces, la comunidad construyó estas variables de entorno para que todo aquello que no fuera eh, o sea, que fuera prescindible lo ignorara. Esto comprime el código y lo compila. Realmente no lo hace, pero es divertido. Mm. Y luego se crea el Word app. Dentro del contenedor va a existir la carpeta app y dentro va a estar todo nuestro proyecto. Instala los requerimientos, copia lo que nosotros tenemos en app, o sea, en la carpeta app y lo copia de ah, perdón, a la carpeta app del word le copia lo que está en la carpeta del docker file dentro de app.

### **01:29:29** {#01:29:29}

**daniel Mateo ballesteros molina:** Eso. Luego crea un usuario que se llama Uuser y construye un Hellcheck, que es una cosa que te dice cada cierto tiempo que si está arriba o no el el servidor. Para eso usualmente se hace un point que se llama Health, que no responde nada, solo bota un 200\. Okay. Mm. Y si lo respondes porque el servidor sigue en pie. Y si no lo respondes, porque se totó y está caído. Y entonces esto es lo que te permite es montar imágenes. Luego está el Docker Compose que tiene muchas más cosas. Este es el de Health y te bota solo un 200\. Okay. Con un todo bien. Ah, luego está el Docker Compost que tiene, me volví a sacar de SSH. Luego está el Docker Compost, que lo que te permite es levantar varios contenedores a la vez, pero adicionalmente te permite crear tres cosas importantes. los volúmenes e ya los volúmenes que es por ejemplo si dentro de app yo tengo la carpeta data, entonces yo le voy a decir que app, que la carpeta app va a estar en la carpeta del de mi PC, por ejemplo, en TMP logs.

### **01:30:59**

**daniel Mateo ballesteros molina:** Uy, está terriblemente lento mi PC. Dios mío. No, ya me quedé sin PC. Hasta aquí llegamos.

**Carlos Alberto Barriga Gamez:** Pero que por el server parece o qué?

**daniel Mateo ballesteros molina:** No, fue que se me va a descargar y está dejando de enviar los recursos a lo importante.

**Carlos Alberto Barriga Gamez:** Y no tiene cargador a la mano. No.

**daniel Mateo ballesteros molina:** Sí, ya lo ya lo puse a cargar, pero va a tener que cargar un mínimo. Maldita.

**Carlos Alberto Barriga Gamez:** Pues no sé si de pronto le ayudan algo sería que dejara de compartir si si ya siente que se le va a pagar si no reduce recursos o algo, no sé.

**daniel Mateo ballesteros molina:** Sí, pero ya dejé de compartir, ¿no?

**Carlos Alberto Barriga Gamez:** Eh,

**daniel Mateo ballesteros molina:** Todavía estoy compartiendo.

**Carlos Alberto Barriga Gamez:** no, pues, o sea, está compartiendo, pero no sé si si se le Ah,

**daniel Mateo ballesteros molina:** Algo se movió.

**Carlos Alberto Barriga Gamez:** ya no, ya dejo de compartir.

### **01:32:17** {#01:32:17}

**daniel Mateo ballesteros molina:** Ah, me sacó. Bueno, según mi PC, yo estoy aquí compartiendo una delicia. Y ya. Bueno, el punto es de que el Docker Compose te permite manejar dos cosas importantes. Lo, o sea, esto es muy discursivo y voy a aprovechar el tiempo que me da lo que vuelvo a conectarme. Entonces, el Docker file crea una imagen. Esa imagen es mi código comprimido listo para montarse en un servidor. Pero eso no tiene en cuenta ni espacio en memoria, ni RAM, ni gráfica. ni absolutamente nada, ni tarjeta de red, nada, nada, nada, nada, nada, porque esos son como condiciones muy de la instancia del docker, la instancia del código. Entonces, el Docker file lo que me monta es una imagen y el Docker compost me monta

**Carlos Alberto Barriga Gamez:** Se le apagó el micrófono.

**daniel Mateo ballesteros molina:** Aló.

**Carlos Alberto Barriga Gamez:** Ya, ahora sí ya está hablando del del doer.

**daniel Mateo ballesteros molina:** Sí. Entonces, el Docker file me monta la instancia concreta, ¿no?

### **01:34:06**

**daniel Mateo ballesteros molina:** Docker file me monta la imagen y la y la y la y la y el Docker Compose me monta la instancia concreta en el servidor. Entonces, en el Docker Compose uno configura cosas como, por ejemplo, la Ah, bueno, vamos acá. Entonces la esto como volúmenes entonces, por ejemplo, la carpeta app del servidor va a ir a TMP logs app y esto es dentro de mi PC y esto es dentro del contenedor y así yo puedo tener persistencia cuando uno crea una imagen de de Postgress, por ejemplo, eh lo que uno hace es que monta posgress en una carpeta, pero todo el procesamiento se hace dentro de un contenedor. Lo otro que te permite es crear una network, que es como tener mi propia IP, ¿no? Eh, que me permite tener mi propia IP de este servidor. Eso es dentro de la red, dentro de mi computador, ¿no? Dentro del servidor. Y eso me permite tener muchas IPs eh dentro del servidor sin tener que exponerlas a internet.

### **01:35:46** {#01:35:46}

**daniel Mateo ballesteros molina:** Esta network no tiene acceso ni siquiera desde mi PC, solo desde la red interna del Docker. Entonces, a veces lo que uno hace es que monta los proyectos dentro de una red interna del Docker y después la el NJ Next lo proyecto. Entonces, nosotros, ¿qué sabemos? ¿Ya estamos acá? Sí, ya estamos acá. que dentro de la carpeta server git e se me olvó como llamo. Hola mundo, tenemos un proyecto y que aparte tenemos ese proyecto corriendo en el local host desde acá enviamos un local host 8000 debería decirme hola mundo. ¿Sí o no? Ahora, ¿se acuerdan que nosotros instalamos NJNex? NJNEX es un eh redirigidor como un redirector. Ponle aquí vámonos con Sudo. Entremos a ETC NJNEX. Y aquí vamos a tener varias carpetas, entre ellas el sites enable y el sites available. Entonces dentro del sites, e, bueno, por lo pronto el enable.

### **01:37:01** {#01:37:01}

**daniel Mateo ballesteros molina:** No, no, no, no, no. El sites enable. Aquí me dice los archivos que van a estar permitidos de de transmitirse en el en el NJ Next. Y en el SES available van a estar los archivos concretos de configuración del NJ Next. Si por ejemplo nosotros entramos, ah, bueno, ¿qué qué más es importante de desarrollo web? El puerto 80 y el puerto 443\. El puerto 80 e es eh todas las solicitudes http. Si por ejemplo yo expongo en el puerto 80 el servicio que tengo, yo no necesito ponerle puerto. Yo coloco local host y entro directo sin puerto. Y en el 443 es lo mismo, pero con certificado SSL. Mm. El certificado SSL es un archivo que uno mismo crea para e para y y el 443 es el SSL para encriptar la comunicación que hay entre el navegador y mi servidor. Mm, pero pues no le metan mucha cabeza a esto.

### **01:38:19**

**daniel Mateo ballesteros molina:** Yo lo dejo configurado, pero sí, eso. Mm. Entonces, aquí al puerto 80 se va default server. Entonces, me imagino yo que si llegamos nosotros, esto no lo he probado, está sin probar y busco esto en internet, me debería decir enj no he encontrado. No, no, no, no. Sin decir ya. Bienvenido a Ennex. es la conexión al servidor que nosotros tenemos. Como tenemos un dominio, el dominio se coloca acá y todo se agrega acá y como que todo es muy increíble, ¿no? Ah, y ya. Ahora, como nosotros ya tenemos un proyecto corriendo en el 8,000, ¿no? Nosotros no podemos acceder a ese servidor, a ese servicio porque está corriendo en local host, no en el no en la IP. Yeah.

**daniel Mateo ballesteros molina:** Hola,

**Carlos Alberto Barriga Gamez:** Eh,

**daniel Mateo ballesteros molina:** ya no estoy compartiendo.

**Carlos Alberto Barriga Gamez:** ya.

**daniel Mateo ballesteros molina:** Entonces si nosotros pues entonces por internet.

### **01:39:56**

**daniel Mateo ballesteros molina:** Hola. Ya no estoy compartiendo.

**daniel Mateo ballesteros molina:** Ups.

**daniel Mateo ballesteros molina:** Ups.

**daniel Mateo ballesteros molina:** Oj.

**Carlos Alberto Barriga Gamez:** tiene los dos micros abiertos, parce,

**daniel Mateo ballesteros molina:** Bien.

**Carlos Alberto Barriga Gamez:** y está como repetando su

**daniel Mateo ballesteros molina:** Aló.

**Carlos Alberto Barriga Gamez:** eh Bien.

**daniel Mateo ballesteros molina:** Ya. Entonces, pues sí me dejo y me dejó porque esto no está solo en local host, sino que esto está en expuesto hacia todos los puertos. ¿Cómo hacemos esto? Hm. Hagamos esto y hagamos esto y hagamos esto otro y hacemos esto y hacemos a levantar.

**Carlos Alberto Barriga Gamez:** Creo que sí le sale. Ce?

**daniel Mateo ballesteros molina:** Entonces eso y eso es lo que nos permite en el fondo es e

**Carlos Alberto Barriga Gamez:** parce, no sé, dejo de compartir de hace un tiempo.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** Hm.

**daniel Mateo ballesteros molina:** Se me volvió a cambiar de dispositivo.

### **01:43:09**

**daniel Mateo ballesteros molina:** No puede ser. Ya. Y eso lo que nos permite es ocultar e servicios a internet para que puedan correr allá arriba, pero nosotros no tengamos acceso a ellos. Y en general toda la comunicación de internet se hace así. Entonces, yo envío una solicitud HTTP a este servicio que va a estar oculto por el DNS, que es el el acciones punonline. Va a llegar al servidor, el servidor me va a devolver un Jason y yo voy a interpretar ese Jason de una forma o de otra. Ese y o bueno, o un XML o un YML o digamos hay varios formatos aquí. Y este más se está demorando porque está enviando una solicitud a un puerto que no está expuesto a internet. Si por primero yo hago control F5 o accedo desde otra pestaña, ah, pues me va a botar una página en blanco y un 404 diciéndome, "Oiga, esa cosa que usted me está diciendo pues no existe porque está en la network interna de del PC, solo corre en local host." Ahora sí,

### **01:44:39** {#01:44:39}

**daniel Mateo ballesteros molina:** aquí entramos a ETC, al NJ next, al Sit available y aquí tenemos la configuración por default. Aquí toca crear un nuevo archivo para eso, ¿no? En el que el 404 pues bota el la interfaz clásica del enginex. M. Ya. Ya. Eso. Entonces aquí podemos hacer, por ejemplo, otro más. Aquí hacemos location eh barra eh por ejemplo API y esto apunta hacia no me acuerdo y esto apunta hacia el proxyipas. Entonces, esto apunta al proxypas. Como nosotros lo tenemos corriendo en el 8,000, pues entonces le ponemos aquí 8000\. Si lo dejamos así, va a estar preguntando a barraapi barra eh y eso pues no es lo que queremos. Lo que queremos es que se trunque este barra api barra, ¿no? Y para eso uno coloca la barra al inicio. Ya que uno se sale, escribe el archivo, esto es BIM, ¿no?

### **01:46:16** {#01:46:16}

**daniel Mateo ballesteros molina:** Neob creo. Mm. Y ya. Y entonces aquí uno le diría si al Engine Next si usted está con una sintaxis que es compilable y él dice, "Sí, yo soy compilable así." Entonces aquí ahora hacemos system CTL reload engx y esto recarga el NGX con la configuración nueva. Ya este man rindió, ¿no? Si aquí entramos a este, este man debería decirme bienvenido al NJ Next. Y si entramos aquí a barraapi barra debería decirme hola mundo. Y así solo exponemos las características que queremos, que querramos que estén expuestas. Ah, y así se configura un aplicativo de de uso normal, ¿no? Si por ejemplo yo aquí ya llego a help, pues debería eh acceder alpoint de health y ya. Esa es como la configuración más básica de un servidor. Ahora viene como la parte un poco más chévere que es el despliegue

**Laura Culma:** Yeah.

**daniel Mateo ballesteros molina:** continuo y el y la integración continua.

### **01:47:28** {#01:47:28}

**daniel Mateo ballesteros molina:** No sé si hasta aquí voy muy rápido. ¿Están perdidos? ¿Habrán preguntas?

**Laura Culma:** No, está bien. Yo sabía un par de cosas de ahí, entonces estaba por ahora bien. Falta mucho pregunta.

**daniel Mateo ballesteros molina:** Ojalá no, no creo.

**Laura Culma:** Vale.

**daniel Mateo ballesteros molina:** Entonces se crea la carpeta punto GitHub. Este punto GitHub es el que contiene los runners. M. Y dentro de punto GitHub uno crea los e se me olvidó cómo se llama de Clayment

**Alejandro Nuñez:** Espegues.

**daniel Mateo ballesteros molina:** work. Y ya aquí están los workflows. Ahora lo otro que necesitamos es conectar el servidor con GitHub, que eso se hace en configuraciones, buscamos runers. No lo veo. Action runers. Creamos un now self hosted runer y para Linux en configuración de 64\. Y listo. Y entonces nos copiamos todo este bloque de código de acá, se lo pegamos al servidor y no quiso y no quiso porque usted está ench.

### **01:49:24**

**daniel Mateo ballesteros molina:** Mm. Sí. O ¿por qué no quiso, mano? Dice MK Direction Runners. Listo. Ahí fue. Y entre. Luego haga un CL a esta página. Hágale, pues. Luego va a guardarse el secret key con el action runner. Listo. Y luego lo va a instalar. Luego de que lo instale, lo va a configurar. Bienvenido. Nombre del runner, enter para default. Nombre del runner, enter para default. Self hosted. Sí, sí, sí. Word del folder/w. Listo, estamos y hacemos room. Esto hay que configurarlo en segundo plano, em pero pues dejémoslo ahí un ratico. Mientras este comando se esté corriendo, e, pues tenemos los GitHub actions. Entonces, aquí vamos a crear un archivo que se va a llamar, por ejemplo, CD.ML.

### **01:50:53**

**daniel Mateo ballesteros molina:** Le vamos a decir aquí al amigazo. que crea el cd.ml. Ah. Entonces, ¿esto cómo funciona? Aquí lo que nosotros hacemos es que le ponemos un nombre que se va a llamar CD. Ya les cuento esto dónde pasa. Cuando se hace un push a la branch main. Aquí, ¿qué otras opciones tenemos además de push? Tenemos, por ejemplo, eh pull request, ¿cierto? tenemos eh merch, merch request y ya otras características, ¿no? Y esto lo que te permitirá es decirle como cuándo se tiene que ejecutar el archivo, ¿no? Bueno, veámoslo nuevo. Tucu tucu tucu. El nombre del proyecto va a ser el mundo aquí. Entonces, cuando uno crea el Docker Compost, aquí tiene que haber un archivo pun que tiene que estar en el servidor. Eh, se configuran aparte, ¿no? Se usa un gestor de secretos para inyectarlo, pero a manito.

### **01:53:24** {#01:53:24}

**daniel Mateo ballesteros molina:** Entonces, uno entra al servidor y configura el punto M. Pero eso del punto M es una cuestión bien chistosa. Ah, y aquí entonces llega y monta el trabajo deploy que despliega en la BPS. se corre en self hosted Linux X64 porque este es el nombre del runer que le pusimos. Pues en realidad es el que viene por default, ¿no? Pero bueno. Y va a utilizar el protocolo este. Aquí llegamos y le decimos, oiga, levante un Docker compost de Docker compost app, hágalo dech. para que corra sin que yo esté pendiente, reconstruya la imagen desde cero y borre los archivos huérfanos. Verifique si health está sirviendo y si todo está bien, eh, limpia imágenes del pasado con prun y ya apaga y vámonos. Va para arriba. Esa es la todo el workflow está dentro de GitHub workflows y eso es todo lo que hace falta para que cuando agreguemos esta situación eh para que cuando agreguemos esta situación desde el repositorio en La pestaña de actions.

### **01:54:48** {#01:54:48}

**daniel Mateo ballesteros molina:** Espace haga push. Requo más. Sí, está bien. Si dice push.

**Laura Culma:** Chicos, una chicos, una pregunta y salir del tema para lo de las parejas de las arquitecturas. ¿Cómo nos vamos a hacer? ¿Nos vamos a rotar o o cómo nos vamos a hacer? Ev.

**Carlos Alberto Barriga Gamez:** Pues habíamos quedado que eran éramos Mateo y yo y y Alejandro y tú,

**Laura Culma:** Ah,

**Carlos Alberto Barriga Gamez:** ¿no?

**Laura Culma:** okay.

**Carlos Alberto Barriga Gamez:** de las que si no igual que lo de casos de uso y funcion

**Laura Culma:** pues.

**daniel Mateo ballesteros molina:** No puede ser. Perdí la clave del celular. Entonces, o te juro que sí existe. E n latina. Ya. Ya. Ya hubo y ahora no me dio permiso. Ah. Ya listo. Y el workflow. lo relanzamos y claramente como aquí no estoy ejecutando room.sh SH.

### **01:59:56** {#01:59:56}

**daniel Mateo ballesteros molina:** correr y ahí empezó a correr y intenta levantar la construye y la levanta, construye el health y listo. Ahora, cada vez que se haga un push en main, pues se va a ejecutar el room.shsh. eh se va a ejecutar el en el servidor el código actualizado a la última última última versión. Y ya es todo el sentido del continuous deployment. El continuous integration es básicamente lo mismo, otro archivo, pero se va a llamar ci.jml y va a ser un poco lo mismo. Va a ser Python C. Ejecuta, se ejecuta en el push o en el pull request de las branches main ovelop. Por ejemplo, aquí ejecuta el checkout, que esto es para cargar toda la configuración del del ¿qué? De los runers. Luego configura Python, instala PIP, instala las versiones y ejecuta Pyth Test. Hay muchas herramientas de lintalúan si tu código es de calidad o no. Por ejemplo, R, FL Cake, Pint, Black, Mypie.

### **02:01:39**

**daniel Mateo ballesteros molina:** Todos estos son herramientas que uno le dice como ejecuta el comando de R. Por ejemplo, acá uno puede instalar. Y entonces aquí uno hará R menos menos check. No. Ah, perdón. Rock check. Y este lo que me va a decir es como, oiga, usted está haciendo estas cosas mal. Usted está, por ejemplo, importando, eh, está sacando la fecha actual de esta forma y realmente usted es normal que se saque de esta forma. ¿Por qué? Pues tiene su justificación. Pero eso Ah, y aquí te cuenta todos los errores de LinkedIn que uno puede llegar a tener. Hace más o menos lo mismo. Uno crea un archivo que será ci.jml y entonces acá ejecutará RO, ejecutará las pruebas unitarias, ejecutará todo y en el runner, pues el runner va a fallar si no todas las pruebas están funcionando. Y ya aquí hagamos un instalsh.

**Laura Culma:** Gracias.

### **02:03:27** {#02:03:27}

**daniel Mateo ballesteros molina:** Mm. Ya, eso es todo. Despliegue continuo y y y continuación y integración continua. Nosotros que somos pobres pues no tenemos GitHub premium, pero eh en general lo que se hace en realidad es que uno va aquí a las configuraciones y le dice que en las branches, por ejemplo, main que va a estar en el servidor, pues nadie puede hacer push en main, sino que todo el mundo tiene que enviar un pull request y el pull request solo lo puede aceptar el líder técnico. y el líder técnico lo aceptará si por ejemplo el runer eh sirvió. Y esa es la forma en la que se se corre esto. Entonces, para cada repositorio es más o menos lo mismo, pero por lo menos este repositorio ya quedó configurado. Cualquier modificación que uno le vaya a hacer algún archivo va a relanzar el despliegue automático. Por ejemplo, así. Y en las actions pues van va a lanzarse el el runner.

### **02:05:01** {#02:05:01}

**daniel Mateo ballesteros molina:** El runner va a esperar a que esto lo esté esperando, pero no sé por qué no lo puede configurar para que siempre se quede prendido. Eso yo lo configuro y lo dejo configurado. Ya, ya está. Entonces, pues no va a hacer falta que uno tenga el room.sh SH corriendo, sino este si activa el runer y listo. Y entonces todo cambio en este servidor pues va a quedar desplegado a esta URL. en general es eso.

**Laura Culma:** Gracias, Mateo, por eso. No.

**Carlos Alberto Barriga Gamez:** Sí, parece re H

**daniel Mateo ballesteros molina:** Sí, es el tipo de cosas que uno no le cuentan, sobre todo con el que está dando construcción de software ahorita. Eh, pero esa es la configuración de servidores. Entonces, si toca hacer cinco servidores, pues toca hacer lo mismo cinco veces. Y las convenciones de servicio, eh, sí, son cinco repositorios, perdón. Entonces, lo que uno hace es que en general la pide pagos.

### **02:06:24**

**daniel Mateo ballesteros molina:** Entonces va a ser barrapagos barra y eso va a consultar al puerto 8000 y

**Carlos Alberto Barriga Gamez:** M.

**daniel Mateo ballesteros molina:** la de autenticación va a ser barra out barra y va a consulttar al 8001 y eso se configura en el Docker file o en el Docker Compose según el que está expuesto. Hay servicios que se exponen a internet y servicios que no, servicios que se conectan entre ellos. Hay más cositas que son interesantes. En Docker uno le puede dar un nombre a las aplicaciones. Por ejemplo, esta sería hola mundo. Y yo ya no tengo que hacer un un una solicitud al local hosto que le hago a Hola Mundo 2.8000 y es Docker el que se encarga del puerto, de la IP, de todo y eso me permite una comunicación interna dentro de la network. Y ya es creo que no se me olvida nada. Eso es básicamente el 60% que hace un un debox. Lo otro es WA W y monitore

### **02:07:30** {#02:07:30}

**Carlos Alberto Barriga Gamez:** Digamos, ese continuo sería como eh crear uno por cada servicio, por cada microservicio o como bueno, ese archivo yml L

**daniel Mateo ballesteros molina:** Sí. Es decir, tendríamos e a 14 repositorios, 14 archivos que sean cd. YML y cada uno despliega automáticamente en el servidor. Ese archivo lo que hace es que en el servidor pulea el repositorio, compila el Docker y el NJ Next pues sigue apuntando hacia el mismo puerto. Y sí, eso a 14 repositorios 14cd.

**Carlos Alberto Barriga Gamez:** Okay. Pero bueno, pero y entonces ahí, pero sería el mismo CD. ML o o se cambiarían como o le pongo simplemente nombres diferentes.

**daniel Mateo ballesteros molina:** Sí, se le pone nombre, o sea, CD. YML y lo único que cambia es el nombre, no, de hecho no cambia nada, siempre se usa el mismo archivo porque el runer se ejecuta en la carpeta de del repositorio y básicamente desplegar es hacer pull y hacer docker con post app y ya eso es hacer eso es desplegar.

### **02:08:53** {#02:08:53}

**daniel Mateo ballesteros molina:** Entonces sí, eso todos los archivos son iguales, todos hacen el mismo protocolo, aunque usualmente no se hace esto, ¿no? Lo que se hace es que se crea un archivo punto batch o pun sh, que es como una una lista de comandos que se tienen que ejecutar. Mm. Y el continuous deployment todo lo que hace es llamar ese archivo y ese archivo va, pulea y levanta el contenedor. Eso es porque sio, por, o sea, en este momento todos tienen acceso al al c.jml, GML, ¿no? Si le hacen una modificación y eh colocan, por ejemplo, el paso shutdown, em, pues apagan el servidor porque están en todo el permiso de utilizarlo. Hm. Y entonces para evitar ese tipo de problemitas lo que se hace es que se crea el archivo entrypoint.shsh SH y el CD solo ejecuta el entry point, que es el pull y el despliegue.

**Carlos Alberto Barriga Gamez:** Vale,

**daniel Mateo ballesteros molina:** Y ya.

**Carlos Alberto Barriga Gamez:** vale. No sé a ver de servio, ¿qué qué más faltaría?

### **02:10:07** {#02:10:07}

**Carlos Alberto Barriga Gamez:** No parece como era que digamos que se eh conectaba como al servidor desde una carpeta. Bueno, abría el bash y o

**daniel Mateo ballesteros molina:** Ah, o sea, desde mi PC al servidor,

**Carlos Alberto Barriga Gamez:** la Sí que era como desde la consola,

**daniel Mateo ballesteros molina:** desde la terminal usas el comando de SSSH, el que está en el grupo,

**Carlos Alberto Barriga Gamez:** pero ahí la idea sería yo ubicarme como en una carpeta específica, ¿no? Sí. Pues bueno,

**daniel Mateo ballesteros molina:** No.

**Carlos Alberto Barriga Gamez:** sería diferente. La idea sería yo u hacer que, o sea, ah, bueno, no, no, porque igualmente ya ya tenemos como vinculado el el repo al al servidor, pero entonces yo hacer mis eh mi programar en localmente en mi computador y hacer el pool, pero sí desde mi computador, ¿no? Porque igualmente ya en el servidor va a quedar si ya está conectado al al reto.

**daniel Mateo ballesteros molina:** Exacto.

**Carlos Alberto Barriga Gamez:** Okay. Sí,

**daniel Mateo ballesteros molina:** Entonces,

### **02:11:17**

**Carlos Alberto Barriga Gamez:** sería solamente entonces el o sea escribir eso shs sh y poner la dirección de direcciones así.

**daniel Mateo ballesteros molina:** usuario@ip te pide la contraseña, se la colocas y ya entras al servidor. entrar al servidor se hace poco usualmente porque todo se configura al principio, los continuous los continu y los runners, todo se configura al principio y ya uno no vuelve a entrar. De pronto entra como para ver los logs y ver qué se rompió arriba en el servidor, pero pero el resto uno no entra. más al servidor también las configuraciones del enginex, ¿no? Si uno eh crea un servicio nuevo, entonces tienes que pulearlo en el servidor, configurar el runer, configurar la bueno, hacer lo que tienes que hacer y configurar el NJ Next para que apunte al contenedor que es. Mm. Y yo creo que es eso. No sé si quieren e que configuremos el DNS de una vez o o no.

**Laura Culma:** Yo la verdad estoy cansadita, es que me tocó hacer hartas cosas hoy.

### **02:12:48** {#02:12:48}

**daniel Mateo ballesteros molina:** Sí, de acuerdo. El media también fue largo.

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** Cerramos acá.

**Carlos Alberto Barriga Gamez:** está bien. Sí, yo creo. Sí, pero si era una cosa que sí que tocaba.

**Laura Culma:** Alejandro debe estar dormido.

**Alejandro Nuñez:** No, no, aquí estoy, aquí estoy yo con la estu la explicación.

**daniel Mateo ballesteros molina:** Ya es

**Carlos Alberto Barriga Gamez:** Sí, lo del del ¿Cómo se llama? El dominio que pues sería otro día, yo creo. No sé. o o

**Alejandro Nuñez:** Sí, se puede ser la próxima reunión. Sí,

**daniel Mateo ballesteros molina:** el lunes.

**Alejandro Nuñez:** sí, sí,

**Laura Culma:** Sí.

**Alejandro Nuñez:** sí.

**Laura Culma:** Yeah.

**Alejandro Nuñez:** De una.

**Carlos Alberto Barriga Gamez:** si tiene tod abierto eh lo que acabo de hacer, digamos la consola y eso.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** podemos rápidamente, bueno, del del C, bueno, como el recorrido rápido más o menos en el en la consola y en sí lo que hizo.

### **02:13:49**

**Carlos Alberto Barriga Gamez:** Entonces, o sea, creo el archivo CD y en la consola lo que hizo So

**daniel Mateo ballesteros molina:** Tienes toda la razón. Esto no sirve pon porque no hace pull al

**Alejandro Nuñez:** No, Pero va Lulo.

**daniel Mateo ballesteros molina:** repositorio. Este es este es el nombre del runner. Este es el que aparece en GitHub. Se ejecuta cuando se hace push en la branch main. Esto no tengo ni idea de qué hace esto.

**Carlos Alberto Barriga Gamez:** en actions,

**daniel Mateo ballesteros molina:** Pregunta

**Carlos Alberto Barriga Gamez:** usted añadió, o sea, perdón, en el acto de de bueno, en el Gitub de Internet, ¿usted modificó algo o solamente con subir el archivo CD pun ya apareció en

**daniel Mateo ballesteros molina:** punto GML.

**Carlos Alberto Barriga Gamez:** Action?

**daniel Mateo ballesteros molina:** Exacto. Justo así.

**Carlos Alberto Barriga Gamez:** Okay. Vale. Y desde la terminal principal en donde está conectado el server o bueno, no sé, la terminal principal usted eh le dio algo para Sí,

### **02:15:04** {#02:15:04}

**Alejandro Nuñez:** inquiet

**Carlos Alberto Barriga Gamez:** uso algún comando para qué, para hacer el CD o bueno, como para montarlo ya o ¿Cómo?

**Alejandro Nuñez:** que

**daniel Mateo ballesteros molina:** más o menos. Sí, lo que pasa es que eh para probar existe este archivo que se llama rom.shs sh este que lo que hace es que levanta el proceso y mientras este esté prendido, GitHub va a reconocer el runner y va a ejecutarse, pero esto te consume la terminal. Hm. Entonces, mientras esto esté prendido, eh, pues van a servir los cedes. Pero existe este otro archivo que se llama SBC, que es todo el sistema de automatización que en el que primero uno instala y entonces le al GitHub Action le dice cuál es su nombre, cómo se va a llamar la carpeta de temporales, qué permisos tiene, que es algo que hicimos aquí arriba, creo. No sé si estará en el historial. Sí, que te pregunta como, oiga, ¿cómo se va a llamar este runer?

### **02:16:01**

**daniel Mateo ballesteros molina:** Eh, ¿cuál es el nombre del grupo? ¿Cuál es el nombre? ¿Cuáles son los labels?

**Alejandro Nuñez:** Ok.

**daniel Mateo ballesteros molina:** Y estos labels son los que aparecen aquí en este rooms on. Entonces, depende del del label que uno le coloque acá, va a ejecutar con un runer o con otro. Mm. Y el otro, o sea, bueno, y ese es la función de install y la otra que tiene es start. ¿Qué start? Lo que hace es que lo manda como un un servicio secundario. Mm. Ah, y ya es no me consume la terminal y aquí puedo seguir haciendo cosas y siempre va a estar activo el escuchador del runer.

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** Y a usted, bueno, digamos que en el servidor si del servidor, o sea,

**Alejandro Nuñez:** Play. Bueno,

**Carlos Alberto Barriga Gamez:** usted hizo algún pool,

**Alejandro Nuñez:** play bacan

### **02:16:58**

**Carlos Alberto Barriga Gamez:** o sea, hizo algún pool para después de que subió ese archivo GML.

**Alejandro Nuñez:** del tamaño.

**daniel Mateo ballesteros molina:** Eh,

**Carlos Alberto Barriga Gamez:** O co?

**daniel Mateo ballesteros molina:** se supone que sí.

**Carlos Alberto Barriga Gamez:** Sí, por ejemplo.

**daniel Mateo ballesteros molina:** El problema es que este CD debería pulear, o sea,

**Alejandro Nuñez:** baño aquí Y aquí

**daniel Mateo ballesteros molina:** entre las acciones que haga tiene que hacer gitch origin, checkout main,

**Alejandro Nuñez:** está aquí.

**daniel Mateo ballesteros molina:** pull y luego log con uno. No.

**Carlos Alberto Barriga Gamez:** Sí, porque, o sea, digamos que vi que usted creó ese archivo, pero no vi que hiciera como un pull desde el servidor como para que ya del servidor usted pudiese trabajar con ese archivo CD o bueno, hacer unas acciones de de SC continue. Oh.

**Alejandro Nuñez:** A ver cómo hizo la lancer MK2 de New. primero consigir modelo 3D, que creo que es el modelo más complicado con el métro. todos alguna vez y Entonces,

**daniel Mateo ballesteros molina:** Sí,

**Alejandro Nuñez:** ¿qué?

**daniel Mateo ballesteros molina:** eso debería hacerlo el el mismo el mismo CD, o sea, aquí debería estar el bloque de gitpol, que es este, que lo acabo de hacer, que no está ahí.

### **02:19:19** {#02:19:19}

**Carlos Alberto Barriga Gamez:** con ese sí se asegura, digamos, que el servidor esté siempre como actualizado, o sea, que tenga el último pool así o o sea que en el último sí que si yo hago un homeit se actualice dice como automáticamente o algo o con

**daniel Mateo ballesteros molina:** Sí, justo así. Cada vez que haga un push a la branch, el servidor siempre tendrá la última versión.

**Carlos Alberto Barriga Gamez:** Okay, listo. Sí.

**daniel Mateo ballesteros molina:** Ya me tocó preguntarle a Claudia. Eh, Fazur Sí. Carlos sigue por ahí.

**Carlos Alberto Barriga Gamez:** Sí, parce.

**daniel Mateo ballesteros molina:** Ah, qué vergüenza consumerse. Efectivamente nunca lo hice. Entonces, ¿qué fue lo que pasó? Hm. Aquí el servidor siempre que hago gitpol me va a preguntar por usuario y contraseña.

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** Ya no porque toca ejecutar esta cosa de la configuración global del credencial helper, ¿no?

### **02:24:42** {#02:24:42}

**daniel Mateo ballesteros molina:** Ah, y cuando se hace eso, pues ahora sí reconoce este token como mi usuario y cada vez que haga pull va a asumir que el que está haciendo pull soy yo, que es el dueño del servidor. Y en el CD, entonces uno de los pasos que hace es actualizar código. Este actualizar código hace un git fetch, que es como actualizar la branch git fetch origin main. Actualiza la branch. Luego tucu tucu.

**Carlos Alberto Barriga Gamez:** ¿Cómo descargar lo actual que está en el rep? ¿Cierto?

**daniel Mateo ballesteros molina:** Sí. Luego hace un git pool encuentra las

**Carlos Alberto Barriga Gamez:** Car

**daniel Mateo ballesteros molina:** actualizaciones que hay. Y listo y ejecuta y ya. Y así queda actualizado dentro del servidor. Cuando queda actualizado dentro del servidor, ahí sí ejecuta el docker compost app, que es este. Y ya ahí lo ejecutó y lo relanzó y pues construyó la imagen y arrancó. Luego verificó el health que botó un estatus, ¿okay?

### **02:25:47**

**daniel Mateo ballesteros molina:** Y limpió las imágenes huérfanas. Pero sí, en el CD tiene que haber un bloque de de pull que es este.

**Carlos Alberto Barriga Gamez:** Vale, vale. Ok.

**daniel Mateo ballesteros molina:** Esto se hace de dos formas, de la forma fácil y de la forma difícil. Esta es la forma fácil. La forma difícil es que acá el Docker Compose eh hay una cosa que se llama registry. Existe docker hop. Uno puede hacer, por ejemplo, Docker compost app y luego ah, bueno, se hace docker build men tech tag y aquí es la versión que es como img no sé qué, ¿no? Y luego dónde. Y esto lo que hace es que monta la imagen y luego uno puede agarrar esta imagen y hacer, bueno, no lo voy a terminar porque no quiero. Docker push y esta imagen. Y esto lo va, bueno, ahorita no porque no lo tengo enlazado con Dockerhub, pero esto va a subir al registry de DockerHub, que es el la el lugar más grande de imágenes del mundo.

### **02:27:07** {#02:27:07}

**daniel Mateo ballesteros molina:** Em, va a subir esta imagen a a los servidores de Docker y aquí en el 6CD en realidad lo que va a hacer va a ser pulear la última imagen del Docker. Ahora, eso es con un servidor público como Dockerhub. lo que se hace es que se crea un registry privado, que es un Dockerhub, pero in house, donde uno monta las imágenes allá. Hm. Y ya. Y el CD lo que hace es que pulea la última imagen y los registros de versiones quedan tanto en GitHub como en DockerHub, que es el registry propio de uno, ¿no? Ese registry también se doqueriza aquí en el servidor y se hace push hacia ese servidor y ya. Es eso.

**Carlos Alberto Barriga Gamez:** Okay. Ahí veo tener que sío. Sí debe tener, dijo el Docker instalado y todo y como su cuenta vinculada. Yo no sé si tú tiene como cuenta, pero

**daniel Mateo ballesteros molina:** En Windows sí, porque en Windows tú no puedes descargar Docker sin Docker Hub.

### **02:28:15** {#02:28:15}

**daniel Mateo ballesteros molina:** Eso está bien fastidioso. En Linux sí puedes tener Docker sin tener DockerHub.

**Carlos Alberto Barriga Gamez:** no re. Gracias.

**daniel Mateo ballesteros molina:** Sí. Y ya. Y pues eso para que si en algún punto sale un chicharrón, pues ya saben cómo solucionarlo o por lo menos saben dónde empezar a buscar. Y bueno, así quedamos, ¿cierto?

**Carlos Alberto Barriga Gamez:** Sí, yo creo que así quedaríamos. Entonces toca

**daniel Mateo ballesteros molina:** Quedamos Carlos y yo o Laura y yo no entendí.

**Carlos Alberto Barriga Gamez:** sí para sí todo creo.

**daniel Mateo ballesteros molina:** Carlos.

**Carlos Alberto Barriga Gamez:** O sea, tanto la estimación importante la nuestra como la de eh las otras dos estimaciones, bueno, una estimación más que sería otra arquitectura.

**daniel Mateo ballesteros molina:** Hágale pues

**Carlos Alberto Barriga Gamez:** Eh, lo otro, ah, bueno, esas de reunión toca ver cómo están saliendo y y

**daniel Mateo ballesteros molina:** y redactarlas.

**Carlos Alberto Barriga Gamez:** formatearlas,

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** porque por ahí también,

**daniel Mateo ballesteros molina:** voy a

### **02:29:30**

**Carlos Alberto Barriga Gamez:** no sé, en lo de lo queamos escrito en el documento del acta de constitucional habamos dicho que vamos a tener retrospectiva los sábados, pero no sé si si eso sí lo vamos a dejar o no.

**daniel Mateo ballesteros molina:** creo que no o no sé.

**Carlos Alberto Barriga Gamez:** Sí, no sé. Toca que antes.

**daniel Mateo ballesteros molina:** Sí, por lo pronto, porque yo creo fue que la tuvimos ayer día eh en clase. Entonces creo que esta semana podríamos no tenerla, pero definámoslo el lunes.

**Carlos Alberto Barriga Gamez:** Vale, listo. Entonces creo que así quedamos ya de pronto ahorita o mañana arreglo como el mensaje para bueno, igual que como la responsabilidad, pero

**daniel Mateo ballesteros molina:** Sí, igual me podrías dejar en el grupo que es responsable de enviar los las transcripciones y las actas que genera Gemini, si no se me olvida.

**Carlos Alberto Barriga Gamez:** sí tocaba porque si no son muchas cosas que que hablamos.

**daniel Mateo ballesteros molina:** Gracias.

**Carlos Alberto Barriga Gamez:** Sí, yo creo que sería esta muchachos pronto ahorita reactó mejor mensaje como para poner responsables y eso. Por ahí Laura mandó como una encuesta de los nombres de las empresas. A ver qué qué ponemos.

**Laura Culma:** Sí, chicos, para que voten ahí y si no les gusta alguno, pues si quieren proponer otro ahí, pues obvio pueden.

**Carlos Alberto Barriga Gamez:** Listo. Entonces, yo creo que estamos hablando.

**Laura Culma:** Bueno,

**Carlos Alberto Barriga Gamez:** Descansen.

**Laura Culma:** gracias chicos,

**Alejandro Nuñez:** Listo.

**Laura Culma:** descansen.

**Alejandro Nuñez:** Chao. Tam.

**daniel Mateo ballesteros molina:** No, C.

### **La transcripción finalizó después de 02:31:59**

*Esta transcripción editable se generó por computadora y puede contener errores. Los usuarios también pueden cambiar el texto después de que se cree.*