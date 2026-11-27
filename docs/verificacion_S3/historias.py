# Historias de usuario con dos escenarios Gherkin (el segundo es de error) y requisitos no funcionales.
HISTORIAS = [
 ('HU-01', 'Como desarrolladora del equipo, quiero que cada pull request se revise solo cuando lo abro para saber si tiene fallas de seguridad antes de unirlo.', 'N-01 y N-12',
  ('Revisión automática', 'Dado que abro el pull request #14 con cambios en el archivo login.py, cuando GitHub lo registra, entonces en menos de 5 minutos aparece en el pull request un comentario con la tabla de hallazgos: archivo, línea, falla, gravedad y corrección.'),
  ('La IA no responde', 'Dado que la IA no responde, cuando abro el pull request #15, entonces aparece el comentario «No se pudo hacer la revisión automática. Revise este cambio a mano» y el pull request queda con la etiqueta «revisión pendiente».')),
 ('HU-02', 'Como líder técnica, quiero que el sistema encuentre las consultas a la base de datos que se arman con lo que escribe el usuario para que nadie pueda entrar a la tienda sin contraseña.', 'N-02',
  ('Consulta armada con el texto del usuario', 'Dado que en login.py, línea 18, la consulta es f"SELECT * FROM usuarios WHERE correo = \'{correo}\'", cuando se revisa el pull request #14, entonces aparece el hallazgo «Inyección SQL» con gravedad «Alta» en login.py, línea 18.'),
  ('Cambio sin archivos de Python', 'Dado que el pull request #16 solo cambia el archivo estilos.css, cuando se revisa, entonces el comentario dice «No hay archivos de Python para revisar» y no se envía nada a la IA.')),
 ('HU-03', 'Como líder técnica, quiero que el sistema encuentre las claves escritas dentro del código para cambiarlas antes de que lleguen al repositorio público.', 'N-03',
  ('Clave en el código', 'Dado que en config.py, línea 5, aparece CLAVE_PASARELA = "pk_prueba_51Hx" (ficticia), cuando se revisa el pull request #17, entonces aparece el hallazgo «Clave escrita en el código» con gravedad «Alta», y en el comentario la clave se muestra como <API_KEY>.'),
  ('Archivo de secretos subido', 'Dado que el pull request #18 incluye el archivo .env, cuando se revisa, entonces aparece el hallazgo «Archivo de secretos en el repositorio» con gravedad «Alta» y lo que hay en .env no se envía a la IA.')),
 ('HU-04', 'Como líder técnica, quiero que las claves y los datos de los clientes se tapen antes de enviar el código a la IA para que no salgan de la tienda.', 'N-08',
  ('Datos reemplazados', 'Dado que pedidos.py tiene el correo «cliente.prueba@correo.com» y la clave «pk_prueba_51Hx», cuando se prepara el envío a la IA, entonces en el texto que se envía aparecen <CORREO> y <API_KEY> en vez de los datos reales.'),
  ('Base de datos en el cambio', 'Dado que el pull request #19 incluye el archivo tienda_prueba.db, cuando se prepara el envío, entonces ese archivo no se envía y el comentario dice «tienda_prueba.db se excluyó de la revisión».')),
 ('HU-05', 'Como líder técnica, quiero que el sistema encuentre las contraseñas guardadas sin cifrar para que, si alguien se roba la base de datos, no pueda ver las contraseñas de los clientes.', 'N-04',
  ('Contraseña sin cifrar', 'Dado que en registro.py, línea 30, la contraseña se guarda tal cual en la tabla usuarios, cuando se revisa el pull request #20, entonces aparece el hallazgo «Contraseña guardada sin cifrar» con gravedad «Alta» y la corrección sugiere guardarla cifrada, por ejemplo con bcrypt.'),
  ('Hallazgo sin línea', 'Dado que la IA devuelve un hallazgo sin el número de línea, cuando el sistema arma el comentario, entonces lo muestra con «Línea: sin identificar» y la etiqueta «verificar a mano».')),
 ('HU-06', 'Como desarrolladora, quiero que cada hallazgo explique en palabras sencillas qué está mal y traiga un ejemplo de cómo corregirlo para arreglarlo sin tener que buscar en internet qué significa.', 'N-05',
  ('Explicación con ejemplo', 'Dado el hallazgo «Inyección SQL» en login.py, línea 18, cuando lo leo en el comentario, entonces veo una explicación de máximo 3 frases y un ejemplo de la misma consulta escrita con parámetros.'),
  ('Solo un código', 'Dado que la IA devuelve solo «CWE-89» como explicación, cuando se arma el comentario, entonces el sistema pide la explicación una vez más y, si tampoco llega, muestra el hallazgo con la etiqueta «sin explicación».')),
 ('HU-07', 'Como desarrolladora, quiero marcar un hallazgo como «no es un problema» dejando el motivo para que la última palabra la tenga una persona y quede el registro.', 'N-06 y N-10',
  ('Hallazgo descartado', 'Dado que el hallazgo 3 del pull request #14 está abierto, cuando lo marco como «no es un problema» con el motivo «la consulta ya usa parámetros», entonces queda cerrado con mi nombre, la fecha y el motivo.'),
  ('Descarte sin motivo', 'Dado que el hallazgo 3 está abierto, cuando lo marco como «no es un problema» sin escribir el motivo, entonces aparece «Escriba el motivo para descartar el hallazgo» y el hallazgo sigue abierto.')),
 ('HU-08', 'Como líder técnica, quiero ver cada mes cuántas fallas se encontraron, de qué tipo y cuántas se corrigieron para saber en qué tiene que estudiar el equipo.', 'N-07',
  ('Resumen del mes', 'Dado que en noviembre hubo 9 hallazgos (4 de inyección SQL, 3 de claves y 2 de contraseñas) y 7 se corrigieron, cuando abro el resumen de noviembre, entonces veo esas cifras por tipo.'),
  ('Mes sin revisiones', 'Dado que en diciembre no se abrió ningún pull request, cuando abro el resumen de diciembre, entonces veo «No hubo revisiones en diciembre».')),
]

PRIORIDAD = [
 ('HU-01', 'Must', 'Sin la revisión automática en cada pull request no existe el sistema; es lo que la cliente pidió por encima de todo.'),
 ('HU-02', 'Must', 'Es la falla que ya les pasó en el login y la que más asustó a la cliente.'),
 ('HU-03', 'Must', 'También ya les pasó: la clave de la pasarela estuvo un mes en el repositorio público.'),
 ('HU-04', 'Must', 'Sin esto no se puede usar la IA: la cliente puso como condición que no salgan claves ni datos de clientes.'),
 ('HU-05', 'Should', 'Ya ocurrió con el practicante, pero la cliente puso primero las otras dos fallas.'),
 ('HU-06', 'Should', 'Hace que el equipo entienda y corrija, pero la primera versión puede mostrar solo la falla y la línea.'),
 ('HU-07', 'Should', 'Ayuda a que el equipo no deje de leer los avisos; en la primera versión se puede descartar con un comentario normal.'),
 ('HU-08', 'Could', 'La cliente dijo que lo quiere, pero que no es lo primero.'),
]

RNF = [
 ('RNF-01', 'N-09', 'El comentario con la revisión aparece en menos de 5 minutos en al menos el 95 % de los pull requests.', 'Eficiencia de desempeño (comportamiento temporal)', 'Abrir 20 pull requests de prueba y cronometrar cuánto tarda cada comentario.'),
 ('RNF-02', 'N-08', 'Lo que se envía a la IA no lleva ninguna clave ni ningún correo de cliente.', 'Seguridad (confidencialidad)', 'Guardar en un archivo lo que se enviaría para 20 funciones con claves y correos inventados, y buscar si quedó alguno.'),
 ('RNF-03', 'N-10', 'Con 20 funciones de prueba (10 con fallas puestas a propósito y 10 sin fallas), el sistema detecta al menos 8 de las 10 con fallas y marca como peligrosas máximo 2 de las 10 sin fallas.', 'Adecuación funcional (corrección funcional)', 'Pasar las 20 funciones por el sistema y contar cuántas acertó y cuántos avisos falsos dio.'),
 ('RNF-04', 'N-11', 'Lo que se paga por la IA no pasa de 100.000 pesos al mes con el número de pull requests que abre hoy el equipo.', 'Eficiencia de desempeño (utilización de recursos)', 'Sumar lo que costaron las 20 revisiones de prueba y calcular cuánto daría en un mes (ver P-03).'),
 ('RNF-05', 'N-12', 'Todo (ver la revisión, descartar un hallazgo y ver el resultado) se hace desde el pull request de GitHub, sin entrar a otra página ni herramienta.', 'Compatibilidad (interoperabilidad)', 'Pedirle a una compañera que haga todo el proceso y anotar si tuvo que salir de GitHub.'),
]

TRAZA = [
 ('N-01', 'HU-01', 'HU-01, escenario 1', 'Abrir el pull request #14 y esperar el comentario'),
 ('N-02', 'HU-02', 'HU-02, escenario 1', 'Subir login.py con la consulta armada con texto y revisar el hallazgo'),
 ('N-03', 'HU-03', 'HU-03, escenarios 1 y 2', 'Subir config.py con una clave ficticia y un .env de prueba'),
 ('N-04', 'HU-05', 'HU-05, escenario 1', 'Subir registro.py guardando la contraseña tal cual'),
 ('N-05', 'HU-06', 'HU-06, escenario 1', 'Leer la explicación del hallazgo de inyección SQL y contar las frases'),
 ('N-06', 'HU-07', 'HU-07, escenarios 1 y 2', 'Descartar el hallazgo 3 con motivo y sin motivo'),
 ('N-07', 'HU-08', 'HU-08, escenario 1', 'Cargar 9 hallazgos de noviembre y comparar el resumen'),
 ('N-08', 'HU-04 y RNF-02', 'HU-04, escenarios 1 y 2; RNF-02', 'Revisar lo que se envía para 20 funciones con datos inventados'),
 ('N-09', 'RNF-01', 'RNF-01', 'Cronometrar 20 pull requests de prueba'),
 ('N-10', 'HU-07 y RNF-03', 'RNF-03', 'Pasar las 20 funciones de prueba y contar los avisos falsos'),
 ('N-11', 'RNF-04', 'RNF-04', 'Calcular cuánto costarían en un mes las 20 revisiones de prueba'),
 ('N-12', 'HU-01 y RNF-05', 'RNF-05', 'Hacer todo el proceso solo desde GitHub'),
]

PENDIENTES = [
 ('P-01', '¿Si el sistema encuentra algo grave, debe impedir que se una el cambio o solo avisar? La cliente dijo las dos cosas: «que no deje unir el cambio» y «tampoco quiero que nada bloquee el trabajo».', 'HU-01, N-06'),
 ('P-02', '¿Qué cuenta como gravedad «Alta»? ¿Solo la inyección SQL y las claves, o también las contraseñas sin cifrar?', 'HU-02, HU-03, HU-05'),
 ('P-03', '¿Cuántos pull requests abre el equipo en un mes? Sin ese dato no se puede calcular si el costo queda por debajo de 100.000 pesos.', 'RNF-04, N-11'),
 ('P-04', '¿Hay que revisar también el código que ya está en la tienda o solo los cambios nuevos? No se preguntó en la entrevista.', 'HU-01, N-01'),
 ('P-05', '¿El resumen mensual debe decir quién corrigió cada falla? Lo pidió, pero también dijo que no es para regañar a nadie.', 'HU-08, N-07'),
 ('P-06', '¿Se pueden quitar los datos reales de clientes de tienda_prueba.db? La cliente dijo que ese archivo tiene datos de verdad de hace un año.', 'HU-04, N-08'),
]
