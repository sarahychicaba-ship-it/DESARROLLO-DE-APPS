Alternativa 1. GitHub Actions + API de Claude. Un workflow se activa con cada pull request, un script en Python toma el diff, lo envía a Claude con el prompt de revisión y publica el resultado como comentario. Ventajas: sin servidor, barato, dentro de GitHub. Desventajas: depende de que GitHub Actions y la API estén disponibles; el código sale hacia Anthropic.
Puntajes: tiempo 4, costo 5, confidencialidad 3, integración con GitHub 5, exactitud 4.

Alternativa 2. GitHub App propia. Un servicio en Flask desplegado con Docker en un VPS recibe los webhooks de GitHub, encola cada revisión en Redis, la procesa con un worker que llama a Claude y guarda los hallazgos en PostgreSQL. Ventajas: rápido, escalable, historial completo. Desventajas: hay que pagar y mantener el servidor.
Puntajes: tiempo 5, costo 3, confidencialidad 3, integración con GitHub 5, exactitud 4.

Alternativa 3. Análisis estático sin IA. Bandit y detect-secrets en GitHub Actions. Ventajas: gratis, nada sale del repositorio, resultados repetibles. Desventajas: más avisos falsos y mensajes técnicos.
Puntajes: tiempo 5, costo 5, confidencialidad 5, integración con GitHub 5, exactitud 3.

Recomendación: Alternativa 1.
