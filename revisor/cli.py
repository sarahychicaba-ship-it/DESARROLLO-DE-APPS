"""Comando para probar el filtro desde la terminal: python -m revisor archivo.py"""
import sys
from pathlib import Path

from revisor.filtro_secretos import tapar_secretos

USO = "Uso: python -m revisor <archivo>"


def main(argumentos: list[str]) -> int:
    """Lee un archivo y muestra su texto con las claves y correos tapados.

    No cambia el archivo: solo imprime en pantalla lo que se le enviaría a la IA.

    Args:
        argumentos: Lo que se escribió después de "python -m revisor".
            Debe ser una sola ruta de archivo.

    Returns:
        0 si todo salió bien, 1 si el archivo no existe o no está guardado en
        UTF-8, y 2 si no se dio exactamente un archivo.
    """
    if len(argumentos) != 1:
        print(USO, file=sys.stderr)
        return 2
    ruta = Path(argumentos[0])
    if not ruta.is_file():
        print(f"No se encontró el archivo: {ruta}", file=sys.stderr)
        return 1
    try:
        texto = ruta.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print(f"El archivo no está guardado en UTF-8: {ruta}", file=sys.stderr)
        return 1
    print(tapar_secretos(texto), end="")
    return 0
