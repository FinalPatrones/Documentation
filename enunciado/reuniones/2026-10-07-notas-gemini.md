# **📝 Las notas**

oct 8, 2026

## **Reunión del 7 oct 2026 a las 20:10 GMT-05:00**

Registros de la reunión [Transcripción](https://docs.google.com/document/d/1dNFjbRuF_iVLjFvND42tuVn0j7jz8WzUmi39BDn__oA/edit?usp=drive_web&tab=t.8inlddxt04lj) 

### **Resumen**

Revisión de arquitectura con integración de Alpaca y metodologías ágiles

**Integración y simulación con Alpaca**  
Evaluación de la API de Alpaca para la ejecución de órdenes y uso de papel de comercio para simulaciones financieras.

**Análisis de escenarios y seguridad**  
Discusión sobre la complejidad de los requerimientos y priorización de un producto mínimo viable.

**Metodología y gestión de tareas**  
Definición de un esquema de trabajo ágil y configuración de herramientas para la administración del proyecto.

### **Decisiones**

## Requiere más debate

* **Definición del cálculo de incremento porcentual** Se difiere la determinación exacta de cómo calcular el incremento del 15% en acciones compradas en múltiples fechas para consultarla con el profesor.

* **Definición pendiente de la metodología ágil** El equipo aplazó la decisión final sobre el uso de Scrum modificado u otra metodología ágil para debatirla y definirla en la siguiente sesión.

## Acordada

* **Limitación de comportamientos sospechosos en el alcance** El equipo acordó limitar el alcance del proyecto proponiendo implementar únicamente un par de comportamientos sospechosos para evitar una sobrecarga de trabajo.

* **Implementación de notificaciones de precios por rangos** El grupo acordó que las notificaciones de precios objetivo funcionen mediante escalones o intervalos fijos en lugar de valores exactos personalizados.

* **Uso de correo electrónico para notificaciones** El equipo decidió utilizar el correo electrónico como canal de notificación principal para los usuarios en lugar de mensajes directos al celular.

* **Prohibición de garantizar seguridad absoluta** Se establece que ningún documento del proyecto debe asegurar o garantizar la seguridad de manera absoluta.

* **Limitación de detección de manipulación de mercado** Se define limitar el alcance de las reglas de cumplimiento para la manipulación de mercado exclusivamente a las prácticas de spoofing y wash trading.

* **Generación bajo demanda de reportes empresariales** Se acuerda que los reportes empresariales se generarán en tiempo real mediante la activación de un botón por parte del usuario.

* **Priorización de funcionalidades centrales y MVP** El grupo acordó enfocar el desarrollo inicial en las funcionalidades centrales y un producto mínimo viable antes de agregar componentes adicionales.

### **Próximos pasos**

- [ ] \[Laura Culma\] Enviar documentación Alpaca: Compartir con el equipo la información recopilada sobre la API de Alpaca. Este envío permitirá que todos los integrantes tengan el mismo contexto técnico.

- [ ] \[Laura Culma\] Recopilar preguntas profesor: Compilar la lista definitiva de dudas técnicas y financieras. Estas preguntas se presentarán al profesor durante la primera reunión.

- [ ] \[El grupo\] Evaluar escenarios proyecto: Calificar la dificultad de cada escenario del proyecto para definir el alcance mínimo viable. Esta evaluación permitirá priorizar las funcionalidades para el cronograma.

- [ ] \[El grupo\] Preparar Acta Constitución: Redactar el borrador del Acta de Constitución del proyecto que incluya objetivos, metodología, roles y estructura en Jira. Este documento debe estar listo para la reunión del martes.

- [ ] \[El grupo\] Recopilar preguntas para el profesor: Recopilar las preguntas clave para el profesor sobre los escenarios, incluyendo la forma de calcular el aumento del 15 por ciento en el escenario 4, la parametrización del nivel de riesgo y objetivos financieros en el escenario 6, y los permisos del comisionista en el mismo escenario.

- [ ] \[Laura Culma\] Registrar puntuaciones de dificultad: Documentar las puntuaciones de dificultad asignadas a cada uno de los escenarios analizados durante la sesión.

- [ ] \[El grupo\] Consultar estado revisión: Consultar al profesor sobre la lógica del estado en revisión para las órdenes de mercado y su diferencia con el estado pendiente.

- [ ] \[El grupo\] Investigar irregularidades: Investigar y definir casos de prácticas irregulares como el spoofing y wash trading para implementar en el módulo de auditoría.

- [ ] \[El grupo\] Verificar bolsas Alpaca: Identificar qué bolsas internacionales están disponibles para su integración a través de la API de Alpaca.

- [ ] \[daniel Mateo ballesteros molina\] Probar Alpaca: Descargar y realizar pruebas iniciales con la API de Alpaca para explorar sus funcionalidades.

- [ ] \[El grupo\] Definir entregables: Definir el cronograma del proyecto y redactar el acta de constitución durante la próxima reunión.

- [ ] \[El grupo\] Elegir metodología: Definir la metodología de trabajo a utilizar, ya sea Scrum modificado u otra alternativa ágil.

- [ ] \[daniel Mateo ballesteros molina\] Enviar acta: Enviar el acta cruda de la reunión durante la mañana.

- [ ] \[daniel Mateo ballesteros molina\] Presentar formato: Presentar una propuesta de formato estandarizado para las actas de reuniones internas.

- [ ] \[El grupo\] Iniciar Jira: Configurar Jira con las tareas identificadas para realizar el seguimiento del flujo del proyecto.

- [ ] \[El grupo\] Desarrollar cronogramas: Plantear 3 opciones de cronograma evaluando la inclusión o no de los escenarios analizados.

- [ ] \[El grupo\] Evaluar APIs: Revisar las APIs sugeridas para determinar cuál es la más conveniente para el proyecto.

- [ ] \[El grupo\] Asignar responsabilidades: Establecer los frentes de trabajo y asignar las responsabilidades de frontend, backend y arquitectura entre los integrantes.

- [ ] \[daniel Mateo ballesteros molina\] Contratar servidor: Contratar la máquina virtual requerida para el despliegue del aplicativo y compartir las credenciales de acceso SSH.

### **Detalles**

**Integración de Alpaca para la gestión de fondos y órdenes**: Carlos Alberto Barriga Gamez plantea dudas sobre el manejo de fondos a través de un tercero mediante la API de Alpaca, y daniel Mateo ballesteros molina cuestiona si Alpaca maneja el saldo de los usuarios o la compraventa de acciones ([00:00:06](#00:00:06)). Carlos Alberto Barriga Gamez aclara que la plataforma web actuará como intermediaria utilizando la API de Alpaca para obtener datos en tiempo real y ejecutar las órdenes de los usuarios ([00:01:33](#00:01:33)). Laura Culma consulta a una inteligencia artificial y confirma que Alpaca facilita la creación de cuentas vinculadas para una gestión segura y el cumplimiento normativo, mientras que las órdenes se ejecutan mediante API y las interacciones se centralizan con Splunk o Elastic Search ([00:04:13](#00:04:13)).

---

**Entorno de simulación Paper Trading y registro de eventos**: Laura Culma investiga y confirma que Alpaca ofrece un entorno gratuito llamado paper trading que permite simular operaciones con dinero ficticio ([00:08:03](#00:08:03)). Carlos Alberto Barriga Gamez y Laura Culma discuten el almacenamiento de registros utilizando Splunk y Elastic Search para detectar patrones sospechosos y reversar transacciones ([00:09:04](#00:09:04)).

---

**Definición de comportamientos sospechosos y alcance del proyecto**: daniel Mateo ballesteros molina y Laura Culma debaten sobre cómo definir y parametrizar actividades sospechosas, como múltiples peticiones o transacciones rápidas ([00:10:16](#00:10:16)). Laura Culma y Carlos Alberto Barriga Gamez proponen negociar con el cliente Elio para incluir únicamente dos comportamientos sospechosos debido a limitaciones de tiempo y evitar una sobrecarga en el alcance del proyecto ([00:12:28](#00:12:28)).

---

**Análisis de perfilamiento de usuarios y comisionistas**: daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez discuten el caso de uso donde un comisionista asesora a un inversionista y se realiza un perfilamiento de riesgo y preferencias ([00:15:23](#00:15:23)). Carlos Alberto Barriga Gamez señala que la plataforma web debe ser adaptable según los conocimientos, nivel de riesgo e intereses sectoriales de cada usuario ([00:18:04](#00:18:04)).

---

**Evaluación de escenarios y priorización de requerimientos**: daniel Mateo ballesteros molina propone revisar los escenarios planteados uno por uno para determinar cuáles asumir ([00:22:25](#00:22:25)). Laura Culma apoya la revisión detallada y expresa preferencia por no implementar todos los escenarios debido a la dificultad técnica y al riesgo de incumplir las entregas al cliente ([00:23:35](#00:23:35)). Carlos Alberto Barriga Gamez sugiere priorizar un producto mínimo viable e incorporar gradualmente funcionalidades más complejas en cada sprint ([00:24:32](#00:24:32)).

---

**Definición de metodología ágil y organización de roles**: Laura Culma pregunta por la metodología a utilizar, y Carlos Alberto Barriga Gamez recuerda que los roles del equipo rotarán semanalmente, incluyendo el rol de Product Owner para interactuar con el cliente ([00:25:44](#00:25:44)). El grupo discute la preparación del correo y el acta de constitución para la primera reunión con el cliente programada para el martes 13 ([00:26:45](#00:26:45)) ([00:30:33](#00:30:33)).

---

**Restricciones de tiempo y frentes de trabajo**: daniel Mateo ballesteros molina calcula que existen siete reuniones totales, lo que deja un tiempo ajustado de cinco semanas de desarrollo efectivo distribuidas en cinco frentes de trabajo (compra y venta, históricos, trazabilidad, administración y prevención de fraude) ([00:30:33](#00:30:33)). Laura Culma anota preguntas clave sobre requerimientos adicionales para consultar al profesor ([00:29:23](#00:29:23)).

---

**Independencia del desarrollo frente a la firma del acta**: Laura Culma y Carlos Alberto Barriga Gamez concluyen que el equipo puede iniciar el desarrollo de las funcionalidades básicas (como registro, autenticación e integración con Alpaca) aun si el acta de constitución no ha sido formalmente firmada por el cliente ([00:38:44](#00:38:44)). Carlos Alberto Barriga Gamez destaca que el documento y el cronograma se ajustarán iterativamente mediante las actas de reunión ([00:41:25](#00:41:25)).

---

**Calificación de dificultad de los escenarios adicionales**: daniel Mateo ballesteros molina y Laura Culma acuerdan evaluar los escenarios adicionales asignándoles una calificación de dificultad (bajo, medio, alto) para contrastarla con la valoración de la inteligencia artificial y seleccionar cuáles implementar ([00:42:21](#00:42:21)).

---

**Análisis técnico del Escenario 1 y requerimientos de arquitectura**: daniel Mateo ballesteros molina analiza el Escenario 1 sobre un usuario principiante que configura alertas de precios objetivo, advirtiendo sobre la alta complejidad de mantener un servicio en segundo plano consultando constantemente a la API de Alpaca para múltiples empresas y usuarios ([00:43:21](#00:43:21)) ([00:46:57](#00:46:57)). daniel Mateo ballesteros molina y Alejandro Nuñez proponen el uso de una arquitectura de microservicios, combinando bases de datos SQL para datos estructurados (usuarios, permisos, históricos) y NoSQL para registros y trazabilidad ([00:49:13](#00:49:13)).

---

**Evaluación del Escenario 2 sobre compra de acciones**: daniel Mateo ballesteros molina y Laura Culma revisan el Escenario 2 donde una inversionista con experiencia compra 10 acciones de Tesla por 2500 tras verificar sus fondos disponibles, clasificando esta funcionalidad con una dificultad media ([00:52:25](#00:52:25)).

---

**Evaluación del Escenario 3 sobre alertas de precios**: daniel Mateo ballesteros molina, Laura Culma y Carlos Alberto Barriga Gamez analizan el Escenario 3 sobre un trader que configura una alerta para acciones de Amazon cuando el precio cae por debajo de 3000, debatiendo si las notificaciones deben enviarse por correo electrónico o celular, y concluyendo que el correo es más viable de implementar ([00:54:42](#00:54:42)).

---

**Cálculo de incremento porcentual en el portafolio de acciones**: daniel Mateo ballesteros molina plantea el problema de cómo determinar si las acciones totales de un portafolio han aumentado un 15% cuando un usuario adquiere acciones de la misma compañía en diferentes momentos y precios ([00:57:53](#00:57:53)) ([01:00:09](#01:00:09)). Laura Culma argumenta que el programa no debe notificar un porcentaje global complejo, sino mostrar en la página un listado con el precio base de compra y un botón para calcular el aumento actual de cada acción ([00:57:53](#00:57:53)) ([01:01:09](#01:01:09)). Carlos Alberto Barriga Gamez coincide en que la evaluación se realiza por separado para cada acción individual, verificando el precio actual mediante una API ([00:59:13](#00:59:13)) ([01:03:11](#01:03:11)). Se decide plantear una pregunta formal al profesor para aclarar cómo se determina exactamente dicho incremento porcentual ([01:05:16](#01:05:16)).

---

**Autenticación de doble factor y terminología de seguridad**: daniel Mateo ballesteros molina presenta el escenario cinco, donde un usuario accede al sistema mediante un código de verificación enviado por correo electrónico o celular para asegurar una capa adicional de protección. Alejandro Nuñez califica la complejidad de esta funcionalidad como baja. daniel Mateo ballesteros molina advierte que en ningún documento del proyecto se debe afirmar que el sistema "asegura" seguridad, ya que es un término peligroso e inalcanzable, prefiriendo indicar que se vela o se apunta hacia la seguridad. Los participantes acuerdan clasificar la complejidad como baja ([01:06:37](#01:06:37)).

---

**Gestión de comisionistas y definición de perfiles de inversión**: daniel Mateo ballesteros molina introduce el escenario seis, en el cual una inversionista contrata a un comisionista certificado (Carlos) a través de la plataforma para gestionar su portafolio ([01:07:47](#01:07:47)). Carlos sugiere diversificar invirtiendo en sectores tecnológicos y energéticos, proponiendo comprar 50 acciones de Apple y 30 acciones de ExxonMobil ([01:08:50](#01:08:50)). Se discute cómo se mide el nivel de riesgo: Carlos Alberto Barriga Gamez y Alejandro Nuñez debaten si el riesgo es un atributo del usuario o una apreciación humana del comisionista ([01:10:11](#01:10:11)), mientras que Laura Culma propone parametrizar los parámetros de riesgo en la plataforma ([01:11:08](#01:11:08)). daniel Mateo ballesteros molina plantea dudas sobre la duración de la relación con el comisionista y si se permiten aprobaciones parciales de las órdenes sugeridas ([01:12:10](#01:12:10)) ([01:14:21](#01:14:21)). Se concluye que el comisionista opera bajo permisos específicos para ejecutar transacciones con el dinero del usuario previa aceptación, calificando la complejidad como alta ([01:18:52](#01:18:52)).

---

**Modelo de comisiones y distribución de pagos por intermediación**: Laura Culma y Carlos Alberto Barriga Gamez abordan el cobro de una comisión del 2% por cada compra y venta realizada con la intermediación de un comisionista. Carlos Alberto Barriga Gamez detalla que el 2% se divide en un 60% destinado a los dueños de la plataforma (acciones UD) y un 40% destinado al comisionista. Se determina que el sistema debe realizar verificaciones para asegurar que el usuario disponga de saldo suficiente tanto para la adquisición de los activos como para cubrir los porcentajes de comisión de la empresa y del comisionista ([01:13:19](#01:13:19)) ([01:18:52](#01:18:52)).

---

**Actualización de horarios de mercados internacionales y gestión de órdenes pendientes**: daniel Mateo ballesteros molina presenta el escenario siete, donde un administrador del sistema actualiza los horarios de operación debido a un feriado nacional en la bolsa de Tokio (TSE) y activa notificaciones automáticas para los usuarios suscritos ([01:23:38](#01:23:38)). Laura Culma cuestiona por qué las órdenes pendientes cambian su estado a "en revisión" ante un cambio de horario ([01:24:51](#01:24:51)). Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina explican que si un mercado está cerrado, la orden queda en cola y el cambio de precio durante la espera puede requerir revisión antes de procesar el pago ([01:26:11](#01:26:11)) ([01:28:20](#01:28:20)). Los participantes concluyen que la funcionalidad es obligatoria y de baja complejidad, acordando consultar la duda sobre el estado de revisión ([01:24:51](#01:24:51)) ([01:30:27](#01:30:27)).

---

**Auditoría legal y detección de prácticas de manipulación de mercado**: daniel Mateo ballesteros molina expone el escenario ocho, donde una responsable del área legal recibe una alerta del equipo de cumplimiento sobre un usuario que ejecutó un volumen inusualmente alto de órdenes en un período corto, requiriendo una revisión en el módulo de auditoría con datos de los últimos 30 días ([01:30:27](#01:30:27)). Carlos Alberto Barriga Gamez discute los riesgos de manipulación de mercado ([01:31:35](#01:31:35)). daniel Mateo ballesteros molina propone limitar el alcance técnico a dos disparadores estadísticos basados en la media aritmética y la desviación estándar: el spoofing (lanzamiento de órdenes falsas) y el wash trading (autocompra para simular volumen) ([01:35:11](#01:35:11)) ([01:37:26](#01:37:26)). Laura Culma y el equipo coinciden en calificar la complejidad como media y en investigar las prácticas irregulares aplicables ([01:34:05](#01:34:05)) ([01:36:26](#01:36:26)).

---

**Compatibilidad de bolsas internacionales con la API de Alpaca**: Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina señalan la necesidad de verificar con qué bolsas internacionales cuenta la herramienta tercerizada Alpaca, advirtiendo que el sistema no puede comprometerse con mercados que dicha plataforma no soporte ([01:38:38](#01:38:38)).

---

**Reportes gerenciales y tablero de indicadores financieros**: daniel Mateo ballesteros molina presenta el escenario nueve, donde un miembro de la junta directiva solicita un informe trimestral y un resumen detallado del desempeño del sistema que incluya métricas como usuarios activos, volumen total de transacciones, comisiones y crecimiento de nuevos usuarios ([01:39:55](#01:39:55)). El equipo de administración utiliza un módulo de reportes empresariales con un tablero que presenta gráficos de crecimiento e ingresos. La junta directiva evalúa los datos y propone priorizar herramientas para traders e invertir en marketing en mercados de bajo crecimiento ([01:41:14](#01:41:14)). Carlos Alberto Barriga Gamez y Laura Culma discuten si los reportes se generan en tiempo real o mediante lotes nocturnos, concluyendo que se generan en tiempo real al presionar un botón ([01:43:27](#01:43:27)). La complejidad se califica como baja ([01:42:18](#01:42:18)) ([01:45:51](#01:45:51)).

---

**Cancelación de órdenes de mercado y gestión de precios en tiempo real**: daniel Mateo ballesteros molina presenta el escenario diez, donde un usuario coloca una orden de mercado (market order) para comprar 20 acciones de Tesla (TSLA) a un precio estimado de 250 dólares por acción, pero al subir el precio rápidamente a 260 dólares decide cancelar la orden antes de su ejecución. El usuario accede a su historial, identifica la orden pendiente y selecciona cancelar, tras lo cual la plataforma valida que no haya sido procesada, cancela la orden y libera el saldo reservado ([01:45:51](#01:45:51)). Carlos Alberto Barriga Gamez y daniel Mateo ballesteros molina analizan si la API de Alpaca permite esta reversión y cómo funciona el monitoreo dinámico del precio ([01:47:00](#01:47:00)). Se concluye que la API permite cancelar órdenes si aún no han sido procesadas, y la complejidad se cataloga como media ([01:49:44](#01:49:44)).

---

**Requerimientos transversales de trazabilidad, notificaciones y seguridad**: daniel Mateo ballesteros molina resume los requerimientos obligatorios adicionales del sistema, los cuales incluyen trazabilidad detallada de eventos con persistencia diaria en bases de datos como MongoDB, envío de notificaciones personalizadas para garantizar transparencia sobre estados de transacciones y fluctuaciones de precios, y cumplimiento de regulaciones financieras internacionales mediante auditorías y recolección estructurada de eventos ([01:52:50](#01:52:50)).

---

**Requisitos y reglas de operación del sistema**: El problema principal consistió en definir el funcionamiento de las órdenes, estados, validaciones y restricciones de seguridad del sistema de trading. daniel Mateo ballesteros molina explicó que las órdenes generadas fuera del horario establecido se encolan para su procesamiento el siguiente día hábil ([01:56:18](#01:56:18)) ([01:58:51](#01:58:51)). Carlos Alberto Barriga Gamez describió el uso de órdenes limitadas, ejemplificando con la compra de acciones de Microsoft bajo un precio específico ([01:57:29](#01:57:29)). Se discutió el uso de APIs oficiales como Bloomberg, Alpaca, Alpha Vantage, Polygon io y Tradier, la necesidad de autenticación multifactor (MFA), y que el sistema soporte hasta 5,000 usuarios con 100 usuarios concurrentes sin superar los 2 segundos en tiempos de respuesta ([01:58:51](#01:58:51)). Asimismo, se establecieron reglas de compra y venta, generando un debate entre daniel Mateo ballesteros molina y Carlos Alberto Barriga Gamez sobre si la regla de los 5 segundos correspondía a un temporizador de confirmación para el usuario o al tiempo de procesamiento del sistema ([02:00:05](#02:00:05)). Como consenso, dejaron una pregunta anotada para aclarar la naturaleza exacta de dichos 5 segundos ([02:02:27](#02:02:27)).

---

**Programación de la siguiente reunión**: El problema radicó en la necesidad de organizar los entregables, cronogramas y el acta de constitución con base en la información revisada. Laura Culma manifestó cansancio, lo que motivó a daniel Mateo ballesteros molina a proponer una reunión al día siguiente en el horario de 5:00 PM a 7:00 PM. Alejandro Nuñez, Laura Culma y Carlos Alberto Barriga Gamez estuvieron de acuerdo con la propuesta de horario ([02:04:23](#02:04:23)). Adicionalmente, Carlos Alberto Barriga Gamez comentó que utilizó inteligencia artificial para generar una propuesta de planeación y cronograma semanal ([02:05:36](#02:05:36)). El consenso fue autoconvocarse al día siguiente en el horario acordado para debatir y procesar la información del documento ([02:04:23](#02:04:23)).

---

**Metodología ágil y frecuencia de reuniones**: El problema giró en torno a la viabilidad de aplicar la metodología Scrum y realizar reuniones diarias ("dailies") debido a las múltiples ocupaciones del equipo. Carlos Alberto Barriga Gamez argumentó que Scrum exige un avance diario reportado, lo cual demanda un ritmo muy alto de trabajo. daniel Mateo ballesteros molina indicó que reportar un estado de "no he avanzado" es una respuesta válida en dichos espacios ([02:06:44](#02:06:44)) ([02:09:26](#02:09:26)). Laura Culma propuso reunirse día de por medio, a lo que daniel Mateo ballesteros molina sugirió los lunes, miércoles y viernes una semana, y martes y jueves la siguiente ([02:08:03](#02:08:03)). Carlos Alberto Barriga Gamez propuso definir formalmente un Scrum modificado dado que las llamadas diarias completas no se ajustan a la disponibilidad del grupo ([02:09:26](#02:09:26)). El consenso fue llevar esta propuesta de Scrum modificado a la sesión del día siguiente para tomar una decisión definitiva ([02:10:51](#02:10:51)).

---

**Formato de actas internas, configuración de Jira y cronograma**: El problema consistió en la ausencia de un formato predefinido para actas internas en los anexos y la necesidad de estructurar las tareas del proyecto. daniel Mateo ballesteros molina señaló que solo se cuenta con un formato de actas con el cliente, por lo que tendrían que construir el documento interno. Carlos Alberto Barriga Gamez propuso iniciar la plataforma Jira para gestionar el flujo de tareas ([02:12:03](#02:12:03)). daniel Mateo ballesteros molina sugirió plantear múltiples cronogramas, mientras que Carlos Alberto Barriga Gamez enfatizó la importancia de priorizar las funcionalidades centrales y un producto mínimo viable ([02:14:16](#02:14:16)). El consenso fue revisar los formatos, iniciar la configuración en Jira y presentar propuestas de cronograma en la reunión del día siguiente ([02:12:03](#02:12:03)) ([02:15:46](#02:15:46)).

---

**Evaluación de API, servidor de pruebas y despliegue**: El problema principal fue la selección de la API adecuada y la estructuración del entorno de pruebas y despliegue del aplicativo. daniel Mateo ballesteros molina sugirió revisar las cinco opciones de API propuestas, destacando a Alpaca. Asimismo, daniel Mateo ballesteros molina afirmó que se requiere un servidor de pruebas y un entorno desplegable en local host, proponiendo contratar una máquina virtual y compartir las credenciales de protocolo seguro de comandos (SSH). Carlos Alberto Barriga Gamez confirmó que la aplicación web podrá ser accesible mediante una dirección IP. El consenso fue investigar las opciones de API y gestionar el servidor virtual y las herramientas de desarrollo en la próxima sesión ([02:17:10](#02:17:10)) ([02:19:23](#02:19:23)).

*Revisa las notas de Gemini para asegurarte de que sean precisas. [Obtén sugerencias y descubre cómo Gemini toma notas](https://support.google.com/meet/answer/14754931)*

*Cómo es la calidad de **estas notas específicas?** [Responde una breve encuesta](https://google.qualtrics.com/jfe/form/SV_5bXzKQfylMIhSXc?confid=lZ0f1Brbkgp3I3s9Y-2-DxIYOBEQAjIGCIoCIAAYAQg&detailLevel=standard&hasImages=False&entryPoint=footerMain&isGoogler=False) para darnos tu opinión; por ejemplo, cuán útiles te resultaron las notas.*

# **📖 Transcripción**

oct 8, 2026

## **Reunión del 7 oct 2026 a las 20:10 GMT-05:00 \- Transcripción**

### **00:00:06** {#00:00:06}

**Carlos Alberto Barriga Gamez:** Era este párrafo que el equipo fundadores tiene algunas preocupaciones respecto al manejo de fondos, por lo que uno de los ingenieros propone dejar la gestión de fondos en menos de un tercero. Un aliado para la solución alpaca donde acciones sube facilitará la integración para la creación de una cuenta para el nuevo usuario registrado, lo que permitirá un mayor control de los fondos y una capa extra de seguridad para el usuario de confianza. Espera que acciones sub un proceso para esta operación.

**daniel Mateo ballesteros molina:** Sí, pero no me queda tan claro entonces qué es alpaca porque fondos yo estaba leyendo más adelante que los usuarios tienen como una cuenta que meten la plata y tienen un saldo, ¿no? Hm. Entonces, no sé si ese saldo es el que maneja el PACA y la reducción y la salida y ta ta ta o si es el que compra y vende las acciones. Porque digamos el primer caso de uso que nos proponen, el primero primerito dice la compra de acciones y la venta de acciones.

### **00:01:33** {#00:01:33}

**Carlos Alberto Barriga Gamez:** Yeah.

**daniel Mateo ballesteros molina:** Entonces es como una funcionalidad el vender acciones. Es decir, Apple tiene 10 acciones. Hm.

**Carlos Alberto Barriga Gamez:** Pero en venderlas es en el sentido de de yo como inversionista vender mis acciones. Sí, sí me va a entender. O sea, eh yo compré 10 acciones de Apple y después las quiero vender porque el precio está mayor, entonces las vendo. Lo que entiendo es que si alpaca es como un servicio tercerizado que tiene, o sea, creo que es un API que tiene como la información de de las acciones así en tiempo real y supongo que se puede jugar con eso para hacer en teoría como la compra. De ahí sí como que se obtienen los datos, pero sí es que es eso, como que uno es esa plataforma, lo que uno va a hacer, esa plataforma web va a ser como un un intermediario entre el usuario y el mercado. Sí. Entonces, pues la persona tendrá unos fondos ahí, un dinero y eh pues decir a qué acción invertir o algo.

### **00:02:52**

**Carlos Alberto Barriga Gamez:** Y con eso e pues básicamente se le da, no sé, comprar y eso ya se le pasa al paca, supongo, algo así, no sé, y se compra, no sé, no sé qué te diré los demás.

**Alejandro Nuñez:** Pues sí, yo la verdad entendí algo parecido.

**daniel Mateo ballesteros molina:** O sea,

**Laura Culma:** No.

**daniel Mateo ballesteros molina:** que alpaca va a tener como una serie de points que nos digan cosas como, "La bolsa de Nueva York votó tantas acciones, eh, la bolsa de Tokio votó tantas acciones y a partir de ahí las compremos."

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** O sea,

**Carlos Alberto Barriga Gamez:** con n precios si tiene,

**daniel Mateo ballesteros molina:** Ok.

**Carlos Alberto Barriga Gamez:** digamos, tales precios, eh, y con esa información esos eso lo va a tomar eh la página web que estamos haciendo nosotros para hacer como todo, ciclos dashboards bonitos o todo como el listado de las acciones que hay o las notificaciones de cuando una acción está, el precio que quiero yo para comprarla y pues en teoría como que el usuario le da comprar y eso se le envía como en teoría ser ese servicio tercerizado.

### **00:04:13** {#00:04:13}

**Alejandro Nuñez:** He.

**Carlos Alberto Barriga Gamez:** creo. Y ya después, no sé, supongo que devuelve algún devuelve algo a nuestra página web y ya pues le aparece el usuario como compra la acción.

**Laura Culma:** Eh, pues yo estoy buscando justo en este en este momento eso y dice eh sirve para la gestión segura de fondos. Tercerización, creación de cuentas. Cuando un nuevo usuario se registra en la plataforma web de acciones UD, el sistema debe conectarse con alpaca para facilitar la creación de una cuenta de fondos vinculadas. Control y confianza.

**daniel Mateo ballesteros molina:** Hm.

**Laura Culma:** En lugar de que acciones UD almacene o custodia el dinero directamente, la gestión infraestructura de los fondos se queda en manos de Alpaca. Esto añade una capa extra de seguridad para que los traders y para que los traders y cumple con los con normativas del sector financiero. Dos, ejecución automatizada de órdenes, trading, intermediación de mercado. La compra y venta de acciones de mercados internacionales, como pues los mencionan en el texto, no se hace de manera directa. Acciones UD actúa como la interfaz, pero la ejecución real de las órdenes se solicita al Palca a través de sus APIs.

### **00:05:34**

**Laura Culma:** Flujo de comisionistas. Cuando un usuario opera con la asesoría de un comisionista, como en los escenarios que ponen, el comisionista analiza y firma la propuesta en el sistema. Acto seguido, el software envía las órdenes al mercado consumiendo la API de ejecución de órdenes de Alpaca. Cancelaciones. Si un usuario se arrepiente de una orden pendiente, como en el escenario 10, el sistema debe validar mediante la API si la orden sigue pendiente de la ejecución en los servidores de alpaca para frenarla y liberar inmediatamente el saldo. Y pone tres, considerar las consideraciones de diseño. Para el desarrollo de la arquitectura de software de este proyecto, la integración con ALPACA implica que deben diseñar diseñar uno módulos de integración o servicios getaways, componentes de código encargados exclusivamente de mapear los datos de tu sistema hacia los formatos que requiere la API de Alpaca. procesamientos de comisiones. Antes o después de enviar la orden alpaca, tu sistema debe calcular y esglosar el cobro del 2% de comisión parametizable repartido entre acciones UDA y el comisionista se aplica aplicando el redondeo a dos cifras decimales.

### **00:06:52**

**Laura Culma:** Trazabilidad integral. Cada interacción respuesta a éxito o fallo proveniente de la API alpaca debe quedar registrada de forma centralizada usando herramientas como Splunk o Elastic Search para auditorías y controles de fraudes. Eso dice

**Carlos Alberto Barriga Gamez:** También me acuerdo que como que al momento en que se creaba la cuenta en, ¿cómo es se llama? Acciones también se crea una cuenta o se facilita como la creación de cuentas. Sí, se crea una cuenta al tiempo en alpaca, algo así. Y pues eso que es como un intermediario nuestra página.

**daniel Mateo ballesteros molina:** Ya nuestra página la función. Ah, bueno. No, pero Laura, ¿tú de dónde sacaste eso?

**Laura Culma:** Eh, se lo pregunté a Gemini básicamente cómo funciona la API alpaca y le pasé, bueno, es que corté el documento de solo los escenarios antes de como todos los mercados que pone y eso y se lo envié y le pregunté que cómo se implementa el PACA en pues el proyecto y básicamente me envió eso.

**daniel Mateo ballesteros molina:** Ah, ya.

### **00:08:03** {#00:08:03}

**Laura Culma:** Si quieren se los envío al grupo para que igual lo tengan ahí porque creo que igual Click.

**Carlos Alberto Barriga Gamez:** y la cosa es que no sé, o sea, creo que, o sea, por lo que veo en Internet si es como una una API que sí utilizan como para hacer para operar con acciones. Entonces, no sé, ¿la usamos realmente o es como una simulación de eso? No sé.

**daniel Mateo ballesteros molina:** H

**Carlos Alberto Barriga Gamez:** M.

**Laura Culma:** Ya le pregunto si quieres la idea de una vez porque tenía esa duda también de si es con datos reales como que tendremos que comprar acciones pequeñas para probarlo o algo así.

**Alejandro Nuñez:** Pues normalmente eso debe tener como un modo prueba o algo así, digamos, con lo de Stripe, que es digamos el pres que la membresía se maneje se maneje con Stripe, pues Stripe se puede prueba, o sea, como para probar cosas y ya. o se puede pues sí que funcione para pagar y que en realidad sí funcione el pago. Tocaría averiguar esa parte si existe como que solo sea de prueba, o sea,

### **00:09:04** {#00:09:04}

**Laura Culma:** Ah, bueno, dice, "Sí, se puede simular perfectamente y de hecho es la manera estándar en la que API del PAC está diseñada para proyectos universitarios y desarrollo. El pack ofrece un entorno completamente gratuito llamado paper trading. Este entorno funciona exactamente igual al mercado real. Usa los mismos en poso clientes y lógica, pero utiliza dinero ficticio y cuentas virtuales.

**Carlos Alberto Barriga Gamez:** Por ahí también mencionar algo importante lo de creo que era elastic search lo de Sí, algo así elastic algo el para los logs, ¿no?

**Laura Culma:** Sí, eso lo mostró.

**Carlos Alberto Barriga Gamez:** y para almacenar que era para

**Laura Culma:** Splunk y elastic search. Lo mencioné.

**Carlos Alberto Barriga Gamez:** almacenar los logs, eh digamos, en este caso eh si encuentra patrones sospechosos o también para guardar, no sé, cuando un usuario hace una compra, pero se arrepiente y y se reversa la sesión. Así

**daniel Mateo ballesteros molina:** Ahí hay algo que yo no terminé de entender. ¿Qué significa que sea sospechoso?

**Laura Culma:** No sé,

**Carlos Alberto Barriga Gamez:** creo que haga como muchas eh eh algo así

### **00:10:16** {#00:10:16}

**Laura Culma:** muchas peticiones en un mismo momento o algo así,

**Alejandro Nuñez:** Sí, pues no sé,

**Carlos Alberto Barriga Gamez:** y Itu

**Alejandro Nuñez:** ahí sería preguntarle al profesor cuando sea se tenga la reunión.

**Laura Culma:** Pues yo creo que tal vez igual lo podemos buscar porque eso es algo más financiero que como tal del proyecto. Supongo que debe ser, no sé si Bueno, han intentado algo así, pero digamos es algo como, por ejemplo, tú empiezas a seguir muchas cuentas en Instagram,

**Alejandro Nuñez:** C'est

**Laura Culma:** así full full full full. Instagram te dice, "Ey, eh, vamos a suspender como tu solicitud es de seguimiento por un momento." Yo digo que debe ser algo parecido como que alguien intenta comprar mucho, mucho, mucho o vender mucho, mucho, mucho en un mismo momento, pero ya creo que esos son tipo de cosas más financieras que como tal del proyecto y tocaría ahondarlo un poquito más. Y pues si algo pregúntale profe es que entre sospech actividades sospechosas buscamos que una es esto, otra es otra, cuáles debemos implementar o podemos implementar solo una o dos o estas o estas y ya.

### **00:11:18**

**Laura Culma:** Pero creo que debe ser algo así.

**Carlos Alberto Barriga Gamez:** Sí, de hecho, digamos la la lectura, el documento menciona como que eh en parte creo que eso como de comprar muchas acciones, no sé si eso o o era como más que compraba y vendía mucho al tiempo, ¿sí? O sea, como que compraba, vendía, compraba, vendía y se refería como que eso era para modificar el mercado, o sea, de pronto como para Sí, como que ese era el comportamiento raro porque de pronto no se podía estar intentando con esa compra y muy rápida de acciones, eh, de pronto, no sé, comprar una acción al precio que no debe ir normalmente o venderla mucho más cara de lo que debería ser. Es es como eso sí, no sé si me entendieron experiencia.

**daniel Mateo ballesteros molina:** Sí, de acuerdo. Pero aquí igual necesitamos como un número, ¿no? O sea, ¿cuánto es mucho? ¿Cuánto es muy poco,

**Carlos Alberto Barriga Gamez:** Hm.

**daniel Mateo ballesteros molina:** quién nos da ese dato?

### **00:12:28** {#00:12:28}

**daniel Mateo ballesteros molina:** O sea,

**Carlos Alberto Barriga Gamez:** es reglas de negocio

**daniel Mateo ballesteros molina:** necesitamos eso parametrizado. Mm. Y entonces creo que esa es una pregunta que hay que hacerle al profesor en la primer reunión.

**Carlos Alberto Barriga Gamez:** y parte de lo que decía Laura,

**daniel Mateo ballesteros molina:** Otra cosa que me preocupaba.

**Carlos Alberto Barriga Gamez:** eh también pues supongo que también es investigar de acuerdo como a la

**Laura Culma:** Sí, yo creo que es más que todo nuestra investigación.

**Carlos Alberto Barriga Gamez:** normativa y comentarle eso al al profesor como que están estas esos

**Laura Culma:** Mm.

**Carlos Alberto Barriga Gamez:** comportamientos sospechosos, pues cuáles incluyen o o cuál necesita que incluye porque también es como el cliente, No,

**Laura Culma:** Mm. Pero yo creo que debemos,

**Carlos Alberto Barriga Gamez:** entonces Sí.

**Laura Culma:** la postura que debemos tomar es, ¿te parece bien si incluimos estos dos? ¿Por qué? Porque Elio, o sea, conociendo a Elio, él va a decir, "No, pues inclúyame todos si estamos con esa postura muy abierta." Bueno,

**Carlos Alberto Barriga Gamez:** H

### **00:13:11**

**Laura Culma:** ¿qué quieres que incluyamos? No, hay que decirle,

**daniel Mateo ballesteros molina:** De acuerdo.

**Laura Culma:** bueno, te proponemos eh incluir estos dos porque son los más difíciles. Esta es la lista de todos los comportamientos sospechosos, pero vamos a incluir estos dos porque no nos alcanza el tiempo para incluir más, porque es que sí estamos con esa postura de no, eh, mira, estos te parecen bien, esto sí, pues él le va a decir, "Sí, sí, sí, sí." Entonces, pues no es la idea tampoco de hacerlo, sino más bien lo que dice Sí. O sea, lo que dice Carlos, eh, investigar, mirar en el texto había uno, bueno, incluir ese que obviamente pues si lo hizo en el texto que incluirlo y demás, pero pues de una vez nosotros ir mirando como qué cosas sí podemos hacer y qué cosas no, porque seguramente habrán un montón de comportamientos sospechosos en el área financiera, pero pues obviamente no vamos a poder hacerlos todos. Entonces, es decir, eh, ¿te parecen bien dos? No es muy poco. Listo. Entonces en tres lo dejamos y así para que no nos recarguemos mucho de ese tipo de cosas.

### **00:14:14**

**Carlos Alberto Barriga Gamez:** y eso está bien. y pues era parte de lo que les comentaba cuando fue ayer en clase que pues igual otros grupos, otras personas que hay han visto la materia me han comentado eso, que se debe ser cuidadoso y a saber decirle sí y no a él como cliente,

**daniel Mateo ballesteros molina:** Ha.

**Carlos Alberto Barriga Gamez:** como product owner, básicamente, porque pues si uno se pone a decir lecía todo y pues sí queda con un proyecto demasiado grande que probable probablemente no va a llegar a a completarlo, ¿sí? O sea, pueden ser demasiadas cosas complejas. es mejor saber pues decir, ¿no?, o en ciertas partes y proponer hasta cierto límite.

**Laura Culma:** Sí. O ir proponiendo alternativas, digamos, para la primera, bueno, para todas las reuniones si Elio, o sea,

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** si decimos, "No, no vamos a poder hacer esto." Y Elio es como, "No, pero yo realmente quiero eso." Mira, te podemos ofrecer esta alternativa que podemos implementarla, es parecido a lo que quieres y demás para no recargar recargarnos mucho, porque la verdad sí estaba un poco pesado todo.

### **00:15:23** {#00:15:23}

**Laura Culma:** No.

**daniel Mateo ballesteros molina:** O cobrarle más. Le cobramos.

**Carlos Alberto Barriga Gamez:** Ojalá.

**daniel Mateo ballesteros molina:** No, genuinamente le decimos como, "Bueno, profe, pero eso recae en costos adicionales y como aquí la moneda de cambio es la nota, pues no nos califique sobre cinco, califiquenos sobre siete y le incluimos el feature."

**Laura Culma:** Le decimos esos.

**daniel Mateo ballesteros molina:** Bueno, que pune. A ver cómo le va. Lo que puede decir que no.

**Alejandro Nuñez:** No.

**Carlos Alberto Barriga Gamez:** Difícil, difícil.

**daniel Mateo ballesteros molina:** Mm.

**Carlos Alberto Barriga Gamez:** E qué otra cosa?

**daniel Mateo ballesteros molina:** Pero igual ah,

**Carlos Alberto Barriga Gamez:** No sé.

**daniel Mateo ballesteros molina:** sí, hay una cosa que me estaba preocupando a mí en concreto. Dice que hablamos un poco del protocolo de de de de Hay un caso de uso en el que una doña contrata un inversionista para que vote por ella, para que invierta por ella. Ah, pero pero pero pero pero pero pero pero se me olvidó. Pero entonces llega él y dice como que la perfila y perfila cuánto riesgo ella es capaz de asumir y con cuántas operaciones es capaz ella de asumir, ¿no?

### **00:16:50**

**daniel Mateo ballesteros molina:** Sin embargo, ese perfilamiento no es claro. O sea, ¿cómo perfila un inversor a un a un accionista?

**Laura Culma:** Eh,

**Carlos Alberto Barriga Gamez:** M.

**Laura Culma:** bueno,

**Carlos Alberto Barriga Gamez:** Oh.

**Laura Culma:** creo que, bueno, no sé si lo entendí, pero esos escenarios, como yo lo entendí, son e características adicionales que podemos incluir en nuestro proyecto, según lo que yo entendí, como tenemos este escenario, este escenario y este escenario, entonces No sé si ustedes lo entendieron igual y si sí, como empezar de una vez a definir qué escenarios podemos implementar. Por eso igual yo les mandé como se siguieron el listado de como escenarios que qué tan difícil se veía y así, pero así lo entendí yo como que de esos escenarios nosotros igual tenemos que ir mirando qué vamos a implementar, qué nos queda fácil de implementar y qué no. No sé si lo entendieron igual. Yeah.

**Carlos Alberto Barriga Gamez:** Sí, sí, un poco también por lo que veo aquí, porque dice como que dado que el grupo de fundadores de la empresa es heterogéneo con diferente formación base de intereses, además de definir los lineamientos, también han realizado algunos escenarios que buscan generar un consenso de la expectativa de la plataforma cuando salga operación.

### **00:18:04** {#00:18:04}

**Carlos Alberto Barriga Gamez:** Eh, sí, un poco, pues, no sé, al menos del perfilamiento. Si lo que entiendo es que el usuario e que en definitiva en en un futuro va a comprar las acciones eh al momento de iniciar sesión, bueno, de registrarse o también más adelante va eh como que llena un tipo formulario también entendí en donde pues eh con esas características que ponga con está, por ejemplo, el riesgo que está dispuesto a asumir o o el enfoque de las acciones que que le interesan, que no sé, en el sector tecnología, en otro sector, lo que sea. e eso y bueno y si ahí también pues va incluidos qué tanta experiencia tienen, eh si es si tiene conocimiento del tema de inversiones o si no si quiere también tener un no me acuerdo cómo se llamaba el el el la persona que compraba por él si quiere tener. No, eso el comisionista creo que era

**daniel Mateo ballesteros molina:** El comisionista.

**Carlos Alberto Barriga Gamez:** ese eh esa parte que es como que en cualquier momento puede también ir modificando ese tipo de cosas el

### **00:19:38**

**daniel Mateo ballesteros molina:** Hm.

**Carlos Alberto Barriga Gamez:** usuario y si no están bien pues algunas pues se le piden como cuando se registra como lo que eh las acciones que le interesan y precisamente ese es el tema que pues es como una página web adaptable a cada usuario, que se adapta a cada usuario, porque dependiendo de los gustos de él, de sus conocimientos, eh de lo que él quiere comprar, pues le van a aparecer ciertas acciones diferentes a otro usuario, que no sé, un una persona que quiere invertir en tecnología, no le van a aparecer las mismas acciones que quiere de otra persona que quiere invertir en, no sé, qué sé yo, salud, alguna cosa así, en infraestructura.

**daniel Mateo ballesteros molina:** Ya, de acuerdo.

**Carlos Alberto Barriga Gamez:** Evidentemente va también como en los no sé qué tan obligatorio sea eso, eh porque pues sí es es complejo de pronto adaptarlo. No sé, no sé que tan complejo sea que la la plataforma sea adaptativa según lo que quiere y lo que necesita el usuario. Yeah.

**daniel Mateo ballesteros molina:** Mhm.

### **00:20:56**

**daniel Mateo ballesteros molina:** Pero, o sea, el subtexto que está aquí es e podemos rechazar los escenarios, pero no las políticas base. Ese es el

**Laura Culma:** Exacto, eso es lo que yo entendí. Podemos decir como no de este escenario, ¿no? Eh, o vamos a implementar esto, pero lo hace que es como tal que funcione, o sea, más abajo había como si las importancias de las cosas, eso creo que no se puede negociar, pero si lo que hice es sí, tal cual. Yo creo que es así. Obviamente no vamos a poder hacer todos los escenarios, pero pues se puede llegar a mirar qué es lo más fácil y demás.

**daniel Mateo ballesteros molina:** Pero no no alcanzamos todos los escenarios.

**Laura Culma:** Yo digo que no.

**Carlos Alberto Barriga Gamez:** Es difícil porque es que no sé, por ejemplo,

**Laura Culma:** Son

**Carlos Alberto Barriga Gamez:** habían algunos, o sea, ese escenario, por ejemplo, que que es adaptativo según eh las acciones que quiere comprar el usuario. Por ejemplo, aquí no más estaba viendo uno que eh bueno, lo de auditoría, o sea, en las mismas escenarios aparece que digamos eh hay un responsable de auditoría en la empresa y entonces él debe ver también un dashboard diferente eh de las transacciones que han sucedido,

### **00:22:25** {#00:22:25}

**Laura Culma:** Mhm.

**Carlos Alberto Barriga Gamez:** o sea, son son varias cosas, ¿sí? O sea, es como todo muy adaptativo según el rol y además del rol también como del de los al menos en los usuarios eh los que compran las acciones es muy adaptativo a lo que a las acciones que ellos quieran comprar, digamos,

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** y a su nivel de el nivel de riesgo que ellos quieran tener. Sí. ¿Qué tan dispuestos están a invertir eso. también no sé lo de la parte que era que cierta cantidad que dependi definía como ciertas

**daniel Mateo ballesteros molina:** Es que, pero mira,

**Carlos Alberto Barriga Gamez:** cosas que que compraba una acción Eh,

**daniel Mateo ballesteros molina:** yo creo, pero yo creo que no, no, o sea, no me parece que todas sean tan traumáticas, pero sí vale la pena que discutamos una a una, no que vayamos volados. Por ejemplo, el cuatro dice como Sofía quiere revisar su portafolio y si bajó un 15% vender. Entonces hay que mostrarle el 15% y lo veo super viable.

### **00:23:35** {#00:23:35}

**daniel Mateo ballesteros molina:** Entonces, movémonos escenario por escenario y determinamos qué tan dispuestos estamos a asumir ese ese frente.

**Laura Culma:** Yo digo que pues compartamos pantalla y vamos mirando, pero o sea, yo creo que o sea,

**Alejandro Nuñez:** Sí, me parece, me parece.

**Laura Culma:** bueno, no sé si todos estemos de acuerdo que obviamente no, o sea, bueno, yo prefiero no hacerlos todos. ¿Por qué?

**daniel Mateo ballesteros molina:** V de aquí.

**Laura Culma:** Porque pues es uno, no sabemos qué tan difícil vaya a hacer eso al momento de implementarlo. O sea, uno puede decir, "No, es fácil, pero ya al momento puede decir,

**daniel Mateo ballesteros molina:** Estoy aquí

**Laura Culma:** no, ey, esto era más difícil de lo que era." Y comprométenos con el cliente y prometerle ciertas cosas que tal vez no sabemos si las vamos a cumplir o no, pues no. O sea, yo realmente prefiero como tener las cosas bien, saber que las podemos hacer bien hechas y entregarlas en vez de pues decir, "No, esto, esto, sí, también pues no sé, eso es lo que yo pienso y pues sí discutirlo entre todos, qué es lo que nos parece más fácil y qué es lo que no.

### **00:24:32** {#00:24:32}

**Laura Culma:** M.

**daniel Mateo ballesteros molina:** M.

**Carlos Alberto Barriga Gamez:** Eso parte como en lo que decía pues el mensaje que mandaste, igual es bueno que pues lo revisemos todos ese mensaje largo porque sí es pues lo que generó la en cuanto a la dificultad que pueden eh requerir cada escenario, cada cosa. Eh, y también pues siento que eso va como en eh se define pues en las entregas, ¿no? Primero sería como salir, o sea, en las primeras entregas como de las funcionalidades más necesarias, como el mínimo viable y y ahí sí añadirle

**daniel Mateo ballesteros molina:** el MVP.

**Carlos Alberto Barriga Gamez:** irle añadiendo como por ejemplo el mensaje dice eso, el mensaje que mandó Laura, eh, iniciar como con lo más necesario, lo central y pues ya al final de pronto o no sé en qué momento eh irle agregando las cosas que pues si tienen una mayor dificultad, que puede ser que no sean tan necesarias, que eso se debe definir básicamente las entregas que vamos a a hacer en cada sprint.

**daniel Mateo ballesteros molina:** De acuerdo.

### **00:25:44** {#00:25:44}

**Laura Culma:** Chicos, una pregunta y a todas estas, ¿qué metodología vamos a manejar o yo creo que es

**Alejandro Nuñez:** Sí, se iba a preguntar.

**Carlos Alberto Barriga Gamez:** Bien importante, sí.

**Laura Culma:** lo más importante para Eliot?

**Carlos Alberto Barriga Gamez:** Señor

**Laura Culma:** Tal vez yo la que ustedes elijan estoy bien realmente con eso no molesto mucho, como que me da igual. Yo soy muy flexible con lo que me pongan a hacer, eh, pero creo que tenemos que definir esto. Eso hoy también.

**Carlos Alberto Barriga Gamez:** Ah, sí, algo, Alejandro, parce, e, básicamente todos los roles no los tenemos que rotar como por semana, o sea,

**Alejandro Nuñez:** Ah, okay, okay.

**Carlos Alberto Barriga Gamez:** cada uno va a ser product owner,

**Alejandro Nuñez:** Listo,

**Carlos Alberto Barriga Gamez:** por ejemplo, o sea, el que hable con el cliente eh, al menos una vez. comentó Elio.

**Alejandro Nuñez:** Elio. Ah, listo. Gracias, parce.

**Carlos Alberto Barriga Gamez:** Ah, bueno. No se nos olvida lo el correo ese que le tenemos que mandar a a este señor. Ah.

### **00:26:45** {#00:26:45}

**daniel Mateo ballesteros molina:** Sí, pero el correo tiene que venir como con un cuerpo, ¿no? Porque entiendo que la primer reunión tiene que tener el acta de consolidación y elegimos que era fuera virtual, ¿no? Entonces, eh no sé si enviarle esa acta previamente y decirle como léala y en la reunión hablamos. Hm.

**Carlos Alberto Barriga Gamez:** También me quedaba la duda de eso,

**Laura Culma:** Realmente no creo que ya la vaya a lear la vaya a leer.

**Carlos Alberto Barriga Gamez:** porque es que esa acta, o sea, yo estuve viendo el formato y bueno, todo lo que incluye y esa acta, al menos la de Constitución, tiene muchas cosas, o sea, Pues eso tiene como todo todo todo.

**daniel Mateo ballesteros molina:** Claro. cronograma, objetivos, metas alcanzables y medibles.

**Carlos Alberto Barriga Gamez:** Ah, bueno, pero sí asignados y es que también tiene como cosas que se modifican cada vez, o sea, dice descripción de reuniones por fases definidas con antelación y justificación con el cronograma diseñado. O sea, como que eso se le van añadiendo más cosas.

### **00:27:52**

**Carlos Alberto Barriga Gamez:** Bueno, yo Ah, bueno, eso está eh en los anexos, lo que también él subió ahí al lado. Eh, eso es un documento Word que pues tiene todo esas cosas, conformación del equipo, eh objetivos, la disponibilidad de los horarios, o sea, por cada participante de los horarios en los que pueden trabajar. eh los objetivos, alcance, metas, restricciones, suposiciones. Okay. Sí, eso también estaba pensando. Sí, era como que, o sea, igual para la reunión toca tener algo de que hablar, ¿no? O sea, uno debe ser el que le pregunta a él, o sea, lo que el que propone el tema, pero si no sé, no sé si ya se debe llegar con algún avance de esos documentos, eh, Eh,

**Laura Culma:** Le voy a preguntar a La qué opina de respecto a eso, como que tenemos nuestra primera reunión, a ver qué considera que deberíamos hablar. Bueno, más allá de eso, ¿tienen alguna pregunta sí puntual del del proyecto para hacerle al profe?

**daniel Mateo ballesteros molina:** Más allá de las que se han planteado sobre la reunión, yo no tengo más.

### **00:29:23** {#00:29:23}

**Laura Culma:** Sí, yo tampoco. Lo malo de que las reuniones sean individuales es que hay preguntas que hacen los otros grupos que le sirven a uno. Entonces, eso es lo malo, la verdad. Ha.

**daniel Mateo ballesteros molina:** El punto cinco entregable dice, "Documento en el que se describe y justifiquen dos o más requerimientos adicionales solicitados por los clientes asignados." Entonces, lo que no me queda tan claro es si el profe el en la primer reunión nos vaya a decir, Mm, se me olvidó como, o sea, bueno, está todo el aplicativo y además esto.

**Laura Culma:** Buena pregunta. La voy a anotar. Yo voy a ir anotando las preguntas y al final de la reunión eh las envío, ¿vale?

**daniel Mateo ballesteros molina:** Mm.

**Carlos Alberto Barriga Gamez:** Ahí lo bueno también es tener la transcripción porque siento que es importante también consultarle cosas como, bueno, no sé, es que en teoría el cliente que vas a ver de alpaca, pero sí si sí es raro, ¿no? O sea, esa cuestión de la tercerización de pronto, ¿qué otra cosa hemos comentado?

### **00:30:33** {#00:30:33}

**Carlos Alberto Barriga Gamez:** Las preguntas que hemos de lo que hemos hablado sí han sido bien importantes.

**daniel Mateo ballesteros molina:** Sí. y del acta de constitución. Lo que no me queda tan claro es si la reunión del martes es para que firmemos el acta de Constitución o para empezar a establecer dudas y el primer contacto,

**Laura Culma:** No empezar a establecer dudas y el primer contacto, yo creo,

**daniel Mateo ballesteros molina:** ¿cierto?

**Laura Culma:** sí.

**daniel Mateo ballesteros molina:** Y entregar la O. Ah, bueno, esperen. ¿Y en términos de tiempo, ¿cómo vamos? Esto se entrega la la última semana de noviembre,

**Carlos Alberto Barriga Gamez:** Pues que

**daniel Mateo ballesteros molina:** ¿cierto?

**Carlos Alberto Barriga Gamez:** creo que son como si semanas, no sé, hasta menos.

**daniel Mateo ballesteros molina:** Son si son siete reuniones,

**Carlos Alberto Barriga Gamez:** M.

**daniel Mateo ballesteros molina:** o sea, a una reunión semanal son siete reuniones. En la séptima reunión tenemos que entregar todo. Yo vi cinco frentes de trabajo. Yo vi ah como todo el tema de compra y venta, todo el tema de histórico, todo el tema de trazabilidad, todo el tema de administración del aplicativo, todo el tema de notificaciones y el tema de prevención de fraude.

### **00:32:01**

**daniel Mateo ballesteros molina:** No, es que esa cosa está demasiado grande.

**Alejandro Nuñez:** Sí, la verdad está complicado. Ok.

**daniel Mateo ballesteros molina:** El escenario 10 es absurdamente grande, ¿no? O sea, el escenario 10 son cuatro páginas.

**Carlos Alberto Barriga Gamez:** Está está, pero escenario 10 cuatro páginas. M, no creo,

**daniel Mateo ballesteros molina:** Ah, no miento, es solo una página.

**Carlos Alberto Barriga Gamez:** no solamente una,

**daniel Mateo ballesteros molina:** Ups. Ups.

**Carlos Alberto Barriga Gamez:** pero como que después hace el salto de línea, ¿no? Ni siquiera una. como cuarto.

**daniel Mateo ballesteros molina:** Ep. No, sí. Qué vergüenza con ustedes. Tenemos siete reuniones. La primer reunión calculamos que es el martes 13\. Si hacemos el primer contacto con él, ah, entregaríamos el acta de constitución para el 20\. Y si nos la acepta, porque nos la puede no aceptar, h tendríamos que ejecutar los cinco frentes en las siguientes cinco semanas y quedaríamos apretados sin tiempo del entregable.

### **00:33:13**

**daniel Mateo ballesteros molina:** A ver, espere, espere, espere, espere. La primer reunión es el 13, que es para hacer consultas y preguntas de alcance, ¿cierto? Esa fue la conclusión. El 20 tendríamos la constitución del proyecto y tendríamos una, dos, tres, cuatro reuniones para desarrollar y una para entregar, ¿cierto?

**Carlos Alberto Barriga Gamez:** Teóricamente sí.

**daniel Mateo ballesteros molina:** Pues que estaría chévere que pudiéramos entregar el 17 y recibir las correcciones el 24, pero eso solo nos daría tres semanas de desarrollo real.

**Laura Culma:** Eh, pues realmente no sé cómo manejé Elio la gestión como tal como profesor, si tal vez a partir de ahora le vamos a tener que hacer entregas. Bueno, como era con Dios, uno le iba haciendo entregas y él le iba haciendo a uno las correcciones y pues había una retroalimentación. Sería bueno igual preguntarle, bueno, eh, le haremos entregas, no sé, igual de los diagramas, eso es importante, del planteamiento y habrá un una retroalimentación de ello, pues sería bueno preguntarle eso para saber eso mismo. te podemos entregar cierto día lo que tenemos y nos lo podrías revisar y

### **00:34:33**

**daniel Mateo ballesteros molina:** laina.

**Laura Culma:** como profesor mirar qué opciones, qué cosas deberíamos cambiar y así, pero creo que ya es más hablarlo con él. Pero lo que hices estaría chévere, pues al menos sí que haya una revisión de las cosas.

**Carlos Alberto Barriga Gamez:** entiendo que el problema es que es un screwom, o sea, o lo que sea, un ciclo ágil, o sea, a lo real, ¿sí? O sea, cada semana se debe hacer una entrega, me parece, o sea,

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** y no es como que nos quede un tiempo muy largo para para hacer diseño, sino que casi que se va haciendo como en caliente, o sea, diseñar rápido y empezar a hacer el código de una vez. lo que les digo, como sacar las funcionalidades principales rápido en las primeras semanas y ya ir después añadiéndole cosas, pero no es como que sea sin una semana solamente para diseño o dos semanas, ¿no?

**Laura Culma:** Okay. No,

**Carlos Alberto Barriga Gamez:** Es el problema.

**Laura Culma:** sí tienes razón. Sí, eso es lo feo, pero sí creo que sí tienes razón.

### **00:35:42**

**Laura Culma:** M. Yeah.

**Carlos Alberto Barriga Gamez:** O sea, es diseño y y implementación de una vez. y un producto al final del sprint.

**Laura Culma:** Bueno, eh lo que me sugiere Laía para nuestra primera reunión es propuesta inicial del acta de constitución y metodología. Eh, pues mostrarle la metodología Gil seleccional, cronograma inicial por fases y sprints, asignación, asignación de roles y estructura inicial del proyecto en gira.

**daniel Mateo ballesteros molina:** Pero, o sea, lo que la IA está diciendo es que para el 13 tenemos el acta de Constitución y el acta de

**Laura Culma:** Sí.

**daniel Mateo ballesteros molina:** Constitución ya tiene ah los objetivos y metas y el cronograma de actividades.

**Laura Culma:** Ajá.

**daniel Mateo ballesteros molina:** O sea,

**Laura Culma:** Eso es lo que dice la Sí,

**daniel Mateo ballesteros molina:** pero desde la Constitución ya tendríamos que tener eh cuáles de estos prentes estamos dispuestos o no a tomar.

**Laura Culma:** sí, eso igual creo que deberíamos mirarlo de una vez hoy.

**daniel Mateo ballesteros molina:** Sí, sí, pero lo que me preocupa es cuánto es lo mínimo, cuánto es suficiente.

**Laura Culma:** Pues eso se tendrá que hablar con Elio.

### **00:37:06**

**Laura Culma:** O sea, o sea, es que igual Sí,

**daniel Mateo ballesteros molina:** Pero, o sea, nosotros llegamos con una propuesta y nos la rechaza.

**Carlos Alberto Barriga Gamez:** Sí,

**Laura Culma:** exacto.

**Carlos Alberto Barriga Gamez:** es eso.

**Laura Culma:** Preguntarle por qué la rechazas o qué te hace falta.

**Carlos Alberto Barriga Gamez:** o se negocia y se negocia básicamente

**Laura Culma:** Eh, ¿qué cosas crees que deberíamos implementar al momento de implementar esto? ¿Qué te gustaría que hubiera? Podemos manejar esto de esta manera. Eso,

**daniel Mateo ballesteros molina:** De acuerdo.

**Laura Culma:** o sea,

**daniel Mateo ballesteros molina:** Pero la siguiente reunión va a ser una semana después, una semana completa de desarrollo.

**Laura Culma:** Ajá. Pero igual es como, o sea, no solamente va a ser nuestro cliente, sino igual vamos a poderle preguntar como profesor cosas en la clase, supongo, al final de la clase, como no. Esto igual no creo que él vaya a ser mierdita de decir, "No, hasta la próxima clase te respondo, hasta la próxima reunión." No, pues sin más. Como nos dice que no ese día.

### **00:37:59**

**daniel Mateo ballesteros molina:** Pero pero como cliente,

**Laura Culma:** Okay. Eh,

**daniel Mateo ballesteros molina:** como cliente, él solo nos va a responder y nos va a firmar el acta de Constitución hasta que

**Laura Culma:** ajá. hasta que esté algo que le guste, pero igual pues podemos

**Carlos Alberto Barriga Gamez:** más o menos,

**daniel Mateo ballesteros molina:** Pero hasta la reunión con cliente.

**Carlos Alberto Barriga Gamez:** o sea,

**Laura Culma:** Mm.

**daniel Mateo ballesteros molina:** Y la reunión con clientes una vez a la semana.

**Carlos Alberto Barriga Gamez:** porque, o sea, no sé, el acta de constitución y yo no sé si se va desarrollando, o sea, como de pronto es que es el tema que es cómo irle

**daniel Mateo ballesteros molina:** No, no, no, no, porque e el chiste del acta de Constitución,

**Carlos Alberto Barriga Gamez:** Poniendo pedazos.

**daniel Mateo ballesteros molina:** no, el chiste del acta de Constitución es que es la que define con cuánto nos van a pagar, digamos. Ahorita es nota, pero en general el acta de constitución es el que dice como, "A ver, por tanta plata le vamos a entregar esto en

### **00:38:44** {#00:38:44}

**Carlos Alberto Barriga Gamez:** M.

**Laura Culma:** Pero igual tampoco podemos retrasarnos por eso. O sea, sigamos nos negó una propuesta que le hicimos porque le le hacen falta más cosas. Nosotros igual de una vez tenemos que empezar a hacer eso porque Eso sí o sí lo vamos a tener que hacer, que le vamos a tener que proponer más cosas, pues es otro lío, pero nosotros igual vamos a poder empezar a hacer las cosas como que eso no nos va a detener y no nos vamos a decir como no no nos ha firmado, entonces no pues de una vez si nos la rechaza, pues de una vez igual en esa semana adelantar las cosas, o sea, igual por eso también tenemos que tener la lista, o sea, ligado a lo que yo mandé como los obligatorios, o sea, el registro, autenticación y esos tipos de cosas, pues lo vamos a tener que hacer, ya que las demás funcionalidades, los escenarios se pueden ir agregando y pues ya va a ser lo que hices hasta la reunión con el cliente que se va que la firme y demás, pero igual pues eso no nos va a detener con el proceso.

### **00:39:43**

**Laura Culma:** No.

**daniel Mateo ballesteros molina:** Pero tú dices arrancar sin acta de constitución. O sea,

**Carlos Alberto Barriga Gamez:** No,

**daniel Mateo ballesteros molina:** si es posible,

**Carlos Alberto Barriga Gamez:** yo creo que sí si es como hacerla Pero igual se va a modificar y eso es lo que va a ir

**daniel Mateo ballesteros molina:** si es posible.

**Carlos Alberto Barriga Gamez:** quedando en las actas de reunión, porque esta acta de reunión también pues con lo que a los consensos que se llegan, las cosas que pues sí, lo que los acuerdos a los que se llegan y lo que se está dispuesto a hacer para lo

**Laura Culma:** Y digo que sí podemos empezar.

**Carlos Alberto Barriga Gamez:** siguiente.

**Laura Culma:** Ajá.

**Carlos Alberto Barriga Gamez:** Sí,

**Laura Culma:** Exacto.

**Carlos Alberto Barriga Gamez:** yo creo que es necesario

**Laura Culma:** Porque es que igual igual lo que te digo, o sea, uno no va a decir, no, pues obviamente el registro tiene que hacer lo de implementar al paca, eso lo tenemos que hacer en los roles también lo tenemos que hacer. Eh, las órdenes de compra y venta, eso lo tenemos que hacer.

### **00:40:25**

**Laura Culma:** O sea, ya nosotros igual el texto nos da como sí o sí tienen que hacer esto. Ya lo que se va a negociar con el cliente se va a ir agregando, no es como que no podemos hacer sin el acta de constitución. Obviamente ya al momento de que tengamos el acta de Constitución firmada, ya vamos a descansar porque ya vamos a saber realmente lo que tenemos que hacer y vamos a decir, "No, bueno, ya tenemos que hacer esto, esto es lo que tenemos que implementar, pero de una vez pues igual nosotros ya vamos a tener, o sea, inicialmente ya vamos a tener que hacer lo básico. Oh.

**Carlos Alberto Barriga Gamez:** Sí, yo creo que toca al menos ir desarrollando, o sea, fijo fijo lo que el acta de constitución y no sé si ahí se incluya. Ahí debe estar incluido como Sí, claro. Ahí está el cronograma, lo que se entrega por cada por cada fase, por cada semana, básicamente, cada stream,

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** pues él está de acuerdo, ¿no?

### **00:41:25** {#00:41:25}

**Carlos Alberto Barriga Gamez:** Se modifica, se llega a acuerdos y eso pues se se modifica y eso se va

**daniel Mateo ballesteros molina:** Ah.

**Carlos Alberto Barriga Gamez:** dejando en las actas de reunión con el cliente.

**Laura Culma:** Sí,

**Carlos Alberto Barriga Gamez:** Pero si es que todo es en caliente,

**Laura Culma:** de igual manera.

**Carlos Alberto Barriga Gamez:** o sea, es es ir modificando,

**Laura Culma:** Mm.

**Carlos Alberto Barriga Gamez:** mejorando, pero así, o sea, igual desarrollando también el tiempo, No.

**Laura Culma:** De igual manera, sí, digamos, o sea, no nos va a ir peor si, o sea, si desde que nosotros hagamos lo que dice el acta, lo que firmó Elio, nos va a ir bien y no creo que vaya a ser como no, pues eh si otro grupo hizo o postuló más cosas les va a ir mejor, ¿no? Pues porque nosotros igual estamos cumpliendo con un producto y es así como funciona en el mundo real. Si tú le propones algo a tu cliente y se lo haces completo, le haces todo lo que dice en el documento, pues igual nos va a ir bien.

### **00:42:21** {#00:42:21}

**Laura Culma:** Entonces, como igual si le proponemos cinco, dos, tres eh requerimientos adicionales a Elio y él dice,

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** "Bueno, está bien, estoy bien con eso." Pues nosotros hacemos eso y ya está. Pero pues yo creo que igual digamos de esos escenarios podríamos ir tanteando con la mitad o tal vez con seis requerimientos adicionales.

**daniel Mateo ballesteros molina:** De acuerdo,

**Laura Culma:** Yo creo que eso sería lo justo.

**daniel Mateo ballesteros molina:** de acuerdo. Lancémonos, miremos uno por uno, démosle algo así como un una calificación. Entiendo que el mensaje que tú mandaste también propone una calificación.

**Laura Culma:** Sí.

**daniel Mateo ballesteros molina:** Ah, entonces vamos uno a uno. Coloquémosle como quien dice una calificación que de uno a 10\. ¿Cuánto le dio la IA? No miré.

**Laura Culma:** No, yo le puse que lo hiciera de medio alto y bajo.

**daniel Mateo ballesteros molina:** Medio, alto y bajo. Nos movemos igual entonces.

**Carlos Alberto Barriga Gamez:** Eh,

**daniel Mateo ballesteros molina:** O sea,

**Carlos Alberto Barriga Gamez:** sí, yo creo.

### **00:43:21** {#00:43:21}

**daniel Mateo ballesteros molina:** le ponemos nosotros medio, alto y bajo y luego hacemos una comparación, lo que nosotros consideramos con lo que la IA considera.

**Laura Culma:** Sí.

**daniel Mateo ballesteros molina:** Sacamos un ponderado,

**Laura Culma:** Sí,

**daniel Mateo ballesteros molina:** determinamos con cuáles nos vamos.

**Laura Culma:** me parece super bien. Sí, está bien.

**daniel Mateo ballesteros molina:** Listo. Votémonos así entonces. Ah, entonces, escenario uno, ¿cuál es un trader? Eh, perdón, Juan es un trader principiante interesado en invertir en el sector de la tecnología a través de nuestra plataforma. Podré identificar oportunidades de empresas como Apple, Tesla, entre otras, gracias a los datos en tiempo real. análisis eh que un dashboard inicial muestra al usuario. De acuerdo con los intereses registrados, al momento de crear la cuenta en nuestro sistema van establecer notificaciones para alertarlo cuando las acciones bajen de un precio objetivo, lo que le permite tomar decisiones informadas sin necesidad de monitorear el mercado constantemente.

**Laura Culma:** Eh,

**daniel Mateo ballesteros molina:** Entonces,

### **00:44:24**

**Laura Culma:** bueno,

**daniel Mateo ballesteros molina:** aquí yo veo una serie de elementos. Por un lado, los tags, por otro lado, el perfilamiento de empresas según esos tags, por otro lado, las notificaciones y por otro y ya. Eso, esos son los prentes que yo veo que implican este requerimiento.

**Laura Culma:** Mm. ¿Ustedes qué tan difícil ven que el sistema, o sea, llegamos ahí, él va a tener que poner un precio objetivo? 5 pesos. ¿Qué tan fácil ven que nuestro programa compare todo el tiempo las los datos con 5 pesos? O sea, lo difícil.

**daniel Mateo ballesteros molina:** Yo yo lo he pensado como escalones más que como valores específicos y

**Laura Culma:** M.

**daniel Mateo ballesteros molina:** objetivos, como escalones. Hm. Entonces, que que cada 15 pesos lo tenga presente y si se salta esos 15 pesos dispare un evento porque un precio objetivo por cada persona eso ya me parece muy traumático.

**Laura Culma:** Sí,

**daniel Mateo ballesteros molina:** No.

**Laura Culma:** exacto. Pero hay que mirar eso, o sea, ahí me parece bien como lo dices.

### **00:45:42**

**Laura Culma:** Es que igual es el tema también de mirar cómo funciona esa alpaca, pero eh también estoy de acuerdo contigo, pero el tema es que ahí pone específicamente un precio objetivo, o sea, es que Juan quiere comprar a ese precio. Entonces,

**daniel Mateo ballesteros molina:** Claro,

**Laura Culma:** hay que mirar eso.

**daniel Mateo ballesteros molina:** pero la limitación del sistema que le decimos, ponga su precio, pero en intervalos de, digamos, en peso colombiano cinco lucas, 10 lucas.

**Laura Culma:** Sí.

**daniel Mateo ballesteros molina:** Si la acción se mantiene sobre el rango de cinco lucas, pues no disparamos ningún evento. Si sale de esas cinco lucas,

**Laura Culma:** Sí,

**daniel Mateo ballesteros molina:** eh,

**Laura Culma:** me parece bien.

**daniel Mateo ballesteros molina:** pues sí.

**Laura Culma:** Podríamos manejarlo así. Yo eso le pondría medio. Yo no sé los demás. M.

**Carlos Alberto Barriga Gamez:** Sí, cambio también tocar con los

**Alejandro Nuñez:** Sí, también estoy de acuerdo. Yeah.

**daniel Mateo ballesteros molina:** Yo le pondría alto.

**Carlos Alberto Barriga Gamez:** otros.

**daniel Mateo ballesteros molina:** Bueno, se fue medio.

**Carlos Alberto Barriga Gamez:** Yo creo que es bueno comparar con los otros.

### **00:46:57** {#00:46:57}

**Carlos Alberto Barriga Gamez:** Sí, también puede ser alto,

**daniel Mateo ballesteros molina:** Ah,

**Carlos Alberto Barriga Gamez:** o sea,

**daniel Mateo ballesteros molina:** ya quieres que hagamos un barrido de todo y luego e cada uno toma sus apuntes y al final votamos.

**Carlos Alberto Barriga Gamez:** hm, pues se pueden ir dejando como de pronto las eh las puntuaciones que vamos considerando medio o alto. definimos que puede ser medio alto por cada uno y ya al final comparando como entre todos pues lo definimos como un escalón más psico, un cuál es más complejo que el otro

**daniel Mateo ballesteros molina:** Aunque yo poniéndome a pensar esto eh está complejo,

**Carlos Alberto Barriga Gamez:** Yeah.

**daniel Mateo ballesteros molina:** ¿no? Porque esto tiene que ser como un background. Esto tiene que ser como una tarea de background. como estarle preguntando a la API cada 3 segundos cuál es el estado actual y ese servicio no se puede caer y para cada empresa que incluye el sistema. Yeah. O sea, si tenemos 40 empresas,

### **00:47:59**

**Carlos Alberto Barriga Gamez:** y por usuario

**daniel Mateo ballesteros molina:** necesitamos hacer 40 empresas una consulta cada 3 segundos a 500 empresas igual,

**Carlos Alberto Barriga Gamez:** y por usuario, por lo que quiera el usuario.

**daniel Mateo ballesteros molina:** ¿no? Yo creo que podríamos como, o sea, si hay tres personas interesadas por Apple, no voy a hacer tres veces la consulta Apple, la voy a hacer una vez y le va a entregar el mismo resultado a los tres.

**Carlos Alberto Barriga Gamez:** La cosa es que cada usuario pues va a pedir, quiere un eh un este cada

**Laura Culma:** sería parametrizarlo a

**Carlos Alberto Barriga Gamez:** usuario define un parámetro diferente, o sea, como usted puede querer que la acción llegue a 200, otra persona puede querer que llegue a a 100 para comprar, pues probablemente sí. O sea, la recibirá, o sea, hará la consulta al a la API y ya pues por lógica por debajo uno hace las comparaciones viendo a ver si efectivamente cumple o no y y lo notifica o no. Puede ser que sí sea solamente una un consulta y ya después como por con lógica eh se define eso de lo del según el rango que definió cada usuario.

### **00:49:13** {#00:49:13}

**Carlos Alberto Barriga Gamez:** Pues sí, sí. la alerta o no, no sé.

**daniel Mateo ballesteros molina:** Porque yo yo creo que debería haber un servicio, o sea, O sea, un servicio completo, o sea, nos vamos con microservicios igual, ¿no?

**Alejandro Nuñez:** Sí, sí.

**daniel Mateo ballesteros molina:** Ya.

**Alejandro Nuñez:** Pues yo creo que lo mejor.

**daniel Mateo ballesteros molina:** De haber un servicio completo orientado al monitoreo de de

**Alejandro Nuñez:** M.

**daniel Mateo ballesteros molina:** la de las acciones, a consultarle a la API, a tenerlo en una tabla y ya luego se dispararán los eventos. otros servicios verán su base de datos, compartirán información desde el centro, pero un servicio que no se puede caer y que tiene que tener alta persistencia tiene que ser solo para monitorear,

**Alejandro Nuñez:** Sí, es verdad, siempre está complicado.

**daniel Mateo ballesteros molina:** pero en general creo que ese es como un un eje central del aplicativo.

**Alejandro Nuñez:** Sí, sí. También lo otro que estaba pensando es que toca meterle en USQL, ¿cierto? Porque con SQL creo que nos quedamos cortos.

**Carlos Alberto Barriga Gamez:** ¿Y en qué sentido?

### **00:50:13**

**daniel Mateo ballesteros molina:** Pues yo estaba viendo

**Alejandro Nuñez:** Pues en el sentido,

**Carlos Alberto Barriga Gamez:** ¿Para qué?

**Alejandro Nuñez:** digamos, de pues como son, o sea, hay que manejar harto volumen de datos, pues digamos para hacer las consultas más rápido, que no se demore tanto, pues digo yo.

**Carlos Alberto Barriga Gamez:** Hm.

**daniel Mateo ballesteros molina:** porque yo creo, o sea, yo estaba viendo que sí me parece usar SQL para datos estructurados como usuarios, permisos e histórico.

**Alejandro Nuñez:** Exacto. Pero digamos para el tema de las comisiones. Ahí sí yo digo.

**daniel Mateo ballesteros molina:** Yo yo creo que las comisiones también la podemos votar en en estructurado de pronto en un marida de B p y el tema de los logs,

**Alejandro Nuñez:** Okay. Okay.

**daniel Mateo ballesteros molina:** por ejemplo, todo el tema de trazabilidad como Okay. tan errático y puede ser como sea o o demás, eso sí, guardarlo en una no SQL y todo lo que es e procesamiento de texto, guardarlo en volúmenes y con Pearl, o sea, con el lenguaje de programación Pearl. Ah, y con el Astic search.

### **00:51:13**

**Carlos Alberto Barriga Gamez:** La cosa es que digamos los logs también toca mostrarlos al tiempo como qué usuario lo hizo, ¿no? O sea, el usuario X eh hizo muchas transacciones en muy poco tiempo. Ahí sería que como para mostrar esa información en el dashboard de la persona que hace la auditoría llamando esas dos bases de datos como tanto la SQL como la no SQL.

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** es que la, o sea, los logs no van a tener como nombre, edad, no sé qué, si sé cuán as, sino que va a tener el UID de la persona y si necesito saber qué persona corresponde ese UID, le hago una consulta a la base de datos de usuarios y y consigo esa información concreta. Pero la el hilo conector de todos los logs es el UID de la persona. Y lo otro más adelante lo vemos,

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** pero para el tema de la auditoría, una auditoría no se hace como insafti, no se hace como quiero ver lo que pasó los últimos 15 minutos, creo que no se hace tanto.

### **00:52:25** {#00:52:25}

**daniel Mateo ballesteros molina:** Ah, se hace diario. Entonces, podemos mandar un evento de medianoche que compile los logs y que saque una serie de reportes de perfilamiento y que eso es lo que entregamos o que lo haga cada hora o que lo haga

**Alejandro Nuñez:** Sí, sí,

**daniel Mateo ballesteros molina:** periódicamente.

**Alejandro Nuñez:** sí.

**daniel Mateo ballesteros molina:** Eso es algo que también podemos hacer. Pero bueno, ahí estamos volando un poco. Entonces, en el escenario uno decíamos que que es un medio alto. Hagamos un barrio rapidito y y seguimos también vamos

**Carlos Alberto Barriga Gamez:** Y vamos a Ah, bueno,

**daniel Mateo ballesteros molina:** debatir.

**Carlos Alberto Barriga Gamez:** eso lo vamos anotando derecha.

**Laura Culma:** Eh, si quieres yo lo anoto.

**daniel Mateo ballesteros molina:** Gracias.

**Carlos Alberto Barriga Gamez:** Okay, gracias.

**daniel Mateo ballesteros molina:** Entonces, escenario dos, Laura, una inversionista con alguna experiencia bursátil, quiere comprar 10 acciones de Tesla TSLA. Antes de ejecutar la orden, el sistema verifica que Laura tenga los 2500 necesarios disponibles en su fondo. Luego de confirmar la compra, Laura recibe una notificación del detalle de la transacción y actualización de su portafolio, reflejando las nuevas acciones adquiridas.

### **00:53:40**

**daniel Mateo ballesteros molina:** Ese es alto para

**Laura Culma:** Ese yo creo que lo podíamos implementar.

**daniel Mateo ballesteros molina:** mí.

**Laura Culma:** ¿Por qué lo dices?

**daniel Mateo ballesteros molina:** ¿Qué es alto? alto. Es que nos interesa,

**Carlos Alberto Barriga Gamez:** Alto es que es muy complejo,

**Laura Culma:** Eh,

**Carlos Alberto Barriga Gamez:** creo. Sí,

**Laura Culma:** Ajá.

**Carlos Alberto Barriga Gamez:** no.

**Laura Culma:** Sí. Yeah.

**Carlos Alberto Barriga Gamez:** Yeah.

**daniel Mateo ballesteros molina:** Ah,

**Laura Culma:** Sí, está bajo medio alto.

**daniel Mateo ballesteros molina:** yo lo entendí al revés.

**Laura Culma:** Bajo es fácil, medio es más o menos si alto, difícil.

**daniel Mateo ballesteros molina:** Ya voy. Bajo.

**Laura Culma:** Sí, yo también digo que

**Alejandro Nuñez:** Sí, estoy de acuerdo.

**Laura Culma:** listo. Gigente.

**daniel Mateo ballesteros molina:** Ya. Roberto, un trader experimentado, utiliza el sistema para monitorear acciones de Amazon. Configura una alerta para ser notificado si el premio el precio de Amazon cae por debajo de los 3,000. Cuando esto ocurre, recibe una notificación al celular, lo que le permite ejecutar una compra rápidamente antes de que el precio suba nuevamente.

### **00:54:42** {#00:54:42}

**daniel Mateo ballesteros molina:** Esto de notificación al celular, ¿qué es? Un Telegram,

**Laura Culma:** Yo que debe ser como un correo,

**daniel Mateo ballesteros molina:** un SMS.

**Laura Culma:** tal vez un mensaje como, "E, ya bajaron,

**Carlos Alberto Barriga Gamez:** e en los

**Laura Culma:** compra ya, da clic en este enlace y compra ya o algo así.

**Carlos Alberto Barriga Gamez:** notificación. No, eso sí está. No, no tengo claro si es en la notificación que le mande de la plataforma, o sea, estando dentro del de la aplicación. No, no creo. Sí, pues, o sea, al menos el mensaje de Laura decía como que em podía hacer un mensaje o el correo o al celular y como que lo planteaba más fácil que era un mensaje que le llegara al correo.

**Laura Culma:** Sí, yo creo que es más fácil plantear lo que le lleggaue al correo. Ese celular está muy, o sea, puede ser el correo y si tiene el celular, el correo, el correo en el celular, pues, Ajá. le llega ahí.

### **00:55:38**

**daniel Mateo ballesteros molina:** al correo.

**Laura Culma:** Sí.

**Carlos Alberto Barriga Gamez:** Pues supongo que más que nada de pronto es por el hecho de implementarlo nosotros, porque no sé, puede ser que para hacerlo nosotros pues podemos crear un no sé, un correo ficticio y vamos a poder probar que efectivamente le llegue el correo con un teléfono. Creo que es más complejo.

**Laura Culma:** Sí, ¿no?

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** Y eso es como cargos por minuto. Quién sabe cómo harán eso. La verdad no tengo ni idea.

**Carlos Alberto Barriga Gamez:** Desde que él tenga el correo electrónico de la persona a la que quiere le quiere mandar el mensaje o al que le toca notificarle, pues se le manda y ya. por teléfono.

**Alejandro Nuñez:** Sí, es verdad.

**Laura Culma:** Este igual yo creo que este está un poco más sencillo que el primero. Lo que decía ahorita Mateo de que el primero era como en todo el tiempo estar monitoreando y además este es como cuando debajo de los 3000 avisar y de solo una acción de Amazon.

### **00:56:48**

**Laura Culma:** Yo a este le daría y bueno, también le daría como medio alto, pero no tan alto como el uno.

**Alejandro Nuñez:** Sí, como me Yeah. y como medio por ahí.

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** También voy medio, pero me me raya un poco esa notificación al celular tocado porque luego está un bot de Telegram, ¿no? Eso es posible.

**Laura Culma:** El tema es que tendríamos que garantizar que todos nuestros usuarios, bueno, o al menos los que activen esa opción tengan Telegram. Creo que es un poco más difícil por ese lado, mientras que el correo igual es un dato que vamos a pedir sí o sí para el registro del usuario. Go\!

**daniel Mateo ballesteros molina:** Ya, de acuerdo. Sofía revisa su portafolio y nota que sus Ah, perdón, perdón, perdón, perdón. Ya. Ah, disculpen. Entonces, nos movemos con medio alto, ¿cierto?

**Laura Culma:** Sí,

**Carlos Alberto Barriga Gamez:** medio lo que dijo como medio,

**Laura Culma:** me di.

**Carlos Alberto Barriga Gamez:** no tan alto como el el primero.

### **00:57:53** {#00:57:53}

**Carlos Alberto Barriga Gamez:** Ah.

**daniel Mateo ballesteros molina:** Ya, o sea, hace medio. Ya. Cuarto, Sofía revisa su portafolio y nota que sus acciones de envidia han aumentado un 15% desde que las compró. Con esta información, Sofía decide vender una parte de sus acciones. Esto a mí ya me parece más complejo, porque esto sí va como por usuario, ¿no? O sea, yo compro hoy 10 acciones y Pepe compra 10 acciones. mañana yo las compro un precio, él las compra un precio, pero entonces toca hacerle como monitoreo usuario por usuario y monitoreo constante y asíncrono. No.

**Laura Culma:** Eh, yo creo que eso es más como eh si, o sea, yo como lo entiendo ahí es que el programa debe como poner tus acciones han han aumentado tanto desde que las compraste, tus acciones han bajado tanto desde que las compraste. Pero eso solo se debe ver en la página, o sea, creo que igual no es como tampoco que lo notifique nada, sino que sin más cuando entre diga, "Ha aumentado tanto, ha disminuido tanto." Y no creo,

### **00:59:13** {#00:59:13}

**Laura Culma:** o sea, yo lo no lo veo tan complejo porque sin más sería guardar el el

**daniel Mateo ballesteros molina:** Ah, claro, porque es su portafolio.

**Laura Culma:** precio Ajá.

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** Mhm.

**Laura Culma:** guardar el precio de Ajá.

**Carlos Alberto Barriga Gamez:** el prest que la compró.

**Laura Culma:** el precio al que la compró y nada más calcular cuánto ha esto ha

**Carlos Alberto Barriga Gamez:** Sí,

**Laura Culma:** aumentado.

**Carlos Alberto Barriga Gamez:** ya coger de, o sea, tiene el precio el que la compró y se hace eh se llama a la API, pues se verifica en cuánto está actualmente y se hace la comparación y ya pues ahí sale el resultado de cuánto aumentó.

**Laura Culma:** Ajá. el porcentaje. Exacto. Igual, de hecho, podríamos poner como dime

**daniel Mateo ballesteros molina:** Pregunta capciosa. Si llego yo y compro una acción hoy a un peso y mañana la compro a 2 pesos porque, bueno, ambos estaban a mitad de precio. ¿Cuándo puedo decir que mis acciones totales subieron un 15%?

### **01:00:09** {#01:00:09}

**Carlos Alberto Barriga Gamez:** Pues era como individualmente creo que solo menciona como no yo cada acción tiene un precio.

**daniel Mateo ballesteros molina:** O sea,

**Carlos Alberto Barriga Gamez:** Sí.

**daniel Mateo ballesteros molina:** podríamos podríamos decir que yo compré dos acciones en 3 pesos,

**Laura Culma:** M.

**daniel Mateo ballesteros molina:** o sea,

**Carlos Alberto Barriga Gamez:** Okay.

**daniel Mateo ballesteros molina:** que cada acción a mí me salió en 1.5 pesos. Si yo eh si la acción está en 1.7 7 pesos. Eh, es vender.

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** Es eso.

**Carlos Alberto Barriga Gamez:** sí. Pues, o sea,

**Laura Culma:** Ah.

**Carlos Alberto Barriga Gamez:** es que igual la acción, a pesar de que sean, no sé, dos acciones de Apple, es que se me hace raro su pregunta, porque también eso que dijo usted, que digamos el día uno compró la acción a 100 pesos y el día dos también compró otra acción a 150 pesos,

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** pero igual son dos acciones diferentes, o sea, es la acción A y la acción B, a pesar de que sean de la misma compañía, sean dos acciones de Apple.

### **01:01:09** {#01:01:09}

**Laura Culma:** Eh, yo creo que igual eso no sigue sin estar difícil porque podemos tener un listado, o sea, ver portafolio, listado de registro de las acciones y un botoncito que diga qué tanto ha aumentado mi acción o cómo está mi acción hoy en día y que ese botón la calcule y eso sería mucho más fácil. De hecho, como que no tendría que estar ahí ese porcentaje todo el tiempo, sino que sin más está el listado de las acciones. Si Mateo compró hoy una a 100 pes y mañana a 100 pes, está el lista de las acciones con la fecha. Ahí ahí mismo mostrarle en ese listado el precio a la que la compró y si él él selecciona en el botón como a cómo está hoy o sin más en ese listado ver como hoy está a tanto y que eso lo muestre en ese listado como acción

**daniel Mateo ballesteros molina:** No me olvidé.

**Laura Culma:** número el día tan compra tal hora eh a tal precio. dos puntos a tanto y así sucesivamente con todas las acciones.

**daniel Mateo ballesteros molina:** Pero, ¿cuándo podemos decir que subió el 15%?

### **01:02:21**

**daniel Mateo ballesteros molina:** O sea, vuelve mi ejemplo. Si hoy compro una acción a un peso, mañana la compro a 2 pesos. Pasado mañana la acción vale 200 1.15 pesos, ¿cierto? En total, en total cada acción a mí me salió en 1,5 porque yo tengo dos acciones que compré por 3 pesos, pero hoy que está en 1.15 subió 15% mi primera acción y bajó 75% mi segunda acción. Entonces debería decirme compre, pero eso no es cierto porque aquí estoy perdiendo plata. Sí. Sí, no, no, no sé si me estoy enredando.

**Laura Culma:** No, yo no entiendo.

**Carlos Alberto Barriga Gamez:** Es fue como enredado,

**Laura Culma:** Es que igual yo no sé cómo funciona eso de las acciones.

**Carlos Alberto Barriga Gamez:** pero es que igual eso era por separado por acción,

**Laura Culma:** Yo no tengo ni idea cómo funciona. Ajá.

**Carlos Alberto Barriga Gamez:** o sea,

**Laura Culma:** Sí.

**Carlos Alberto Barriga Gamez:** o sea, a pesar de que sea de la misma compañía,

**daniel Mateo ballesteros molina:** E es que yo

### **01:03:11** {#01:03:11}

**Carlos Alberto Barriga Gamez:** o sea, es de la misma compañía y yo lo compro el día a 100 pesos,

**daniel Mateo ballesteros molina:** Mm.

**Carlos Alberto Barriga Gamez:** bueno, el día uno la compro a 100 pes y el día dos también compro otra a 200 pes. y sube la acción a 300 o no, mejor sube a 150 para que quede un intermedio.

**daniel Mateo ballesteros molina:** Ya sube a 150\.

**Carlos Alberto Barriga Gamez:** Yo podría vender la yo podría vender la primera para recuperarle un porcentaje, pero la segunda acción no la podría vender porque estaría perdiendo. Es como eso, creo.

**daniel Mateo ballesteros molina:** Pero es que para mí es para mí acción es acción.

**Carlos Alberto Barriga Gamez:** Va separado por aquí.

**daniel Mateo ballesteros molina:** Ambas acciones van en lo mismo hoy o bueno, al tercer día. No es como que las acciones estén desacopladas. Yo compro 10 acciones o una acción.

**Carlos Alberto Barriga Gamez:** Pero puedo vender de a una acción o de a dos acciones o a tres,

**daniel Mateo ballesteros molina:** Y claro,

### **01:04:03**

**Carlos Alberto Barriga Gamez:** pero o sea, Ah.

**daniel Mateo ballesteros molina:** pero yo no yo no siento que las compras estén Ah, bueno, eso es lo otro, ¿no? Porque digamos ah, envidia, envidia, envidia saca 100 acciones a 1000 pesos, ¿cierto? y mañana una sola acción la divide en 10 acciones más que las vende a 1 cada acción. representan porcentajes diferentes de la compañía, ¿no? Si yo hoy compro una acción y mañana compro otra acción exactamente igual, ambas acciones me dan el mismo porcentaje de la compañía, o sea, tendría el doble porcentaje de la compañía de una acción, pero eh pero es que es diferente.

**Laura Culma:** Yo creo que igual deberían estar separadas,

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** no sé.

**Carlos Alberto Barriga Gamez:** Porque es que igual la diferenciación se va a hacer sobre el precio base al que yo compré esa acción, a pesar de que la haya comprado en dos días diferentes. Eh, lo que decía como que la la misma acción de Apple yo la compré en dos días diferentes, el día uno en 100 pesos y el día 2 en 200\. Y si el día 3 está en 150, yo puedo vender la primera porque aumentó 50\. Entonces, pues le gano 50 pesos.

### **01:05:16** {#01:05:16}

**Carlos Alberto Barriga Gamez:** Pero la acción dos yo no la voy a querer vender porque pues le perdería 50\. Es es como esa no sé si pero ves el porcentaje va basado en en cuanto yo la compré en el momento en que la compré y verificando el día.

**daniel Mateo ballesteros molina:** Ya, pero yo yo creo entonces que esta es una pregunta puntual que le podemos hacer al profesor como cliente, pero en general no le veo mucha dificultad.

**Carlos Alberto Barriga Gamez:** Sí. No.

**Laura Culma:** Sí. Y tampoco yo igual creo que si es flexible con eso, podemos manejarlo de la manera en que nos beneficie un poco a nosotros sin tanto. O sea, igual bueno, de hecho yo no sé nada de acciones, así que no sé cómo funcionará en el mundo real eso,

**daniel Mateo ballesteros molina:** Voy bajado

**Laura Culma:** pero sí tampoco. Eh, y la pregunta,

**Carlos Alberto Barriga Gamez:** Có No hayț.

**Laura Culma:** ¿cómo la anoto? O sea, para que no se nos olvide.

**daniel Mateo ballesteros molina:** ¿Cómo se determina que una que las acciones aumentaron un 15%?

### **01:06:37** {#01:06:37}

**Laura Culma:** Vale, listo. Y ese bajo. Listo.

**daniel Mateo ballesteros molina:** Entonces, Pedro Aal. Ah, bueno. Escenario cinco. Pedro accede al sistema. Al iniciar sesión como parte del proceso de autenticación, el sistema envía un código de verificación al correo electrónico y o a su celular. Solo después ingresa ese código puede acceder a su cuenta, lo que asegura una capa de seguridad adicional.

**Alejandro Nuñez:** Fácil.

**daniel Mateo ballesteros molina:** Fácil. baja.

**Laura Culma:** T

**Alejandro Nuñez:** Sí, bajo. Muy bajo.

**daniel Mateo ballesteros molina:** Sí,

**Alejandro Nuñez:** Pues para todo lo demás.

**daniel Mateo ballesteros molina:** pero yo sí quiero eh colocar un comentario importante y es que nosotros no aseguramos seguridad. O sea, en ningún documento podemos decir que aseguramos seguridad. Ese es el tipo de cosas que uno no puede asegurar. H, o sea, nosotros e velamos, nosotros apuntamos, mejor, pero uno no puede asegurar seguridad. Eso es muy peligroso.

### **01:07:47** {#01:07:47}

**daniel Mateo ballesteros molina:** No poder, o sea, no no puede ser un comentario ni puede salir en ningún documento que nosotros aseguramos seguridad. Ya, eso era un comentario.

**Alejandro Nuñez:** Okay.

**daniel Mateo ballesteros molina:** Ya todos de acuerdo que baja, ¿cierto?

**Alejandro Nuñez:** Sí, sí,

**Carlos Alberto Barriga Gamez:** Sí. Yeah.

**Alejandro Nuñez:** sí.

**daniel Mateo ballesteros molina:** Listo. Ahí fue. Escenario seis. María es una inversionista y utiliza la plataforma para gestionar su portafolio de acciones, pero dado que no tiene tiempo suficiente para analizar diariamente los movimientos del mercado, ha solicitado los servicios de un comisionista a través de la pres de la plataforma. A partir de aquí se plantean cuatro momentos. Inicio de la relación del con el comisionista. Al registrarse, María accede a la opción de seleccionar un comisionista certificado dentro de acciones UD. María selecciona Carlos, un experto en mercados financieros, quien revisa su perfil de inversión de María y define una estrategia personalizada con base en su nivel de riesgo y objetivos financieros.

### **01:08:50** {#01:08:50}

**daniel Mateo ballesteros molina:** Eh, propuesta de estrategia. Carlos sugiere eh diversificar el portafolio de María invirtiendo en seor. tecnológicos y energéticos usando las herramientas y dashboards del análisis. Carlos presenta una propuesta que incluye comprar 50 acciones de Apple y 30 acciones de Axon Mobil. Ejecución de las órdenes. María revisa la propuesta directamente desde su panel de plataforma donde puede aprobar con un solo clic. Al hacerlo, Carlos firma las órdenes y estas son enviadas al mercado a través de la API de ejecución de órdenes. María recibe la notificación que confirma que la transacción se ha completado exitosamente. Reportes y transparencia. Al final del mes, si María así lo especificó durante el registro o si lo solicitó posteriormente al actualizar o gestionar su perfil, recibe un reporte detallado generado automáticamente, donde puede ver las ganancias obtenidas, las comisiones cobradas por Carlos y por acciones UD. entiendo yo que este tema de que me preocupaba que es como el nivel de riesgo y objetos financieros, eso es un trabajo humano, o sea, eso no lo tiene que hacer el aplicativo, la hace Carlos.

### **01:10:11** {#01:10:11}

**Alejandro Nuñez:** Exactamente. Eso sería como un rol dentro de la aplicación, diría yo.

**daniel Mateo ballesteros molina:** Claro, él para ser comisionista asume la responsabilidad de su nivel de riesgo y objetivos financieros.

**Alejandro Nuñez:** Exactamente.

**daniel Mateo ballesteros molina:** La pregunta es, ¿cómo se mide el nivel de riesgo? O sea, si eso lo parametrizamos o eso más bien es un párrafo, una cosa abstracta y ambigua que él considera para sus adentros.

**Alejandro Nuñez:** Sería revisar un documento.

**Carlos Alberto Barriga Gamez:** Pero el nivel de riesgo no lo va Carlos, creo. O sea, el nivel de riesgo lo va María porque es la finalmente el usuario, o sea, es es ella quien quien es la de la plata, ¿sí? O sea,

**daniel Mateo ballesteros molina:** Pero,

**Carlos Alberto Barriga Gamez:** ¿cuánto está dispuesto a perder o a ganar según sí

**daniel Mateo ballesteros molina:** pero María dice, eh,

**Carlos Alberto Barriga Gamez:** y pues según eso se definen las inversiones.

**daniel Mateo ballesteros molina:** el texto dice el texto dice,

**Laura Culma:** Sí,

**daniel Mateo ballesteros molina:** "María selecciona a Carlos,

**Laura Culma:** creo que

### **01:11:08** {#01:11:08}

**daniel Mateo ballesteros molina:** un experto en mercados financieros, quien revisa su perfil de inversiones de María y define una estrategia personalizada con base a su nivel de riesgo y objetivos financieros. Ah,

**Carlos Alberto Barriga Gamez:** María es la que tiene los objetivos financieros.

**Laura Culma:** pues creo que solo Ajá.

**daniel Mateo ballesteros molina:** miento. Claro, claro.

**Carlos Alberto Barriga Gamez:** Ella era lo que les decía.

**daniel Mateo ballesteros molina:** Bro.

**Laura Culma:** y no que eso

**Carlos Alberto Barriga Gamez:** ¿Qué decías, Laura? Bueno,

**Laura Culma:** debería estar como igual parametrizado en nuestra en nuestro programa. Es como digamos, no sé, cuando jugamos cartas, ustedes saben como, no sé, 21, han jugado 21, pues como que uno está cerca del 21, pero si pido una carta más es alto riesgo. Entonces, eso debería estar parametrizado y como que igual nosotros establecemos los parámetros,

**Carlos Alberto Barriga Gamez:** Yeah.

**Laura Culma:** hacemos una investigación financiera y como que ahí ponga María como qué nivel de riesgo está dispuesta a arriesgar.

**Carlos Alberto Barriga Gamez:** Siento que serían como atributos finalmente de de María, ¿sí?

### **01:12:10** {#01:12:10}

**Carlos Alberto Barriga Gamez:** Atributos del usuario con los cuales se definirá eso, el nivel de riesgo. Y bueno, los objetivos financieros, ya ella dirá qué acciones, qué acciones quiere comprar, si son de tecnología, deporte, alguna cosa así. Pero sí, sí es son como atributos.

**daniel Mateo ballesteros molina:** Entonces yo aquí entonces tendría dos preguntas. Por un lado, ¿cuál es la parametrización del nivel de riesgo? Y por otro, ¿qué relación tiene el comisionista con la accionista, con con María? Es decir, si el objetivo está orientado a tiempo, dinero, voy a trabajar por, o sea, yo trabajo, le ofrezco este plan y si usted lo acepta, pues la hicimos o voy a trabajar con usted durante un mes o voy a trabajar con usted hasta que lleguemos a esta meta o nos vamos a mantener juntos.

**Laura Culma:** Eh, no creo que igual, bueno, como yo lo yo lo entiendo, es que María eh contacta a Carlos y creo que abajo hablaba de como cuando una habla con un comisionista le tiene que dar un porcentaje de lo que gana o del dinero, algo así había leído Entonces,

### **01:13:19** {#01:13:19}

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** en cada venta y compra.

**daniel Mateo ballesteros molina:** el 2%.

**Carlos Alberto Barriga Gamez:** En cada venta y compra. Eh, creo que era lo del 2%, mejor dicho,

**Laura Culma:** sí, algunas cosas. Sí,

**Carlos Alberto Barriga Gamez:** era el eh eh no entias no no era el 2%,

**Laura Culma:** exacto.

**Carlos Alberto Barriga Gamez:** era el 2% dividido en un 60 40\. O sea, eh digamos eh María compraba una acción, entonces eh era eh lo que debía pagar María era el valor de la acción más eh un 2% que un 60% se le se va hacia los dueños de la plataforma, o sea, nosotros, algo así básicamente. y un 40% se va a al comisionista si lo tiene. He.

**daniel Mateo ballesteros molina:** Exacto. Pero mi pregunta sigue en pie. El comisionista entrega un plan de trabajo, María lo acepta y se acabó la transacción o el comisionista le dice a María,

**Laura Culma:** Sí.

### **01:14:21** {#01:14:21}

**daniel Mateo ballesteros molina:** "Vamos a montar tal plan durante un mes y no sé qué.

**Laura Culma:** No, no, no. Yo como yo lo entiendo es solo para esa cosa. O sea, si yo tengo una duda, te la pregunto y ya se acabó. O sea, igual yo lo pienso igual como el juego de cartas, como yo estoy ahí jugando. Alejo, necesito que me ayudes y si me ayudas, o sea, igual te voy a pagar. ¿Me ayudas, Alejo? Sí, Mila, te propongo que juegues esta mano así, tal. Okay, gracias. Lo hago. Presiono botón. Okay, Alejandro, sígan. Mira, toma tú esta y ya. Aí, termina. No creo que sea como un plan de no vamos a hacer un plan de 3 meses, vas a hacer esto y cada día le tendría que estar enviando como, no sé cómo seguir el plan. Yo como lo veo así es una cosa de una vez y ya. Yeah.

**daniel Mateo ballesteros molina:** Ya. Okay. Y cuando dice que puede aprobar e puede aprobar parcialmente, por ejemplo,

### **01:15:22**

**Laura Culma:** No creo que

**daniel Mateo ballesteros molina:** en el ejemplo tengo 50 acciones de Apple y 30 de Exod Móil. Y yo digo, Exoton Mobil es una empresa la putería y Apple le está yendo del c\*\*\*\*\*. Solo quiero comprar las 30 de Exot Móil. Es se pueden hacer como aceptaciones parciales o el plan es completo.

**Laura Culma:** Uy, no sería complicarnos mucho, yo creo. Yo ese lo veo muy difícil. ¿Por qué? Porque son varias cosas. Uno, hay que hacer eso. Eh, no sé qué tan fácil sea, o sea, no sé cómo se manejaría eso. O sea, tipo se envía un mensaje, o sea, Carlos le envía un mensaje y María le dice, "Lo apruebo." Pero ya a fondo, ¿cómo se maneja esa aprobación? Como que igual se llenarían unos campos. O sea, no tengo ni idea cómo sería eso el tema con el comisionista de luego igual calcular eso y luego reflejárselo en el perfil del comisionista, descontarle igual a María lo que se le va a pagar a él en caso de que se rechace.

### **01:16:21**

**Laura Culma:** Ahí se le pagaría algo a Carlos, porque igual él está como haciendo un trabajo, diciéndole el plan ahí, ¿cómo se maneja eso?

**Carlos Alberto Barriga Gamez:** Y la cosa es que también lo interesante El caso es que ahora en Carlos también, o sea, compra las acciones por ella, no es creo que, o sea, como que ella lo acepta, pero es como si Carlos tomara control del usuario de ella un poco, más o menos. No sé, él es el que hace la compra.

**Laura Culma:** Sí, eso es raro.

**Carlos Alberto Barriga Gamez:** Entonces,

**daniel Mateo ballesteros molina:** con el dinero de ella.

**Carlos Alberto Barriga Gamez:** porque dice Carlos firma las órdenes y estas son enviadas al mercado a través de la API de ejecución de órdenes. María recibe notificaciones que confirman que las transacciones se han completado exitosamente. H

**daniel Mateo ballesteros molina:** Luego lo otro que yo me pregunto es, o sea, yo entiendo que para ganar plata con acciones uno tiene que comprar y vender o vender y comprar, como que no no hay de otra.

### **01:17:24**

**daniel Mateo ballesteros molina:** Y y entonces si Carlos sugiere hoy vender y mañana comprar, eh todas esta este plan tendría que ser como a plazo, ¿no? Y y hasta qué punto sería esto cortado, porque si por ejemplo la primera que es ella detecta que tal transacción bajó de tanta plata y desea no seguir adelante, ¿la puede hacerlo, puede no estar de acuerdo con el plan que él propone a la mitad del camino?

**Laura Culma:** Eh, Yeah. Lo que te digo igual es que no creo que sea algo de un plan, un plan, o sea, es algo yo, como lo veo, es algo de una vez, de hoy, eh, estoy supergosa, quiero comprar algo y quiero comprar de deportes ya hoy. Me dices, esto lo apruebo y lo rechazo hoy ya. Si mañana quiero hacer lo mismo, mañana te digo, uy, no, hoy no estoy tan riesgosa, tengo estos objetivos. Y mañana tú me envías el plan.

**Carlos Alberto Barriga Gamez:** Y es que piénselo que igual será como, o sea, de verdad tomando como el rol real, o sea, será una persona, un comisionista que estará detrás de esa cuenta, que tendrá esa cuenta de comisionista y le enviará el plano hoy a María y María le dirá, "¿Sí o no? Invierte." y lo invierte de una vez y después,

### **01:18:52** {#01:18:52}

**daniel Mateo ballesteros molina:** Ho.

**Carlos Alberto Barriga Gamez:** no sé, a los dos días, lo que sea, cuando él vuelva a hacerlo, vuelva a a darle a mandarle otro plan, pues sí se lo mandará y ella aceptará o no y se comprará o no se comprarán las acciones. La cosa es los permisos que él mantiene.

**Laura Culma:** Sí,

**Carlos Alberto Barriga Gamez:** No sé si me

**Laura Culma:** yo estoy de acuerdo con Carlos. Eso es un tema de permisos muy raro de que igual usa el dinero de María o María lo compra igual luego le transfiere dinero a Carlos. De acuerdo con Carlos con Carlos de acá.

**Carlos Alberto Barriga Gamez:** Sí. O sea,

**Laura Culma:** Yeah.

**Carlos Alberto Barriga Gamez:** ahí la cosa es que, ¿cómo será? Sí, porque tiene que tomar control de su dinero después de que acepte. hacer la compra y después debe y bueno, se debe hacer las verificaciones obviamente de que tenga el saldo disponible, no solamente para hacer la compra de la sesión, sino también del del porcentaje que va a recibir Carlos en su cuenta por haber le ayudado a comprar esa acción y el porcentaje que va a recibir la empresa, o sea, ¿cómo es que se llama?

### **01:20:10**

**Carlos Alberto Barriga Gamez:** acciones suas o sea, por ser intermediaria para que María pudiese comprar esas acciones.

**daniel Mateo ballesteros molina:** Pero solo para sintetizar, entonces lo que ustedes dicen es, María tiene un perfil actual. Ese perfil actual tiene 20 acciones de Apple, 20 acciones de Exon. Envía su perfil a un comisionista, ese comisionista lee el perfil, los objetivos y el riesgo de ella y determinan que es mejor en este momento comprar más acciones y ya se jodió. o si él considera vender de sus 40 acciones, de sus 20 y 20, vender cinco y cinco y comprar tantas. Y es en este momento concreto, ese es el rol del comisionista.

**Carlos Alberto Barriga Gamez:** Sí,

**Laura Culma:** Sí. Pip.

**Carlos Alberto Barriga Gamez:** básicamente. Y esperando la aceptación de ella, si aceptado o no acepta y y lo hace.

**daniel Mateo ballesteros molina:** Sí, yo yo siento que no es tan así,

**Carlos Alberto Barriga Gamez:** si lo aceptó,

**daniel Mateo ballesteros molina:** pero en general creo que tiene una complejidad alta.

**Laura Culma:** Sí, yo igual.

### **01:21:23**

**daniel Mateo ballesteros molina:** Entonces creo que de acá podemos sacar un par de preguntas interesantes, pero dejarlo en alto con baja prioridad de colocarlo.

**Laura Culma:** ¡Epa\!

**Carlos Alberto Barriga Gamez:** ¿Cuáles eran las preguntas que tenía?

**Laura Culma:** De acuerdo.

**Carlos Alberto Barriga Gamez:** Como yo no sé, Laura las las están las están anotando así.

**Laura Culma:** Eh, yo tengo dos. Eh, la primera es el punto cinco de los requerimientos adicionales y dos, eh, cómo se determina que las acciones aumentaron en un 15%.

**Carlos Alberto Barriga Gamez:** Y si algo ponle,

**Laura Culma:** Tengo esa

**Carlos Alberto Barriga Gamez:** puedes ponerle que eso es para el escenario 5co como para saber eso, para tener referencia a eso.

**Laura Culma:** Ah, okay. Lo del 15% para el escenario 5\.

**Carlos Alberto Barriga Gamez:** Si es sí escenario cinco

**Laura Culma:** Sí.

**daniel Mateo ballesteros molina:** No. Lo del 15% es para el 4,

**Carlos Alberto Barriga Gamez:** cuatro,

**daniel Mateo ballesteros molina:** ¿no?

**Carlos Alberto Barriga Gamez:** sí, para que sepamos exactamente pues de qué de qué escenario es,

**Laura Culma:** Okay,

**Carlos Alberto Barriga Gamez:** porque después no nos perdemos y no sé el seis qué preguntas tenga

### **01:22:14**

**Laura Culma:** listo.

**Carlos Alberto Barriga Gamez:** Mateo para guardar.

**daniel Mateo ballesteros molina:** Sí, yo tenía entonces lo de la la eh cómo se parametriza el nivel de riesgo,

**Carlos Alberto Barriga Gamez:** días.

**daniel Mateo ballesteros molina:** los objetivos financieros. Ah, y yo dejaría solo por los jajas, eh, porque sí que hay como algo importante aquí detrás, eh, ¿qué tanto permiso tiene el comisionista en en sus acciones y ese para el

**Laura Culma:** Ok.

**daniel Mateo ballesteros molina:** escenario seis? Creo que esas serían las tres preguntas, aunque igual siento que, o sea, a a nivel de reglas de negocio es particularmente delicado, pero a nivel de código es muy sencillo, ¿no? Esto es un Tinder, junte personas y envíe solicitudes, responda solicitudes y entregue reportes. Es es como el resumen. A nivel técnico creo que sencillo, a nivel de regla de negocio me parece complicado.

**Laura Culma:** Eh, a mí en ambos casos se me hace difícil igual en la reunión tratar de priorizar los puntos que potencialmente hagamos con las preguntas y ya Pues pues sí, preguntarle las cosas adicionales, siento yo.

### **01:23:38** {#01:23:38}

**daniel Mateo ballesteros molina:** Ciao.

**Carlos Alberto Barriga Gamez:** Si algo anoté en el WhatsApp como por si la de pronto no anotaste algo. No, aquí el

**Laura Culma:** Okay, igual ahí lo tengo. Estoy haciendo notas en el compu,

**Carlos Alberto Barriga Gamez:** epa, tres.

**Laura Culma:** ¿vale?

**Carlos Alberto Barriga Gamez:** Listo. Vamos con el S.

**daniel Mateo ballesteros molina:** siete. Carlos, es una administrador de la plataforma. Su responsabilidad principal es garantizar que el sistema funcione de manera óptima y cumpla las configuraciones necesarias para operar en diferentes mercados internacionales. La situación, la bolsa de Tokyo, TSE, anuncia un cambio de horario de operación debido a un feriado nacional. Carlos debe actualizar los horarios de este mercado en la plataforma para garantizar las órdenes de los usuarios que se procesen correctamente. Acción. Carlos accede al módulo de configuración de mercados dentro del panel de administración de sistema. Este módulo le permite modificar horarios de apertura y cierre, así como agregar restricciones temporales utilizando una interfaz intuitiva, actualizar el el horario del TC y activa una notificación automática para todos los usuarios que se encuentren eh suscritos a este mercado o que tienen operaciones hacia este mercado.

### **01:24:51** {#01:24:51}

**daniel Mateo ballesteros molina:** Resultado. Los usuarios reciben una notifica. Perdón, los usuarios reciben una notificación informándoles sobre el cambio y cómo afecta sus operaciones. Las órdenes pendientes cambian de estado a en revisión. Para mí este no solo es baja,

**Alejandro Nuñez:** Pues sí,

**daniel Mateo ballesteros molina:** sino que es obligatoria.

**Alejandro Nuñez:** sí, yo la verdad no lo veo tan mal.

**Laura Culma:** Sí,

**Alejandro Nuñez:** Si está viable. M.

**Laura Culma:** lo único que me que no entiendo si puede subir es lo de las órdenes pendientes en revisión, o sea, eso que tiene que ver con el horario. Porque igual si estaban pendientes, pues estaban pendientes, pero ese en revisión, ¿qué significa? O sea, si ya estaban pendientes, igual estaban en pendientes, pero no sé qué se tiene que revisar con ese cambio de horario. Ya.

**Carlos Alberto Barriga Gamez:** entiendo es que digamos, o sea, dependiendo de los horarios a no sé En cada cada bolsa tiene pues su horario y también tiene el horario en donde está operando. Sí. Entonces fuera de ese horario tú no puedes comprar acciones.

### **01:26:11** {#01:26:11}

**Carlos Alberto Barriga Gamez:** Entonces tiene si yo decido ahorita comprar una acción, pero el mercado no está abierto, entonces eso queda en cola y ya la plataforma me notificará cuando ya esté abierto para hacer la compra.

**Laura Culma:** Eh,

**daniel Mateo ballesteros molina:** Ok.

**Laura Culma:** okay,

**Carlos Alberto Barriga Gamez:** O sea,

**Laura Culma:** pero igual ya te será una orden pendiente.

**Carlos Alberto Barriga Gamez:** de qué te refieres? O sea,

**Laura Culma:** Es que lo que yo no entiendo es que, o sea, supongo que las órdenes pendientes son las que no se han procesado o las que se pidieron después del horario. ¿Por qué cambia el estado ahora a revisión si cambió el horario? O sea, sí, ya igual estaba pendiente, o sea, Me refiero a que ha de cuenta que yo el tal mercado operaba de 6 a 8 de la noche. Igual yo compré en este momento una acción. Igual está en pendiente la acción porque no se ha procesado porque el mercado no está abierto. Se procesará cuando abra de nuevo. Pero, ¿por qué va a cambiar esa orden pendiente a revisión?

### **01:27:23**

**Laura Culma:** ¿Qué se va a tener que revisar de eso? Porque pues eso lo hice ahí a lo último. Eso es lo que no comprendo. O sea, ¿qué es lo diferente a que pase en revisión? O sea, ¿qué se va a tener que revisar? ¿Qué va a cambiar a que esté pendiente? Porque igual pues sí, o sea, digamos, si el horario cambia igual va a estar pendiente la orden. Pero ese en revisión, ¿qué qué significa?

**Carlos Alberto Barriga Gamez:** Es que no sé si como sí está como en cuenta reacción porque como que no nombran un estado pendiente, o sea, no nombrar el estado eh o no sé si en alguna otra parte del documento digo como

**daniel Mateo ballesteros molina:** Ah, pero pero más adelante más adelante si hay

**Carlos Alberto Barriga Gamez:** finalizado, pendiente o en revisión o sí

**daniel Mateo ballesteros molina:** uno que dice como si yo compré una acción pero no se ha procesado el pago o el que la está vendiendo, pues todavía Ya no me he aceptado la compra, eh, y todavía la puedo cancelar.

### **01:28:20** {#01:28:20}

**daniel Mateo ballesteros molina:** Es en pendiente.

**Carlos Alberto Barriga Gamez:** también. Exacto. Si que digamos,

**Laura Culma:** Okay.

**Carlos Alberto Barriga Gamez:** bueno, eso es interesante por el tema del tiempo, o sea, cuánto tiempo se tiene o en cuánto tiempo se va a hacer efectiva la acción

**Laura Culma:** Sí. ¿Y quién va a revisar que

**Carlos Alberto Barriga Gamez:** para que yo pueda reversarla.

**Laura Culma:** o ya la anotó?

**daniel Mateo ballesteros molina:** Ya,

**Carlos Alberto Barriga Gamez:** Pero ese no es tanto como para ese,

**daniel Mateo ballesteros molina:** de acuerdo.

**Carlos Alberto Barriga Gamez:** sino como para otro que ya ya en

**Laura Culma:** General.

**Carlos Alberto Barriga Gamez:** otro escenario.

**daniel Mateo ballesteros molina:** Es que yo siento que eh las acciones cambian de precio todo el tiempo.

**Carlos Alberto Barriga Gamez:** Hm.

**daniel Mateo ballesteros molina:** Si son aquí las 8 de la mañana y en mi cabeza está abierto China, pero esto aquí China es feriado y se demoraron en en mover el

**Laura Culma:** Ah. Yeah.

**daniel Mateo ballesteros molina:** horario de la bolsa. Hm. Entonces, no está el otro sujeto para que me la acepte hasta dentro de 2 horas que abran el el la bolsa.

### **01:29:17**

**daniel Mateo ballesteros molina:** Entonces, en 2 horas el precio va a cambiar y entonces yo necesito saber que la decisión no está en el accionista, sino que sigue en el en proceso de pago, en proceso de más tarde solicitarlo. Creo que esa es la diferencia.

**Carlos Alberto Barriga Gamez:** Raro ese caso, paren, donde a pesar de que yo compré ahorita, más adelante puede cambiar el precio por lo que cuando ya abra.

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** Entonces ese caso está raro porque entonces yo a qué precio la compro,

**daniel Mateo ballesteros molina:** Claro.

**Carlos Alberto Barriga Gamez:** teniendo cuenta que ahora un precio más alto.

**daniel Mateo ballesteros molina:** Porque pendiente si es acordamos un precio y le estoy pagando su precio acordado, pero en revisiones, ojo, porque pero eso a mí me suena a pajaso mental, no tengo fuentes como para justificar Sí.

**Carlos Alberto Barriga Gamez:** O a menos que sea solamente como una notificación, como ya está disponible la acción que quieres, o sea, como como que yo no le doy que de pronto no haya la opción de comprar de una vez.

**Laura Culma:** Sí,

### **01:30:27** {#01:30:27}

**Carlos Alberto Barriga Gamez:** eh sino que como ya se dio cuenta que el mercado está cerrado,

**Laura Culma:** tal vez está raro.

**Carlos Alberto Barriga Gamez:** entonces simplemente no la va no va a dejar no va a quedar esperando para comprarla, sino que cuando abra el mercado le va a notificar al cliente ya está disponible la acción que quiere, que si todavía la quiere comprar está a tal precio y ya como por no tener ese problema puede ser, no sé.

**Laura Culma:** Sí, igual ya lo anoté.

**daniel Mateo ballesteros molina:** Sí, vale la pena preguntarlo. De cualquier forma, me parece bajo.

**Laura Culma:** Sí, también.

**Carlos Alberto Barriga Gamez:** Pa.

**daniel Mateo ballesteros molina:** Ya. Escenario 8o. Marta es una responsable le es una responsable del área legal. Su rol es asegurar que todas las transacciones en la plataforma se cumplan con las normas regulatorias. Recientemente se identificaron inconsistencias en el volumen de operaciones de un usuario, lo que requiere una revisión detallada. Situación. Marta recibe una alerta eh del equipo de cumplimiento sobre un usuario que ejecutó un número inusualmente alto de órdenes de compra y venta en un periodo corto.

### **01:31:35** {#01:31:35}

**daniel Mateo ballesteros molina:** Según las normativas financieras, estas actividades deben ser revisadas por posibles prácticas de manipulación de mercado. Acción. Marta accede al módulo de auditoría y utiliza los filtros disponibles para revisar todas las transacciones de este usuario de los últimos 30 días. Los datos incluyen fechas, horas de las transacciones, activos involucrados, eh volumen volumen de orden de órdenes y precios y confirmaciones de ejecuciones y detalles de estado de cada orden. Se genera un reporte detallado que incluye resumen de las actividades de usuario, comparativa de patrones de uso promedio de la plataforma, identificación de operaciones anómalas. Marta comparte el reporte con el equipo de cumplimiento para iniciar una investigación más profunda. La plataforma también modifica el estado del usuario automáticamente asignado el estado asignando el estado operaciones restringidas para limitar sus transacciones hasta que se complete la investigación.

**Carlos Alberto Barriga Gamez:** Eso era lo que preguntaba la al inicio, como bueno, eso es una de las mejor dicho, una de las normativas, no sé cuántas más allá, ¿no? Que pues si una persona compra y vende mucho, o sea, en un periodo muy corto, eh puede ser que esté tratando de manipular el mercado.

### **01:32:53**

**Carlos Alberto Barriga Gamez:** Yo me acordaba de la película esa del lobo de Wall Street, lo que hacía como es que eso no era lo que hacía, no me acuerdo qué era lo que hacía, pero como que eh vendía acciones basura a un precio muy alto, convenciendo a la gente y después esas acciones se se desplomaban, o sea, igual manipulaba como el mercado haciendo que gente muy incluyente, qué sé yo, que Nike le comprara una acción. Entonces, otras personas eh se interesaron por esa acción, pero realmente era una acción basura y después iba a bajar de precio, o sea, iban a perder ellos, pero pues él iba a ganar básicamente. Ahí en el complejo está en pero los reportes puede ser en tener los blogs.

**daniel Mateo ballesteros molina:** A mí lo que me preocupa es son las reglas de negocio para definir que una práctica es irregular. Si el profesor nos da qué casos se considera una práctica irregular, lo incluimos. Si no o no.

**Laura Culma:** No, eso hay que llegarle a él con los casos.

### **01:34:05** {#01:34:05}

**Laura Culma:** O sea,

**Carlos Alberto Barriga Gamez:** Sí, es lo que hablamos.

**Laura Culma:** eso es lo que sí.

**Carlos Alberto Barriga Gamez:** M.

**Laura Culma:** O sea, uno no puede decirle, "Profe, ¿qué casos irregulares?" No, pues nosotros también tenemos que investigar eso, como que eso es ya de nuestra parte, o sea, digamos cuando le vayamos a hacer la propuesta, bueno, profe, te vamos a hacer este punto, está fácil con las siguientes prácticas irregulares. Y en el documento poner primera práctica irregular, tan y segunda práctica irregular tan. Esas son las que vamos a implementar. Ya, si él nos dice que no, que hay más prácticas irregulares. Ah, okay, listo. Pero nosotros tenemos que hacer esa parte de investigación.

**Carlos Alberto Barriga Gamez:** Sí, porque si uno se, o sea, si uno se queda esperando al a lo que él diga, pues nos va a comprometer con un montón de cosas del tema.

**Laura Culma:** Ajá. Exacto.

**Carlos Alberto Barriga Gamez:** Al menos ya tenemos una lo de comprar y vender mucho en un periorto. Toca ver qué más hay, cuáles son no tan complejas de implementar y así.

### **01:35:11** {#01:35:11}

**daniel Mateo ballesteros molina:** Manipulaciones de mercado,

**Carlos Alberto Barriga Gamez:** No.

**daniel Mateo ballesteros molina:** spoofing o wash trading, lanzar órdenes falsas para engañar otros sobre la oferta y demanda y comprar y vender uno mismo para simular un volumen falso de transacciones. Esos son dos disparadores que pueden eh que se pueden tener en cuenta. Creo que ahí podríamos tener como un estudio estadístico y demás. Ahí se pueden,

**Carlos Alberto Barriga Gamez:** ¿Qué tan difícil es por usuario hacer esa revisión constante?

**daniel Mateo ballesteros molina:** ¿no?

**Carlos Alberto Barriga Gamez:** ¡Uf\!

**daniel Mateo ballesteros molina:** Yo creo que automático es traumático, o sea, no es viable hacerlo, pero por eso necesitamos un disparador que se dé cuenta que que detecte algo raro y que sea un humano Yeah. que busque los patrones.

**Carlos Alberto Barriga Gamez:** Pues en teoría el mismo disparador, lo que dice usted, los vería esos patrones. Ya es sería como el responsable, Marta en ese caso que dice si sí o no. Mm. ¿Qué nivel le dan?

### **01:36:26** {#01:36:26}

**Laura Culma:** Yo le doy un medio por el tema más por el tema

**daniel Mateo ballesteros molina:** también le en medio.

**Alejandro Nuñez:** Sí, también me dio

**Laura Culma:** de las prácticas de que tanto hay que monitorearlas y eso es lo que ahorita estaba comentando Mateo, porque si no fácil

**Carlos Alberto Barriga Gamez:** Se me hace raro esa parte que dice, bueno, dice se genera un reporte detallado que incluye y bueno, entre eso dice comparativa con patrones de uso promedio en la plataforma. Eso, ¿cómo lo hacemos? ¿Cuáles patrones definimos? O sea,

**daniel Mateo ballesteros molina:** para Esos dos,

**Carlos Alberto Barriga Gamez:** ¿cuáles patrones definimos para compararlos?

**daniel Mateo ballesteros molina:** para mí esos dos, el spoffing y el watch trading, porque hay como una cosa estadística por ahí que te permite como

**Carlos Alberto Barriga Gamez:** Okay. Bueno, sí, buena idea.

**daniel Mateo ballesteros molina:** que te que te dice como la media aritmética es tanto y la desviación estándar es tanto. Si usted se vuela esta desviación estándar, usted es un dato atípico y ese dato atípico lanzó un disparador

### **01:37:26** {#01:37:26}

**Carlos Alberto Barriga Gamez:** Sí, sí, sí.

**daniel Mateo ballesteros molina:** y y enviar 10 solicitudes para la misma empresa de compra y venta, por ejemplo, también es otro disparador.

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** Y nos vamos con esos dos.

**Carlos Alberto Barriga Gamez:** eso está interesante porque yo los había pensado, era como que no tuviese casos completos de compra y venta ya definidos y los comparara con lo que hiciera, ¿no? Sí, es cierto. Con con estas estadísticas se puede hacer algo. Dijimos que medio

**Laura Culma:** Sí, medio me Ev.

**daniel Mateo ballesteros molina:** Parece que el otro tipo de estafas tiene más que ver con cosas que ya no son con el sistema, como tener información privilegiada. Ahí sí no podemos hacer absolutamente nada. Eh, utilizar tus como privilegios de administración de la plataforma para que otra persona no pueda comprar o vender. Ah, comprometerte a vender una acción, pero no dar los los papeles de ella. Ah, y comprar acciones fuera de la ley.

### **01:38:38** {#01:38:38}

**daniel Mateo ballesteros molina:** Esos son como los las irregularidades en compra y venta de acciones más normales. La única a la que podemos meterle mano es el SPOFing y wash trading. Vámonos con esos dos. Definamos el alcance hasta ahí. Sí.

**Carlos Alberto Barriga Gamez:** Y la cosa también es que también nos toca revisar eso Yeah.

**daniel Mateo ballesteros molina:** Sí.

**Carlos Alberto Barriga Gamez:** respecto de la ley colombiana, parce, o bueno, no sé, eso está raro porque igual la herramienta se va a utilizar acá en Colombia, pero eh pues con Exacto.

**Laura Culma:** con diferentes mercados internacionales y creo que igual cada mercado debe tener

**daniel Mateo ballesteros molina:** Ah.

**Carlos Alberto Barriga Gamez:** mercados internacionales que tienen también sus leyes,

**Laura Culma:** su Exacto. tus

**Carlos Alberto Barriga Gamez:** pero pues eh es importante tener esas dos que comentó Mateo y y supongo que también ver cómo se se explican esas en cada normativa, supongo. También otra cosa importante antes de que se me olvide, eh, creo que es un mensaje, lo decía lo que el mensaje de Laura, no me acuerdo que toca verificar pues con cuáles e mercados, ¿no?, cómo se llaman eh cuáles mercados, cuáles bolsas tiene eh la herramienta esa tercerizada, no me acuerdo cómo se llamaba.

### **01:39:55** {#01:39:55}

**Carlos Alberto Barriga Gamez:** Eh,

**daniel Mateo ballesteros molina:** al paca.

**Carlos Alberto Barriga Gamez:** alpaca, eh, con cuáles cuenta porque digamos puede contar con la de Nueva York y la de no sé, otro lado, lo que sea,

**daniel Mateo ballesteros molina:** ¿De

**Carlos Alberto Barriga Gamez:** pero eh en el documento nombra otras a las que, por ejemplo, no nos podemos comprometer porque en definitiva el Paca no las va a tener. Sí. O sea, toca ver cuáles son las bolsas que tiene disponible.

**daniel Mateo ballesteros molina:** acuerdo?

**Alejandro Nuñez:** P.

**daniel Mateo ballesteros molina:** Entonces, por lo pronto, vámonos con medio. No se ve traumático. Yo lo veo viable. Nueve. Luis es unos es uno de los miembros de la junta directiva de la empresa y está interesado en entender cómo evolucionado el negocio en el último trimestre. Busca información sobre el rendimiento financiero de la plataforma y los indicadores claves de crecimiento. Eh, situación. Como parte del informe trimestral, Luis solicita un resumen detallado del desempeño del sistema, incluyendo métricas como cantidad de usuarios activos, volumen total de transacciones procesadas, total eh total y transacciones y comisiones, crecimientos de nuevos usuarios por interés, mercado o sector de interés, acción.

### **01:41:14** {#01:41:14}

**daniel Mateo ballesteros molina:** El equipo de administración utiliza el módulo de reportes empresariales de la plataforma que consolida los datos claves en un dashboard diseñado específicamente para presentar la información de los negocios a accionistas. El informe incluye gráficos de crecimiento, ingresos por puentes y mercado, volumen operado, tendencias del mercado y tipos de usuarios. El de tendencias de mercado es resumen de la cantidad de usuarios y transacciones por mercado y sector. Resultado, Luis recibe un informe claro y visual que le permite evaluar la salud financiera de la empresa. Alar un crecimiento significativo en un en un marcador en particular,

**Laura Culma:** Yeah.

**daniel Mateo ballesteros molina:** propone a la junta directiva priorizar el desarrollo de herramientas personalizadas para traders en ese mercado. También sugiere invertir eh también sugiere invertir más en campañas de marketing para capturar usuarios en mercados con bajo crecimiento.

**Carlos Alberto Barriga Gamez:** bajo. Pero,

**Alejandro Nuñez:** Pues yo la verdad lo sí bajo y viable y pues necesario

**Carlos Alberto Barriga Gamez:** ¿qué t

**Laura Culma:** Déjate compartir si algo.

### **01:42:18** {#01:42:18}

**Alejandro Nuñez:** también.

**daniel Mateo ballesteros molina:** Este, ¿cuál es? É no es va.

**Carlos Alberto Barriga Gamez:** si algo sí dejó de compartir? No sé si dejó de compartir a mitad de de esto, pero igual lo escuchamos.

**daniel Mateo ballesteros molina:** Uy, discúlpenme. Voy, voy, voy, voy, voy, vo, voy.

**Carlos Alberto Barriga Gamez:** Esa parte es también sugiere invertir más en campañas de marketing para captar usuarios en mercados con bajo crecimiento. Eso es lo que hace Luis, creo.

**daniel Mateo ballesteros molina:** Mhm.

**Carlos Alberto Barriga Gamez:** Bueno, sí, o sea, sí, es lo único que va a él le van a mostrar la plataforma le va a mostrar esos valores, todos esos datos de una forma gráfica. como él quiera lo que sea, pero sí son como mostrar variable. Sí, bajo creo.

**daniel Mateo ballesteros molina:** Lo otro, lo Sí, pero yo creo que es importante igual decirle al profesor que It's

**Carlos Alberto Barriga Gamez:** Se le apagó el micro.

**Laura Culma:** Se trabó y fui yo. Okay.

### **01:43:27** {#01:43:27}

**Carlos Alberto Barriga Gamez:** Sí, se apagó el micro. Si algo, no sé qué pasó.

**Laura Culma:** dio sueño.

**Carlos Alberto Barriga Gamez:** al micro y a la pantalla. Mm, escribiámosle. Muy que se regaló. Ya si no

**daniel Mateo ballesteros molina:** Hola, qué pena.

**Carlos Alberto Barriga Gamez:** sé qué pasó como que se apagó el micro Gerard

**daniel Mateo ballesteros molina:** Y hoy sí,

**Carlos Alberto Barriga Gamez:** iba.

**daniel Mateo ballesteros molina:** entonces yo decía que ese reporte lo podemos generar en la noche, pero una vez al día. O sea, ese reporte yo no lo veo viole que lo pida y a los 30 segundos al minuto me lo entregue de pronto para

**Carlos Alberto Barriga Gamez:** Pues es

**daniel Mateo ballesteros molina:** Mox,

**Laura Culma:** Eh,

**daniel Mateo ballesteros molina:** pero

**Laura Culma:** no sé, porque igual como le vamos a mostrar al si funciona.

**Carlos Alberto Barriga Gamez:** porque es

**Laura Culma:** Es como lo genera en la noche. En la noche te lo mostramos con confianza que lo generará.

**daniel Mateo ballesteros molina:** sí, te lo juro.

### **01:44:37**

**daniel Mateo ballesteros molina:** Viennes mañana.

**Carlos Alberto Barriga Gamez:** y ahí está, ahí va a estar tu reporte. Pues supongo que es en tiempo real, ¿no? Cuando lo pida.

**Laura Culma:** Sí,

**Carlos Alberto Barriga Gamez:** O sea, si yo lo pido, pues yacho, yo quiero ver el reporte,

**Laura Culma:** acuerdo.

**Carlos Alberto Barriga Gamez:** le doy el botón y ahí me van a salir con las de ese momento,

**Laura Culma:** De acuerdo.

**Carlos Alberto Barriga Gamez:** pero pues no va a ser un reporte que se esté generando así constantemente Ah. cada n minuta, pues será cuando él le hace botón de generar reporte con las cosas

**Laura Culma:** Ajá. De acuerdo.

**Carlos Alberto Barriga Gamez:** actuales, porque lo lo bueno es que como que pues nos con acciones en tiempo real, o sea, como con las fluctuaciones de las acciones, sino pues con los datos de de las personas que están vinculadas a la plataforma, los usuarios que están activos. las transacciones procesadas, totalidad acciones de y comisiones, el crecimiento de nuevos usuarios por interés, o sea, no es como lo que sí puede ser complejo de del tema de las acciones, que debe mostrarse como una gráfica en vivo de esa gráfica típica que uno ve pues del trading, ¿sí?

### **01:45:51** {#01:45:51}

**Carlos Alberto Barriga Gamez:** de un dibujito que sube, bajas así. Eso que es así en vivo.

**daniel Mateo ballesteros molina:** Sí, la banderita y la Ya, de acuerdo. Sí, esto es bajo, ¿no? Aquí, aquí no hay ninguna duda. Hm. Hm. Y escenario 10\. Diego es un usuario del sistema que después de realizar una orden de compra para adquirir acciones de Tesla, TSLA, reconsidera su decisión debido a un cambio inesperado en el mercado. Diego coloca un eh market order. para comprar 20 acciones de Tesla a un precio estimado de \$250 por acción. Sin embargo, minutos después recibe una notificación de mercado que indica que el precio ha subido rápidamente a 260 y decide cancelar la orden antes de que se ejecute. Acción. Diego acceda a su historial de órdenes a la interfaz de sistema donde puede ver todas las todas las órdenes pendientes. Identifica la orden de Tesla marcada como pendiente de ejecución y selecciona la opción cancelar orden.

### **01:47:00** {#01:47:00}

**daniel Mateo ballesteros molina:** La plataforma valía que la orden todavía no no eh no ha sido procesada por el mercado y permite que se cancele exitosamente. Diego recibe una notificación que confirma que su orden fue cancelada y el saldo reservado para esta transacción vuelve a estar disponible en su cuenta. Eh, resultado, la orden de compra no se ejecuta y el saldo de Diego permanece intacto posteriormente. Posteriormente decide esperar una nueva oportunidad para invertir en Tesla cuando el precio sea más favorable.

**Laura Culma:** Yo la verdad no sé qué tan difícil sea eso

**daniel Mateo ballesteros molina:** A mí lo que me preocupa es si alpaca permite hacer eso.

**Laura Culma:** también. M.

**Carlos Alberto Barriga Gamez:** Y y diría que el tema es esa cuestión dinámica de las acciones. Yes. O sea,

**daniel Mateo ballesteros molina:** Ah, o sea,

**Carlos Alberto Barriga Gamez:** que

**daniel Mateo ballesteros molina:** que le llegue que le llegue una notificación de que su precio subió a lo que lo estaba vendiendo, porque esto ya no lo podríamos hacer por escalones, Sí.

### **01:48:14**

**Carlos Alberto Barriga Gamez:** pues el tema es que el usuario básicamente va eh pues el tema es más que el usuario pueda ver en la pantalla en la gráfica o lo que sea, en cuánto está la acción en este momento.

**daniel Mateo ballesteros molina:** Pero recibe una notificación del mercado. Esa notificación la vamos a tener que sacar nosotros.

**Laura Culma:** Exact. M.

**Alejandro Nuñez:** Sí, es verdad. Yeah.

**daniel Mateo ballesteros molina:** y nos nos va a tocar estar pendiente de tu acción y del precio actual.

**Carlos Alberto Barriga Gamez:** ¿En cuánto tiempo cambia eso? ¿Y cuánto tiempo tiene para cancelar la orden?

**daniel Mateo ballesteros molina:** No lo sé. No lo sé, porque hay mercados que, por ejemplo, son diarios y hay mercados que son cada segundo. Por ejemplo, los minerales y el café y el petróleo creo que son diarios. El precio de la acción se define hoy y va hasta mañana. Y luego el precio de envidia es casi que por hora, depende del mercado.

### **01:49:44** {#01:49:44}

**daniel Mateo ballesteros molina:** A mí lo que me preocupa es si la API permite hacer eso.

**Carlos Alberto Barriga Gamez:** reversar la sesión.

**daniel Mateo ballesteros molina:** Sí, sí se puede. Sí, sí, sí, sí se puede. Sí, se puede. Sí se puede. La API lo permite. Si no le han comprado la acción aún, permite cancelar la venta.

**Alejandro Nuñez:** Pues si lo permiten, entonces de una

**Carlos Alberto Barriga Gamez:** Ahí la vi es cuánto tiempo se le va a dejar para que la cancele es algo que definiremos supongo que atras

**Alejandro Nuñez:** sí es verdad.

**daniel Mateo ballesteros molina:** Pero digamos en el es que a mí me cuesta entender eso, cómo va a funcionar porque, o sea, yo llego y vendo una acción, ya me toca hacerle monitoreo a ese mercado en función Yeah. acción hasta que hasta que qué hasta que se venda.

**Carlos Alberto Barriga Gamez:** Eso es raro,

**daniel Mateo ballesteros molina:** Hm.

**Carlos Alberto Barriga Gamez:** ¿no? No sé porque a quién se le ve es eso es algo que toca entender del negocio porque yo le doy vender y a quién se le vende o cómo.

### **01:51:20**

**Carlos Alberto Barriga Gamez:** O sea,

**daniel Mateo ballesteros molina:** Se le vende al paca.

**Carlos Alberto Barriga Gamez:** si yo ya vender y ya yo ya salgo de la de la acción o si me quedo esperando un tiempo a que alguien

**daniel Mateo ballesteros molina:** Sí, pero yo entiendo que Alpaca asume la responsabilidad, o sea, si uno le dio vender, pues ya lo vendió. Si al paca se lo aceptó, pues lo aceptó. A menos de que Alpacar rechace ventas. Que yo creo que justo esa es su funcionalidad. Cualquier caso, yo lo veo abajo. No, no, no, mentira. Esto es medio. Lo que pasa es que yo aquí veo un tema de monitoreo, un observer, un evento, una notificación. Veo como tantas cosas. Se ve como arquitectónicamente complejo.

**Carlos Alberto Barriga Gamez:** ¿Qué dicen? ¿Qué dicen?

**Alejandro Nuñez:** Sí,

**Laura Culma:** Yo no sé.

**Alejandro Nuñez:** yo también lo veo como medio, la verdad.

**Laura Culma:** Sí,

### **01:52:50** {#01:52:50}

**Alejandro Nuñez:** Yes.

**Laura Culma:** también igual.

**Carlos Alberto Barriga Gamez:** medio alto.

**daniel Mateo ballesteros molina:** Medio

**Carlos Alberto Barriga Gamez:** Puede ser que va a haber

**daniel Mateo ballesteros molina:** medio alta.

**Laura Culma:** Ya les envío el reencuentro.

**daniel Mateo ballesteros molina:** Listo. Esto entiendo que son cosas obligatorias, ¿no? La trazabilidad, el registro detallado de los eventos del sistema. Esto es un sistema de lo desacoplado con mongo, ¿no? Esto no. Y con persistencia diaria. Esto yo lo puedo hacer relativamente, ¿no? No, mentira. ¿Qué? Enviar notificaciones personalizadas son fundamentales para garantizar la transparencia, la confianza y por ende mantener la interacción constante de los usuarios. Además, es crucial cumplir con las regulaciones propias del sector financiero, las cuales pueden exigir auditorías de todas las operaciones realizadas, por lo que se espera que el sistema emplee herramientas para recolectar, analizar y estructurar los eventos que puede generar en el sistema, activando alarmas y facilitando el monitoreo de la solución, cumpliendo así dichos requisitos legales.

### **01:53:56**

**daniel Mateo ballesteros molina:** Yeah. garantizando un entorno seguro para el tipo de transacciones e información que la manejará. La trazabilidad no solo garantiza transparencia, sino que también es esencial para el para cumplir eh regulaciones financieras y ofrecer la confianza a los usuarios. Los siguientes escenarios ilustran su importancia: auditorías, resolución de conflictos, prevención de fraude, optimización y cumplimiento normativo. Teniendo en cuenta la sensibilidad de los datos que maneja el sistema, además de la normatividad vigente y la legislación que cobija este tipo de sistemas, se debe contemplar el desarrollo de un módulo de reportes que permita llevar unas métricas y generar reportes de acuerdo con el perfil interesado. Ganancias y pérdidas eh en un periodo definido. Resumen de activo, resumen de portafolio por cliente y por accionista, comisiones pagadas, transacciones realizadas en un tiempo definido, órdenes, etcétera. Como parte de las notificaciones que deberá enviar el sistema, se debe contemplar eventos clave como el estado de las transacciones, fluctuaciones significativas del mercado, ejemplo, cambios del precio de las acciones, actualizaciones de saldo, entre otras que el usuario podrá personalizar, gestionar en su perfil.

### **01:55:04**

**daniel Mateo ballesteros molina:** Estas notificaciones mejoran la experiencia del usuario y refuerzan la percepción de seguridad y control. Dado que la plataforma operará en mercados internacionales que tienen horarios de apertura y cierre dinámicos, el sistema deá gestionar estas condiciones para permitir a los usuarios operar según las ventas de operación activas en cada mercado. Recibirá notificaciones sobre las aperturas sobre las aperturas y cierre. El sistema opera en los siguientes mercados, por lo que deberá tener en cuenta sus respectivos horarios disponibles, tal, tal, tal, tal, tal y tal. Ah, bueno, pero tampoco son tantas acciones, son tal vez 20, tal vez 30\. Solo hay que tener presente 30 empresas.

**Carlos Alberto Barriga Gamez:** No sé que sean como las obligatorias o se añadan más o menos. Bueno, supongo que también será uno lo limitará. El tema sí es definir que cuáles eh bolsas digamos que la bolsa de Londres no está disponible en el pack. Eso pues no se va a incluir porque no está disponible. Marias cosas, varias cosas.

### **01:56:18** {#01:56:18}

**daniel Mateo ballesteros molina:** De acuerdo con el análisis practicado y las herramientas seleccionado, estas acciones pueden variar. El grupo debe notificar, documentar, justificar como parte del análisis las acciones que permita la solución. Si el usuario o comisionista genera una orden eh por fuera del horario establecido, esta orden podrá ser encolada para su procesamiento el siguiente día hábil con la apertura del mercado. Destino de la operación. Este encolamiento debe ser confirmado por el usuario o comisionista y el sistema debe permitir la trazabilidad del hecho. A continuación encontrará una descripción de los procesos relacionados con el day trading y serán ofrecidos por el sistema a construir. Orden, cotización, holding, portafolio. Bueno, pero aquí está como paso a paso, no lo voy a leer. Los tipos de órdenes, las órdenes permiten a los traders ejecutar operaciones en el mercado según diferentes estrategias. Estos son los tipos que espera la operación de un sistema. Ah, esa era una de las preguntas que teníamos anotadas, ¿no?

### **01:57:29** {#01:57:29}

**daniel Mateo ballesteros molina:** Como,

**Carlos Alberto Barriga Gamez:** Eh, ¿cuál?

**daniel Mateo ballesteros molina:** ¿qué tanto qué tanto puede hacer un comisionista?

**Carlos Alberto Barriga Gamez:** Más o menos, o sea, es que ahí se retire. Es como esas son parámetros que

**daniel Mateo ballesteros molina:** No.

**Carlos Alberto Barriga Gamez:** igual el el mismo usuario comprador, el mismo usuario va a definir, que si quiere definir una limit order, eh ahí lo que dice, define una limit order solamente si para comprar 50 acciones de Microsoft solamente si el precio baja a 330, o sea, eh también hay otra que sí que vende la acción solamente si el precio sube a n cantidad Yeah.

**daniel Mateo ballesteros molina:** Ya. En este sistema las órdenes pueden tener diferentes estados: pendiente, enviada, firmada por comisionista en ejecución, cancelada, rechazada, expirada en revisión fallida y detenida. Una orden puede cambiar de estado de acuerdo con las condiciones del mercado o decisiones del usuario o comisionista. El sistema debe permitir la trazabilidad de los estados de las órdenes, así como detalles de la ejecución, permitiendo mediante la generación de reportes y los hacer seguimiento a las diferentes operaciones.

### **01:58:51** {#01:58:51}

**daniel Mateo ballesteros molina:** Teniendo en cuenta que que acciones UD tendrá un sistema novedoso para interactuar con los mercados, deberá hacer uso de las APIs oficiales que permitan interactuar con dichos mercados de forma eh segura. facilitando la integración. Para ello, el grupo de socios que e el grupo de socios propone la revisión de las siguientes API: eh Bloomberg, Alpaca, Alpha Vantage, Polygon io, eh Tradier, algunos de ellos ofrecen entorno Sbox para pruebas, por lo que resulta atractivo para los interesantes del grupo de trabajo. Teniendo en cuenta la sensibilidad de la información y el tipo de transacciones que el sistema deberá gestionar, se deberá ofrecer mecanismos de autenticación multipactor MFA. y de gestión de identidades para reforzar la seguridad de las cuentas. Garantizar el control más estricto de acceso del En el sistema. Los usuarios podrán realizar operaciones de compra y venta de acciones verificando su saldo y consultar sus transacciones detalladamente, conociendo los valores y movimientos realizados por compra o venta de acciones, así como por comisiones. En términos de números de usuarios, se espera que el sistema pueda soportar ar hasta 5,000 usuarios, teniendo como objetivo la atención de 100 usuarios concurrentes sin degradar los tiempos de respuesta por encima de los 2 segundos.

### **02:00:05** {#02:00:05}

**daniel Mateo ballesteros molina:** El sistema deberá estar siempre disponible, en especial durante las horas de operación de los mercados. Para garantizar una experiencia segura y justa, las operaciones de compra y venta de acciones deben cumplir las siguientes reglas. El usuario podrá vender todas las acciones disponibles en su portafolio. Para vender debe disponer de al menos una acción. Para comprar acciones, el usuario debe tener fondos suficientes. Toda operación del sistema queda registrada y debe ser posible verificar su trazabilidad de las operaciones. Toda operación debe generar una notificación al usuario de acuerdo con los mecanismos que este haya seleccionado en su perfil, SMS, email, WhatsApp. Las siguientes situaciones eh muestran cómo se aplican las reglas de compra y venta en el sistema. Compra de acciones. Un usuario con 500 pesos puede adquirir dos acciones de AAPL a un precio de eh 175,60 cada una, confirmando la transacción en menos de 5 segundos. Venta de acciones. Un usuario vende tres de sus cinco acciones de TSLA a un precio de mercado de 280, recibiendo 840 en su cuenta.

### **02:01:14**

**Carlos Alberto Barriga Gamez:** Creo que sea parte de cuánto tiempo, cuánto tiempo tiene para confirmar la transacción, ¿no? Supongo que serán los 5 segundos. Ahí la pase será, supongo, algo como un mensaje que tiene 5 segundos para aceptar la transacción y si no pues no la hace

**daniel Mateo ballesteros molina:** Ya, pero el hablas del comisionista y el tercer es que 5 segundos me parece absurdamente poco.

**Carlos Alberto Barriga Gamez:** ya en el momento de la compra, porque igualmente será el usuario cuando no tenga comisionista comprándola, o sea, que no son 5 segundos para rechazar sino para confirmar. Sí. O sea, yo le doy comprar y abajo me dice confirmar y va a ser un timer que vaya hacia atrás 5 4 3 2 1 y si no si no le da a confirmar pues no se compra. Así tanto para él como para el comisionista,

**daniel Mateo ballesteros molina:** Pero yo siento que esos 5 segundos no son del usuario,

**Carlos Alberto Barriga Gamez:** creo.

**daniel Mateo ballesteros molina:** sino que son de nosotros.

**Carlos Alberto Barriga Gamez:** Pero es que dice como que confirmando la transacción en menos de 5 segundos.

### **02:02:27** {#02:02:27}

**daniel Mateo ballesteros molina:** Exacto. Porque el que confirma la transacción es el sistema. Me van a creer que me perdí. Ya no sé dónde estoy.

**Carlos Alberto Barriga Gamez:** Estábamos en la página 14 pas.

**daniel Mateo ballesteros molina:** Ya, perdón, aquí está. Sí. Es sí, es que yo siento que que la transacción la confirma es la aplicación móvil, no el usuario. O sea, el usuario le da a comprar y el sistema determina si tiene saldo, si las acciones siguen en pie, si Alpaca eh recibió la la solicitud y para eso tenemos 5 segundos en total.

**Carlos Alberto Barriga Gamez:** Puede ser. Es raro, amigo. Oh.

**daniel Mateo ballesteros molina:** M. Bueno, ahí está. Tengo que dejar esa pregunta anotada.

**Carlos Alberto Barriga Gamez:** Si algo lo escribí el chat,

**Laura Culma:** Ok.

**Carlos Alberto Barriga Gamez:** no sé si pueso para que la una con las otras cinco Imposible.

**daniel Mateo ballesteros molina:** Ya de aquí para arriba entiendo que son puntualidades.

### **02:04:23** {#02:04:23}

**daniel Mateo ballesteros molina:** Ejemplos.

**Carlos Alberto Barriga Gamez:** Ahí ya la anoté.

**daniel Mateo ballesteros molina:** Gracias. Ya. Sí, aquí por abajo creo yo que son puntualidades. No, no sé si quieren que sigamos leyendo o definimos un poco el tema de los entregables y del y del cronograma y del acta de Constitución.

**Laura Culma:** Sí, de ir definiendo porque la verdad estoy que me caigo del sueño.

**Carlos Alberto Barriga Gamez:** En definitiva, no sé, pues yo les yo le acabo de preguntar, bueno, le pregunté hace un momento a chat,

**daniel Mateo ballesteros molina:** O, ¿qué opinan?

**Carlos Alberto Barriga Gamez:** eh,

**daniel Mateo ballesteros molina:** ¿Qué opinan si cerramos acá y nos reunimos mañana de a qué horas tenemos clase?

**Carlos Alberto Barriga Gamez:** y y

**daniel Mateo ballesteros molina:** De dos a 4 que no hay clase y y nos reunimos.

**Alejandro Nuñez:** Sí, me parece.

**Laura Culma:** Alejandra también todo dormido. Sí, sí,

**daniel Mateo ballesteros molina:** Sí.

**Laura Culma:** por

**Carlos Alberto Barriga Gamez:** par dos a cuatro o se sería como de pronto que por

**Alejandro Nuñez:** O puede ser o o de pronto otra otra

### **02:05:36** {#02:05:36}

**Carlos Alberto Barriga Gamez:** confirmar un poco más tarde pronto.

**Alejandro Nuñez:** hora que nos quede a todos bien. Tipo cuatro seis, pues tampoco tan tarde.

**Laura Culma:** todo el día, literal.

**Carlos Alberto Barriga Gamez:** De pronto si como tipo cinco, seis Yes.

**Alejandro Nuñez:** Pues a mí sí.

**Laura Culma:** Sí,

**Alejandro Nuñez:** tipo cinco. Me parece perfecto.

**Laura Culma:** vale. también a México.

**daniel Mateo ballesteros molina:** Listo. de cinco a siete y entonces tras nochemos las ideas. Voy a descargar al Paca y a ver qué alcanzo a hacer. Pues en realidad yo no Claudia, a ver cómo qué entrega.

**Laura Culma:** Listo. Pues

**Alejandro Nuñez:** Listo,

**daniel Mateo ballesteros molina:** Y y mañana sí,

**Alejandro Nuñez:** listo.

**daniel Mateo ballesteros molina:** porque siento que todo hay demasiadas cosas que discutir y no lo

**Laura Culma:** sí hay mucha información aún.

**daniel Mateo ballesteros molina:** vale.

**Alejandro Nuñez:** Sí, es que son muchas páginas.

**Carlos Alberto Barriga Gamez:** Lo que les quería decir es que bueno,

**daniel Mateo ballesteros molina:** por

**Carlos Alberto Barriga Gamez:** yo con chat generé como bueno, le dije como que generara un cronograma sí, como la planeación de lo que deberíamos hacer y el tema es que con una metodología ágil en teoría deberíamos hacer eh los dailies, ¿no?

### **02:06:44** {#02:06:44}

**Carlos Alberto Barriga Gamez:** O sea, hacer la reunión diaria y decidir qué se va a hacer cada día, eh, y todo eso, dejarlo reportado. Pero entonces la cosa, lo que veo es que sí es un ritmo pues muy alto al que toca ir y que es difícil, ¿no?

**daniel Mateo ballesteros molina:** Pero recuerda que en el en el daily

**Carlos Alberto Barriga Gamez:** Porque porque pues no tenemos tiempo solamente para esta materia, sino pues tocar hacer otras cosas. Y pues sí,

**daniel Mateo ballesteros molina:** digamos una respuesta válida en el daily es no he avanzado. Esa es una respuesta válida.

**Carlos Alberto Barriga Gamez:** sí, claro. Y pues el tema es más que nada es que es como un día eh planifiqué al siguiente día historias de usuario y diagrama y sí o o el siguiente día historias de usuarios y al siguiente día diagramas. O sea, es un ritmo muy rápido, como el esperado. Yo sé que de pronto no se puede llegar como a decir ritmo siempre, pero sí, pues más o menos ahí dice cómo debería desarrollarse en teoría el en ese chat que acabo de mandar.

### **02:08:03** {#02:08:03}

**Carlos Alberto Barriga Gamez:** Ahí lo plantea para 6 semanas.

**Laura Culma:** Yo digo que lo perfecto para nosotros sería día de por medio. ¡Uf\!

**Carlos Alberto Barriga Gamez:** Y ese es el tema también con un poco con esas metodologías crom que no sé por ese tema de los dail que pues igual debe haber un avance diario. Hm. Mm.

**daniel Mateo ballesteros molina:** Sí, vámonos. Día por medio, lunes, miércoles y viernes, una semana, martes y jueves la otra semana y ya.

**Laura Culma:** Perfecto, me parece perfecto, aunque los del martes y jueves yo lo plantaría domingo, martes y jueves, tal vez,

**daniel Mateo ballesteros molina:** Pero es que yo los domingos tengo guayo. Oh.

**Laura Culma:** ¿no? a veces, o sea, es que siento que igual hay mucho tiempo entre el fin de semana, o sea, entre el jueves, fin de semana y hasta el martes. Yo creo que sería fijo más bien lunes, miércoles y viernes siempre.

**Carlos Alberto Barriga Gamez:** El tema es que siento que sería como un tipo de de scrom modificado y eso tocaría decirlo, creo yo, porque pues no sé, o sea, Screw como tal dice que se deben hacer dailies y va a haber un avance diario que se reporte pues al otro día.

### **02:09:26** {#02:09:26}

**Carlos Alberto Barriga Gamez:** y al final la experiencia consigue algo. O sea, es como ese tema de los dailies que se reportan, se van, hay un formato para documentar el daily y sí, supongo que sería como decidir qué es un screw modificado.

**Laura Culma:** Uy, sí, porque la la verdad no creo que nos dé para hacer llamada todos los días.

**Carlos Alberto Barriga Gamez:** Y el tema es que, o sea, bueno, si puede ser más más que de pronto la llamada, el tema de avanzar diariamente en algo, porque pues la llamada en Scrum es una cuestión, creo que es 15 minutos es lo que lo que dicen, no lo que me han comentado era como que son 15 minutos en donde y es que es un equipo pequeño, entonces solamente se dice en qué avanzó ayer, en qué va a avanzar hoy, eh los bloqueos que tiene. Y creo que ya eso es como que lo que dicen en cada, o sea, así por cada por cada persona del del equipo. O sea, en teoría es como no es el tema de lo largo de la llamada, sino el avance diario que se tendría que reportar, como decir, bueno, ayer desarrollé esto y bueno, eso irlo poniendo en el talero y y así.

### **02:10:51** {#02:10:51}

**Carlos Alberto Barriga Gamez:** No sé si haya otra dejar esa Scrom o o usar otra metodología ágil que no obliga a los dailies, porque fíjense que eso pues me sucedió en en FIS en ingeniería de software, fundamentos de ingeniería de software, pues que igual decía que si nos comprometíamos un como scum debíamos hacer esos de los dailies o decir que pues era modificado en esa parte que no que no se iban a hacer daily.

**Laura Culma:** M.

**Carlos Alberto Barriga Gamez:** sino de pronto cada cierta cantidad de días e igual pues al final de la semana se iba a hacer el el la retrospectiva y pues el resultado. Eh, eso.

**daniel Mateo ballesteros molina:** Ya, sí, estamos de acuerdo.

**Laura Culma:** Exus.

**daniel Mateo ballesteros molina:** Pongámoslo sobre la mesa. lleguemos mañana con una propuesta si nos vamos con SCR modificado o si creen que que nos vamos con otro con otra metodología, pero esto si definámoslo mañana. Yeah. Eh, creo que es un debate largo porque eso va a responder al a la documentación que entreguemos.

### **02:12:03** {#02:12:03}

**daniel Mateo ballesteros molina:** H ahorita Gemini va a votarme una transcripción y va a votarme una Se me olvidó y va a votarme un acta, pero eh me gustaría que tuviéramos el mismo formato en todas las actas. No sé si entre los anexos tenemos el formato de acta de reunión interna y de reunión externa. o si lo construimos.

**Carlos Alberto Barriga Gamez:** Eh, si hay un formato de actas, eh, aunque espere, eso es un formato de acta estudiante, líder proyecto, pero el formato de acta que veo es como con el cliente. M, no sé si haya una diferente para las reuniones internas, al menos en los anexos. Veo es el acta de la reunión con el cliente y en la de Constitución, pero interna, no, no sé si al final del documento puede ser que nos toque cómo hacerla a nosotros ese formato de la de la interna porque pues la la que es con el cliente sí Tá. Sí, no, supongo que nos tocaba hacer ese formato de acta y ya mañana también hablar sobre eso del del girira, iniciar el gira con pues de pronto con las tareas que se pongan y así porque ahí se va anotando el flujo que se se lleva en el proyecto.

### **02:14:16** {#02:14:16}

**Laura Culma:** Sí.

**daniel Mateo ballesteros molina:** Ahí fue. Entonces, movonos así y mañana lo vemos más descansados.

**Laura Culma:** He.

**daniel Mateo ballesteros molina:** Lo hablamos con la almohada, le preguntamos a Chat GPT, nos leemos unos tres libros y y miramos a ver qué m Yo

**Alejandro Nuñez:** Listo, listo.

**daniel Mateo ballesteros molina:** igual creo que valdría la pena tener por ahí unos tres cronogramas. Creo que solo nos salieron dos cosas que nos dan medio culillo. por ahí este tema de del inversionista y y creo que el no me acuerdo si el sexto, el décimo, pero son Yeah.

**Laura Culma:** Oh.

**daniel Mateo ballesteros molina:** dos, yo creo que podríamos incluso plantear tres cronogramas eh definiendo si los incluimos o no. O sea, yo creo es la misma cosa. Chat GPT no le duele si lo movemos un poquito

**Carlos Alberto Barriga Gamez:** Y ahí en general también es eh sí toca definir. Les recomiendo es que pronto pues se lean como ese chat, no sé qué tamban bien haya quedado, pero pues ese chat que les mandé de chat ptic eh donde arma como el cronograma semanal, lo que se debería hacer creo que diariamente y pues compararlo con esas esos rangos que le dimos a cada a cada problema, a cada caso, ¿cómo se llamaban?

### **02:15:46** {#02:15:46}

**Carlos Alberto Barriga Gamez:** lo que revisamos ahorita, eh,

**Laura Culma:** escenarios.

**Carlos Alberto Barriga Gamez:** sí, a cada escenario, eh, compararlo con eso y porque pues toca definir en general el cronograma, lo que les decía, pues hacer primero las funcionalidades centrales, lo más importante, producto mínimo viable y ya irle añadiendo pues más cosas después, pero tener lo más funcional y lo más necesario al inicio.

**daniel Mateo ballesteros molina:** De acuerdo.

**Carlos Alberto Barriga Gamez:** Y pues en ese chat más o menos dice eh eso un poco lo que les decía, que un día se debe hacer como en el deber ser, un día se debería hacer la planeación, en el siguiente día se debería hacer el diseño, en el siguiente y como la programación. Bueno, más es algo que toca adaptar. Entonces sí, como revisar eso, definir eh creo que sería como las conclusiones, ¿no? Eh definir qué metodología utilizar, pensarla y para llegar conidad mañana y y con qué iniciar, cómo dividir las las tareas, porque pues no nos podemos quedar solamente en planeación ya para el poco tiempo que hay.

### **02:17:10** {#02:17:10}

**daniel Mateo ballesteros molina:** Sí, de acuerdo.

**Carlos Alberto Barriga Gamez:** No empezar a hacer cositas.

**daniel Mateo ballesteros molina:** Y lo otro que me estaba preocupando era que al final del documento salen cosas que tiene que tener el aplicativo y ese tiene que tener el aplicativo si cubría varios escenarios. Entonces no sé si esos escenarios de verdad son negociables. Mañana los chismoseamos bien.

**Laura Culma:** Vale.

**daniel Mateo ballesteros molina:** Ah, y otra cosa que es importante, si les da tiempito, si no pues eh lo vemos mañana en la reunión. nos proponen como cinco API para esto, ¿no? entre ellas no recomiendan alpaca, pero pues si se echan una leidita o hacen un getazo para mirar cuál nos conviene más, pues también estaría chévere.

**Carlos Alberto Barriga Gamez:** para andar notando un poco eso en la metodología usar. Ah, bueno, exacto. Alcances y límites. Y yo diría que también preguntarle un poco a la ella eh revisando ese chat que les mandé y bueno, haciendo otras cosas más o menos y tener alguna idea de de el cronograma, de cómo vamos a empezar a hacerle y y ya.

### **02:18:29**

**Carlos Alberto Barriga Gamez:** hacerle con eso para no quedarnos solamente en planeado,

**daniel Mateo ballesteros molina:** Yo

**Carlos Alberto Barriga Gamez:** sino empezar ya

**Laura Culma:** Yo digo que en el cronograma igual establecer tal vez como unos 4 días antes de la entrega terminar, ¿sabes? como eh

**Carlos Alberto Barriga Gamez:** eso es otro claro,

**daniel Mateo ballesteros molina:** pero es es que no no lo podemos dejar en 4 días, no tiene que ser una semana, o sea, una reunión antes del cliente.

**Laura Culma:** eso es eso

**Carlos Alberto Barriga Gamez:** o sea, serían como qué sé yo,

**daniel Mateo ballesteros molina:** Si no podemos proyectar 5co

**Carlos Alberto Barriga Gamez:** 5 semanas.

**daniel Mateo ballesteros molina:** semanas,

**Carlos Alberto Barriga Gamez:** o no sé,

**Laura Culma:** porque siempre hay percance,

**Carlos Alberto Barriga Gamez:** no lo tengo claro.

**Laura Culma:** siempre hay algo que falla. Eso fijo nos va a pasar. Siempre pasa.

**daniel Mateo ballesteros molina:** pero igual yo creo que es definir los frentes de trabajo e ir avanzando. También definir eh quién va a tomar qué a nivel de fronten y backen, eh a nivel de aspecto visual y aspecto lógico y a nivel arquitectónico.

### **02:19:23** {#02:19:23}

**daniel Mateo ballesteros molina:** Yo creo que este de tener un servidor de pruebas no ya no es tan negociable. También estaba leyendo que esto tiene que ser desplegable, ¿no? En local host. Entonces, pues vamos a necesitar una máquina virtual, la voy a contratar y les paso las credenciales SSH y empezamos a jugar allá. También necesitamos el Gira y el GitHub. Eso lo definimos mañana. Eh, sí, eso lo definimos mañana y ya no. ¿Qué más nos falta?

**Carlos Alberto Barriga Gamez:** Pero es que dice, "Ah, bueno, así se puede acceder eh con esa máquina virtual, se puede acceder al a la página web web,

**daniel Mateo ballesteros molina:** por por internet.

**Carlos Alberto Barriga Gamez:** o sea,

**daniel Mateo ballesteros molina:** Sí,

**Carlos Alberto Barriga Gamez:** como que cuando la entrega pues pongamos el link y ya poner esto montada así es como un

**daniel Mateo ballesteros molina:** sí.

**Carlos Alberto Barriga Gamez:** dominio.

**daniel Mateo ballesteros molina:** Sí, pero no te entregan dominio, te entregan la IP.

### **02:20:13**

**daniel Mateo ballesteros molina:** Pero si tú colocas la IP en el navegador,

**Carlos Alberto Barriga Gamez:** Okay,

**daniel Mateo ballesteros molina:** pues accedes.

**Carlos Alberto Barriga Gamez:** perfecto. Sí, si es importante esa parte porque si no no puede ser lo carg lo documento.

**daniel Mateo ballesteros molina:** Bueno, movámonos así entonces.

**Laura Culma:** Vale.

**Carlos Alberto Barriga Gamez:** Creo que ya es como lo que sí, esos pendientes los que quedaron en el en el chat comparando pues con un poco con lo que definimos de cada escenario, pensar bien eso y llegar con ideas para avanzar. Yeah. ¿Qué más sería?

**Laura Culma:** Listo.

**Carlos Alberto Barriga Gamez:** Ella no.

**Laura Culma:** Sí, creo que ya por Ahora

**daniel Mateo ballesteros molina:** El acta se demora como media hora en generarse, la transcripción como media hora y el acta otra media hora. Entonces, mañana en la mañana envío el acta cruda y presento una propuesta de acta interna y ya. Es igual toca firmarlas, no se tiene que quedar

**Carlos Alberto Barriga Gamez:** Sí,

**daniel Mateo ballesteros molina:** entonces

**Carlos Alberto Barriga Gamez:** sí, sí. También documenta en el supongo. Sí, no sé.

**daniel Mateo ballesteros molina:** sí tiene que estar.

**Carlos Alberto Barriga Gamez:** Bueno,

**daniel Mateo ballesteros molina:** Bueno, ya nos vemos así mañana.

**Laura Culma:** Vale,

**Alejandro Nuñez:** Listo, listo.

**Carlos Alberto Barriga Gamez:** así quedamos pensando en ideas y mañana para con ideas.

**Alejandro Nuñez:** Hasta luego.

**Laura Culma:** chao. không

**Carlos Alberto Barriga Gamez:** Chao.

**daniel Mateo ballesteros molina:** Bueno, buenas noches.

**Carlos Alberto Barriga Gamez:** Disc.

**daniel Mateo ballesteros molina:** Ok.

**Laura Culma:** được

### **La transcripción finalizó después de 02:26:26**

*Esta transcripción editable se generó por computadora y puede contener errores. Los usuarios también pueden cambiar el texto después de que se cree.*