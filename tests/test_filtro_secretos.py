"""Pruebas de la HU-04: tapar claves y correos antes de enviar el código a la IA.

Se escribieron antes del código, a partir del contrato del README.
Todas las claves y los correos de estas pruebas son inventados.
"""
import time

import pytest

from revisor.filtro_secretos import tapar_secretos


# Casos normales

def test_tapa_un_correo_de_cliente():
    codigo = 'enviar_factura("cliente.prueba@correo.com")'
    assert tapar_secretos(codigo) == 'enviar_factura("<CORREO>")'


def test_tapa_el_valor_de_una_clave_asignada_en_el_codigo():
    codigo = 'CLAVE_PASARELA = "pk_prueba_51Hx"'
    assert tapar_secretos(codigo) == 'CLAVE_PASARELA = "<API_KEY>"'


def test_tapa_clave_y_correo_del_escenario_de_la_hu04():
    codigo = (
        'CLAVE_PASARELA = "pk_prueba_51Hx"\n'
        'ADMIN = "cliente.prueba@correo.com"\n'
    )
    assert tapar_secretos(codigo) == (
        'CLAVE_PASARELA = "<API_KEY>"\n'
        'ADMIN = "<CORREO>"\n'
    )


# Casos límite

def test_codigo_vacio_devuelve_texto_vacio():
    assert tapar_secretos("") == ""


def test_codigo_sin_secretos_queda_igual():
    codigo = "def total(precio, cantidad):\n    return precio * cantidad\n"
    assert tapar_secretos(codigo) == codigo


def test_no_tapa_una_clave_que_se_lee_del_entorno():
    codigo = 'CLAVE_PASARELA = os.environ["CLAVE_PASARELA"]'
    assert tapar_secretos(codigo) == codigo


def test_tapa_clave_en_un_diccionario_con_comillas_simples_y_mayusculas():
    codigo = "config = {'Api_Key': 'abc123', 'modo': 'prueba'}"
    esperado = "config = {'Api_Key': '<API_KEY>', 'modo': 'prueba'}"
    assert tapar_secretos(codigo) == esperado


def test_tapa_varios_correos_en_la_misma_linea():
    codigo = 'destinos = ["ana@correo.com", "luis.r@tienda.com.co"]'
    assert tapar_secretos(codigo) == 'destinos = ["<CORREO>", "<CORREO>"]'


def test_no_tapa_un_nombre_que_solo_contiene_key_dentro_de_otra_palabra():
    codigo = 'monkey = "banano"'
    assert tapar_secretos(codigo) == codigo


def test_conserva_el_punto_final_despues_de_un_correo():
    codigo = "# Escribir a soporte@tienda.com."
    assert tapar_secretos(codigo) == "# Escribir a <CORREO>."


def test_no_toca_un_texto_que_solo_menciona_la_palabra_clave():
    codigo = 'print("clave: " + x, "fin")'
    assert tapar_secretos(codigo) == codigo


def test_tapa_una_clave_pasada_como_argumento():
    codigo = 'conectar(usuario="tienda", password="Hx-2026")'
    assert tapar_secretos(codigo) == 'conectar(usuario="tienda", password="<API_KEY>")'


# Caso de error

@pytest.mark.parametrize("valor", [None, 123, b"CLAVE = 'x'"])
def test_si_no_recibe_texto_lanza_type_error(valor):
    with pytest.raises(TypeError, match="El código debe ser texto"):
        tapar_secretos(valor)


# Pruebas de abuso de la revisión de la semana 6

def test_tapa_una_clave_cuyo_nombre_tiene_numeros():
    codigo = 'token2 = "abc123"\nclave1 = "xyz"'
    assert tapar_secretos(codigo) == 'token2 = "<API_KEY>"\nclave1 = "<API_KEY>"'


def test_tapa_una_clave_con_prefijo_de_cadena():
    codigo = 'CLAVE = f"pk_{x}"\nTOKEN = b"abc"\npassword = r"a1b2"'
    esperado = 'CLAVE = f"<API_KEY>"\nTOKEN = b"<API_KEY>"\npassword = r"<API_KEY>"'
    assert tapar_secretos(codigo) == esperado


def test_tapa_una_clave_entre_triples_comillas_aunque_ocupe_varias_lineas():
    codigo = 'CLAVE = """pk_prueba"""\nTOKEN = \'\'\'linea1\nlinea2\'\'\'\nx = 1'
    esperado = 'CLAVE = """<API_KEY>"""\nTOKEN = \'\'\'<API_KEY>\'\'\'\nx = 1'
    assert tapar_secretos(codigo) == esperado


def test_tapa_toda_la_clave_aunque_tenga_comillas_escapadas():
    codigo = 'CLAVE = "ab\\"cd"\ndatos = {"token": "x\\"y"}'
    esperado = 'CLAVE = "<API_KEY>"\ndatos = {"token": "<API_KEY>"}'
    assert tapar_secretos(codigo) == esperado


def test_un_texto_muy_largo_se_procesa_en_menos_de_un_segundo():
    codigo = "a." * 100_000  # 200.000 caracteres sin arroba, como un archivo minificado
    inicio = time.perf_counter()
    assert tapar_secretos(codigo) == codigo
    assert time.perf_counter() - inicio < 1


def test_no_confunde_con_correo_algo_sin_dominio_real():
    codigo = "c = a@b.T\nd = x@y.1"
    assert tapar_secretos(codigo) == codigo


def test_sigue_tapando_correos_con_dominio_de_dos_letras_o_mas():
    codigo = "soporte = ana@smartfix.co\nventas = luis@correo.empresa.com.co"
    esperado = "soporte = <CORREO>\nventas = <CORREO>"
    assert tapar_secretos(codigo) == esperado


# Defectos encontrados al armar la tabla de casos de la semana 7


def test_tapa_una_contrasena_escrita_con_enie():
    codigo = 'contraseña = "x1"\nCONTRASEÑA_TIENDA = "y2"'
    esperado = 'contraseña = "<API_KEY>"\nCONTRASEÑA_TIENDA = "<API_KEY>"'
    assert tapar_secretos(codigo) == esperado


def test_tapa_una_clave_con_anotacion_de_tipo():
    codigo = 'TOKEN: str = "abc"\nclave_envios: str | None = "x"'
    esperado = 'TOKEN: str = "<API_KEY>"\nclave_envios: str | None = "<API_KEY>"'
    assert tapar_secretos(codigo) == esperado


def test_una_linea_larga_con_dos_puntos_sigue_siendo_rapida():
    codigo = "x: y[" * 40_000 + "\n" + "a: b | " * 40_000
    inicio = time.perf_counter()
    assert tapar_secretos(codigo) == codigo
    assert time.perf_counter() - inicio < 1
