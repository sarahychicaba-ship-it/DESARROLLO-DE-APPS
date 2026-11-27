# Informe de revisión de código y seguridad

Proyecto: Revisor de seguridad con IA (filtro de secretos, HU-04)
Estudiante: Sarahy Tatiana Chica
Fecha: 2026-11-27
Commit revisado: `064444c` (el último de la semana 5, antes de las correcciones)

## 1. Herramientas y criterios

- **Linter:** ruff 0.16.9 con las reglas E, F, B y S. Configuración en `pyproject.toml`, con el largo de línea normal de 88.
- **Auditoría de dependencias:** pip-audit 2.10.1 sobre `requirements-dev.txt`. Resultado: sin vulnerabilidades conocidas.
- **Lista de revisión:** la de la semana 6 (corrección y pruebas, diseño y legibilidad, seguridad).
- **Revisión con IA:** Claude (Anthropic) con el prompt de revisión de la semana (ver sección 3 y la entrada 9 de la bitácora).

### Puntos de seguridad revisados

| Punto | ¿Aplica? | Resultado |
|---|---|---|
| Inyección (consultas con parámetros) | No. El revisor no tiene base de datos ni arma consultas, y no ejecuta el código que recibe: solo lo lee como texto. | Sin hallazgos |
| Secretos (código, historial, .gitignore, .env.example) | Sí. Busqué claves en todo el historial con `git log -p` y revisé `.gitignore`. Además, el filtro mismo existe para tapar secretos. | Faltaba `.env.example` (H-08). El filtro dejaba pasar claves en varios casos (H-01 a H-04, H-07). |
| Contraseñas (scrypt, bcrypt o argon2 con sal) | No. El revisor no tiene usuarios y no guarda contraseñas. | Sin hallazgos |
| Control de acceso (rol verificado y prueba de abuso) | No. No hay inicio de sesión ni roles. Lo usa una sola persona en su computador, y en el diseño corre en GitHub Actions con los permisos del repositorio. | Sin hallazgos |
| Dependencias (existen, necesarias, versión fijada, pip-audit) | Sí. Solo pytest 9.1.1 para correr. Ruff y pip-audit van aparte, en `requirements-dev.txt`. Las tres tienen versión fijada y se instalaron bien en una carpeta limpia. | Sin vulnerabilidades según pip-audit |

## 2. Tabla de hallazgos

Las líneas son las de `revisor/filtro_secretos.py` en el commit revisado. Cada corrección tiene su prueba de abuso nueva. No se cambió ninguna prueba de la semana 5.

| Id | Archivo y línea | Problema | Categoría (OWASP o tipo) | Severidad | Corrección | Commit |
|---|---|---|---|---|---|---|
| H-01 | filtro_secretos.py:23 | `token2 = "abc123"` y `clave1` no se tapaban, porque el nombre con números no se separaba en palabras | Fuga de secretos (CWE-200) | Alta | Separar también los números del nombre, más la prueba con `token2` | `a230dbf` |
| H-02 | filtro_secretos.py:14-16 | Una clave con prefijo, como `f"..."`, `b"..."` o `r"..."`, no se tapaba | Fuga de secretos (CWE-200) | Alta | Aceptar hasta dos letras de prefijo antes de la comilla, más una prueba con los tres prefijos | `344ea3b` |
| H-03 | filtro_secretos.py:14-16 | Una clave entre triples comillas no se tapaba, aunque ocupara una sola línea | Fuga de secretos (CWE-200) | Alta | Patrón aparte para triples comillas, también de varias líneas, más su prueba | `5511537` |
| H-04 | filtro_secretos.py:14-20 | Con `CLAVE = "ab\"cd"` se tapaba solo `ab` y quedaba a la vista `cd` | Fuga de secretos (CWE-200) | Media | El valor ahora acepta comillas escapadas, más una prueba con asignación y diccionario | `f8eef2f` |
| H-05 | filtro_secretos.py:21 | Un texto de 100.000 caracteres sin arroba tardaba casi 29 segundos, y el tiempo crecía al cuadrado (ReDoS) | Denegación de servicio por regex (CWE-1333) | Media | El correo solo empieza donde antes no hay letra ni punto, más una prueba que exige menos de 1 segundo | `cf856aa` |
| H-06 | filtro_secretos.py:21 | `c = a@b.T` (multiplicación de matrices) se cambiaba por `c = <CORREO>` y dañaba el código | Error de lógica | Baja | El dominio debe terminar en dos letras o más, más pruebas con correos reales y falsos | `7768da1` |
| H-07 | filtro_secretos.py:14-16 | Una clave partida en varias cadenas o entre paréntesis, como `CLAVE = ("abc" "def")`, no se tapa | Fuga de secretos (CWE-200) | Media | Pendiente (sección 4) | — |
| H-08 | raíz del repositorio | No existía `.env.example`. Quien clone el proyecto no sabe qué variable necesita y puede pegar la clave en el código. | A05 Configuración insegura | Baja | `.env.example` con `ANTHROPIC_API_KEY` vacía, más pruebas de que no tiene valores y de que `.env` sigue ignorado | `9818d56` |
| H-09 | filtro_secretos.py y la prueba del diccionario | Líneas de más de 88 caracteres (E501) | Estilo | Baja | Partir las líneas. No se aceptó subir el límite a 100 (ver la bitácora). | `96631ad`, `b1edda6` |

**Severidad:** alta (permite acceder o cambiar datos sin permiso, o expone secretos), media (error probable o riesgo con condiciones), baja (estilo o mantenibilidad).

Aparte de las correcciones hubo dos commits más. El refactor `8cadfe4` puso una sola vez la parte del patrón que se repetía en las dos asignaciones. El commit `e3f6278` agregó el comando `python -m revisor` para que el README tenga cómo ejecutarlo. Al final quedaron 27 pruebas en verde y ruff sin avisos.

### Avisos del linter no corregidos

| Regla | Archivo y línea | Por qué se mantiene |
|---|---|---|
| S101 | tests/ (todos los `assert`) | `assert` es la forma normal de comprobar en pytest. Solo se desactiva en `tests/`, porque en el código que corre de verdad `python -O` quitaría los `assert`. |

## 3. Revisión con IA

**Prompt usado:** el de la entrada 9 de la bitácora. Le di el rol de revisor de seguridad, el contexto del filtro, los criterios de la semana y le pedí dos tablas aparte, una de problemas seguros y otra de sospechas, con línea y severidad. La respuesta está copiada tal cual en `docs/revision_ia_semana6.md`.

| Hallazgo de la IA | ¿Real o falso positivo? | Cómo lo verifiqué |
|---|---|---|
| 1. Nombres con números (seguro, alta) | Real (H-01) | `tapar_secretos('token2 = "abc123"')` devolvía la clave sin tapar |
| 2. Prefijos f, b, r (seguro, alta) | Real (H-02) | Probé `CLAVE = f"x"`, `b"x"` y `r"x"`: ninguno se tapaba |
| 3. Triples comillas (seguro, alta) | Real (H-03) | `CLAVE = """abc"""` quedaba igual |
| 4. Comillas escapadas (sospecha, media) | Real (H-04) | `CLAVE = "ab\"cd"` salió como `CLAVE = "<API_KEY>"cd"` |
| 5. ReDoS en el correo (sospecha, media) | Real (H-05) | Medí el tiempo: 10.000 caracteres tardaban 0,27 s, 40.000 tardaban 4,5 s y 100.000 tardaban 28,7 s. La prueba nueva usa 200.000, que antes tardaba casi dos minutos. Con una arroba tardaba 0,005 s. |
| 6. `a@b.T` tomado como correo (sospecha, baja) | Real (H-06) | `c = a@b.T` salió como `c = <CORREO>` |
| 7. Paréntesis o cadenas partidas (sospecha, media) | Real, pendiente (H-07) | `CLAVE = ("abc" "def")` quedaba igual |
| 8. Todo el archivo en memoria (sospecha, baja) | Falso positivo | Un archivo de 6,6 MB, mucho más grande que cualquier archivo de un pull request, se procesó en 0,72 s después de corregir H-05. Leer el archivo entero es lo que pide el contrato. |

Siete de los ocho hallazgos fueron reales. En lo que la IA falló fue en la severidad del ReDoS (5): lo puso como sospecha, y resultó ser el problema más fácil de provocar, porque basta con un archivo minificado.

**Lo que la IA no encontró:** que faltaba el `.env.example` (H-08). La IA solo miró `filtro_secretos.py`, y el problema estaba en los archivos del repositorio, no en el código. Lo encontré al seguir la lista de revisión punto por punto. Tampoco señaló nada del agente que configuró ruff: había subido el largo de línea a 100, y con eso los avisos desaparecían sin corregirse. Eso lo vi al revisar su diff.

## 4. Pendientes

| Pendiente | Por qué no se corrigió todavía | Plan |
|---|---|---|
| H-07: clave partida en varias cadenas o entre paréntesis | Con expresiones regulares no se puede seguir bien la estructura de Python (paréntesis anidados, cadenas que se unen) sin volver a abrir problemas como el ReDoS | Usar el analizador de Python (`tokenize`) o detect-secrets, como dice el diseño de la semana 4, con una prueba de abuso para `("abc" "def")` |
| No dejar pasar los archivos `.env` y `.db` (escenario 2 de la HU-04) | Es otra función: decidir qué archivos se envían | Siguiente incremento, con sus pruebas primero |

**Claves expuestas:** Ninguna. Las claves de las pruebas son inventadas (`pk_prueba_51Hx`), y la búsqueda en el historial con `git log -p` no encontró claves reales.
