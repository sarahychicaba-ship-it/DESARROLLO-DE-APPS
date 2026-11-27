"""Pruebas de la semana 7: particiones, valores límite y tablas de decisión.

Cada fila lleva un comentario con el código del caso en registro_pruebas.md
(P = partición, L = límite, R = fila de una tabla de decisión, C = comando).
Cada resultado esperado sale de la regla (el contrato de la HU-04), no de
correr el código.
"""
import pytest

from revisor.cli import main
from revisor.filtro_secretos import es_nombre_de_secreto, tapar_secretos

# ---------------------------------------------------------------------------
# Regla 1: es_nombre_de_secreto
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "nombre, esperado",
    [
        ("clave", True),  # P1 cada palabra de la lista
        ("key", True),  # P1
        ("apikey", True),  # P1
        ("secret", True),  # P1
        ("token", True),  # P1
        ("password", True),  # P1
        ("contrasena", True),  # P1
        ("contraseña", True),  # P2 la misma palabra con ñ (defecto D-01)
        ("CLAVE_PASARELA", True),  # P3 mayúsculas y guion bajo
        ("apiKey", True),  # P4 separación por mayúscula
        ("APIKey", True),  # P4 sigla seguida de palabra
        ("token2", True),  # P5 separación por número
        ("2fa_token", True),  # P5 número al principio
        ("tokenId", True),  # P6 se tapa de más a propósito (ver ambigüedades)
        ("monkey", False),  # P7 la palabra está dentro de otra
        ("keyboard", False),  # P7
        ("NOMBRE_TIENDA", False),  # P8 ninguna palabra de la lista
        ("", False),  # L1 nombre vacío
        ("_", False),  # L2 solo un guion bajo
        ("123", False),  # L3 solo números
    ],
)
def test_es_nombre_de_secreto(nombre, esperado):
    assert es_nombre_de_secreto(nombre) is esperado


# ---------------------------------------------------------------------------
# Regla 2: tapar_secretos con una asignación, un argumento o un diccionario
# ---------------------------------------------------------------------------

# Tabla de decisión. C1: ¿el nombre es de clave? C2: ¿hay un valor escrito
# entre comillas y no está vacío? C3: ¿el nombre está en un lugar permitido
# (inicio de línea o después de espacio, "(", "," o ".")?


@pytest.mark.parametrize(
    "codigo, esperado",
    [
        ('nombre = "Ana"', 'nombre = "Ana"'),  # R1 C1 no
        ('CLAVE = ""', 'CLAVE = ""'),  # R2 C1 sí, C2 no (valor vacío)
        ("TOKEN = obtener_token()", "TOKEN = obtener_token()"),  # R2 sin comillas
        ('url = "?token=" + "abc"', 'url = "?token=" + "abc"'),  # R3 C3 no
        ('CLAVE = "abc"', 'CLAVE = "<API_KEY>"'),  # R4 todo sí
    ],
)
def test_tabla_de_decision_de_la_asignacion(codigo, esperado):
    assert tapar_secretos(codigo) == esperado


@pytest.mark.parametrize(
    "codigo, esperado",
    [
        ('TOKEN = "a"', 'TOKEN = "<API_KEY>"'),  # P9 al inicio de la línea
        ('\ttoken = "a"', '\ttoken = "<API_KEY>"'),  # P10 después de tabulación
        ('f(token="a")', 'f(token="<API_KEY>")'),  # P11 después de "("
        ('f(x="1",token="a")', 'f(x="1",token="<API_KEY>")'),  # P12 "," sin espacio
        ('self.token = "a"', 'self.token = "<API_KEY>"'),  # P13 después de "."
    ],
)
def test_tapa_el_nombre_en_cada_lugar_permitido(codigo, esperado):
    assert tapar_secretos(codigo) == esperado


@pytest.mark.parametrize(
    "codigo, esperado",
    [
        ("CLAVE = 'abc'", "CLAVE = '<API_KEY>'"),  # P14 comillas simples
        ('CLAVE="abc"', 'CLAVE="<API_KEY>"'),  # P15 sin espacios
        ('CLAVE   =   "abc"', 'CLAVE   =   "<API_KEY>"'),  # P15 muchos espacios
        ('CLAVE = rb"abc"', 'CLAVE = rb"<API_KEY>"'),  # P16 prefijo de dos letras
        ('CLAVE = U"abc"', 'CLAVE = U"<API_KEY>"'),  # P16 prefijo en mayúscula
        ('TOKEN: str = "abc"', 'TOKEN: str = "<API_KEY>"'),  # P17 anotación (D-02)
        ('d = {"token": \'abc\'}', 'd = {"token": \'<API_KEY>\'}'),  # P18 mezcla
        ('dict(token="abc")', 'dict(token="<API_KEY>")'),  # P19 dict con argumento
        ('d = {"token" : "abc"}', 'd = {"token" : "<API_KEY>"}'),  # P33 espacio (M10)
    ],
)
def test_tapa_cada_forma_de_escribir_la_clave(codigo, esperado):
    assert tapar_secretos(codigo) == esperado


@pytest.mark.parametrize(
    "codigo, esperado",
    [
        ('CLAVE = "x"', 'CLAVE = "<API_KEY>"'),  # L4 el valor más corto: 1 carácter
        ('CLAVE = "abc', 'CLAVE = "abc'),  # L5 cadena sin cerrar: no hay valor
        ('CLAVE == "abc"', 'CLAVE == "abc"'),  # P20 comparación, no asignación
    ],
)
def test_limites_del_valor(codigo, esperado):
    assert tapar_secretos(codigo) == esperado


# ---------------------------------------------------------------------------
# Regla 3: tapar_secretos con correos
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "codigo, esperado",
    [
        ("ana@smartfix.co", "<CORREO>"),  # P21 correo simple, al inicio y al final
        ("ana.maria+pedidos@tienda.com.co", "<CORREO>"),  # P22 con "+" y puntos
        ("luis@mi-tienda.co", "<CORREO>"),  # P23 guion en el dominio
        ("begoña@correo.co", "<CORREO>"),  # P24 con ñ
        ("ANA@SMARTFIX.CO", "<CORREO>"),  # P25 en mayúsculas
        ('"ana@tienda.co"', '"<CORREO>"'),  # P26 entre comillas
        ("Escríbanos:ana@tienda.co", "Escríbanos:<CORREO>"),  # P27 pegado a ":"
        ("x@y.co", "<CORREO>"),  # L6 dominio final de 2 letras: sí es correo
        ("x@y.c", "x@y.c"),  # L7 dominio final de 1 letra: no es correo
        ("x@y.c0", "x@y.c0"),  # L8 el dominio final tiene un número
        ('@app.route("/pedidos")', '@app.route("/pedidos")'),  # P28 decorador
        ("ana@tienda", "ana@tienda"),  # P29 sin punto en el dominio
        ("@tienda.co", "@tienda.co"),  # P30 sin nada antes de la arroba
    ],
)
def test_correos(codigo, esperado):
    assert tapar_secretos(codigo) == esperado


@pytest.mark.parametrize(
    "valor",
    [
        ["CLAVE = 'x'"],  # P31 una lista de líneas en vez de texto
        3.5,  # P32 un número decimal
    ],
)
def test_lanza_type_error_con_su_mensaje_si_no_recibe_texto(valor):
    with pytest.raises(TypeError, match=r"^El código debe ser texto \(str\)$"):
        tapar_secretos(valor)


# ---------------------------------------------------------------------------
# Regla 4: el comando python -m revisor
# ---------------------------------------------------------------------------

# Tabla de decisión. C1: ¿llegó exactamente un argumento? C2: ¿es un archivo?
# C3: ¿está guardado en UTF-8?


def test_c1_con_dos_archivos_explica_el_uso_y_termina_en_2(tmp_path, capsys):
    archivo = tmp_path / "a.py"
    archivo.write_text("x = 1\n", encoding="utf-8")
    assert main([str(archivo), str(archivo)]) == 2  # R5 C1 no
    captura = capsys.readouterr()
    assert captura.out == ""
    assert "Uso: python -m revisor" in captura.err


def test_c2_con_una_carpeta_avisa_y_termina_en_1(tmp_path, capsys):
    assert main([str(tmp_path)]) == 1  # R6 C1 sí, C2 no
    assert "No se encontró el archivo" in capsys.readouterr().err


def test_c3_un_archivo_vacio_no_muestra_nada(tmp_path, capsys):
    archivo = tmp_path / "vacio.py"
    archivo.write_text("", encoding="utf-8")
    assert main([str(archivo)]) == 0  # R8 todo sí, L9 archivo vacío
    assert capsys.readouterr().out == ""


# R7 (C3 no: archivo que no está en UTF-8) está en test_cli.py, con el defecto D-03.

# ---------------------------------------------------------------------------
# Datos sintéticos de la tienda (fixture archivos_de_la_tienda)
# ---------------------------------------------------------------------------

# Resultado esperado escrito a mano a partir de la regla.
CONFIG_TAPADO = (
    "# Configuración de «Accesorios D'Huila», Neiva\r\n"
    'CLAVE_PASARELA = "<API_KEY>"\r\n'
    'TOKEN_ENVIOS: str = "<API_KEY>"\r\n'
    'contraseña_bd = "<API_KEY>"\r\n'
    "NOMBRE_TIENDA = \"Accesorios D'Huila\"\r\n"
    'CORREO_SOPORTE = "<CORREO>"\r\n'
    'CUPON = ""\r\n'
)
PEDIDOS_TAPADO = (
    "from flask import Flask\n"
    "\n"
    "app = Flask(__name__)\n"
    "\n"
    "\n"
    '@app.route("/pedidos")\n'
    "def pedidos():\n"
    "    cliente = {\n"
    '        "nombre": "Begoña Ñáñez Ortiz",\n'
    '        "correo": "<CORREO>",\n'
    '        "telefono": "300 000 0001",\n'
    '        "barrio": "Cándido Leguízamo",\n'
    "    }\n"
    '    return enviar_factura(cliente["correo"], api_key="<API_KEY>")\n'
)
NOTIFICACIONES_TAPADO = (
    'MENSAJE = """Hola, José Ángel:\n'
    'tu funda «Güiza» va en camino."""\n'
    "TOKEN_SMS = '''<API_KEY>'''\n"
    'destinos = ["<CORREO>", "<CORREO>"]\n'
    'url = "https://api.tienda.co/v1?token=" + token_actual\n'
    "pesos = matriz@pesos.T\n"
)


@pytest.mark.parametrize(
    "archivo, esperado",
    [
        ("config.py", CONFIG_TAPADO),  # saltos de línea de Windows, ñ, apóstrofo
        ("pedidos.py", PEDIDOS_TAPADO),  # Flask, diccionario, tildes, correo con ñ
        ("notificaciones.py", NOTIFICACIONES_TAPADO),  # triples comillas, URL, @
    ],
)
def test_tapa_los_secretos_de_cada_archivo_de_la_tienda(
    archivos_de_la_tienda, archivo, esperado
):
    assert tapar_secretos(archivos_de_la_tienda[archivo]) == esperado


def test_el_comando_muestra_el_archivo_de_la_tienda_tapado(
    archivos_de_la_tienda, tmp_path, capsys
):
    archivo = tmp_path / "pedidos.py"
    archivo.write_text(archivos_de_la_tienda["pedidos.py"], encoding="utf-8")
    assert main([str(archivo)]) == 0
    assert capsys.readouterr().out == PEDIDOS_TAPADO
