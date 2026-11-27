# Informe final del proyecto integrador

**Proyecto:** Revisor de seguridad con IA para los cambios de código de una tienda en línea  
**Estudiante:** Sarahy Tatiana Chica  
**Repositorio:** se publica en GitHub con el nombre revisor-seguridad-ia  
**Fecha:** 2026-11-27

Seminario Inteligencia Artificial Aplicada al Ciclo de Vida del Software. Fundación Escuela Tecnológica de Neiva Jesús Oviedo Pérez (FET).

## 1. Resumen

Una tienda en línea pequeña sube cambios de código sin que nadie revise si tienen fallas de seguridad, y los errores se descubren tarde. Por ejemplo, un inicio de sesión que deja entrar sin contraseña o una clave que queda un mes a la vista en un repositorio público. Mi proyecto propone un revisor que, en cada pull request, envía el código a una IA para que busque esas fallas. Antes de enviarlo, un filtro tapa las claves y los correos de los clientes para que no salgan de la tienda. Usé IA (Claude, y ChatGPT en el laboratorio de la semana 1) en cada fase del seminario: para definir el problema, levantar requisitos, diseñar, programar y probar. Lo construido es ese filtro, la HU-04, con un comando para usarlo en la terminal. Tiene 95 pruebas, ruff con reglas de seguridad y 100 % de cobertura en su lógica. La verificación mostró que la IA se equivoca de formas que no se ven leyendo: citas inventadas, un diseño que contradecía mis decisiones, código que dejaba pasar claves y pruebas que pasaban sin probar nada. Lo que más me ayudó a encontrar esos errores fueron programas y pruebas escritos por mí antes de confiar en la respuesta.

## 2. Problema y usuario

El problema lo tiene el equipo de desarrollo de una tienda en línea de accesorios para celulares, hecha en Python con Flask y SQLite. Son una líder técnica, tres desarrolladores y un practicante, y ninguno es experto en seguridad. Hoy los cambios se unen al proyecto sin una revisión de seguridad. Ya les pasó que una consulta armada con texto dejaba entrar sin contraseña (inyección SQL), que la clave de la pasarela de pago estuvo un mes en el repositorio público y que el practicante guardó contraseñas sin cifrar.

Lo que necesitan es una revisión automática en cada pull request, que explique cada falla en palabras sencillas y en la que la última palabra la tenga una persona. La cliente puso una condición para usar IA: «Eso no puede salir de aquí, ni a la IA ni a nadie», refiriéndose a las claves y a los datos de los clientes.

- Propuesta del módulo 1: S2_Propuesta.pdf (`docs/modulos/S2_Propuesta.pdf`)
- Entrevista y requisitos del módulo 2: S3_Requisitos.pdf (`docs/modulos/S3_Requisitos.pdf`). La transcripción está en el Anexo A de la bitácora de la semana 3 (`docs/modulos/S3_Bitacora_prompts.pdf`).

**Aclaración:** la tienda y la cliente, «Camila», son ficticias. La entrevista no se hizo con una persona real: la simulé con IA, y así quedó declarado en el documento de requisitos. Lo explico en la sección 6.

## 3. La IA en el ciclo de vida

| Módulo y fase | Qué hice con IA | Herra&shy;mienta | Evidencia (enlace) | Cómo verifiqué |
|---|---|---|---|---|
| 1. Funda&shy;mentos | Comparé dos asistentes con el mismo prompt (validar un correo en Python), armé un banco de 10 prompts evaluados y redacté la propuesta. | Claude y ChatGPT | Laboratorio (`docs/modulos/S1_Laboratorio_comparativo.pdf`), mapa conceptual (`docs/modulos/S1_Mapa_conceptual.pdf`), banco de prompts (`docs/modulos/S2_Banco_de_prompts.pdf`), propuesta (`docs/modulos/S2_Propuesta.pdf`) | Ejecuté el código de los dos asistentes y sus pruebas. En el banco, las 4 pruebas de la IA para `calcular_total` pasaban, pero mis 4 casos límite fallaron, porque con `float` redondeaba 0,595 a 0,59 y no rechazaba un descuento de 120 %. Con `Decimal` en el prompt pasaron las 8. |
| 2. Requi&shy;sitos | Guion de entrevista, cliente simulada, necesidades con cita textual, historias con escenarios, requisitos no funcionales (ISO/IEC 25010) y prioridades MoSCoW. | Claude | Requisitos (`docs/modulos/S3_Requisitos.pdf`), bitácora de prompts (`docs/modulos/S3_Bitacora_prompts.pdf`), programas de verificación (`docs/verificacion_S3/`) | Un programa busca cada cita, palabra por palabra, en la transcripción, y otro revisa el formato y la trazabilidad de las historias. Recalculé el porcentaje de Must: 4 de 8, el 50 %. Lo que la cliente no aclaró quedó como preguntas P-01 a P-06 (caso 1). |
| 3. Diseño | Alternativas, matriz ponderada, diagramas C4, ADR-001 y ADR-002, modelo de datos y llamadas a las API de GitHub y de Claude. | Claude | Documento de diseño (`docs/modulos/S4_Diseno.pdf`), borradores y programas (`docs/verificacion_S4/`) | Un programa revisa cada diagrama: que todo salga de un requisito y que cada flecha diga qué hace y con qué tecnología. Comparé cada borrador con el ADR y con las historias (caso 2). Recalculé la matriz: A = 146, B = 140, C = 137. |
| 4. Código | HU-04 con TDD: contrato, pruebas en rojo, implementación y refactor. Revisión de calidad y seguridad con ruff (reglas E, F, B y S), pip-audit, un agente en su propia rama y una segunda revisión con IA. | Claude (chat y agente) | Pruebas en rojo (commit b9ef58a), implementación (commit db1701c), contrato (`docs/contrato_hu04.md`), informe de seguridad (`revision_seguridad.md`), respuesta de la IA (`docs/revision_ia_semana6.md`) | Escribí las pruebas antes del código, y una de ellas atrapó el primer error de la IA (caso 3). Comprobé cada hallazgo de la revisión ejecutando el código: 7 de 8 eran reales y 1 era falso positivo. Leí el diff del agente antes de integrarlo (caso 4). |
| 5. Pruebas | Tabla de casos con particiones, valores límite y tablas de decisión. La IA escribió un borrador de 33 pruebas que revisé, propuso los datos sintéticos y sembró errores a propósito. | Claude (chat y agente) | `registro_pruebas.md`, test_reglas_semana7.py (`tests/test_reglas_semana7.py`), borrador de la IA (`docs/borrador_ia/test_reglas_semana7.py`), commit (commit c012153) | Saqué cada resultado esperado del contrato, no del código, y así aparecieron 3 defectos. Sembré 12 errores: con el borrador de la IA se escapaban 6 y con mis pruebas, ninguno (caso 5). |

El módulo 6 (despliegue y operación) no hace parte de esta entrega, por indicación del docente.

## 4. Verificación: lo que la IA hizo mal y cómo lo encontré

### Caso 1: citas que no estaban en la entrevista y un requisito sacado de media frase

- **Fase:** requisitos (semana 3).
- **Qué propuso la IA:** con la transcripción de la entrevista, una tabla de 14 necesidades, cada una con una cita «textual» de la cliente.
- **Qué estaba mal:** dos citas no eran textuales. Por ejemplo, N-11 decía «No podemos pagar más de cien mil pesos al mes», y en la entrevista la cliente dijo «No podemos pagar más de unos cien mil pesos al mes por esto». Además, N-13 («bloquear automáticamente los cambios peligrosos») salía de media frase de una respuesta en la que la cliente dijo las dos cosas: «que no deje unir el cambio» y «tampoco quiero que nada bloquee el trabajo». La IA convirtió una duda en un requisito. N-14 repetía a N-06.
- **Cómo lo detecté:** con el programa `verificar_citas.py`, que busca cada cita tal cual en la transcripción. Con el borrador de la IA dice «Citas que no aparecen tal cual: 2». Leyendo, las dos se veían bien.
- **Qué hice:** cambié las citas por las frases reales (el programa quedó en 0), pasé N-13 a la pregunta pendiente P-01 y uní N-14 con N-06. Quedaron 12 necesidades. Está en el prompt 3 de la bitácora de la semana 3 (`docs/modulos/S3_Bitacora_prompts.pdf`), y los programas, con el borrador y la versión corregida, en `docs/verificacion_S3/` (commit a920b76).

### Caso 2: un diseño que contradecía mis propias decisiones

- **Fase:** diseño (semana 4).
- **Qué propuso la IA:** el diagrama de contenedores C4 de la alternativa elegida y las llamadas a la API de GitHub.
- **Qué estaba mal:** el diagrama tenía una base de datos PostgreSQL propia, cuando la decisión era no tener servidor. También enviaba «el diff completo» a la IA, que es justo lo que prohíben la HU-04 y el RNF-02, y le faltaba el filtro de secretos. En la API, una llamada aprobaba el pull request sola cuando no había hallazgos (`"event": "APPROVE"`). Eso contradice la frase de la cliente «la última palabra la tiene una persona, no la máquina».
- **Cómo lo detecté:** con `revisar_diagrama.py`, que encontró 12 problemas en el borrador, entre ellos «Envía el código completo a la IA: contradice HU-04 y RNF-02». También comparé a mano cada contenedor y cada llamada con el ADR-001 y con las historias.
- **Qué hice:** quité la base de datos y escribí el ADR-002 (los resultados se guardan en comentarios de GitHub). Agregué el contenedor «Filtro de secretos» antes del revisor, quité la aprobación automática y agregué la llamada para descartar un hallazgo (HU-07). Está en la sección 7 del documento de diseño (`docs/modulos/S4_Diseno.pdf`), y los borradores con sus programas, en `docs/verificacion_S4/`.

### Caso 3: el filtro dejaba pasar claves y dañaba el código

- **Fase:** código (semana 5).
- **Qué propuso la IA:** la función `tapar_secretos`, con una expresión regular para los correos y otra para `nombre = "valor"` cuando el nombre contiene «key», «token» o «clave».
- **Qué estaba mal:** solo buscaba el `=`, así que una clave dentro de un diccionario, como `{'Api_Key': 'abc123'}`, llegaba completa a la IA. Además tapaba `monkey = "banano"`, porque «monkey» contiene «key», y se comía el punto final después de un correo. Y la corrección que propuso para el diccionario convertía `print("clave: " + x, "fin")` en `print("clave: "<API_KEY>"fin")`, un código dañado.
- **Cómo lo detecté:** la prueba del diccionario, que escribí antes del código, falló (10 en verde y 1 en rojo). Los otros tres errores los encontré probando a mano casos tramposos, y a cada uno le escribí primero su prueba y la vi fallar (d062b0c y fb01acc).
- **Qué hice:** separé la regla en dos, una para asignaciones y argumentos y otra para llaves de diccionario, y el nombre ahora se parte en palabras completas. Pasaron las 15 pruebas sin cambiar ninguna (commit db1701c, entradas 2 a 4 de la bitácora (`bitacora_ia.md`)).

### Caso 4: el agente escondió los avisos y la IA subestimó el problema más grave

- **Fase:** código, revisión de calidad y seguridad (semana 6).
- **Qué propuso la IA:** un agente configuró ruff en su propia rama y reportó «sin avisos». Después, una segunda revisión con IA dio 8 hallazgos, 3 seguros y 5 sospechas.
- **Qué estaba mal:** el agente había subido el largo de línea de 88 a 100, así que los avisos desaparecieron sin corregir nada. En la revisión, la IA puso como simple «sospecha» de severidad media que el patrón de los correos podía ser lento. Al medirlo, un texto de 100.000 caracteres sin arroba tardaba 28,7 segundos, y el tiempo crecía al cuadrado (ReDoS), así que bastaba un archivo minificado para trabar el revisor. Tampoco vio que faltaba el `.env.example`, porque solo le pasé un archivo. Uno de sus 8 hallazgos era falso positivo.
- **Cómo lo detecté:** leí el diff del agente antes de integrarlo y vi el `line-length = 100`. Comprobé cada hallazgo de la IA ejecutando el código: medí el tiempo con 10.000, 40.000 y 100.000 caracteres, y probé `CLAVE = "ab\"cd"`, que salía como `"<API_KEY>"cd"`, con parte de la clave a la vista. El `.env.example` faltante lo encontré con la lista de revisión de la semana.
- **Qué hice:** volví el largo a 88 y partí las líneas (96631ad). Corregí cada hallazgo real en su propio commit y con una prueba de abuso, por ejemplo el ReDoS (cf856aa) y las comillas escapadas (f8eef2f). Agregué el `.env.example` (9818d56). Todo está en `revision_seguridad.md`.

### Caso 5: 33 pruebas en verde que dejaban pasar la mitad de los errores

- **Fase:** pruebas (semana 7).
- **Qué propuso la IA:** un borrador de 33 pruebas en pytest a partir de mi tabla de casos. Todas pasaban.
- **Qué estaba mal:** la prueba principal revisaba solo que apareciera la marca (`assert "<API_KEY>" in resultado`), así que no se daba cuenta si la clave quedaba a medias o si se perdía una comilla. Otra probaba la expresión regular por dentro y no la regla. Otra dejaba fija una falla: decía que `api_keys` no es una clave. Varias no revisaban el mensaje del error, y una estaba repetida.
- **Cómo lo detecté:** sembré 12 errores en el código, uno a la vez. Con el borrador, 6 de los 12 pasaban sin que nada fallara, entre ellos «perder la comilla de cierre al tapar». Además, al sacar del contrato el resultado esperado de cada caso aparecieron 3 defectos reales que ninguna prueba veía: `contraseña` con ñ no se tapaba, `TOKEN: str = "abc"` tampoco, y un archivo guardado en latin-1 hacía caer el comando.
- **Qué hice:** corregí 5 pruebas para que comparen el texto completo, descarté 4 y agregué los casos que faltaban (c012153). Corregí los 3 defectos, cada uno con su prueba en rojo primero (7ba56a9, fed90ae y 8e54bbe). Con mis pruebas se escapaba un error, y con la prueba P33 ahora los 12 hacen fallar al menos una (5612ef9, `registro_pruebas.md`).

## 5. Estado final del sistema

- **Arquitectura:** según el ADR-001, el revisor corre en GitHub Actions cada vez que se abre un pull request. Un script en Python toma el cambio, lo pasa por el filtro de secretos y lo envía a la API de Claude con el prompt de revisión. El resultado vuelve como un comentario en el pull request. No hay servidor ni base de datos propia (ADR-002). Está en el documento de diseño (`docs/modulos/S4_Diseno.pdf`), secciones 3 y 4. Lo construido es el filtro, en `revisor/filtro_secretos.py`, y un comando para usarlo en la terminal, `revisor/cli.py`: `python -m revisor demo/pagos.py` muestra el texto que le llegaría a la IA.
- **Funcionalidades terminadas:** de las 4 historias Must está terminada 1, con un escenario pendiente.

  | Historia Must | Estado |
  |---|---|
  | HU-04 Tapar las claves y los correos antes de enviar el código a la IA | Terminada en el escenario 1: tapa claves y correos, con contrato, TDD, revisión de seguridad y pruebas por reglas. Falta el escenario 2 (no enviar archivos como `tienda_prueba.db`). |
  | HU-01 Revisar cada pull request cuando se abre | Pendiente (diseñada: GitHub Actions y el comentario en el pull request) |
  | HU-02 Encontrar consultas armadas con texto (inyección SQL) | Pendiente (diseñada: la hace la IA con el prompt de revisión) |
  | HU-03 Encontrar claves escritas en el código | Pendiente. El filtro ya reconoce las claves, pero no avisa: solo las tapa. |

- **Pruebas:** 95 pruebas automáticas en pytest. Son 15 de la semana 5 y 12 de la semana 6, en `test_filtro_secretos.py` (`tests/test_filtro_secretos.py`), `test_cli.py` (`tests/test_cli.py`) y `test_configuracion.py` (`tests/test_configuracion.py`); 64 de la semana 7, en `test_reglas_semana7.py` (`tests/test_reglas_semana7.py`); y 4 de los defectos que encontré esa semana. La cobertura de la lógica (`filtro_secretos.py` y `cli.py`) es del 100 % en líneas y en ramas, medida con pytest-cov. `ruff check .` termina sin avisos y pip-audit no encuentra vulnerabilidades.
- **Pendientes:** la revisión con IA en GitHub Actions (HU-01 a HU-03), que es el centro de la propuesta, no se alcanzó a construir. Por lo mismo, tampoco se midió la meta del RNF-03: encontrar al menos 8 de 10 funciones con fallas y marcar máximo 2 de 10 sin fallas. Fue una decisión: preferí terminar bien la pieza sin la cual no se puede usar la IA, que es el filtro, antes que tener varias a medias. Al filtro le faltan las claves partidas en varias cadenas (H-07, con `tokenize` o detect-secrets) y el escenario 2 de la HU-04. Para la cliente quedan las preguntas P-01 a P-06 de los requisitos, y las de la semana 7: si los plurales como `API_KEYS` cuentan como clave, si se agregan palabras en español como «secreto» y si se tapan también los teléfonos y los nombres.

## 6. Reflexión ética y legal

| Principio | Decisión en mi proyecto | Evidencia |
|---|---|---|
| Datos personales (Ley 1581 de 2012) | El correo de un cliente es un dato personal, y enviarlo a la IA es entregárselo a otra empresa, fuera del país, para algo que el cliente no autorizó. Por eso el sistema tapa los correos antes de enviar el código (HU-04, RNF-02), y el archivo `tienda_prueba.db`, que según la cliente tiene datos reales, no se envía (escenario 2 y P-06). En el proyecto solo usé datos sintéticos y no pegué datos reales en ningún chat. | filtro_secretos.py (`revisor/filtro_secretos.py`), datos_sinteticos.py (`tests/datos_sinteticos.py`), HU-04 y P-06 en los requisitos (`docs/modulos/S3_Requisitos.pdf`) |
| Sesgo | Las herramientas de seguridad suelen estar pensadas en inglés. La regla S105 de ruff marcó `TOKEN_ENVIOS` en mi archivo de demo, pero no `CLAVE_PASARELA` ni `contraseña_bd`. Un equipo que escribe en español queda menos protegido, por eso mi lista incluye «clave» y «contraseña» y la ñ cuenta como letra (D-01). Sigue faltando «secreto», que quedó como pregunta. En la revisión con IA, el riesgo es el contrario: demasiados avisos falsos hacen que el equipo deje de leerlos, por eso el RNF-03 limita los falsos positivos. | `demo/pagos.py` y `ruff check`, `registro_pruebas.md` (ambigüedades), RNF-03 |
| Transparencia | Registré el uso de IA en cada fase: el prompt, lo que acepté, corregí o rechacé y cómo lo verifiqué. Guardé tal cual las respuestas que revisé, como la revisión de seguridad y el borrador de pruebas. La entrevista quedó declarada como simulada con IA. | `bitacora_ia.md`, revision_ia_semana6.md (`docs/revision_ia_semana6.md`), borrador_ia (`docs/borrador_ia/`) |
| Responsabilidad | La IA revisa y sugiere, pero una persona decide. Quité del diseño la aprobación automática que propuso la IA (caso 2), y bloquear o solo avisar quedó como pregunta para la cliente (P-01). Cada hallazgo se puede descartar dejando el motivo (HU-07). En el proyecto, el agente trabajó en su propia rama y revisé su diff antes de integrarlo. | Documento de diseño (`docs/modulos/S4_Diseno.pdf`), entrada 8 de la bitácora (`bitacora_ia.md`) |
| Propiedad intelectual y política de uso | El proyecto tiene licencia MIT. Las dependencias tienen licencias compatibles: pytest y ruff son MIT y pip-audit es Apache-2.0. No copié código de terceros sin declararlo. En los prompts no puse claves ni datos reales, y declaro qué partes se hicieron con IA, como pide el seminario. | `LICENSE`, `requirements-dev.txt` |

El dilema más importante es el centro de mi proyecto: para que la IA revise el código, hay que mandárselo a una empresa externa, y en ese código puede haber claves y datos de clientes. Una opción era no usar IA y quedarse con herramientas de reglas, que no salen de la tienda, pero no explican en palabras sencillas ni encuentran bien las contraseñas sin cifrar, que es lo que la cliente pidió. La otra era enviar el código tal cual, que es lo que propuso el borrador del diseño, y eso rompe la condición de la cliente. La resolví con el filtro: el código sale, pero sin claves ni correos, los archivos con datos reales no se envían y la decisión final la toma una persona. El costo es que el filtro reduce el riesgo, no lo elimina. Las pruebas mostraron casos que todavía se escapan, como una clave partida en dos cadenas, y por eso están escritos como pendientes y no escondidos. Además, la entrevista fue simulada, así que antes de construir la revisión habría que validar los requisitos con un equipo real.

## 7. Aprendizajes

Antes del seminario escribía el código primero y lo probaba a mano al final, si me alcanzaba el tiempo. Ahora sé escribir primero el contrato de una función y sus pruebas, y después el código, con el ciclo rojo, verde y refactor. Sé diseñar casos con particiones, valores límite y tablas de decisión, y sembrar errores a propósito para saber si mis pruebas sirven. También sé configurar un linter con reglas de seguridad, revisar las dependencias y escribir un informe de seguridad con hallazgos verificados.

Lo que más me enseñó fue ver cómo se equivoca la IA, porque casi nunca se nota leyendo. En la semana 2, su código redondeaba mal con `float`. En la semana 3, dos citas «textuales» no lo eran y una duda de la cliente terminó convertida en requisito. En la semana 4 diseñó contra mis propias decisiones y quería aprobar los cambios sola. En la semana 5, el filtro dejaba pasar claves. En la semana 6, el agente escondió los avisos subiendo un límite, y la IA puso como sospecha un problema que trababa el revisor 29 segundos. En la semana 7, sus 33 pruebas en verde dejaban pasar la mitad de los errores. Todos los encontré ejecutando algo: un programa que busca citas, una prueba escrita antes, una medición de tiempo o un error sembrado. También tuve errores míos: la primera versión del filtro no tenía en cuenta la ñ, aunque el proyecto es para un equipo que escribe en español.

Con eso aprendí a usar mejor la IA. Funciona mucho mejor cuando le doy un rol, el contexto, la tarea exacta, el formato y las restricciones, y cuando programa contra pruebas que yo escribí antes, porque así sus errores salen en rojo. A una respuesta segura de la IA no hay que creerle a la primera. La uso como segundo revisor y no como el único, y siempre leo lo que cambió un agente, no solo lo que dice que hizo.

En lo que más confié de más fue en las semanas 3 y 4. Dejé que la IA hiciera mucho, incluso simular a la cliente, y en un documento no hay una prueba que falle y avise. Por eso tuve que escribir programas para revisarlos. Si empezara de nuevo, haría la entrevista con un equipo real, y construiría antes la revisión en GitHub Actions, aunque fuera sencilla, para medir el RNF-03 con las 20 funciones de prueba. La IA me ayudó a avanzar mucho más rápido, pero lo que me dijo cuándo podía confiar en ella fueron las pruebas.

## 8. Anexos

- Bitácora de uso de IA de las semanas 5 a 7 y de esta entrega: `bitacora_ia.md`. Las de las semanas 3 y 4 están dentro de sus documentos.
- Índice de documentos: `docs/LEEME.md`
  - Módulo 1: laboratorio (`docs/modulos/S1_Laboratorio_comparativo.pdf`), mapa conceptual (`docs/modulos/S1_Mapa_conceptual.pdf`), banco de prompts (`docs/modulos/S2_Banco_de_prompts.pdf`) y propuesta (`docs/modulos/S2_Propuesta.pdf`)
  - Módulo 2: requisitos (`docs/modulos/S3_Requisitos.pdf`), bitácora de prompts (`docs/modulos/S3_Bitacora_prompts.pdf`) y programas de verificación (`docs/verificacion_S3/`)
  - Módulo 3: documento de diseño (`docs/modulos/S4_Diseno.pdf`) y programas de verificación (`docs/verificacion_S4/`)
  - Módulo 4: README (`README.md`), contrato de la HU-04 (`docs/contrato_hu04.md`) y `revision_seguridad.md`
  - Módulo 5: `registro_pruebas.md`
