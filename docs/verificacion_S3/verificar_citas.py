import sys, importlib
from transcripcion import TRANSCRIPCION, PALABRAS
mod = importlib.import_module(sys.argv[1])
print('Palabras de la transcripción:', PALABRAS)
malas = 0
for nid, _, cita, _ in mod.NECESIDADES:
    ok = cita in TRANSCRIPCION
    malas += not ok
    print(('OK   ' if ok else 'NO ESTÁ ') + nid + ': «' + cita + '»')
print('Citas que no aparecen tal cual:', malas)
