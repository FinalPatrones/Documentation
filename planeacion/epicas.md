# Épicas de Acciones UD

El trabajo de Acciones UD se organiza en doce épicas. Cada una agrupa un conjunto de funcionalidades relacionadas, y todas están registradas en el tablero de Jira del equipo. En conjunto suman setenta historias de usuario.

## Plataforma y despliegue

Es la base técnica sobre la que se construye todo lo demás, aunque el usuario final no la ve. Incluye el servidor público con su dominio y certificado de seguridad, el repositorio con integración continua y despliegue automático, la puerta de entrada que dirige las peticiones y verifica la sesión del usuario, el sistema de mensajería entre servicios y la centralización de los registros técnicos con alarmas.

## Identidad y acceso

Cubre todo lo que permite a una persona entrar a la plataforma de forma segura. El usuario se registra e inicia sesión con un segundo factor enviado por correo o SMS, y al registrarse se le crea automáticamente su cuenta en el broker. También incluye la gestión de usuarios internos con sus roles, la recuperación de contraseña y el cierre de sesión.

## Perfil y preferencias

Permite que cada usuario ajuste la plataforma a su gusto: cómo y cuándo quiere recibir notificaciones, cómo prefiere operar, cómo ver su portafolio, y sus datos personales e intereses.

## Mercados y horarios

Muestra qué mercados y acciones están disponibles y si cada mercado está abierto o cerrado. El administrador puede gestionar horarios, feriados y contingencias, y resolver las órdenes que quedan en revisión. Los usuarios reciben un aviso cuando un mercado abre o cierra. La posibilidad de operar en bolsas fuera de Estados Unidos y con otras divisas sigue en negociación con el cliente.

## Datos de mercado y dashboard

Pone la información del mercado en manos del usuario: la cotización de cada acción, su histórico y estadísticas, un dashboard inicial armado según sus intereses y la actualización de precios en tiempo real.

## Órdenes de compra y venta

Es el corazón de la plataforma y la épica más grande. Permite comprar y vender acciones a precio de mercado o a un precio límite, ver antes de confirmar el total y la comisión, recibir la respuesta del broker (incluidas las ejecuciones parciales), cancelar una orden o lo que quede de ella, consultar el historial con sus estados y usar órdenes de protección como stop loss y take profit. Las órdenes hechas con el mercado cerrado se guardan y se procesan en la apertura. También contempla un límite diario con autorización doble. Que la plataforma dispare por su cuenta las órdenes condicionales sigue en negociación.

## Portafolio, fondos y comisiones

Se ocupa del dinero y las posiciones del usuario. Permite depositar y retirar fondos, ver el portafolio, revisar el saldo y los movimientos con su desglose y conocer las ganancias y pérdidas por periodo. Además calcula la comisión de cada operación, deja que el administrador la configure y concilia las cuentas con el broker.

## Notificaciones

Mantiene informado al usuario: le avisa de cada operación, le alerta de fluctuaciones importantes, le envía un resumen diario y le ofrece un panel donde consultar sus notificaciones.

## Servicio premium

Agrupa lo que se ofrece a los usuarios que pagan la suscripción: suscribirse y gestionar el plan, tener una lista de acciones en seguimiento y recibir alertas cuando una acción alcanza un precio.

## Auditoría y cumplimiento

Garantiza que todo lo que pasa en la plataforma quede registrado y no pueda alterarse. Permite rastrear una orden de principio a fin, filtrar los registros, detectar volúmenes anómalos para restringir o bloquear cuentas y luego levantar esas restricciones, generar reportes de auditoría y detectar prácticas de manipulación del mercado.

## Reportes y analítica

Produce información para decidir: el reporte de cada usuario, el dashboard ejecutivo de la junta directiva, un reporte mensual automático y, si se aprueba la asesoría, el reporte del comisionista.

## Asesoría con comisionistas

Permite que un usuario elija un comisionista que lo asesore. El comisionista ve solo a sus clientes, les hace propuestas que se aprueban con un clic, revisa y firma sus órdenes y puede operar por mandato. La comisión se divide entre la plataforma y el comisionista y se le liquida periódicamente. También incluye el perfil de inversión del cliente y la posibilidad de cambiar de comisionista o desvincularse. Toda esta épica depende de lo que se acuerde con el cliente y puede salir del alcance.
