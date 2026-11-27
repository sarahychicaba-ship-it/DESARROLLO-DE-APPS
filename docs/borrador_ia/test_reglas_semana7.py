"""Pruebas por reglas de la semana 7 (borrador de la IA)."""
import pytest

from revisor.cli import main
from revisor.filtro_secretos import (
    PALABRA_DEL_NOMBRE,
    es_nombre_de_secreto,
    tapar_secretos,
)


@pytest.mark.parametrize(
    "nombre, esperado",
    [
        ("clave", True),  # P1 palabra de la lista
        ("token", True),  # P1 palabra de la lista
        ("password", True),  # P1 palabra de la lista
        ("CLAVE_PASARELA", True),  # P2 mayúsculas con guion bajo
        ("apiKey", True),  # P3 camelCase
        ("token2", True),  # P4 con números
        ("monkey", False),  # P5 contiene key dentro de otra palabra
        ("api_keys", False),  # P5 plural, no es la palabra exacta
        ("", False),  # L vacío
    ],
)
def test_es_nombre_de_secreto(nombre, esperado):
    assert es_nombre_de_secreto(nombre) == esperado


def test_palabra_del_nombre_separa_por_numeros():
    assert PALABRA_DEL_NOMBRE.findall("token2") == ["token", "2"]


@pytest.mark.parametrize(
    "codigo",
    [
        'CLAVE = "abc"',  # P asignación normal
        'CLAVE="abc"',  # P sin espacios
        "CLAVE = 'abc'",  # P comillas simples
        'CLAVE = rb"abc"',  # P prefijo de dos letras
        'conectar(password="abc")',  # P argumento
        'self.token = "abc"',  # P atributo
        '{"token": "abc"}',  # P diccionario
    ],
)
def test_tapa_la_clave(codigo):
    assert "<API_KEY>" in tapar_secretos(codigo)


@pytest.mark.parametrize(
    "codigo",
    [
        'CLAVE = ""',  # L valor vacío
        'nombre = "Ana"',  # P nombre que no es de clave
        'CLAVE == "abc"',  # P comparación
    ],
)
def test_no_tapa(codigo):
    assert tapar_secretos(codigo) == codigo


@pytest.mark.parametrize(
    "codigo, esperado",
    [
        ("ana@smartfix.co", "<CORREO>"),  # P correo simple
        ("ana.maria+pedidos@tienda.com.co", "<CORREO>"),  # P con + y puntos
        ("x@y.co", "<CORREO>"),  # L dominio de dos letras
        ("x@y.c", "x@y.c"),  # L dominio de una letra
        ("@app.route", "@app.route"),  # P decorador de Flask
    ],
)
def test_correos(codigo, esperado):
    assert tapar_secretos(codigo) == esperado


@pytest.mark.parametrize("valor", [None, 42, b"x", ["CLAVE"]])
def test_error_si_no_es_texto(valor):
    with pytest.raises(TypeError):
        tapar_secretos(valor)


def test_tapa_varias_claves_en_un_archivo():
    codigo = 'CLAVE = "a"\nTOKEN = "b"\npassword = "c"'
    resultado = tapar_secretos(codigo)
    assert resultado.count("<API_KEY>") == 3


def test_cli_sin_argumentos():
    assert main([]) == 2


def test_cli_con_dos_archivos(tmp_path):
    a = tmp_path / "a.py"
    a.write_text("x = 1", encoding="utf-8")
    assert main([str(a), str(a)]) != 0


def test_cli_archivo_vacio(tmp_path):
    archivo = tmp_path / "vacio.py"
    archivo.write_text("", encoding="utf-8")
    assert main([str(archivo)]) == 0
