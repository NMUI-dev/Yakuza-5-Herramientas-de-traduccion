# -*- coding: utf-8 -*-
r"""(claude1, 29-11-2026) v1.0.11 del Yakuza 5: pone en los DATOS de la herramienta pública (datos/traducciones.json y el
«es» de datos/textos_extra.json) el español del textos.csv de entrega_en_curso (con las 219 correcciones del 27 al 29-11),
para que «EXTRAER» desde cero y luego «APLICAR» sin tocar nada den exactamente el paquete v1.0.11.
Solo cambia las entradas cuyo español es distinto; copia antes datos/*.json -> trabajo/v1011/datos_antes/.
  python -I -X utf8 datos_v1011.py [--probar]
"""
import csv, json, os, shutil, sys, importlib.util

H = os.path.join('C:' + os.sep, 'Mods', 'yakuza5', 'entrega_en_curso', 'Herramientas para traduccion')
AQUI = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('h', os.path.join(H, 'herramienta_traduccion.py')); h = importlib.util.module_from_spec(_s)
sys.argv, _argv = ['x'], sys.argv; _s.loader.exec_module(h); sys.argv = _argv
csv.field_size_limit(10 ** 9)

filas = list(csv.DictReader(open(os.path.join(H, 'trabajo', 'textos.csv'), encoding='utf-8-sig', newline=''), delimiter=';'))
tr = json.load(open(os.path.join(H, 'datos', 'traducciones.json'), encoding='utf-8'))
ex = json.load(open(os.path.join(H, 'datos', 'textos_extra.json'), encoding='utf-8'))
cambia, nuevas = {}, 0
for f in filas:
    k, es = h.norm(f['ingles']), f['espanol']
    if not es.strip(): continue
    if tr.get(k) != es:
        if k not in tr: nuevas += 1
        cambia[k] = (tr.get(k), es)
# textos_extra.json guarda lo que el PAQUETE pone en cada sitio («Lista» para un «Ready» en femenino...): la herramienta lo
# usa cuando la hoja no cambia respecto a datos. Solo se cambia en los textos CORREGIDOS (su español en datos cambia),
# y con el mismo valor que esa corrección pone (el de la hoja), como hacía «aplicar» antes de poner los datos al día.
n_ex = 0
for x in ex:
    if x.get('es') is None: continue
    k = h.norm(x['t'])
    if k in cambia: n_ex += 1; x['es'] = cambia[k][1]
print(f'traducciones.json: {len(cambia)} entradas cambian ({nuevas} nuevas) | textos_extra.json: {n_ex} «es» cambian')
for k, (a, b) in list(cambia.items())[:5]: print('  ', repr((a or '')[:50]), '->', repr(b[:50]))
if '--probar' in sys.argv: sys.exit(0)
os.makedirs(os.path.join(AQUI, 'datos_antes'), exist_ok=True)
for n in ('traducciones.json', 'textos_extra.json'):
    d = os.path.join(AQUI, 'datos_antes', n)
    if not os.path.exists(d): shutil.copy(os.path.join(H, 'datos', n), d)
for k, (a, b) in cambia.items(): tr[k] = b
json.dump(tr, open(os.path.join(H, 'datos', 'traducciones.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(ex, open(os.path.join(H, 'datos', 'textos_extra.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('datos puestos al día (copia en trabajo/v1011/datos_antes)')
