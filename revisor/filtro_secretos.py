import re


def tapar_secretos(codigo):
    if not isinstance(codigo, str):
        raise TypeError("El código debe ser texto (str)")
    codigo = re.sub(
        r'(\w*(clave|key|secret|token|password|contrasena)\w*\s*=\s*)(["\'])(.+?)\3',
        r'\1\3<API_KEY>\3',
        codigo,
        flags=re.IGNORECASE,
    )
    codigo = re.sub(r'[\w.+-]+@[\w-]+\.[\w.-]+', '<CORREO>', codigo)
    return codigo
