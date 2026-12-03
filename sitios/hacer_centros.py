# Página para centros: presentación de la demo de estimulación a medida.
# Fuera del menú y sin indexar mientras se ofrece a los primeros centros.
import os
from hacer_paginas import cabeza, PIE, H, URL, WEB

CONTACTO = 'rendir@rendir-altorendimiento.com'
ASUNTO = 'Demostración para centros'

PASOS = [
    ('Su vida', 'La familia o el centro rellena su historia: barrio, mercado, oficio, familia, comidas, su semana, una receta y alguna foto. De ahí sale cada sesión.'),
    ('Su nivel', 'Cuatro niveles según la fase y los estudios, con las adaptaciones de su enfermedad. Cada área puede subir o bajar con sus resultados; lo decide el profesional.'),
    ('Sus datos', 'Aciertos sin ayuda y ayudas, tiempo de respuesta sin ningún reloj a la vista, la misma tarea al principio y al final, qué pasa tras una interrupción y cómo cree que le ha ido.'),
    ('Su informe', 'Comparado con la propia persona, nunca con otras: qué conserva, qué le cuesta, a qué hora rinde mejor, si se cansa, qué significa en el día a día y qué hacer.'),
]
ENFERMEDADES = [
    ('Alzheimer', 'Orientación con el calendario y recuerdos de su vida en cada sesión. Si se equivoca, primero una pista y después la respuesta.'),
    ('Esclerosis múltiple', 'Sesión en dos partes con un descanso; al empezar pregunta por el cansancio y, si es mucho, baja un nivel.'),
    ('ELA', 'Todo se contesta tocando, sin escribir ni arrastrar. El tiempo de respuesta se lee como tendencia, porque incluye el movimiento.'),
    ('Demencia frontotemporal', 'Situaciones de trato con los demás en las que ninguna opción es absurda, y una pausa antes de comprobar.'),
    ('Cuerpos de Lewy', 'Pantallas limpias, sin figuras ambiguas; en los días malos la sesión es más corta.'),
    ('Afasia progresiva primaria', 'Siempre elige entre opciones, con la primera letra como pista.'),
    ('Huntington y parálisis supranuclear', 'Un nivel por debajo, sesiones más cortas y pocas cosas en cada pantalla.'),
    ('Demencia vascular o mixta', 'Instrucciones cortas, una cosa cada vez, y más peso en atención y planificación.'),
]
INFORME = ['Lo que sabemos de la persona, cada punto con su dato.', 'Área por área: qué mide, el resultado frente a ella misma, qué significa en el día a día y qué hacer.',
           'Un plan para la semana: cuándo, cuánto rato, qué hacer en casa y avisos para el equipo.', 'Propuestas para subir o bajar el nivel de cada área, que aplica el profesional.']


def centros():
    url = URL + 'centros/'
    titulo = 'Estimulación cognitiva a medida para centros'
    desc = 'Sesiones de estimulación cognitiva hechas con la historia de vida de cada persona, adaptadas a su enfermedad y su fase, con un informe que la compara consigo misma.'
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': titulo, 'description': desc, 'inLanguage': 'es', 'url': url}
    mail = f'mailto:{CONTACTO}?subject={ASUNTO.replace(" ", "%20")}'
    pasos = ''.join(f'<div class="step"><div class="n">{i + 1}</div><h3>{H(t)}</h3><p>{H(d)}</p></div>' for i, (t, d) in enumerate(PASOS))
    enf = ''.join(f'<div class="card"><h3>{H(t)}</h3><p>{H(d)}</p></div>' for t, d in ENFERMEDADES)
    inf = ''.join(f'<li>{H(x)}</li>' for x in INFORME)
    doc = cabeza(titulo, desc, url, ld).replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
                                                 '<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex, nofollow">') + f'''
<style>
.c-hero .in{{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center}}
.c-hero img,.c-fig img{{width:100%;height:auto;border-radius:14px;box-shadow:0 14px 40px rgba(20,8,40,.28);background:#fff}}
.c-video{{display:block;width:100%;max-width:960px;height:auto;margin-top:20px;border-radius:14px;background:#3d2466;box-shadow:0 14px 40px rgba(20,8,40,.18)}}
.c-btns{{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}}
.c-pasos{{grid-template-columns:repeat(4,minmax(0,1fr))}}
.c-dos{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(24px,4vw,56px);align-items:start}}
.c-lista{{margin-top:14px;padding-left:20px}}.c-lista li{{margin:8px 0}}
.c-enf{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;margin-top:22px}}
.c-gris{{background:#f6f2fb}}
.c-cta{{background:var(--vio);color:#fff;border-radius:16px;padding:clamp(22px,4vw,40px)}}.c-cta h2{{color:#fff;margin-top:0}}.c-cta p{{color:#e9e1f6;max-width:62ch;margin-top:10px}}
@media(max-width:900px){{.c-hero .in,.c-dos{{grid-template-columns:minmax(0,1fr)}}.c-pasos{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:560px){{.c-pasos{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<header class="hero band c-hero">
  <div class="in">
    <div>
      <p class="pill">Para centros</p>
      <h1>Estimulación cognitiva hecha con la vida de cada persona</h1>
      <p class="sub">Para centros que atienden enfermedades neurodegenerativas. Cada sesión sale de su historia de vida, se adapta a su enfermedad y su fase, y deja un informe que la compara consigo misma.</p>
      <div class="c-btns"><a class="btn y" href="/demo/">Ver la demo</a><a class="btn o" href="{mail}">Pedir una demostración de 15 minutos</a></div>
      <p class="note">La demo usa personas y datos inventados. Estamos enseñándola a centros de la Comunitat Valenciana antes de ponerla en marcha.</p>
    </div>
    <div><img src="/img/centros-sesion.webp" width="900" height="626" alt="Pantalla de una sesión: el calendario del mes y una pregunta sobre la próxima cita de la persona, con cuatro respuestas para tocar"></div>
  </div>
</header>

<section class="band" style="padding-bottom:0">
  <div class="in" style="display:block">
    <h2>La demo en dos minutos</h2>
    <p class="lead">Una sesión completa con Amparo, una persona inventada, y su informe.</p>
    <video class="c-video" controls preload="none" playsinline poster="/img/centros-video.jpg" width="960" height="540"><source src="/centros/demo-2-minutos.mp4" type="video/mp4"></video>
  </div>
</section>

<section class="band">
  <div class="in" style="display:block">
    <h2>Cómo funciona</h2>
    <div class="steps c-pasos">{pasos}</div>
  </div>
</section>

<section class="band c-gris">
  <div class="in c-dos">
    <div>
      <h2>Una sesión que le habla de su vida</h2>
      <p class="lead">Su barrio, su mercado, su familia y su receta salen en las preguntas. Las opciones se parecen entre sí, para que no baste con reconocer lo familiar. Si se equivoca, primero recibe una pista y después la respuesta: nunca se queda con el error.</p>
      <p class="lead">Se hace en una tablet o en el ordenador, tocando, y también sale en papel para imprimir.</p>
    </div>
    <div class="c-fig"><img src="/img/centros-pista.webp" width="900" height="401" alt="Una pregunta sobre la historia de la semana: tras un error aparece una pista en amarillo"></div>
  </div>
</section>

<section class="band">
  <div class="in c-dos">
    <div class="c-fig"><img src="/img/centros-informe.webp" width="1000" height="855" alt="Informe de una persona inventada: lo que sabemos de ella, cada punto con su dato"></div>
    <div>
      <h2>Lo que ve el equipo</h2>
      <ul class="c-lista">{inf}</ul>
      <p class="note" style="margin-top:14px">Es un registro de la estimulación para ajustar las sesiones. No es una valoración clínica ni un diagnóstico, y se comenta con el equipo que atiende a la persona.</p>
    </div>
  </div>
</section>

<section class="band c-gris">
  <div class="in" style="display:block">
    <h2>Adaptada a cada enfermedad</h2>
    <div class="c-enf">{enf}</div>
  </div>
</section>

<section class="band">
  <div class="in c-dos">
    <div>
      <h2>Lo que no hace</h2>
      <p class="lead">No diagnostica, no mide la enfermedad ni su evolución clínica y no es un producto sanitario. Compara a cada persona consigo misma para ajustar la estimulación, y decide el equipo que la atiende.</p>
    </div>
    <div>
      <h2>Datos</h2>
      <p class="lead">La demo no guarda nada fuera del navegador. En la versión para centros: servidores en la Unión Europea, consentimiento de la persona o de quien la representa y contrato con cada centro. Cada familia ve solo los datos de su familiar.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="in" style="display:block">
    <div class="c-cta">
      <h2>¿Os la enseñamos?</h2>
      <p>En 15 minutos, por videollamada o en vuestro centro: una sesión completa, el informe y cómo se adapta a las personas que atendéis. Después vemos juntos si os encaja.</p>
      <div class="c-btns"><a class="btn y" href="{mail}">Escribir a {CONTACTO}</a><a class="btn o" href="/demo/">Probar la demo ahora</a></div>
    </div>
    <p class="note" style="margin-top:18px">Preparada por [[AUTORA]], logopeda y neuropsicóloga. Medición con el método de RENDIR.</p>
  </div>
</section>
{PIE}
</body>
</html>
'''
    os.makedirs(os.path.join(WEB, 'centros'), exist_ok=True)
    open(os.path.join(WEB, 'centros', 'index.html'), 'w', encoding='utf-8').write(doc)
    return url


if __name__ == '__main__':
    print(centros())
