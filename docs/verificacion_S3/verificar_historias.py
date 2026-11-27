import re
from historias import HISTORIAS, PRIORIDAD, RNF, TRAZA, PENDIENTES
from necesidades import NECESIDADES
vagas = ['rápido', 'rápida', 'fácil', 'amigable', 'eficiente', 'seguro', 'adecuado', 'intuitivo', 'mejor', 'óptimo', 'etc']
problemas = 0
for hid, texto, nec, e1, e2 in HISTORIAS:
    if not re.match(r'Como .+, quiero .+ para .+', texto): print(hid, 'no sigue el formato Como/quiero/para'); problemas += 1
    for e in (e1, e2):
        if not all(k in e[1] for k in ('Dado', 'cuando', 'entonces')): print(hid, 'escenario sin Dado/cuando/entonces:', e[0]); problemas += 1
    for v in vagas:
        if re.search(r'\b' + v + r'\b', (texto + e1[1] + e2[1]).lower()): print(hid, 'palabra vaga:', v); problemas += 1
for r in RNF:
    for v in vagas:
        if re.search(r'\b' + v + r'\b', r[2].lower()): print(r[0], 'palabra vaga:', v); problemas += 1
must = sum(p[1] == 'Must' for p in PRIORIDAD)
print(f'Must: {must} de {len(PRIORIDAD)} = {must/len(PRIORIDAD)*100:.1f} %')
ids = {n[0] for n in NECESIDADES}
trazadas = {t[0] for t in TRAZA}
print('Necesidades sin trazar:', sorted(ids - trazadas) or 'ninguna')
hu_en_traza = set(re.findall(r'HU-\d\d', ' '.join(t[1] for t in TRAZA)))
print('Historias sin necesidad en la matriz:', sorted({h[0] for h in HISTORIAS} - hu_en_traza) or 'ninguna')
print('Problemas de formato o palabras vagas:', problemas)
