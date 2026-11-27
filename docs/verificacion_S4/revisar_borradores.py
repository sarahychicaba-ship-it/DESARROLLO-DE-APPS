# Revisa los borradores de la IA (modelo y API) contra los requisitos de la semana 3.
import re
m = open('modelo_borrador.mmd').read()
sensibles = [c for c in ('fragmento_codigo', 'diff_enviado', 'clave', 'password', 'correo_cliente') if c in m]
print('Modelo: campos que pueden guardar código o claves:', sensibles or 'ninguno')
print('Modelo: Hallazgo-Descarte es', '1 a N (debería ser 1 a 0..1)' if 'HALLAZGO ||--o{ DESCARTE' in m else '1 a 0..1')
print('Modelo: tabla de resumen guardada aparte:', 'sí (se puede calcular desde HALLAZGO)' if 'RESUMEN_MENSUAL {' in m else 'no')
print('Modelo: falta ARCHIVO_EXCLUIDO (HU-03 y HU-04):', 'ARCHIVO_EXCLUIDO' not in m)
a = open('api_borrador.txt').read()
print('API: aprueba el pull request sola:', 'APPROVE' in a, '(contradice «la última palabra la tiene una persona» y P-01)')
print('API: hay llamada para descartar un hallazgo (HU-07):', 'comments/{id}' in a)
print('API: rutas con verbos:', re.findall(r'/(create|delete|update|get|add)\b', a) or 'ninguna')
t = open('alternativas_borrador.md').read()
print('Alternativas: piezas de más en la 2:', [p for p in ('Docker', 'Redis', 'worker', 'PostgreSQL') if p in t])
print('Alternativas: los puntajes traen razón:', 'porque' in t)
print('Alternativas: evalúa la explicación en palabras sencillas (HU-06):', 'explica' in t.lower())
print('Alternativas: evalúa si encuentra contraseñas sin cifrar (HU-05):', 'contraseña' in t.lower())
