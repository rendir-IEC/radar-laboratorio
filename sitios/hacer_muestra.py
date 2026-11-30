# Muestra gratuita: 5 fichas de estimulación cognitiva (Alzheimer, fase leve, estudios básicos).
# Uso: python3 hacer_muestra.py salida.pdf
import random, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas

F = '/home/claude/muestra/fonts/'
for n in ('Lexend-Regular', 'Lexend-Medium', 'Lexend-Bold'):
    pdfmetrics.registerFont(TTFont(n, F + n + '.ttf'))
# el texto usa Lexend (cero sin barra, más fácil para personas mayores)
pdfmetrics.registerFont(TTFont('Atkinson-Regular', F + 'Lexend-Regular.ttf'))
pdfmetrics.registerFont(TTFont('Atkinson-Bold', F + 'Lexend-Bold.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('Atkinson-Regular', normal='Atkinson-Regular', bold='Atkinson-Bold')

W, H = A4
M = 20 * mm
VIO = HexColor('#3d2466')
LIL = HexColor('#efe8fa')
GRIS = HexColor('#5c5468')
PEN = HexColor('#f2c230')
WEB = 'actividadesneurocognitivas.pages.dev'
TOTAL = 10

def estilo(tam, fuente='Atkinson-Regular', color=black, lead=None, align=0):
    return ParagraphStyle('s', fontName=fuente, fontSize=tam, leading=lead or tam * 1.35, textColor=color, alignment=align)

def parrafo(c, texto, x, y, ancho, st):
    p = Paragraph(texto, st)
    w, h = p.wrap(ancho, H)
    p.drawOn(c, x, y - h)
    return y - h

def pie(c, n):
    c.setFont('Atkinson-Regular', 10)
    c.setFillColor(GRIS)
    c.drawString(M, 12 * mm, 'Actividades Neurocognitivas · Muestra gratuita · Alzheimer, fase leve · Estudios básicos')
    c.drawRightString(W - M, 12 * mm, f'{n} / {TOTAL}')
    c.setFillColor(black)

def cabecera(c, num, area, titulo):
    c.setFillColor(VIO)
    c.rect(0, H - 34 * mm, W, 34 * mm, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont('Lexend-Medium', 13)
    c.drawString(M, H - 13 * mm, f'Ficha {num} de 5 · {area}')
    c.setFont('Lexend-Bold', 26)
    c.drawString(M, H - 26 * mm, titulo)
    c.setFillColor(black)
    # fecha y nombre
    c.setFont('Atkinson-Regular', 13)
    c.drawString(M, H - 44 * mm, 'Nombre: ________________________')
    c.drawString(W / 2 + 22 * mm, H - 44 * mm, 'Fecha: ____________')
    return H - 54 * mm

def instruccion(c, y, texto, tam=19):
    return parrafo(c, f'<b>{texto}</b>', M, y, W - 2 * M, estilo(tam, 'Atkinson-Bold', VIO)) - 6 * mm

def ayuda(c, texto):
    c.setFillColor(LIL)
    c.roundRect(M, 20 * mm, W - 2 * M, 22 * mm, 4 * mm, stroke=0, fill=1)
    c.setFillColor(black)
    parrafo(c, '<b>Para quien acompaña:</b> ' + texto, M + 5 * mm, 38 * mm, W - 2 * M - 10 * mm, estilo(12.5, color=HexColor('#2b2533')))

def caja(c, x, y, w, h, grosor=1.6):
    c.setStrokeColor(VIO)
    c.setLineWidth(grosor)
    c.roundRect(x, y, w, h, 3 * mm, stroke=1, fill=0)

def opciones(c, x, y, palabras, tam=20, sep=10 * mm):
    c.setFont('Atkinson-Regular', tam)
    for p in palabras:
        c.drawString(x, y, p)
        x += pdfmetrics.stringWidth(p, 'Atkinson-Regular', tam) + sep
    return x

c = canvas.Canvas(sys.argv[1] if len(sys.argv) > 1 else 'muestra.pdf', pagesize=A4)
c.setTitle('Muestra gratuita de fichas de estimulación cognitiva: Alzheimer, fase leve')
c.setAuthor('Actividades Neurocognitivas')
c.setSubject('5 fichas para imprimir, con guía para quien acompaña y soluciones')

# 1. Portada
c.setFillColor(VIO)
c.rect(0, 0, W, H, stroke=0, fill=1)
c.setFillColor(white)
c.setFont('Lexend-Medium', 16)
c.drawString(M, H - 30 * mm, 'Actividades Neurocognitivas')
y = parrafo(c, 'Fichas de estimulación cognitiva', M, H - 60 * mm, W - 2 * M, estilo(40, 'Lexend-Bold', white, 44))
y = parrafo(c, 'Muestra gratuita: 5 fichas para imprimir', M, y - 8 * mm, W - 2 * M, estilo(22, 'Lexend-Medium', PEN, 28))
datos = [('Enfermedad', 'Alzheimer'), ('Fase', 'Leve'), ('Estudios', 'Básicos (lee y escribe palabras y frases cortas)'), ('Duración', 'Una ficha al día, unos 15 a 20 minutos')]
y -= 16 * mm
for k, v in datos:
    c.setFont('Atkinson-Bold', 15); c.setFillColor(HexColor('#d7cceb')); c.drawString(M, y, k)
    c.setFont('Atkinson-Regular', 17); c.setFillColor(white); c.drawString(M + 42 * mm, y, v)
    y -= 11 * mm
# hoja dibujada
c.saveState(); c.translate(W - M - 62 * mm, 40 * mm); c.rotate(-6)
c.setFillColor(white); c.roundRect(0, 0, 58 * mm, 76 * mm, 2 * mm, stroke=0, fill=1)
c.setStrokeColor(HexColor('#cfc5dd')); c.setLineWidth(2)
for i in range(6): c.line(8 * mm, (60 - i * 9) * mm, 50 * mm, (60 - i * 9) * mm)
c.setFillColor(VIO); c.rect(0, 68 * mm, 58 * mm, 8 * mm, stroke=0, fill=1)
c.restoreState()
c.saveState(); c.translate(W - M - 20 * mm, 30 * mm); c.rotate(35)
c.setFillColor(PEN); c.rect(0, 0, 9 * mm, 60 * mm, stroke=0, fill=1)
c.setFillColor(HexColor('#e8cfa0')); p = c.beginPath(); p.moveTo(0, 0); p.lineTo(9 * mm, 0); p.lineTo(4.5 * mm, -10 * mm); p.close(); c.drawPath(p, stroke=0, fill=1)
c.restoreState()
c.setFont('Atkinson-Regular', 12); c.setFillColor(HexColor('#d7cceb'))
parrafo(c, 'Material de estimulación cognitiva para usar en casa o en el centro. No es un producto sanitario, no sustituye la valoración ni el tratamiento de los profesionales que atienden a la persona y no sirve para diagnosticar. Puedes imprimir esta muestra para uso personal o de tu centro.', M, 52 * mm, W - 2 * M - 75 * mm, estilo(11, color=HexColor('#d7cceb')))
c.setFillColor(white); c.setFont('Atkinson-Bold', 13); c.drawString(M, 14 * mm, WEB)
c.showPage()

# 2. Guía para quien acompaña
c.setFillColor(VIO); c.setFont('Lexend-Bold', 28); c.drawString(M, H - 30 * mm, 'Antes de empezar')
y = parrafo(c, 'Una guía corta para quien acompaña: familiar, cuidador o profesional.', M, H - 40 * mm, W - 2 * M, estilo(15, color=GRIS))
consejos = [
    ('Un buen momento', 'Elegid una hora del día en que esté descansado, mejor por la mañana, y siempre la misma. Un sitio tranquilo, con buena luz, sin la televisión puesta.'),
    ('Una ficha al día', 'Entre 15 y 20 minutos. Es mejor poco y a menudo que mucho de golpe.'),
    ('Gafas y lápiz', 'Que tenga puestas sus gafas y, si oye mal, su audífono. Mejor lápiz y goma que bolígrafo.'),
    ('No es un examen', 'Lo importante es hacerlo, no acertar. Valorad el esfuerzo y no corrijáis en rojo ni con prisas.'),
    ('Si se atasca', 'Primero espera. Después da una pista pequeña, luego una más clara. Si sigue sin salir, hacedlo juntos y pasad a lo siguiente.'),
    ('Si se cansa o se enfada', 'Parad. Se puede terminar otro día. Que la ficha deje buen sabor de boca.'),
    ('Hablad de lo que sale', 'Si una ficha le trae un recuerdo, dejad que lo cuente: eso también es estimulación.'),
    ('Apuntad cómo va', 'Al final tienes una hoja de registro. Si notas cambios claros de un día a otro, coméntalo con su médico.'),
]
y -= 6 * mm
for t, d in consejos:
    c.setFillColor(PEN); c.circle(M + 3 * mm, y - 3.2 * mm, 2.6 * mm, stroke=0, fill=1)
    y = parrafo(c, f'<b>{t}.</b> {d}', M + 10 * mm, y, W - 2 * M - 10 * mm, estilo(15)) - 5 * mm
pie(c, 2)
c.showPage()

# 3. Ficha 1: orientación
y = cabecera(c, 1, 'Orientación', 'Hoy es...')
y = instruccion(c, y, 'Escribe la respuesta en cada recuadro. Si lo necesitas, puedes mirar un calendario.')
for et in ('Día de la semana', 'Día del mes', 'Mes', 'Año'):
    c.setFont('Atkinson-Bold', 18); c.drawString(M, y - 8 * mm, et)
    caja(c, M + 62 * mm, y - 13 * mm, W - 2 * M - 62 * mm, 15 * mm)
    y -= 19 * mm
y -= 2 * mm
y = instruccion(c, y, 'Rodea la respuesta correcta.')
preguntas = [('¿En qué estación del año estamos?', ['Primavera', 'Verano', 'Otoño', 'Invierno']),
             ('¿Qué momento del día es ahora?', ['Mañana', 'Tarde', 'Noche']),
             ('¿Dónde estamos?', ['En casa', 'En el centro', 'En otro sitio'])]
for q, ops in preguntas:
    c.setFont('Atkinson-Bold', 17); c.drawString(M, y - 6 * mm, q)
    opciones(c, M + 4 * mm, y - 17 * mm, ops, 19, 12 * mm)
    y -= 25 * mm
ayuda(c, 'si no recuerda la fecha, no le corrijas: mirad juntos el calendario o el periódico y que la copie. Repetir esta ficha cada lunes ayuda a fijar la rutina.')
pie(c, 3)
c.showPage()

# 4. Ficha 2: memoria
lista = ['pan', 'leche', 'tomates', 'jabón', 'naranjas', 'café']
y = cabecera(c, 2, 'Memoria', 'La lista de la compra')
y = instruccion(c, y, '1. Lee la lista en voz alta dos veces, despacio. Intenta recordarla.')
c.setFillColor(LIL); c.roundRect(M, y - 52 * mm, W - 2 * M, 52 * mm, 4 * mm, stroke=0, fill=1); c.setFillColor(black)
c.setFont('Lexend-Bold', 26)
for i, p in enumerate(lista):
    cx = M + 12 * mm + (i % 2) * 85 * mm
    cy = y - 15 * mm - (i // 2) * 15 * mm
    c.drawString(cx, cy, '•  ' + p)
y -= 60 * mm
c.setDash(6, 4); c.setStrokeColor(GRIS); c.setLineWidth(1.2); c.line(M - 8 * mm, y, W - M + 8 * mm, y); c.setDash()
c.setFont('Atkinson-Regular', 12); c.setFillColor(GRIS); c.drawCentredString(W / 2, y + 2 * mm, 'Dobla la hoja por esta línea para tapar la lista')
c.setFillColor(black)
y -= 8 * mm
y = instruccion(c, y, '2. Sin mirar la lista, rodea las cosas que había que comprar.')
distr = ['pan', 'azúcar', 'leche', 'patatas', 'tomates', 'arroz', 'jabón', 'huevos', 'naranjas', 'aceite', 'café', 'galletas']
random.Random(7).shuffle(distr)
c.setFont('Atkinson-Regular', 22)
for i, p in enumerate(distr):
    cx = M + 4 * mm + (i % 3) * 58 * mm
    cy = y - 10 * mm - (i // 3) * 16 * mm
    c.drawString(cx, cy, p)
ayuda(c, 'cuenta cuántas ha rodeado bien. Si le cuesta, haced primero la lista en voz alta juntos. Otro día podéis intentar decirlas sin mirar las opciones.')
pie(c, 4)
c.showPage()

# 5. Ficha 3: atención
rng = random.Random(42)
letras = 'BCDEFGHIJLMNOPRSTUV'
filas, cols = 9, 10
rej = []
na = 0
for r in range(filas):
    fila = []
    for k in range(cols):
        if rng.random() < 0.17:
            fila.append('A'); na += 1
        else:
            fila.append(rng.choice(letras))
    rej.append(fila)
y = cabecera(c, 3, 'Atención', 'Busca la letra A')
y = instruccion(c, y, 'Tacha con una raya todas las letras A que encuentres. Ve fila a fila, de izquierda a derecha. No hay prisa.')
paso = (W - 2 * M) / cols
c.setFont('Lexend-Medium', 26)
for r, fila in enumerate(rej):
    for k, ch in enumerate(fila):
        c.drawCentredString(M + paso * (k + .5), y - 12 * mm - r * 15 * mm, ch)
y -= 12 * mm + filas * 15 * mm
c.setFont('Atkinson-Bold', 18); c.drawString(M, y - 4 * mm, '¿Cuántas A has encontrado?')
caja(c, M + 108 * mm, y - 10 * mm, 30 * mm, 14 * mm)
ayuda(c, 'si se salta filas, que vaya señalando con el dedo o con una regla. La solución está al final. Si acierta casi todas, la próxima vez busca dos letras a la vez.')
pie(c, 5)
c.showPage()

# 6. Ficha 4: lenguaje
y = cabecera(c, 4, 'Lenguaje', 'Palabras y refranes')
y = instruccion(c, y, '1. Escribe tres palabras de cada grupo.')
grupos = ['Frutas', 'Animales', 'Nombres de mujer']
anch = (W - 2 * M - 10 * mm) / 3
for i, g in enumerate(grupos):
    x = M + i * (anch + 5 * mm)
    c.setFont('Atkinson-Bold', 18); c.drawString(x, y - 6 * mm, g)
    for j in range(3):
        c.setStrokeColor(GRIS); c.setLineWidth(1); c.line(x, y - 22 * mm - j * 14 * mm, x + anch - 4 * mm, y - 22 * mm - j * 14 * mm)
y -= 62 * mm
y = instruccion(c, y, '2. Completa cada refrán con la palabra que falta.')
refranes = ['A quien madruga, Dios le __________.', 'Más vale tarde que __________.', 'En casa del herrero, cuchillo de __________.', 'Quien tiene boca se __________.', 'No por mucho madrugar amanece más __________.']
for rf in refranes:
    y = parrafo(c, rf, M, y, W - 2 * M, estilo(20)) - 7 * mm
ayuda(c, 'si no le sale una palabra, da la primera sílaba como pista («na...» para «naranja»). Los refranes suelen traer recuerdos: deja que hable de ellos.')
pie(c, 6)
c.showPage()

# 7. Ficha 5: cálculo
y = cabecera(c, 5, 'Cálculo', 'En la frutería')
y = instruccion(c, y, 'Mira los precios y contesta a las preguntas.')
precios = [('Naranjas', '2 € el kilo'), ('Plátanos', '3 € el kilo'), ('Manzanas', '2 € el kilo'), ('Melón', '4 € la pieza')]
c.setFillColor(LIL); c.roundRect(M, y - 44 * mm, W - 2 * M, 44 * mm, 4 * mm, stroke=0, fill=1); c.setFillColor(black)
for i, (f, pz) in enumerate(precios):
    cy = y - 11 * mm - i * 9.5 * mm
    c.setFont('Atkinson-Bold', 20); c.drawString(M + 10 * mm, cy, f)
    c.setFont('Atkinson-Regular', 20); c.drawRightString(W - M - 10 * mm, cy, pz)
y -= 54 * mm
qs = ['¿Cuánto cuestan 2 kilos de naranjas?', '¿Cuánto pagas por 1 kilo de plátanos y 1 kilo de manzanas?', '¿Qué es más caro: un melón o un kilo de plátanos?', 'Compras un melón y pagas con un billete de 10 €. ¿Cuánto te devuelven?']
for i, q in enumerate(qs, 1):
    y = parrafo(c, f'{i}. {q}', M, y, W - 2 * M - 40 * mm, estilo(18))
    caja(c, W - M - 34 * mm, y - 2 * mm, 34 * mm, 13 * mm)
    y -= 12 * mm
ayuda(c, 'si le cuesta hacer la cuenta de cabeza, usad monedas de verdad o dibujadlas. Lo importante es razonar, no la rapidez.')
pie(c, 7)
c.showPage()

# 8. Soluciones
c.setFillColor(VIO); c.setFont('Lexend-Bold', 28); c.drawString(M, H - 30 * mm, 'Soluciones'); c.setFillColor(black)
sol = [
    ('Ficha 1 · Orientación', 'Depende del día en que se haga: comprobadlo juntos con un calendario.'),
    ('Ficha 2 · Memoria', 'Había que comprar: ' + ', '.join(lista) + '. Las otras seis (' + ', '.join(p for p in distr if p not in lista) + ') no estaban en la lista.'),
    ('Ficha 3 · Atención', f'Hay {na} letras A.'),
    ('Ficha 4 · Lenguaje', 'Grupos: cualquier respuesta correcta vale. Refranes: ayuda, nunca, palo, equivoca, temprano.'),
    ('Ficha 5 · Cálculo', '1) 4 €. 2) 5 €. 3) Más caro el melón (4 €) que el kilo de plátanos (3 €). 4) Te devuelven 6 €.'),
]
y = H - 44 * mm
for t, d in sol:
    y = parrafo(c, f'<b>{t}</b>', M, y, W - 2 * M, estilo(17, 'Atkinson-Bold', VIO))
    y = parrafo(c, d, M, y - 1 * mm, W - 2 * M, estilo(16)) - 8 * mm
pie(c, 8)
c.showPage()

# 9. Registro
c.setFillColor(VIO); c.setFont('Lexend-Bold', 28); c.drawString(M, H - 30 * mm, 'Registro de la semana'); c.setFillColor(black)
parrafo(c, 'Marca cómo fue cada ficha. Te ayudará a ver qué le cuesta más y a contárselo a su médico si notas cambios.', M, H - 38 * mm, W - 2 * M, estilo(14, color=GRIS))
cols_ = [('Ficha', 42 * mm), ('Fecha', 26 * mm), ('Bien', 16 * mm), ('Con ayuda', 26 * mm), ('Difícil', 20 * mm), ('Observaciones', W - 2 * M - 130 * mm)]
y = H - 60 * mm
x = M
c.setFillColor(LIL); c.rect(M, y - 12 * mm, W - 2 * M, 12 * mm, stroke=0, fill=1); c.setFillColor(black)
for t, w in cols_:
    c.setFont('Atkinson-Bold', 13); c.drawString(x + 2 * mm, y - 8 * mm, t); x += w
c.setStrokeColor(HexColor('#cfc5dd')); c.setLineWidth(1)
for i in range(5):
    yy = y - 12 * mm - (i + 1) * 26 * mm
    c.line(M, yy, W - M, yy)
    c.setFont('Atkinson-Regular', 14); c.drawString(M + 2 * mm, yy + 16 * mm, f'{i + 1}. ' + ['Orientación', 'Memoria', 'Atención', 'Lenguaje', 'Cálculo'][i])
    x = M + 68 * mm
    for w in (16 * mm, 26 * mm, 20 * mm):
        c.setStrokeColor(VIO); c.setLineWidth(1.4); c.rect(x + 4 * mm, yy + 9 * mm, 7 * mm, 7 * mm, stroke=1, fill=0); x += w
    c.setStrokeColor(HexColor('#cfc5dd')); c.setLineWidth(1)
pie(c, 9)
c.showPage()

# 10. Cierre
c.setFillColor(VIO); c.setFont('Lexend-Bold', 28); c.drawString(M, H - 30 * mm, '¿Os han servido?'); c.setFillColor(black)
y = parrafo(c, 'Esta muestra es una parte de un pack de un mes. Los packs completos traen <b>20 fichas para 4 semanas</b>, de lunes a viernes, con la guía, las soluciones y el registro, y están pensados para cada enfermedad, cada fase, cada nivel de estudios y cada edad.', M, H - 44 * mm, W - 2 * M, estilo(17))
y = parrafo(c, 'Alzheimer, Parkinson, demencia con cuerpos de Lewy, frontotemporal, afasia progresiva primaria, demencia vascular, Huntington, esclerosis múltiple, ELA, parálisis supranuclear y personas aún sin diagnóstico.', M, y - 8 * mm, W - 2 * M, estilo(15, color=GRIS))
c.setFillColor(LIL); c.roundRect(M, y - 40 * mm, W - 2 * M, 28 * mm, 4 * mm, stroke=0, fill=1)
c.setFillColor(VIO); c.setFont('Lexend-Bold', 22); c.drawCentredString(W / 2, y - 24 * mm, WEB)
c.setFillColor(black)
parrafo(c, 'Material de estimulación cognitiva. No es un producto sanitario y no sustituye la valoración ni el tratamiento de los profesionales que atienden a la persona.', M, 40 * mm, W - 2 * M, estilo(12, color=GRIS))
pie(c, 10)
c.showPage()
c.save()
print('A en la ficha 3:', na)
