# Imágenes verticales para Pinterest (1000 x 1500) y CSV para subirlas de golpe.
# Uso: python3 sitios/hacer_pines.py   (después de hacer_paginas.py, que deja las vistas previas en img/)
import csv, os
from PIL import Image, ImageDraw, ImageOps
import importlib.util
spec = importlib.util.spec_from_file_location('pag', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hacer_paginas.py'))
pag = importlib.util.module_from_spec(spec); spec.loader.exec_module(pag)

VIO, PEN, LIL = (61, 36, 102), (242, 194, 48), (233, 225, 246)

def pin(titulo, sub, hoja_webp, destino):
    w, h = 1000, 1500
    im = Image.new('RGB', (w, h), VIO); d = ImageDraw.Draw(im)
    d.text((70, 70), 'Actividades Neurocognitivas', font=pag.fuente('Medium', 34), fill=LIL)
    f = pag.fuente('Bold', 74); y = 140
    for ln in pag.envolver(d, titulo, f, 860):
        d.text((70, y), ln, font=f, fill='white'); y += 86
    f2 = pag.fuente('Medium', 44); y += 16
    for ln in pag.envolver(d, sub, f2, 860):
        d.text((70, y), ln, font=f2, fill=PEN); y += 56
    hoja = Image.open(hoja_webp).convert('RGB')
    disp = h - 150 - (y + 40)
    hw = min(720, int(disp * hoja.width / hoja.height))
    hoja = hoja.resize((hw, int(hoja.height * hw / hoja.width)), Image.LANCZOS)
    hoja = ImageOps.expand(hoja, 4, (215, 204, 235)).convert('RGBA').rotate(-3, expand=True, resample=Image.BICUBIC)
    im.paste(hoja, ((w - hoja.width) // 2, y + 30), hoja)
    d.rounded_rectangle((70, h - 120, w - 70, h - 50), 18, fill=PEN)
    t = 'actividadesneurocognitivas.pages.dev'; ft = pag.fuente('Bold', 36)
    d.text(((w - d.textlength(t, font=ft)) / 2, h - 108), t, font=ft, fill=(29, 26, 36))
    im = im.resize((900, 1350), Image.LANCZOS)
    im.save(destino, 'JPEG', quality=70, optimize=True, progressive=True, subsampling=2)

filas = []
IMG = os.path.join(pag.WEB, 'img')
for e in pag.ENF:
    titulo = f'Fichas de estimulación cognitiva para {e["para"]}'
    sub = f'{e["nmuestra"]} fichas gratis para imprimir, con guía y soluciones'
    pin(titulo, sub, os.path.join(IMG, f'ficha-{e["slug"]}.webp'), os.path.join(IMG, f'pin-{e["slug"]}.jpg'))
    filas.append([titulo, pag.URL + f'img/pin-{e["slug"]}.jpg', 'Fichas de estimulación cognitiva', '',
                  f'{e["desc"]} PDF para imprimir en A4.', pag.URL + e['slug'] + '/', '',
                  f'estimulación cognitiva, fichas para imprimir, {e["corto"].lower()}, actividades para mayores, cuidadores'])
pin('Fichas de estimulación cognitiva gratis en PDF', 'Una muestra para cada enfermedad: Alzheimer, Parkinson, Lewy, ELA y más', os.path.join(IMG, 'ficha-alzheimer.webp'), os.path.join(IMG, 'pin-fichas-gratis.jpg'))
filas.append(['Fichas de estimulación cognitiva gratis en PDF', pag.URL + 'img/pin-fichas-gratis.jpg', 'Fichas de estimulación cognitiva', '',
              'Descarga gratis fichas de estimulación cognitiva para imprimir, una muestra para cada enfermedad, con guía para quien acompaña y soluciones.', pag.URL + 'fichas-gratis/', '',
              'estimulación cognitiva, fichas gratis, pdf, alzheimer, parkinson, cuidadores'])
pin('Estimulación cognitiva en casa: guía para familias', 'Cuánto tiempo, qué nivel y cómo acompañar sin examinar', os.path.join(IMG, 'ficha-parkinson.webp'), os.path.join(IMG, 'pin-guia.jpg'))
filas.append(['Estimulación cognitiva en casa: guía para familias', pag.URL + 'img/pin-guia.jpg', 'Fichas de estimulación cognitiva', '',
              'Cómo hacer estimulación cognitiva en casa con una persona con Alzheimer, Parkinson u otra enfermedad: cuánto tiempo, qué nivel, cómo acompañar y cómo adaptar las fichas.',
              pag.URL + 'guia-estimulacion-cognitiva-en-casa/', '', 'estimulación cognitiva, cuidadores, alzheimer, demencia, guía'])
salida = os.environ.get('CSV_PINES', '/tmp/pines-pinterest.csv')
with open(salida, 'w', newline='', encoding='utf-8') as f:
    wr = csv.writer(f); wr.writerow(['Title', 'Media URL', 'Pinterest board', 'Thumbnail', 'Description', 'Link', 'Publish date', 'Keywords']); wr.writerows(filas)
print(len(filas), 'pines;', salida)
