"""Demo local de la HU-04: una página para ver qué le llegaría a la IA.

Uso: python -m revisor.servidor   (abre http://127.0.0.1:8000 en el navegador)

Solo usa la librería estándar de Python. No guarda nada: cada texto se tapa en
memoria, se devuelve y se olvida. Tampoco llama a ninguna IA.
"""
import json
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from revisor.filtro_secretos import MARCA_CLAVE, MARCA_CORREO, tapar_secretos

HOST = "127.0.0.1"  # solo este computador: la demo no se publica en la red
PUERTO = 8000
LIMITE_CUERPO = 100_000  # bytes; un archivo de código normal ocupa mucho menos
CARPETA_WEB = Path(__file__).parent / "web"
EJEMPLO = Path(__file__).parent.parent / "demo" / "pagos.py"
# Lista cerrada: solo se entregan estos archivos, nunca una ruta que pida el navegador.
ARCHIVOS_WEB = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
}
ERROR_JSON = "El cuerpo debe ser un JSON"
ERROR_SIN_TEXTO = 'Falta el campo "texto"'
ERROR_GRANDE = "El archivo es demasiado grande (máximo 100 KB)"


def revisar(texto: str) -> dict:
    """Tapa el texto y cuenta cuántas claves y correos nuevos quedaron tapados.

    Las marcas que ya venían escritas en el texto no se cuentan.

    Raises:
        TypeError: si el texto no es str (lo lanza tapar_secretos).
    """
    resultado = tapar_secretos(texto)
    return {
        "resultado": resultado,
        "claves": resultado.count(MARCA_CLAVE) - texto.count(MARCA_CLAVE),
        "correos": resultado.count(MARCA_CORREO) - texto.count(MARCA_CORREO),
    }


def crear_servidor(puerto: int = PUERTO) -> ThreadingHTTPServer:
    """Crea el servidor de la demo.

    Args:
        puerto: puerto local; 0 deja que el sistema escoja uno libre (para pruebas).

    Returns:
        El servidor, listo para serve_forever(). Solo escucha en 127.0.0.1.
    """

    class Manejador(BaseHTTPRequestHandler):
        def log_message(self, formato, *args):  # sin ruido en la terminal ni en pytest
            pass

        def _responder(self, codigo: int, cuerpo: bytes, tipo: str) -> None:
            self.send_response(codigo)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(cuerpo)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(cuerpo)

        def _json(self, codigo: int, datos) -> None:
            cuerpo = json.dumps(datos, ensure_ascii=False).encode()
            self._responder(codigo, cuerpo, "application/json; charset=utf-8")

        def do_GET(self):  # el nombre lo exige http.server
            if self.path == "/api/ejemplo":
                texto = EJEMPLO.read_text(encoding="utf-8")
                self._json(200, {"nombre": "demo/pagos.py", "texto": texto})
            elif self.path in ARCHIVOS_WEB:
                nombre, tipo = ARCHIVOS_WEB[self.path]
                self._responder(200, (CARPETA_WEB / nombre).read_bytes(), tipo)
            else:
                self._json(404, {"error": "No encontrado"})

        def do_POST(self):
            if self.path != "/api/tapar":
                self._json(404, {"error": "No encontrado"})
                return
            try:
                largo = int(self.headers.get("Content-Length") or 0)
            except ValueError:
                self._json(400, {"error": ERROR_JSON})
                return
            if largo > LIMITE_CUERPO:
                self.rfile.read(min(largo, 10 * LIMITE_CUERPO))
                self._json(413, {"error": ERROR_GRANDE})
                return
            try:
                datos = json.loads(self.rfile.read(largo))
            except (json.JSONDecodeError, UnicodeDecodeError):
                self._json(400, {"error": ERROR_JSON})
                return
            if not isinstance(datos, dict) or "texto" not in datos:
                self._json(400, {"error": ERROR_SIN_TEXTO})
                return
            try:
                self._json(200, revisar(datos["texto"]))
            except TypeError as error:
                self._json(400, {"error": str(error)})

    return ThreadingHTTPServer((HOST, puerto), Manejador)


def main() -> int:
    """Arranca la demo y abre el navegador."""
    servidor = crear_servidor()
    url = f"http://{HOST}:{servidor.server_address[1]}"
    print(f"Demo del filtro de secretos en {url}  (Ctrl + C para cerrarla)")
    webbrowser.open(url)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nDemo cerrada.")
    finally:
        servidor.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
