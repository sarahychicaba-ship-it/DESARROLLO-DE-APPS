# Bitácora de uso de IA

Proyecto: Revisor de seguridad con IA para los cambios de código de una tienda en línea
Estudiante: Sarahy Tatiana Chica
Funcionalidad: HU-04 Tapar las claves y los correos antes de enviar el código a la IA
Asistente usado: Claude (Anthropic), modo chat y agente

## Entradas

### Entrada 1

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > Actúa como un desarrollador que trabaja con pruebas primero (TDD). Mi proyecto final es un revisor de seguridad con IA para los pull requests de una tienda en línea en Python 3.12, Flask y SQLite. Según mi documento de diseño de la semana 4, el revisor corre en GitHub Actions y, antes de enviar el código a la API de Claude, lo pasa por un filtro de secretos.
  >
  > Necesito: 1) que me recomiendes una historia de usuario Must de mi documento de requisitos que sea pequeña, de una sola función y con casos límite claros; 2) el contrato de esa función con el formato de clase (nombre y firma, qué recibe, qué devuelve, supuestos y casos límite, y al menos 3 ejemplos de entrada y salida); 3) al menos 5 pruebas escritas antes del código: 2 casos normales, 2 de límite y 1 de error.
  >
  > Restricciones: usa pytest, no agregues librerías que no hagan falta, no escribas todavía la implementación y explica por qué elegiste esa historia.

  El asistente recomendó la HU-04 (tapar claves y correos) con la función `tapar_secretos(codigo)`, y escribió el contrato y 9 pruebas: 3 normales, 5 de límite y 1 de error con tres valores (`None`, un número y `bytes`).
- **Decisión:** Aceptada
- **Por qué:** La HU-04 es Must y es la condición que puso la cliente para usar la IA: «Eso no puede salir de aquí, ni a la IA ni a nadie». Es una sola función, sin red ni base de datos, y sus escenarios ya tenían datos concretos («cliente.prueba@correo.com» y «pk_prueba_51Hx»).
- **Verificación:** Ejecuté `pytest` antes de que existiera el código: falló al importar `revisor.filtro_secretos`, que es el rojo esperado. Revisé que cada prueba saliera del contrato y no de una implementación.
- **Commit relacionado:** `b9ef58a` Contrato de la HU-04 en el README y pruebas de tapar_secretos (en rojo)

### Entrada 2

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Implementa `tapar_secretos(codigo)` según el contrato del README y haz pasar las pruebas de `tests/test_filtro_secretos.py`». El asistente propuso dos expresiones regulares: una para los correos y otra para `nombre = "valor"` cuando el nombre contiene clave, key, secret, token, password o contrasena.
- **Decisión:** Aceptada con cambios
- **Por qué:** La expresión de las claves solo buscaba `=`, y el contrato dice que también se tapan las llaves de diccionario, que usan `:`.
- **Verificación:** Con esa primera versión falló la prueba del diccionario: `{'Api_Key': 'abc123'}` quedaba igual (10 pruebas en verde y 1 en rojo). La corrección quedó en la versión final de la entrada 4.
- **Commit relacionado:** `db1701c` Implementación de tapar_secretos (HU-04) con todas las pruebas en verde

### Entrada 3

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** La primera versión decidía si un nombre era de clave buscando la palabra dentro del nombre, por ejemplo «key» dentro de «api_key».
- **Decisión:** Aceptada con cambios
- **Por qué:** Probé a mano casos que no estaban en las pruebas y encontré dos errores. `monkey = "banano"` quedaba como `monkey = "<API_KEY>"`, porque «monkey» contiene «key». Y en `# Escribir a soporte@tienda.com.` se perdía el punto final de la frase junto con el correo. Cambié la regla: el nombre se separa en palabras por `_` y por mayúsculas, y solo cuenta si una palabra completa es de clave. También ajusté la expresión del correo para que no se coma el punto final.
- **Verificación:** Primero escribí las dos pruebas nuevas y las vi fallar (3 en rojo, contando la del diccionario). Con el cambio pasaron. Actualicé el contrato del README con las dos reglas.
- **Commit relacionado:** `d062b0c` Dos pruebas más encontradas probando a mano (en rojo)

### Entrada 4

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** Para tapar también los diccionarios, el asistente aceptó un `"` o un `'` opcional después del nombre y `=` o `:` como separador.
- **Decisión:** Aceptada con cambios
- **Por qué:** Al probar a mano `print("clave: " + x, "fin")` el resultado fue `print("clave: "<API_KEY>"fin")`: tomaba el texto «clave: » como si fuera una asignación y dañaba el código que se envía a la IA. Lo separé en dos reglas: una para asignaciones y argumentos (`CLAVE = "x"`, `password="x"`), donde el nombre debe empezar la línea o ir después de un espacio, `(`, `,` o `.`, y otra para llaves de diccionario entre comillas (`"api_key": "x"`).
- **Verificación:** Escribí la prueba del `print` y la vi fallar, y agregué otra para una clave pasada como argumento. Con las dos reglas pasaron las 15 pruebas. Probé a mano `self.token = "abc"`, que se tapa, y una URL que arma `"?token=" + token`, que queda igual.
- **Commit relacionado:** `fb01acc` Prueba nueva (en rojo): un texto que solo menciona "clave" no se debe tocar, y `db1701c` implementación en verde

### Entrada 5

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** Usar desde ya la librería detect-secrets para encontrar las claves, en vez de expresiones regulares propias.
- **Decisión:** Rechazada
- **Por qué:** Para esta entrega la HU-04 es una sola función, y la tarea pide no agregar librerías que no hagan falta. Mi diseño de la semana 4 sí incluye detect-secrets en el filtro de secretos, así que lo dejo para cuando se arme el filtro completo. Mientras tanto, el README dice qué no encuentra esta versión, por ejemplo una clave comparada con `==`.
- **Verificación:** Revisé que `requirements.txt` solo tenga pytest y que la sección «Lo que no hace» del README explique el límite.
- **Commit relacionado:** `db1701c` Implementación de tapar_secretos (HU-04) con todas las pruebas en verde

### Entrada 6

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** Tapar también teléfonos, nombres y direcciones de clientes, porque la cliente los nombró en la entrevista.
- **Decisión:** Rechazada
- **Por qué:** Los criterios de aceptación de la HU-04 solo hablan de claves y correos. Tapar teléfonos y nombres cambia qué recibe la IA y puede tapar cosas que no son datos de clientes, así que eso hay que preguntárselo a la cliente antes de programarlo.
- **Verificación:** Revisé la HU-04 en mi documento de requisitos de la semana 3 y lo dejé escrito en «Lo que no hace» del README.
- **Commit relacionado:** `db1701c` Implementación de tapar_secretos (HU-04) con todas las pruebas en verde

### Entrada 7

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Refactoriza `filtro_secretos.py` sin cambiar su comportamiento: saca las expresiones regulares y las marcas a constantes con nombre, separa la decisión de si un nombre es de clave y agrega docstrings».
- **Decisión:** Aceptada
- **Por qué:** Las expresiones regulares quedaron compiladas una sola vez y con un comentario que explica qué buscan. `<API_KEY>`, `<CORREO>` y el mensaje de error ya no están repetidos, y cada función hace una sola cosa.
- **Verificación:** Pasaron las 15 pruebas y el ejemplo del docstring con `python -m doctest revisor/filtro_secretos.py`. `git diff --stat -- tests/` salió vacío, así que no cambié ninguna prueba.
- **Commit relacionado:** `60b57e8` Refactor de la HU-04

## Resumen

| Decisión | Cantidad |
|---|---|
| Aceptadas | 2 |
| Aceptadas con cambios | 3 |
| Rechazadas | 2 |

## Errores que atraparon las pruebas

**La prueba del diccionario.** La primera implementación del asistente solo buscaba claves escritas con `=`, como en `CLAVE = "x"`. La prueba `test_tapa_clave_en_un_diccionario_con_comillas_simples_y_mayusculas`, escrita antes del código, falló porque `{'Api_Key': 'abc123'}` seguía mostrando la clave real. Esa clave habría llegado a la IA. Lo corregí agregando una regla aparte para las llaves de diccionario entre comillas, y la prueba pasó sin cambiarla (entradas 2 y 4).

**Tres errores que encontré probando a mano.** El nombre «monkey» se tapaba como si fuera una clave, el punto final después de un correo se perdía y `print("clave: " + x)` quedaba dañado. Ninguna prueba los cubría, así que a cada uno le escribí primero su prueba, la vi fallar en su propio commit (`d062b0c` y `fb01acc`) y después corregí el código (entradas 3 y 4). No modifiqué ni borré ninguna prueba que ya existiera.

## Reflexión final

El asistente me ayudó más al escribir las expresiones regulares y al proponer casos de prueba que yo no había pensado, como pasar `bytes` en vez de texto. La prueba del diccionario atrapó su primer error sin que yo tuviera que leer la expresión regular línea por línea. Pero las pruebas solo revisan lo que uno se imagina: tres errores aparecieron cuando probé a mano casos raros, y uno de ellos, el del `print`, dañaba el código que se envía a la IA. En la próxima funcionalidad dedicaría un rato, antes de pedir el código, a escribir casos «tramposos» como esos, y le pediría al asistente que me proponga más casos límite antes de implementar.
