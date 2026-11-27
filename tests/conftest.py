"""Fixtures compartidas por las pruebas."""
import pytest
from datos_sinteticos import crear_archivos_de_la_tienda


@pytest.fixture
def archivos_de_la_tienda():
    """Los tres archivos inventados de la tienda, nuevos para cada prueba."""
    return crear_archivos_de_la_tienda()
