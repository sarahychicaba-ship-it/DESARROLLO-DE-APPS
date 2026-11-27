# Informe de revisión de código y seguridad

Proyecto: Revisor de seguridad con IA (filtro de secretos, HU-04)
Estudiante: Sarahy Tatiana Chica
Fecha: 2026-11-27
Commit revisado: `064444c` (último de la semana 5, antes de las correcciones)

## 1. Herramientas y criterios

- **Linter:** ruff 0.16.9 con las reglas E, F, B y S. Configuración en `pyproject.toml`, con el largo de línea normal (88).
- **Auditoría de dependencias:** pip-audit 2.10.1. Resultado: sin vulnerabilidades conocidas.
- **Lista de revisión:** la de la semana 6 (corrección y pruebas, diseño y legibilidad, seguridad).
- **Revisión con IA:** Claude (Anthropic) con el prompt de revisión de la semana (sección 3).

### Puntos de seguridad revisados

| Punto | ¿Aplica? | Resultado |
|---|---|---|
| Inyección | No. No hay base de datos ni consultas, y el revisor no ejecuta el código que recibe: solo lo lee como texto. | Sin hallazgos |
| Secretos | Sí. Busqué claves en todo el historial con `git log -p` y revisé `.gitignore`. El filtro mismo existe para tapar secretos. | H-01 a H-04, H-07 y H-08 |
| Contraseñas | No. No hay usuarios ni se guardan contraseñas. | Sin hallazgos |
| Control de acceso | No. No hay inicio de sesión ni roles: lo usa una persona en su computador o GitHub Actions con los permisos del repositorio. | Sin hallazgos |
| Dependencias | Sí. pytest para correr; ruff y pip-audit aparte, en `requirements-dev.txt`. Las tres con versión fijada y probadas en una carpeta limpia. | Sin vulnerabilidades |

## 2. Tabla de hallazgos

Las líneas son de `revisor/filtro_secretos.py` en el commit revisado. Cada corrección tiene su prueba de abuso nueva, y no se modificó ninguna prueba de la semana 5.

| Id | Archivo y línea | Problema | Categoría | Severidad | Corrección | Commit |
|---|---|---|---|---|---|---|
| H-01 | filtro_secretos.py:23 | `token2` y `clave1` no se reconocían como clave | Fuga de secretos (CWE-200) | Alta | Separar también los números del nombre | `a230dbf` |
| H-02 | filtro_secretos.py:14-16 | Una clave con prefijo (`f"..."`, `b"..."`, `r"..."`) no se tapaba | Fuga de secretos (CWE-200) | Alta | Aceptar prefijo antes de la comilla | `344ea3b` |
| H-03 | filtro_secretos.py:14-16 | Una clave entre triples comillas no se tapaba | Fuga de secretos (CWE-200) | Alta | Patrón aparte para triples comillas | `5511537` |
| H-04 | filtro_secretos.py:14-20 | `CLAVE = "ab\"cd"` dejaba a la vista `cd` | Fuga de secretos (CWE-200) | Media | El valor acepta comillas escapadas | `f8eef2f` |
| H-05 | filtro_secretos.py:21 | 100.000 caracteres sin arroba tardaban casi 29 s (ReDoS) | Denegación de servicio (CWE-1333) | Media | El correo solo empieza donde antes no hay letra ni punto | `cf856aa` |
| H-06 | filtro_secretos.py:21 | `c = a@b.T` se volvía `c = <CORREO>` y dañaba el código | Error de lógica | Baja | El dominio debe terminar en 2 letras o más | `7768da1` |
| H-07 | filtro_secretos.py:14-16 | `CLAVE = ("abc" "def")` no se tapa | Fuga de secretos (CWE-200) | Media | Pendiente (sección 4) | — |
| H-08 | raíz del repositorio | Faltaba `.env.example`: quien clone no sabe qué variable usar y puede pegar la clave en el código | A05 Configuración insegura | Baja | `.env.example` sin valores y prueba que lo revisa | `9818d56` |
| H-09 | filtro_secretos.py y una prueba | Líneas de más de 88 caracteres (E501) | Estilo | Baja | Partir las líneas, sin subir el límite (bitácora, entrada 8) | `96631ad`, `b1edda6` |

**Severidad:** alta (permite acceder o cambiar datos sin permiso, o expone secretos), media (error probable o riesgo con condiciones), baja (estilo o mantenibilidad).

Además hubo un refactor (`8cadfe4`), que deja en un solo lugar el inicio que repetían las dos asignaciones, y un comando nuevo, `python -m revisor` (`e3f6278`). Al final: 27 pruebas en verde y ruff sin avisos.

### Avisos del linter no corregidos

| Regla | Archivo y línea | Por qué se mantiene |
|---|---|---|
| S101 | tests/ (los `assert`) | `assert` es la forma normal de comprobar en pytest. Solo se apaga en `tests/`; en el código real, `python -O` quitaría los `assert`. |

## 3. Revisión con IA

**Prompt usado:** está completo en la entrada 9 de la bitácora. Le pedí revisar con los criterios de la semana y separar en dos tablas los problemas seguros y las sospechas, con línea y severidad. La respuesta está tal cual en `docs/revision_ia_semana6.md`.

| Hallazgo de la IA | ¿Real o falso positivo? | Cómo lo verifiqué |
|---|---|---|
| 1. Nombres con números | Real (H-01) | `token2 = "abc123"` salía sin tapar |
| 2. Prefijos f, b, r | Real (H-02) | Probé los tres prefijos: ninguno se tapaba |
| 3. Triples comillas | Real (H-03) | `CLAVE = """abc"""` quedaba igual |
| 4. Comillas escapadas | Real (H-04) | Salió `CLAVE = "<API_KEY>"cd"` |
| 5. ReDoS en el correo | Real (H-05) | Medí: 10.000 caracteres, 0,27 s; 40.000, 4,5 s; 100.000, 28,7 s. El tiempo crecía al cuadrado. |
| 6. `a@b.T` como correo | Real (H-06) | Salió `c = <CORREO>` |
| 7. Cadenas partidas | Real, pendiente (H-07) | `CLAVE = ("abc" "def")` quedaba igual |
| 8. Todo el archivo en memoria | Falso positivo | Un archivo de 6,6 MB se procesó en 0,72 s, y ningún archivo de un pull request es así de grande |

Siete de los ocho hallazgos fueron reales. Donde la IA falló fue en la severidad del ReDoS: lo puso como sospecha, y era el más fácil de provocar, porque basta con un archivo minificado.

**Lo que la IA no encontró:** que faltaba el `.env.example` (H-08). Solo le pasé `filtro_secretos.py`, y el problema estaba en el repositorio, no en el código. Lo encontré siguiendo la lista de revisión.

## 4. Pendientes

| Pendiente | Por qué no se corrigió todavía | Plan |
|---|---|---|
| H-07: clave partida en varias cadenas o entre paréntesis | Con expresiones regulares no se puede seguir bien la estructura de Python sin volver a abrir problemas como el ReDoS | Usar `tokenize` de Python o detect-secrets, como dice el diseño de la semana 4, con su prueba de abuso |
| Dejar por fuera los archivos `.env` y `.db` (escenario 2 de la HU-04) | Es otra función: decidir qué archivos se envían | Siguiente incremento, con las pruebas primero |

**Claves expuestas:** Ninguna. Las claves de las pruebas son inventadas (`pk_prueba_51Hx`), y la búsqueda en el historial no encontró claves reales.
