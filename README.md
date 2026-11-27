# Revisor de seguridad con IA

Proyecto final del Seminario de Inteligencia Artificial Aplicada al Ciclo de Vida del Software (FET).

## Qué es

Es un revisor que mira cada pull request de una tienda en línea hecha en Python con Flask y SQLite, y avisa si encuentra fallas de seguridad, como consultas que dejan entrar sin contraseña, claves escritas en el código o contraseñas guardadas sin cifrar. Según el diseño de la semana 4, el revisor envía el código a la API de Claude, pero antes lo pasa por un **filtro de secretos** que tapa las claves y los correos para que no salgan de la tienda.

Lo que ya funciona es ese filtro (historia HU-04). La función `tapar_secretos` recibe el texto de un archivo y devuelve el mismo texto con cada clave cambiada por `<API_KEY>` y cada correo cambiado por `<CORREO>`:

| Antes | Después |
|---|---|
| `CLAVE_PASARELA = "pk_prueba_51Hx"` | `CLAVE_PASARELA = "<API_KEY>"` |
| `enviar_factura("cliente.prueba@correo.com")` | `enviar_factura("<CORREO>")` |
| `config = {'Api_Key': 'abc123', 'modo': 'prueba'}` | `config = {'Api_Key': '<API_KEY>', 'modo': 'prueba'}` |

El contrato completo de la función, con sus casos límite y lo que todavía no hace, está en [docs/contrato_hu04.md](docs/contrato_hu04.md). Los documentos de todos los módulos (propuesta, requisitos, diseño, revisión de seguridad y pruebas) están ordenados en [docs/LEEME.md](docs/LEEME.md), y el informe final en [informe_final.pdf](informe_final.pdf).

## Requisitos

- Python 3.12 o superior.
- Git, para clonar el repositorio.
- No necesita internet ni base de datos para funcionar. La única librería es pytest, para las pruebas.

## Instalación

```bash
git clone -b revisor-seguridad-ia https://github.com/sarahychicaba-ship-it/DESARROLLO-DE-APPS.git revisor-seguridad-ia
cd revisor-seguridad-ia
python -m venv .venv
.venv\Scripts\activate          # en Windows
source .venv/bin/activate       # en Linux o macOS
pip install -r requirements.txt
```

Si además quieres correr el linter y la auditoría de dependencias:

```bash
pip install -r requirements-dev.txt
```

El archivo `.env.example` dice qué variable usará el revisor cuando se conecte con la IA (`ANTHROPIC_API_KEY`). Por ahora no hace falta llenarla. Cuando haga falta, se copia como `.env` y la clave se escribe ahí, nunca en el código. El `.env` está en `.gitignore`.

## Ejecución

### Demo local (página web)

```bash
python -m revisor.servidor
```

Abre sola el navegador en http://127.0.0.1:8000. En Windows también se puede dar doble clic a `DEMO.bat`. No necesita instalar nada aparte de Python.

La página carga el archivo inventado `demo/pagos.py` a la izquierda. Al darle «Tapar secretos», a la derecha aparece lo que le llegaría a la IA, con cada `<API_KEY>` y `<CORREO>` resaltado, y arriba cuántas claves y correos se taparon (en el ejemplo, 4 claves y 2 correos). El código de la izquierda se puede editar o reemplazar para probar otros casos.

La demo no llama a ninguna IA ni guarda nada. El servidor solo escucha en este computador (127.0.0.1), acepta textos de máximo 100 KB y solo entrega la página y su `app.js`.

La API tiene dos rutas:

| Método y ruta | Qué hace | Respuestas |
|---|---|---|
| `GET /api/ejemplo` | El texto de `demo/pagos.py` | 200 |
| `POST /api/tapar` | Recibe `{"texto": "..."}` y devuelve `{"resultado": "...", "claves": 4, "correos": 2}` | 200; 400 sin el campo `texto`, si no es texto o si no es JSON; 413 más de 100 KB |

### Comando en la terminal

Para ver qué texto le llegaría a la IA, se le pasa un archivo al revisor. Para la demostración hay un archivo inventado listo en `demo/pagos.py`:

```bash
python -m revisor demo/pagos.py
```

Con cualquier otro archivo:

```bash
python -m revisor ruta/del/archivo.py
```

El archivo no se modifica: el resultado solo se muestra en pantalla. Por ejemplo, si `pedidos.py` tiene:

```python
CLAVE_PASARELA = "pk_prueba_51Hx"
enviar_factura("cliente.prueba@correo.com")
```

el comando muestra:

```python
CLAVE_PASARELA = "<API_KEY>"
enviar_factura("<CORREO>")
```

Si el archivo no existe o es una carpeta, sale el mensaje «No se encontró el archivo» y el comando termina con código 1. Si el archivo no está guardado en UTF-8, avisa «El archivo no está guardado en UTF-8» y también termina con código 1. Si no se le da ningún archivo, explica cómo se usa y termina con código 2.

También se puede usar la función desde Python:

```python
from revisor.filtro_secretos import tapar_secretos

tapar_secretos('TOKEN = "abc"')   # devuelve 'TOKEN = "<API_KEY>"'
```

## Pruebas

```bash
pytest -v
```

Son 110 pruebas, en la carpeta `tests/`. Todas las claves, correos y nombres que aparecen en ellas son inventados.

- `test_filtro_secretos.py`: las 15 pruebas de la semana 5, las pruebas de abuso de la semana 6 (nombres con números, prefijos, triples comillas, comillas escapadas, un texto muy largo y algo que parece correo sin serlo) y las de los defectos de la semana 7 (`contraseña` con ñ y la anotación de tipo).
- `test_configuracion.py`: que `.env.example` exista sin valores y que `.env` siga en `.gitignore`.
- `test_cli.py`: el comando `python -m revisor`, incluido un archivo que no está en UTF-8.
- `test_servidor.py`: las 15 pruebas de la API de la demo local: la página, el ejemplo, tapar y contar, y los errores 400, 404 y 413.
- `test_reglas_semana7.py`: 64 pruebas armadas con particiones, valores límite y tablas de decisión. Cada fila tiene un comentario con su código en [registro_pruebas.md](registro_pruebas.md).
- `datos_sinteticos.py` y `conftest.py`: tres archivos inventados de una tienda de Neiva, que las pruebas reciben con la fixture `archivos_de_la_tienda`.

Para el linter y las dependencias (después de instalar `requirements-dev.txt`):

```bash
ruff check .
pip-audit -r requirements-dev.txt
```

## Estructura

```
revisor-seguridad-ia/
├── revisor/
│   ├── __init__.py
│   ├── __main__.py           # permite usar: python -m revisor archivo.py
│   ├── cli.py                # lee el archivo y muestra el texto tapado
│   ├── filtro_secretos.py    # la función tapar_secretos (HU-04)
│   ├── servidor.py           # demo local: python -m revisor.servidor
│   └── web/                  # la página de la demo (index.html y app.js)
├── tests/
│   ├── conftest.py           # fixture con los datos sintéticos
│   ├── datos_sinteticos.py   # archivos inventados de la tienda
│   ├── test_cli.py
│   ├── test_configuracion.py
│   ├── test_filtro_secretos.py
│   ├── test_reglas_semana7.py
│   └── test_servidor.py
├── DEMO.bat                  # en Windows, abre la demo local con doble clic
├── demo/
│   └── pagos.py              # archivo inventado para la demostración
├── docs/
│   ├── LEEME.md              # índice de los documentos de cada módulo
│   ├── modulos/              # PDF de las semanas 1 a 4
│   ├── verificacion_S3/      # programas que revisaron los requisitos
│   ├── verificacion_S4/      # programas que revisaron el diseño
│   ├── borrador_ia/          # borrador de pruebas de la IA (semana 7), sin revisar
│   ├── contrato_hu04.md      # contrato de la función, de la semana 5
│   └── revision_ia_semana6.md  # respuesta de la IA en la revisión de la semana 6
├── .env.example              # variables que hay que llenar, sin valores
├── .gitignore
├── bitacora_ia.md            # cómo usé la IA y qué decidí en cada paso
├── revision_seguridad.md     # informe de revisión de código y seguridad
├── informe_final.pdf         # informe final del proyecto integrador
├── registro_pruebas.md       # tabla de casos y pruebas de la IA (semana 7)
├── pyproject.toml            # configuración de ruff
├── pytest.ini
├── requirements.txt          # lo necesario para correr las pruebas
├── requirements-dev.txt      # además, ruff y pip-audit
└── LICENSE
```

## Uso de IA

Usé Claude (Anthropic) como asistente, en modo chat y como agente de código. Me ayudó a escribir las pruebas, la función, la revisión de seguridad y borradores de este README y de los docstrings. Nada se aceptó sin revisarlo: cada sugerencia, lo que acepté, cambié o rechacé, y cómo lo comprobé, están en [bitacora_ia.md](bitacora_ia.md). Los hallazgos de la revisión con IA y cómo verifiqué cada uno están en [revision_seguridad.md](revision_seguridad.md).

## Autor y licencia

Sarahy Tatiana Chica, estudiante del Seminario de IA de la FET, 2026.

Licencia MIT: el código se puede usar, copiar y modificar siempre que se mantenga el aviso de autoría. El texto completo está en [LICENSE](LICENSE).
