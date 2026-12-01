# Páginas legales de Actividades Neurocognitivas: aviso legal, condiciones de venta, desistimiento y privacidad.
# Los datos del titular se leen de un JSON aparte (no se guarda en el repositorio):
#   python3 sitios/hacer_legales.py datos_titular.json
# Claves: titular, nif, domicilio, email, telefono. Sin JSON, se generan con huecos marcados.
import json, os, sys, html

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, 'actividadesneurocognitivas')
D = {'titular': '[NOMBRE DEL TITULAR]', 'nif': '[NIF]', 'domicilio': '[DOMICILIO]', 'email': '[CORREO]', 'telefono': '[TELÉFONO]'}
if len(sys.argv) > 1:
    D.update(json.load(open(sys.argv[1], encoding='utf-8')))
D = {k: html.escape(v) for k, v in D.items()}
FECHA = '30 de noviembre de 2026'
PRECIO = '1,99 €'

CSS = '''@font-face{font-family:Lexend;font-weight:400;font-display:swap;src:url(fonts/Lexend-Regular.woff2) format("woff2")}
@font-face{font-family:Lexend;font-weight:700;font-display:swap;src:url(fonts/Lexend-Bold.woff2) format("woff2")}
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#16121d);--ink:light-dark(#1d1a24,#efeaf6);--soft:light-dark(#5c5468,#b9b0c7);--vio:#3d2466;--vio2:light-dark(#efe8fa,#2a2139);--line:light-dark(#ddd5e8,#3b3249)}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Lexend,system-ui,sans-serif}
nav{background:var(--vio);color:#fff;padding:14px max(5vw,16px)}
nav a{color:#fff;font-weight:700;text-decoration:none}
main{max-width:820px;margin:0 auto;padding:32px max(5vw,16px) 64px}
h1{font-size:clamp(28px,4vw,40px);line-height:1.15;margin:0 0 6px}
h2{font-size:21px;margin:30px 0 6px}
p,li{margin:8px 0}
.nota{color:var(--soft);font-size:15px}
.caja{background:var(--vio2);border-radius:12px;padding:16px 20px;margin:16px 0}
.btn{display:inline-block;background:var(--vio);color:#fff;font-weight:700;text-decoration:none;padding:12px 20px;border-radius:10px;margin-top:8px}
footer{border-top:1px solid var(--line);padding:20px max(5vw,16px);font-size:15px;color:var(--soft);text-align:center}
footer a{color:inherit}
a{color:inherit}'''

PIE = '<footer><a href="./">Inicio</a> | <a href="aviso-legal.html">Aviso legal</a> | <a href="condiciones.html">Condiciones de venta</a> | <a href="desistimiento.html">Desistimiento</a> | <a href="privacidad.html">Privacidad</a></footer>'

def pagina(nombre, titulo, descripcion, cuerpo, fecha=None):
    fecha = fecha or FECHA
    doc = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} | Actividades Neurocognitivas</title>
<meta name="description" content="{descripcion}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
</head>
<body>
<nav><a href="./">Actividades Neurocognitivas</a></nav>
<main>
<h1>{titulo}</h1>
<p class="nota">Última actualización: {fecha}.</p>
{cuerpo}
</main>
{PIE}
</body>
</html>
'''
    open(os.path.join(SALIDA, nombre), 'w', encoding='utf-8').write(doc)

TITULAR = f'''<div class="caja"><p><b>Titular:</b> {D["titular"]}<br><b>NIF:</b> {D["nif"]}<br><b>Domicilio:</b> {D["domicilio"]}<br>
<b>Correo electrónico:</b> <a href="mailto:{D["email"]}">{D["email"]}</a><br><b>Teléfono:</b> {D["telefono"]}</p></div>'''

pagina('aviso-legal.html', 'Aviso legal', 'Datos del titular y condiciones de uso de la web Actividades Neurocognitivas.', f'''
<h2>Quién está detrás de esta web</h2>
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico, estos son los datos del titular de actividadesneurocognitivas.pages.dev:</p>
{TITULAR}
<h2>Qué ofrece</h2>
<p>Fichas de estimulación cognitiva para imprimir, en PDF, para usar en casa o en el centro. Es material de estimulación: <b>no es un producto sanitario</b>, no sirve para diagnosticar y no sustituye la valoración ni el tratamiento de los profesionales que atienden a la persona.</p>
<h2>Precios y compras</h2>
<p>Los precios se muestran en euros, con todos los impuestos incluidos. Las compras se hacen en la tienda de Payhip y se pagan con tarjeta (Stripe) o con PayPal. Las condiciones de cada compra están en <a href="condiciones.html">Condiciones de venta</a>.</p>
<h2>Propiedad intelectual</h2>
<p>Los textos, las fichas y su diseño son obra del titular. Las fotos son de Wikimedia Commons, con licencia libre, y su autor y licencia figuran en cada pack. Se pueden imprimir las fichas compradas para el uso descrito en su licencia; no se permite copiarlas para venderlas, compartir el PDF ni publicarlo.</p>
<h2>Responsabilidad</h2>
<p>El titular cuida que el contenido sea correcto, pero las fichas no son un tratamiento. Ante cualquier duda sobre la salud de la persona, consultad con su médico o con los profesionales que la atienden.</p>
<h2>Ley aplicable</h2>
<p>Esta web se rige por la ley española. Si compras como consumidor, conservas los derechos que te da la ley de tu país de residencia.</p>
''')

pagina('condiciones.html', 'Condiciones de venta', 'Condiciones de compra de los packs de fichas de estimulación cognitiva.', f'''
<h2>1. Quién vende</h2>
{TITULAR}
<h2>2. Qué se vende</h2>
<p>Packs de fichas de estimulación cognitiva en PDF para imprimir en A4. Cada pack es para un perfil (enfermedad, fase, estudios y edad) y trae 20 fichas para 4 semanas, una guía para quien acompaña, las soluciones y una hoja de registro. Lo que trae cada pack y su número de páginas se indica en su ficha de la tienda.</p>
<p>Es material de estimulación cognitiva: no es un producto sanitario, no cura ni frena ninguna enfermedad y no sustituye la atención profesional.</p>
<h2>3. Precio</h2>
<p>Cada pack cuesta {PRECIO}, con todos los impuestos incluidos. No hay gastos de envío: se entrega por descarga.</p>
<h2>4. Pago</h2>
<p>La compra se hace en la tienda de Payhip, que gestiona el cobro y el IVA. Se puede pagar con tarjeta, a través de Stripe, o con PayPal. El titular no ve ni guarda los datos de tu tarjeta.</p>
<h2>5. Entrega</h2>
<p>Al terminar el pago, los archivos del pack (uno o varios PDF, según se indique en la ficha del producto) se descargan al momento y recibes además un correo con el enlace de descarga.</p>
<h2>6. Licencia de uso</h2>
<p>Puedes imprimir las copias que necesites para la persona a la que van destinadas o, si eres un profesional o un centro, para las personas que atiendes. No se permite revender las fichas, compartir los PDF con otras personas o centros ni publicarlo en internet.</p>
<h2>7. Derecho de desistimiento</h2>
<p>Como regla general, al comprar a distancia tienes 14 días naturales para desistir sin dar explicaciones. Con el contenido digital hay una excepción: si, antes de la descarga, pides expresamente la entrega inmediata y aceptas que así pierdes el derecho de desistimiento, lo pierdes en cuanto empieza la descarga. En la compra se te pedirá ese consentimiento y lo recibirás confirmado por escrito.</p>
<p>Si todavía no has descargado el pack, puedes desistir dentro de los 14 días desde la compra. Cómo hacerlo: <a href="desistimiento.html">Desistimiento</a>. Te devolveremos el importe en un plazo máximo de 14 días, por el mismo medio de pago.</p>
<h2>8. Si algo falla</h2>
<p>Si el archivo no se descarga, está dañado o no corresponde al perfil que compraste, escríbenos a <a href="mailto:{D["email"]}">{D["email"]}</a>: te enviaremos el archivo correcto o, si no es posible, te devolveremos el dinero. Esto no limita los derechos de garantía que te da la ley.</p>
<h2>9. Atención y reclamaciones</h2>
<p>Para cualquier duda o reclamación, escribe a <a href="mailto:{D["email"]}">{D["email"]}</a>. Responderemos lo antes posible. También puedes acudir a los servicios de consumo de tu comunidad autónoma.</p>
<h2>10. Ley aplicable</h2>
<p>Estas condiciones se rigen por la ley española, sin perjuicio de los derechos que te reconozca como consumidor la ley de tu país de residencia.</p>
''')

asunto = 'Desistimiento del contrato'
cuerpo_mail = ('Comunico que desisto de mi contrato de compra del siguiente producto:%0D%0A%0D%0AProducto: %0D%0AFecha del pedido: %0D%0A'
               'Nombre: %0D%0ACorreo con el que compré: %0D%0A%0D%0AFecha: ')
pagina('desistimiento.html', 'Desistimiento', 'Cómo desistir de una compra de Actividades Neurocognitivas.', f'''
<p>Si compraste un pack y todavía no lo has descargado, puedes desistir de la compra dentro de los 14 días naturales desde el pedido, sin dar explicaciones.</p>
<p>Si al comprar pediste la entrega inmediata y aceptaste perder el desistimiento, y ya empezaste la descarga, el derecho de desistimiento ya no se aplica. Aun así, si el archivo falla, escríbenos: lo solucionamos o te devolvemos el dinero.</p>
<h2>Cómo desistir</h2>
<p>Pulsa el botón y envía el correo con tus datos. Te confirmaremos la recepción por escrito, con la fecha y la hora, y te devolveremos el importe en un plazo máximo de 14 días por el mismo medio de pago.</p>
<p><a class="btn" href="mailto:{D["email"]}?subject={asunto.replace(' ', '%20')}&amp;body={cuerpo_mail}">Desistir del contrato aquí</a></p>
<h2>Modelo de formulario de desistimiento</h2>
<p class="nota">Solo tienes que rellenarlo y enviarlo si quieres desistir del contrato.</p>
<div class="caja">
<p>A la atención de {D["titular"]}, {D["domicilio"]}, {D["email"]}:</p>
<p>Por la presente le comunico que desisto de mi contrato de venta del siguiente bien o prestación del siguiente servicio:</p>
<p>Pedido el / recibido el:<br>Nombre del consumidor:<br>Dirección del consumidor:<br>Firma del consumidor (solo si el presente formulario se presenta en papel):<br>Fecha:</p>
</div>
''')

pagina('privacidad.html', 'Privacidad', 'Cómo trata Actividades Neurocognitivas los datos personales.', f'''
<h2>La web</h2>
<p>Esta web no usa cookies, no tiene formularios y no recoge datos personales. Las fuentes están alojadas en la propia web. El alojamiento lo presta Cloudflare, que puede registrar datos técnicos de las visitas (como la dirección IP) por seguridad. Para saber cuántas visitas recibe la web usamos Cloudflare Web Analytics, que no usa cookies ni identifica a nadie: solo da cifras de conjunto, como páginas vistas, país y desde dónde se llega.</p>
<h2>Las compras</h2>
<p><b>Responsable:</b> {D["titular"]}, NIF {D["nif"]}, {D["domicilio"]}. Contacto: <a href="mailto:{D["email"]}">{D["email"]}</a>.</p>
<p><b>Qué datos:</b> al comprar en la tienda de Payhip, recibimos tu nombre, tu correo electrónico, el producto comprado, su importe y tu país (por los impuestos). Los datos de pago los tratan Stripe o PayPal; nosotros no los vemos.</p>
<p><b>Para qué:</b> para entregarte el pack, emitir la documentación de la venta, atender tus consultas y reclamaciones, y gestionar un posible desistimiento. No los usamos para enviarte publicidad.</p>
<p><b>Con qué base:</b> la compra que has hecho (artículo 6.1.b del Reglamento General de Protección de Datos) y las obligaciones legales de facturación y contabilidad (artículo 6.1.c).</p>
<p><b>Cuánto tiempo:</b> mientras sea necesario para atender la compra y, después, el tiempo que exigen las normas fiscales y mercantiles (por regla general, hasta 6 años).</p>
<p><b>Quién más los trata:</b> Payhip, que gestiona la tienda y el cobro (Reino Unido, país con decisión de adecuación de la Unión Europea); Stripe y PayPal, para el pago; y Cloudflare, para el alojamiento de la web y el recuento de visitas. No vendemos ni cedemos tus datos a nadie más.</p>
<p><b>Tus derechos:</b> puedes pedir el acceso, la rectificación, la supresión, la limitación o la portabilidad de tus datos y oponerte a su tratamiento, escribiendo a <a href="mailto:{D["email"]}">{D["email"]}</a>. Si no te atendemos bien, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>
''', fecha='1 de diciembre de 2026')
print('Páginas generadas en', SALIDA, '| datos de titular:', 'completos' if '[' not in ''.join(D.values()) else 'PENDIENTES')
