import re

PALABRAS_DE_SECRETO = {"clave", "key", "apikey", "secret", "token", "password", "contrasena"}


def es_nombre_de_secreto(nombre):
    palabras = re.findall(r"[A-Z]?[a-z0-9]+|[A-Z]+(?![a-z])", nombre)
    return any(p.lower() in PALABRAS_DE_SECRETO for p in palabras)


def tapar_secretos(codigo):
    if not isinstance(codigo, str):
        raise TypeError("El código debe ser texto (str)")

    def reemplazar(m):
        if es_nombre_de_secreto(m.group("nombre")):
            return m.group("antes") + m.group("q") + "<API_KEY>" + m.group("q")
        return m.group(0)

    codigo = re.sub(
        r"(?P<antes>(?P<nombre>[A-Za-z_]\w*)[\"']?\s*[:=]\s*)(?P<q>[\"'])(?P<valor>[^\"'\n]+)(?P=q)",
        reemplazar,
        codigo,
    )
    codigo = re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "<CORREO>", codigo)
    return codigo
