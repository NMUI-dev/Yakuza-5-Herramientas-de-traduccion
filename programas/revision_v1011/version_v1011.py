# -*- coding: utf-8 -*-
r"""(claude1, 29-11-2026) Pone el número 1.0.11 en los textos de entrega_en_curso (instalador, .bat, LEEME, guía de la
herramienta) y cambia en el LEEME el bloque «ARREGLOS EN CURSO» por «CAMBIOS EN LA v1.0.11». Se niega si algo no está.
  python -I -X utf8 version_v1011.py
"""
import os, sys

E = os.path.join('C:' + os.sep, 'Mods', 'yakuza5', 'entrega_en_curso')


def cambiar(rel, pares, bom=True):
    p = os.path.join(E, rel); s = open(p, encoding='utf-8-sig', newline='').read()
    for a, b in pares:
        if a not in s: sys.exit(f'ALTO: en {rel} no está {a!r}')
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='').write(s)


NUEVO = """CAMBIOS EN LA v1.0.11 (29-11-2026)
- Subtítulo cortado: el juego solo enseña 128 letras de cada subtítulo de escena (las tildes y la ñ cuentan doble).
  «...un sueño perdido hace mucho t» (escenas A1040 y A1050) pasa a «...verás que todos persiguen un sueño perdido hace
  tiempo.». Revisados los 4.785 subtítulos de escena: era el único que se pasaba.
- Género (avisos de Facebook y Steam): revisadas todas las frases en las que alguien habla de sí mismo o de quien
  escucha con una palabra que cambia con el sexo («estoy seguro/segura», «cansado/cansada»...), mirando QUIÉN habla de
  verdad en cada conversación (el juego lo guarda en cada frase), el modelo 3D y la animación de cada personaje.
  * 13 en escenas: Mirei Park ahora dice «estoy segura» y «estoy sorprendida»; Kiryu ya no le dice «Estoy segura» a
    Haruka ni «Cuando estés lista» a Aizawa; el presentador del Princess League le habla al público en plural.
  * 134 en conversaciones: Haruka («llenísima», «grosera»), Akiyama, Shion, Hinata, Honoka, el presidente de Watami
    (hombre: salía como mujer por llamarse Sawamura como Haruka), Christina (habla afeminado: «querida»)...
  * Nombres según el sexo de quien habla: «Compradora astuta», «Bailarina» en el baile de Haruka y «Date» (el apellido
    de Makoto Date; salía «Fecha»).
  * 49 frases en NEUTRO para personajes de los que el juego no dice si son hombre o mujer («Estoy seguro» -> «No
    tengo duda», «Para ser honesto» -> «La verdad»): así no pueden salir con el sexo equivocado.
- 16 subtítulos de escena demasiado anchos partidos en dos renglones (sin cambiar el texto); en el Princess League,
  «a la afortunada ganadora».
- La presentación de Masaru Watase (imagen encima de la escena) estaba en inglés: ahora en español.
- El audio de las escenas no lo toca la traducción: no lleva ningún archivo de sonido ni de vídeo y los tiempos de
  los 4.785 subtítulos son los del juego.
- Actualizar desde la v1.0.10 o anterior: PRIMERO quita la anterior (su «INSTALAR o QUITAR.bat», opción 2) y luego
  instala esta.

"""
p = os.path.join(E, 'LEEME.txt'); s = open(p, encoding='utf-8-sig', newline='').read()
cab = 'YAKUZA 5 REMASTERED - TRADUCCIÓN AL ESPAÑOL v1.0.10 + ARREGLOS EN CURSO (sin versión todavía)'
if cab not in s or 'ARREGLOS EN CURSO (desde' not in s or 'CAMBIOS EN LA v1.0.10' not in s: sys.exit('ALTO: el LEEME no es el esperado')
s = s.replace(cab, 'YAKUZA 5 REMASTERED - TRADUCCIÓN AL ESPAÑOL v1.0.11 (29-11-2026)', 1)
i, j = s.index('ARREGLOS EN CURSO (desde'), s.index('CAMBIOS EN LA v1.0.10')
s = s[:i] + NUEVO.replace('\n', '\r\n') + s[j:]
a = '«Yakuza 5 - Herramientas para traduccion v1.0.10»'
if a not in s: sys.exit('ALTO: el LEEME no nombra las herramientas v1.0.10')
s = s.replace(a, '«Yakuza 5 - Herramientas para traduccion v1.0.11»')
open(p, 'w', encoding='utf-8-sig', newline='').write(s)
cambiar('instalar.ps1', [('$VERSION = "1.0.10 + arreglos en curso (27-11-2026)"', '$VERSION = "1.0.11"')])
cambiar('INSTALAR o QUITAR.bat', [('v1.0.10 + arreglos en curso: instalar o quitar', 'v1.0.11: instalar o quitar')], bom=False)
cambiar(os.path.join('Herramientas para traduccion', 'COMO_USAR.txt'),
        [('YAKUZA 5 REMASTERED (v1.0.10 + arreglos en curso)', 'YAKUZA 5 REMASTERED (v1.0.11)'),
         ('los mismos textos que el paquete en curso.', 'los mismos textos que el paquete v1.0.11.')])
print('versión 1.0.11 puesta')
