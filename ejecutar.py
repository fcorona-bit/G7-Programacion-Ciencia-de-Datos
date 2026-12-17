"""Ejecuta las celdas Python de cada fase en un espacio de nombres independiente."""
from pathlib import Path
import os, json
os.environ['MPLBACKEND']='Agg'
os.chdir(Path(__file__).resolve().parent)
for i in range(1,5):
    ruta=Path(f'F{i}/F{i}.ipynb')
    print(ruta)
    entorno={}
    for celda in json.loads(ruta.read_text(encoding='utf8'))['cells']:
        if celda['cell_type']=='code':
            exec(compile(''.join(celda['source']),str(ruta),'exec'),entorno)

from datetime import datetime
import hashlib, platform
import pandas as pd
import matplotlib, numpy
tabla=pd.read_csv('figuras/ajuste.csv',index_col=0)
brechas=tabla.iloc[:,1]-tabla.iloc[:,0]
assert numpy.allclose(brechas,[10.01410893632268,4.998870773825603])
lineas=[datetime.now().astimezone().isoformat(), platform.system(), 'Python '+platform.python_version(),
        'pandas '+pd.__version__, 'numpy '+numpy.__version__, 'matplotlib '+matplotlib.__version__,
        'F1 a F4 completadas. Brechas en puntos porcentuales: '+str(brechas.round(4).tolist())]
for archivo in sorted(Path('.').glob('F?/*.ipynb'))+[Path('data/y-combinator-companies.csv'),Path('figuras/ajuste.csv')]:
    lineas.append(f'{archivo} {hashlib.sha256(archivo.read_bytes()).hexdigest()}')
Path('docs/ejecucion.txt').write_text('\n'.join(lineas),encoding='utf8')
print('OK F1-F4 | 5.044 empresas | 10,01 -> 5,00 puntos | docs/ejecucion.txt')
