# Revisa un diagrama (C4 de Mermaid o flowchart) contra los requisitos de la semana 3 y el ADR.
import re, sys
ORIGEN = {  # elemento permitido -> requisito o historia de la que sale
    'dev': 'HU-01', 'lider': 'HU-07 y HU-08', 'revisor': 'HU-01', 'github': 'RNF-05, N-12',
    'claude': 'propuesta S2 y HU-02', 'flujo': 'HU-01', 'filtro': 'HU-04 y RNF-02', 'resumen': 'HU-08', 'sis': 'HU-01',
}
texto = open(sys.argv[1]).read()
problemas = []
elementos = re.findall(r'(?:Person|System_Ext|System|ContainerDb|Container|System_Boundary)\((\w+)', texto)
elementos += re.findall(r'^\s*(\w+)\["', texto, re.M) + re.findall(r'subgraph (\w+)', texto)
for e in elementos:
    if e not in ORIGEN:
        problemas.append(f'«{e}» no sale de ningún requisito de la semana 3')
relaciones = []
for linea in re.findall(r'Rel\((.*)\)', texto):
    p = [x.strip().strip('"') for x in re.split(r',(?=(?:[^"]*"[^"]*")*[^"]*$)', linea)]
    relaciones.append((p[0], p[1], p[2] if len(p) > 2 else '', p[3] if len(p) > 3 else ''))
for a, desc, b in re.findall(r'(\w+)\s*-->\|"(.*?)"\|\s*(\w+)', texto):
    partes = desc.split('<br/>')
    relaciones.append((a, b, partes[0], partes[1] if len(partes) > 1 else ''))
for a, b, desc, como in relaciones:
    if not como:
        problemas.append(f'Relación {a} -> {b} sin el «cómo» (tecnología o protocolo)')
    if len(desc.split()) < 2:
        problemas.append(f'Relación {a} -> {b} con descripción muy corta: «{desc}»')
if re.search(r'diff completo|código completo', texto):
    problemas.append('Envía el código completo a la IA: contradice HU-04 y RNF-02')
print(f'{sys.argv[1]}: {len(elementos)} elementos, {len(relaciones)} relaciones, {len(problemas)} problemas')
for p in problemas: print('  -', p)
