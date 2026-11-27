# Segunda revisión con IA (semana 6)

Respuesta del asistente (Claude) al prompt de revisión de la entrada 9 de la bitácora,
sobre `revisor/filtro_secretos.py` del commit `064444c`. Se copia tal cual; la verificación
de cada punto está en la sección 3 de `revision_seguridad.md`.

## Problemas que estoy seguro de que existen

| # | Línea | Problema | Criterio | Severidad | Corrección sugerida |
|---|---|---|---|---|---|
| 1 | 23 (PALABRA_DEL_NOMBRE) | Un nombre con números, como `token2` o `clave1`, queda como una sola palabra y no se reconoce como clave, así que su valor no se tapa. | Secretos | Alta | Separar también los dígitos del resto del nombre. |
| 2 | 14-16 (ASIGNACION) | Un valor con prefijo, como `f"..."`, `b"..."` o `r"..."`, no se tapa, porque después del `=` se espera una comilla y aparece una letra. | Secretos | Alta | Aceptar un prefijo de cadena opcional antes de la comilla. |
| 3 | 14-16 (ASIGNACION) | Un valor entre triples comillas (`"""abc"""`) no se tapa, porque el patrón exige al menos un carácter que no sea comilla justo después de la primera. | Secretos | Alta | Tratar aparte las triples comillas. |

## Sospechas que tendrías que comprobar

| # | Línea | Sospecha | Criterio | Severidad | Qué comprobar |
|---|---|---|---|---|---|
| 4 | 14-20 | Una comilla escapada dentro del valor (`"ab\"cd"`) podría cortar el valor y dejar ver una parte de la clave. | Secretos | Media | Probar con una clave que tenga `\"`. |
| 5 | 21 (CORREO) | El patrón del correo podría tardar mucho con textos muy largos (ReDoS). | Disponibilidad | Media | Medir el tiempo con un texto de 100.000 caracteres sin arroba. |
| 6 | 21 (CORREO) | Una multiplicación de matrices escrita sin espacios, como `a@b.T`, podría tomarse como correo y dañar el código. | Corrección | Baja | Probar `c = a@b.T`. |
| 7 | 14-16 | Un valor entre paréntesis o partido en varias cadenas (`CLAVE = ("abc" "def")`) podría no taparse. | Secretos | Media | Probar ese caso. |
| 8 | 47-69 | `tapar_secretos` recibe todo el archivo; si el archivo es enorme, se procesa entero en memoria. | Rendimiento | Baja | Revisar el tamaño de los archivos de un pull request. |
