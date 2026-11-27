"""Pruebas del comando: python -m revisor archivo.py"""
from revisor.cli import main


def test_muestra_el_archivo_con_los_secretos_tapados(tmp_path, capsys):
    archivo = tmp_path / "pedidos.py"
    contenido = 'CLAVE = "pk_prueba_51Hx"\n# ana@smartfix.co\n'
    archivo.write_text(contenido, encoding="utf-8")
    assert main([str(archivo)]) == 0
    assert capsys.readouterr().out == 'CLAVE = "<API_KEY>"\n# <CORREO>\n'


def test_avisa_si_el_archivo_no_existe(tmp_path, capsys):
    assert main([str(tmp_path / "no_existe.py")]) == 1
    assert "No se encontró el archivo" in capsys.readouterr().err


def test_explica_como_se_usa_si_no_le_dan_archivo(capsys):
    assert main([]) == 2
    assert "Uso: python -m revisor" in capsys.readouterr().err


def test_avisa_si_el_archivo_no_esta_en_utf8(tmp_path, capsys):
    archivo = tmp_path / "guardado_en_windows.py"
    archivo.write_bytes('nombre = "niño"\n'.encode("latin-1"))
    assert main([str(archivo)]) == 1
    assert "no está guardado en UTF-8" in capsys.readouterr().err
