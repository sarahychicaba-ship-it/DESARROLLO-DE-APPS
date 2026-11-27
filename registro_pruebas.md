# Registro de pruebas: tabla de casos y pruebas de la IA

Proyecto: Revisor de seguridad con IA (filtro de secretos, HU-04)
Estudiante: Sarahy Tatiana Chica
Fecha: 2026-11-27

Las pruebas de esta semana están en `tests/test_reglas_semana7.py`. Usé lo que pide la tarea en pytest:

- `@pytest.mark.parametrize`, con un comentario en cada fila que dice qué caso de esta tabla cubre (P de partición, L de límite, R de fila de una tabla de decisión).
- `pytest.raises` con el tipo de error y el mensaje exacto (`match`).
- `pytest.approx` no lo necesité, porque el filtro no trabaja con decimales.
- Una fixture, `archivos_de_la_tienda` en `tests/conftest.py`, que entrega los datos sintéticos de la sección 4.
- Para correrlas: `pytest -v`.

Las pruebas de las semanas 5 y 6 siguen en `tests/test_filtro_secretos.py`, `tests/test_cli.py` y `tests/test_configuracion.py`, y no cambié ninguna. En total pasan **95 pruebas**: 27 de las semanas 5 y 6, 64 nuevas en el archivo de esta semana y 4 de los defectos que encontré (sección 1). Una de esas 4 comprueba que la corrección de D-02 no vuelva lento el filtro, como pasó con el ReDoS de la semana 6.

## 1. Tabla de casos

**El oráculo** es el contrato de la HU-04 (`docs/contrato_hu04.md`): cada resultado esperado lo saqué de ahí, sin correr el código. Cuando el contrato no decía algo, lo anoté en «Ambigüedades encontradas».

### Regla 1: `es_nombre_de_secreto` decide si un nombre es de clave

**Regla:** el nombre se separa en palabras por `_`, por mayúsculas y por números. Es de clave si una palabra completa (sin importar mayúsculas) es clave, key, apikey, secret, token, password o contrasena.

| Técnica | Caso | Entrada | Esperado |
|---|---|---|---|
| Partición válida | P1 cada palabra de la lista | clave, key, apikey, secret, token, password, contrasena | Sí |
| Partición válida | P2 la misma palabra con ñ | contraseña | Sí (defecto D-01) |
| Partición válida | P3 mayúsculas y guion bajo | CLAVE_PASARELA | Sí |
| Partición válida | P4 separación por mayúscula | apiKey, APIKey | Sí |
| Partición válida | P5 separación por número | token2, 2fa_token | Sí |
| Partición válida | P6 una palabra de clave junto a otra | tokenId | Sí (ver ambigüedades) |
| Partición inválida | P7 la palabra está dentro de otra | monkey, keyboard | No |
| Partición inválida | P8 ninguna palabra de la lista | NOMBRE_TIENDA | No |
| Límite | L1, L2, L3 nombres sin letras | «» (vacío), `_`, `123` | No |

### Regla 2: `tapar_secretos` tapa el valor de una clave

**Tabla de decisión.** C1: ¿el nombre es de clave? C2: ¿hay un valor escrito entre comillas que no está vacío? C3: ¿el nombre empieza la línea o va después de un espacio, `(`, `,` o `.`? El guion («-») quiere decir que esa condición no importa.

| Regla | C1 | C2 | C3 | Resultado | Entrada de la prueba |
|---|---|---|---|---|---|
| R1 | No | - | - | Queda igual | `nombre = "Ana"` |
| R2 | Sí | No | - | Queda igual | `CLAVE = ""` y `TOKEN = obtener_token()` |
| R3 | Sí | Sí | No | Queda igual | `url = "?token=" + "abc"` |
| R4 | Sí | Sí | Sí | `<API_KEY>` | `CLAVE = "abc"` |

Con tres condiciones salen 8 combinaciones, pero quedan 4: si el nombre no es de clave, no importa lo demás, y si no hay valor, no hay nada que tapar.

| Técnica | Caso | Entrada | Esperado |
|---|---|---|---|
| Partición válida | P9 a P13 cada lugar permitido para el nombre | inicio de línea, tabulación, `f(token=`, `f(x="1",token=` (coma sin espacio), `self.token` | Tapado |
| Partición válida | P14 a P16 formas de la cadena | comillas simples, sin espacios, muchos espacios, prefijo `rb` y `U` | Tapado |
| Partición válida | P17 anotación de tipo | `TOKEN: str = "abc"` | Tapado (defecto D-02) |
| Partición válida | P18, P19, P33 diccionarios | `{"token": 'abc'}` (comillas mezcladas), `dict(token="abc")`, `{"token" : "abc"}` (espacio antes de `:`) | Tapado |
| Límite | L4 el valor más corto | `CLAVE = "x"` | Tapado |
| Límite | L5 cadena sin cerrar | `CLAVE = "abc` | Igual: no hay valor completo |
| Partición inválida | P20 comparación | `CLAVE == "abc"` | Igual: no es asignación |
| Partición inválida | P31, P32 lo que llega no es texto | una lista, `3.5` | `TypeError` «El código debe ser texto (str)» |

### Regla 3: `tapar_secretos` tapa los correos

**Regla:** un correo es `algo@dominio.final`, y la última parte del dominio tiene al menos dos letras (semana 6).

| Técnica | Caso | Entrada | Esperado |
|---|---|---|---|
| Partición válida | P21 a P27 correos de varias formas | simple, con `+` y puntos, guion en el dominio, con ñ, en mayúsculas, entre comillas, pegado a `:` | `<CORREO>` |
| Límite | L6 dominio final de 2 letras | `x@y.co` | `<CORREO>` |
| Límite | L7 dominio final de 1 letra | `x@y.c` | Igual |
| Límite | L8 dominio final con un número | `x@y.c0` | Igual |
| Partición inválida | P28 decorador de Flask | `@app.route("/pedidos")` | Igual |
| Partición inválida | P29, P30 le falta una parte | `ana@tienda`, `@tienda.co` | Igual |

### Regla 4: el comando `python -m revisor`

**Tabla de decisión.** C1: ¿llegó exactamente un archivo? C2: ¿la ruta es un archivo? C3: ¿está guardado en UTF-8?

| Regla | C1 | C2 | C3 | Resultado | Prueba |
|---|---|---|---|---|---|
| R5 | No | - | - | Código 2 y «Uso: python -m revisor» | Dos archivos (y sin archivos, de la semana 6) |
| R6 | Sí | No | - | Código 1 y «No se encontró el archivo» | Una carpeta (y un archivo que no existe, de la semana 6) |
| R7 | Sí | Sí | No | Código 1 y «no está guardado en UTF-8» | Un archivo guardado en latin-1 (defecto D-03) |
| R8 | Sí | Sí | Sí | Código 0 y el texto tapado | Un archivo vacío (L9: no muestra nada) y `pedidos.py` de la tienda |

### Defectos que encontró la tabla

Al sacar el resultado esperado de cada caso y compararlo con lo que hacía el código, tres casos no coincidían. A cada uno le escribí primero su prueba, la vi fallar y después corregí el código en su propio commit.

| Id | Caso | Qué pasaba | Commit |
|---|---|---|---|
| D-01 | P2 `contraseña = "x1"` | No se tapaba: la ñ no contaba como letra, y la palabra quedaba partida en «contrase» y «a» | `7ba56a9` |
| D-02 | P17 `TOKEN: str = "abc"` | No se tapaba: el patrón esperaba el `=` justo después del nombre | `fed90ae` |
| D-03 | R7 archivo en latin-1 | El comando se caía con un error largo de Python | `8e54bbe` |

### Ambigüedades encontradas

- **¿Una palabra en plural cuenta?** `API_KEYS`, `SECRETS` o `tokens` no se tapan, porque la regla pide la palabra completa. La IA quería una prueba que dijera que `api_keys` no es clave, pero eso dejaría fija una falla, así que no la hice. Queda como pregunta para la cliente.
- **¿Las palabras en español cuentan?** La lista tiene «clave» y «contrasena», pero no «secreto» ni «llave». `SECRETO_SMS` no se tapa. También queda como pregunta para la cliente.
- **Nombres que tienen una palabra de clave pero no son secretos,** como `tokenId` o `password_hint`. La regla dice que se tapan, y lo dejé así (P6), porque es mejor tapar de más que dejar pasar una clave. Por la misma razón, en `if token: valor = "abc"` se tapa el valor.
- **Otras formas de asignar,** como `TOKEN += "x"` o `(token := "abc")`, no se tapan y el contrato no las menciona. Son raras en la tienda, así que las dejo anotadas.

## 2. Pruebas de la IA descartadas o corregidas

**Prompt usado:** el de la entrada 16 de la bitácora. Le di las cuatro reglas y mi tabla de casos, y le pedí las pruebas en pytest con `parametrize` y un comentario por fila, `pytest.raises` con el tipo de error, resultados esperados que salgan de la regla y la fixture de los datos de la tienda.

La IA entregó 33 pruebas, y todas pasaban. El borrador está guardado tal cual en `docs/borrador_ia/test_reglas_semana7.py`. Revisé cada prueba con tres preguntas: ¿el esperado sale de la regla?, ¿fallaría si rompo el código?, ¿prueba algo que ninguna otra prueba revisa?

| Prueba generada | Decisión | Por qué | En su lugar |
|---|---|---|---|
| `test_tapa_la_clave` (7 casos con `assert "<API_KEY>" in resultado`) | Corregida | Se queda corta: solo mira que aparezca la marca. Lo comprobé dañando el código para que se perdiera la comilla de cierre (M6, sección 3): el borrador siguió pasando completo y mis pruebas fallaron. | Comparo el texto completo con `==`, en las tablas P9 a P19 |
| `test_palabra_del_nombre_separa_por_numeros` | Descartada | Prueba la expresión regular por dentro, no la regla. Si alguien cambia cómo se separan las palabras y el resultado sigue bien, esta prueba falla sin razón. | P5 (`token2` y `2fa_token`) con `es_nombre_de_secreto` |
| `test_es_nombre_de_secreto`, fila `("api_keys", False)` | Descartada | El esperado no sale de una regla clara y deja fija una falla: una clave en plural no se tapa (ver ambigüedades) | Nada: queda como pregunta para la cliente |
| `test_es_nombre_de_secreto` (el resto) | Corregida | Le faltaban 4 de las 7 palabras de la lista (si se borra «secret» de la lista, no fallaba, M4) y la palabra con ñ | P1 a P8 y L1 a L3, comparando con `is` |
| `test_error_si_no_es_texto` | Corregida | `pytest.raises(TypeError)` sin revisar el mensaje. Además, `None`, `42` y `bytes` ya estaban en la semana 5 (repetidas). | P31 y P32, con `match` del mensaje exacto |
| `test_tapa_varias_claves_en_un_archivo` (`count("<API_KEY>") == 3`) | Descartada | Se queda corta: cuenta las marcas, pero no revisa que el resto del texto quede igual | Las pruebas de los archivos de la tienda, que comparan cada archivo completo |
| `test_cli_sin_argumentos` | Descartada | Repetida: ya existe desde la semana 6 | Nada |
| `test_cli_con_dos_archivos` (`!= 0`) | Corregida | Se queda corta: pasaría con el código 1, que es el de «archivo no existe» | `== 2`, más el mensaje de uso y que no muestre nada (R5) |
| `test_cli_archivo_vacio` | Corregida | Solo miraba el código de salida, no lo que mostraba | También reviso que no muestre nada (R8, L9) |
| `test_no_tapa` y `test_correos` | Conservadas | Los esperados salen de la regla. Pasaron a la tabla de decisión R1 a R3 y a la tabla de correos. | — |
| (las que faltaban) | Agregadas por mí | No estaban: `contraseña`, la anotación de tipo, la URL con `?token=`, la coma sin espacio, la tabulación, la cadena sin cerrar, `x@y.c0`, la carpeta, el archivo en latin-1 y los datos de la tienda | P2, P10, P12, P17, R3, L5, L8, R6, R7 y la sección 4 |

## 3. Romper el código a propósito

Metí cada error en el código, uno a la vez. Después de cada uno corrí las pruebas y lo deshice con `git restore`. Lo hice tres veces: con las pruebas que tenía en la semana 6, con el borrador de la IA y con todas las pruebas de esta semana. Corrí todo con `PYTHONDONTWRITEBYTECODE=1`, porque en un primer intento Python siguió usando una copia guardada (`__pycache__`) del código dañado aun después de deshacer el cambio.

| Cambio introducido | Archivo y línea | ¿Falló alguna? Semana 6 | ¿Falló alguna? Borrador IA | ¿Falló alguna? Semana 7 |
|---|---|---|---|---|
| M1 el prefijo de la cadena solo puede tener una letra (`rb"..."` ya no se tapa) | filtro_secretos.py:33 | **No** | Sí | Sí: P16 |
| M2 quité la `,` de los lugares permitidos | filtro_secretos.py:31 | **No** | **No** | Sí: P12 |
| M3 el dominio final puede tener 1 letra | filtro_secretos.py:51 | Sí | Sí | Sí: L7 y notificaciones.py |
| M4 borré «secret» de la lista | filtro_secretos.py:11 | **No** | **No** | Sí: P1 |
| M5 no pasar el nombre a minúsculas | filtro_secretos.py:74 | Sí | Sí | Sí: P3, P4 y otras |
| M6 al tapar se pierde la comilla de cierre | filtro_secretos.py:84 | Sí | **No** | Sí: P9 a P19 y otras |
| M7 el correo ya no acepta `+` | filtro_secretos.py:51 | **No** | Sí | Sí: P22 y notificaciones.py |
| M8 también se tapa un valor vacío | filtro_secretos.py:17 | Sí | Sí | Sí: R2 y notificaciones.py |
| M9 las triples comillas solo sirven en una línea | filtro_secretos.py:39 | Sí | **No** | Sí: notificaciones.py |
| M10 no se acepta espacio antes de `:` en el diccionario | filtro_secretos.py:43 | **No** | **No** | Al principio **no**. Agregué P33 y ahora sí. |
| M11 el comando acepta dos archivos | cli.py:23 | **No** | Sí | Sí: R5 |
| M12 el comando revisa si la ruta existe, no si es archivo | cli.py:27 | **No** | **No** | Sí: R6 |

**Resultado:** con las pruebas de la semana 6, 7 de los 12 errores pasaban sin que nada fallara. Con el borrador de la IA pasaban 6, aunque sus 33 pruebas estaban en verde. Con las pruebas de esta semana, al principio se escapaba uno (M10), y con la prueba P33 los 12 hacen fallar al menos una prueba.

## 4. Datos de prueba

**Origen:** son datos inventados (sintéticos). Los propuso la IA y yo los revisé y ajusté a mano. Están en `tests/datos_sinteticos.py`. La función `crear_archivos_de_la_tienda()` entrega un diccionario nuevo cada vez, y la fixture `archivos_de_la_tienda` la llama en cada prueba. Así, si una prueba cambia un archivo, no daña los de las demás. Confirmo que no hay datos de personas reales: los nombres son inventados, las claves dicen «prueba», los teléfonos empiezan por 300 000 00 y no usé datos míos ni de mi familia.

**Contexto local:** son tres archivos de código de «Accesorios D'Huila», una tienda en línea inventada de accesorios para celulares en Neiva, hecha con Flask, como la de mi proyecto. Hay un archivo de configuración, uno de pedidos y uno de notificaciones, con barrios de Neiva y productos de la tienda.

**Casos difíciles incluidos:**

- Tildes y ñ: «Begoña Ñáñez Ortiz», «José Ángel», «Güiza», «Cándido Leguízamo», un correo con ñ y la variable `contraseña_bd`.
- Apóstrofo dentro de una cadena: «Accesorios D'Huila».
- Saltos de línea de Windows (`\r\n`) en `config.py`.
- Texto vacío: `CUPON = ""`.
- Triples comillas en varias líneas, una con secreto y otra sin.
- Cosas que parecen secretos y no lo son: el decorador `@app.route`, una URL con `?token=` y `matriz@pesos.T`.
- Un teléfono, que no se tapa porque la HU-04 solo habla de claves y correos.

El resultado esperado de cada archivo lo escribí a mano en la prueba, antes de correrla, y coincidió.
