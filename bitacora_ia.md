# Bitácora de uso de IA

Proyecto: Revisor de seguridad con IA para los cambios de código de una tienda en línea
Estudiante: Sarahy Tatiana Chica
Funcionalidad: HU-04 Tapar las claves y los correos antes de enviar el código a la IA (semana 5), su revisión de código y seguridad (semana 6) y sus pruebas por reglas (semana 7)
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

### Entrada 8 (semana 6): el agente configura ruff en su propia rama

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > **Rol:** eres un agente de código que trabaja en un proyecto de Python 3.12.
  >
  > **Tarea:** crea la rama `agente/configurar-ruff` desde `main` y, solo en esa rama: 1) agrega `pyproject.toml` con ruff y las reglas E, F, B y S; 2) crea `requirements-dev.txt` con `-r requirements.txt`, ruff y pip-audit, con versión fijada; 3) agrega `.ruff_cache/` a `.gitignore`.
  >
  > **Restricciones:** no toques nada dentro de `revisor/` ni de `tests/`. Si una regla no tiene sentido en las pruebas, dime cuál y por qué en vez de apagarla para todo el proyecto. Al terminar, haz un solo commit y muéstrame la salida de `ruff check .` y de `pytest`.

  El agente hizo el commit en su rama. Desactivó S101 (`assert`) solo para `tests/` y explicó que pytest comprueba con `assert`. `ruff check .` salió sin avisos.
- **Decisión:** Aceptada con cambios
- **Por qué:** Al revisar el diff vi que había puesto `line-length = 100`. Con el valor normal de 88 aparecían avisos E501 en `filtro_secretos.py` y en una prueba. O sea, «sin avisos» era porque subió el límite, no porque el código estuviera bien. Lo de S101 sí lo acepté, porque solo aplica a las pruebas.
- **Verificación:** `git diff main agente/configurar-ruff --stat` mostró solo 3 archivos, ninguno de `revisor/` ni de `tests/`. Integré la rama con `--no-ff` para que se vea en el historial. Después volví el límite a 88 y partí las líneas largas. La línea de la prueba la partí en un commit aparte que solo cambia el formato, y el valor esperado quedó igual.
- **Commit relacionado:** `82e1091` (rama del agente), `fbc7b74` (integración), `96631ad` y `b1edda6` (largo de línea a 88)

### Entrada 9 (semana 6): segunda revisión con IA

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > **Rol:** eres un revisor de código con experiencia en seguridad de aplicaciones en Python.
  >
  > **Contexto:** este es `revisor/filtro_secretos.py` de mi proyecto final (commit `064444c`). La función `tapar_secretos` recibe el texto de un archivo de un pull request y debe tapar las claves con `<API_KEY>` y los correos con `<CORREO>` antes de enviar el código a la API de Claude. Si una clave se escapa, sale de la tienda. Te pego también el contrato de la función y las pruebas.
  >
  > **Tarea:** revisa el código con estos criterios: secretos (claves que el filtro deja pasar), corrección (código que el filtro daña), disponibilidad (entradas que lo hagan muy lento), validación de entradas, legibilidad y que los docstrings coincidan con el código.
  >
  > **Formato:** una tabla con la línea, el problema, el criterio, la severidad (alta, media o baja) y la corrección sugerida. Separa en dos tablas los problemas que estás seguro de que existen y las sospechas que tendría que comprobar yo. No reescribas el archivo.

  El asistente devolvió 3 problemas seguros y 5 sospechas. Su respuesta está copiada tal cual en `docs/revision_ia_semana6.md`.
- **Decisión:** Aceptada con cambios
- **Por qué:** Comprobé cada punto ejecutando el código y 7 de los 8 fueron reales. El 8 (procesar todo el archivo en memoria) fue un falso positivo, porque un archivo de 6,6 MB se procesó en menos de un segundo. La severidad del ReDoS la subí de sospecha a problema real, porque con 100.000 caracteres tardó casi 29 segundos. La IA no vio que faltaba el `.env.example` (entrada 12).
- **Verificación:** El detalle de cómo verifiqué cada punto está en la sección 3 de `revision_seguridad.md`.
- **Commit relacionado:** `04ed822` (respuesta de la IA) y los commits de las entradas 10 a 12

### Entrada 10 (semana 6): corrección de las claves que se escapaban (H-01 a H-04)

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Para cada hallazgo, uno por uno: escribe primero una prueba de abuso que demuestre el problema, muéstrame que falla y después corrige `filtro_secretos.py` sin modificar las pruebas que ya existen. Un commit por hallazgo, con un mensaje que diga qué se corrigió». Las correcciones fueron: separar también los números del nombre (H-01), aceptar prefijo antes de la comilla (H-02), un patrón aparte para triples comillas (H-03) y un valor que acepta comillas escapadas (H-04).
- **Decisión:** Aceptada
- **Por qué:** Cada corrección arregla solo su caso, y las 15 pruebas de la semana 5 siguieron pasando sin tocarlas.
- **Verificación:** Vi cada prueba nueva en rojo antes de la corrección. Por ejemplo, la de H-04 mostraba `CLAVE = "<API_KEY>"cd"`, con parte de la clave a la vista. Después de cada corrección corrí `pytest` y `ruff check .`. Con `git diff 064444c -- tests/` confirmé que en las pruebas solo hay líneas agregadas. La única línea cambiada es la que partí por el E501 (entrada 8), y tiene el mismo valor esperado.
- **Commit relacionado:** `a230dbf`, `344ea3b`, `5511537` y `f8eef2f`

### Entrada 11 (semana 6): corrección del ReDoS y de `a@b.T` (H-05 y H-06)

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «El patrón `CORREO` tarda casi 29 segundos con 100.000 caracteres sin arroba. Explícame por qué pasa y corrígelo sin dejar de tapar los correos de las pruebas. Después, en otro commit, haz que `a@b.T` no cuente como correo». El asistente explicó que el patrón se intentaba desde cada letra del texto y que cada intento recorría el resto, así que el tiempo crecía al cuadrado. Propuso que el correo solo pueda empezar donde antes no hay letra, número ni punto. Para H-06 propuso exigir que el dominio termine en dos letras o más.
- **Decisión:** Aceptada
- **Por qué:** Con ese cambio el patrón solo se intenta una vez por palabra, no una vez por letra. Y ningún correo real termina en una sola letra.
- **Verificación:** La prueba nueva de H-05 exige menos de 1 segundo para 200.000 caracteres. Antes de corregir, esa prueba tardó casi dos minutos en fallar. Después pasó en milésimas. Medí también otros textos tramposos (`a@b.` repetido y una arroba seguida de números) y todos tardaron menos de 0,02 s. Para H-06 escribí dos pruebas: una con lo que no es correo y otra con correos reales como `luis@correo.empresa.com.co`. La prueba del punto final después de un correo, de la semana 5, siguió pasando.
- **Commit relacionado:** `cf856aa` y `7768da1`

### Entrada 12 (semana 6): el `.env.example` que la IA no vio

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Agrega un `.env.example` con la variable que usará el revisor para la API de Claude, sin ningún valor, y una prueba que falle si alguien le pone un valor o si `.env` sale del `.gitignore`».
- **Decisión:** Aceptada
- **Por qué:** Lo encontré yo al seguir la lista de revisión: el punto de secretos pide que exista `.env.example`. La IA no lo vio porque solo le pasé `filtro_secretos.py`. Sin ese archivo, quien clone el proyecto no sabe qué variable necesita y puede terminar pegando la clave en el código.
- **Verificación:** La prueba falló antes de crear el archivo y pasó después. Revisé a mano que `ANTHROPIC_API_KEY=` quedara vacía.
- **Commit relacionado:** `9818d56`

### Entrada 13 (semana 6): refactor

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Las dos expresiones de asignación (`ASIGNACION` y `TRIPLES_COMILLAS`) repiten el mismo inicio. Saca esa parte a una constante con nombre y comentario, sin cambiar lo que hace».
- **Decisión:** Aceptada
- **Por qué:** Si mañana hay que cambiar qué cuenta como nombre o como prefijo, se cambia en un solo lugar y no hay que acordarse de las dos copias.
- **Verificación:** Pasaron las 24 pruebas que había en ese momento, y `git show 8cadfe4 --stat` muestra que solo cambió `filtro_secretos.py`.
- **Commit relacionado:** `8cadfe4`

### Entrada 14 (semana 6): README, comando y docstrings

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Escribe el borrador del README con las ocho secciones de la semana: qué es, requisitos, instalación, ejecución, pruebas, estructura, uso de IA, y autor y licencia. Usa un lenguaje sencillo, para alguien que no conoce el proyecto. Después compara los docstrings de `filtro_secretos.py` con lo que hace el código ahora y dime cuáles quedaron desactualizados».
- **Decisión:** Aceptada con cambios
- **Por qué:** La sección «Ejecución» no tenía nada real que mostrar, porque el filtro solo se podía usar desde las pruebas. Por eso agregué el comando `python -m revisor archivo.py`, con sus 3 pruebas escritas primero. El contrato largo de la semana 5 lo pasé a `docs/contrato_hu04.md` y le agregué las reglas nuevas, para que el README no quedara tan largo. De los docstrings, dos estaban desactualizados: el de `es_nombre_de_secreto` no decía que ahora separa por números, y el de `tapar_secretos` no decía qué formas de cadena tapa y cuál no (H-07).
- **Verificación:** Cloné el repositorio en una carpeta limpia y corrí todos los comandos del README: crear el entorno, `pip install`, `pytest` (27 pruebas), `python -m revisor` con un archivo de ejemplo y con uno que no existe, `ruff check .` y `pip-audit`. Todos funcionaron. También corrí `python -m doctest revisor/filtro_secretos.py` para revisar el ejemplo del docstring.
- **Commit relacionado:** `e3f6278`, `db1bb64` y `73977b2`

### Entrada 15 (semana 7): casos de prueba a partir de las reglas

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > **Rol:** eres un tester de software que diseña pruebas a partir de reglas, sin mirar el código.
  >
  > **Contexto:** te doy el contrato de la HU-04 de mi revisor de seguridad (`docs/contrato_hu04.md`): qué nombres cuentan como clave, qué formas de asignación se tapan, qué cuenta como correo y cómo responde el comando `python -m revisor`.
  >
  > **Tarea:** propón casos de prueba con particiones de equivalencia (válidas e inválidas), valores límite (el último valor que sirve y el primero que no) y una tabla de decisión para las reglas que combinan condiciones.
  >
  > **Formato:** una tabla por regla con técnica, caso, entrada y resultado esperado, y para cada esperado la parte del contrato de donde sale. Al final, una lista de lo que el contrato no deja claro.

  El asistente propuso las particiones y los límites de las cuatro reglas, dos tablas de decisión y una lista de dudas.
- **Decisión:** Aceptada con cambios
- **Por qué:** Quité el caso «`api_keys` no es clave»: la regla no dice qué pasa con los plurales, y esa prueba dejaba fija una falla. Lo pasé a las ambigüedades, junto con las palabras en español como «secreto». Al escribir a mano el esperado de cada caso aparecieron tres que no coincidían con el código: `contraseña` con ñ, la anotación de tipo y el archivo que no está en UTF-8 (entrada 17).
- **Verificación:** Saqué cada resultado esperado del contrato sin correr el código. Después corrí cada caso, y solo esos tres no coincidieron. Las tablas y las ambigüedades están en la sección 1 de `registro_pruebas.md`.
- **Commit relacionado:** `c012153` Pruebas de la semana 7 revisadas

### Entrada 16 (semana 7): el borrador de las pruebas

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > **Rol:** eres un tester de Python que usa pytest.
  >
  > **Contexto:** estas son las cuatro reglas de la HU-04 y mi tabla de casos revisada (particiones, límites y tablas de decisión).
  >
  > **Tarea:** escribe las pruebas en `tests/test_reglas_semana7.py`.
  >
  > **Formato y restricciones:** usa `@pytest.mark.parametrize` con un comentario por fila que diga qué caso cubre, `pytest.raises` con el tipo de error y resultados esperados fijos que salgan de la regla, no del código. Usa `tmp_path` para los archivos del comando. No cambies nada de `revisor/`.

  El asistente entregó 33 pruebas, y todas pasaban. Las guardé tal cual en `docs/borrador_ia/`.
- **Decisión:** Aceptada con cambios
- **Por qué:** Que pasaran no quería decir que sirvieran. Corregí 5 pruebas: la principal revisaba solo que apareciera `<API_KEY>` en el resultado, y así no se daba cuenta si la clave quedaba a medias. Descarté 4: una probaba la expresión regular por dentro, una dejaba fija la falla de los plurales, una estaba repetida de la semana 6 y otra solo contaba marcas. Conservé 2 y agregué los casos que le faltaban. El detalle está en la sección 2 de `registro_pruebas.md`.
- **Verificación:** Corrí el borrador contra los 12 errores de la sección 3: 6 pasaban sin que ninguna prueba fallara, entre ellos el de perder la comilla de cierre, que es el que se escapa con `in`. Con mis pruebas, los 12 fallan.
- **Commit relacionado:** `672593a` (borrador) y `c012153` (pruebas revisadas)

### Entrada 17 (semana 7): corrección de los tres defectos

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Para cada defecto que encontró la tabla de casos, uno por uno: escribe primero la prueba, muéstrame que falla y después corrige el código sin cambiar las pruebas que ya existen. Un commit por defecto. Si la corrección toca una expresión regular, mide que un texto largo se siga procesando en menos de un segundo». Las correcciones fueron: contar las tildes y la ñ como letras y agregar «contraseña» a la lista (D-01), aceptar una anotación de tipo entre el nombre y el `=` (D-02), y avisar con un mensaje cuando el archivo no está en UTF-8 (D-03).
- **Decisión:** Aceptada
- **Por qué:** Cada corrección arregla solo su caso. En D-02 le puse un largo máximo a lo que va entre corchetes, para no repetir el problema de la semana 6, cuando un patrón se volvió lento con textos largos.
- **Verificación:** Vi las tres pruebas en rojo antes de corregir. Para D-02 agregué una prueba de velocidad con líneas largas llenas de `:`, `[` y `|`, que tarda milésimas. Pasaron todas las pruebas anteriores sin tocarlas, y actualicé el contrato y el docstring del comando.
- **Commit relacionado:** `7ba56a9`, `fed90ae` y `8e54bbe`

### Entrada 18 (semana 7): datos sintéticos de la tienda

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** «Genera tres archivos de código Python inventados para una tienda en línea de accesorios para celulares en Neiva, hecha con Flask: configuración, pedidos y notificaciones. Las claves deben decir "prueba", los teléfonos deben empezar por 300 000 00 y ningún nombre puede ser de una persona real. Incluye casos difíciles: tildes, ñ, un apóstrofo, saltos de línea de Windows, un texto vacío, triples comillas en varias líneas y cosas que parecen secretos sin serlo, como un decorador de Flask, una URL con `?token=` y `matriz@pesos.T`».
- **Decisión:** Aceptada con cambios
- **Por qué:** El asistente puso una variable `SECRETO_SMS`. Con la regla actual no se tapa, porque «secreto» no está en la lista, y la prueba habría tenido que esperar que la clave quedara a la vista. La cambié por `TOKEN_SMS` y dejé lo de «secreto» como ambigüedad. Además, los datos quedaron dentro de una función que entrega un diccionario nuevo cada vez, en lugar de una variable fija.
- **Verificación:** Escribí a mano el resultado esperado de los tres archivos antes de correr la prueba, y coincidió. Revisé que ningún nombre, clave ni teléfono fuera real.
- **Commit relacionado:** `c012153` Pruebas de la semana 7 revisadas

### Entrada 19 (semana 7): romper el código a propósito

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** Le pedí al agente que metiera 12 errores en `filtro_secretos.py` y `cli.py`, uno a la vez, que corriera las pruebas después de cada uno y que lo deshiciera con `git restore`. Lo hizo tres veces: con las pruebas de la semana 6, con el borrador de la IA y con las pruebas de la semana 7.
- **Decisión:** Aceptada
- **Por qué:** Con las pruebas de la semana 6, 7 de los 12 errores pasaban sin que nada fallara. Con las de la semana 7 se escapaba uno: quitar el espacio permitido antes de `:` en un diccionario (M10). Le agregué la prueba P33.
- **Verificación:** Después de cada error, `git status` quedó limpio. En la primera vuelta, Python siguió usando una copia guardada del código dañado (`__pycache__`) después de deshacer un cambio, así que repetí todo con `PYTHONDONTWRITEBYTECODE=1` y los resultados fueron los mismos. La tabla está en la sección 3 de `registro_pruebas.md`.
- **Commit relacionado:** `5612ef9` Prueba nueva: llave de diccionario con espacio antes de los dos puntos

### Entrada 20 (entrega final): informe final y diapositivas

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:**

  > **Rol:** eres un compañero que revisa informes técnicos y me ayuda a organizar una sustentación.
  >
  > **Contexto:** te doy la plantilla del informe final del seminario, la tarea con su rúbrica, mis documentos de las semanas 1 a 4 y mi repositorio con la bitácora, `revision_seguridad.md` y `registro_pruebas.md`. El docente dijo que la parte de despliegue (módulo 6) no va.
  >
  > **Tarea:** ayúdame a armar el borrador del informe con las 8 secciones y la estructura de 8 diapositivas. Usa solo casos y cifras que estén en mis documentos o en mi repositorio, cada uno con su enlace o su commit.
  >
  > **Formato y restricciones:** lenguaje sencillo, sin palabras complicadas. No inventes casos de verificación ni datos, y no uses datos personales reales.

  El asistente armó el borrador del informe con 5 casos de verificación de fases distintas y las 8 diapositivas, con capturas de la demo y de las pruebas.
- **Decisión:** Aceptada con cambios
- **Por qué:** Al revisar el borrador contra mis documentos encontré dos errores. En el caso 3 decía que el problema de `monkey` apareció al corregir el diccionario, cuando venía de la primera versión (entradas 3 y 4). Y en el caso 1 la frase de la cliente estaba incompleta. Los corregí con la bitácora de la semana 5 y con la transcripción.
- **Verificación:** Comprobé que cada commit citado existe con `git cat-file -e` y volví a correr las cifras: `pytest` (95 pruebas), la cobertura con pytest-cov (100 % en `filtro_secretos.py` y `cli.py`), `ruff check .`, los 12 errores sembrados y `verificar_citas.py` con el borrador y con la versión corregida. Las capturas de las diapositivas son de salidas reales de esos comandos.
- **Commit relacionado:** el de este informe

### Entrada 21 (entrega final): demo local en el navegador

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** en la misma conversación, el pedido fue que la demo fuera visual y no solo un comando en la terminal. El asistente escribió primero las pruebas de la API (en rojo) y después `revisor/servidor.py`, con la librería estándar de Python, y la página en `revisor/web/`: el código del cambio a la izquierda y, a la derecha, lo que le llegaría a la IA, con las marcas resaltadas y contadas.
- **Decisión:** Aceptada con cambios
- **Por qué:** Ruff marcó una línea de 92 caracteres en el mensaje del error 413; la pasé a una constante antes del commit. En el cuadro de la izquierda las líneas largas se partían y el código parecía otro; lo dejé sin partir (`wrap="off"`), igual que a la derecha. El conteo resta las marcas que ya venían en el texto, para no contar como tapado algo que el desarrollador escribió así. El servidor solo escucha en 127.0.0.1, rechaza textos de más de 100 KB (el filtro ya no tiene el ReDoS de H-05, pero tampoco tiene sentido aceptar archivos gigantes) y solo entrega la página y su `app.js`.
- **Verificación:** Las 15 pruebas de la API pasaron después de verlas en rojo, y las 95 anteriores siguieron pasando sin tocarlas. Abrí la página en un navegador real: con `demo/pagos.py` marca 4 claves y 2 correos, los mismos que salen con `python -m revisor demo/pagos.py`, y los 6 aparecen resaltados. Escribí `<script>alert(1)</script>` en el cuadro de la izquierda y salió como texto, sin ejecutarse. La consola del navegador no mostró errores.
- **Commit relacionado:** `1366f98` (pruebas en rojo) y `3d2eb33` (servidor y página)

## Resumen

| Decisión | Semana 5 | Semana 6 | Semana 7 | Final | Total |
|---|---|---|---|---|---|
| Aceptadas | 2 | 4 | 2 | 0 | 8 |
| Aceptadas con cambios | 3 | 3 | 3 | 2 | 11 |
| Rechazadas | 2 | 0 | 0 | 0 | 2 |

## Errores que atraparon las pruebas

**La prueba del diccionario.** La primera implementación del asistente solo buscaba claves escritas con `=`, como en `CLAVE = "x"`. La prueba `test_tapa_clave_en_un_diccionario_con_comillas_simples_y_mayusculas`, escrita antes del código, falló porque `{'Api_Key': 'abc123'}` seguía mostrando la clave real. Esa clave habría llegado a la IA. Lo corregí agregando una regla aparte para las llaves de diccionario entre comillas, y la prueba pasó sin cambiarla (entradas 2 y 4).

**Tres errores que encontré probando a mano.** El nombre «monkey» se tapaba como si fuera una clave, el punto final después de un correo se perdía y `print("clave: " + x)` quedaba dañado. Ninguna prueba los cubría, así que a cada uno le escribí primero su prueba, la vi fallar en su propio commit (`d062b0c` y `fb01acc`) y después corregí el código (entradas 3 y 4). No modifiqué ni borré ninguna prueba que ya existiera.

**En la semana 6, la prueba de abuso de cada hallazgo.** Ninguna de las 15 pruebas de la semana 5 detectaba los problemas que encontró la revisión, porque todas usaban claves «bien escritas». Las pruebas de abuso nuevas sí los mostraron, y la de H-04 enseñó que la clave quedaba a medias (`"<API_KEY>"cd"`), algo que con solo leer la expresión regular no se ve. La prueba del ReDoS también sirve para el futuro: si alguien vuelve a cambiar el patrón del correo y lo hace lento, falla.

**En la semana 7, la tabla de casos y los errores sembrados.** Escribir a mano el resultado esperado de cada caso destapó tres defectos que ninguna prueba anterior veía: `contraseña` con ñ, la anotación de tipo y el archivo que no está en UTF-8. Romper el código a propósito mostró que con las pruebas de la semana 6 se escapaban 7 de 12 errores, y que el borrador de la IA, con sus 33 pruebas en verde, dejaba pasar 6.

## Reflexión final

El asistente me ayudó más al escribir las expresiones regulares y al proponer casos de prueba que yo no había pensado, como pasar `bytes` en vez de texto. La prueba del diccionario atrapó su primer error sin que yo tuviera que leer la expresión regular línea por línea. Pero las pruebas solo revisan lo que uno se imagina: tres errores aparecieron cuando probé a mano casos raros, y uno de ellos, el del `print`, dañaba el código que se envía a la IA. En la próxima funcionalidad dedicaría un rato, antes de pedir el código, a escribir casos «tramposos» como esos, y le pediría al asistente que me proponga más casos límite antes de implementar.

En la semana 6 aprendí que una prueba en verde no significa que el código sea seguro: las 15 pruebas pasaban y el filtro dejaba escapar claves en cuatro formas distintas. La segunda revisión con IA encontró esos casos rápido, pero tuve que comprobar cada uno, porque uno era falso positivo y a otro le puso una severidad más baja de la real. También vi que un agente puede hacer que los avisos desaparezcan sin arreglar nada, como cuando subió el largo de línea a 100, y que eso solo se nota leyendo su diff. Y lo que la IA no ve es lo que no le muestro: el `.env.example` faltante lo encontré yo con la lista de revisión, no la IA.

En la semana 7 aprendí a no fiarme de una prueba solo porque pasa. Las 33 del borrador de la IA estaban en verde y aun así dejaban pasar la mitad de los errores que sembré, porque varias revisaban poco (que apareciera la marca, que el código no fuera 0). La pregunta que más me sirvió fue «¿esta prueba fallaría si rompo el código?», y la única forma de contestarla es romperlo de verdad. También aprendí que el resultado esperado tiene que salir de la regla y no del código: si lo hubiera sacado corriendo el código, los tres defectos se habrían quedado como «lo esperado».
