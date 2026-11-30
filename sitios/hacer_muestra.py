# Muestra gratuita: 5 fichas de estimulación cognitiva (Alzheimer, demencia leve, estudios básicos).
# Versión 2: más exigente (texto para recordar con recuerdo diferido, calendario con razonamiento,
# dos letras a la vez y serie alterna, fluidez con letra, contrarios y refrán, compra con céntimos y cambio).
# Uso: python3 sitios/hacer_muestra.py salida.pdf   (necesita reportlab: pip install reportlab)
import calendar, datetime, random, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas

import os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fuentes') + os.sep  # Lexend en TTF, licencia OFL
for n in ('Lexend-Regular', 'Lexend-Medium', 'Lexend-Bold'):
    pdfmetrics.registerFont(TTFont(n, F + n + '.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('Lexend-Regular', normal='Lexend-Regular', bold='Lexend-Bold')
R, B, MED = 'Lexend-Regular', 'Lexend-Bold', 'Lexend-Medium'

W, H = A4
M = 20 * mm
VIO = HexColor('#3d2466')
LIL = HexColor('#efe8fa')
GRIS = HexColor('#5c5468')
LINEA = HexColor('#cfc5dd')
PEN = HexColor('#f2c230')
WEB = 'actividadesneurocognitivas.pages.dev'
TOTAL = 11

def estilo(tam, fuente=R, color=black, lead=None, align=0):
    return ParagraphStyle('s', fontName=fuente, fontSize=tam, leading=lead or tam * 1.35, textColor=color, alignment=align)

def parrafo(c, texto, x, y, ancho, st):
    p = Paragraph(texto, st)
    w, h = p.wrap(ancho, H)
    p.drawOn(c, x, y - h)
    return y - h

def pie(c, n):
    c.setFont(R, 10)
    c.setFillColor(GRIS)
    c.drawString(M, 12 * mm, 'Actividades Neurocognitivas. Muestra gratuita: Alzheimer, demencia leve')
    c.drawRightString(W - M, 12 * mm, f'{n} / {TOTAL}')
    c.setFillColor(black)

def cabecera(c, num, area, titulo, objetivo):
    c.setFillColor(VIO)
    c.rect(0, H - 24 * mm, W, 24 * mm, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont(MED, 9.5)
    c.drawString(M, H - 6.5 * mm, f'Ficha {num} de 5: {area}')
    c.setFont(B, 20)
    c.drawString(M, H - 14 * mm, titulo)
    c.setFillColor(HexColor('#e9e1f6'))
    c.setFont(R, 10.5)
    c.drawString(M, H - 20.5 * mm, 'Para qué sirve: ' + objetivo)
    c.setFillColor(black)
    c.setFont(R, 12)
    c.drawString(M, H - 31 * mm, 'Nombre: ________________________')
    c.drawString(W / 2 + 22 * mm, H - 31 * mm, 'Fecha: ____________')
    return H - 37 * mm

def instruccion(c, y, texto, tam=17):
    return parrafo(c, f'<b>{texto}</b>', M, y, W - 2 * M, estilo(tam, B, VIO)) - 4 * mm

def ayuda(c, texto, alto=None):
    """Recuadro para quien acompaña; el alto se ajusta al texto. Devuelve la y de su borde superior."""
    p = Paragraph('<b>Para quien acompaña:</b> ' + texto, estilo(10.5, color=HexColor('#2b2533')))
    _, h = p.wrap(W - 2 * M - 10 * mm, H)
    alto_ = h + 6 * mm
    if os.environ.get('SIN_AYUDA'):
        print('AYUDA', c.getPageNumber(), round((18 * mm + alto_) / mm, 1)); return 18 * mm + alto_
    c.setFillColor(LIL)
    c.roundRect(M, 18 * mm, W - 2 * M, alto_, 4 * mm, stroke=0, fill=1)
    c.setFillColor(black)
    p.drawOn(c, M + 5 * mm, 18 * mm + 3 * mm)
    return 18 * mm + alto_

def anota(c, y, texto, total):
    """Línea 'lo anota quien acompaña' con su casilla, medida para que no se monte."""
    c.setFont(R, 13); c.setFillColor(GRIS); c.drawString(M, y - 6 * mm, texto); c.setFillColor(black)
    x = M + pdfmetrics.stringWidth(texto, R, 13) + 4 * mm
    caja(c, x, y - 9 * mm, 20 * mm, 11 * mm, 1.3)
    c.setFont(R, 13); c.drawString(x + 23 * mm, y - 6 * mm, f'de {total}')
    return y - 13 * mm

def caja(c, x, y, w, h, grosor=1.6):
    c.setStrokeColor(VIO)
    c.setLineWidth(grosor)
    c.roundRect(x, y, w, h, 2.5 * mm, stroke=1, fill=0)

def raya(c, x1, x2, y):
    c.setStrokeColor(GRIS); c.setLineWidth(1); c.line(x1, y, x2, y)

def euros(v):
    return f'{v:.2f}'.replace('.', ',') + ' €'

c = canvas.Canvas(sys.argv[1] if len(sys.argv) > 1 else 'muestra.pdf', pagesize=A4)
c.setTitle('Muestra gratuita de fichas de estimulación cognitiva: Alzheimer, demencia leve')
c.setAuthor('Actividades Neurocognitivas')
c.setSubject('5 fichas para imprimir, con guía para quien acompaña y soluciones')
# Sin nombres de herramientas en los metadatos del PDF (regla de Catalina).
c.setCreator('Actividades Neurocognitivas')
c.setProducer('Actividades Neurocognitivas')

# ---------------------------------------------------------------- 1. Portada
c.setFillColor(VIO)
c.rect(0, 0, W, H, stroke=0, fill=1)
c.setFillColor(white)
c.setFont(MED, 16)
c.drawString(M, H - 30 * mm, 'Actividades Neurocognitivas')
y = parrafo(c, 'Fichas de estimulación cognitiva', M, H - 60 * mm, W - 2 * M, estilo(40, B, white, 44))
y = parrafo(c, 'Muestra gratuita: 5 fichas para imprimir', M, y - 8 * mm, W - 2 * M, estilo(22, MED, PEN, 28))
datos = [('Enfermedad', 'Alzheimer'), ('Fase', 'Demencia leve'), ('Estudios', 'Básicos (lee textos cortos y hace las cuentas de la compra)'), ('Duración', 'Una ficha al día, de 20 a 30 minutos')]
y -= 16 * mm
for k, v in datos:
    c.setFont(B, 15); c.setFillColor(HexColor('#d7cceb')); c.drawString(M, y, k)
    yy = parrafo(c, v, M + 42 * mm, y + 5.5 * mm, W - 2 * M - 42 * mm, estilo(17, color=white, lead=21))
    y = min(y - 11 * mm, yy - 8 * mm)
c.saveState(); c.translate(W - M - 62 * mm, 40 * mm); c.rotate(-6)
c.setFillColor(white); c.roundRect(0, 0, 58 * mm, 76 * mm, 2 * mm, stroke=0, fill=1)
c.setStrokeColor(LINEA); c.setLineWidth(2)
for i in range(6): c.line(8 * mm, (60 - i * 9) * mm, 50 * mm, (60 - i * 9) * mm)
c.setFillColor(VIO); c.rect(0, 68 * mm, 58 * mm, 8 * mm, stroke=0, fill=1)
c.restoreState()
c.saveState(); c.translate(W - M - 20 * mm, 30 * mm); c.rotate(35)
c.setFillColor(PEN); c.rect(0, 0, 9 * mm, 60 * mm, stroke=0, fill=1)
c.setFillColor(HexColor('#e8cfa0')); p = c.beginPath(); p.moveTo(0, 0); p.lineTo(9 * mm, 0); p.lineTo(4.5 * mm, -10 * mm); p.close(); c.drawPath(p, stroke=0, fill=1)
c.restoreState()
parrafo(c, 'Material de estimulación cognitiva para usar en casa o en el centro. No es un producto sanitario, no sustituye la valoración ni el tratamiento de los profesionales que atienden a la persona y no sirve para diagnosticar. Puedes imprimir esta muestra para uso personal o de tu centro.', M, 52 * mm, W - 2 * M - 75 * mm, estilo(11, color=HexColor('#d7cceb')))
c.setFillColor(white); c.setFont(B, 13); c.drawString(M, 14 * mm, WEB)
c.showPage()

# ---------------------------------------------------------------- 2. Guía
c.setFillColor(VIO); c.setFont(B, 28); c.drawString(M, H - 30 * mm, 'Antes de empezar')
y = parrafo(c, 'Una guía corta para quien acompaña: familiar, cuidador o profesional.', M, H - 40 * mm, W - 2 * M, estilo(15, color=GRIS))
consejos = [
    ('Un buen momento', 'Elegid una hora del día en que esté descansado, mejor por la mañana, y siempre la misma. Un sitio tranquilo, con buena luz, sin la televisión puesta.'),
    ('Una ficha al día', 'De 20 a 30 minutos. Cada ficha tiene dos o tres partes: si se cansa, se puede partir en dos ratos.'),
    ('Gafas y lápiz', 'Que tenga puestas sus gafas y, si oye mal, su audífono. Mejor lápiz y goma que bolígrafo. Las cuentas se pueden hacer en el margen.'),
    ('No es un examen', 'Lo importante es hacerlo, no acertar. Valorad el esfuerzo y no corrijáis en rojo ni con prisas.'),
    ('Si se atasca', 'Primero espera. Después da una pista pequeña, luego una más clara. Si sigue sin salir, hacedlo juntos y pasad a lo siguiente.'),
    ('El reto justo', 'Las fichas deben costar un poco. Si las hace enteras sin esfuerzo, conviene el nivel de deterioro leve; si se frustra en casi todo, el de fase moderada.'),
    ('Si se cansa o se enfada', 'Parad. Se puede terminar otro día. Que la ficha deje buen sabor de boca.'),
    ('Apuntad cómo va', 'Al final tienes una hoja de registro. Si notas cambios claros de un día a otro, coméntalo con su médico.'),
]
y -= 5 * mm
for t, d in consejos:
    c.setFillColor(PEN); c.circle(M + 3 * mm, y - 3.2 * mm, 2.6 * mm, stroke=0, fill=1)
    y = parrafo(c, f'<b>{t}.</b> {d}', M + 10 * mm, y, W - 2 * M - 10 * mm, estilo(14.5)) - 4.5 * mm
pie(c, 2)
c.showPage()

# ---------------------------------------------------------------- 3. Ficha 1: orientación
ANIO, MES = 2027, 3
semanas = calendar.monthcalendar(ANIO, MES)
DIAS = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
dia_sem = lambda d: DIAS[datetime.date(ANIO, MES, d).weekday()]
martes = [d for d in range(1, 32) if datetime.date(ANIO, MES, d).weekday() == 1]
domingos = [d for d in range(1, 32) if datetime.date(ANIO, MES, d).weekday() == 6]
assert dia_sem(12) == 'viernes' and dia_sem(17) == 'miércoles'
dentro_semana = datetime.date(ANIO, MES, 29) + datetime.timedelta(days=7)

y = cabecera(c, 1, 'Orientación', 'El calendario del mes', 'situarse en el tiempo y llevar las citas y los recados del mes.')
y = instruccion(c, y, '1. Escribe los datos de hoy.')
filas_hoy = [[('Día de la semana', 52), ('Día', 22), ('Mes', 50), ('Año', 34)],
             [('Estación del año', 70), ('Pueblo o ciudad donde estamos', 94)]]
for fila in filas_hoy:
    x = M
    for et, ancho in fila:
        c.setFont(B, 12); c.setFillColor(GRIS); c.drawString(x, y - 4 * mm, et); c.setFillColor(black)
        caja(c, x, y - 16 * mm, ancho * mm, 10.5 * mm)
        x += (ancho + 4) * mm
    y -= 18.5 * mm
y -= 1 * mm
y = instruccion(c, y, '2. Mira el calendario y contesta a las preguntas.')
c.setFont(B, 15); c.setFillColor(VIO); c.drawString(M, y - 4 * mm, f'Marzo de {ANIO}'); c.setFillColor(black)
y -= 7 * mm
cw, ch = (W - 2 * M) / 7, 6.3 * mm
c.setFillColor(LIL); c.rect(M, y - ch, W - 2 * M, ch, stroke=0, fill=1); c.setFillColor(black)
for i, d in enumerate(['L', 'M', 'X', 'J', 'V', 'S', 'D']):
    c.setFont(B, 13); c.drawCentredString(M + cw * (i + .5), y - 5 * mm, d)
c.setStrokeColor(LINEA); c.setLineWidth(.8)
for r, sem in enumerate(semanas):
    yy = y - ch * (r + 1)
    for i, d in enumerate(sem):
        c.rect(M + cw * i, yy - ch, cw, ch, stroke=1, fill=0)
        if d:
            c.setFont(R, 13.5); c.drawCentredString(M + cw * (i + .5), yy - 4.6 * mm, str(d))
y -= ch * (len(semanas) + 1) + 6 * mm
preguntas1 = [
    '¿Qué día de la semana es el 18 de marzo?',
    'La cita del médico es el tercer martes del mes. ¿Qué día es?',
    '¿Cuántos domingos tiene este mes?',
    'Hoy es viernes 12. ¿Qué día del mes será el próximo miércoles?',
    'Si hoy es 29 de marzo, ¿qué fecha será dentro de una semana?',
]
for i, q in enumerate(preguntas1, 1):
    yq = parrafo(c, f'{i}. {q}', M, y, W - 2 * M - 48 * mm, estilo(14.5))
    caja(c, W - M - 44 * mm, y - 9.5 * mm, 44 * mm, 10.5 * mm, 1.3)
    y = min(yq, y - 10 * mm) - 1.5 * mm
y -= 2 * mm
y = instruccion(c, y, '3. Escribe el mes que va antes y el que va después.')
for i, mes in enumerate(['marzo', 'julio', 'enero']):
    x = M + i * 57 * mm
    raya(c, x, x + 15 * mm, y - 7 * mm); c.setFont(B, 15); c.drawCentredString(x + 26 * mm, y - 6 * mm, mes); raya(c, x + 37 * mm, x + 52 * mm, y - 7 * mm)
ayuda(c, 'la primera parte no se corrige: si duda, mirad juntos el periódico o el móvil y que lo copie. En el calendario, si se pierde, que vaya contando con el dedo; para la pregunta 5 hace falta pasar al mes siguiente. En la parte 3, que recite los meses desde enero.')
pie(c, 3)
c.showPage()

# ---------------------------------------------------------------- 4–5. Ficha 2: memoria (dos hojas)
historia = ('El martes por la mañana, Carmen salió de casa a las diez. Primero fue a la farmacia a recoger '
            'las pastillas de su marido, Antonio. Después pasó por el mercado y compró medio kilo de gambas, '
            'un pollo y dos barras de pan. En la puerta del mercado se encontró con su vecina Lola, que le '
            'contó que su nieto se casa en junio. Carmen volvió a casa a las doce y media, justo cuando '
            'empezaba a llover.')
y = cabecera(c, 2, 'Memoria, hoja 1 de 2', 'El recado de Carmen', 'retener lo que se lee o se oye, como un recado o una noticia.')
y = instruccion(c, y, '1. Lee la historia en voz alta dos veces, despacio. Fíjate en los detalles: quién, cuándo, dónde y qué.')
p = Paragraph(historia, estilo(21, lead=33))
_, hh = p.wrap(W - 2 * M - 20 * mm, H)
c.setFillColor(LIL); c.roundRect(M, y - hh - 20 * mm, W - 2 * M, hh + 20 * mm, 4 * mm, stroke=0, fill=1); c.setFillColor(black)
p.drawOn(c, M + 10 * mm, y - 10 * mm - hh)
y -= hh + 32 * mm
y = instruccion(c, y, '2. Cuando la hayas leído dos veces, di con tus palabras de qué trata. Después da la vuelta a la hoja y contesta sin mirar.')
ayuda(c, 'si le cuesta leer, léela tú en voz alta, dos veces y despacio. No comentéis los detalles antes de dar la vuelta. Guardad esta hoja: la historia se vuelve a usar más tarde, en la parte 4.')
pie(c, 4)
c.showPage()

preguntas2 = ['¿Qué día de la semana salió Carmen?', '¿A qué hora salió de casa?', '¿Adónde fue primero?',
              '¿Para quién eran las pastillas? ¿Cómo se llama?', '¿Qué tres cosas compró en el mercado?',
              '¿Con quién se encontró?', '¿Qué noticia le dio?', '¿Qué tiempo hacía cuando volvió a casa?']
y = cabecera(c, 2, 'Memoria, hoja 2 de 2', 'Sin mirar la historia', 'recordar sin apoyo lo leído, ahora y media hora después.')
y = instruccion(c, y, '3. Contesta a las preguntas sin mirar la historia.')
for i, q in enumerate(preguntas2, 1):
    c.setFont(R, 15); c.drawString(M, y - 6 * mm, f'{i}. {q}')
    raya(c, M + 6 * mm, W - M, y - 14.5 * mm)
    y -= 17.5 * mm
y -= 2 * mm
y = instruccion(c, y, '4. Más tarde, dentro de media hora y sin volver a leerla: cuenta la historia en voz alta con todos los detalles que recuerdes.')
anota(c, y, 'Detalles que recordó (lo anota quien acompaña):', 12)
ayuda(c, 'corrige con las soluciones; en la pregunta 5 cuenta cada cosa por separado. Para la parte 4, haced mientras tanto otra cosa (la ficha 3 o un café) y luego pídele que cuente la historia.')
pie(c, 5)
c.showPage()

# ---------------------------------------------------------------- 6. Ficha 3: atención
rng = random.Random(2027)
distr = 'WHKVZAXYUIL'
filas, cols = 8, 11
rej, nm, nn = [], 0, 0
for r in range(filas):
    fila = []
    for k in range(cols):
        u = rng.random()
        if u < .10: fila.append('M'); nm += 1
        elif u < .20: fila.append('N'); nn += 1
        else: fila.append(rng.choice(distr))
    rej.append(fila)
y = cabecera(c, 3, 'Atención', 'Dos letras a la vez', 'mantener la atención y alternar dos tareas sin perder el hilo.')
y = instruccion(c, y, '1. Tacha todas las letras M y todas las letras N. Ve fila a fila, de izquierda a derecha.')
paso = (W - 2 * M) / cols
c.setFont(MED, 23)
for r, fila in enumerate(rej):
    for k, ch_ in enumerate(fila):
        c.drawCentredString(M + paso * (k + .5), y - 9 * mm - r * 10.3 * mm, ch_)
y -= 9 * mm + filas * 10.3 * mm
c.setFont(B, 15); c.drawString(M, y - 3 * mm, '¿Cuántas M has tachado?')
caja(c, M + 75 * mm, y - 7 * mm, 20 * mm, 10.5 * mm, 1.3)
c.drawString(M + 104 * mm, y - 3 * mm, '¿Y cuántas N?')
caja(c, M + 145 * mm, y - 7 * mm, 20 * mm, 10.5 * mm, 1.3)
y -= 15 * mm
y = instruccion(c, y, '2. Continúa la serie alternando un número y una letra, sin saltarte ninguno.')
serie = [x for i in range(1, 9) for x in (str(i), 'ABCDEFGH'[i - 1])]
bw = (W - 2 * M) / 8
for i, s in enumerate(serie):
    fx, fy = M + bw * (i % 8), y - 13 * mm - (i // 8) * 16 * mm
    caja(c, fx + 1.5 * mm, fy, bw - 3 * mm, 12 * mm, 1.3)
    if i < 4:
        c.setFont(B, 19); c.drawCentredString(fx + bw / 2, fy + 3.6 * mm, s)
y -= 2 * 16 * mm + 2 * mm
y = instruccion(c, y, '3. Cuenta hacia atrás de 3 en 3, empezando en 30.')
x = M
for i, s_ in enumerate(['30', '27'] + [''] * 6):
    caja(c, x, y - 12 * mm, 19 * mm, 11 * mm, 1.3)
    if s_: c.setFont(B, 17); c.drawCentredString(x + 9.5 * mm, y - 8.6 * mm, s_)
    x += 21.4 * mm
ayuda(c, 'si se salta letras, que ponga una regla debajo de la fila. En la serie, si se atasca, pregúntale qué número va después del último que ha escrito y qué letra va después de la última. En la cuenta atrás, que diga los números en voz alta. Las soluciones están al final.')
pie(c, 6)
c.showPage()

# ---------------------------------------------------------------- 7. Ficha 4: lenguaje
y = cabecera(c, 4, 'Lenguaje', 'Palabras, contrarios y refranes', 'encontrar la palabra justa y entender lo que se dice con doble sentido.')
y = instruccion(c, y, '1. Escribe cinco palabras de cada grupo.')
grupos = ['Cosas de la cocina', 'Oficios', 'Empiezan por M']
anch = (W - 2 * M - 10 * mm) / 3
for i, g in enumerate(grupos):
    x = M + i * (anch + 5 * mm)
    c.setFont(B, 15); c.drawString(x, y - 5 * mm, g)
    for j in range(5):
        raya(c, x, x + anch - 4 * mm, y - 15 * mm - j * 9 * mm)
y -= 56 * mm
y = instruccion(c, y, '2. Escribe lo contrario de cada palabra.')
contrarios = [('caliente', 'frío'), ('abrir', 'cerrar'), ('comprar', 'vender'), ('temprano', 'tarde'), ('lleno', 'vacío'), ('ganar', 'perder')]
for i, (pal, _) in enumerate(contrarios):
    x = M + (i % 2) * 87 * mm
    yy = y - 6 * mm - (i // 2) * 11 * mm
    c.setFont(R, 16); c.drawString(x, yy, pal)
    raya(c, x + 34 * mm, x + 80 * mm, yy - 1 * mm)
y -= 6 * mm + 3 * 11 * mm + 1 * mm
y = instruccion(c, y, '3. Explica con tus palabras qué quiere decir este refrán.')
c.setFont(B, 17); c.drawString(M, y - 6 * mm, '“En boca cerrada no entran moscas”.')
raya(c, M, W - M, y - 16 * mm)
raya(c, M, W - M, y - 26 * mm)
y -= 31 * mm
y = instruccion(c, y, '4. Completa cada frase con la palabra que falta.')
completar = [('Para cortar el pan uso el', 'cuchillo'), ('Cuando llueve, salgo a la calle con', 'paraguas'), ('Para abrir la puerta de casa necesito la', 'llave')]
for f_, _ in completar:
    c.setFont(R, 15); c.drawString(M, y - 6 * mm, f_); x0 = M + pdfmetrics.stringWidth(f_, R, 15) + 3 * mm
    raya(c, x0, min(x0 + 45 * mm, W - M), y - 7 * mm); y -= 10 * mm
ayuda(c, 'en “Empiezan por M” no valen nombres de personas ni repetir la misma palabra (mesa, mesas). Si se atasca, da una pista: “algo que se usa para cortar...”. En el refrán vale cualquier explicación con sentido.')
pie(c, 7)
c.showPage()

# ---------------------------------------------------------------- 8. Ficha 5: cálculo
precios = [('Naranjas', 1.80, 'el kilo'), ('Plátanos', 2.40, 'el kilo'), ('Pan', 1.10, 'la barra'), ('Huevos', 2.50, 'la docena'), ('Leche', 0.95, 'el litro')]
pr = {n: v for n, v, _ in precios}
r1 = 2 * pr['Naranjas']
r2 = pr['Huevos'] + 2 * pr['Pan']
r3 = 10 - r2
r4 = pr['Plátanos'] / 2
r5 = pr['Plátanos'] + pr['Naranjas'] + pr['Pan']
y = cabecera(c, 5, 'Cálculo', 'La compra en el mercado', 'manejar el dinero de la compra y comprobar el cambio.')
y = instruccion(c, y, '1. Mira los precios y contesta. Puedes hacer las cuentas en el margen.')
alto = len(precios) * 7 * mm + 5 * mm
c.setFillColor(LIL); c.roundRect(M, y - alto, W - 2 * M, alto, 4 * mm, stroke=0, fill=1); c.setFillColor(black)
for i, (f, v, u) in enumerate(precios):
    cy = y - 8 * mm - i * 7 * mm
    c.setFont(B, 17); c.drawString(M + 10 * mm, cy, f)
    c.setFont(R, 17); c.drawRightString(W - M - 10 * mm, cy, f'{euros(v)} {u}')
y -= alto + 5 * mm
qs = ['¿Cuánto cuestan 2 kilos de naranjas?',
      'Compras una docena de huevos y 2 barras de pan. ¿Cuánto pagas?',
      'Pagas esa compra con un billete de 10 €. ¿Cuánto te devuelven?',
      '¿Cuánto cuesta medio kilo de plátanos?',
      'Llevas 5 €. ¿Te llega para 1 kilo de plátanos, 1 kilo de naranjas y una barra de pan? ¿Cuánto te sobra o te falta?',
      '¿Qué cuesta más: 3 litros de leche o una docena de huevos? ¿Cuánto más?',
      'Compras 3 barras de pan para toda la semana. ¿Cuánto pagas?']
for i, q in enumerate(qs, 1):
    yq = parrafo(c, f'{i}. {q}', M, y, W - 2 * M - 42 * mm, estilo(14))
    caja(c, W - M - 36 * mm, y - 9.5 * mm, 36 * mm, 10.5 * mm, 1.3)
    y = min(yq, y - 10.5 * mm) - 1.8 * mm
y = instruccion(c, y, '2. Continúa cada serie.')
for ini in (['5', '10', '15'], ['100', '93', '86']):
    x = M
    for s in ini + ['', '', '']:
        caja(c, x, y - 11 * mm, 24 * mm, 10 * mm, 1.3)
        if s: c.setFont(B, 16); c.drawCentredString(x + 12 * mm, y - 7.8 * mm, s)
        x += 28 * mm
    y -= 12.5 * mm
ayuda(c, 'si le cuestan los céntimos, usad monedas de verdad. Lo importante es razonar cada paso, no la rapidez: dejad que escriba las cuentas. Si se atasca en la segunda serie, pregúntale cuánto baja de un número al siguiente.')
pie(c, 8)
c.showPage()

# ---------------------------------------------------------------- 9. Soluciones
c.setFillColor(VIO); c.setFont(B, 28); c.drawString(M, H - 30 * mm, 'Soluciones'); c.setFillColor(black)
detalles = ['el martes', 'a las diez', 'la farmacia', 'las pastillas', 'de su marido, Antonio', 'el mercado',
            'medio kilo de gambas', 'un pollo', 'dos barras de pan', 'su vecina Lola', 'el nieto se casa en junio',
            'vuelve a las doce y media, cuando empieza a llover']
assert len(detalles) == 12
sol = [
    ('Ficha 1. Orientación', f'Datos de hoy: comprobadlos juntos. Calendario: 1) {dia_sem(18)}. 2) el día {martes[2]}. '
     f'3) {len(domingos)} domingos ({", ".join(map(str, domingos[:-1]))} y {domingos[-1]}). 4) el {next(d for d in range(13, 32) if dia_sem(d) == "miércoles")}. '
     f'5) el {dentro_semana.day} de abril. Meses: febrero y abril; junio y agosto; diciembre y febrero.'),
    ('Ficha 2. Memoria', '1) El martes. 2) A las diez. 3) A la farmacia. 4) Para su marido, Antonio. 5) Gambas, un pollo y pan. '
     '6) Con su vecina Lola. 7) Que su nieto se casa en junio. 8) Empezaba a llover. '
     'Los 12 detalles de la parte 4: ' + '; '.join(detalles) + '.'),
    ('Ficha 3. Atención', f'Hay {nm} letras M y {nn} letras N. Serie: ' + ' '.join(serie) + '. Cuenta atrás: 30, 27, 24, 21, 18, 15, 12, 9.'),
    ('Ficha 4. Lenguaje', 'Grupos: vale cualquier palabra correcta. Contrarios: ' + ', '.join(b for _, b in contrarios) +
     '. Refrán: a veces es mejor callar; quien habla sin pensar se puede meter en líos. Frases: ' + ', '.join(b for _, b in completar) + '.'),
    ('Ficha 5. Cálculo', f'1) {euros(r1)}. 2) {euros(r2)}. 3) {euros(r3)}. 4) {euros(r4)}. '
     f'5) No llega: cuesta {euros(r5)} y faltan {euros(r5 - 5)}. 6) {"Los 3 litros de leche" if 3 * pr["Leche"] > pr["Huevos"] else "La docena de huevos"}, {euros(abs(3 * pr["Leche"] - pr["Huevos"]))} más ({euros(3 * pr["Leche"])} la leche y {euros(pr["Huevos"])} los huevos). 7) {euros(3 * pr["Pan"])}. Series: 20, 25, 30 y 79, 72, 65.'),
]
y = H - 42 * mm
for t, d in sol:
    y = parrafo(c, f'<b>{t}</b>', M, y, W - 2 * M, estilo(16, B, VIO))
    y = parrafo(c, d, M, y - 1 * mm, W - 2 * M, estilo(14)) - 7 * mm
pie(c, 9)
c.showPage()

# ---------------------------------------------------------------- 10. Registro
c.setFillColor(VIO); c.setFont(B, 28); c.drawString(M, H - 30 * mm, 'Registro de la semana'); c.setFillColor(black)
parrafo(c, 'Marca cómo fue cada ficha. Te ayudará a ver qué le cuesta más y a contárselo a su médico si notas cambios.', M, H - 38 * mm, W - 2 * M, estilo(14, color=GRIS))
cols_ = [('Ficha', 42 * mm), ('Fecha', 26 * mm), ('Bien', 16 * mm), ('Con ayuda', 26 * mm), ('Difícil', 20 * mm), ('Observaciones', W - 2 * M - 130 * mm)]
y = H - 60 * mm
x = M
c.setFillColor(LIL); c.rect(M, y - 12 * mm, W - 2 * M, 12 * mm, stroke=0, fill=1); c.setFillColor(black)
for t, w in cols_:
    c.setFont(B, 13); c.drawString(x + 2 * mm, y - 8 * mm, t); x += w
c.setStrokeColor(LINEA); c.setLineWidth(1)
for i in range(5):
    yy = y - 12 * mm - (i + 1) * 26 * mm
    c.line(M, yy, W - M, yy)
    c.setFont(R, 14); c.drawString(M + 2 * mm, yy + 16 * mm, f'{i + 1}. ' + ['Orientación', 'Memoria', 'Atención', 'Lenguaje', 'Cálculo'][i])
    x = M + 68 * mm
    for w in (16 * mm, 26 * mm, 20 * mm):
        c.setStrokeColor(VIO); c.setLineWidth(1.4); c.rect(x + 4 * mm, yy + 9 * mm, 7 * mm, 7 * mm, stroke=1, fill=0); x += w
    c.setStrokeColor(LINEA); c.setLineWidth(1)
pie(c, 10)
c.showPage()

# ---------------------------------------------------------------- 11. Cierre
c.setFillColor(VIO); c.setFont(B, 28); c.drawString(M, H - 30 * mm, '¿Os han servido?'); c.setFillColor(black)
y = parrafo(c, 'Esta muestra es una parte de un pack de un mes. Los packs completos traen <b>20 fichas para 4 semanas</b>, de lunes a viernes, con la guía, las soluciones y el registro, y están pensados para cada enfermedad, cada fase, cada nivel de estudios y cada edad.', M, H - 44 * mm, W - 2 * M, estilo(17))
y = parrafo(c, 'Si esta muestra le ha resultado fácil, los packs de deterioro leve traen más reto; si le ha costado mucho, los de fase moderada son más cortos y con más apoyos.', M, y - 6 * mm, W - 2 * M, estilo(15))
y = parrafo(c, 'Alzheimer, Parkinson, demencia con cuerpos de Lewy, frontotemporal, afasia progresiva primaria, demencia vascular, Huntington, esclerosis múltiple, ELA, parálisis supranuclear y personas aún sin diagnóstico.', M, y - 6 * mm, W - 2 * M, estilo(15, color=GRIS))
c.setFillColor(LIL); c.roundRect(M, y - 40 * mm, W - 2 * M, 28 * mm, 4 * mm, stroke=0, fill=1)
c.setFillColor(VIO); c.setFont(B, 22); c.drawCentredString(W / 2, y - 24 * mm, WEB)
c.setFillColor(black)
parrafo(c, 'Material de estimulación cognitiva. No es un producto sanitario y no sustituye la valoración ni el tratamiento de los profesionales que atienden a la persona.', M, 40 * mm, W - 2 * M, estilo(12, color=GRIS))
pie(c, 11)
c.showPage()
c.save()

# Quitar los comentarios que reportlab escribe en la cabecera y el final del PDF
# (ningún rastro de la herramienta). Si no está pikepdf, se avisa y se deja como está.
try:
    import pikepdf
    salida = sys.argv[1] if len(sys.argv) > 1 else 'muestra.pdf'
    with pikepdf.open(salida, allow_overwriting_input=True) as pdf:
        pdf.save(salida)
except ImportError:
    print('Aviso: instala pikepdf (pip install pikepdf) para limpiar los comentarios del PDF.')
print('M:', nm, 'N:', nn, '| calc:', r1, r2, r3, r4, r5)
