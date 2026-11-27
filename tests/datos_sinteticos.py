"""Datos de prueba inventados: tres archivos de una tienda de accesorios para celulares.

Ninguna clave, correo, nombre ni teléfono es real. Las claves llevan la palabra
"prueba" y los teléfonos empiezan por 300 000 00. La tienda «Accesorios D'Huila»
de Neiva también es inventada.
"""

# config.py viene con saltos de línea de Windows (\r\n), como lo guardaría el
# practicante de la tienda desde su computador.
CONFIG = (
    "# Configuración de «Accesorios D'Huila», Neiva\r\n"
    'CLAVE_PASARELA = "pk_prueba_0000Neiva"\r\n'
    'TOKEN_ENVIOS: str = "tk_prueba_0000"\r\n'
    'contraseña_bd = "prueba-ñandú-2026"\r\n'
    "NOMBRE_TIENDA = \"Accesorios D'Huila\"\r\n"
    'CORREO_SOPORTE = "soporte@accesoriosdhuila.co"\r\n'
    'CUPON = ""\r\n'
)

PEDIDOS = (
    "from flask import Flask\n"
    "\n"
    "app = Flask(__name__)\n"
    "\n"
    "\n"
    '@app.route("/pedidos")\n'
    "def pedidos():\n"
    "    cliente = {\n"
    '        "nombre": "Begoña Ñáñez Ortiz",\n'
    '        "correo": "begoña.ñáñez@correo.com.co",\n'
    '        "telefono": "300 000 0001",\n'
    '        "barrio": "Cándido Leguízamo",\n'
    "    }\n"
    '    return enviar_factura(cliente["correo"], api_key="k_prueba_1")\n'
)

NOTIFICACIONES = (
    'MENSAJE = """Hola, José Ángel:\n'
    'tu funda «Güiza» va en camino."""\n'
    "TOKEN_SMS = '''sms_prueba\n"
    "0000'''\n"
    'destinos = ["ana@tienda.co", "luis.r+envios@tienda.com.co"]\n'
    'url = "https://api.tienda.co/v1?token=" + token_actual\n'
    "pesos = matriz@pesos.T\n"
)


def crear_archivos_de_la_tienda() -> dict[str, str]:
    """Devuelve un diccionario nuevo cada vez: nombre del archivo y su texto.

    Al ser nuevo en cada llamada, si una prueba lo cambia no daña las demás.
    """
    return {
        "config.py": CONFIG,
        "pedidos.py": PEDIDOS,
        "notificaciones.py": NOTIFICACIONES,
    }
