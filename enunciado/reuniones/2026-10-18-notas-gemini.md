> ⚠ **Aviso (24 oct):** la "adopción del monolito hexagonal" registrada aquí quedó **revertida**. La hexagonal es una propuesta rechazada, conservada solo por su componente académico; la propuesta del proyecto es la híbrida de microservicios. Ver `docs/arquitectura/propuestas/rechazadas/LEEME.md`.

# **📝 Las notas**

oct 18, 2026

## **Reunión del 18 oct 2026 a las 17:33 GMT-05:00**

Registros de la reunión [Transcripción](https://docs.google.com/document/d/1QmodCWuah3rRCahxlg3ojFKGalailhM0Rjd3ynAvH9I/edit?usp=drive_web&tab=t.x0an56v0yvn5) 

### **Resumen**

Revisión arquitectónica y estimación de costos y unificación de entregables en Jira y Drive.

**Arquitectura y decisiones técnicas**  
Seleccionaron un monolito hexagonal por encima de microservicios. Definieron bases de datos y la infraestructura básica con Ansible.

**Uso de herramientas y costos**  
Analizaron el costo de suscripciones de inteligencia artificial para generar documentación. Estimaron el valor total del proyecto en 144.000.000 pesos.

**Preparación de entregables finales**  
Acordaron unificar los documentos técnicos en LaTeX y enviarlos a Elio. Definieron el uso de Jira para la gestión de tareas.

### **Decisiones**

## Requiere más debate

* **Adopción de monolito hexagonal** Se propuso y evaluó la utilización de un monolito hexagonal con puertos y adaptadores para estructurar la arquitectura del sistema.

## Acordada

* **Adopción de la arquitectura hexagonal para el proyecto** Se acordó adoptar la arquitectura hexagonal para estructurar el desarrollo del sistema y mantener un esquema modular.

* **Exclusión del escalamiento en la nube para estimaciones** Se determinó excluir el uso de servicios en la nube con autoescalamiento y basar la estimación de costos en servidores locales gestionados manualmente.

* **Eliminación de referencias SOA del documento arquitectónico** Se decidió retirar la sección y las discusiones sobre SOA del documento de arquitectura presentado.

* **Estandarización y unificación de propuestas de arquitectura** Se acordó integrar la propuesta de Laura y Alejandro, estandarizar el contenido y unificarlo en el acta de constitución para su envío.

* **Modificación de compromisos de usuarios y operaciones** Se acordó corregir los documentos para retirar el compromiso explícito con los 5,000 usuarios y los tiempos de respuesta operativos.

* **Uso de Jira para registro de tareas** Se acordó utilizar la plataforma Jira durante las reuniones para crear y asignar las tareas directamente.

### **Próximos pasos**

- [ ] \[El grupo\] Guardar actas: Recopilar las actas de reunión para utilizarlas como evidencia en la entrega final.

- [ ] \[El grupo\] Definir arquitectura: Crear una lista detallada con las alternativas de arquitectura y los problemas específicos a resolver.

- [ ] \[El grupo\] Documentar en Git: Trasladar los archivos de documentación en formato Markdown a los repositorios de Git correspondientes.

- [ ] \[daniel Mateo ballesteros molina, Carlos Alberto Barriga Gamez\] Realizar estimación: Realizar la estimación de puntos de función para el acta de constitución de la arquitectura híbrida.

- [ ] \[daniel Mateo ballesteros molina, Carlos Alberto Barriga Gamez\] Documentar arquitectura hexagonal: Generar la documentación técnica completa para la arquitectura hexagonal incluyendo el modelo de dominio, catálogos, registros de decisiones y estrategia de pruebas.

- [ ] \[daniel Mateo ballesteros molina, Carlos Alberto Barriga Gamez\] Calcular métricas: Calcular los puntos de función y casos de uso para la arquitectura hexagonal.

- [ ] \[Carlos Alberto Barriga Gamez\] Firmar acta: Incluir una línea de firma adicional en el acta de constitución para Elio y asegurar la firma de todos los integrantes.

- [ ] \[The group\] Subir transcripciones: Subir las transcripciones de las reuniones al Google Drive para centralizar la documentación del proyecto.

- [ ] \[El grupo\] Actualizar documento: Eliminar la sección de arquitectura orientada a servicios del documento actual. Redactar un resumen ejecutivo comparando las arquitecturas presentadas para facilitar la comprensión del cliente.

- [ ] \[Carlos Alberto Barriga Gamez\] Realizar estimación: Calcular la estimación de costos y el tiempo de duración del proyecto basándose en puntos de función y casos de uso. Documentar el procedimiento paso a paso detallado en el reporte.

- [ ] \[daniel Mateo ballesteros molina\] Crear carpeta: Generar la carpeta requerimientos en el Drive compartido para centralizar la documentación.

- [ ] \[daniel Mateo ballesteros molina\] Subir archivos: Descargar los documentos de arquitectura y estimaciones en formato Word y Excel. Cargar los archivos compilados en la carpeta de Drive designada.

- [ ] \[Carlos Alberto Barriga Gamez\] Buscar norma técnica: Investigar la norma técnica estándar utilizada para determinar los valores de puntos de función.

- [ ] \[daniel Mateo ballesteros molina\] Compartir historias de usuario: Proporcionar las historias de usuario de Laura al modelo de inteligencia artificial para ejecutar el análisis de costos.

- [ ] \[daniel Mateo ballesteros molina\] Subir documentos: Subir los archivos Markdown y los documentos de estimación de costos y arquitectura al repositorio o Drive. Proporcionar también los archivos de formato Word necesarios para facilitar la unificación documental.

- [ ] \[Carlos Alberto Barriga Gamez\] Unificar Acta: Unificar la información de las estimaciones y los requerimientos en el Acta de Constitución. Corregir los compromisos técnicos erróneos relacionados con el número de usuarios y los tiempos de respuesta.

- [ ] \[The group\] Estandarizar presentación: Incorporar la propuesta de Laura y Alejandro en la presentación unificada. Estandarizar todos los contenidos antes de enviarlos por correo electrónico.

### **Detalles**

**Propuesta inicial de arquitectura y complejidad**: Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina analizaron diversas opciones arquitectónicas y los costos asociados a microservicios y balanceadores de carga ([00:02:30](#00:02:30)). daniel Mateo ballesteros molina propuso una arquitectura base hexagonal con una capa microkernel y comunicación mediante HTTP para microservicios y eventos para notificaciones, aunque manifestó preocupación por su alta complejidad ([00:03:38](#00:03:38)). Asimismo, se discutió la función de este servicio como fachada (\*facade\*) para estandarizar las entradas y salidas de diferentes corredores bursátiles (\*brokers\*) como Alpaca ([00:04:56](#00:04:56)).

---

**Comparación entre microservicios y arquitectura hexagonal**: Carlos Alberto Barriga Gamez argumentó que la arquitectura hexagonal opera principalmente como un patrón de diseño a nivel de código y componentes, diferenciándose de una arquitectura distribuida de alto nivel como los microservicios. Como alternativa, daniel Mateo ballesteros molina sugirió emplear un monolito dividido en tres componentes (síncrono, asíncrono y persistencia) bajo un enfoque hexagonal, advirtiendo sobre las limitaciones de escalabilidad de los monolitos ([00:05:44](#00:05:44)). Además, se señaló como desventaja que en un monolito hexagonal la falla de una sección puede comprometer todo el sistema ([00:06:57](#00:06:57)).

---

**Opciones de arquitecturas monolíticas y documentación de respaldo**: Carlos Alberto Barriga Gamez compartió opciones de investigación bibliográfica obtenidas de referencias como Arquisof y Archway ([00:07:55](#00:07:55)). Posteriormente, se contrastaron conceptos de arquitectura modular monolítica con partición por dominios frente a estructuras por capas ([00:09:04](#00:09:04)). daniel Mateo ballesteros molina indicó que los monolitos facilitan el desarrollo y despliegue económico, pero dificultan el trabajo en equipo y aumentan el acoplamiento ([00:10:14](#00:10:14)). Carlos Alberto Barriga Gamez propuso consolidar las contribuciones documentales de Laura y Alejandro en el almacenamiento de Drive y conservar las actas de reunión como evidencia ([00:11:09](#00:11:09)).

---

**Organización de tareas en Jira y control de versiones**: daniel Mateo ballesteros molina informó que estructuró el cronograma inicial, las actividades de planeación, diseño y el refinamiento mediante \*planning poker\* en Jira utilizando automatizaciones basadas en indicaciones (\*prompts\*). Carlos Alberto Barriga Gamez valoró positivamente la sincronización de las tareas y sugirió almacenar los archivos de documentación en formato Markdown dentro de los repositorios de Git para mejorar su visualización ([00:12:26](#00:12:26)) ([00:14:29](#00:14:29)).

---

**Implementación de repositorios y despliegue automático**: daniel Mateo ballesteros molina detalló la creación de 14 repositorios para microservicios con despliegue automático, un repositorio para Ansible, un repositorio para el frontend en Angular, y un servicio en TypeScript con Next.js orientado a la analítica de datos y auditoría de registros (\*logs\*) ([00:19:09](#00:19:09)). Carlos Alberto Barriga Gamez revisó los repositorios creados por daniel Mateo ballesteros molina y se acordó postergar la elaboración de contratos de código debido a restricciones de tiempo y alcance ([00:22:23](#00:22:23)).

---

**Configuración de infraestructura con Ansible y bases de datos**: daniel Mateo ballesteros molina explicó el uso de Ansible como herramienta de infraestructura como código para automatizar el aprovisionamiento local de bases de datos para los 14 microservicios ([00:23:38](#00:23:38)). Se configuraron plantillas de Docker Compose para desplegar instancias de tres bases de datos principales (Postgres, Mongo y Redis), complementadas con migraciones iniciales para Django y Spring, mientras que Redis se asignó a la sincronización en memoria ([00:24:56](#00:24:56)). Mediante la integración de Ansible con el gestor de contraseñas Infisical y redirección de puertos (puerto 5433 en lugar de 5432), daniel Mateo ballesteros molina habilitó el monitoreo de bases de datos específicas para alertas, asesoramiento, cumplimiento, ejecución, identidad y mercado ([00:23:38](#00:23:38)) ([00:26:59](#00:26:59)).

---

**Definición de requerimientos funcionales y problemas a resolver**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez consolidaron en un documento de Word los frentes funcionales del sistema, abarcando autenticación, notificaciones (SMS, WhatsApp y correo), integración con la plataforma Alpaca, gestión de órdenes de compra, prevención de órdenes duplicadas y manejo de operaciones simultáneas en múltiples cuentas ([00:29:34](#00:29:34)) ([00:47:33](#00:47:33)). Adicionalmente, se incluyeron aspectos sobre gestión de fondos monetarios, información bursátil en tiempo real, mercados internacionales con horarios de apertura, cierre, festivos, comisiones, auditoría, escalabilidad, disponibilidad, suscripciones y pagos ([00:48:52](#00:48:52)).

---

**Discusión sobre arquitecturas modulares, dominios y microkernel**: Carlos Alberto Barriga Gamez planteó inquietudes sobre la clasificación de arquitecturas distribuidas frente a monolíticas y examinó la viabilidad de utilizar un enfoque microkernel para probar la integración y extensibilidad de componentes ante la incorporación de futuros corredores bursátiles como Alpaca ([00:36:07](#00:36:07)) ([00:40:19](#00:40:19)).

---

**Análisis detallado de la arquitectura hexagonal y limpia**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez examinaron la estructura de la arquitectura hexagonal y su similitud con la arquitectura limpia (\*clean architecture\*). Se especificó que el núcleo central administra la lógica de negocio y los casos de uso, mientras que los puertos y adaptadores enlazan el exterior mediante interfaces definidas para HTTP REST, SMTP, SQL y el intermediario de mensajes (\*message broker\*) ([00:42:59](#00:42:59)) ([00:58:50](#00:58:50)).

---

**Evaluación de la Arquitectura Orientada a Servicios (SOA) frente a microservicios**: Carlos Alberto Barriga Gamez consultó sobre la conveniencia de aplicar una Arquitectura Orientada a Servicios (SOA) basada en servicios reutilizables ([00:50:52](#00:50:52)). daniel Mateo ballesteros molina argumentó que SOA se orienta a aplicaciones completas organizadas por roles de usuarios (como comisionistas o accionistas), a diferencia de los microservicios, los cuales se enfocan en componentes de dominio reutilizables transversalmente como el servicio de notificaciones ([00:52:07](#00:52:07)).

---

**Selección final de la alternativa arquitectónica**: Tras valorar distintas opciones como capas, SOA y microservicios, daniel Mateo ballesteros molina propuso formalmente implementar un monolito hexagonal ([00:55:04](#00:55:04)). Carlos Alberto Barriga Gamez respaldó la decisión tras analizar la distribución de puertos y adaptadores con soporte para HTTP REST, SMTP, SQL y \*message broker\*, ratificándola como la alternativa definitiva para el diseño ([00:56:48](#00:56:48)).

---

**Evaluación de microservicios y arquitectura hexagonal**: Carlos Alberto Barriga Gamez propone valorar intencionalmente la arquitectura de microservicios como una opción favorable para evitar que se voten alternativas distintas y justificar que el sistema no será escalable a ese nivel. daniel Mateo ballesteros molina comenta dificultades para dimensionar soluciones y señala que un diagrama inicial fue generado por ChatGPT ([01:00:49](#01:00:49)).

---

**Diferencias conceptuales entre arquitectura hexagonal y limpia**: daniel Mateo ballesteros molina detalla los actores del modelo (administrador, inversionista, comisionista y auditor), la capa de presentación, seguridad mediante API REST y JWT, multifactor de autenticación y el núcleo hexagonal. Asimismo, explica que la arquitectura hexagonal se enfoca en las salidas y adaptadores, mientras que la arquitectura limpia aborda la estructuración de componentes internos, destacando que las dependencias en el modelo hexagonal apuntan hacia adentro ([01:02:08](#01:02:08)).

---

**Definición de puertos y adaptadores en la arquitectura hexagonal**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez discuten el nivel de acoplamiento y modularidad de la arquitectura hexagonal, especificando el dominio como núcleo, la aplicación para casos de uso, puertos de entrada con contratos REST, adaptadores de entrada para conversiones como transformar XML a diccionario en Python, puertos de salida y adaptadores de salida ([01:05:03](#01:05:03)). Se acuerda descartar sistemas distribuidos complejos y mantener el enfoque hexagonal ([01:08:10](#01:08:10)).

---

**Necesidad de microservicios frente a la arquitectura orientada a eventos**: daniel Mateo ballesteros molina argumenta que el uso de microservicios radica en la capacidad de escalar independientemente los frentes de trabajo, como incrementar usuarios sin afectar la carga de transacciones. Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina analizan la arquitectura orientada a eventos, concluyendo que se adapta mejor a sistemas de sensores y que el equipo rival probablemente presentará un monolito con eventos limitados ([01:09:20](#01:09:20)).

---

**Gestión de accesos y repositorio en Google Drive**: Carlos Alberto Barriga Gamez reporta inconvenientes de acceso a los enlaces compartidos por daniel Mateo ballesteros molina ([01:12:43](#01:12:43)). Acuerdan almacenar las transcripciones y reuniones en una carpeta compartida de Google Drive para optimizar la documentación ([01:14:11](#01:14:11)).

---

**Entregables técnicos de la arquitectura hexagonal**: daniel Mateo ballesteros molina enumera los elementos obligatorios para presentar la arquitectura hexagonal: documento de arquitectura, modelo de dominio, catálogo de casos de uso, catálogo de puertos, catálogo de adaptadores, API REST, Registros de Decisiones de Arquitectura y estrategia de pruebas ([01:18:28](#01:18:28)). Carlos Alberto Barriga Gamez plantea dudas sobre la obtención de puntos de función desde arquitecturas de alto nivel en lugar de partir directamente de los requerimientos ([01:15:07](#01:15:07)).

---

**Descarte de infraestructura en la nube y estimación de costos básicos**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez evalúan las diferencias de estimación entre la arquitectura hexagonal (propuesta con PostgreSQL y Redis) y microservicios ([01:20:56](#01:20:56)). Tras debatir el uso de herramientas de escalamiento automático en AWS, deciden rechazar el uso de la nube por considerarlo excesivo, optando por un modelo básico con servidores virtuales privados (VPS) y balanceo manual mediante Nginx ([01:23:21](#01:23:21)).

---

**Reparto de responsabilidades para actas de constitución y estimaciones**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez recapitulan los compromisos pendientes: Laura y Alejandro presentan una arquitectura con estudio de costos basada en casos de uso, mientras que Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina realizan las estimaciones por puntos de función para la arquitectura híbrida y hexagonal, además de revisar las firmas faltantes en las actas de constitución ([01:28:43](#01:28:43)).

---

**Definición del rol de cliente y nivel técnico de comunicación**: Carlos Alberto Barriga Gamez consulta sobre el perfil de presentación del cliente (Elio), y daniel Mateo ballesteros molina aclara que representa a la empresa compradora de software y actúa como contraparte técnica con capacidad de coordinar internamente, manteniendo un nivel de comunicación accesible ([01:33:06](#01:33:06)).

---

**Revisión del documento de arquitectura monolítica modular**: daniel Mateo ballesteros molina revisa el documento generado sobre la arquitectura monolítica modular y hexagonal, proponiendo eliminar referencias a arquitecturas orientadas a servicios SOAP ([01:50:32](#01:50:32)). Acuerdan generar estimaciones de costos mediante historias de usuario aportadas por Laura, reutilizando información previa ([01:52:49](#01:52:49)).

---

**Estructuración y almacenamiento de archivos de requerimientos**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez coordinan la consulta de tablas estándar de puntos de función y la configuración en Overleaf ([01:53:58](#01:53:58)). Se establece organizar la carpeta de requerimientos en Google Drive incorporando un archivo de texto con la URL y el documento PDF compilado con su respectiva fecha ([01:55:17](#01:55:17)).

---

**Discusión sobre contratos y honorarios**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez discutieron el valor del cobro por persona, mencionando una tarifa de 2,800 dólares. Ambas personas coincidieron en que el monto es justo y que la firma de un contrato implica que se debe recibir el desembolso correspondiente sin ofrecer servicios de manera gratuita ([01:56:27](#01:56:27)).

---

**Descarga de documentos y uso de Markdown**: Carlos Alberto Barriga Gamez mencionó la intención de presentar demandas, tras lo cual daniel Mateo ballesteros molina indicó que ya sumaban dos demandas. Posteriormente, descargaron documentos en formatos Word y Excel para subirlos a una carpeta de Google Drive bajo la sección de arquitectura, conversando sobre el uso de archivos Markdown para la redacción técnica ([02:01:03](#02:01:03)).

---

**Uso de emojis en registros de sistemas y migración de autenticación**: daniel Mateo ballesteros molina explicó que comenzó a utilizar emojis en las interfaces gráficas de registros para facilitar la lectura de aproximadamente 300 registros por segundo. Esto formó parte de una migración técnica para reemplazar JSON Web Token por cookies, utilizando una galleta para los ingresos por cookies y un coco para los inicios de sesión por otra vía ([02:05:19](#02:05:19)).

---

**Costos de herramientas de inteligencia artificial**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez comentaron sobre el costo y la utilidad de las suscripciones a herramientas de inteligencia artificial, mencionando un costo personal de 60,000 pesos mensuales que facilita las tareas académicas y laborales ([02:06:49](#02:06:49)). daniel Mateo ballesteros molina compartió una experiencia utilizando Claude para generar requerimientos y arquitectura en un tiempo aproximado de media hora ([02:08:43](#02:08:43)).

---

**Futuro de la inteligencia artificial y límites de tokens**: Carlos Alberto Barriga Gamez expresó su preocupación sobre un posible aumento excesivo en los costos de las inteligencias artificiales en el futuro y la dependencia excesiva que esto podría generar. Revisaron un documento generado y notaron que faltaba el desglose detallado de los cálculos y requisitos de entrada y salida externa, los cuales se encontraban en un archivo de Excel, por lo que acordaron estructurar mejor la información antes de generar la estimación final ([02:10:00](#02:10:00)).

---

**División del trabajo y generación de contenido mediante inteligencia artificial**: Carlos Alberto Barriga Gamez propuso dividir el estudio y la generación de textos para ingresarlos a los documentos, mientras daniel Mateo ballesteros molina destacó la capacidad de la inteligencia artificial para generar múltiples documentos, diagramas y códigos de forma masiva. Discutieron los límites semanales y mensuales de tokens, calculando un promedio de un millón de tokens por semana con renovaciones adicionales ([02:14:29](#02:14:29)).

---

**Orquestación de inteligencias artificiales y redes adversarias**: daniel Mateo ballesteros molina describió el funcionamiento de sistemas de múltiples inteligencias artificiales como Council, donde tres inteligencias defienden, atacan y median posturas para llegar a un consenso sobre una aplicación, aunque esto consume una gran cantidad de tokens ([02:15:39](#02:15:39)). Carlos Alberto Barriga Gamez lo comparó con redes generativas adversarias de machine learning, y daniel Mateo ballesteros molina explicó la estrategia de usar modelos complejos para planes de acción y modelos sencillos para la ejecución ([02:16:46](#02:16:46)).

---

**Entregables de arquitectura y herramientas de desarrollo**: Carlos Alberto Barriga Gamez repasó los entregables de arquitectura, incluyendo puntos de función, casos de uso, estimación de esfuerzo, duración y costos del proyecto ([02:19:06](#02:19:06)). Asimismo, conversaron sobre entornos de desarrollo integrados asistidos por inteligencia artificial como Kiro Code, Cursor y GitHub Copilot, señalando que este último redujo sus créditos gratuitos a 200, limitando su rendimiento previo ([02:20:51](#02:20:51)).

---

**Experiencias previas con asistentes de programación**: daniel Mateo ballesteros molina relató una experiencia en un trabajo anterior en una IPS donde enfrentaron múltiples dificultades organizativas, y cómo la implementación de GitHub Copilot permitió acelerar el trabajo de una semana a aproximadamente dos días ([02:23:06](#02:23:06)).

---

**Comparación de herramientas y estimación de costos de microservicios**: Carlos Alberto Barriga Gamez consultó sobre el uso de Gemini para programación, mientras daniel Mateo ballesteros molina analizó los costos de la arquitectura, indicando que un microservicio puede costar 160 millones de pesos en total, con estimaciones individuales que oscilan entre 9 y 16 millones de pesos basadas en puntos de función y complejidad media ([02:24:29](#02:24:29)). El modelo monolítico con arquitectura hexagonal se estimó en 144 millones de pesos ([02:26:55](#02:26:55)).

---

**Unificación de propuestas con otros integrantes y moneda de estimación**: daniel Mateo ballesteros molina indicó que Laura y Alejandro ya enviaron sus propuestas de arquitectura, y Carlos Alberto Barriga Gamez advirtió sobre la necesidad de unificar todos los documentos en LaTeX o formatos equivalentes, asegurando que las cifras estén expresadas en pesos colombianos según lo acordado ([02:28:38](#02:28:38)).

---

**Revisión de archivos y alternativas de microservicios**: daniel Mateo ballesteros molina confirmó que un compañero finalizó la creación de la presentación sobre las ventajas de los microservicios frente a otras alternativas, la estimación de costos, diagramas, alternativa hexagonal y el archivo de lectura, subiendo los archivos en formato Markdown y PDF ([02:34:26](#02:34:26)). Carlos Alberto Barriga Gamez compartió su pantalla para revisar el documento de presentación dentro de la carpeta de arquitectura ([02:46:09](#02:46:09)).

---

**Revisión de la presentación y corrección de requerimientos operativos**: Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina revisaron la presentación y acordaron unificarla con la propuesta de Laura y Alejandro para enviarla por correo ([02:47:42](#02:47:42)). Identificaron una discrepancia en los requerimientos financieros sobre la operación con 5,000 usuarios y tiempos menores a 2 segundos con 15 usuarios, acordando corregir dichos compromisos en los documentos correspondientes antes de la entrega final ([02:48:48](#02:48:48)).

---

**Revisión y estado de las estimaciones de arquitectura**: Carlos Alberto Barriga Gamez señala que falta la descripción de la arquitectura hexagonal en formato Word y PDF, específicamente la estimación de casos de uso, ya que solo se cuenta con la estimación de puntos de función. daniel Mateo ballesteros molina coincide con esta observación. Como acuerdo, daniel Mateo ballesteros molina se encarga de subir los documentos de las estimaciones y Carlos Alberto Barriga Gamez revisará y unificará los datos en el acta de constitución y en las estimaciones. Asimismo, daniel Mateo ballesteros molina propone generar una presentación para revisar el contenido ([02:54:06](#02:54:06)) ([03:01:40](#03:01:40)), y Carlos Alberto Barriga Gamez destaca que enviar documentos más cortos, como presentaciones, facilita una retroalimentación más rápida en comparación con enviar documentos completos y extensos ([02:57:22](#02:57:22)).

---

**Definición de materiales y temas para la reunión con Elio**: Los participantes discuten sobre los elementos que deben presentarse a Elio y evalúan si se ha recibido algún comentario previo, concluyendo que no hay retroalimentación disponible de su parte. Carlos Alberto Barriga Gamez menciona, basándose en un mensaje previo de WhatsApp, que los puntos a revisar con Elio son las arquitecturas con estimación, el envío anticipado del acta de constitución para su revisión y firma, y las preguntas correspondientes al primer sprint ([02:56:14](#02:56:14)). Se consolida el acuerdo de enviar estos elementos para la próxima revisión ([02:57:22](#02:57:22)).

---

**Adopción de la plataforma Jira para la gestión de tareas**: Los participantes identifican que la asignación de tareas a través de WhatsApp ha provocado la pérdida de registros y seguimiento de las actividades. Ante esto, Carlos Alberto Barriga Gamez propone mantener la herramienta Jira abierta durante las reuniones para crear y asignar las tareas directamente en la plataforma, evitando así depender de WhatsApp. daniel Mateo ballesteros molina expresa su acuerdo con esta propuesta para mejorar el registro de las asignaciones ([02:57:22](#02:57:22)).

---

**Planificación del cronograma de entrega y reuniones**: Los participantes abordan los plazos establecidos para la entrega de los trabajos a Elio. daniel Mateo ballesteros molina señala que el martes corresponde a la entrega donde Elio habilita el espacio en el aula para realizar el despliegue, mientras que Carlos Alberto Barriga Gamez menciona una reunión programada para el jueves. Como consenso, se acuerda enviar la información el martes para que Elio pueda revisarla, incluyendo las arquitecturas y el acta de constitución para su firma ([03:01:40](#03:01:40)).

*Revisa las notas de Gemini para asegurarte de que sean precisas. [Obtén sugerencias y descubre cómo Gemini toma notas](https://support.google.com/meet/answer/14754931)*

*Cómo es la calidad de **estas notas específicas?** [Responde una breve encuesta](https://google.qualtrics.com/jfe/form/SV_5bXzKQfylMIhSXc?confid=oyulCOkhmDIN30kaut6ODxIROBEQAjIGCIoCIAAYAQg&detailLevel=standard&hasImages=False&entryPoint=footerMain&isGoogler=False&lang=es-US) para darnos tu opinión; por ejemplo, cuán útiles te resultaron las notas.*

# **📖 Transcripción**

oct 18, 2026

## **Reunión del 18 oct 2026 a las 17:33 GMT-05:00 \- Transcripción**

### **00:02:30** {#00:02:30}

**Carlos Alberto Barriga Gamez:** ¿Cómo va, parce? Ahí me escucha bien,

**daniel Mateo ballesteros molina:** Ya yo te escucho. ¿Cómo estás?

**Carlos Alberto Barriga Gamez:** bien, parce. Dándole otras vainas y como pensando en qué otras opciones hay, digamos, de arquitectura. Eh,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** ¿y qué tal?

**daniel Mateo ballesteros molina:** Ahí vamos bien, gracias a Dios.

**Carlos Alberto Barriga Gamez:** R bien, parce, eh,

**daniel Mateo ballesteros molina:** también corriendo.

**Carlos Alberto Barriga Gamez:** pues no.

**daniel Mateo ballesteros molina:** No.

**Carlos Alberto Barriga Gamez:** Sí, sí, parce. Cor corre corre y un poco de vainas por es lo que le decía, o sea, bueno, esperemos que sí como medio similar entre arquitecturas porque es cierto, lo estuve pensando, todavía no lo he ejecutado, pero sí digamos pensando hasta en funciones, o sea, tanto casos de uso y siento yo que funciones sería casi lo misma la lastimación. Siento que podría cambiar ese en costos por de pronto servicios que se consigan, qué sé yo, en microservicios o no sé que se necesiten balanceadores de carga y en otras arquitecturas no.

### **00:03:38** {#00:03:38}

**daniel Mateo ballesteros molina:** De acuerdo.

**Carlos Alberto Barriga Gamez:** Yo estuve revisando con la parce y me propuso fue una hexagonal, pero Eu

**daniel Mateo ballesteros molina:** Si nosotros, o sea, la estructura base detrás de la arquitectura que propuse era una hexagonal. De ahí se construyó un un capa microkernel y de ahí la intercomunicación se hizo con HTTP para microservicios y eventos para para notificaciones. Digamos de que esa es como la mejor explicación que tenemos de la de la primera arquitectura que propuse, pero está como muy compleja. me preocupa que que es como difícil definir la arquitectura porque es como diferente definir el código a definir la arquitectura. Hm.

**Carlos Alberto Barriga Gamez:** Pues que fíjes que digamos en esa parte, bueno, en primer lugar esa parte de Microquernel de que me habló en qué parte No.

**daniel Mateo ballesteros molina:** Esa es la lógica de del alpaca, que es inyectar y es inyectar eh las APIs.

**Carlos Alberto Barriga Gamez:** O sea, se refiere lo de, o sea, alpaca y otras APIs del como las de las otras e, ¿cómo se llamaban?

### **00:04:56** {#00:04:56}

**Carlos Alberto Barriga Gamez:** eh de las otras bolsas de valores, o sea, digamos de pronto traer otra otra bolsa de valor.

**daniel Mateo ballesteros molina:** Sí, de los otros brers.

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** Ah, ya entiendo, ya entiendo.

**daniel Mateo ballesteros molina:** la arquitectura que la arquitectura que yo tenía estaba pensada en en que este servicio sirviera como fate, como sí, como fate, como que estas funcionan de una forma, pero que todas en el fondo reciban los mismos cuerpos de entrada y de salida.

**Carlos Alberto Barriga Gamez:** Okay. Porque de hecho yo yo expuse esa esa arquitectura y bueno, por eso me acordaba. Pero sin embargo es que digamos en el documento pues el que usted envió de la arquitectura, no recuerdo que dijera como nada de eso de de

**daniel Mateo ballesteros molina:** No sale. Sí, eso se cortó. Eso se cortó.

**Carlos Alberto Barriga Gamez:** microkernel y es y es que fíjese que digamos

**daniel Mateo ballesteros molina:** Y la de la hexagonal porque no nos pegamos un tiro en el pie.

### **00:05:44** {#00:05:44}

**Carlos Alberto Barriga Gamez:** hexagonal o bueno, siento que hasta el momento microservicios y eventos está interesante y creo que ya es suficiente complejidad, pero es que digamos hexagonal. Eh, el tema es que eh estuve revisando y es como más una arquitectura eh como para el código, o sea, son como esas, o sea, más que arquitectura se refiere más a un patrón de

**daniel Mateo ballesteros molina:** que un microservicio va a tener esa forma.

**Carlos Alberto Barriga Gamez:** diseño, a un patrón de diseño a nivel de código, no como tal la arquitectura a nivel a alto nivel, como lo que sí puede ser microservicios.

**daniel Mateo ballesteros molina:** No, pero yo creo que porque otra alternativa que tenemos es que lo votemos con un monolito, tal vez tres, porque ahí sí tiene sentido la arquitectura hexagonal, porque la la hexagonal es para para modelar monolitos que hay de distintos tipos. Hm. Entonces, lo que podríamos hacer sería como definir un monolito síncrono, un monolito asíncrono y un monolito de persistencia. Eso es como una alternativa y no pensar en microservicios, sino en el aplicativo.

### **00:06:57** {#00:06:57}

**daniel Mateo ballesteros molina:** El problema de eso es que no sería escalable, ¿no? O sea, no tendríamos forma de de aumentar como la cantidad de usuarios sin aumentar las transacciones o de aumentar las transacciones sin aumentar la cantidad de usuarios porque son monolitos. Pero es una alternativa que está sobre la mesa. La la hexagonal sí es h eso,

**Carlos Alberto Barriga Gamez:** Pues lo que así Sí,

**daniel Mateo ballesteros molina:** que la hexagonal sí es una arquitectura de diseño, pero es porque hexagonal no es microservicios, es cuando tienes un monolito y es la forma en la que lo diseñas, que hay varias formas y ya. Eso entonces es una respuesta válida.

**Carlos Alberto Barriga Gamez:** okay, porque eh y también es que protés hexagonal si se cae una, o sea, se caería una parte muy si no es como los microservicios que está muy bien particionado. se sino que se cae uno una de las tres partes, pues se lleva muchas cosas por delante,

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** ¿no? Entonces también sería una de las desventajas que tocaría comentar.

### **00:07:55** {#00:07:55}

**Carlos Alberto Barriga Gamez:** Pues está interesante.

**daniel Mateo ballesteros molina:** justo así. Mm. Sí, si podríamos busquemos un tequist. Entonces, sobre la mesa podríamos tener como monolitos y entre los monolitos podríamos estar hablando del hexagonal.

**Carlos Alberto Barriga Gamez:** A ver, bueno, per trato de de ver un poquito o espere y le comparto. que estaba como medio tanto haciendo otras cosas como averiguándolo el nombre ese de la empresa porque lo que le di, o sea, digamos Arquisó, verifiqué es bueno de los que envió Laura y y e por Arquisof es un grupo de investigación de la universidad. Sí.

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** Y hay otro que también Archway, bueno, la otra opción como de las mejores que había, eh, las dos como que existen básicamente. Entonces, pues por eso mandé esas otras opciones. Estaba comentarlo, porque pues no sé, las busqué así por internet así rápido y y no y pues como que no existen, o sea,

**daniel Mateo ballesteros molina:** Yeah.

### **00:09:04** {#00:09:04}

**Carlos Alberto Barriga Gamez:** y son como esas otras opciones que ella dio al inicio. Eh, estoy viendo aquí, bueno, de lo que me contestó acá, una arquitectura monolítico modular comparición por dominios. por capas.

**daniel Mateo ballesteros molina:** Esos son dos tipos de arquitectura diferentes, ¿no? El monolito por dominio y el monolito modular. O sea, no es limitante, pero es útil.

**Carlos Alberto Barriga Gamez:** Y es que preciso me borró lo que ya me había hecho antes de de la hexagonal.

**daniel Mateo ballesteros molina:** Ah, qué rabia,

**Carlos Alberto Barriga Gamez:** E porque es que digamos la hexagonal,

**daniel Mateo ballesteros molina:** mano.

**Carlos Alberto Barriga Gamez:** o sea, la descarté porque yo busqué esto, o sea, diferencia entre microservicios y hexagonal. Y bueno, me dijo esto, Microservicios es una arquitectura distribuida a nivel de sistema, mientras que la hexagonal es un patrón de diseño a nivel de código y de componentes. Entonces,

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** eso me sí pues me causaba duda si sí se podíamos decir que era una arquitectura hexagonal o sio era una aberración decir que eso era una arquitectura.

### **00:10:14** {#00:10:14}

**daniel Mateo ballesteros molina:** Yo yo creo que no hay respuestas incorrectas, sobre todo en este tema. Lo que tienen los monolitos es que son uno fácil de desarrollar y baratos como fáciles de

**Carlos Alberto Barriga Gamez:** Mm.

**daniel Mateo ballesteros molina:** desplegar.

**Carlos Alberto Barriga Gamez:** Bien,

**daniel Mateo ballesteros molina:** Ah,

**Carlos Alberto Barriga Gamez:** no son escalables. Hm.

**daniel Mateo ballesteros molina:** no son escalables,

**Carlos Alberto Barriga Gamez:** también

**daniel Mateo ballesteros molina:** pero algo que sí tiene es que dificulta mucho el trabajo en grupo. Entre más gente le empieza a meter mano un monolito, e más difícil se pone la cosa.

**Carlos Alberto Barriga Gamez:** no me acuerdo es el otro concepto. Bueno, el hecho de tratar los problemas, o sea, de solucionar problemas es muy difícil, ¿sí? O sea,

**daniel Mateo ballesteros molina:** Claro, como todo está hiperap coplado. Sí. En otras cositas preví que el único que me aceptó la la aceptación de de Ghber era su mercedas.

**Carlos Alberto Barriga Gamez:** es que sí ha sido un m\*\*\*\*\*\*\* de muchas cosas que que hemos enviado.

### **00:11:09** {#00:11:09}

**Carlos Alberto Barriga Gamez:** También pensaba que, no sé, en el Drive nos toca agregar por acá también en entregables lo que hizo Laura y Alejandro, o sea, tenerlo todo ahí esto porque pues por ahí unas cosas están en overle pronto

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** puede e si lo de

**daniel Mateo ballesteros molina:** Ay, yo tampoco envié esto.

**Carlos Alberto Barriga Gamez:** las actos de reunión esa parte a ver que porque eso nos toca irlo guardando, ¿eh? para la entrega final como evidencia.

**daniel Mateo ballesteros molina:** Porque lo otro que hice fue, a ver si esto más me deja. ¿Tú tienes draw?

**Carlos Alberto Barriga Gamez:** Eh, sí, sí lo tengo, parece. O sea, sí,

**daniel Mateo ballesteros molina:** Ya, sí, pero ya ahorita lo mando. Entonces, si quieres hagamos primero lo primero, intentamos definir definir eh no sé si una lista de opciones como alternativas que podamos tener y una lista de problemas, cuáles son los problemas que tenemos que solucionar y qué herramientas tenemos para solucionarlas. ¿Te parece si nos movemos así?

### **00:12:26** {#00:12:26}

**Carlos Alberto Barriga Gamez:** listo. Para definir otra arquitectura.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** TR. Entonces, lo hacemos en Word, eh,

**daniel Mateo ballesteros molina:** Ah, ya.

**Carlos Alberto Barriga Gamez:** supongo.

**daniel Mateo ballesteros molina:** Sí. Ah, epa, mejor. Yo tenía un tequisté, pero si podemos ir editando los dos ahí mejor.

**Carlos Alberto Barriga Gamez:** A ver, tiene acá un un este arquitectura. ¿Sabe qué me gustaría también? Es que son muchas cosas. O sea, quedó pendiente lo del nombre, quedó pendiente lo del girira también.

**daniel Mateo ballesteros molina:** Ah, también le metí mano al gira. No sé si le echaste un ojito.

**Carlos Alberto Barriga Gamez:** No, parce, uy, pero reen sí le le hizo a eso porque como usted mandó todo eso con un prom, pues para que incluyera las actividades esas de inicio que eran como de planeación y diseño.

**daniel Mateo ballesteros molina:** Sí, si si quieres en porque ese cronograma se ve tan feo. Sí,

**Carlos Alberto Barriga Gamez:** Eh,

### **00:13:21**

**daniel Mateo ballesteros molina:** es que las primeras tareas son como reuniones, actas, revisiones, ajustes de historias de usuario, el refinamiento del planing póker.

**Carlos Alberto Barriga Gamez:** no re bien. Planning poker. Eso nunca. Bueno, pero planer lo vemos. No es que tod No, pues ya programación.

**daniel Mateo ballesteros molina:** Es que el plan poker es un poco esto que tenemos, que es como, a ver, las tareas puntuales que tenemos son estas, se van a dividir en estos tiempos que están un poco ahí, pero pues tampoco están ahí.

**Carlos Alberto Barriga Gamez:** Pero eso no era como que cada uno daba un número y después se llegaba a un consenso de la dificultad, algo así, ¿no?

**daniel Mateo ballesteros molina:** Sí, por ahí va.

**Carlos Alberto Barriga Gamez:** No, pero re bien parece que esté también esto porque si lo que toca es empezar a asignar las tareas y ponerlo todo como sí, como al par de lo que vamos desarrollando porque si pero re bien que haya quedado también eso porque como usted sí lo mandó así con un prom rápido, usted tiene conectado como o sea tiene conectado el cloud al gira o cómo fue

### **00:14:29** {#00:14:29}

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** o no, claro,

**daniel Mateo ballesteros molina:** lo que pasa es que Gira,

**Carlos Alberto Barriga Gamez:** es que ponerse Acero.

**daniel Mateo ballesteros molina:** gira, lo que se llama Gira, sigo sin saber qué es. Creo que es como la interfaz de ventas de Gira, porque uno no trabaja en Gira, uno trabaja en una cosa que llama Atlantis. Yo hice una carpeta en la carpeta de arquitectura que se llama como no sé qué arquitectura dos.

**Carlos Alberto Barriga Gamez:** No parece.

**daniel Mateo ballesteros molina:** Entregable dos. Estoy hablando paja. A ver, cambiar nombre.

**Carlos Alberto Barriga Gamez:** entregable dos, pero Ah, okay.

**daniel Mateo ballesteros molina:** Sí, sí. No, pero espérame,

**Carlos Alberto Barriga Gamez:** Pero entonces si quiere póngale arquitectura o

**daniel Mateo ballesteros molina:** le cambio la arquitectura el nombre.

**Carlos Alberto Barriga Gamez:** o opción dos arquitectura, algo así. Y todo esto sí, fíjese que me gustaría sí o sí tenerlo estos archivos MD en uno de los repositorios del git, parece porque es más fácil clonarlo y verlos así en porque es que pues vea cómo se ve aquí eso de feo e verlos así en el visual, digamos.

### **00:15:36**

**daniel Mateo ballesteros molina:** Sí, de acuerdo. No sé por qué es que si hay una forma de desarrollo en la que cuando yo los abro si me abren e como el compilado,

**Carlos Alberto Barriga Gamez:** Yo no sé si esto si no,

**daniel Mateo ballesteros molina:** es como una configuración.

**Carlos Alberto Barriga Gamez:** pero de pronto puede ser como este, ¿cómo se llama? El notebook de cómo se llama, de Google, los que son como piter,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** pero colap.

**daniel Mateo ballesteros molina:** colabora Google Collab. Sí, sí. No, pero no. Eh, entonces dejémoslo en los pendientes y nos ordenamos.

**Carlos Alberto Barriga Gamez:** Sí, porque sí siento que quedaría muy bien y además es parte así se arman creo que bueno, las entregas chéveres que de pronto he hecho es un como un repro, o sea, para repos para el código y otros para la documentación e arquitectura.

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** Entonces, vamos a hacerlo aquí, ¿sí o no?

**daniel Mateo ballesteros molina:** Sí. Y supuestamente también creé un documento

### **00:16:41**

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** supuestamente

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** no quiso.

**Carlos Alberto Barriga Gamez:** Entonces estaba embolatado como con eso del nombre, eh, pensando a ver si esa si servía o no, porque

**daniel Mateo ballesteros molina:** Sí, la hexagonal creo que también es otra aproximación que podríamos hacer. porque se reduce o, o sea, aumenta la dificultad de desarrollo, lo hace más difícil, pero eh facilita el despliegue.

**Carlos Alberto Barriga Gamez:** reduce como la ¿Qué? El aumenta la cohesión, reduce como el el acoplamiento.

**daniel Mateo ballesteros molina:** ¿Sabe qué es an?

**Carlos Alberto Barriga Gamez:** Ah, no.

**daniel Mateo ballesteros molina:** como Terraform.

**Carlos Alberto Barriga Gamez:** ¿Qué es? Terraform no es como eso también lo utilizan como para las cosas de CC, ¿no? Creo.

**daniel Mateo ballesteros molina:** Eso es para eso es infraestructura como código. Sí,

**Carlos Alberto Barriga Gamez:** Y lo otro es que ah sí.

**daniel Mateo ballesteros molina:** mit.

**Carlos Alberto Barriga Gamez:** Ah, respecto a lo que usted me decía de Jira, pues que creo que Atlantisa, bueno, eso tiene otro nombre, esa no era como el nombre de la empresa, es que creo que Atlashan,

### **00:18:15**

**daniel Mateo ballesteros molina:** Atlasan. No, no tengo ni idea eso. ¿Qué será?

**Carlos Alberto Barriga Gamez:** pues creo que Atlashan es el nombre de la empresa porque esto es lo mismo que aparece, digamos, para Trello. Yo utilizo a veces como Trello para mí.

**daniel Mateo ballesteros molina:** Ya.

**Carlos Alberto Barriga Gamez:** que Treyo y y Gira es de pues es de la misma empresa. Eh, bueno, y eso de qué quería decir con eso

**daniel Mateo ballesteros molina:** Eh, se me escucha. Ah, marica, te quité la compartida de pantalla, disculpa, me conecté desde el PC.

**Carlos Alberto Barriga Gamez:** igual yo dejé de compartir para que si quiere comparta o no

**daniel Mateo ballesteros molina:** Ah, sí, sí,

**Carlos Alberto Barriga Gamez:** sé.

**daniel Mateo ballesteros molina:** sí, sí. Si quieres hablemos rápidamente qué fue lo que hice. Ah, y y para que estemos como un poco en la misma página. Entonces, uy, se me puso lento, pero lento. Uh, me quedé sin pi.

### **00:19:09** {#00:19:09}

**Carlos Alberto Barriga Gamez:** Parece a mí sí me incomoda un montón tener así tantas ventanas abiertas.

**daniel Mateo ballesteros molina:** Pero yo pagué un computador completo. Voy a usar un computador. No, cree los 14 microservicios,

**Carlos Alberto Barriga Gamez:** O sea,

**daniel Mateo ballesteros molina:** los 14 repositorios.

**Carlos Alberto Barriga Gamez:** en el buscador me refiero.

**daniel Mateo ballesteros molina:** Sí, sí. Pero ah es que a mí me da como tanta c\*\*\*\*\* cerrar cosas.

**Carlos Alberto Barriga Gamez:** Es que a mí sí me incomoda mucho, o sea, no estoy tranquilo. Al menos yo para trabajar si no no puedo. me me decía,

**daniel Mateo ballesteros molina:** No estoy compartiendo, ¿cierto?

**Carlos Alberto Barriga Gamez:** eh, sí está compartiendo, pero habla del meet, o sea, si quiero un tab, un control tab o algo y

**daniel Mateo ballesteros molina:** Sí, es que en teoría ya no estoy ahí. Esto es anciible rep.

**Carlos Alberto Barriga Gamez:** ya se salió. Si, ya,

**daniel Mateo ballesteros molina:** Ah, ya murió.

### **00:20:10**

**Carlos Alberto Barriga Gamez:** si ya se salió. Solamente lo estoy escuchando a usted. Eh,

**daniel Mateo ballesteros molina:** Vaya,

**Carlos Alberto Barriga Gamez:** solamente estamos dos personas en la reunión. Creo que su se salió de su computador.

**daniel Mateo ballesteros molina:** sí, creo. Bueno, entonces cree los 14 repositorios. Cree un repositorio que se llama Ansible y cree un repositorio para Fronen que está en Angular. Ah,

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** hay un servicio que está en Typescript, que es para la analítica de datos, creo, porque Typescript es la putería en ese en ese ambiente que está con Nextjs.

**Carlos Alberto Barriga Gamez:** ¿Para qué necesitamos analítica de datos?

**daniel Mateo ballesteros molina:** Es para la el gestor de lo para todo el tema de

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** auditoría.

**Carlos Alberto Barriga Gamez:** Como para recortar los, o sea, si yo necesito eh la auditoría de de mi, no sé, de un usuario X, es como para sacarl completo de muchos usuarios, como lo que vamos hablado, creo.

### **00:21:11**

**Carlos Alberto Barriga Gamez:** No sé.

**daniel Mateo ballesteros molina:** Exacto.

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** Lo que pasa es que uno puede hacer preguntas muy raras, como por ejemplo, e, ¿cuánta gente, mujer e entre las 10 y 11 de la noche

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** eh venden sus acciones en mercados extranjeros, cosas así? Son como preguntas demasiado específicas que uno no, o sea, es imposible tipificar todo lo que pasa en el sistema. Es como durísimo. Para eso lo que se hace es que los logs guardan todo. Guardan el perfil, guardan el usuario, guardan qué hizo, que no hizo, ta ta ta. Y luego una analítica de datos e evalúa los logs y responde a esa pregunta. M.

**Carlos Alberto Barriga Gamez:** Okay. Sí, comprendo. Posibles arquitecturas, posibles alternativas, arquitecturas. Listo. Bueno, a ver. Eh, ah, listo. Entonces, me está diciendo que puso eso de ansiol.

### **00:22:23** {#00:22:23}

**Carlos Alberto Barriga Gamez:** Si estoy viendo aquí los pues todos los microservicios. Bueno, las qué los repos.

**daniel Mateo ballesteros molina:** Sí. Y cada uno se encuentran con despliegue automático.

**Carlos Alberto Barriga Gamez:** S Claud bárbaro.

**daniel Mateo ballesteros molina:** A que vea, viejo. Es la putería. Lo amo.

**Carlos Alberto Barriga Gamez:** Dani Mati and Cloud hecho por Dani Mati Cloud. No es que si es muy bravo de verdad porque es

**daniel Mateo ballesteros molina:** Es muy teso. Mm.

**Carlos Alberto Barriga Gamez:** que hasta creo que le hizo como los contratos, ¿cierto?

**daniel Mateo ballesteros molina:** No, los contratos no,

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** más o menos le quedó grande, o sea, si se lo puede haber pedido, Pero yo, pero

**daniel Mateo ballesteros molina:** Sí, creo que no no valía la pena en el alcance, o sea, que que los contratos podemos empezar a darnos en la ja para la otra semana, entonces no era tan necesario.

**Carlos Alberto Barriga Gamez:** Listo. Entonces tiene eso.

### **00:23:38** {#00:23:38}

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** y Anvol tiene esta cosa que está como interesante que es infraestructura como código. Entonces, en principio, uno debería entrar al servidor y decirle como, "A ver, instancia, una base de datos de Postgress, instancia, una base de datos de mongo, instancia, una base de datos de no sé qué." Ah, en lugar de eso, uno conecta Ansible con el servidor y permite que uno lo pueda hacer desde código. Y dentro de roles está la carpeta de databases, bases de datos, donde están pues todas las e las bases de datos de los 14 microservicios,

**Carlos Alberto Barriga Gamez:** Re

**daniel Mateo ballesteros molina:** que es como la base de datos uno en el 5432, la base de datos 3 que es Mongo, la cuatro que creo que es Redis y la cinco eh creo que es e Elastic Search, creo yo. Estas son las bases de datos de Postgress, estas son las de Mongo, estas son las de redis y ya. Y así de fácil se configura. Luego de que uno configura los defaults, configura las tareas puntuales que son como instale Postgress, instale mongo, instale no sé qué, instale si sé cuántas.

### **00:24:56** {#00:24:56}

**daniel Mateo ballesteros molina:** Todo esto con una cosa que se llama inhysical para las bases de datos. Todo esto corre en local host. Entonces, pues bueno, eso ah allá en el servidor, o sea, que eso no está expuesto a internet, ¿sí? Y esto lo que hace es que lee los secretos, valida las entradas y demás, ¿no? Hm. Y luego están los templates de los Docker Compose, de los e para que levante las bases de datos. En realidad solo levantó tres bases de datos, una de Postgress, una de Mongo, una de Race.

**Carlos Alberto Barriga Gamez:** Pero ya como, o sea, tienen alguna de los repos una estructura ura como mínima de base de datos. Es que no no veo,

**daniel Mateo ballesteros molina:** No están vacíos. O sea, lo que está en, permítame, chismoso.

**Carlos Alberto Barriga Gamez:** o sea, ¿qué levantó?

**daniel Mateo ballesteros molina:** Lo que las instancias, las instancias y las conexiones.

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** Lo que está en Python está en Jango.

### **00:25:58**

**daniel Mateo ballesteros molina:** Entonces, JJango necesita una migración inicial, que es como usuario, seguridad, migraciones. Eh, creo que no se han hecho. Y lo que está en Java está en Spring, que también necesita una migración inicial. Creo que esas están hechas. Y Race es más para sincronizar cosas con RAM. Y ya ahí está todo. Son como todos los repositorios que hay.

**Carlos Alberto Barriga Gamez:** De verdad que si uno es franco, o sea, aquí el tema se el enfoque es en diseñar chimba y en diseñar como una buena solución porque bueno, al menos teniendo una buena idea, ¿no? que, o sea, digamos todo este código armar todos esos repositorios con todo eso sí cuesta mucho tiempo, Pero

**daniel Mateo ballesteros molina:** Sí, remamerto, pero ano lo que nos permite es tener la arquitectura como código y saber que la arquitectura que propusimos efectivamente es la que está en el servidor y no una cosa que se fue modificando en la medida en la que era necesario.

**Carlos Alberto Barriga Gamez:** Okay.

### **00:26:59** {#00:26:59}

**daniel Mateo ballesteros molina:** Y luego ansible eh se conecta a Infical, que es una un gestor de contraseñas que guarda las claves. Son todas las guardes las claves de las bases de datos.

**Carlos Alberto Barriga Gamez:** Las de las bases. Sí. Ok.

**daniel Mateo ballesteros molina:** Mm. Entonces uno puede, yo por ejemplo pude portear en el puerto 5433 e la base de datos, como esto se corre del 5432 dentro del servidor. Desde mi PC lo corro en el 5433 y eso me permite, particularmente lento porque estoy porteando una un puerto, eh ver todas las bases de datos que existen, que son las de alertas, asesoramiento, cumplimiento, ejecución, identidad, mercado. Y aquí uno puede hacerle monitorear las bases de datos, que ya cada microservicio está conectado su base de datos.

**Carlos Alberto Barriga Gamez:** Okay. Sí,

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** pero no hay como todavía un esquema de las bases,

**daniel Mateo ballesteros molina:** es no esas bases de datos están vacías.

**Carlos Alberto Barriga Gamez:** ¿no?

### **00:28:06**

**daniel Mateo ballesteros molina:** Tiene más que ver con que con que los aplicativos arranquen más que con que hagan algo. Y ya eso fue lo que hice. Creé repositorios, creé contraseñas y creé eh el ano el que me permite tener toda la arquitectura del sistema en código. Hm. Aquí en los roles está como las diferentes características, los eh runners de GitHub, eh los diferentes dockers, el tema de seguridad, bases de datos y ya. Y eso.

**Carlos Alberto Barriga Gamez:** breves, ¿no? Rebién, pues ya es una estructura básica, o sea, lo que más me refiero es que el cambiar de lenguaje y hacer Sí. Cambiar de lenguaje de uno a otro para cada microservicio. Así es. Pues muy complejo así, sin una, o sea, el enfoque sí es el diseño y buena, buena.

**daniel Mateo ballesteros molina:** De acuerdo.

**Carlos Alberto Barriga Gamez:** Bien, entonces que empezamos con

**daniel Mateo ballesteros molina:** Sí, abramos el de Word y empecemos a hacer lo que decía un poco que era como identifiquemos la lista de problemas, la lista de soluciones que tengamos sobre la mesa y e y ya y empecemos a jugar un poco.

### **00:29:34** {#00:29:34}

**Carlos Alberto Barriga Gamez:** breves y teniendo en cuenta eh que pues nos toca lo que le comenté, o sea, sería lastimación tanto para la arquitectura buena como para eso sí sería solamente funcional como para la las otras

**daniel Mateo ballesteros molina:** como para

**Carlos Alberto Barriga Gamez:** Más.

**daniel Mateo ballesteros molina:** lista de problemas. Autenticación. Ah, notificaciones, eh, SMS, WhatsApp y correo y conexión con la alpaca.

**Carlos Alberto Barriga Gamez:** De pronto los cambios como en tipo real puede ser un poco

**daniel Mateo ballesteros molina:** Eh, sí,

**Carlos Alberto Barriga Gamez:** que es es como que derivado un poco de alpaga, creo yo. Sí, de acuerdo.

**daniel Mateo ballesteros molina:** ya, ya. Ideal para acá también estaría como compra y venta de acciones, bueno, todo lo que es gestión de la API, ¿no? Y qué más tiene a grueso modo, ese es el aplicativo, ¿no? ¿Qué más debe tener?

**Carlos Alberto Barriga Gamez:** M,

**daniel Mateo ballesteros molina:** Tolerancia fallo.

**Carlos Alberto Barriga Gamez:** pues notificaciones tenemos, o sea, también el hecho de notificar cuando llega a cierto precio o esas cosas como ah, también no sé si podría estar el hecho de de lo del del que invertía por él, al que contrataba.

### **00:31:24**

**daniel Mateo ballesteros molina:** Mhm. Ya, ¿sí o no?

**Carlos Alberto Barriga Gamez:** Me parece que sí, parce. Y pues eso sí, no me acuerdo cómo se llamaba, cómo era el rol del si es que teníamos problema con eso, el rol de la persona con la que la que invertía por él, a la que contrataba, que era como un el comisionista,

**daniel Mateo ballesteros molina:** el comisionista.

**Carlos Alberto Barriga Gamez:** si era asíendo el documento.

**daniel Mateo ballesteros molina:** Ya,

**Carlos Alberto Barriga Gamez:** Creería que ya sí.

**daniel Mateo ballesteros molina:** y eso serían los frentes que toca cubrir en el fondo, ¿no? ¿Qué va a preguntar un amigo mío? Me volví a quedar sin PC. Qué chistoso de compartir pantalla no es lo mío.

**Carlos Alberto Barriga Gamez:** Pero y tiene abiertas muchas cosas, o sea, como otras cosas que le costuman harto recursos.

**daniel Mateo ballesteros molina:** Es que fue fue muy chistoso. Alguna vez quería jugar Minecraft en este PC. Este PC es bien malito.

### **00:33:37**

**daniel Mateo ballesteros molina:** Entonces Minecraft es Java. Y lo que hice fue que me metí al kernel del computador al al round roing que gestiona el sistema operativo y le dije que si encontraba algo de Java lo priorizara sobre el resto de del resto de aplicaciones. Así que Minecraft lo corre una belleza, déjeme decirle el resto de aplicación.

**Carlos Alberto Barriga Gamez:** y no Kernel Panic,

**daniel Mateo ballesteros molina:** Uy, cada 5 minutos. Pero esa es la vida diaria de de tener Linux.

**Carlos Alberto Barriga Gamez:** pero bueno, eso depende, ¿no? O sea, es que si es el problema de uno tener como de ponerse a tocar vainas que de pronto sí uno no mina,

**daniel Mateo ballesteros molina:** Sí, es muy divertido.

**Carlos Alberto Barriga Gamez:** pero en cuanto a recursos el computador,

**daniel Mateo ballesteros molina:** Entonces,

**Carlos Alberto Barriga Gamez:** ¿qué tal? O sea, RAM y eso

**daniel Mateo ballesteros molina:** 16 de RAM, de almacenamiento y cinco de octava, creo.

**Carlos Alberto Barriga Gamez:** pues sí,

**daniel Mateo ballesteros molina:** Novena

### **00:34:38**

**Carlos Alberto Barriga Gamez:** ni tan mal. O sea, el tema es que la optimización de

**daniel Mateo ballesteros molina:** del Java Totio.

**Carlos Alberto Barriga Gamez:** de Sí.

**daniel Mateo ballesteros molina:** Sí, pero aparte no sé, es que fue un poco chistoso porque yo corro Docker en este PC y no ya está ahí llega mi PC. y PC no aguanta Docker, lo cual es muy

**Carlos Alberto Barriga Gamez:** No es que si siempre consume, ¿no? y pues más con su con su configuración y no ha buscado la forma para arreglar eso o quiere seguirlo teniendo así.

**daniel Mateo ballesteros molina:** lo que es que me queda muy poco tiempo para jugar. Ah, y lleva así un tiempo importante. Entonces,

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** devolver el la configuración como que eh me hace sentir que que voy a destinar aún menos tiempo para jugar y y no quiero creer eso. O sea, si en definitiva no pued pasan semanas que no juego, pero el tener la configuración del PC así me hace creer que es un placeo.

### **00:36:07** {#00:36:07}

**Carlos Alberto Barriga Gamez:** Comprendo. Rec. H.

**daniel Mateo ballesteros molina:** ¿Por

**Carlos Alberto Barriga Gamez:** Y esa otra opción que me dio la no me gustó casi lo de como arquitectura monolítica modular compartición por dominios.

**daniel Mateo ballesteros molina:** qué?

**Carlos Alberto Barriga Gamez:** Pero es que es que eso es como algo general, o sea, digamos en el libro esa era la aú una perspectiva, no era una clasificación, digamos que por dominios, cómo era por dominios y por otra cosa. Y dentro de dominios estaban algunas de las arquitecturas, digamos, estaba la de Microkernel y así y

**daniel Mateo ballesteros molina:** No, o sea,

**Carlos Alberto Barriga Gamez:** monolítico y la otra era como distribuidas también.

**daniel Mateo ballesteros molina:** Mm.

**Carlos Alberto Barriga Gamez:** Estaba eras digamos distribuidas estaba microservicios, mientras que monolítico estaba microfernel, por ejemplo.

**daniel Mateo ballesteros molina:** Que monolítico estaba microkernel.

**Carlos Alberto Barriga Gamez:** O sea, dentro de monolítico estaban ciertas arquitecturas, digamos, sí me acuerdo muy bien, digamos, de monolítico estaba Microkernel y en distribuías sí estaba la otra.

**daniel Mateo ballesteros molina:** Pero ojo, porque monolítico, capas, capas, por ejemplo, también es monolítico.

### **00:37:51**

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** Sí, claro. Hexagonal también es monolítico. Sí,

**Carlos Alberto Barriga Gamez:** mientras que ya microservicio ser distribuido.

**daniel Mateo ballesteros molina:** lo que pasa que Exacto.

**Carlos Alberto Barriga Gamez:** No me acuerdo cuál otro estado de distribuida en ese libro. Igual lo de partición por dominios y por yo no sé si como técnicas, no sé.

**daniel Mateo ballesteros molina:** Es que dominio son frentes de cómo concibir los problemas, o sea, son estos problemas se resuelven así y asá. No, no, no,

**Carlos Alberto Barriga Gamez:** Yo era creo que era como algo así como que el dominio,

**daniel Mateo ballesteros molina:** no.

**Carlos Alberto Barriga Gamez:** o sea, yo podía partirlo de dos formas o o atravesando, digamos, no sé, eh yo tengo esta aplicación y yo quiero eh un equipo eh de desarrolladores que trabaje tanto en el frontend como el backend y la base de datos para la parte del del usuario, de la gestión del usuario y otro que trabaje para las

**daniel Mateo ballesteros molina:** dominio y componente.

### **00:38:52**

**Carlos Alberto Barriga Gamez:** inversiones y los componentes era lo otro Ik Kom.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** componentes y ya era dividido así, eh, fronten, backen, así,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** o sea, el dominio era como por el dominio de, ¿cómo se llama? Como dominio del del negocio, ¿sí? Entonces, el negocio tiene diferentes como subdominios, no sé lo que le digo, la gestión del usuario, la parte de inversiones, la parte de X, así, pero bueno, en fin. Es que lo que me está diciendo es no pues bueno, empezando de esa forma la no me está diciendo nada porque no me he especificado una así como qué sé yo, hexagonal o microférico, sino una arquitectura monolítica. Me sirve esoir por complejidad. capa sería una terrible opción, ¿no?

**daniel Mateo ballesteros molina:** capas. Sí, a mí no me mata.

**Carlos Alberto Barriga Gamez:** pues para este problema, o sea, Ah.

**daniel Mateo ballesteros molina:** O sea, sí, sí, de acuerdo, de acuerdo, porque aquí lo importante no es la información, la información es relativamente pública.

### **00:40:19** {#00:40:19}

**Carlos Alberto Barriga Gamez:** H. Sigue su computador Pailas.

**daniel Mateo ballesteros molina:** Eh, no, ya ya estoy, ya estoy, ya estoy, ya estoy, ya estoy, ya estoy. Lo que no es que no le he preguntado a

**Carlos Alberto Barriga Gamez:** hablando de lo micrernel también. Parecía interesante como pues se podía mencionar algún lado o probarlo si da el tiempo. Yo sé que no se van a integrar otros brokers, se llaman como alpaca, pero podría hacerse como, no sé, pruebas, o sea, como si como un tipo de pruebas en código de que ese otro point

**daniel Mateo ballesteros molina:** Sistema de escalamiento.

**Carlos Alberto Barriga Gamez:** funciona, de que simplemente de pronto más que nada es como el esa funcionalidad de microcnel de que yo le puedo añadir un un componente más, o sea, conectarle algo más y va a funcionar.

**daniel Mateo ballesteros molina:** Ya,

**Carlos Alberto Barriga Gamez:** O sea,

**daniel Mateo ballesteros molina:** de acuerdo.

**Carlos Alberto Barriga Gamez:** que sí que que digamos si yo si en un futuro se le quieren agregar otra por eh no sé, por el tema de tener un mayor alcance, pues se va a poder hacer ese gráfico de hexagonal es rerraro.

### **00:42:59** {#00:42:59}

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** Yo pensaba como otra cosa, como algo parecía como a a microkerner.

**daniel Mateo ballesteros molina:** No, eso es de hecho eh Springboot funciona en default por hexagonal, que es como es que es muy difícil, es como separar las reglas de negocio con con toda la información. Entonces, uno tiene como todo lo que es SQL, todo lo que es como comunicaciones entre diferentes servicios, em todo el sistema de encolamiento y ya pues eso, pero en general es como muy chévere.

**Carlos Alberto Barriga Gamez:** A ver, adaptadores. Si es que dice que también conocía como patrón de puertos y adaptadores, pero el diagrama solamente me muestra como un hexágono.

**daniel Mateo ballesteros molina:** Bien chistoso.

**Carlos Alberto Barriga Gamez:** Pues se parece, me acuerdo es como, no sé si ustedes fueron quiénes, los que explicaron eso. Alguien explicó capas y por dentro estaba, no sé si era si era capas o no, que una arquitectura limpia creo que se llamaba, algo así. y que tenía así como forma de cebolla.

### **00:44:36**

**daniel Mateo ballesteros molina:** Architecturm. Sí, que sí, ese era capas. Ese lo explicó el grupo de Yam, creo. Ah, no, ya me explico eventos, pero sií, o sea, básicamente ente eh el hexagonal es que e hay dos cosas importantes, el cómo se expone la IPI y el cómo funciona la IPI. En el cómo funciona la IPI están cosas como eh su estructura de bases de datos, que es lo que se considera que son las entidades, todo lo que son repositorios, que es el cómo manejas la persistencia, todo el sistema de e, ¿cómo llama? reglas de negocio, que son los servicios, que son funciones que consultan a la base de datos y hacen cosas. Todo eso es el cómo funciona la aplicación, pero el cómo se expone la aplicación, la aplicación solo tiene las seis salidas clásicas que son pues pues esas de la arquitectura, HTTP, Resapi, SMTP, SQL y el broker. Hm. Pero tiene que ver con eh que la arquitectura se construye pensando en que solo se exponen cinco eh cinco o seis elementos y todo el resto es como arquitectura interna a la que el resto de del aplicativo no le debe interesar.

### **00:46:06**

**Carlos Alberto Barriga Gamez:** Por ejemplo, yo nunca había visto, nunca la había tratado antes, la verdad, o sea, no pasas por ahí.

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** O sea,

**daniel Mateo ballesteros molina:** es que ese es un que

**Carlos Alberto Barriga Gamez:** ¿qué me decía?

**daniel Mateo ballesteros molina:** es como muy intermedio entre microservicios y y monolítico. Es como el perfecto intermedio porque o uno se queda en monolítico o uno salta a microservicios, pero es raro que uno se quede como con un hexagonal. O sea, en realidad no es raro. todo el tiempo se está usando en arquitecturas reales, pero

**Carlos Alberto Barriga Gamez:** Me da risa porque tengo abierto el, o sea, recibiendo la imagen de la arquitectura exagonal y era lo que decía exactamente e cinco imágenes al lado, me parece la arquitectura limpia.

**daniel Mateo ballesteros molina:** la clean arquitectur

**Carlos Alberto Barriga Gamez:** Sí, que tampoco había visto antes, o sea,

**daniel Mateo ballesteros molina:** Hm.

**Carlos Alberto Barriga Gamez:** sí, ¿verdad? Bueno, no no no estuve muy de acuerdo así como que presentar temas tan así como las arquitecturas expuestas por estudiantes, pero en fin.

### **00:47:33** {#00:47:33}

**daniel Mateo ballesteros molina:** Sí, yo sí creo que el man fue el que debe haber expuesto eso. Eso y lo de las lo de las metodologías. tenía un plus importante que el man lo explicara.

**Carlos Alberto Barriga Gamez:** pues algo tan denso, o sea, como tan central en la materia o sí, o sea, exposiciones como más sí que no fueran Yeah. y componente central, pero hasta las metodologías de pronto sí, pero las arquitecturas

**daniel Mateo ballesteros molina:** Entonces este man a mí me dijo prentes que deberíamos tener presentes para para construir la arquitectura, todo el sistema de autenticación, todo el sistema de notificaciones, todo el sistema de integración con alpaca, todo el sistema de emparejamiento entre inversionistas y comisionistas, todo el sistema de gestión de órdenes de compra, que eso es algo que tenemos que tener nosotros en cuenta, que es, por ejemplo, eso es seguir vendiendo y dejar de vender bajo situaciones concretas.

**Carlos Alberto Barriga Gamez:** la voy a añadir ahí en

**daniel Mateo ballesteros molina:** Prevención de órdenes duplicadas,

**Carlos Alberto Barriga Gamez:** el

**daniel Mateo ballesteros molina:** manejo de operaciones simultáneas en varias cuentas.

### **00:48:52** {#00:48:52}

**daniel Mateo ballesteros molina:** Sí, esto es importante, eso de que nosotros tengamos nuestros fondos y

**Carlos Alberto Barriga Gamez:** varias cuentas. Ya añadí la lo de ejercición de de órdenes de compra. Eso era para qué, ección de órdenes de compra era para eh de los límites, puntos límites, ¿no? O sea, como Hm.

**daniel Mateo ballesteros molina:** Sí, pero también esto que tengamos como un fondo de dinero mm y todo lo que eso implica, ¿no? Como asegurarnos de no vender más de lo que tiene el usuario.

**Carlos Alberto Barriga Gamez:** Okay. Sí, que tenga el saldo necesario parado. No.

**daniel Mateo ballesteros molina:** ¡Epa\! que le entre la plata donde es. Ah, gestión de información bursátil en tiempo real. Sí. Gestión de mercados internacionales, horarios de apertura y cierre y toda la situación festivos y extraordinarios. M gestión de comisiones y todo el tema de auditoría, que es importante, todo el tema de la escalabilidad, disponibilidad, suscripciones y pagos.

### **00:50:52** {#00:50:52}

**daniel Mateo ballesteros molina:** Y ya yo creo que esos son los frentes que tenemos, reportes y analítica. tic. Ah.

**Carlos Alberto Barriga Gamez:** Veas, es otra cosa, digamos, hay dos tipos diferentes, microservicios y arquitectura basada en servicios. Yo me acuerdo que en el examen en muchas partes, o sea, digamos el libro no decía nada de arquitectura, basada en servicios y el examen tenía cosas de arquitectura de esa.

**daniel Mateo ballesteros molina:** Si el sao

**Carlos Alberto Barriga Gamez:** Sí. Ni idea. O sea, podía hacer que algunas respuestas fueran esa, pero pues no aparecía en el libro.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** Digamos funciones de una se organiza como servicios independientes reutilizables que se

**daniel Mateo ballesteros molina:** Qué horror.

**Carlos Alberto Barriga Gamez:** comunican entre sí a través de una red. ¿Qué tal es eso? Servirá.

**daniel Mateo ballesteros molina:** So. Es que yo no veo los dominios claramente divididos. ¿Tú los ves divididos? ¿Cómo lo ves? ¿Cómo lo visualizas?

### **00:52:07** {#00:52:07}

**Carlos Alberto Barriga Gamez:** D el sistema en pocos servicios relativamente grandes en lugar de crear un microservicio por cada funcionalidad. En la aplicación sería un servicio de negociación y portafolio, otro de usuarios y seguridad y otro de mercado y notificaciones según la necesidad de despliegue

**daniel Mateo ballesteros molina:** Lo que pasa es que el SOA se piensa e orientado a la gente, o sea, el comisionista va a tener un servicio que sea comisionista, el accionista va a tener un servicio que sea accionista, el auditor va a tener un servicio que sea auditor, el microservicio va orientado a a componentes de dominio, ¿no?

**Carlos Alberto Barriga Gamez:** He.

**daniel Mateo ballesteros molina:** Entonces, notificaciones, todos los actores van a usar notificaciones, por eso es más intercambiable cuando uno hace microservicios. Luego, o sea, por ejemplo, en la empresa ya no eh uno ya no hace un módulo de envío de correos, uno consume el módulo de correos que ya existe. Si uno necesita algo de facturación, pues no creas algo de facturación desde cero, sino que consumes el que ya existe.

### **00:53:28**

**daniel Mateo ballesteros molina:** Esa es como la lógica de de los microservicios. La de los servicios es orientado a que hay un aplicativo completo de auditoría, hay un aplicativo completo de accionistas, de facturación, de cosa que sí puede ser.

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** Ese es otro frente de trabajo que podríamos tomar.

**Carlos Alberto Barriga Gamez:** Servicios.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** Okay, está interesante, pues, o sea, es que está es de las opciones que que me das la idea. Eh, habla de capas,

**daniel Mateo ballesteros molina:** Listo.

**Carlos Alberto Barriga Gamez:** pero es capas es muy muy raro ahí, o sea,

**daniel Mateo ballesteros molina:** Yo yo no veo capas.

**Carlos Alberto Barriga Gamez:** si es que no dice que a ver, Angular como presentación Springbot para reglas de solamente le mandé el documento del del que hizo Elio.

**daniel Mateo ballesteros molina:** Hm.

**Carlos Alberto Barriga Gamez:** Ángula con presentaciones, printbook para reglas negocio, posgress para los datos e integración externa de la capa de infraestructura está rerrara. Pues es que sería serían como muchos componentes en en cada capa, o sea, sería como tener dentro de las capas los servicios, o sea, sería sí para que porque no es una sola cosa que que hace la aplicación, o sea, no son solamente inventarios, por ejemplo.

### **00:55:04** {#00:55:04}

**daniel Mateo ballesteros molina:** Mm. Ya. Entonces, ¿qué alternativas tenemos? Definimos en monolitos el hexagonal o clean, eh, orientado a servicios. Creo que monolitos no es mala alternativa, creo yo.

**Carlos Alberto Barriga Gamez:** La clinxagonal es lo mismo porque o sea No,

**daniel Mateo ballesteros molina:** No, no, porque cuando me comentaste me dijiste que lo botaba, vamosos como similar, o sea, ¿Qué?

**Carlos Alberto Barriga Gamez:** o sea, lo busqué en internet y y es que vi el de grama muy parecido, pero es que igual la clean es como no no hexagonal. Es que la clín es como diferente, eh soa eh, ¿qué otra microservicios? pasar el servicio. Sí, la otra los está orientada a eventos y orientada a servicios, perdón, microservicios. Esa sería de pronto la otra opción, o sea, únicamente a una cosa, o sea, como microservicios, porque ya ellos van a hacer eventos.

**daniel Mateo ballesteros molina:** A a mí con esto que me estabas comentando de monolítico, porque yo sí lo veo, yo veo tres monolitos, como uno síncrono, uno asíncrono, dos incluso.

### **00:56:48** {#00:56:48}

**daniel Mateo ballesteros molina:** Y el monolito síncrono se encarga de todo, de usuarios, compras, integraciones. Y el asíncro nos encarga de notificaciones, correos, e pagos y gestión monetaria.

**Carlos Alberto Barriga Gamez:** Ahí el tema es pues monolítico es como un nombre muy grande, ¿no? O sea,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** sí, o sea, hexagonal ya es algo específico. Monolito puede ser un hexagonal como puede ser un un capas. Eh, síncrono.

**daniel Mateo ballesteros molina:** Porque si votamos un hexagonal,

**Carlos Alberto Barriga Gamez:** Synchrono.

**daniel Mateo ballesteros molina:** ya yo votaría esto así y luego hablaría del monolítico sin eh monolítico sincrónico, que podría ser hexagonal. Ah, bueno, el monolito hexagonal que entonces tiene seis salidas, que es como eh SMTP, que es todo lo del correos. Podemos dejar notificaciones, http resto, cu. ¿Cuál me hace falta?

**Carlos Alberto Barriga Gamez:** Ya veo el diagrama. Esos se tienen HTTP, rest, SMTP, sequel y el Message Broker.

**daniel Mateo ballesteros molina:** Este es Rabit MQ o o en colador, No, porque esta es una arquitectura más fácil.

### **00:58:50** {#00:58:50}

**daniel Mateo ballesteros molina:** SQL RS HTTP correos. Entonces, y esta puede ser una alternativa, ¿no? Entonces,

**Carlos Alberto Barriga Gamez:** Sí, se tiene la ventaja de que tiene como esos como en points como los puertos tenemos el tema es que hay un un núcleo central, o sea, en ese diagrama hay un núcleo central que contiene la lógica pura. La aplicación orquestra los casos de uso del sistema,

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** por ejemplo, registrar, procesar pago y los puertos son interfaces que definen cómo se comunica el núcleo. Yeah. con el exterior. Pues esa está interesante. Adaptadores son implementaciones concretas que conectan el mundo exterior con los puertos. Vea, fíj hasta este momento es que veo hexagonal, o sea, verdad que uno sí lo forman.

**daniel Mateo ballesteros molina:** Sí, veo. Concha de su madre.

**Carlos Alberto Barriga Gamez:** Yo creo que esa sí puede ser una muy fuerte, o sea,

**daniel Mateo ballesteros molina:** Votamos por monolito hexagonal.

### **01:00:49** {#01:00:49}

**Carlos Alberto Barriga Gamez:** sí me parece interesante como para hacer algo. Ahí tendríamos de pronto la ventaja de explicarle que no va a ser pues nada escalable y por ende microservicios. Es que mi idea también sería un poco como darle una muy buena valoración intencionalmente, o sea, como que sea una muy buena opción microservicios para que pues no pueda votar por las otras

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** porque y que es un proceso pues creo que un poco innecesario por lo que le decía, o sea,

**daniel Mateo ballesteros molina:** Sí, estamos totalmente de acuerdo.

**Carlos Alberto Barriga Gamez:** Aunque es chévere para pensar en otras cosas, ¿no? Pero pues

**daniel Mateo ballesteros molina:** Sí, porque sabes que tenía un problema con que no era capaz de dimensionar otra solución al mismo problema y ya como que está más

**Carlos Alberto Barriga Gamez:** a mí más que nada de pronto era por el desconocimiento y por ejemplo en esa hexagonal yo la sentía, o sea, la reconocía un poco más parecida a a capas, por ende parecía No.

**daniel Mateo ballesteros molina:** Bueno, ese diagrama me lo pasó GPT.

### **01:02:08** {#01:02:08}

**daniel Mateo ballesteros molina:** Entonces habla de cuatro actores, administrador, inversionista, comisionista y auditor. H toda la capa de presentación, me imagino que sería pues algún framework de fronten, no sé, el acceso a la seguridad que lo haríamos con Apirres y con JWT, pues ahí tampoco tenemos mucho de qué hablar. multifactor de autenticación y el núcleo de el núcleo hexagonal, ¿no? Hm. que tiene, o sea, la diferencia, estaba leyendo, la diferencia entre el hexagonal y el clean es que ambos son frentes diferentes,

**Carlos Alberto Barriga Gamez:** Listo.

**daniel Mateo ballesteros molina:** o sea, ambos piensan problemas diferentes. El hexagonal se piensa en de dónde vienen las salidas, de dónde vienen las interacciones, qué voy a exponer. Ah, y eso pues va a venir en un formato y luego va a tener una serie de adaptadores que se conecten a mis lógicas de negocio. Y el clean architecture habla de los adaptadores y la lógica de negocio, no tanto de las salidas. Entonces, está hablando que hay como una capa central de entidades, una capa central de lógicas de negocio, servicios, eh funciones muy puntuales para eso.

### **01:03:19**

**daniel Mateo ballesteros molina:** Hm. Entonces que no no es que sean opuestos, no es que sean lo mismo, sino que responden preguntas diferentes. El hexagonal dice cuáles son las salidas de la aplicación y el clean lo que dice es como cuáles son los componentes de la aplicación, cómo debe estar estructurado.

**Carlos Alberto Barriga Gamez:** También veo que elxagonal dice que las dependencias siempre apuntan hacia adentro. La infraestructura conocida de la aplicación y el dominio. La aplicación conoce al dominio, pero ignora la bueno, infraestructura realmente independiente y no conoce a nadie. Sí. Y el tema está en el hecho de sus adaptadores porque espera a ver la cliente eh ah el tema es que sí ese diagrama raro. Bueno, porque veo al final que aparecen como las cinco eh como los las cinco cositas. Eh, los cinco adaptadores, si es que son puertos, lo que sea. Y tenemos un accuridad. Okay. Exagonal.

**daniel Mateo ballesteros molina:** que se levantan el broker y el broker levanta de vuelta hacia el worker de eventos de salida de entrada.

### **01:05:03** {#01:05:03}

**daniel Mateo ballesteros molina:** Sí, sí, sí, sí, sí, sí. Esta, de hecho, también es una arquitectura como muy fácil de desarrollar.

**Carlos Alberto Barriga Gamez:** Pues más que fácil, porque no no es fácil, siento yo, o sea, sino pues ayuda mucho para que sea muy modular, como muy desacoplada.

**daniel Mateo ballesteros molina:** No, al contrario, esta es como muy acoplada, ¿no? O sea, aquí te falla postgres y se chingó todo, te falla la gestión de portafolios y se chingó todo. Esto es como un bloque.

**Carlos Alberto Barriga Gamez:** Pero pero tenemos pero digamos la persistencia la tenemos, o sea, tenemos diferentes adaptadores y se dirige ahí abajo. Bueno, no sé, aquí el problema porque en teoría será lo que se quiere solucionar, ¿no? con ese con ese hexágón. uno de de seis cositas que de la de los seis eh adaptadores. Hm. Pues me parece bastante modular, o sea,

**daniel Mateo ballesteros molina:** como con problemas separados, como que los problemas no se juntan entre ellos.

### **01:06:17**

**Carlos Alberto Barriga Gamez:** sí, como podría ser, digamos, algo en capas.

**daniel Mateo ballesteros molina:** Claro.

**Carlos Alberto Barriga Gamez:** seg

**daniel Mateo ballesteros molina:** Entonces la hexagon diagonal es dominio que es núcleo, aplicación que son casos de uso que meo que son servicios, puertos de entrada son las interfaces y contratos que define REST, adaptadores de entrada que son, no sé qué es, implementaciones concretas que hablan con los puertos de entrada, un controlador de Springboot con Router Express. Mm. Entiendo que es pasar de http al al a objetos Jason en Python. Puertos de salida,

**Carlos Alberto Barriga Gamez:** M.

**daniel Mateo ballesteros molina:** interfaces que define la aplicación cuando necesita pedirle algo al mundo exterior y adaptadores de salida, que son las conversiones de formato hacia el mundo exterior. Fascinante. Eso es hexagonal. Ya este hexagonal está chévere.

**Carlos Alberto Barriga Gamez:** adaptadores de entrada. O sea, los adaptores de entrada son como una forma de de hacer una conversión como entre lo que llega del mundo exterior al a mi código, parece,

### **01:08:10** {#01:08:10}

**daniel Mateo ballesteros molina:** Claro,

**Carlos Alberto Barriga Gamez:** no sé,

**daniel Mateo ballesteros molina:** es como si me llega en XML, pues yo necesito que esto sea un diccionario de Python. Entonces es es un adaptador que lo convierte de XML

**Carlos Alberto Barriga Gamez:** son esos y los de salida sí son

**daniel Mateo ballesteros molina:** diccionario.

**Carlos Alberto Barriga Gamez:** como Específicamente los que aparecen en el diagrama, las bueno eso no son seis, no son cinco, pero sí lo de

**daniel Mateo ballesteros molina:** Pero también lo que estaba leyendo es que esto es un ejemplo, ¿no? O sea, que no son esos. que cuando decía hexagonal tiene más que ver con que el que lo creó hizo un dibujito de un hexágono, pero que en realidad no significa que haya seis de nada.

**Carlos Alberto Barriga Gamez:** sus diagramas.

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** C'est Chbre y el hecho es que pues no se no puede ser escalable. Tenía la duda de pronto de cuál puede de alguna que sea como qué opción hay como en en distribuidas porque creo que ahí la mayoría son Sí, son monolitos.

### **01:09:20** {#01:09:20}

**daniel Mateo ballesteros molina:** Aquí es que chismos distribuidas. A ver qué hay como interesante.

**Carlos Alberto Barriga Gamez:** Pues solamente iba a buscar, pero pues como para no perder más tiempo sí me parece pues ya dejarlo en mic en en hexagonal.

**daniel Mateo ballesteros molina:** Aló.

**Carlos Alberto Barriga Gamez:** eventos en basada en servicios, arquitectura microservicios arquitectura distribuida orientada a eventos componentes publican eventos y otros componentes los consumamos evento sola Pues si no le hao como la como la funcionalidad así sola, o sea, componentos y es consumen. M. M. Si es que así arquitectura orientada a eventos pura me parece como como para otros problemas, pero nuestra necesidad de utilizar microservicios en que en que radica

**daniel Mateo ballesteros molina:** O sea, la es porque nos permite escalar independientemente los frentes de trabajo. Es decir, si aumenta la cantidad de usuarios, pero no aumenta la carga de compra de acciones y de transacciones, pues podemos escalar usuarios y no transacciones. Pero si por casas de la vida aumentan las transacciones, pero no la cantidad de usuarios, pues podemos aumentar por ese lado.

### **01:11:47**

**Carlos Alberto Barriga Gamez:** sí, efectivamente.

**daniel Mateo ballesteros molina:** Desco,

**Carlos Alberto Barriga Gamez:** ¿Qué me decía? ¿Qué me decía?

**daniel Mateo ballesteros molina:** eso, eso, eso. O sea, para los 14 sigue como la misma lógica es como si en algún punto necesito enviar más notificaciones, eh, pues aumento notificaciones, pero notificaciones es ese tipo de servicios que uno nunca escala, que uno los deja más o menos bien y y que se demore lo que tenga que demorar. Mm.

**Carlos Alberto Barriga Gamez:** No, claro. O sea, es por la necesidad de eso que comenta de que de que de que fuera escalable en un futuro, porque es que veo, digamos, la de eventos y la de eventos es como sí muy orientado a a los eventos, ¿no?

**daniel Mateo ballesteros molina:** Sí, es que para mí eventos es más como sensores. E

**Carlos Alberto Barriga Gamez:** Por eso se me hace raro ellos cómo van a hacer esa, o sea, cómo explicar esa esa otra opción de eventos. Me refiero a Laura ahí.

### **01:12:43** {#01:12:43}

**daniel Mateo ballesteros molina:** yo creo que van a botar un monelito con eventos de

**Carlos Alberto Barriga Gamez:** Sí, que no va a ser escalable.

**daniel Mateo ballesteros molina:** pronto.

**Carlos Alberto Barriga Gamez:** Ah, bueno, es otra buena. Sí, pues nos queda re bien para seguir con microservicios.

**daniel Mateo ballesteros molina:** Ep.

**Carlos Alberto Barriga Gamez:** Bien, entonces ya tenemos esta hexagonal. Si quiere de pronto me manda el chat con el que generó esto para seguir como

**daniel Mateo ballesteros molina:** Yup.

**Carlos Alberto Barriga Gamez:** la misma idea y y pues ya creo que ya sería como revisar eh pues los puntos de función que hay y eso y los casos de uso y eh ¿Cómo?

**daniel Mateo ballesteros molina:** Dejé en el documento está en el

**Carlos Alberto Barriga Gamez:** ¿Cómo?

**daniel Mateo ballesteros molina:** documento.

**Carlos Alberto Barriga Gamez:** Eh, ¿qué cosa? Ah, okay, el link. Perfecto. Porque ya sería decir, creo yo, como no tengo acceso a esa conversación.

**daniel Mateo ballesteros molina:** Porque sí, la razón que nos conviene como separar todo es justo esa es e escalar lo escalable Porque no todo se debe escalar al mismo tiempo.

### **01:14:11** {#01:14:11}

**Carlos Alberto Barriga Gamez:** Sí, totalmente. es algo que no va a solucionar eventos y bueno, tampoco bueno hexagonal un poquito, pero

**daniel Mateo ballesteros molina:** Todo lo que sea monolítico, pues no.

**Carlos Alberto Barriga Gamez:** sí es que para no eh me dice que no tengo acceso.

**daniel Mateo ballesteros molina:** Así que no tienes acceso.

**Carlos Alberto Barriga Gamez:** No, manito, mandó un link, chapa. Em,

**daniel Mateo ballesteros molina:** A ver, vuelve a intentar

**Carlos Alberto Barriga Gamez:** a tu es yo no sé qué otra cosa usted había mandado que también no tenía acceso. Ah, creo que como una de esas de las transcripciones. Y las transcripciones también.

**daniel Mateo ballesteros molina:** casi. Ups. de las transcripciones. Yo no he enviado un jopo

**Carlos Alberto Barriga Gamez:** Pues passe si quieres. de esas transcripciones, montarlas, pues más que enviarlas, pues subirlas en el sons, pues subirlos en este coso, en en esta carpeta.

**daniel Mateo ballesteros molina:** en el Google Drive. De acuerdo.

### **01:15:07** {#01:15:07}

**Carlos Alberto Barriga Gamez:** Sí, ponemos como las las reuniones y ya después sería como par promlas, pero sí es algo que debemos tener para no correr tanto al final. Eh, estaba pensando, no sé si si es, no es que desde la arquitectura sí no Se pueden ver, siento yo, que los puntos de función, ¿no? Los puntos de función son como más desde los requerimientos para mí.

**daniel Mateo ballesteros molina:** Pero si es monolítica, sí. O sea, parte del objetivo del monolito, sí es como definir eh cuáles van a ser tus componentes más allá de tus porque yo entiendo que la diferencia entre componente y y objeto y clase es que un componente es un conjunto de clases. Entonces si se me se crea como el diagrama de componentes.

**Carlos Alberto Barriga Gamez:** Es que lo que me refiero es que digamos ya la arquitectura, o sea, como esta que tenemos o la de microservicios ya son cosas de muy alto nivel, o sea, siento que partiendo desde ahí es muy difícil hallar como sí las funciones porque pide, digamos, para puntos de función, pero sí le comparto, o sea, o bueno, es básicamente lo mismo que hablamos en clase, o sea, en puntos de función tenemos las entradas externas, las alías externas, consultas externas, eh cosas de las bases de datos, archeológico interno.

### **01:17:17**

**Carlos Alberto Barriga Gamez:** Siento que son como cosas que salen más de los requerimientos como tal, o sea, algo de muy bajo nivel. O usted ha hay alguna forma como de transcribir esa, o sea, de con esa arquitectura de alto nivel sacar los puntos de función

**daniel Mateo ballesteros molina:** a partir de esa arquitectura de alto. Sí, sí. A ver,

**Carlos Alberto Barriga Gamez:** porque es que es muy muy grande, o sea, digamos, no sé, a ver, por ejemplo, en este ejemplo, el usuario como que ingresa la contraseña Dạ.

**daniel Mateo ballesteros molina:** creo que la pregunta correcta Yeah. Para presentar una arquitectura hexagonal, ¿qué tenemos que entregar? Esa es la pregunta puntual, ¿cierto?

**Carlos Alberto Barriga Gamez:** Pues es que vea fiesta ese es otro problema porque él tampoco especificó si quiere como y tampoco le preguntamos porque eso es otra cosa. F. Eh, yo no necesariamente tengo que hacer la estimación, o sea, yo todavía no debería tener como la arquitectura en teoría o yo podría hacer la estimación desde como los requisitos.

### **01:18:28** {#01:18:28}

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** la arquitectura pues es algo que sale un poco como después, creo yo. Entonces,

**daniel Mateo ballesteros molina:** No,

**Carlos Alberto Barriga Gamez:** en ese sentido,

**daniel Mateo ballesteros molina:** porque la arquitectura tiene que salir ya porque, o sea, este jueves tenemos la reunión y ya la próxima semana tenemos en primer entregable y el primer entregable ya tuvo que haber tenido como la arquitectura en la cabeza, la arquitectura global, ya que vayan cambiando cosiditas y detalles, pues bueno,

**Carlos Alberto Barriga Gamez:** me refiero como que el paso inicial fijo sí era como entrar con los requisitos, o sea, bueno, se hicieron en dos frentes diferentes, ¿no? Y sí se pudo hacer, pero porque vea puntos de función tenemos contraseña,

**daniel Mateo ballesteros molina:** Entonces,

**Carlos Alberto Barriga Gamez:** consulta de zona, consulta de sensor, son como más requisitos.

**daniel Mateo ballesteros molina:** para entregar una arquitectura hexagonal tenemos que entregar el documento de arquitectura, el modelo de dominio, el catálogo de casos de uso, el catálogo de puertos, catálogo de adaptadores, DRS, arquita, no sé hablar inglés, architecture, decision records, estrategia de pruebas y ya.

### **01:19:50**

**daniel Mateo ballesteros molina:** Y en general eso es lo que uno entrega si uno presenta una arquitectura

**Carlos Alberto Barriga Gamez:** Pero fíjese que eso es como una perspectiva demasiado técnica,

**daniel Mateo ballesteros molina:** hexagonal.

**Carlos Alberto Barriga Gamez:** ¿no? O sea, se supone que lo que tenemos que mostrarle a él puede ser como el diagrama y hablarle las ventajadas y eso, pero el mismo problema, o sea, al cliente toca hablarle como con cosas Muy

**daniel Mateo ballesteros molina:** Sí. Entonces,

**Carlos Alberto Barriga Gamez:** bien.

**daniel Mateo ballesteros molina:** yo creo que si hagamos eso igual generemos los documentos con con suficiente peso, utilicemos la juas juas h para que nos construya todos los frentes de trabajo, pero también generemos un documento reducido que sí pudiste entrar al chat de chat GPT.

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** Bueno, ah, como un documento muy reducido que diga

**Carlos Alberto Barriga Gamez:** En definitiva,

**daniel Mateo ballesteros molina:** H

**Carlos Alberto Barriga Gamez:** Pille, o sea, tenemos que hacer dos cosas entre usted y yo, o sea, tenemos que hacer la estimación por función de la arquitectura híbrida.

### **01:20:56** {#01:20:56}

**Carlos Alberto Barriga Gamez:** Yeah. y tenemos que hacer eh la estimación o no sé si si a le corresponde estimación a esa otra arquitectura, la estimación de casos de uso y de puntos de función.

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** Pero ahí entra el problema de lo que yo le decía, o sea, y lo que usted también me decía, o sea, puede ser que no dependa de la arquitectura como esa estimación más allá de pronto

**daniel Mateo ballesteros molina:** no, pero mira que sí un poco porque en esta arquitectura que proponemos hexagonal, por ejemplo, Nosotros proponemos una base de datos en Postgress, una en redis y ya se jodió. En cambio, en microservicios nosotros de arranque de arranque de arranque proponemos 14 bases de datos.

**Carlos Alberto Barriga Gamez:** Ahí están los problemas. Si, por ejemplo,

**daniel Mateo ballesteros molina:** Claro.

**Carlos Alberto Barriga Gamez:** aunque no sé qué tan qué tan detallado sea este diagrama, si no sé si se refiere como a postg, si simplemente va a ser una base de datos o representa como todo lo de postgress en un solo gráfico de una,

### **01:22:06**

**daniel Mateo ballesteros molina:** Claro, claro.

**Carlos Alberto Barriga Gamez:** o sea,

**daniel Mateo ballesteros molina:** Porque lo otro es de que está pensado por tablas, ¿no? O sea, lastimación se hace con tablas, no con bases de datos.

**Carlos Alberto Barriga Gamez:** efectivamente sí.

**daniel Mateo ballesteros molina:** Entonces, yo creo que en el fondo en el fondo nos deberían salir las mismas tablas, pero yo siento que eso en microservicios no tiene tanto sentido.

**Carlos Alberto Barriga Gamez:** Ahí entra un dilema grande, o sea, es cierto lo que usted me di, o sea, y pueden ser como cosas como balanceadores de carga, ¿qué otras cosas pueden subir en microservicios? O sea, tecnologías específicas que que

**daniel Mateo ballesteros molina:** No, no,

**Carlos Alberto Barriga Gamez:** de pronto no se utilicen acá en,

**daniel Mateo ballesteros molina:** no cacha la pregunta.

**Carlos Alberto Barriga Gamez:** o sea, siento que la diferencia de las estimaciones puede radicar en eso de entre arquitecturas. la diferencia en las estimaciones eh de costos, por ejemplo, bueno, todo es un proceso, pero digamos de costos podía podría entrar en eso, que digamos microservicios puede requerir algunas cosas como deás, qué sé yo, lo del balanceador de carga, por ejemplo,

### **01:23:21** {#01:23:21}

**daniel Mateo ballesteros molina:** Sí, nosotros no vamos a tener balanceador recarga, ¿no? Nosotros vamos a hacer el balanceo manual.

**Carlos Alberto Barriga Gamez:** y eso y Eso,

**daniel Mateo ballesteros molina:** Es Sí,

**Carlos Alberto Barriga Gamez:** quién sabe cómo lo tenemos de hecho planteado.

**daniel Mateo ballesteros molina:** eso se hace.

**Carlos Alberto Barriga Gamez:** Yo no sé, creo que no.

**daniel Mateo ballesteros molina:** No, eso no está planteado, pero eso se plantea es en el documento de costos, no en el documento de no en la arquitectura, o sea, pues sí en la arquitectura,

**Carlos Alberto Barriga Gamez:** Porque es que fíjese,

**daniel Mateo ballesteros molina:** Bro,

**Carlos Alberto Barriga Gamez:** porque es que fíjese que yo mencioné algo de en los costos del balanceo de carga en ese documento del ¿Cómo se llama?

**daniel Mateo ballesteros molina:** Porque lo que yo le estaba diciendo al profe era, vea, nosotros podemos e utilizar cubernetes, que es un balanceador de cargas. Si eh gestionamos con la nube y solicitamos más servidores y escalamos horizontalmente, nosotros podemos hacer el despliegue, el el escalamiento horizontal automáticamente. Si usted necesita más servicios, pues más eh más lo hacemos crecer.

### **01:24:29**

**daniel Mateo ballesteros molina:** Hm. Pero él me dijo como ya y si lo hacen a manito y si ese escalamiento lo hacen a mano, entonces que necesitamos más usuarios. pues contratamos otro otra máquina virtual, instanciamos usuarios y lo conectamos en el Enginex y ya. Hm.

**Carlos Alberto Barriga Gamez:** Pero es totalmente como, o sea, es que fíjese, esas son como de las cosas porque él pide como un acta de constitución o bueno, nosotros tenemos como el caso. Nosotros hicimos como el caso de en la estimación del el caso universitario, bueno, el el básico con máquina virtual y también está la cotización con con más cosas, con nube y eso, pero bueno, haciendo la mano si fijo sea, por ejemplo, no se puede lograr algo como que sea en tiempo real de pronto, o sea, si yo necesito eh si ya está muy j\*\*\*\*\* el sistema y necesito que en este momento sí o y o que lo haga automático, mejor dicho, que ya se evidencia que necesita más usuarios, entonces que se haga automático y que se elimine automáticamente.

### **01:25:43**

**daniel Mateo ballesteros molina:** Claro,

**Carlos Alberto Barriga Gamez:** Hm.

**daniel Mateo ballesteros molina:** pero que pague.

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** O sea,

**Carlos Alberto Barriga Gamez:** obvio.

**daniel Mateo ballesteros molina:** si eso es así de urgente, eh, pues entonces que nos diga que la proyección puede ser así urgente, ¿no? Porque lo que yo le decía al profe era, "Profe, pues nosotros utilizamos HPA de AWS y ese man escala solito. De hecho, nosotros nos preocupamos menos si nos si nos autorizan a usar esa cosa." Pero él me dijo, "No, no, no, no, no, que sea manual y que no de qué." Entonces, si lo necesitas muy urgente, pues se chingó. No, no, no entra dentro del alcance del del vendible. Si se proyecta que a una semana, un mes, a un día se va a escalar, pues bueno, se escala, pero

**Carlos Alberto Barriga Gamez:** Ahora bien, digamos, este análisis de punto de función, porque nosotros antes teníamos esto análisis de punto de función específicamente o o esta estimación específicamente va a ir orientada a esta sección del acta de constitución, o sea, la el

### **01:26:49**

**daniel Mateo ballesteros molina:** Si, y creo que nos va a entregar las nos va a tocar entregar las tres actas de constitución con los tres costos,

**Carlos Alberto Barriga Gamez:** de planeación, estimación del proyecto. Yeah. En ese sentido, o sea, creo que nosotros estamos haciendo solamente la estimación por, o sea, vamos a hacer también una estimación por puntos de función para el caso básico y para el caso escalado,

**daniel Mateo ballesteros molina:** para el caso básico y para el caso escalado.

**Carlos Alberto Barriga Gamez:** o sea, lo que estamos haciendo en este momento, o sea, el caso básico sería el de nuestra máquina virtual y el escalado ya sería con nube, por ejemplo.

**daniel Mateo ballesteros molina:** Pero no no no incluyamos nube.

**Carlos Alberto Barriga Gamez:** Porque breve.

**daniel Mateo ballesteros molina:** Creo que eso es fantasear mucho.

**Carlos Alberto Barriga Gamez:** Sí. Entonces sí,

**daniel Mateo ballesteros molina:** Sí, sí,

**Carlos Alberto Barriga Gamez:** yo creo que entonces nos vamos por el básico, porque fíjese que ahí cambiaría lo que también están haciendo Laura y Alejandro, o sea, sería como decirle, "Hagan uno escalado con nube y no sé qué mierdas porque pides, o sea,

### **01:27:44**

**daniel Mateo ballesteros molina:** sí.

**Carlos Alberto Barriga Gamez:** yo yo hice esta cotización pero con dos casos diferentes, o sea, el básico y un caso que tenía balanceador, que utilizaba nube, que tenía el almacenamiento para, ¿cómo se llama? para bueno, para guardar eh versiones eh restos. Sí. Entonces sí,

**daniel Mateo ballesteros molina:** Snapshot backups.

**Carlos Alberto Barriga Gamez:** exacto. Eso.

**daniel Mateo ballesteros molina:** Sí, no, no, no, no nos peguemos un tiro con nue. Digamos que todo es a manito y en servidores son premis que, o sea, si cobrémosle las BPSs, pero eso

**Carlos Alberto Barriga Gamez:** Listo. Y en ese sentido, entonces, e pues que nos dividimos ya esto. ¿Qué dice usted?

**daniel Mateo ballesteros molina:** eh yo le estoy pidiendo el favor a Claudia, es que mi PR fue restúpido. Le dije, "Esta esta arquitectura,

**Carlos Alberto Barriga Gamez:** que haga todo.

**daniel Mateo ballesteros molina:** ¿qué opinas?" y me dijo, "Uy, está como increíble, mira esto, mira lo otro. Wow,

### **01:28:43** {#01:28:43}

**daniel Mateo ballesteros molina:** fantástico." Mi siguiente PROM fue, "Wow, excelente. Genérame un punto zip con toda la arquitectura." Y ahí vaya, lleva 5 minutos dándose en la jeta. Entonces, si quieres e dame un momento, si quieres cerremos los micrófonos y puedos hablamos. Ah, espero a que Esteman termine de pensar y le comento un poco de qué es lo que está pensando. Tenemos qué qué tareas tenemos pendientes sobre la mesa. Entonces, ¿podríamos hacer la la recapitulación, porfa?

**Carlos Alberto Barriga Gamez:** O sea, entre usted y yo tenemos que hacer la estimación por puntos de función.

**daniel Mateo ballesteros molina:** Pero todo la presentación de la arquitectura, eso es uno.

**Carlos Alberto Barriga Gamez:** Tendríamos que hacer una presentación de pronto con varias arquitecturas, pero nuevamente, bueno, de pronto le preguntamos el martes porque siento que podemos terminar perdiendo tiempo en esa vaina, o sea,

**daniel Mateo ballesteros molina:** Ya, pero no, no, espera. En nuestros compromisos, Laura y Alejandro entregaron una arquitectura con su estudio de costos. Nosotros presentamos una arquitectura con nuestro estudio de costos.

### **01:29:52**

**daniel Mateo ballesteros molina:** la arquitectura

**Carlos Alberto Barriga Gamez:** tanto por eh casos de uso como puntos de función.

**daniel Mateo ballesteros molina:** Ya.

**Carlos Alberto Barriga Gamez:** y la arquitectura eh de microservicios. Ellos están haciendo casos de uso, nosotros hacemos puntos de función. Sí, sí me expliqué. O sea, a ver, recapitulando, en el acta de constitución, supongo que va a ir la arquitectura chimbala de microservicios, bueno, la híbrida. Entonces, en esa nosotros, usted y yo hacemos eh estimación con puntos de función y ellos hacen estimación con casos de uso. Y para la presentación, supongo. Entonces, tenemos las otras dos arquitecturas con estimaciones y y en ese caso, pues ya en esta arquitectura de eh

**daniel Mateo ballesteros molina:** la hexagonal.

**Carlos Alberto Barriga Gamez:** hexagonal, usted y yo sacamos puntos de función y casos de uso,

**daniel Mateo ballesteros molina:** Listo.

**Carlos Alberto Barriga Gamez:** que sí creo que es el primer entregable que debemos tener el acta de constitución así bien hecho.

**daniel Mateo ballesteros molina:** Listo.

**Carlos Alberto Barriga Gamez:** Yo diría que lo más prioritario, fijo, si es sacar la estimación de puntos de función para el acta de constitución de la arquitectura de de híbrida.

### **01:31:09**

**Carlos Alberto Barriga Gamez:** Y acuérdese a todas estas, ponga su firma, ¿no? O no sé de lo del acta esta de Constitución, porque por ahí vi que la que le mandó a a Elio, todos habamos firmado,

**daniel Mateo ballesteros molina:** La clenía nadie firmó.

**Carlos Alberto Barriga Gamez:** ¿no?

**daniel Mateo ballesteros molina:** Pues como lo pasé a látex y Claudio dijo,

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** "No, yo no voy a meter firmas ahí." Entonces se fue sin la firma de

**Carlos Alberto Barriga Gamez:** pero yo vi que sí.

**daniel Mateo ballesteros molina:** nadie.

**Carlos Alberto Barriga Gamez:** Yo vi que sí. la que usted, o sea, digamos, en el mensaje reenviado que nos mandó tenía las firmas de de todos, menos la suya, creo.

**daniel Mateo ballesteros molina:** Uy, qué chistoso. Sí.

**Carlos Alberto Barriga Gamez:** Pues espera a ver,

**daniel Mateo ballesteros molina:** A ver.

**Carlos Alberto Barriga Gamez:** es está viendo mi pantalla.

**daniel Mateo ballesteros molina:** Sí, sí.

**Carlos Alberto Barriga Gamez:** Creo que fue esta. No, piela.

**daniel Mateo ballesteros molina:** Uy, qué chistoso.

### **01:32:03**

**daniel Mateo ballesteros molina:** Qué vergüenza. Y lo peor es que no hay espacio para que firme el hijo. Oh.

**Carlos Alberto Barriga Gamez:** Pero fí es eso es ah bueno, eso toca añadírselo entonces porque el la plantilla no lo tenía parte, o sea, eso también es como porque fíjese que eso es una constancia de los integrantes. No, yo por eso sentía que eso era un documento que solamente firmábamos como los desarrolladores,

**daniel Mateo ballesteros molina:** Có

**Carlos Alberto Barriga Gamez:** pero no. Sí, veo que es como el acta como un tipo de contrato. Entonces, pues espper voy a poner la línea ahí también para para que firme, supongo que este manio y él cómo se presentó,

**daniel Mateo ballesteros molina:** H

**Carlos Alberto Barriga Gamez:** o sea, él se presentó como que tenía algún rol porque fíjese que yo estaba pensando Yeah. cosas. Lo dije en otro momento. Bueno, no sé si usted está ocupado como con la eh

**daniel Mateo ballesteros molina:** Cuéntame, cuéntame, cuéntame.

### **01:33:06** {#01:33:06}

**daniel Mateo ballesteros molina:** No sé.

**Carlos Alberto Barriga Gamez:** el documento del proyecto decía que los que estaban pidiéndose software eh eran una mezcla de ciertas profesiones. Habían como inversionistas, economistas y habían también desarrolladores.

**daniel Mateo ballesteros molina:** Ingenieros.

**Carlos Alberto Barriga Gamez:** Sí. Bueno, ingenieros. Sí. Entonces me dio curiosidad si él había se había presentado como con un rol, porque en ese caso si yo se presentara como un ingeniero, pues ya sería más fácil explicarle cosas más técnicas que no fuera tan

**daniel Mateo ballesteros molina:** Hm.

**Carlos Alberto Barriga Gamez:** necesario como ir tan tan simplista como que no se le puede hablar de tan

**daniel Mateo ballesteros molina:** No, es sí,

**Carlos Alberto Barriga Gamez:** técnicas.

**daniel Mateo ballesteros molina:** de acuerdo. Es eso es está difícil, ¿no? Él es el cliente, es decir, él es como quien dice eh está la empresa, la empresa tiene un equipo de adquisición de software, él es esa persona. Él puede hacer consultoría técnica a todos los integrantes de su equipo. Entonces él puede como, "Ah, profe, ¿y la siguiente reunión podríamos hablarla con tal persona como con el el accionista, con el comisionista, con no sé quién, con si sé cuántas?"

### **01:34:31**

**daniel Mateo ballesteros molina:** Pero eso no se ha pedido. Entonces, la próxima reunión va a ser como con el mismo cliente que yo me presenté, que va a ser como eso.

**Carlos Alberto Barriga Gamez:** U, pero remamón también, o sea, no sé si sea, pues sí sería chévere,

**daniel Mateo ballesteros molina:** Hat

**Carlos Alberto Barriga Gamez:** pero también no sé qué tan dispuesto esté él de hacer ese como cambio de roles, o sea, él decir como no, ahora yo soy un economista, bueno, un economista No, como un Sí, algo así. Entonces, sí. Okay. Entonces, sí, en ese caso pues sí serían como cosas todavía muy simples, ¿no? Cosas tan técnicas. Nosotros donde tenemos el nombre de Elio está en el acta de de de este señor. Si quier apago mi micrófono y pues como digo que revisarlo de del cloud. Yeah.

**daniel Mateo ballesteros molina:** hablamos ahorita entonces.

**Carlos Alberto Barriga Gamez:** ¿Cómo va, parce?

**daniel Mateo ballesteros molina:** Hola. Entonces, dice algo así como propósito y alcance tucu tucu tucu tucu.

### **01:50:32** {#01:50:32}

**daniel Mateo ballesteros molina:** El diseño virtual de Pronen del modelo relacional se deriva de las entidades descritas aquí y deben quedar en tercera forma normal. Ni la elección de libre, ¿qué? No, ni la no se define ni la elección de librerías menores. Eso no se definió. El estilo arquitectónico es eh monolito modular. arquitectura hexagonal, aparecen los hexágonos e los diferentes adap adaptadores, el núcleo de la aplicación, los adaptadores de salida y los diferentes servicios externos. Ah, todos los dominios, un discurso de por qué no soa, aunque creo que eso lo podríamos quitar. Ah, las capas de dependencia, las reglas obligatorias, la estructura de carpetas, h el catálogo de módulos,

**Carlos Alberto Barriga Gamez:** Si eso fijo,

**daniel Mateo ballesteros molina:** hm,

**Carlos Alberto Barriga Gamez:** digamos, lo de Soa y los si toca está sin nada que ver. Está chévere.

**daniel Mateo ballesteros molina:** pero yo creo que esta es una arquitectura presentable,

**Carlos Alberto Barriga Gamez:** Entonces, la

**daniel Mateo ballesteros molina:** monolítica hexagonal.

### **01:51:44**

**Carlos Alberto Barriga Gamez:** tocas definir cómo pues se le va a presentar esto en pues a él.

**daniel Mateo ballesteros molina:** Bueno, el concha de su madre está diciendo que usemos ingres. Eso sí, ¿no? Este es el documento. Este es el documento que igual hay que pasarle. Quitémosle la parte de de soa.

**Carlos Alberto Barriga Gamez:** ¿Qué dec? Ah,

**daniel Mateo ballesteros molina:** Ah, y en general yo lo veo bien. Así se va,

**Carlos Alberto Barriga Gamez:** porque a se le mostraría como la

**daniel Mateo ballesteros molina:** ¿no? Y ahora nos toca hacerle el resumen. El resumen es porque este sí y este no.

**Carlos Alberto Barriga Gamez:** sería un resumen de tres cosas, ¿no? Sería el resumen de eventos. Es que ese clave es bárbaro,

**daniel Mateo ballesteros molina:** Es un mago. Como lo quiero.

**Carlos Alberto Barriga Gamez:** pero podría ser como más sí un resumen, pero que sea como orientado un cliente no nativo que que compare como micro la la híbrida de microservicios con eventos con

### **01:52:49** {#01:52:49}

**daniel Mateo ballesteros molina:** Primero le voy a decir que gener estimación de costos por historias de usuario y por puntos de función.

**Carlos Alberto Barriga Gamez:** no o si no creo que son eh yo me iba a poner a hacer eso a mano, pero si saldrá eso de la arquitectura. Pues no, a mano lo iba a hacer, pero pensaba desde los requisitos. Em,

**daniel Mateo ballesteros molina:** Yo le voy a pasar las historias de usuario que entregó Laura porque sí,

**Carlos Alberto Barriga Gamez:** epa, epa. Eh,

**daniel Mateo ballesteros molina:** porque no voy a reinventar la rueda.

**Carlos Alberto Barriga Gamez:** eh,

**daniel Mateo ballesteros molina:** Es dónde estará en el lápex.

**Carlos Alberto Barriga Gamez:** eh, que lo busquen cloud, parece que solucionen.

**daniel Mateo ballesteros molina:** Ya lo conectó a Google Drive. Espérenme, espérenme.

**Carlos Alberto Barriga Gamez:** Ni siquiera están es está overli, pero ah, qué m\*\*\*\*\*\*\*. Lo que decía es ¿Dónde tengo yo la presentación de eso? Tenemos una estimación de puntos de función o es estimación de puntos de función y de casos de uso, no de historias de usuario.

### **01:53:58** {#01:53:58}

**daniel Mateo ballesteros molina:** Perdón, disculpa por repetiros

**Carlos Alberto Barriga Gamez:** Eh, la estimaciones de puntos de función y de casos de uso, no de historias de usuario, por nosotros como que no estamos usando Ok.

**daniel Mateo ballesteros molina:** de función, puntos de función y casos de uso. Igual le va a pasar las historias de usuario.

**Carlos Alberto Barriga Gamez:** Y no sé, y digamos al menos para puntos de función. ¿Se acuerda que él mostró la tabla esa como de los valores que se son estándar en una norma? De pronto tiene que sería como que buscara esa norma, ¿no?

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** Hombre.

**daniel Mateo ballesteros molina:** de acuerdo.

**Carlos Alberto Barriga Gamez:** Y también de una vez nos puede buscar el la ruta del overl y

**daniel Mateo ballesteros molina:** Ah, ya, ya lo encontré. Ya se lo estoy pasando al amigo mío.

**Carlos Alberto Barriga Gamez:** le está mandando el P de lo último que mandó Laura o el o desde el overl. O sea,

**daniel Mateo ballesteros molina:** Desde lo

### **01:55:17** {#01:55:17}

**Carlos Alberto Barriga Gamez:** sí, cosa que bueno, aunque tampoco se cambie mucho, una tiene como los diagramas y la otra no.

**daniel Mateo ballesteros molina:** Sí, sí, pero no no caí en la cuenta. Olvídé completamente.

**Carlos Alberto Barriga Gamez:** Sí, sí, sí. Pues, o sea, pues lo bueno es que menos mal para lo que se entregó, pues solamente eran como diagramas que hacían falta, pero sí, sí, no a todas estas ese ese overly será que andar tengo ganas de dejarlo de una vez ya entre los entregarles,

**daniel Mateo ballesteros molina:** Sí, de una. Ahí fue. Crea la carpeta requerimientos.

**Carlos Alberto Barriga Gamez:** pero no sé si dejaré el documento. ya el PDF ahí o dejar como un documento de Word que tenga el link de eso.

**daniel Mateo ballesteros molina:** Deja un tequist que ponga la URL y deja el PDF compilado con la fecha de cuándo se compiló.

**Carlos Alberto Barriga Gamez:** Okay. Bello, no puedo crear directamente. Claro, no puedo crear directamente un TXT del Drive y

### **01:56:27** {#01:56:27}

**daniel Mateo ballesteros molina:** Ah, no deja ya un cuart.

**Carlos Alberto Barriga Gamez:** A ver, esto va a ser link documento. M. ¿Qué es esto? Oh. Bueno, entonces Entonces enlace y se lo pegamos aquí. Listo. el documento.

**daniel Mateo ballesteros molina:** Vamos. Hasta Claudia sabe que cobramos más. 2,800 cabeza.

**Carlos Alberto Barriga Gamez:** Sí, es justo, es justo, es justo. Igual el vio que cobrábamos hacía lo que marcaba.

**daniel Mateo ballesteros molina:** No, pero es que ese documento del acta de constitución

**Carlos Alberto Barriga Gamez:** Ay, acuérdese que es dólares, ¿no?

**daniel Mateo ballesteros molina:** marica.

**Carlos Alberto Barriga Gamez:** Que la la de moneda, ¿cómo era? de

**daniel Mateo ballesteros molina:** Tercer mundista infravalorada, subdesarrollada.

**Carlos Alberto Barriga Gamez:** efectivamente a mí parecería justo que si ello firma esto, él no desembolsará la plata.

**daniel Mateo ballesteros molina:** Totalmente de acuerdo.

**Carlos Alberto Barriga Gamez:** Es un contrato, o sea, no sé,

**daniel Mateo ballesteros molina:** Uno no anda poniendo su firma ahí tanía gratis.

### **02:01:03** {#02:01:03}

**Carlos Alberto Barriga Gamez:** lo siento. Yo lo voy a demandar, me disculpa.

**daniel Mateo ballesteros molina:** Ya van dos demandas. Entonces,

**Carlos Alberto Barriga Gamez:** Vamos. Vamos a poner 18 de 10

**daniel Mateo ballesteros molina:** Så Listo. F. Descarguemos esta cosa en Word. En Word. Y esta otra cosa en Excel. La metemos aquí al Drive. Arquitectura. arquitectura opción dos, estimación de costos y Excel.

**Carlos Alberto Barriga Gamez:** se genera eso en qué, o sea, eso que es como un formato motion o qué, o sea, lo que le genera

**daniel Mateo ballesteros molina:** Ah, lo que pasa es que a mí me gusta mucho trabajar en MD.

**Carlos Alberto Barriga Gamez:** Ah, okay. Sí, reen así no sepa cómo hacer un MD, pero se ve bonito

**daniel Mateo ballesteros molina:** No, pero sí, no, a la largo uno aprende a hacer de esa a mano

**Carlos Alberto Barriga Gamez:** con 80\. Em

### **02:05:19** {#02:05:19}

**daniel Mateo ballesteros molina:** con 80 emojis. No, pero es se me fue sin emojis. No,

**Carlos Alberto Barriga Gamez:** no, no me refiero pues los MD, o sea, como los Red

**daniel Mateo ballesteros molina:** sí que se ven todos jeepetosos ahí, todos puercos.

**Carlos Alberto Barriga Gamez:** así sin pena,

**daniel Mateo ballesteros molina:** S,

**Carlos Alberto Barriga Gamez:** sin asco.

**daniel Mateo ballesteros molina:** aunque en el trabajo empecé a usar emojis, maldita sea, son demasiado útiles. Tenemos una interfaz de lo, ¿no? Una interfaz gráfica de lox. Um, y es muy difícil de leer, o sea, es que todo es blanco y negro y es refasidioso porque encima son como 300 locks por segundo, uno no puede ver un c\*\*\*\*\*. Entonces empecé, ah, bueno, y estaba haciendo una migración para que dejáramos de utilizar JWT por hier y pasáramos a utilizarlo por cookie y y qué y claro, o sea, yo no podía saber ni quién usaba ni nada, entonces estaba como demasiado perdido. y empecé a colocarle emojis para que saliera una galletica, los que entraban por cookie y una y un y un ¿qué?

### **02:06:49** {#02:06:49}

**daniel Mateo ballesteros molina:** y un coco a los que se se loguearan por por hioso.

**Carlos Alberto Barriga Gamez:** Sí, yo un poco. Sí. Pero es que hay cosas que son ya demasiado notorias, Pues bien.

**daniel Mateo ballesteros molina:** Hm. Entonces, por costos de no sé qué resumen y costos.

**Carlos Alberto Barriga Gamez:** Estoy leyendo ese documento porque, a ver, tratando de ver cómo lo sacó para Ah, bueno, es que hay un Excel que que hizo como el paso a paso, creo.

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** No, hombre, qué chim vas a usar así la sin preocuparse

**daniel Mateo ballesteros molina:** Por eso es que dicen que nos van a reemplazar.

**Carlos Alberto Barriga Gamez:** por Porque se acabe, porque se acabe. ¿Qué? E los tokens

**daniel Mateo ballesteros molina:** Es que ya no sé, pero a mí no me parece tan costoso.

**Carlos Alberto Barriga Gamez:** pues para lo que vamos.

**daniel Mateo ballesteros molina:** Yo pago, si yo pago 60 lucas al mes.

**Carlos Alberto Barriga Gamez:** ¿Qué me?

**daniel Mateo ballesteros molina:** Mm.

### **02:08:43** {#02:08:43}

**daniel Mateo ballesteros molina:** Y ya y ya me sirve para la universidad, para el trabajo, porque sí, porque no, porque Ajá. No, es la putería. Es la reputería.

**Carlos Alberto Barriga Gamez:** Sí, la verdad sí. Pues el tema es cómo uno se adapta a eso y cómo se adapte para el futuro.

**daniel Mateo ballesteros molina:** Mm. De hecho, el concha de su madre, Claude, porque le di el prof mal, llegó y dijo, "Yo le pasé el proyecto, le pasé la arquitectura y me dijo, bueno, voy. Me demoro como media hora, te envío una notificación cuando termine." Y yo, "Media hora sacando requerimientos que me han tanto tostado, ¿no?" Y después llega y dice, como que me pongo a chismosear como los pensamientos internos del del cloud y empieza, este es el manage.p, F. Estos son los servicios, estas son las funciones, este es el entidad relación, esta es la base de datos y yo, "No, marica, ya fue."

**Carlos Alberto Barriga Gamez:** Es que es de verdad bárbaro eso.

### **02:10:00** {#02:10:00}

**daniel Mateo ballesteros molina:** Mm.

**Carlos Alberto Barriga Gamez:** Yo siento que en un punto si se va a poner, o sea, no sé, lo que pensaba es que se va a poner demasiado, primo, o sea, demasiado caro y va a quedarse mucha gente de pronto por eso, o sea, como que ya sean demasiado dependientes y ya sea demasiado caro, pienso en un futuro, no sé.

**daniel Mateo ballesteros molina:** No lo sé. Sí, es que también es que pase ahorita la moda de la IA. Mm. Y a ver qué nos resta a los mortales.

**Carlos Alberto Barriga Gamez:** Siento que sí. Siento que varias cosas como que bueno en el documento hace falta como que de pronto el discriminado de todo como de los cálculos que hizo porque es que él ya acá dejó el resumen del resultado final, ¿no? Como eh hay tanta este y este requerimiento es de es de una entrada, ¿cómo se llaman? E o bueno,

**daniel Mateo ballesteros molina:** Sí, ahí está en el

### **02:11:46**

**Carlos Alberto Barriga Gamez:** pues está en el Excel,

**daniel Mateo ballesteros molina:** Excel.

**Carlos Alberto Barriga Gamez:** pero no en el documento. Entonces, si entiendes o sea,

**daniel Mateo ballesteros molina:** Claro, claro, claro.

**Carlos Alberto Barriga Gamez:** o sería pegar cosas como de

**daniel Mateo ballesteros molina:** No, porque pero aparte sí le dije como no, este no es el documento final, eh, générame un borrador para que lo generara rápido. Creo que lo puede hacer un poco mejor.

**Carlos Alberto Barriga Gamez:** porque sí, o sea, como que en el documento resume ya mucho, o sea, poner la tabla final, ¿no? paso a paso y digamos no sé que en con ese documento no se sabe cuáles son los requisitos a los que le asignó que son digamos entradas externas, salidas externadas, así

**daniel Mateo ballesteros molina:** Ya, de acuerdo.

**Carlos Alberto Barriga Gamez:** entonces esa sería la estimación. de la arquitectura de estimación de costos y le pongo este

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** documento.

**daniel Mateo ballesteros molina:** pero igual le voy a decir a este man que le va a pasar la otra arquitectura

### **02:12:58**

**Carlos Alberto Barriga Gamez:** ¿Cuál microservicio,

**daniel Mateo ballesteros molina:** que microservicios.

**Carlos Alberto Barriga Gamez:** o sea, bueno, eh híbrida híbrida y esa sería solamente puntos de función, ¿no? Porque pensaba, o sea, sí pensaba usaría, pero de pronto que me diera como los textos, ¿no? Que me generara el documento porque se acaba muy rápido. Si cl cuántos proms por ahí aguantará por ahí unos 15\. Bueno, depender de la actividad que haga.

**daniel Mateo ballesteros molina:** Sí, pero también depende del peso de los promps porque por ejemplo este chat ha sido bien p\*\*\*\*\*\*. Fue como vas, sigue, dale. Y me levantó todo el proyecto, si es que no lo detengo. Mm. Y ya. Entonces, pues vamos a pasarle a la otra arquitectura.

**Carlos Alberto Barriga Gamez:** Sí, claro, pero es que aún así realizar como, o sea, al menos en el plan gratuito de Cloud, pues se acabar rápido generando par documentos.

**daniel Mateo ballesteros molina:** Sí, absurdamente rápido.

**Carlos Alberto Barriga Gamez:** Por eso les di, o sea, digamos, yo pensaba de pronto trabajar que nos diviéramos.

### **02:14:29** {#02:14:29}

**Carlos Alberto Barriga Gamez:** Yo dije, "No, nos dimos, usted hace alguna otra y ya." Y yo yo lo que hago

**daniel Mateo ballesteros molina:** Usted dice como estudiar,

**Carlos Alberto Barriga Gamez:** es estudiar, ¿cuál es tu vida?

**daniel Mateo ballesteros molina:** como hacer tareas y sentarse. Mentira.

**Carlos Alberto Barriga Gamez:** como antes, ¿no? Pues yo pensaba, ¿no? Generar los textos, que generara los textos y yo los pegaba en el documento y y mejoraba, qué sé yo, cosas de reacción alguna. Pero así. generar 80 documentos, 80 diagramas, no sé cuántos códigos, no es impresionante eso.

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** O sea,

**daniel Mateo ballesteros molina:** lo quiero.

**Carlos Alberto Barriga Gamez:** o sea, usted pero usted tiene un límite semanal, no tienes un y se renueva, pero y mensualmente no aparece con un límite.

**daniel Mateo ballesteros molina:** O sea, mensualmente los límites de las cuatro semanas juntas, ¿no?

**Carlos Alberto Barriga Gamez:** Sí. Okay.

**daniel Mateo ballesteros molina:** O sea, cada semana tengo, no sé, ponle un millón de tokens y puede utilizar 250,000 diarios en una sesión de 6 horas.

### **02:15:39** {#02:15:39}

**daniel Mateo ballesteros molina:** Ah, entonces eso al mes tengo 4,000ones máximo. Y luego te dan como una renovación gratuita a la semana que te permite resetear todos tus tokens de la semana a la mitad de la mano una vez por mes. Entonces, en realidad uno tiene 5 millones.

**Carlos Alberto Barriga Gamez:** Ah, siempre y y usted digamos se ha puesto a hacer así

**daniel Mateo ballesteros molina:** Mm. Entonces,

**Carlos Alberto Barriga Gamez:** como o usar orquestadores, o sea, si poner vainas que se corrian entre sí y o que el trabajo de este se

**daniel Mateo ballesteros molina:** sí, hay una cosa,

**Carlos Alberto Barriga Gamez:** lo pase al otro.

**daniel Mateo ballesteros molina:** hay una cosa que se llama council. Hm. Que es básicamente eso, tener tres ías. Tienes tu texto y montas tres ías. Una lo defiende a muerte, otra lo ataca a muerte y otra intenta como mediar las peleas. Y ahí se dan en la etapa por media hora hasta que llegan un consenso de tu aplicativo y te entregan un documento de lo que hablan.

### **02:16:46** {#02:16:46}

**daniel Mateo ballesteros molina:** Come tokens lo maldita sea. O j mano es abismal.

**Carlos Alberto Barriga Gamez:** Yo vi machine learning, o sea, yo vi, digamos, esa mat con sierra y me acuerdo que había una cosa que así que no sé si eran como algo redes adversarial, no, algo así, pero sí como que una una se evaluaba la otra y se tiraban como a matar, o sea, redes adversarias, creo que era así. Sí, esto hay un generador y un discriminador

**daniel Mateo ballesteros molina:** Yeah.

**Carlos Alberto Barriga Gamez:** y el discriminador lo critica al generador. Bueno, x, pero e y me refiero también, pues es que es si claro, consumir resto, pero así esa vaina ya orquestar un flujo completo entre ellas, o sea, más que ese critiquen entre ellas como que la A haga esto y se haga como pruebas y la B lo reciba y haga pruebas y le añada otra cosa y se la pase a la C y esta le añada otras cosas.

**daniel Mateo ballesteros molina:** O sea, Yeah. lo podría hacer, pero lo que pasa es que la IA ya lo hace.

### **02:18:02**

**daniel Mateo ballesteros molina:** Uno, por ejemplo, digamos, la estructura clásica de para ahorrar tokens es utiliza el plan más potente, o sea, tiene un problema áspero, ¿no? Así de áspero como para tener que usar esa capacidad computacional. Agarre el modelo más pesado de todos, el más teso, el más áspero de todos y si tiene plata, metalefable y construye un plan de acción. Es lo que dice es, vea, su problema se lo dividir en siete partes. Estas siete partes la pueden llevar tres agentes esta, cinco agentes esta, el que termine hace esto y te construye un plan de acción. Y luego bajas el modelo a uno sencillo, uno medio y le dice, "Vas, resuelve." Y él empieza a llamar los modelos y a orquestarse entre sí. Pero eso de que uno llegue y los coordine como uno humanamente, no, eso no se hace. Entiendo que hay gente que lo hace, pero son marcos de trabajo diferentes.

**Carlos Alberto Barriga Gamez:** Sí, sería como Exacto. Lo que se dice como una ya orquestadora de otras, pero pues un peor o mejores resultados.

### **02:19:06** {#02:19:06}

**Carlos Alberto Barriga Gamez:** arquitectura y entregables. Ya si algo subí lo que dimos, ya subí en un documento el link de de ese del overlift y subí la versión actual del también del del overl y creo que ya

**daniel Mateo ballesteros molina:** puntos de cómo me dijiste de función.

**Carlos Alberto Barriga Gamez:** eh son puntos de función. puntos de función y casos de uso. Y en todos los casos genera espérate que eso es como paso a paso. Como aunque creo que ya los métodos

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** deben estar porque se primero se genera, se estima el esfuerzo, después se estima la duración del proyecto y después estima el costo, pero pues todo va como unidad. E vamos a ver este Excel. Yo estoy viendo qué qué herramientas eh pues me voy consiguiendo como para ese proyecto. Por ejemplo, por ahí vi que no sé si vio que Kiro se llama Kiro, Kiro Code con R, eh, que ese también ese es un IDE,

### **02:20:51** {#02:20:51}

**daniel Mateo ballesteros molina:** Ya. No.

**Carlos Alberto Barriga Gamez:** pero por ser de la la universidad, eso llegó en un correo que me dio listo, o sea, me causó Yeah. institucional que él estaban dando como un año gratis de esa IA, o sea, es usar ese IBE con esa IA Giro y eh Sí. Entonces,

**daniel Mateo ballesteros molina:** Porque, o sea, ahorita en el trabajo un compañero está usando cursor se llama y está casado, más no toca una línea de código ni de arquitectura. Todo se lo clava curso.

**Carlos Alberto Barriga Gamez:** yo también yo te tuve tuve un compañero, no sé si conozca a Mauricio que usaba cursor,

**daniel Mateo ballesteros molina:** No, no lo conozco.

**Carlos Alberto Barriga Gamez:** ¿no? de la universidad de o sea que usaba cursor y eso si estaba recontento con esa vaina porque eso sí es un ID, o sea, es es ID que tiene la vida,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** no es como que uno pueda usar el visual y pegarle cloud y pegarle copilot. Entonces está esa está el GitHub Copilot que creo que ya sí no he probado, pero siento que tiene muy pocos token y

### **02:22:08**

**daniel Mateo ballesteros molina:** El copilot sí le le hicieron resto de daño,

**Carlos Alberto Barriga Gamez:** pues es que antes también regalándole a estudiantes eso así de chimbo

**daniel Mateo ballesteros molina:** señor

**Carlos Alberto Barriga Gamez:** antes regalándole a estudiantes. O sea, yo me refiero a es que yo tenía el plan de estudiantes. Sí.

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** Y creo que con un año el de estudiantes incluía al pro y pues estaba bien,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** o sea, siento que tenía un buen rendimiento, pero creo que ya lo rebajaron como no más 200 créditos de IA, que creo que es bastante poco. Y eh y sí,

**daniel Mateo ballesteros molina:** Sí, de acuerdo.

**Carlos Alberto Barriga Gamez:** B,

**daniel Mateo ballesteros molina:** Está horrible. Está bien, bien horrible. Me acuerdo mi primer trabajo fue en una IPS por ahí con una profesora.

**Carlos Alberto Barriga Gamez:** se me contó.

**daniel Mateo ballesteros molina:** Ah, sí, sí, le contado. Y entonces todo lo que podía salir mal en ese trabajo salía mal.

### **02:23:06** {#02:23:06}

**daniel Mateo ballesteros molina:** Oh, era una m\*\*\*\*\*. La vieja cambia de opinión cada 5 minutos, se contradice. De la nada, lo importante ya no es tan importante. Se inventa reuniones que no existieron, llegaba tarde, salía temprano, todo mal, todo, todo mal. Hasta que conocimos el copilot. Oh, no puede ser. Joya, joya. Aceleró el trabajo de una semana a tal vez dos días. Todavía le decíamos que nos demorábamos una semana, pero era más ligero, como para parciales y eso. Ya duré un año.

**Carlos Alberto Barriga Gamez:** No hay suencia, o sea, son plenas para sí cuando está en un trabajo estallado, mal pago, No.

**daniel Mateo ballesteros molina:** Sí, sí, pero uno aprende tanto, Dios mío, tanto. Listo. Entonces, ¿qué más me pasó? Un Excel. Voy a subirlo al Drive y Sumer me dirá qué opina.

**Carlos Alberto Barriga Gamez:** Y lo otro que pensaba era usar era OpenC, no sé si conoce alguna otra así como gratis y que tenga También pensaba en Open Cook, que eso es como una vina que

### **02:24:29** {#02:24:29}

**daniel Mateo ballesteros molina:** Pero el el Gémini está como bueno, usted ya lo reclamó

**Carlos Alberto Barriga Gamez:** Pero es que pues pero Géminis si deja para programar, o sea,

**daniel Mateo ballesteros molina:** más o menos.

**Carlos Alberto Barriga Gamez:** porque es que o sea para yo pegárselo es el hecho de pegárselo a mí de, o sea,

**daniel Mateo ballesteros molina:** Okay.

**Carlos Alberto Barriga Gamez:** y es que Jemini pues no sé, creo que es esos esas sías como que no son bueno, no sé, me toca reclamarla, se refiere a la estudiantil al a la que

**daniel Mateo ballesteros molina:** Sí, es así.

**Carlos Alberto Barriga Gamez:** pues me dijeron que esto, pero no lo he hecho, se me ha olvidado y y pues el es como que creo que no era tan buena así programando, ¿no? O sea, en en si Gemini, o sea, para programar que sería como tener el preguntarle cosas, creo,

**daniel Mateo ballesteros molina:** Orrea.

**Carlos Alberto Barriga Gamez:** o no.

**daniel Mateo ballesteros molina:** El el este microservicio sale en 160 millones y lo más barato somos nosotros. Qué risto.

**Carlos Alberto Barriga Gamez:** Pero y esa es una estimación tranquila, o sea, o ya con con

### **02:25:43**

**daniel Mateo ballesteros molina:** Claro,

**Carlos Alberto Barriga Gamez:** nube,

**daniel Mateo ballesteros molina:** cada microservicio sale como en millón, 9 millones, 10 millones. Hay uno de 16 millones.

**Carlos Alberto Barriga Gamez:** pero y en ese caso sí está usando como eh, o sea, nuestra lo básico, o sea, las máquinas virtu la máquina virtual y tal o ya está hablando de nube.

**daniel Mateo ballesteros molina:** A ver,

**Carlos Alberto Barriga Gamez:** Si ya está hablando de Nube.

**daniel Mateo ballesteros molina:** no, no, no, porque esto es con puntos de función,

**Carlos Alberto Barriga Gamez:** Bueno,

**daniel Mateo ballesteros molina:** aquí no es con ve. Aquí llego y dijo cosas como,

**Carlos Alberto Barriga Gamez:** y No.

**daniel Mateo ballesteros molina:** a ver, miremos a ver. Ah, datos personales, identificación, interesado y estado. Complejidad media. Puntos de función 10 responden a tres requerimientos. Incluye historia y cambio de datos. OTP con hash, clave con ID ponencia. Claro, es que bota 31 renglones de puntos de función.

### **02:26:55** {#02:26:55}

**daniel Mateo ballesteros molina:** M.

**Carlos Alberto Barriga Gamez:** Es que de por si ellos sacaron como es como 50 requisitos, una cosa así. Vi así por encima. plane

**daniel Mateo ballesteros molina:** Yo no miré en cuánto terminó saliendo el de A ver. Total estimado 144 millones. Salía el el otro, el monolítico con hexagonal.

**Carlos Alberto Barriga Gamez:** que se da tanta plata. Estamos usando cosas de eso, libre.

**daniel Mateo ballesteros molina:** No, pero sí eso vale. Lo pasa es que el software por un lado es carísimo y por otro m

**Carlos Alberto Barriga Gamez:** Pues el hecho está en el tiempo finalmente, ¿no? O sea,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** porque es que ahí creo que no tiene,

**daniel Mateo ballesteros molina:** Ah,

**Carlos Alberto Barriga Gamez:** o sea,

**daniel Mateo ballesteros molina:** y ese es el otro tiempo.

**Carlos Alberto Barriga Gamez:** el las funciones

**daniel Mateo ballesteros molina:** Yo no vi el tiempo.

**Carlos Alberto Barriga Gamez:** tiene, o sea, son un montón de funciones, eh, los costos por cada función.

### **02:28:38** {#02:28:38}

**daniel Mateo ballesteros molina:** Es que está traumático. Eh, Laura y Alejandro ya enviaron su arquitectura.

**Carlos Alberto Barriga Gamez:** No, no. Y pues sí, creo que no, o sea, con que la estaban haciendo, que ya tenían casi listo, pero no sé en qué la están haciendo.

**daniel Mateo ballesteros molina:** digámoslo.

**Carlos Alberto Barriga Gamez:** Yo creo que va a ser un problema unificar cosas

**daniel Mateo ballesteros molina:** Sí, sí, sí, sí, sí.

**Carlos Alberto Barriga Gamez:** porque yo creo que ellos lo están haciendo de pronto en en látex y en definitiva lo que toca unificar, bueno, es que toca todo toca unificarlo, pero pero lo más importante de todo es el acta de constitución con eso. de función.

**daniel Mateo ballesteros molina:** What?

**Carlos Alberto Barriga Gamez:** M.

**daniel Mateo ballesteros molina:** Pero sí digamos por acá en el grupo por lo menos que nos salió más o menos.

**Carlos Alberto Barriga Gamez:** entreg

**daniel Mateo ballesteros molina:** Hm.

**Carlos Alberto Barriga Gamez:** 150 millones, pero pero eso está en peso.

**daniel Mateo ballesteros molina:** Sí, no, el peso colombiano está eso.

**Carlos Alberto Barriga Gamez:** ¡Uf\!

### **02:31:10**

**Carlos Alberto Barriga Gamez:** Pero entonces acá porque se acuerda que le había dicho queamos todo en dólares

**daniel Mateo ballesteros molina:** Sí. A ver, pero deja todo en dólares. Qué chistoso.

**Carlos Alberto Barriga Gamez:** y estaba viendo el el Excelente. De lo que ha subido usted en la en el Drive. Hay solamente un Excel. Ese solamente creo que es de estimación de puntos de función, ¿no? No es de costos. De por sí creo que todo va a cambiar después de los promes que anda metiendo,

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** pero sí, eso solamente puntos de función, creo.

**daniel Mateo ballesteros molina:** el Excel.

**Carlos Alberto Barriga Gamez:** Ok.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** Hm.

**daniel Mateo ballesteros molina:** Con su permiso me va a preparar un texto.

**Carlos Alberto Barriga Gamez:** Dale, parce, a ver que también me preparo y rápido. Yeah.

**daniel Mateo ballesteros molina:** Yo quedo pendiente. Sí. Claro.

### **02:34:26** {#02:34:26}

**daniel Mateo ballesteros molina:** y en el primer Ok. Yeah.

**Carlos Alberto Barriga Gamez:** ¿Cómo aparecer? Anda por ahí.

**daniel Mateo ballesteros molina:** Hola. Sí, por ejando.

**Carlos Alberto Barriga Gamez:** ¿Qué más ha dicho la el compañero,

**daniel Mateo ballesteros molina:** Ah,

**Carlos Alberto Barriga Gamez:** el parcero?

**daniel Mateo ballesteros molina:** un amigazo mío que tengo por ahí.

**Carlos Alberto Barriga Gamez:** No, eh sí, sí, sí.

**daniel Mateo ballesteros molina:** Ya terminó.

**Carlos Alberto Barriga Gamez:** Eh,

**daniel Mateo ballesteros molina:** Eh, no sé dónde subirlo. Dame chance. Entonces, creo una presentación que dice por qué microservicios es mejor que que las otras dos alternativas. creó la estimación de costos, creo diagramas y la alternativa hexagonal y creo un Redmi. Voy a subir todo así como está un poco.

**Carlos Alberto Barriga Gamez:** digamos, lo que es hay documentos seguros, o sea, que que que es que pronto hayan

**daniel Mateo ballesteros molina:** Sí, está en MD y en PDF.

**Carlos Alberto Barriga Gamez:** Okay.

### **02:46:09** {#02:46:09}

**Carlos Alberto Barriga Gamez:** Bueno, pues si algo para agarrar eso y y transcribirlos pues al el,

**daniel Mateo ballesteros molina:** Listo.

**Carlos Alberto Barriga Gamez:** ¿cómo se llama?

**daniel Mateo ballesteros molina:** Ahí los

**Carlos Alberto Barriga Gamez:** del del acta de la de Constitución. Si algo pues yo reviso eso.

**daniel Mateo ballesteros molina:** No sé si quieres eh chismosear de la carpeta de presentación, la que dice 01 presentación, el PDF y si podrías compartir pantalla y lo chismoseamos juntos a ver si si va por ese lado o no.

**Carlos Alberto Barriga Gamez:** ¿En qué carpeta estaba? Porque creo que no hay carpeta.

**daniel Mateo ballesteros molina:** dentro de la carpeta de arquitectura.

**Carlos Alberto Barriga Gamez:** Arquitectura. Esp talla completa. Arquitectura 001 presentación.

**daniel Mateo ballesteros molina:** Mm.

**Carlos Alberto Barriga Gamez:** Si está en P. Cuesta más construirlo, pero son la única alternativa que escala servicio. No, hombre, qué pit tan bárbaro. Ya con eso,

**daniel Mateo ballesteros molina:** de odio.

**Carlos Alberto Barriga Gamez:** no.

### **02:47:42** {#02:47:42}

**Carlos Alberto Barriga Gamez:** Ya con esto leemos esta alguien. No, pero efectivamente

**daniel Mateo ballesteros molina:** Con que yo nos la compre cuando quedamos.

**Carlos Alberto Barriga Gamez:** Ah,

**daniel Mateo ballesteros molina:** Creo que esto se lo podemos mandar por correo. Si, si o por el lado que es. Yeah. Faltaría incluir un Sí,

**Carlos Alberto Barriga Gamez:** sí, anda bien mi pantalla, ¿no? Sí,

**daniel Mateo ballesteros molina:** faltaría incluir la la propuesta de Laura y Alejandro, estandarizar todo,

**Carlos Alberto Barriga Gamez:** sí. estandarizar todo y a esperar

**daniel Mateo ballesteros molina:** agregarlo a la presentación y yo creo que esto se enviaría por correo y que nos indique Ok.

**Carlos Alberto Barriga Gamez:** porque es que a ver uf, son tantas cosas. A ver, toca hacer la estimación chin y según eso, ¿qué ventajas o desventadas tiene cada una de las estimaciones? ¿En cuáles casos se aplica cada una de las estimaciones? Eso toca para responderlo y supongo que esto específicamente, o sea, como las estimaciones con esta respuesta se suben al mó de pronto.

### **02:48:48** {#02:48:48}

**Carlos Alberto Barriga Gamez:** Entonces tener como un documento listo de eso y eh formatear, o sea, ya unificar lo de ellos también con lo de nosotros en el acta de Constitución para

**daniel Mateo ballesteros molina:** M.

**Carlos Alberto Barriga Gamez:** enviársela al también. Aquí veo problemas de pronto es estas cosas, digamos lo de exigencias de una operación financiera. Aquí ya se habla de que es menos de 2 segundos por con 15 usuarios y pues esto todavía no. Uy, esos son problemas porque eso tocaría modificárselo al también en en lo que hicieron ellos, porque aquí está diciendo que nosotros pues como que nos estamos comprometiendo a eso, a los 5000 usuarios y a menos de 2 segundos con 15 usuarios.

**daniel Mateo ballesteros molina:** Ya corregir eso.

**Carlos Alberto Barriga Gamez:** Y supongo que también to corregirlo en el en el documento de ellos, el de los requerimientos.

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** Propuesta 14 microservicios en cuatro domingos. Eso sí es reimportante. Creo que es fue parte de lo que dijo él como los costos, hablar de costos.

### **02:50:59**

**Carlos Alberto Barriga Gamez:** Sí, está rebacana.

**daniel Mateo ballesteros molina:** Hm.

**Carlos Alberto Barriga Gamez:** Pues al menos en cuanto a El único problema es lo que le digo que si en los dos documentos voy a cambiar eso de de comprometernos a los 5000 usuarios.

**daniel Mateo ballesteros molina:** De acuerdo.

**Carlos Alberto Barriga Gamez:** Estimación costos la C5.

**daniel Mateo ballesteros molina:** Ya un poco de operaciones que no sé si van en una presentación

**Carlos Alberto Barriga Gamez:** ¿A qué se refiere?

**daniel Mateo ballesteros molina:** todas estas tablas que esto debería ir aparte. Ah, okay,

**Carlos Alberto Barriga Gamez:** Pues esto al menos esto lo neces No,

**daniel Mateo ballesteros molina:** perdón. Ya, ya. Este es el documento.

**Carlos Alberto Barriga Gamez:** no, no.

**daniel Mateo ballesteros molina:** Me hizo así.

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** Me hizo así.

**Carlos Alberto Barriga Gamez:** es documento.

**daniel Mateo ballesteros molina:** Me hizo así.

**Carlos Alberto Barriga Gamez:** Sí, la presentación. Ah, pero es que yo no sé si pase muy rápido la presentación. La presentación sí está como sí cortica, específica.

### **02:52:13**

**Carlos Alberto Barriga Gamez:** Se habla de cosas chéveres, como de por qué digamos que la escala del monolito es todo nada. eh de las fallas aisladas que el monolito no se logran en microservicios. Sí.

**daniel Mateo ballesteros molina:** Listo.

**Carlos Alberto Barriga Gamez:** ya sería verificar eh si usted tiene de pronto el archivo MD o no sé lo que

**daniel Mateo ballesteros molina:** Veamos.

**Carlos Alberto Barriga Gamez:** sea que haya generado de estimación de costos para si algo yo también tratar de unificar modificar cositas eh ya para los Word o lo que sea, al menos para lo del acta de constitucional. Ay, estimación costos porque veo que se subió un PDF, pero sí que tiene los archivos MD, digamos de PF, de la estimación de de costos,

**daniel Mateo ballesteros molina:** Sí, de hecho ese no

**Carlos Alberto Barriga Gamez:** si de pronto los puede subir o si hasta el genero Word. bien como para pegar así más directo diagramas alternativas arquitectura u no se mierder ver. Aquí tenemos la hexagonal que sí está en Words.

### **02:54:06** {#02:54:06}

**Carlos Alberto Barriga Gamez:** Ah, no, pero es como la descripción de todo. Si esa la descripción de la arquitectura como tal, articulación. Y creo que de momento no está la

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** eh la estimación de la de la hexagonal par o sí no creo que no está la descripción de la arquitectura hexagonal en Word y PF y solamente la estimación de puntos de función, no la de de casos de uso.

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** Sí, se puede subir eso. Entonces, esp ya. Entonces, en ese sentido, parece, pues si quiere yo pues usted sube esas cositas y y yo trato de ahorita o si no es mañana de pronto unificar cosas en el acta de Constitución, sino igual ahí vamos hablando eh pues de las est de la estimación, digamos, y unificar las otras las estimaciones, si le parece.

**daniel Mateo ballesteros molina:** Ya, de acuerdo. Y generemos igual la presentación. Creo que está chévere que le hagamos una presentación de eso y moví a ver qué hay.

### **02:56:14** {#02:56:14}

**Carlos Alberto Barriga Gamez:** No sé qué qué otra cosa le íbamos a presentar a él.

**daniel Mateo ballesteros molina:** Ay,

**Carlos Alberto Barriga Gamez:** No sé si

**daniel Mateo ballesteros molina:** sí. ¿Quieres que hagamos una lista rapidito de eso?

**Carlos Alberto Barriga Gamez:** porque nosotros ya habamos definido que o yo tenía por aquí un mensaje de en el grupo de WhatsApp que lo próximo, bueno, está en este mensaje, lo próximo a mostrarle a Elio era eh las arquitecturas con estimación, la firma del acta la Constitución, o sea, ya sería mandársela antes de esa reunión, pues este la mandarle la firma, perdón, el acta de constitución antes ya para hablar de dudas de eso y sería las preguntas del primer sprintarse,

**daniel Mateo ballesteros molina:** Yo no sé si ese man escrito algo, ya nos habrá enviado el feedback, que yo no creo,

**Carlos Alberto Barriga Gamez:** la verdad yo no creo, siento como que

**daniel Mateo ballesteros molina:** que eso ese supuesto feedback es un ese feedback está en esa

**Carlos Alberto Barriga Gamez:** no están no está entre nosotros,

**daniel Mateo ballesteros molina:** habitación.

### **02:57:22** {#02:57:22}

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** e sería algo muy rápido. O sea, algo muy corto que puede ser más sencillo. Es que a ver qué qué sirve también usted le mandó un montón de documentos,

**daniel Mateo ballesteros molina:** No,

**Carlos Alberto Barriga Gamez:** el de así todo en completo.

**daniel Mateo ballesteros molina:** sí.

**Carlos Alberto Barriga Gamez:** Pero eh siento que de pronto para que él haga un feedback rápido podemos enviarle cosas como más corticas, por ejemplo, presentaciones o cosas así, no sé. Oh, fin. A ver, digamos que además de eso que ya acabo de mencionar, ¿qué otra cosa se le puede mostrar? Dimos que era el acta de constitución, las arquitecturas y las preguntas Primer screen. Entonces, M. Hablando de cosas de documentos, hasta podría ser buena opción dejar subios todos esos documentos en el en el gira.

**daniel Mateo ballesteros molina:** Ay, el yo me olvidado esa joda.

**Carlos Alberto Barriga Gamez:** Yo creo que deberíamos en las reuniones agarrar y tener ese giro abierto y simplemente uno poner uno mismo poner la tarea y ya para dejar las tareas asignadas ahí,

### **03:01:40** {#03:01:40}

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** porque si no seguimos asignando tareas en WhatsApp y se pierden y no queda videos. Entonces, no sé, parece creo que ya, o sea, al menos esto arquitecturas creo que ya es bastante trabajo para su semana o al menos hasta la reunión para tratar de tener unificado eso el martes, enviárselo digamos el martes y que si el digo que de pronto era el jueves la reunión, no fue claro, pero el martes no a medio que no.

**daniel Mateo ballesteros molina:** Entiendo que lo que yo entiendo es que el martes se entrega esto, o sea, él abre el espacio en el aula y y lo desplegamos. Hm.

**Carlos Alberto Barriga Gamez:** Y ahí sería bueno pues tener eso listo y preguntarle una vez a ver pues si se le mueve las otras arquitecturas en la reunión con él o no. Al menos para este día también la idea ya sería de enviar el acta de constitución para que él la revise y la firme y hablar de lo que ya habamos definido en el WhatsApp en ese mensaj que acaba de ponerle un punto que hablemos

**daniel Mateo ballesteros molina:** Ya, de acuerdo. No.

**Carlos Alberto Barriga Gamez:** de de esa acta de constitución de las arquitecturas, los previos y preguntarle cosas de primero que no puedo decir así. M. porque sí creo que es bastante trabajo, o sea, yo creo que quedamos así. Entonces, si si le parece es porfa sube lo de los documentos, digamos, lo que tenga de las dos estimaciones e al trarse y yo reviso eso mañana para unir cositas en los documentos y que unemos con lo de lo de ellos.

**daniel Mateo ballesteros molina:** De acuerdo.

**Carlos Alberto Barriga Gamez:** Entonces si finalizamos la reistamos

**daniel Mateo ballesteros molina:** Bueno, nada, ale pues. Ojo por ahí. Entonces, así nos movemos ya. Buenas noches.

**Carlos Alberto Barriga Gamez:** descanso chao. No.

### **La transcripción finalizó después de 03:05:06**

*Esta transcripción editable se generó por computadora y puede contener errores. Los usuarios también pueden cambiar el texto después de que se cree.*