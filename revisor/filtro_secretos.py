"""HU-04: tapar claves y correos antes de enviar el código a la IA."""
import re

MARCA_CLAVE = "<API_KEY>"
MARCA_CORREO = "<CORREO>"
ERROR_NO_ES_TEXTO = "El código debe ser texto (str)"

# Palabras que, dentro del nombre de una variable o llave, indican que su valor
# es secreto.
PALABRAS_DE_SECRETO = {
    "clave", "key", "apikey", "secret", "token", "password", "contrasena",
    "contraseña",
}

# Contenido de una cadena de una línea: cualquier carácter menos la comilla que la
# abrió, y las secuencias escapadas como \" cuentan como parte del valor.
VALOR = r"(?:\\.|(?!(?P=q))[^\\\n])+"

# Anotación de tipo opcional entre el nombre y el "=": TOKEN: str = "x" o
# clave: str | None = "x". Lo que va entre corchetes tiene un largo máximo para
# que una línea larga sin "]" no vuelva a hacer lento el filtro (como en H-05).
TIPO = r"[\w.]+(?:\[[^\]\n]{0,80}\])?"
ANOTACION = rf"(?:\s*:\s*{TIPO}(?:\s*\|\s*{TIPO})*)?"

# Inicio de una asignación o argumento: CLAVE = "x", password="x",
# self.token = "x", TOKEN = b"x". La cadena puede tener prefijo (f, b, r, u o dos
# de ellos, como rb). El nombre debe empezar la línea o ir después de un espacio,
# "(", "," o ".", para no confundirlo con una palabra dentro de un texto, como en
# print("clave: " + x).
INICIO_DE_ASIGNACION = (
    r"(?m)(?P<antes>(?:^|(?<=[\s(,.]))(?P<nombre>[A-Za-z_]\w*)"
    + ANOTACION
    + r"\s*=\s*[rRbBuUfF]{0,2}"
)
# Asignación con comillas sencillas o dobles, en una sola línea.
ASIGNACION = re.compile(INICIO_DE_ASIGNACION + r"(?P<q>[\"']))" + VALOR + r"(?P=q)")
# Asignación con triples comillas, que puede ocupar varias líneas: CLAVE = """x""".
TRIPLES_COMILLAS = re.compile(
    INICIO_DE_ASIGNACION + r"(?P<q>\"\"\"|'''))(?s:.+?)(?P=q)"
)
# Llave de diccionario entre comillas: "api_key": "x".
LLAVE_DE_DICCIONARIO = re.compile(
    r"(?P<antes>(?P<q0>[\"'])(?P<nombre>[A-Za-z_]\w*)(?P=q0)\s*:\s*(?P<q>[\"']))"
    + VALOR
    + r"(?P=q)"
)
# El correo solo puede empezar donde no hay otra letra, número o punto justo antes.
# Sin esa condición, un texto largo sin arroba (por ejemplo un archivo minificado)
# se revisaba desde cada posición y tardaba casi medio minuto.
# Además, la última parte del dominio (.co, .com) debe tener al menos dos letras.
CORREO = re.compile(r"(?<![\w.+-])[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b")
# Separa un nombre en palabras por "_", por mayúsculas y por números:
# CLAVE_PASARELA, apiKey, token2. Las letras del español (tildes y ñ) cuentan
# como letras, para que "contraseña" no se parta en "contrase" y "a".
MAYUSCULA = "A-ZÁÉÍÓÚÜÑ"
MINUSCULA = "a-záéíóúüñ"
PALABRA_DEL_NOMBRE = re.compile(
    rf"[{MAYUSCULA}]?[{MINUSCULA}]+|[{MAYUSCULA}]+(?![{MINUSCULA}])|[0-9]+"
)


def es_nombre_de_secreto(nombre: str) -> bool:
    """Dice si un nombre de variable o de llave corresponde a una clave.

    Args:
        nombre: Nombre como aparece en el código, por ejemplo "CLAVE_PASARELA".

    Returns:
        True si alguna de sus palabras está en PALABRAS_DE_SECRETO. El nombre
        se separa por "_", por mayúsculas y por números, así que "token2" da
        True. "monkey" da False aunque contenga "key", porque es una sola palabra.
    """
    palabras = PALABRA_DEL_NOMBRE.findall(nombre)
    return any(palabra.lower() in PALABRAS_DE_SECRETO for palabra in palabras)


def _tapar_valor_si_es_secreto(coincidencia: re.Match) -> str:
    """Cambia el valor por MARCA_CLAVE si el nombre es de una clave.

    Si el nombre no es de una clave, devuelve el texto encontrado sin cambios.
    """
    if not es_nombre_de_secreto(coincidencia.group("nombre")):
        return coincidencia.group(0)
    return coincidencia.group("antes") + MARCA_CLAVE + coincidencia.group("q")


def tapar_secretos(codigo: str) -> str:
    """Devuelve el código con las claves y los correos tapados.

    Args:
        codigo: Texto de un archivo de Python del pull request.

    Returns:
        Un texto nuevo, igual al original salvo por los valores de clave,
        que quedan como "<API_KEY>" (con sus comillas), y los correos, que
        quedan como "<CORREO>". El valor se tapa completo aunque tenga prefijo
        (f"...", b"...", r"..."), triples comillas o comillas escapadas. Una
        clave partida en varias cadenas, como ("abc" "def"), no se tapa.

    Raises:
        TypeError: Si codigo no es str.

    Example:
        >>> tapar_secretos('CLAVE_PASARELA = "pk_prueba_51Hx"')
        'CLAVE_PASARELA = "<API_KEY>"'
    """
    if not isinstance(codigo, str):
        raise TypeError(ERROR_NO_ES_TEXTO)
    codigo = TRIPLES_COMILLAS.sub(_tapar_valor_si_es_secreto, codigo)
    codigo = ASIGNACION.sub(_tapar_valor_si_es_secreto, codigo)
    codigo = LLAVE_DE_DICCIONARIO.sub(_tapar_valor_si_es_secreto, codigo)
    return CORREO.sub(MARCA_CORREO, codigo)
