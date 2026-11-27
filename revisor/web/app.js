// Página de la demo: manda el código a la API y muestra cómo quedaría para la IA.
// El resultado se pinta con nodos de texto y <mark>, nunca con innerHTML, para que un
// código que traiga <script> se vea como texto y no se ejecute.
const $ = (id) => document.getElementById(id);
const MARCAS = /(<API_KEY>|<CORREO>)/;

function avisar(texto, clase) {
  $('mensaje').textContent = texto;
  $('mensaje').className = clase;
}

function pintarResultado(resultado) {
  const salida = $('salida');
  salida.replaceChildren();
  for (const parte of resultado.split(MARCAS)) {
    if (MARCAS.test(parte)) {
      const marca = document.createElement('mark');
      marca.textContent = parte;
      salida.append(marca);
    } else {
      salida.append(document.createTextNode(parte));
    }
  }
}

function reiniciarCifras() {
  $('claves').textContent = '–';
  $('correos').textContent = '–';
}

async function tapar() {
  const respuesta = await fetch('/api/tapar', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ texto: $('entrada').value }),
  });
  const datos = await respuesta.json();
  if (!respuesta.ok) {
    avisar(datos.error, 'error');
    $('salida').replaceChildren();
    reiniciarCifras();
    return;
  }
  pintarResultado(datos.resultado);
  $('claves').textContent = String(datos.claves);
  $('correos').textContent = String(datos.correos);
  const total = datos.claves + datos.correos;
  avisar(total ? `Se taparon ${total} secretos antes de enviar el código` : 'No se encontraron claves ni correos', 'ok');
}

async function cargarEjemplo() {
  const respuesta = await fetch('/api/ejemplo');
  const datos = await respuesta.json();
  $('entrada').value = datos.texto;
  $('salida').replaceChildren();
  reiniciarCifras();
  avisar(`Cargado ${datos.nombre}: dale a «Tapar secretos»`, '');
}

$('tapar').addEventListener('click', tapar);
$('ejemplo').addEventListener('click', cargarEjemplo);
$('limpiar').addEventListener('click', () => {
  $('entrada').value = '';
  $('salida').replaceChildren();
  reiniciarCifras();
  avisar('', '');
});

cargarEjemplo();
