# Primer borrador de necesidades (escrito sin copiar de la transcripción), para pasarlo por el verificador.
NECESIDADES = [
 ('N-01','Que cada cambio se revise antes de unirlo','nadie revisa, cada uno sube lo suyo','Funcional'),
 ('N-02','Detectar consultas SQL armadas con el texto del usuario','escribiendo una comilla y dos guiones entraba sin contraseña','Funcional'),
 ('N-03','Detectar claves escritas en el código','la clave de la pasarela de pagos estuvo un mes en el repositorio','Funcional'),
 ('N-04','Detectar contraseñas guardadas sin cifrar','guardaba las contraseñas sin cifrar en la base de datos','Funcional'),
 ('N-05','Explicar la falla en lenguaje claro, con archivo, línea y corrección','Si me dice CWE-89 y nada más, no me sirve','Funcional'),
 ('N-06','Poder descartar un hallazgo y dejar el motivo','que uno pueda decir esto no es un problema','Funcional'),
 ('N-07','Ver un resumen mensual de lo encontrado','quiero ver qué se encontró en el mes','Funcional'),
 ('N-08','No enviar claves ni datos de clientes a la IA','Eso no puede salir de aquí, ni a la IA ni a nadie','No funcional'),
 ('N-09','Recibir la revisión rápido','Si se demora más de cinco minutos, la gente lo ignora','No funcional'),
 ('N-10','Pocos falsos positivos','Si marca todo como peligroso, en una semana nadie lo mira','No funcional'),
 ('N-11','Costo mensual bajo','No podemos pagar más de cien mil pesos al mes','No funcional'),
 ('N-12','Que funcione dentro de GitHub, sin otra herramienta','no quiero que aprendan otra herramienta','No funcional'),
 ('N-13','Bloquear automáticamente los cambios peligrosos','si es grave, que no deje unir el cambio','Funcional'),
 ('N-14','Que la decisión final la tome una persona','la última palabra la tiene una persona, no la máquina','No funcional'),
]
