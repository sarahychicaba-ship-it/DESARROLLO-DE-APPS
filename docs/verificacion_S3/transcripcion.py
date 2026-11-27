# Transcripción de la entrevista simulada (cliente simulada con IA). Fuente única de las citas.
GUION = [
    'Cuénteme cómo llega hoy un cambio de código desde que alguien lo termina hasta que está en la tienda.',
    'Hábleme del último problema de seguridad que tuvieron. ¿Qué pasó y cómo se dieron cuenta?',
    'Cuando alguien sube un cambio, ¿quién lo mira antes de que llegue a la tienda?',
    'Si un sistema revisara cada cambio, ¿qué le gustaría que buscara primero?',
    'Imagine que el sistema encuentra una falla. ¿Cómo le gustaría que se lo dijera?',
    'Cuénteme sobre los datos de la tienda. ¿Qué información no puede salir de aquí?',
    '¿Qué pasaría si el sistema se equivoca y marca como peligroso algo que está bien?',
    '¿Cuánto tiempo están dispuestos a esperar la revisión de un cambio?',
    '¿Qué debería pasar cuando el sistema encuentra algo grave?',
    'Hablemos de costos. ¿Qué tanto podría pagar la tienda por algo así?',
    '¿Le gustaría ver de alguna forma lo que el sistema va encontrando con el tiempo?',
    'Si pudiera pedirle una sola cosa a este sistema, ¿cuál sería?',
]

RESPUESTAS = [
    'Pues mire, somos tres en desarrollo y un practicante. Cada uno trabaja en su rama, termina y sube los cambios a GitHub. Abrimos el pull request, pero la verdad nadie revisa, cada uno sube lo suyo y le da unir. A veces yo miro por encima si tengo tiempo, pero casi nunca tengo tiempo. Y los viernes es peor, porque todo el mundo quiere dejar lo suyo listo antes del fin de semana.',
    'Ay, el del login. El practicante hizo el inicio de sesión y armaba la consulta pegando el texto que escribía el usuario. Un amigo que sabe de esto me mostró que escribiendo una comilla y dos guiones entraba sin contraseña. Eso fue lo que más nos asustó, porque ahí están los pedidos y las direcciones de los clientes. Y antes de eso, la clave de la pasarela de pagos estuvo un mes en el repositorio público. Nadie se dio cuenta hasta que nos llegó un correo de GitHub avisando.',
    'Nadie, honestamente. Yo soy la que más sabe, pero tampoco soy experta en seguridad. Revisar todo a mano no es posible con el tiempo que tenemos. Y cuando reviso, miro que funcione, no que sea seguro.',
    'Lo del login con la comilla, eso primero. Y las claves escritas en el código, porque eso ya nos pasó y nos tocó cambiar todas las claves de la pasarela un domingo. Ah, y las contraseñas: el practicante guardaba las contraseñas tal cual en la base de datos, sin cifrarlas. Lo vimos de casualidad.',
    'Que me diga qué está mal, en qué archivo y en qué línea, y cómo lo arreglo. Pero en palabras que uno entienda. Si me dice CWE-89 y nada más, no me sirve, me toca ponerme a buscar qué es eso. Ojalá con un ejemplo de cómo quedaría bien escrito.',
    'Las claves de la pasarela y los datos de los clientes: nombres, direcciones, teléfonos, correos. Eso no puede salir de aquí, ni a la IA ni a nadie. Si el sistema manda el código a otro lado, que no vaya ninguna clave ni ningún correo de un cliente adentro. Y el archivo de la base de datos de prueba tampoco, que ese tiene datos de verdad de hace un año.',
    'Si marca todo como peligroso, en una semana nadie lo mira. Eso pasó con unos avisos que pusimos del servidor, llegaban tantos que los mandamos a una carpeta y ya. Que se equivoque de vez en cuando está bien, pero poquito. Y que uno pueda decir esto no es un problema, y que quede anotado por qué.',
    'Si se demora más de cinco minutos, la gente lo ignora y sube igual. Nosotros abrimos el pull request y queremos unirlo de una. Cinco minutos todavía se aguanta, uno va por un tinto y vuelve.',
    'Eso no lo tengo claro. Por un lado, si es grave, que no deje unir el cambio hasta que alguien lo mire. Pero tampoco quiero que nada bloquee el trabajo, porque a veces hay que subir un arreglo urgente un sábado y no hay quién revise. No sé, eso lo tendría que pensar. Lo que sí es que la última palabra la tiene una persona, no la máquina.',
    'Poquito. Somos una tienda pequeña. No podemos pagar más de unos cien mil pesos al mes por esto. Si cuesta más, prefiero seguir como estamos, aunque sea un riesgo.',
    'Sí, quiero ver qué se encontró en el mes. Cuántas fallas, de qué tipo y quién las corrigió. No para regañar a nadie, sino para saber en qué tenemos que estudiar más. Pero eso no es lo primero, primero que revise.',
    'Que no tengamos que acordarnos de revisar. Que pase solo cada vez que alguien abre un pull request, ahí mismo en GitHub, porque no quiero que aprendan otra herramienta. Si toca entrar a otra página, nadie lo va a usar.',
]

TRANSCRIPCION = '\n'.join(f'Entrevistadora: {p}\nCliente: {r}' for p, r in zip(GUION, RESPUESTAS))
PALABRAS = len(TRANSCRIPCION.split())
