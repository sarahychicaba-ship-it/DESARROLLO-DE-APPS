# Revisor de seguridad con IA

Proyecto final del Seminario de Inteligencia Artificial Aplicada al Ciclo de Vida del Software (FET).

Estudiante: Sarahy Tatiana Chica

El revisor mira cada pull request de una tienda en línea hecha en Python con Flask y SQLite, y avisa si encuentra fallas de seguridad: consultas que dejan entrar sin contraseña (inyección SQL), claves escritas en el código y contraseñas guardadas sin cifrar. Según el documento de diseño de la semana 4, corre en GitHub Actions y envía el código a la API de Claude, pero antes pasa por un **filtro de secretos** que tapa las claves y los correos. Esta funcionalidad es la primera pieza de ese filtro.

## Funcionalidad de la semana 5

### Historia de usuario

**HU-04 (Must).** Como líder técnica, quiero que las claves y los datos de los clientes se tapen antes de enviar el código a la IA para que no salgan de la tienda.

**Criterios de aceptación**

- **Escenario 1: datos reemplazados.** Dado que pedidos.py tiene el correo «cliente.prueba@correo.com» y la clave «pk_prueba_51Hx», cuando se prepara el envío a la IA, entonces en el texto que se envía aparecen `<CORREO>` y `<API_KEY>` en vez de los datos reales.
- **Escenario 2 (error): base de datos en el cambio.** Dado que el pull request incluye el archivo tienda_prueba.db, cuando se prepara el envío, entonces ese archivo no se envía. *Este escenario es de otra función (decidir qué archivos se envían) y queda para la siguiente entrega; ver «Lo que no hace».*

### Contrato de la función

**Nombre y firma**

```python
def tapar_secretos(codigo: str) -> str
```

Archivo: `revisor/filtro_secretos.py`

**Qué recibe**

El texto de un archivo de código (`str`), tal como viene en el pull request.

**Qué devuelve**

Un texto **nuevo** (`str`), igual al que recibió, con dos cambios:

1. Cada correo electrónico queda como `<CORREO>`.
2. Cada valor entre comillas que se le asigna a un nombre de clave (ver la regla en «Supuestos y casos límite») queda como `<API_KEY>`, conservando las comillas. Sirve con `=` y con `:` (diccionarios), y sin importar mayúsculas.

Todo lo demás queda exactamente igual, incluidos los saltos de línea.

**Supuestos y casos límite**

- Texto vacío: devuelve `""`.
- Texto sin claves ni correos: lo devuelve igual.
- Si la clave se lee del entorno (`os.environ["CLAVE_PASARELA"]`), no hay ningún valor escrito y no se tapa nada.
- Comillas simples o dobles, y nombres en mayúsculas o minúsculas: se tapan igual.
- Varios correos o claves en la misma línea: se tapan todos.
- Un valor vacío (`CLAVE = ""`) no se tapa, porque no hay nada que proteger.
- El nombre se separa en palabras por `_` y por mayúsculas (`CLAVE_PASARELA`, `apiKey`). Solo se tapa si una de esas palabras es `clave`, `key`, `apikey`, `secret`, `token`, `password` o `contrasena`. Por eso `monkey = "banano"` no se tapa, aunque contenga «key».
- Un correo al final de una frase conserva el punto: `soporte@tienda.com.` queda como `<CORREO>.`.
- Solo se tapan dos formas: una asignación o un argumento (`CLAVE = "..."`, `password="..."`), donde el nombre empieza la línea o va después de un espacio, `(`, `,` o `.`, y una llave de diccionario entre comillas (`"api_key": "..."`). Un texto que solo menciona la palabra, como `print("clave: " + x)`, queda igual.
- Error: si lo que recibe no es texto (`None`, un número o `bytes`), lanza `TypeError` con el mensaje `El código debe ser texto (str)`.

**Ejemplos (entrada → salida)**

| # | Entrada | Salida |
|---|---|---|
| 1 | `CLAVE_PASARELA = "pk_prueba_51Hx"` | `CLAVE_PASARELA = "<API_KEY>"` |
| 2 | `enviar_factura("cliente.prueba@correo.com")` | `enviar_factura("<CORREO>")` |
| 3 | `config = {'Api_Key': 'abc123', 'modo': 'prueba'}` | `config = {'Api_Key': '<API_KEY>', 'modo': 'prueba'}` |
| 4 | `CLAVE_PASARELA = os.environ["CLAVE_PASARELA"]` | Igual, sin cambios |
| 5 | `None` | `TypeError: El código debe ser texto (str)` |

### Lo que no hace (todavía)

- No decide qué archivos se envían. Dejar por fuera `.env` y `.db` (escenario 2 de la HU-04 y escenario 2 de la HU-03) será otra función.
- No encuentra claves que no estén asignadas a un nombre conocido, por ejemplo una clave suelta dentro de una URL o comparada con `==` (`if token == "abc"`). Para eso el diseño usa detect-secrets, que se agregará después.
- No tapa teléfonos, nombres ni direcciones de clientes. La cliente los nombró en la entrevista, pero los criterios de la HU-04 solo hablan de claves y correos; queda como pregunta para la cliente.

## Cómo ejecutar las pruebas

Se necesita Python 3.12 o superior. Desde la carpeta del proyecto:

```bash
python -m venv .venv
.venv\Scripts\activate        # en Windows; en Linux o macOS: source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

Las pruebas están en `tests/test_filtro_secretos.py` y usan pytest. Todas las claves y los correos de las pruebas son inventados.

## Uso de IA

Usé Claude (Anthropic) como asistente, en modo chat y agente. Las decisiones sobre lo que acepté, ajusté o rechacé están en `bitacora_ia.md`.
