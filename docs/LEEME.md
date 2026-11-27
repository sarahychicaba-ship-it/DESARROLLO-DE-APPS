# Documentos del proyecto, por módulo

| Módulo | Documento | Qué tiene |
|---|---|---|
| 1. Fundamentos | [S1_Laboratorio_comparativo.pdf](modulos/S1_Laboratorio_comparativo.pdf) | Claude y ChatGPT con el mismo prompt, código ejecutado y conclusión |
| 1. Fundamentos | [S1_Mapa_conceptual.pdf](modulos/S1_Mapa_conceptual.pdf) | IA, aprendizaje automático, modelos de lenguaje y las seis fases del ciclo de vida |
| 1. Fundamentos | [S2_Banco_de_prompts.pdf](modulos/S2_Banco_de_prompts.pdf) | 10 prompts evaluados, con su ajuste y verificación |
| 1. Fundamentos | [S2_Propuesta.pdf](modulos/S2_Propuesta.pdf) | Propuesta del proyecto final |
| 2. Requisitos | [S3_Requisitos.pdf](modulos/S3_Requisitos.pdf) | Entrevista simulada, necesidades con cita, historias HU-01 a HU-08, requisitos no funcionales y preguntas pendientes |
| 2. Requisitos | [S3_Bitacora_prompts.pdf](modulos/S3_Bitacora_prompts.pdf) | Los 5 prompts de la semana 3, la transcripción (Anexo A) y los programas de verificación |
| 2. Requisitos | [verificacion_S3/](verificacion_S3) | `verificar_citas.py` y `verificar_historias.py`, con el borrador de la IA y la versión corregida |
| 3. Diseño | [S4_Diseno.pdf](modulos/S4_Diseno.pdf) | Alternativas, matriz ponderada, diagramas C4, ADR-001 y ADR-002, modelo de datos y API |
| 3. Diseño | [verificacion_S4/](verificacion_S4) | Borradores de la IA y los programas que los revisan |
| 4. Código | [contrato_hu04.md](contrato_hu04.md), [../revision_seguridad.md](../revision_seguridad.md) y [revision_ia_semana6.md](revision_ia_semana6.md) | Contrato de la HU-04, informe de revisión de seguridad y respuesta de la IA en la revisión |
| 5. Pruebas | [../registro_pruebas.md](../registro_pruebas.md) y [borrador_ia/](borrador_ia) | Tabla de casos, revisión del borrador de pruebas de la IA y errores sembrados |
| Todos | [../bitacora_ia.md](../bitacora_ia.md) | Bitácora de uso de IA de las semanas 5 a 7 y de la entrega final |
| Final | [../informe_final.pdf](../informe_final.pdf) y [sustentacion.pdf](sustentacion.pdf) | Informe final del proyecto integrador y diapositivas de la sustentación |

El módulo 6 (despliegue y operación) no hace parte de esta entrega, por indicación del docente.

Para correr los programas de verificación de la semana 3:

```bash
cd docs/verificacion_S3
python verificar_citas.py necesidades_borrador   # el borrador de la IA: 2 citas no aparecen
python verificar_citas.py necesidades            # la versión corregida: 0
python verificar_historias.py
```
