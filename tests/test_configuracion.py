"""Pruebas de la configuración: que ninguna clave real quede en el repositorio."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def test_existe_env_example_con_las_variables_pero_sin_valores():
    ejemplo = RAIZ / ".env.example"
    assert ejemplo.exists()
    lineas = [
        linea.strip()
        for linea in ejemplo.read_text(encoding="utf-8").splitlines()
        if linea.strip() and not linea.lstrip().startswith("#")
    ]
    assert lineas, "El .env.example debe decir qué variables hay que llenar"
    for linea in lineas:
        nombre, _, valor = linea.partition("=")
        assert nombre.isupper()
        assert valor == "", f"{nombre} no debe traer un valor en el ejemplo"


def test_el_env_real_no_se_sube_a_github():
    ignorados = (RAIZ / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert ".env" in ignorados
