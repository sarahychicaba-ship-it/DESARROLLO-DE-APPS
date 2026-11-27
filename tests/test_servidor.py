"""Pruebas de la API de la demo local: python -m revisor.servidor."""
import http.client
import json
import threading
from urllib.parse import urlsplit

import pytest

from revisor.servidor import crear_servidor


@pytest.fixture
def url():
    servidor = crear_servidor(puerto=0)
    hilo = threading.Thread(target=servidor.serve_forever, args=(0.05,), daemon=True)
    hilo.start()
    host, puerto = servidor.server_address[:2]
    yield f"http://{host}:{puerto}"
    servidor.shutdown()
    servidor.server_close()


def pedir(url, metodo="GET", cuerpo=None):
    """Hace la petición y devuelve (código, texto de la respuesta)."""
    datos = None
    if cuerpo is not None:
        datos = cuerpo if isinstance(cuerpo, bytes) else json.dumps(cuerpo).encode()
    partes = urlsplit(url)
    conexion = http.client.HTTPConnection(partes.hostname, partes.port, timeout=5)
    try:
        conexion.request(metodo, partes.path, body=datos,
                         headers={"Content-Type": "application/json"})
        respuesta = conexion.getresponse()
        return respuesta.status, respuesta.read().decode()
    finally:
        conexion.close()


def test_la_pagina_de_la_demo_carga(url):
    codigo, texto = pedir(url + "/")
    assert codigo == 200
    assert "Filtro de secretos" in texto


def test_el_servidor_solo_escucha_en_este_computador(url):
    assert url.startswith("http://127.0.0.1:")


def test_entrega_el_archivo_de_ejemplo(url):
    codigo, texto = pedir(url + "/api/ejemplo")
    ejemplo = json.loads(texto)
    assert codigo == 200
    assert ejemplo["nombre"] == "demo/pagos.py"
    assert 'CLAVE_PASARELA = "pk_' in ejemplo["texto"]


def test_tapa_la_clave_y_el_correo_y_los_cuenta(url):
    texto = 'CLAVE = "abc123"\ncontacto = "ana@correo.com"\n'
    codigo, respuesta = pedir(url + "/api/tapar", "POST", {"texto": texto})
    assert codigo == 200
    assert json.loads(respuesta) == {
        "resultado": 'CLAVE = "<API_KEY>"\ncontacto = "<CORREO>"\n',
        "claves": 1,
        "correos": 1,
    }


def test_un_texto_sin_secretos_no_cambia(url):
    texto = 'total = precio * cantidad\nprint("listo")\n'
    _, respuesta = pedir(url + "/api/tapar", "POST", {"texto": texto})
    assert json.loads(respuesta) == {"resultado": texto, "claves": 0, "correos": 0}


def test_una_marca_que_ya_estaba_en_el_texto_no_se_cuenta(url):
    texto = '# aquí iba "<API_KEY>"\nTOKEN = "x1"\n'
    _, respuesta = pedir(url + "/api/tapar", "POST", {"texto": texto})
    assert json.loads(respuesta)["claves"] == 1


@pytest.mark.parametrize(
    ("cuerpo", "mensaje"),
    [
        ({"texto": 5}, "El código debe ser texto (str)"),
        ({"codigo": "x"}, 'Falta el campo "texto"'),
        (["texto"], 'Falta el campo "texto"'),
        (b"no es json", "El cuerpo debe ser un JSON"),
    ],
)
def test_datos_invalidos_responden_400_con_el_motivo(url, cuerpo, mensaje):
    codigo, texto = pedir(url + "/api/tapar", "POST", cuerpo)
    assert codigo == 400
    assert json.loads(texto)["error"] == mensaje


def test_un_archivo_muy_grande_responde_413(url):
    codigo, _ = pedir(url + "/api/tapar", "POST", {"texto": "x" * 200_000})
    assert codigo == 413


@pytest.mark.parametrize(
    "ruta", ["/servidor.py", "/../filtro_secretos.py", "/demo/pagos.py", "/.env"]
)
def test_no_entrega_archivos_que_no_son_de_la_pagina(url, ruta):
    codigo, _ = pedir(url + ruta)
    assert codigo == 404
