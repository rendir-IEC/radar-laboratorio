# Páginas por enfermedad de Actividades Neurocognitivas, imágenes para compartir y mapa del sitio.
# Uso: python3 sitios/hacer_paginas.py
# Lee las muestras gratuitas ya copiadas en la web (muestra-gratis-*.pdf) para sacar la vista previa y los títulos de las fichas.
import html, json, os, re, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageOps

AQUI = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(AQUI, 'actividadesneurocognitivas')
URL = 'https://actividadesneurocognitivas.pages.dev/'
FUENTES = os.path.join(AQUI, 'fuentes')
HOY = '2026-12-01'
PRECIO = '1,99 €'

# Productos de Payhip: (enfermedad, fase, estudios) -> código
TIENDA = {'0|dcl|bas': 'tDAjy', '0|dcl|sup': '8MKX5', '0|leve|bas': 'N4Opi', '0|leve|sup': 'rLoGZ', '0|mod|bas': 'gG6He', '0|mod|sup': 'n57ga', '1|dcl|bas': '9iJkZ', '1|dcl|sup': 'g2oRT', '1|leve|bas': '9r56D', '1|leve|sup': 'Y4cxr', '1|mod|bas': 'd5HZY', '1|mod|sup': 'TGpSd', '2|dcl|bas': '0mVT2', '2|dcl|sup': 'lgE6y', '2|leve|bas': 'ksdiv', '2|leve|sup': 'JtzuP', '2|mod|bas': 'SP8qp', '2|mod|sup': 'Pksp9', '3|dcl|bas': 'Lnz5m', '3|dcl|sup': 'SQ1YM', '3|leve|bas': 'eUKut', '3|leve|sup': 'htAoZ', '3|mod|bas': 'JPOuf', '3|mod|sup': '0N7cf', '4|dcl|bas': 'ONZv5', '4|dcl|sup': 'XAfon', '4|leve|bas': 'kF3lL', '4|leve|sup': '8kQVP', '4|mod|bas': 'dIBNm', '4|mod|sup': 'AP8gz', '5|dcl|bas': 'lgqP0', '5|dcl|sup': 'eEwyW', '5|leve|bas': '1paLl', '5|leve|sup': 'zlS3s', '5|mod|bas': 'J35hU', '5|mod|sup': 'ShA07', '6|dcl|bas': 'hLMDf', '6|dcl|sup': 'zbxcM', '6|leve|bas': 'xgpdr', '6|leve|sup': '56xMQ', '6|mod|bas': 'IwQSz', '6|mod|sup': 'L10cj', '7|dcl|bas': 'OBnIv', '7|dcl|sup': 'Adbqy', '7|leve|bas': 'FPzJA', '7|leve|sup': 'OQsK4', '7|mod|bas': '3RCmq', '7|mod|sup': 'lY0dD', '8|dcl|bas': 'krEVj', '8|dcl|sup': 'o0XZh', '8|leve|bas': 'Re8K2', '8|leve|sup': 'CANxS', '8|mod|bas': 'P9m0c', '8|mod|sup': 'uh9Bb', '9|dcl|bas': 'CwkTS', '9|dcl|sup': 'HRolZ', '9|leve|bas': 'bR5EP', '9|leve|sup': 'vTMrb', '9|mod|bas': 'OqY8F', '9|mod|sup': '1sN6M', '10|dcl|bas': 'T18lM', '10|dcl|sup': 'GfjJb', '10|leve|bas': 'wmEPi', '10|leve|sup': 'ZRIWN', '10|mod|bas': 'yEgOI', '10|mod|sup': 'e5gDi'}

LOTES = {0: '6v7Q3', 1: 'Lv8ox', 2: 'cSvsF', 3: 'ozMj8', 4: 'DpPZy', 5: '9nb2Z', 6: 'TObl8', 7: 'oEYAr', 8: 'Y7nsG', 9: 'qfNSy', 10: 'On9fh'}
PRECIO_LOTE = '8,99 €'

FASES = [('dcl', 'Deterioro leve', 'Hace casi todo solo, con algunos olvidos o despistes. Las fichas con más reto: textos largos, recordar a la media hora y problemas de varios pasos.'),
         ('leve', 'Demencia leve', 'Empieza a necesitar ayuda con las tareas complicadas. Fichas de dos o tres partes, con pistas para quien acompaña.'),
         ('mod', 'Demencia moderada', 'Necesita ayuda para muchas cosas del día a día. Fichas más cortas, con menos elementos y más apoyos.')]
ESTUDIOS = [('bas', 'Estudios básicos', 'Lee textos cortos y hace las cuentas de la compra.'),
            ('sup', 'Estudios medios o superiores', 'Textos más largos, más cálculo y problemas de varios pasos.')]

# n: índice en la tienda; nombre corto; nombre para el título; qué suele afectar; cómo se adaptan; consejo; descripción para buscadores
ENF = [
    dict(n=0, slug='alzheimer', corto='Alzheimer', para='Alzheimer', muestra='muestra-gratis-alzheimer-leve.pdf', nmuestra=5,
         afecta='Lo primero que suele notarse es la memoria de lo reciente: lo que ha pasado hoy, dónde ha dejado las cosas, lo que le acaban de contar. Con el tiempo cuesta más orientarse en el día y en el lugar, encontrar las palabras y organizar tareas. Los recuerdos antiguos suelen aguantar más.',
         adapta=['Orientación y memoria todas las semanas: el calendario, el reloj, recados y listas para recordar.',
                 'Recuerdos de su vida y objetos de antes, para apoyarse en lo que mejor conserva.',
                 'La misma rutina cada semana: lunes orientación, martes memoria, miércoles atención, jueves lenguaje y viernes cálculo.',
                 'Ejercicios parecidos a tareas reales: la compra, una cita médica, una receta, un horario de autobús.'],
         consejo=('Recordar sin examinar', 'Si un día no le sale algo, no lo corrijáis como en un examen: dad una pista pequeña y seguid. Las fichas de recuerdos son una buena excusa para hablar de su vida, sin prisa.'),
         desc='Fichas para imprimir pensadas para el Alzheimer: orientación y memoria cada semana, recuerdos de su vida y tareas reales. Por fase y estudios. Muestra gratis.'),
    dict(n=1, slug='parkinson', corto='Parkinson', para='Parkinson',
         afecta='Además del temblor y la rigidez, el Parkinson suele afectar a la atención, a la rapidez para pensar, a organizar los pasos de una tarea y a la visión del espacio. A veces la memoria falla más por falta de atención que por olvido. Escribir puede costar: la letra se hace pequeña y se cansa la mano.',
         adapta=['Nada se cronometra: cada uno va a su ritmo.',
                 'Donde habría que copiar o dibujar, se rodea: los datos de una cita se rodean en vez de copiarlos, y se elige el reloj que marca la hora en vez de dibujar las agujas.',
                 'Las notas y los recuerdos se pueden dictar a quien acompaña.',
                 'La guía recomienda hacer las fichas en su mejor momento de la medicación.'],
         consejo=('Sin prisa y sin tiempo', 'Si escribir le cuesta o la letra se hace pequeña, que conteste rodeando, señalando o en voz alta, y anotad vosotros la respuesta: lo que cuenta es pensar, no escribir. Elegid la hora del día en que mejor está.'),
         desc='Fichas de estimulación cognitiva para Parkinson: nada cronometrado, se rodea en vez de copiar y se puede dictar. Por fase y estudios. Muestra gratis en PDF.'),
    dict(n=2, slug='cuerpos-de-lewy', corto='Cuerpos de Lewy', para='demencia con cuerpos de Lewy',
         afecta='La atención y el estado de alerta cambian mucho de un día a otro, e incluso dentro del mismo día. También suele afectar a la percepción visual: calcular distancias, reconocer formas o distinguir figuras. Puede haber alucinaciones visuales y síntomas parecidos a los del Parkinson.',
         adapta=['Fichas visualmente limpias: sin líneas que se crucen, sin rejillas densas y sin figuras ambiguas.',
                 'Menos elementos en las tareas de buscar y tachar.',
                 'Una pauta para los días malos: hacer solo la primera parte y dejar el resto para otro momento.',
                 'Fotos reales y claras, nada de dibujos confusos.'],
         consejo=('Días buenos y días malos', 'En un día malo, haced solo la primera parte de la ficha y dejad el resto. Si ve cosas que no están, no discutáis: cambiad de actividad con calma y comentadlo con su médico.'),
         desc='Fichas para imprimir para demencia con cuerpos de Lewy: hojas limpias, sin líneas cruzadas ni figuras ambiguas, y pauta para los días malos. Muestra gratis.'),
    dict(n=3, slug='demencia-frontotemporal', corto='Frontotemporal', para='demencia frontotemporal',
         afecta='Al principio suele afectar más a la conducta y a la organización que a la memoria: planificar, frenar un impulso, cambiar de tarea, ponerse en el lugar del otro o reconocer emociones. Es frecuente contestar muy deprisa o salirse del tema.',
         adapta=['Secuencias para ordenar y categorías para clasificar, que trabajan la organización.',
                 'Una ficha de emociones y situaciones de la vida diaria.',
                 'Una pauta en la guía para frenar la respuesta impulsiva: leer la pregunta entera en voz alta antes de contestar.',
                 'Instrucciones cortas, una cosa cada vez.'],
         consejo=('Antes de contestar', 'Pedidle que lea la pregunta entera en voz alta antes de responder, y volved a la tarea con frases cortas y sin reñir. Si se sale del tema, reconducid con calma.'),
         desc='Fichas de estimulación cognitiva para demencia frontotemporal: secuencias, categorías, emociones y pautas para frenar la respuesta impulsiva. Muestra gratis.'),
    dict(n=4, slug='afasia-progresiva-primaria', corto='Afasia progresiva primaria', para='afasia progresiva primaria',
         afecta='Lo que más se resiente es el lenguaje: encontrar las palabras, entender frases largas o construirlas, según la variante. La memoria del día a día y la orientación suelen conservarse mejor al principio.',
         adapta=['En las fichas de memoria y de lenguaje casi todo se contesta eligiendo entre opciones, rodeando o uniendo, sin tener que buscar la palabra.',
                 'Instrucciones claras y frases cortas.',
                 'Si se comunica mejor señalando o con gestos, también vale, y la guía lo explica.'],
         consejo=('Sin tener que buscar la palabra', 'Dejadle tiempo y no completéis vosotros sus frases. Si se comunica mejor señalando o con gestos, también vale: lo importante es que piense y participe.'),
         desc='Fichas para imprimir para afasia progresiva primaria: en memoria y lenguaje se contesta eligiendo, rodeando o uniendo, sin buscar la palabra. Muestra gratis.'),
    dict(n=5, slug='demencia-vascular', corto='Vascular o mixta', para='demencia vascular o mixta',
         afecta='Depende de la zona del cerebro afectada, pero suele notarse más lentitud para pensar, dificultad para mantener la atención y para organizar tareas. La memoria puede estar menos afectada que en el Alzheimer. En la demencia mixta se suman los dos cuadros.',
         adapta=['Atención y organización con instrucciones claras, de una en una.',
                 'En las fichas de atención se apunta el tiempo que tarda: no para correr, sino para ver cómo va de un día a otro.',
                 'Cálculo y orientación con tareas de la vida diaria.'],
         consejo=('Rapidez poco a poco', 'En las fichas de atención, apuntad en el margen cuánto tarda en la primera parte. No es una carrera: sirve para comparar con otro día. Dad las instrucciones de una en una.'),
         desc='Fichas de estimulación cognitiva para demencia vascular o mixta: atención y organización con instrucciones claras, y el tiempo apuntado para ver cómo va. Muestra gratis.'),
    dict(n=6, slug='huntington', corto='Huntington', para='enfermedad de Huntington',
         afecta='Además de los movimientos involuntarios, la enfermedad de Huntington suele afectar a la organización, a la rapidez para pensar y a la atención. Cambiar de tarea o hacer dos cosas a la vez cuesta más.',
         adapta=['Tareas más cortas: un nivel menos de carga que en otras enfermedades.',
                 'Nada se cronometra.',
                 'Donde haría falta escribir mucho, se rodea, se señala o se contesta en voz alta, y quien acompaña lo apunta.'],
         consejo=('Espacio y calma', 'Si los movimientos le dificultan escribir, que conteste rodeando, señalando o en voz alta, y anotad vosotros la respuesta. Una cosa cada vez.'),
         desc='Fichas para imprimir para la enfermedad de Huntington: tareas cortas, nada cronometrado y respuestas rodeando o en voz alta. Por fase y estudios. Muestra gratis.'),
    dict(n=7, slug='esclerosis-multiple', corto='Esclerosis múltiple', para='esclerosis múltiple',
         afecta='En la esclerosis múltiple lo más frecuente es la lentitud para procesar la información, la memoria de trabajo (retener algo mientras se hace otra cosa) y la fatiga, que lo condiciona todo. Cada persona es distinta: hay quien solo nota algo de lentitud y quien tiene más dificultades.',
         adapta=['La guía propone partir cada ficha en dos ratos, con un descanso en medio.',
                 'La primera semana es más suave y la dificultad sube poco a poco (en el nivel más sencillo ya es suave desde el principio).',
                 'Memoria de trabajo y atención con tareas reales.'],
         consejo=('Descansos', 'La fatiga cuenta mucho. Partid cada ficha en dos ratos con un descanso de unos minutos, y elegid el momento del día con más energía.'),
         desc='Fichas de estimulación cognitiva para esclerosis múltiple: cada ficha en dos ratos con descanso y una primera semana más suave. Por nivel y estudios. Muestra gratis.'),
    dict(n=8, slug='ela', corto='ELA', para='ELA',
         afecta='La ELA afecta sobre todo al movimiento, pero en parte de las personas también cambian el lenguaje, la organización o la conducta. Hablar y escribir pueden costar por la debilidad, no por falta de ideas.',
         adapta=['Donde haría falta escribir mucho, se contesta rodeando, señalando o en voz alta.',
                 'Quien acompaña apunta las respuestas, y las notas se dictan.',
                 'Si hablar fatiga, vale señalar con el dedo o con la mirada.'],
         consejo=('Sin necesidad de escribir', 'Que conteste señalando, rodeando o en voz alta, y anotad vosotros la respuesta. Si se fatiga al hablar, vale señalar con el dedo o con la mirada.'),
         desc='Fichas para imprimir para ELA: se contesta rodeando, señalando o en voz alta, y quien acompaña lo apunta. Por fase y estudios, con guía. Muestra gratis.'),
    dict(n=9, slug='paralisis-supranuclear', corto='Parálisis supranuclear', para='parálisis supranuclear y otros parkinsonismos',
         afecta='En la parálisis supranuclear progresiva y otros parkinsonismos atípicos suele haber lentitud para pensar y dificultad para organizarse. En la parálisis supranuclear, además, cuesta mover la vista arriba y abajo, lo que complica leer una hoja entera.',
         adapta=['Menos cosas por hoja.',
                 'Filas horizontales en lugar de columnas largas o líneas que se cruzan.',
                 'Rodear en vez de escribir mucho.',
                 'La guía explica cómo poner la hoja a la altura de los ojos y tapar lo que no se está trabajando.'],
         consejo=('La hoja a la altura de los ojos', 'Poned la hoja de pie, en un atril o una carpeta inclinada, a la altura de los ojos, y tapad con otra hoja lo que no esté trabajando.'),
         desc='Fichas de estimulación cognitiva para parálisis supranuclear y otros parkinsonismos: menos cosas por hoja, filas horizontales y rodear en vez de escribir. Muestra gratis.'),
    dict(n=10, slug='sin-diagnostico', corto='Aún sin diagnóstico', para='personas aún sin diagnóstico',
         afecta='Si notáis despistes u olvidos más de lo esperado para su edad pero todavía no hay diagnóstico, estas fichas sirven para mantener la mente activa mientras tanto. No sirven para diagnosticar: si los cambios os preocupan, lo primero es consultar con su médico.',
         adapta=['Fichas de mantenimiento con algo de reto.',
                 'Las mismas áreas que el resto: orientación, memoria, atención, lenguaje y cálculo.',
                 'Una hoja de registro para apuntar cómo va y llevarla a la consulta.'],
         consejo=('Mientras llega el diagnóstico', 'Si notáis cambios claros en la memoria o en el día a día, apuntadlos en el registro y llevadlo a la consulta.'),
         desc='Fichas para imprimir para quien nota olvidos y aún no tiene diagnóstico: mantenimiento con algo de reto y registro para la consulta. Muestra gratis en PDF.'),
]
ADAPTADAS = {'alzheimer': 'adaptadas al Alzheimer', 'parkinson': 'adaptadas al Parkinson', 'cuerpos-de-lewy': 'adaptadas a la demencia con cuerpos de Lewy', 'demencia-frontotemporal': 'adaptadas a la demencia frontotemporal', 'afasia-progresiva-primaria': 'adaptadas a la afasia progresiva primaria', 'demencia-vascular': 'adaptadas a la demencia vascular o mixta', 'huntington': 'adaptadas a la enfermedad de Huntington', 'esclerosis-multiple': 'adaptadas a la esclerosis múltiple', 'ela': 'adaptadas a la ELA', 'paralisis-supranuclear': 'adaptadas a la parálisis supranuclear y otros parkinsonismos', 'sin-diagnostico': 'para quien nota olvidos y aún no tiene diagnóstico'}
for e in ENF:
    e['a'] = ADAPTADAS[e['slug']]
    e.setdefault('muestra', f'muestra-gratis-{e["slug"]}.pdf'); e.setdefault('nmuestra', 3)

H = lambda s: html.escape(s, quote=True)

# Páginas con versión en inglés (hacer_paginas_en.py): enlaces hreflang en las dos direcciones.
ALT_EN = {'': 'en/', 'alzheimer': 'en/alzheimers/', 'parkinson': 'en/parkinsons/', 'fichas-gratis': 'en/free-samples/'}
def alternas(url_es, clave):
    if clave not in ALT_EN: return ''
    return (f'<link rel="alternate" hreflang="es" href="{url_es}">\n<link rel="alternate" hreflang="en" href="{URL}{ALT_EN[clave]}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{url_es}">\n')

def fichas_muestra(pdf):
    t = subprocess.run(['pdftotext', '-raw', os.path.join(WEB, pdf), '-'], capture_output=True, text=True, check=True).stdout
    vistos, out = set(), []
    for m in re.finditer(r'^\f?(?:Semana \d\. )?Ficha (\d+) de (?:20|5): ([^\n,]+?)(?:, hoja \d de \d)?\n([^\n]+)\n', t, re.M):
        n, area, tit = m.group(1), m.group(2).strip(), m.group(3).strip()
        if n in vistos: continue
        vistos.add(n); out.append((area, tit))
    return out

def preview(pdf, pagina, destino, ancho=620):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftoppm', '-r', '110', '-png', '-singlefile', '-f', str(pagina), '-l', str(pagina), os.path.join(WEB, pdf), os.path.join(d, 'p')], check=True)
        im = Image.open(os.path.join(d, 'p.png')).convert('RGB')
    im = im.resize((ancho, int(im.height * ancho / im.width)), Image.LANCZOS)
    im.save(destino, 'WEBP', quality=78, method=6)
    return im

def fuente(peso, tam):
    return ImageFont.truetype(os.path.join(FUENTES, f'Lexend-{peso}.ttf'), tam)

def envolver(draw, texto, f, ancho):
    lineas, actual = [], ''
    for p in texto.split():
        prueba = (actual + ' ' + p).strip()
        if draw.textlength(prueba, font=f) <= ancho: actual = prueba
        else: lineas.append(actual); actual = p
    if actual: lineas.append(actual)
    return lineas

def imagen_compartir(titulo, sub, hoja, destino, w=1200, h=630):
    VIO, PEN = (61, 36, 102), (242, 194, 48)
    im = Image.new('RGB', (w, h), VIO); d = ImageDraw.Draw(im)
    d.text((64, 52), 'Actividades Neurocognitivas', font=fuente('Medium', 30), fill=(233, 225, 246))
    f = fuente('Bold', 58); y = 120
    for ln in envolver(d, titulo, f, 640):
        d.text((64, y), ln, font=f, fill='white'); y += 68
    f2 = fuente('Medium', 31); y += 14
    for ln in envolver(d, sub, f2, 640):
        d.text((64, y), ln, font=f2, fill=PEN); y += 42
    d.text((64, h - 70), 'actividadesneurocognitivas.pages.dev', font=fuente('Regular', 26), fill=(215, 204, 235))
    pg = hoja.copy(); pg = pg.resize((380, int(pg.height * 380 / pg.width)), Image.LANCZOS)
    pg = ImageOps.expand(pg, 3, (215, 204, 235)).convert('RGBA').rotate(-5, expand=True, resample=Image.BICUBIC)
    im.paste(pg, (w - pg.width - 40, 46), pg)
    im.save(destino, 'JPEG', quality=72, optimize=True, progressive=True)

def pagina(e):
    slug, corto = e['slug'], e['corto']
    url = URL + slug + '/'
    titulo = f'Fichas de estimulación cognitiva para {e["para"]}'
    os.makedirs(os.path.join(WEB, slug), exist_ok=True); os.makedirs(os.path.join(WEB, 'img'), exist_ok=True)
    hoja = preview(e['muestra'], 4 if slug != 'alzheimer' else 3, os.path.join(WEB, 'img', f'ficha-{slug}.webp'))
    imagen_compartir(titulo, f'Para imprimir. Muestra gratis de {e["nmuestra"]} fichas.', hoja, os.path.join(WEB, 'img', f'compartir-{slug}.jpg'))
    fichas = fichas_muestra(e['muestra'])
    filas = ''
    for k, fase, txt in FASES:
        celdas = ''.join(f'<td data-l="{est}"><a class="btn v buy" href="https://payhip.com/b/{TIENDA[f"{e["n"]}|{k}|{ke}"]}" aria-label="Comprar el pack de {H(e["para"])}, {fase.lower()}, {est.lower()}, por {PRECIO}">Comprar, {PRECIO}</a></td>' for ke, est, _ in ESTUDIOS)
        filas += f'<tr><th scope="row"><b>{fase}</b><span class="sm">{txt}</span></th>{celdas}</tr>\n'
    otras = ''.join(f'<li><a href="/{o["slug"]}/">{H(o["corto"])}</a></li>' for o in ENF if o is not e)
    lista_muestra = ''.join(f'<li>{H(a)}: {H(t)}</li>' for a, t in fichas)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': URL},
                                                         {'@type': 'ListItem', 'position': 2, 'name': corto, 'item': url}]},
        {'@type': 'Product', 'name': f'Pack de fichas de estimulación cognitiva para {e["para"]}', 'description': e['desc'],
         'image': URL + f'img/compartir-{slug}.jpg', 'creator': {'@type': 'Person', 'name': '[[AUTORA]]', 'jobTitle': 'Logopeda y neuropsicóloga'}, 'brand': {'@type': 'Brand', 'name': 'Actividades Neurocognitivas'},
         'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'EUR', 'lowPrice': '1.99', 'highPrice': '8.99', 'offerCount': 7,
                    'availability': 'https://schema.org/InStock', 'url': url}}]}
    adapta = ''.join(f'<li>{H(a)}</li>' for a in e['adapta'])
    doc = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H(titulo)}, PDF para imprimir | Actividades Neurocognitivas</title>
<meta name="description" content="{H(e['desc'])}">
<link rel="canonical" href="{url}">
{alternas(url, slug)}<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Actividades Neurocognitivas">
<meta property="og:title" content="{H(titulo)}">
<meta property="og:description" content="{H(e['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}img/compartir-{slug}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#3d2466">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/estilo.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<nav>
  <a class="logo" href="/"><svg viewBox="0 0 30 30" aria-hidden="true"><rect x="4" y="3" width="20" height="25" rx="3" fill="#fff"/><path d="M9 10h10M9 15h10M9 20h6" stroke="#3d2466" stroke-width="2.2" stroke-linecap="round"/><path d="M20 26l7-12 2.5 1.4-7 12-3 1z" fill="#f2c230"/></svg>Actividades Neurocognitivas</a>
  <a class="l" href="#packs">Elegir pack</a>
  <a class="l" href="#muestra">Muestra gratis</a>
  <a class="l" href="/#enfermedades">Otras enfermedades</a>
</nav>

<header class="hero band">
  <div class="in hero2">
    <div>
      <p class="crumbs"><a href="/">Inicio</a> / {H(corto)}</p>
      <h1>{H(titulo)}</h1>
      <p class="sub">Fichas para imprimir en casa o en el centro, {H(e['a'])}. Cada pack trae 20 fichas para un mes, la guía para quien acompaña y las soluciones, por {PRECIO}.</p>
      <div class="cta"><a class="btn y" href="/{e['muestra']}" download>Descargar {e['nmuestra']} fichas gratis</a><a class="btn o" href="#packs">Elegir su pack</a></div>
      <p class="note">La muestra es un PDF, sin registro y sin dejar el correo. Fichas preparadas por [[AUTORA]], logopeda y neuropsicóloga.</p>
    </div>
    <img class="hoja" src="/img/ficha-{slug}.webp" width="{hoja.width}" height="{hoja.height}" alt="Una de las fichas de la muestra gratuita para {H(e['para'])}">
  </div>
</header>

<section class="band">
  <div class="in cols">
    <div>
      <h2>Qué suele costar más</h2>
      <p class="lead">{H(e['afecta'])}</p>
    </div>
    <div>
      <h2>Cómo están adaptadas las fichas</h2>
      <ul class="inside big">{adapta}</ul>
    </div>
  </div>
</section>

<section class="band alt" id="packs">
  <div class="in">
    <h2>Elige su pack</h2>
    <p class="lead">Hay seis packs para {H(e['para'])}: tres fases y dos niveles de estudios. Cada uno trae tres PDF, uno por edad (menos de 65, de 65 a 80 y más de 80 años), porque cambian los nombres de las historias y los hechos de su época. Se descarga al momento.</p>
    <div class="three"><table class="packs">
      <thead><tr><th scope="col">Fase</th>{''.join(f'<th scope="col">{est}<span class="sm">{txt}</span></th>' for _, est, txt in ESTUDIOS)}</tr></thead>
      <tbody>
{filas}      </tbody>
    </table></div>
    <div class="lote"><div><b>Lote completo: los 6 packs por {PRECIO_LOTE}</b><span>Las tres fases y los dos niveles de estudios, 120 fichas. Sueltos sumarían 11,94 €. Pensado para centros, terapeutas y familias que quieren tener todos los niveles a mano.</span></div><a class="btn y" href="https://payhip.com/b/{LOTES[e['n']]}">Comprar el lote, {PRECIO_LOTE}</a></div>
    <p class="note" style="margin-top:14px">¿Dudas con la fase? La indica su neurólogo o su médico. Si no lo tenéis claro, probad antes la muestra gratis, que es de demencia leve: si le resulta muy fácil, mirad la fila de deterioro leve; si le cuesta mucho, la de demencia moderada.</p>
  </div>
</section>

<section class="band" id="muestra">
  <div class="in cols">
    <div>
      <h2>Muestra gratis: {e['nmuestra']} fichas para {H(e['para'])}</h2>
      <p class="lead">{'Para demencia leve y estudios básicos, con la guía para quien acompaña, las soluciones y la hoja de registro.' if slug == 'alzheimer' else 'Fichas del pack de demencia leve y estudios básicos, con la guía para quien acompaña y las soluciones.'} Para imprimir en A4.</p>
      <ul class="inside">{lista_muestra}</ul>
      <p style="margin-top:18px"><a class="btn y" href="/{e['muestra']}" download>Descargar la muestra (PDF)</a></p>
    </div>
    <div>
      <h2>Qué trae cada pack</h2>
      <ul class="inside">
        <li>20 fichas para 4 semanas, una al día de lunes a viernes, de 20 a 30 minutos.</li>
        <li>Orientación, memoria, atención, lenguaje y cálculo, con tareas de la vida diaria.</li>
        <li>Una guía corta para quien acompaña, con consejos para {H(e['para'])}.</li>
        <li>Las soluciones de todas las fichas y una hoja de registro del mes.</li>
        <li>Tres PDF, uno por edad. Puedes imprimir todas las copias que necesites para la persona o para tu centro.</li>
      </ul>
    </div>
  </div>
</section>

<section class="band alt">
  <div class="in cols">
    <div>
      <h2>Un consejo para quien acompaña</h2>
      <p class="lead"><b>{H(e['consejo'][0])}.</b> {H(e['consejo'][1])}</p>
      <p class="lead">Y siempre: una ficha al día, en un sitio tranquilo y con buena luz, con sus gafas puestas. Lo importante es hacerlo, no acertar. Si se cansa o se enfada, parad y seguid otro día.</p>
      <p class="lead">Más ideas en nuestra <a href="/guia-estimulacion-cognitiva-en-casa/">guía de estimulación cognitiva en casa</a>.</p>
    </div>
    <div>
      <h2>Preguntas frecuentes</h2>
      <details><summary>¿Cómo lo recibo?</summary><p>Al pagar en nuestra tienda de Payhip te aparece el enlace de descarga y te llega también por correo. Son tres PDF, uno por edad: usa el que encaje con la persona.</p></details>
      <details><summary>¿Puedo imprimirlo varias veces?</summary><p>Sí, todas las copias que necesites para la persona o para tu centro. Lo que no se permite es revender el PDF ni compartirlo.</p></details>
      <details><summary>¿Sustituye a la terapia?</summary><p>No. Es material de estimulación cognitiva para hacer en casa o en el centro. No cura ni frena la enfermedad, no es un producto sanitario y no sustituye la valoración ni el tratamiento de los profesionales que la atienden.</p></details>
      <details><summary>¿Y si no acierto con el nivel?</summary><p>Prueba primero la muestra gratis. Al final de cada pack hay una hoja de registro: si casi todo sale bien y sin ayuda, el mes siguiente puede ser de un nivel con más reto; si casi todo cuesta mucho, de uno con más apoyos.</p></details>
    </div>
  </div>
</section>

<section class="band">
  <div class="in">
    <h2 style="font-size:26px">Fichas para otras enfermedades</h2>
    <ul class="otras">{otras}</ul>
  </div>
</section>

<footer class="band">
  <div class="in">
    <div>
      <p style="font-weight:700;font-size:19px;color:#fff">Actividades Neurocognitivas</p>
      <p style="margin-top:8px">Fichas de estimulación cognitiva para imprimir. No es un producto sanitario y no sustituye la atención profesional.</p>
    </div>
    <div>
      <p><a href="/">Inicio</a> | <a href="/aviso-legal">Aviso legal</a> | <a href="/condiciones">Condiciones de venta</a> | <a href="/desistimiento">Desistimiento</a> | <a href="/privacidad">Privacidad</a></p>
    </div>
  </div>
</footer>
</body>
</html>
'''
    open(os.path.join(WEB, slug, 'index.html'), 'w', encoding='utf-8').write(doc)
    return url

NAV = '''<nav>
  <a class="logo" href="/"><svg viewBox="0 0 30 30" aria-hidden="true"><rect x="4" y="3" width="20" height="25" rx="3" fill="#fff"/><path d="M9 10h10M9 15h10M9 20h6" stroke="#3d2466" stroke-width="2.2" stroke-linecap="round"/><path d="M20 26l7-12 2.5 1.4-7 12-3 1z" fill="#f2c230"/></svg>Actividades Neurocognitivas</a>
  <a class="l" href="/fichas-gratis/">Fichas gratis</a>
  <a class="l" href="/guia-estimulacion-cognitiva-en-casa/">Guía para familias</a>
  <a class="l" href="/#enfermedades">Enfermedades</a>
</nav>'''

PIE = '''<footer class="band">
  <div class="in">
    <div>
      <p style="font-weight:700;font-size:19px;color:#fff">Actividades Neurocognitivas</p>
      <p style="margin-top:8px">Fichas de estimulación cognitiva para imprimir. No es un producto sanitario y no sustituye la atención profesional.</p>
    </div>
    <div>
      <p><a href="/">Inicio</a> | <a href="/fichas-gratis/">Fichas gratis</a> | <a href="/aviso-legal">Aviso legal</a> | <a href="/condiciones">Condiciones de venta</a> | <a href="/desistimiento">Desistimiento</a> | <a href="/privacidad">Privacidad</a></p>
    </div>
  </div>
</footer>'''

def cabeza(titulo, desc, url, ld, img='img/compartir.jpg', tipo='website', alt=''):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H(titulo)} | Actividades Neurocognitivas</title>
<meta name="description" content="{H(desc)}">
<link rel="canonical" href="{url}">
{alt}<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Actividades Neurocognitivas">
<meta property="og:title" content="{H(titulo)}">
<meta property="og:description" content="{H(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#3d2466">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/estilo.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
{NAV}
'''

def fichas_gratis():
    url = URL + 'fichas-gratis/'
    titulo = 'Fichas de estimulación cognitiva gratis en PDF'
    desc = 'Descarga gratis fichas de estimulación cognitiva para imprimir: una muestra para cada enfermedad (Alzheimer, Parkinson, Lewy, frontotemporal, ELA y más), con guía y soluciones.'
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': titulo, 'url': url, 'inLanguage': 'es',
          'hasPart': [{'@type': 'DigitalDocument', 'name': f'Muestra gratuita para {e["para"]}', 'url': URL + e['muestra'], 'encodingFormat': 'application/pdf'} for e in ENF]}
    tarjetas = ''
    for e in ENF:
        fichas = fichas_muestra(e['muestra'])
        tarjetas += f'''<article class="gcard">
  <img src="/img/ficha-{e['slug']}.webp" width="620" height="877" loading="lazy" alt="Ficha de la muestra gratuita para {H(e['para'])}">
  <div>
    <h3>{H(e['corto'])}</h3>
    <p class="sm">{e['nmuestra']} fichas: {H('; '.join((t[0].lower() + t[1:]) if t[:1].isupper() else t for _, t in fichas))}.</p>
    <p class="acc"><a class="btn y" href="/{e['muestra']}" download>Descargar PDF</a> <a href="/{e['slug']}/">Ver sus packs</a></p>
  </div>
</article>
'''
    doc = cabeza(titulo, desc, url, ld, alt=alternas(url, 'fichas-gratis')) + f'''
<header class="hero band">
  <div class="in">
    <p class="crumbs"><a href="/">Inicio</a> / Fichas gratis</p>
    <h1>{titulo}</h1>
    <p class="sub">Una muestra para cada enfermedad, sacada de nuestros packs: fichas listas para imprimir en A4, con la guía para quien acompaña y las soluciones. Sin registro y sin dejar el correo.</p>
    <p class="note">Fichas preparadas por [[AUTORA]], logopeda y neuropsicóloga.</p>
  </div>
</header>

<section class="band">
  <div class="in">
    <div class="grid-g">
{tarjetas}    </div>
    <p class="note" style="margin-top:22px">Puedes imprimir las muestras y compartirlas tal cual, sin cambiarlas ni venderlas. Son material de estimulación cognitiva: no son un producto sanitario y no sustituyen la valoración ni el tratamiento de los profesionales.</p>
  </div>
</section>

<section class="band alt">
  <div class="in cols">
    <div>
      <h2>¿Le han ido bien?</h2>
      <p class="lead">Cada pack completo trae 20 fichas para un mes, de lunes a viernes, adaptadas a su enfermedad, a su fase y a sus estudios, con la guía, las soluciones y una hoja de registro. Cuesta {PRECIO} y se descarga al momento.</p>
      <p style="margin-top:18px"><a class="btn v" href="/#buscar">Encontrar su pack</a></p>
    </div>
    <div>
      <h2>Cómo sacarles partido</h2>
      <p class="lead">Una ficha al día, a la misma hora, en un sitio tranquilo y con buena luz. Si queréis más ideas, lee nuestra <a href="/guia-estimulacion-cognitiva-en-casa/">guía de estimulación cognitiva en casa</a>.</p>
    </div>
  </div>
</section>
{PIE}
</body>
</html>
'''
    os.makedirs(os.path.join(WEB, 'fichas-gratis'), exist_ok=True)
    open(os.path.join(WEB, 'fichas-gratis', 'index.html'), 'w', encoding='utf-8').write(doc)
    return url

GUIA = [
    ('Qué es y qué se puede esperar', [
        'La estimulación cognitiva son actividades que ponen a trabajar la memoria, la atención, el lenguaje, la orientación o el cálculo, adaptadas a lo que la persona puede hacer. Se usa en asociaciones, centros de día y residencias, y también se puede hacer en casa.',
        'Conviene tener claro lo que no es: no cura ni frena una enfermedad neurodegenerativa y no sustituye a los profesionales. Lo que sí aporta es un rato de actividad con sentido, una rutina, conversación y la satisfacción de hacer algo. Para muchas familias también es una manera de pasar tiempo juntos con un propósito.']),
    ('Antes de empezar', [
        'Hablad con su neurólogo, su médico o el equipo que le atiende: os pueden decir en qué fase está y qué le conviene trabajar. Si tiene otros problemas de salud, como la vista o el oído, que estén atendidos: unas gafas mal graduadas o un audífono apagado hacen que cualquier ficha parezca más difícil de lo que es.',
        'Pensad también en sus estudios y su historia. No es lo mismo alguien que ha leído toda la vida que alguien que dejó la escuela pronto, y las fichas tienen que encajar con eso para que no resulten infantiles ni imposibles.']),
    ('Cómo organizar las sesiones', [
        'Mejor poco y cada día que mucho de golpe. Entre 20 y 30 minutos, de lunes a viernes, suelen bastar. Elegid una hora en la que esté descansado y que sea siempre la misma: la rutina ayuda a que la actividad se convierta en costumbre.',
        'Un sitio tranquilo, con buena luz y sin la televisión puesta. Una mesa despejada, un lápiz grueso y una goma. Si en algún momento se cansa, se puede partir la ficha en dos ratos.']),
    ('El reto justo', [
        'Las fichas tienen que costar un poco, pero no demasiado. Si las hace enteras sin esfuerzo, se aburre y conviene subir de nivel. Si se frustra en casi todo, lo está pasando mal y conviene bajar. La señal de que vais bien es que termina con la sensación de haberlo hecho.',
        'Apuntad cómo va cada día: bien, con ayuda o difícil. Al cabo de unas semanas tendréis una idea clara de si el nivel es el adecuado y de qué le cuesta más.']),
    ('Cómo acompañar', [
        'No es un examen. Valorad el esfuerzo, no los aciertos, y no corrijáis en rojo ni con prisas. Si se atasca, primero esperad. Después dad una pista pequeña, luego una más clara. Si sigue sin salir, hacedlo juntos y pasad a lo siguiente.',
        'Si se enfada o se agobia, parad. Siempre se puede seguir otro día. Lo importante es que la ficha deje buen sabor de boca, porque eso es lo que hará que mañana quiera sentarse otra vez.']),
    ('Adaptar a cada dificultad', [
        'Cada enfermedad trae sus propias dificultades a la hora de hacer una ficha. Con temblor o rigidez, como en el Parkinson, escribir cansa: que conteste rodeando, señalando o en voz alta, y anotad vosotros la respuesta. Si lo que falla es encontrar las palabras, como en la afasia progresiva primaria, sirven más las tareas de elegir entre opciones que las de escribir. Si la atención cambia mucho de un día a otro, como en la demencia con cuerpos de Lewy, en los días malos basta con la primera parte. Y si la fatiga manda, como en la esclerosis múltiple, mejor dos ratos cortos que uno largo.',
        'Por eso preparamos packs distintos para cada enfermedad: lo que ayuda a una persona puede estorbar a otra.']),
    ('Más allá de las fichas', [
        'Las fichas son una parte. Conversar sobre fotos antiguas, cocinar juntos una receta de siempre, hacer la lista de la compra, jugar a las cartas o al dominó, escuchar la música de su juventud o pasear y comentar lo que veis también ponen la cabeza a trabajar, y muchas veces con más ganas.',
        'Lo que mejor funciona es mezclar: un rato de ficha y el resto del día con actividades que tengan sentido para la persona.']),
    ('Cuándo consultar', [
        'Si notáis un cambio brusco, de un día para otro, en la memoria, la atención o el comportamiento, consultad con su médico: a veces hay una causa tratable, como una infección o un cambio de medicación. La hoja de registro os ayudará a explicar qué habéis visto y desde cuándo.']),
]

def guia():
    url = URL + 'guia-estimulacion-cognitiva-en-casa/'
    titulo = 'Estimulación cognitiva en casa: guía para familias'
    desc = 'Cómo hacer estimulación cognitiva en casa con una persona con Alzheimer, Parkinson u otra enfermedad: cuánto tiempo, qué nivel, cómo acompañar y cómo adaptar las fichas.'
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': titulo, 'description': desc, 'inLanguage': 'es', 'url': url,
          'datePublished': HOY, 'dateModified': HOY, 'image': URL + 'img/compartir.jpg',
          'author': {'@type': 'Organization', 'name': 'Actividades Neurocognitivas', 'url': URL},
          'publisher': {'@type': 'Organization', 'name': 'Actividades Neurocognitivas', 'url': URL}}
    cuerpo = ''.join(f'<h2>{H(t)}</h2>\n' + ''.join(f'<p>{H(p)}</p>\n' for p in ps) for t, ps in GUIA)
    indice = ''.join(f'<li>{H(t)}</li>' for t, _ in GUIA)
    enlaces = ''.join(f'<li><a href="/{e["slug"]}/">{H(e["corto"])}</a></li>' for e in ENF)
    doc = cabeza(titulo, desc, url, ld, tipo='article') + f'''
<header class="hero band">
  <div class="in">
    <p class="crumbs"><a href="/">Inicio</a> / Guía para familias</p>
    <h1>{titulo}</h1>
    <p class="sub">Ideas prácticas para quien acompaña a una persona con deterioro cognitivo: cuánto tiempo dedicar, cómo elegir el nivel, cómo ayudar sin examinar y cómo adaptar las fichas a cada enfermedad.</p>
  </div>
</header>

<article class="band">
  <div class="in articulo">
    <aside class="indice"><p><b>En esta guía</b></p><ol>{indice}</ol></aside>
    <div class="texto">
{cuerpo}
      <div class="cta-box">
        <h2>Para empezar hoy</h2>
        <p>Tienes una <a href="/fichas-gratis/">muestra gratis para cada enfermedad</a>, con la guía para quien acompaña y las soluciones. Si os va bien, cada pack completo trae 20 fichas para un mes por {PRECIO}.</p>
        <ul class="otras">{enlaces}</ul>
      </div>
      <h2 style="font-size:22px">Más artículos</h2>
      <ul class="inside">{''.join(f'<li><a href="/{b["slug"]}/">{H(b["titulo"])}</a></li>' for b in ARTICULOS)}</ul>
      <p class="note" style="margin-top:22px">Esta guía es información general para familias y cuidadores. No sustituye la valoración ni el consejo de los profesionales que atienden a la persona.</p>
    </div>
  </div>
</article>
{PIE}
</body>
</html>
'''
    os.makedirs(os.path.join(WEB, 'guia-estimulacion-cognitiva-en-casa'), exist_ok=True)
    open(os.path.join(WEB, 'guia-estimulacion-cognitiva-en-casa', 'index.html'), 'w', encoding='utf-8').write(doc)
    return url

ARTICULOS = [
    dict(slug='actividades-alzheimer-en-casa', titulo='Actividades para personas con Alzheimer en casa, según la fase',
         desc='Ideas de actividades para hacer en casa con una persona con Alzheimer: qué funciona en el deterioro leve, en la demencia leve, en la moderada y en las fases avanzadas.',
         sub='Ideas sencillas para acompañar a una persona con Alzheimer en casa, adaptadas a lo que puede hacer en cada momento de la enfermedad.',
         enlace=('/alzheimer/#muestra', 'Descarga la muestra gratis de 5 fichas para Alzheimer'),
         secciones=[
            ('Lo que mejor funciona', [
                'Las actividades que mejor funcionan tienen sentido para la persona, salen bien la mayoría de las veces y se repiten con cierta rutina. Una tarea que se parece a algo que hacía en su vida (la compra, la cocina, el huerto, su trabajo) se acepta mejor que un ejercicio que parece de colegio.',
                'La fase marca el tipo de actividad. Lo que a una persona en fase leve le resulta un buen reto, en la fase moderada le frustra, y lo que en la moderada le entretiene, en la leve le aburre.']),
            ('En el deterioro leve y la demencia leve', [
                'Todavía hay mucho margen para el reto. Funcionan las fichas de dos o tres partes: un recado para recordar, el calendario del mes con preguntas, cuentas de la compra con céntimos o un texto corto para contar después.',
                'Fuera del papel: leer juntos una noticia y comentarla, seguir una receta conocida paso a paso, preparar la lista de la compra y calcular cuánto costará, jugar a las cartas o al dominó, o repasar un álbum de fotos poniendo nombres y fechas.']),
            ('En la demencia moderada', [
                'Mejor tareas cortas, con pocos elementos y una cosa cada vez. Emparejar, clasificar y reconocer suelen ir mejor que recordar o escribir.',
                'Algunas ideas: clasificar cubiertos o calcetines, doblar servilletas, regar las plantas, mirar fotos y nombrar lo que se ve, escuchar las canciones de su juventud y cantarlas, o hacer fichas sencillas con más apoyos y respuestas para rodear.']),
            ('En las fases avanzadas', [
                'Cuando el lenguaje y la memoria ya fallan mucho, lo que más conecta son los sentidos y la relación: la música de siempre, texturas, olores familiares como el café o una colonia, un paseo, el contacto de la mano.',
                'Nuestros packs todavía no cubren esta fase; estamos preparando fichas con fotos para reconocer, tocar y recordar.']),
            ('Cómo plantearlas', [
                'Elegid el momento del día en que esté más despierto, normalmente por la mañana. Dad las instrucciones de una en una y con frases cortas. Si duda, ofreced dos opciones en lugar de una pregunta abierta.',
                'No corrijáis como en un examen. Si algo no sale, dad una pista o hacedlo juntos y pasad a otra cosa. Y parad a tiempo: mejor terminar cuando todavía está a gusto que cuando ya está cansado.']),
            ('Cuándo pedir ayuda', [
                'Si notáis un cambio brusco en la memoria, la atención o el comportamiento, consultad con su médico: a veces hay una causa que se puede tratar. Las asociaciones de familiares de Alzheimer de vuestra zona suelen ofrecer talleres, orientación y apoyo para quien cuida.']),
         ]),
    dict(slug='ejercicios-estimulacion-cognitiva-mayores', titulo='Ejercicios de estimulación cognitiva para personas mayores',
         desc='Ejemplos de ejercicios de estimulación cognitiva para personas mayores, ordenados por áreas: orientación, memoria, atención, lenguaje, cálculo y planificación.',
         sub='Ejemplos prácticos para mantener la cabeza en marcha, ordenados por áreas, con ideas para hacerlos en casa con papel y lápiz o con tareas del día a día.',
         enlace=('/sin-diagnostico/#muestra', 'Descarga una muestra gratis de 3 fichas'),
         secciones=[
            ('Para quién son', [
                'Estos ejercicios sirven para personas mayores que quieren mantener el hábito de usar la cabeza, y también para quien nota algún olvido y aún no tiene diagnóstico. Con la práctica se mejora en este tipo de tareas; lo que no hacen es prevenir ninguna enfermedad.',
                'Lo ideal es trabajar un poco de todo a lo largo de la semana: un área cada día, con tareas parecidas a las de la vida diaria.']),
            ('Orientación', [
                'Escribir la fecha completa cada mañana. Buscar en el calendario qué día cae una cita (el tercer martes del mes, por ejemplo). Seguir un recorrido en el plano del barrio y explicar por dónde se va de un sitio a otro.']),
            ('Memoria', [
                'Leer la lista de la compra, taparla y decir qué había. Escuchar un recado y repetirlo a la media hora. Contar lo que se hizo ayer con el mayor detalle posible. Recordar los nombres y las fechas de las fotos de un álbum.']),
            ('Atención', [
                'Tachar todas las veces que aparece una letra en un texto. Comparar dos listas de datos (teléfonos, matrículas, citas) y encontrar las diferencias. Continuar series que alternan números y letras: 1, A, 2, B...']),
            ('Lenguaje', [
                'Decir en un minuto todas las palabras que empiecen por una letra. Buscar contrarios y sinónimos. Completar refranes. Explicar con palabras qué es un objeto sin decir su nombre.']),
            ('Cálculo', [
                'Calcular el cambio de una compra con céntimos. Adaptar las cantidades de una receta para más o menos personas. Leer un horario y calcular cuánto falta para el siguiente autobús.']),
            ('Razonamiento y planificación', [
                'Ordenar los pasos de una tarea (hacer un bizcocho, preparar una maleta). Organizar una semana con varias citas que no se pueden pisar. Planificar una excursión con un presupuesto.']),
            ('Cómo hacerlos', [
                'Entre 20 y 30 minutos al día suelen bastar. Los ejercicios deben costar un poco: si salen solos, conviene subir el nivel; si frustran, bajarlo. Moverse, quedar con otras personas y aprender cosas nuevas forman parte de una vida activa; las fichas son una pieza más.']),
         ]),
    dict(slug='ejercicios-deterioro-cognitivo-leve', titulo='Ejercicios para el deterioro cognitivo leve: fichas con reto',
         desc='Ejercicios de estimulación cognitiva para el deterioro cognitivo leve: por qué necesitan reto, ejemplos con tareas reales y cómo organizarlos en casa.',
         sub='Qué tipo de ejercicios encajan cuando hay deterioro cognitivo leve, con ejemplos que exigen de verdad y se parecen a las tareas del día a día.',
         enlace=('/#buscar', 'Busca su pack de deterioro leve'),
         secciones=[
            ('Qué es el deterioro cognitivo leve', [
                'Se habla de deterioro cognitivo leve cuando hay más dificultades de memoria, atención o lenguaje de lo esperado para la edad y los estudios, pero la persona sigue haciendo su vida con autonomía. Lo diagnostica un profesional, y no todas las personas con deterioro leve empeoran.',
                'En esta fase la persona suele darse cuenta de sus fallos, y eso cambia cómo hay que plantear los ejercicios.']),
            ('Por qué hace falta reto', [
                'Las fichas pensadas para fases más avanzadas aburren y pueden resultar ofensivas a alguien con deterioro leve. Funcionan mejor las tareas exigentes, de varios pasos, que se parecen a lo que la persona hace o hacía en su vida.']),
            ('Ejemplos de ejercicios con reto', [
                'Leer un texto de varios párrafos y contarlo a la media hora, sin volver a mirarlo. Resolver un problema de varios pasos, como el presupuesto de una compra con ofertas. Decir palabras que cumplan dos condiciones a la vez (que empiecen por una letra y sean de comida). Alternar dos tareas, como unir números y letras en orden: 1, A, 2, B... Organizar una semana con citas, recados y horarios que no se solapen.']),
            ('Cómo organizarlo', [
                'Una ficha al día, a la misma hora, de lunes a viernes, y cada día un área distinta. Apuntad cómo va: si casi todo sale bien y sin ayuda, se puede subir el nivel; si muchas tareas cuestan demasiado, bajarlo un poco.',
                'Tened en cuenta los estudios de la persona: el mismo ejercicio no supone el mismo reto para quien dejó pronto la escuela que para quien ha leído y escrito toda la vida.']),
            ('Qué se puede esperar', [
                'Los ejercicios mantienen la actividad, dan rutina y permiten ver qué cuesta más. No garantizan frenar la evolución y no sustituyen lo que indique el neurólogo o el equipo que le atiende. Si notáis cambios claros, apuntadlos y llevadlos a la consulta.']),
         ]),
]

def articulo(a):
    url = URL + a['slug'] + '/'
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': a['titulo'], 'description': a['desc'], 'inLanguage': 'es', 'url': url,
          'datePublished': HOY, 'dateModified': HOY, 'image': URL + 'img/compartir.jpg',
          'author': {'@type': 'Organization', 'name': 'Actividades Neurocognitivas', 'url': URL},
          'publisher': {'@type': 'Organization', 'name': 'Actividades Neurocognitivas', 'url': URL}}
    cuerpo = ''.join(f'<h2>{H(t)}</h2>\n' + ''.join(f'<p>{H(p)}</p>\n' for p in ps) for t, ps in a['secciones'])
    indice = ''.join(f'<li>{H(t)}</li>' for t, _ in a['secciones'])
    enlaces = ''.join(f'<li><a href="/{e["slug"]}/">{H(e["corto"])}</a></li>' for e in ENF)
    otros = ''.join(f'<li><a href="/{b["slug"]}/">{H(b["titulo"])}</a></li>' for b in ARTICULOS if b is not a) + '<li><a href="/guia-estimulacion-cognitiva-en-casa/">Estimulación cognitiva en casa: guía para familias</a></li>'
    eslug, etexto = a['enlace']
    doc = cabeza(a['titulo'], a['desc'], url, ld, tipo='article') + f'''
<header class="hero band">
  <div class="in">
    <p class="crumbs"><a href="/">Inicio</a> / Artículos</p>
    <h1>{H(a['titulo'])}</h1>
    <p class="sub">{H(a['sub'])}</p>
  </div>
</header>

<article class="band">
  <div class="in articulo">
    <aside class="indice"><p><b>En este artículo</b></p><ol>{indice}</ol></aside>
    <div class="texto">
{cuerpo}
      <div class="cta-box">
        <h2>Fichas listas para imprimir</h2>
        <p>Preparamos fichas de estimulación cognitiva adaptadas a cada enfermedad, a su fase y a sus estudios. <a href="{eslug}">{H(etexto)}</a>, o elige la enfermedad:</p>
        <ul class="otras">{enlaces}</ul>
      </div>
      <h2 style="font-size:22px">Más artículos</h2>
      <ul class="inside">{otros}</ul>
      <p class="note" style="margin-top:22px">Información general para familias y cuidadores. No sustituye la valoración ni el consejo de los profesionales que atienden a la persona.</p>
    </div>
  </div>
</article>
{PIE}
</body>
</html>
'''
    os.makedirs(os.path.join(WEB, a['slug']), exist_ok=True)
    open(os.path.join(WEB, a['slug'], 'index.html'), 'w', encoding='utf-8').write(doc)
    return url

EXTRA = '''
.hero2{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,.8fr);gap:clamp(20px,4vw,56px);align-items:center}
.hero2 .hoja{width:100%;height:auto;border-radius:6px;box-shadow:0 14px 0 -6px rgba(0,0,0,.18);transform:rotate(1.5deg);background:#fff}
.crumbs{font-size:15px;color:#d7cceb;margin-bottom:12px}.crumbs a{color:#fff}
.inside.big li{font-size:17.5px;margin-bottom:10px}
.lead+.lead{margin-top:12px}
.sm{display:block;font-weight:400;font-size:14px;color:var(--soft);margin-top:4px}
table.packs td{vertical-align:middle}
.btn.buy{min-height:46px;font-size:16px;padding:10px 16px;white-space:nowrap}
.otras{display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0;margin:16px 0 0}
.otras a{display:inline-block;padding:10px 16px;border:2px solid var(--line);border-radius:10px;text-decoration:none}
.otras a:hover{border-color:var(--vio)}
/* fichas gratis y guía */
.grid-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px}
.gcard{border:2px solid var(--line);border-radius:12px;overflow:hidden;background:var(--bg);display:flex;flex-direction:column}
.gcard img{width:100%;height:220px;object-fit:cover;object-position:top;border-bottom:2px solid var(--line);background:#fff}
.gcard>div{padding:14px 16px 18px;display:flex;flex-direction:column;gap:8px;flex:1}
.gcard .sm{margin:0}
.gcard .acc{margin-top:auto;display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.gcard .btn{min-height:44px;font-size:16px;padding:8px 16px}
.articulo{display:grid;grid-template-columns:minmax(0,260px) minmax(0,720px);gap:clamp(20px,4vw,56px);align-items:start}
.indice{position:sticky;top:16px;background:var(--vio2);border-radius:12px;padding:16px 18px;font-size:15px}
.indice ol{margin:8px 0 0;padding-inline-start:20px}
.texto h2{font-size:clamp(24px,2.6vw,30px);margin:34px 0 10px}
.texto h2:first-child{margin-top:0}
.texto p{margin:0 0 14px;font-size:18px;line-height:1.7}
.cta-box{background:var(--vio2);border-radius:14px;padding:20px 22px;margin-top:30px}
.cta-box h2{margin-top:0}
@media (max-width:860px){.articulo{grid-template-columns:minmax(0,1fr)}.indice{position:static}}
/* lote */
.lote{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px 24px;margin-top:22px;padding:18px 20px;border-radius:12px;background:var(--bg);border:2px solid var(--pen)}
.lote b{display:block;font-size:19px}
.lote span{display:block;font-size:15.5px;color:var(--soft);margin-top:4px;max-width:62ch}
@media (max-width:800px){.hero2{grid-template-columns:minmax(0,1fr)}.hero2 .hoja{max-width:260px;justify-self:center}}
@media (max-width:700px){table.packs{min-width:0}table.packs thead{display:none}table.packs tr{display:block;border-bottom:1px solid var(--line);padding:10px 0}table.packs th,table.packs td{display:block;border:0;padding:6px 0;background:none}table.packs td::before{content:attr(data-l);display:block;font-size:14px;color:var(--soft);margin-bottom:4px}table.packs .btn{width:100%}}
'''

def estilo():
    s = open(os.path.join(WEB, 'index.html'), encoding='utf-8').read()
    css = s[s.index('<style>') + 7:s.index('</style>')]
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S).strip()
    open(os.path.join(WEB, 'estilo.css'), 'w', encoding='utf-8').write(css + '\n' + EXTRA.strip() + '\n')

def mapa(urls):
    pdfs = sorted(f for f in os.listdir(WEB) if f.startswith('muestra-gratis-') and f.endswith('.pdf'))
    en = os.path.join(WEB, 'en')
    ingles = ([URL + 'en/'] + [URL + f'en/{d}/' for d in sorted(os.listdir(en)) if os.path.isfile(os.path.join(en, d, 'index.html'))]
              + [URL + 'en/' + f for f in sorted(os.listdir(en)) if f.endswith('.pdf')]) if os.path.isdir(en) else []
    todas = [URL] + urls + [URL + p for p in pdfs] + ingles + [URL + p for p in ('aviso-legal', 'condiciones', 'desistimiento', 'privacidad')]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += ''.join(f'  <url><loc>{u}</loc><lastmod>{HOY}</lastmod></url>\n' for u in todas) + '</urlset>\n'
    open(os.path.join(WEB, 'sitemap.xml'), 'w', encoding='utf-8').write(xml)

if __name__ == '__main__':
    estilo()
    urls = [pagina(e) for e in ENF] + [fichas_gratis(), guia()] + [articulo(a) for a in ARTICULOS]
    # Imagen para compartir la portada
    hoja = Image.open(os.path.join(WEB, 'img', 'ficha-parkinson.webp')).convert('RGB')
    imagen_compartir('Fichas de estimulación cognitiva para imprimir', 'Para Alzheimer, Parkinson y otras 9 opciones. Muestras gratis.', hoja, os.path.join(WEB, 'img', 'compartir.jpg'))
    mapa(urls)
    print('\n'.join(urls))
