# English pages of the site (/en/): home, one page per condition and free samples.
# Public generator: only free material. The packs themselves are sold on Payhip.
import os, json
from PIL import Image
import hacer_paginas as hp

WEB, URL, H = hp.WEB, hp.URL, hp.H
EN = os.path.join(WEB, 'en')
PRICE, PRICE_BUNDLE = '€1.99', '€8.99'
STORE = {'alz|dcl|bas': 'Ny6oT', 'alz|dcl|sup': 'WusBO', 'alz|leve|bas': 'LKrJF', 'alz|leve|sup': 'F6chA', 'alz|mod|bas': 'R1vBb', 'alz|mod|sup': '0xeEl',
         'park|dcl|bas': '4Nl9S', 'park|dcl|sup': '9XtrE', 'park|leve|bas': 'Qtj2r', 'park|leve|sup': 'JFHaf', 'park|mod|bas': 'gRQyA', 'park|mod|sup': 'CBz54'}
BUNDLES = {'alz': '8wKEz', 'park': 'CTNEY'}
STAGES = [('dcl', 'Mild cognitive impairment', 'Does almost everything on their own, with some memory slips. The most challenging worksheets: longer texts, recall after half an hour and multi-step problems.'),
          ('leve', 'Mild dementia', 'Needs help with some everyday tasks. Everyday activities with support and a moderate challenge.'),
          ('mod', 'Moderate dementia', 'Needs help with many daily tasks. Shorter worksheets with fewer items, large print and more support.')]
SCHOOLING = [('bas', 'Basic schooling', 'Reads short texts and handles everyday shopping math.'),
             ('sup', 'High school or more', 'Reads easily and is used to paperwork.')]
CONDITIONS = [
    dict(k='alz', slug='alzheimers', short="Alzheimer's", name="Alzheimer's disease", sample='en/free-sample-alzheimers.pdf', nsample=3, es='alzheimer',
         desc="Printable cognitive stimulation worksheets for Alzheimer's disease, in American English: 20 worksheets for a month, by stage and schooling, with a guide for the helper and answers. Free sample.",
         hard="Memory for recent things goes first: what someone just said, where things were left, the date. Later, finding words, following conversations and handling money and appointments get harder too.",
         adapted=['Recall right away and again half an hour later, with stories and shopping lists from everyday life.',
                  'Orientation every week: calendar, bus schedule, clock and neighborhood map.',
                  'Memories from their own era: three versions by age, with events and objects from their time.',
                  'Clear instructions, no childish drawings, and a tip for the helper on every worksheet.'],
         tip=('Same time, same place', "Routine helps. Do the worksheet at the same time every day, in the same quiet spot. If they get frustrated, stop, praise the effort and try again tomorrow: it is not a test.")),
    dict(k='park', slug='parkinsons', short="Parkinson's", name="Parkinson's disease", sample='en/free-sample-parkinsons.pdf', nsample=3, es='parkinson',
         desc="Printable cognitive stimulation worksheets for Parkinson's disease, in American English: 20 worksheets for a month, nothing timed, with answers by circling or out loud. Guide and answers included. Free sample.",
         hard="Thinking often slows down, and attention, planning and switching from one task to another get harder. Small handwriting and tremor can make writing tiring, and the medication schedule changes how good each part of the day is.",
         adapted=['Nothing is timed: speed is not what is being trained.',
                  'Wherever a lot of writing would be needed, they can answer by circling, pointing or out loud, and the helper writes it down.',
                  'Attention and switching tasks: number and letter trails, same or different, schedules.',
                  'The guide suggests doing the worksheet when the medication is working best.'],
         tip=('Pick the good moment', "Do the worksheet when the medication is working best, usually an hour after a dose. If their handwriting gets small or shaky, let them answer out loud and write it down for them: the thinking is what counts.")),
]
LOGO = '<svg viewBox="0 0 30 30" aria-hidden="true"><rect x="4" y="3" width="20" height="25" rx="3" fill="#fff"/><path d="M9 10h10M9 15h10M9 20h6" stroke="#3d2466" stroke-width="2.2" stroke-linecap="round"/><path d="M20 26l7-12 2.5 1.4-7 12-3 1z" fill="#f2c230"/></svg>'
NAV = f'''<nav>
  <a class="logo" href="/en/">{LOGO}Actividades Neurocognitivas</a>
  <a class="l" href="/en/alzheimers/">Alzheimer's</a>
  <a class="l" href="/en/parkinsons/">Parkinson's</a>
  <a class="l" href="/en/free-samples/">Free samples</a>
  <a class="l" href="/" hreflang="es" lang="es">Español</a>
</nav>'''
FOOT = '''<footer class="band">
  <div class="in">
    <div>
      <p style="font-weight:700;font-size:19px;color:#fff">Actividades Neurocognitivas</p>
      <p style="margin-top:8px">Printable cognitive stimulation worksheets. Not a medical device, and no substitute for professional care.</p>
    </div>
    <div>
      <p><a href="/en/">Home</a> | <a href="/en/free-samples/">Free samples</a> | <a href="/aviso-legal" hreflang="es">Legal notice (Spanish)</a> | <a href="/condiciones" hreflang="es">Terms of sale (Spanish)</a> | <a href="/privacidad" hreflang="es">Privacy (Spanish)</a></p>
    </div>
  </div>
</footer>'''

def head(title, desc, url, ld, es_url, img='img/share-en.jpg'):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H(title)} | Actividades Neurocognitivas</title>
<meta name="description" content="{H(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="es" href="{es_url}">
<link rel="alternate" hreflang="x-default" href="{es_url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="Actividades Neurocognitivas">
<meta property="og:title" content="{H(title)}">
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

def write(rel, doc):
    os.makedirs(os.path.join(WEB, rel), exist_ok=True)
    open(os.path.join(WEB, rel, 'index.html'), 'w', encoding='utf-8').write(doc)

def sample_list(c):
    return [(a, t) for a, t in SAMPLE_SHEETS[c['k']]]

# The three worksheets in each free sample (they match MUESTRAS in the private generator).
SAMPLE_SHEETS = {'alz': [('Memory', "Linda's errands: a short story to remember"), ('Math', 'Grocery shopping: prices and change'), ('Memory', 'Things from the past: real photos of old objects')],
                 'park': [('Orientation', 'The month calendar'), ('Attention', 'Same or different? Checking addresses, doses and bills'), ('Orientation', 'The bus and the clock')]}

def condition_page(c):
    url = URL + f'en/{c["slug"]}/'
    title = f'Cognitive stimulation worksheets for {c["name"]}'
    rows = ''
    for k, stage, txt in STAGES:
        cells = ''.join(f'<td data-l="{lab}"><a class="btn v buy" href="https://payhip.com/b/{STORE[f"{c["k"]}|{k}|{ks}"]}" aria-label="Buy the {H(c["short"])} pack, {stage.lower()}, {lab.lower()}, for {PRICE}">Buy, {PRICE}</a></td>' for ks, lab, _ in SCHOOLING)
        rows += f'<tr><th scope="row"><b>{stage}</b><span class="sm">{txt}</span></th>{cells}</tr>\n'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': URL + 'en/'},
                                                         {'@type': 'ListItem', 'position': 2, 'name': c['short'], 'item': url}]},
        {'@type': 'Product', 'name': f'Cognitive stimulation worksheet packs for {c["name"]}', 'description': c['desc'], 'inLanguage': 'en-US',
         'image': URL + f'img/ficha-en-{c["slug"]}.webp', 'creator': {'@type': 'Person', 'name': '[[AUTORA]]', 'jobTitle': 'Speech and language therapist and neuropsychologist'},
         'brand': {'@type': 'Brand', 'name': 'Actividades Neurocognitivas'},
         'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'EUR', 'lowPrice': '1.99', 'highPrice': '8.99', 'offerCount': 7, 'availability': 'https://schema.org/InStock', 'url': url}}]}
    other = [o for o in CONDITIONS if o is not c][0]
    adapted = ''.join(f'<li>{H(a)}</li>' for a in c['adapted'])
    sheets = ''.join(f'<li>{H(a)}: {H(t)}</li>' for a, t in sample_list(c))
    doc = head(title, c['desc'], url, ld, URL + c['es'] + '/') + f'''
<header class="hero band">
  <div class="in hero2">
    <div>
      <p class="crumbs"><a href="/en/">Home</a> / {H(c['short'])}</p>
      <h1>{H(title)}</h1>
      <p class="sub">Printable worksheets in American English, for use at home or in a care setting. Each pack has 20 worksheets for a month, a guide for the helper and the answers, for {PRICE}.</p>
      <div class="cta"><a class="btn y" href="/{c['sample']}" download>Download {c['nsample']} free worksheets</a><a class="btn o" href="#packs">Choose a pack</a></div>
      <p class="note">The sample is a PDF: no sign-up, no email needed. Worksheets prepared by [[AUTORA]], speech and language therapist and neuropsychologist.</p>
    </div>
    <img class="hoja" src="/img/ficha-en-{c['slug']}.webp" width="620" height="802" alt="A worksheet from the free sample for {H(c['name'])}">
  </div>
</header>

<section class="band">
  <div class="in cols">
    <div>
      <h2>What tends to get harder</h2>
      <p class="lead">{H(c['hard'])}</p>
    </div>
    <div>
      <h2>How the worksheets are adapted</h2>
      <ul class="inside big">{adapted}</ul>
    </div>
  </div>
</section>

<section class="band alt" id="packs">
  <div class="in">
    <h2>Choose a pack</h2>
    <p class="lead">There are six packs for {H(c['name'])}: three stages and two schooling levels. Each one comes with three PDFs, one per age group (under 65, 65 to 80, and over 80), because the names in the stories and the events from their era change. Instant download, US Letter size.</p>
    <div class="three"><table class="packs">
      <thead><tr><th scope="col">Stage</th>{''.join(f'<th scope="col">{lab}<span class="sm">{txt}</span></th>' for _, lab, txt in SCHOOLING)}</tr></thead>
      <tbody>
{rows}      </tbody>
    </table></div>
    <div class="lote"><div><b>Complete bundle: all 6 packs for {PRICE_BUNDLE}</b><span>The three stages and both schooling levels, 120 worksheets. Bought separately they would cost €11.94. Made for care centers, therapists and families who want every level at hand.</span></div><a class="btn y" href="https://payhip.com/b/{BUNDLES[c['k']]}">Buy the bundle, {PRICE_BUNDLE}</a></div>
    <p class="note" style="margin-top:14px">Not sure about the stage? Their neurologist or doctor can tell you. If in doubt, try the free sample first, which is for mild dementia: if it is very easy, look at the mild cognitive impairment row; if it is very hard, the moderate dementia one. Prices are in euros; your card converts them automatically.</p>
  </div>
</section>

<section class="band" id="sample">
  <div class="in cols">
    <div>
      <h2>Free sample: {c['nsample']} worksheets for {H(c['name'])}</h2>
      <p class="lead">From the pack for mild dementia and basic schooling, with the guide for the helper and the answers. Prints on US Letter.</p>
      <ul class="inside">{sheets}</ul>
      <p style="margin-top:18px"><a class="btn y" href="/{c['sample']}" download>Download the sample (PDF)</a></p>
    </div>
    <div>
      <h2>What each pack includes</h2>
      <ul class="inside">
        <li>20 worksheets for 4 weeks, one a day Monday to Friday, 20 to 30 minutes each.</li>
        <li>Orientation, memory, attention, language and math, built on everyday tasks.</li>
        <li>A short guide for the helper, with tips for {H(c['name'])}.</li>
        <li>Answers for every worksheet and a monthly progress log.</li>
        <li>Three PDFs, one per age group. Print as many copies as you need for the person or for your center.</li>
      </ul>
    </div>
  </div>
</section>

<section class="band alt">
  <div class="in cols">
    <div>
      <h2>A tip for the helper</h2>
      <p class="lead"><b>{H(c['tip'][0])}.</b> {H(c['tip'][1])}</p>
      <p class="lead">And always: one worksheet a day, in a quiet spot with good light, with their glasses on. Doing it matters more than getting it right.</p>
    </div>
    <div>
      <h2>Questions</h2>
      <details><summary>How do I get it?</summary><p>After paying in our Payhip store you get the download link on screen and by email. There are three PDFs, one per age group: use the one that fits the person.</p></details>
      <details><summary>Can I print it more than once?</summary><p>Yes, as many copies as you need for the person or for your center. Reselling or sharing the PDF is not allowed.</p></details>
      <details><summary>Does it replace therapy?</summary><p>No. It is cognitive stimulation material for use at home or in a care setting. It does not cure or slow down the disease, it is not a medical device and it does not replace assessment or treatment by the professionals who care for the person.</p></details>
      <details><summary>What if I pick the wrong level?</summary><p>Try the free sample first. Each pack ends with a progress log: if almost everything goes well without help, next month can be a more challenging level; if almost everything is hard, one with more support.</p></details>
    </div>
  </div>
</section>

<section class="band">
  <div class="in">
    <h2 style="font-size:26px">Also in English</h2>
    <ul class="otras"><li><a href="/en/{other['slug']}/">Worksheets for {H(other['name'])}</a></li><li><a href="/en/free-samples/">Free samples</a></li></ul>
  </div>
</section>
{FOOT}
</body>
</html>
'''
    write(f'en/{c["slug"]}', doc)
    return url

def samples_page():
    url = URL + 'en/free-samples/'
    title = 'Free printable cognitive stimulation worksheets (PDF)'
    desc = "Download free printable cognitive stimulation worksheets in English: a sample for Alzheimer's disease and one for Parkinson's disease, with a guide for the helper and answers."
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'url': url, 'inLanguage': 'en-US',
          'hasPart': [{'@type': 'DigitalDocument', 'name': f'Free sample for {c["name"]}', 'url': URL + c['sample'], 'encodingFormat': 'application/pdf'} for c in CONDITIONS]}
    cards = ''.join(f'''<article class="gcard">
  <img src="/img/ficha-en-{c['slug']}.webp" width="620" height="802" loading="lazy" alt="Worksheet from the free sample for {H(c['name'])}">
  <div>
    <h3>{H(c['name'])}</h3>
    <p class="sm">{c['nsample']} worksheets: {H('; '.join(t for _, t in sample_list(c)))}.</p>
    <p class="acc"><a class="btn y" href="/{c['sample']}" download>Download PDF</a> <a href="/en/{c['slug']}/">See the packs</a></p>
  </div>
</article>
''' for c in CONDITIONS)
    doc = head(title, desc, url, ld, URL + 'fichas-gratis/') + f'''
<header class="hero band">
  <div class="in">
    <p class="crumbs"><a href="/en/">Home</a> / Free samples</p>
    <h1>{title}</h1>
    <p class="sub">One sample per condition, taken from our packs: worksheets ready to print on US Letter, with the guide for the helper and the answers. No sign-up, no email needed.</p>
    <p class="note">Worksheets prepared by [[AUTORA]], speech and language therapist and neuropsychologist.</p>
  </div>
</header>

<section class="band">
  <div class="in">
    <div class="grid-g">
{cards}    </div>
    <p class="note" style="margin-top:22px">You may print the samples and share them as they are, without changing or selling them. They are cognitive stimulation material: not a medical device, and no substitute for assessment or treatment by professionals.</p>
  </div>
</section>
{FOOT}
</body>
</html>
'''
    write('en/free-samples', doc)
    return url

def home():
    url = URL + 'en/'
    title = 'Printable cognitive stimulation worksheets for Alzheimer\'s and Parkinson\'s'
    desc = "Printable cognitive stimulation worksheets in American English, adapted to the condition, the stage, the person's schooling and their age. One month per pack, with a guide and answers. Free samples."
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': title, 'url': url, 'inLanguage': 'en-US',
          'publisher': {'@type': 'Organization', 'name': 'Actividades Neurocognitivas', 'url': URL}}
    cards = ''.join(f'''<article class="gcard">
  <img src="/img/ficha-en-{c['slug']}.webp" width="620" height="802" loading="lazy" alt="Worksheet for {H(c['name'])}">
  <div>
    <h3>{H(c['name'])}</h3>
    <p class="sm">Six packs: three stages and two schooling levels, {PRICE} each, or all six for {PRICE_BUNDLE}.</p>
    <p class="acc"><a class="btn v" href="/en/{c['slug']}/">See the packs</a> <a href="/{c['sample']}" download>Free sample</a></p>
  </div>
</article>
''' for c in CONDITIONS)
    doc = head(title, desc, url, ld, URL) + f'''
<header class="hero band">
  <div class="in">
    <h1>{H(title)}</h1>
    <p class="sub">A month of worksheets for an adult with memory problems, adapted to the condition, the stage, their schooling and their age. For families, caregivers and care centers. Not childish: real photos and everyday tasks.</p>
    <div class="cta"><a class="btn y" href="/en/free-samples/">Free samples</a><a class="btn o" href="#packs">Choose a pack</a></div>
    <p class="note">Worksheets prepared by [[AUTORA]], speech and language therapist and neuropsychologist.</p>
  </div>
</header>

<section class="band" id="packs">
  <div class="in">
    <h2>Choose the condition</h2>
    <div class="grid-g" style="margin-top:16px">
{cards}    </div>
  </div>
</section>

<section class="band alt">
  <div class="in cols">
    <div>
      <h2>How the packs work</h2>
      <ul class="inside big">
        <li><b>The stage:</b> mild cognitive impairment, mild dementia or moderate dementia. Each one changes how long and how hard the worksheets are.</li>
        <li><b>Their schooling:</b> basic, or high school or more. It changes the vocabulary, the texts and the math.</li>
        <li><b>Their age:</b> three PDFs in every pack, so the names and the events of their era fit the person.</li>
      </ul>
    </div>
    <div>
      <h2>What each pack includes</h2>
      <ul class="inside">
        <li>20 worksheets for 4 weeks: orientation, memory, attention, language and math.</li>
        <li>Everyday activities: appointments, groceries and change, a recipe, the bus schedule, memories.</li>
        <li>A guide for the helper, the answers and a monthly progress log.</li>
        <li>US Letter PDFs. Print as many copies as you need for the person or for your center.</li>
      </ul>
      <p class="note" style="margin-top:14px">Cognitive stimulation material. It is not a medical device and does not replace assessment or treatment by the professionals who care for the person.</p>
    </div>
  </div>
</section>
{FOOT}
</body>
</html>
'''
    write('en', doc)
    return url

def images():
    os.makedirs(os.path.join(WEB, 'img'), exist_ok=True)
    pages = {'alz': 4, 'park': 4}
    sheet = None
    for c in CONDITIONS:
        sheet = hp.preview(c['sample'], pages[c['k']], os.path.join(WEB, 'img', f'ficha-en-{c["slug"]}.webp'))
        if c['k'] == 'alz': first = sheet
    hp.imagen_compartir('Printable cognitive stimulation worksheets', "For Alzheimer's and Parkinson's. Free samples.", first, os.path.join(WEB, 'img', 'share-en.jpg'))
    return first.size

if __name__ == '__main__':
    print('preview size', images())
    urls = [home()] + [condition_page(c) for c in CONDITIONS] + [samples_page()]
    print('\n'.join(urls))
