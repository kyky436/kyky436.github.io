import exhibits
import gallery
"""Build the static public pages with Python 3. Keep private materials outside this repository."""
import json
from pathlib import Path
research=json.loads(Path('research.json').read_text())
from html import escape as e

projects=json.loads(Path('projects.json').read_text())
media=json.loads(Path('media.json').read_text())
contact='<a href="https://www.linkedin.com/in/karina-keming-yang-37ar653/">LinkedIn ↗</a>'

import re
def page(*args):
    html=render_page(*args)
    path=next((f'projects/{k}.html' for k,p in projects.items() if p['name']==args[0]),'projects/research.html' if args[0]=='Research Journey' else '')
    social=Path(path).stem or 'home'
    canonical='https://kyky436.github.io/'+path
    html=html.replace('</head>',f'<link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:url" content="{canonical}"><meta property="og:title" content="{e(args[0])} · Karina Keming Yang"><meta property="og:description" content="{e(args[1])}"><meta property="og:image" content="https://kyky436.github.io/assets/social/{social}.png"><meta property="og:image:alt" content="{e(args[0])} · Field Notes by Karina Keming Yang"><meta name="twitter:card" content="summary_large_image"></head>')
    return re.sub(r'(?<!aria-hidden="true">)([↗↓↑→←])',r'<span aria-hidden="true">\1</span>',html)

def render_page(title,desc,body,base=''):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#ffffff">
<title>{e(title)} · Karina Keming Yang</title><meta name="description" content="{e(desc)}">
<link rel="icon" href="{base}assets/star.svg"><link rel="stylesheet" href="{base}assets/style.css"><script src="{base}assets/main.js" defer></script></head>
<body><a class="skip" href="#main">Skip to content</a>
<div class="topline"></div><div class="container"><header class="nav"><a class="wordmark" href="{base}index.html" aria-label="K. — Karina Yang home">K.</a>
<nav class="top-nav" aria-label="Main"><a href="{base}index.html#work">Work</a><a href="{base}index.html#posters">Posters</a><a href="{base}projects/research.html">Research</a><a href="{base}index.html#about">About</a>{contact}</nav></header></div>
<main id="main">{body}</main>
<footer class="footer"><div class="container"><div class="footer-row micro"><span>© Karina Keming Yang</span><a href="mailto:keminy1@uci.edu">keminy1@uci.edu</a>{contact}<a href="https://github.com/kyky436">GitHub ↗</a><a href="{base}index.html#work">Back to work ↑</a></div></div></footer></body></html>'''

def pair(keys,base='../'):
    out=''
    for key in keys:
        file,label,alt,*url=media[key]
        path=base+'assets/'+file
        out+=f'<figure class="{key}"><a href="{e(url[0]) if url else path}"><img src="{path}" alt="{e(alt)}"></a><figcaption>{e(label)}</figcaption></figure>'
    return '<div class="pair plates">'+out+'</div>'

import sys
private='--review' in sys.argv
out=Path('../field-notes') if private else Path('.')

def panel(label,body):
    return f'<aside class="record"><span class="eyebrow">{e(label)}</span>{body}</aside>'

def route(*steps):
    return '<ol class="route">'+''.join(f'<li>{e(step)}</li>' for step in steps)+'</ol>'

def link(key):
    return f'<a class="explore" href="{key}.html">{e(projects[key]["name"])} →</a>'

tree="""<figure class="tree"><svg viewBox="0 0 440 290" role="img" aria-labelledby="tree-name tree-desc">
<title id="tree-name">Two meanings of a connection</title><desc id="tree-desc">Solid branches show two revisions and an abandoned alternative from a first draft. A dashed strand shows a possible influence from a course reading on draft three.</desc>
<path fill="#3655b9" d="M36 249 Q75 166 166 160 Q260 155 357 73 Q275 156 166 168 Q83 173 48 253 Z M165 164 Q246 162 301 225 Q247 172 165 167 Z"/>
<path stroke="#171b21" stroke-width="2" fill="none" stroke-dasharray="4 5" d="M82 50 C215 18 220 134 357 73"/>
<g fill="#3655b9"><ellipse cx="42" cy="250" rx="10" ry="7"/><ellipse cx="166" cy="164" rx="9" ry="6"/><ellipse cx="357" cy="73" rx="7" ry="5"/><ellipse cx="301" cy="225" rx="6" ry="4"/></g>
<circle cx="82" cy="50" r="5"/><text x="21" y="34">Course reading</text><text x="15" y="281">Draft 1</text><text x="127" y="144">Draft 2</text><text x="333" y="52">Draft 3</text><text x="250" y="254">Set aside</text></svg>
<figcaption>Solid / version history<br>Dashed / possible influence</figcaption></figure>"""
openings={
'dcc':pair(['move','shirt']),
'made-of-many':pair(['prototype','wordpress']),
'critters':panel('Workshop plan · Illuminations',route('Pick an animal','Give it what it needs','Give it what it loves','Choose whether to share it')),
'threadback':panel('Design diagram · Illustrative example',tree+'<small>Created for this case study from the proposed interaction model.</small>'),
'archive':'<figure class="exhibit" id="months"><a href="../assets/archive-months.png"><img src="../assets/archive-months.png" alt="Monthly record counts from February through November 2026. November peaks at 432."></a><figcaption>Local build · February–November selected. The two handles narrow the year to ten months. Switch between monthly and yearly views or choose 3 months, 6 months, 1 year or all dates. November led 2026 with 432 of 2,030 records.</figcaption></figure>',
'petr':panel('Research notebook · Question development',route('March / Names and reference','June / Campus sticker culture','November / Coding and interpretation','December / IRB submission')),
'chnnd':panel('Chinese-Speaking Neurodivergent Community',route('An invitation in two languages','A poster on campus','A gathering on November 12')),
'access-translated':panel('Proposed workshop · Independent project',route('Notice the situation','Describe the barrier','Explore an adjustment'))}
openings['chnnd']=gallery.figure(gallery.works['meetup'])
if private:
    openings['threadback']='''<figure><a href="../assets/nov2.webp"><img src="../assets/nov2.webp" alt="Early Threadback desktop prototype with a dotted line linking a sequence of files."></a><figcaption>Mike Chen · Desktop prototype · 19 Nov 2026</figcaption></figure>'''
def milestones(title,items):
    return '<section class="sequence"><h2>'+e(title)+'</h2><div>'+''.join(f'<div class="step"><span class="eyebrow">{e(key)}</span><p>{e(value)}</p></div>' for key,value in items)+'</div></section>'
def section(label,copy):
    return f'<section><h2>{e(label)}</h2><div><p>{e(copy)}</p></div></section>'
def exhibit(file,caption,alt):
    return f'<figure class="exhibit"><a href="../assets/{file}"><img src="../assets/{file}" alt="{e(alt)}"></a><figcaption>{e(caption)}</figcaption></figure>'
rows=''
for i,(slug,p) in enumerate(projects.items(),1):
    thumb=f'<img class="proof" alt="" src="assets/social/{slug}-thumb.png">' if i<=3 else ''
    rows+=f'''<a class="project" data-category="{p['tags']}" href="projects/{slug}.html"><span class="project-number">{i:02}</span><div><h3 class="project-title">{e(p['name'])}</h3><span class="stage">{e(p['stage'])}</span><p class="project-description">{e(p['summary'])}</p></div><span class="project-type">{thumb}{p['type']}</span><span class="project-arrow" aria-hidden="true">↗</span></a>'''
    first,last=p['heading'].split('|')
    body=f'''<div class="container"><div class="casebar"><a href="../index.html#work">← All work</a><span>{i:02} / {len(projects):02}</span><a class="download" href="../pdf/{slug}.pdf" download>Project PDF ↓</a></div>
    {exhibits.metadata(slug,p,media)}<section class="case-hero {slug}"><div>
    <h1>{e(first)} <em>{e(last)}</em></h1><p class="case-lede">{e(p['lead'])}</p><span class="micro">{e(p['status'])}</span></div>{openings[slug]}</section>
    <div class="case-body">'''
    body+=exhibits.extra(slug,p)
    for label,copy in p['sections']:
        body+=section(label,copy)
        for anchor,file,caption,alt in p.get('slides',[]):
            if anchor==label:
                body+=exhibit(file,caption,alt)
        if label=='Walk → Move':
            body+='<div class="revision"><span class="eyebrow">Slogan revision</span><p><s>Walk</s> <em>Move</em> Together.</p></div>'
        if label=='Posters and wayfinding':
            body+=gallery.collection()
        if label=='Choosing an entry point' and private:
            body+=exhibit('petr-02.png','Private review · October 2026 proposal / 02','One name, several research problems. The question is how creators choose pseudonyms for themselves, not how they title stickers.')
            body+=exhibit('petr-03.png','Private review · October 2026 proposal / 03','Methodological inspiration. A participant chooses a meaningful object. For petr, the creator’s pseudonym becomes the starting point of a semi-structured interview.')
        if label=='19 Nov · The linear prototype' and private:
            views=['Sign-in screen','Connect a folder','Linear thread of files','CSV preview','Markdown source inspection','Second file preview']
            body+='<div class="micro">19 November 2026 / Mike Chen · Private prototype review</div><div class="screens">'+''.join(exhibit(f'nov{k}.webp',f'{k+1:02} / {v}',f'Threadback desktop prototype. {v}.') for k,v in enumerate(views))+'</div>'
        if label=='23 Nov · A rope has limits':
            body+=milestones('Four design questions',[('01 Nov','Where did I leave off?'),('17–23 Nov','How are these things connected?'),('17 Dec','What evidence supports a link?'),('22 Dec','How did this idea evolve?')])
            if private:
                body+=panel('2.0 / Explanatory diagram · Not a product screen',tree)
        if label=='A small control':
            body+='<figure class="range"><div aria-hidden="true">────○══════○────</div><figcaption>Time selection sketch / Two endpoints on one line</figcaption></figure>'
        if label=='One line in two languages':
            body+='<blockquote>A casual space to connect and share experiences around neurodivergence <span lang="zh-Hans">(如孤独症[自闭症]/ADHD等)</span>.</blockquote>'
        if label=='From wall to RSVP':
            body+=milestones('Two different counts',[('Discovery · Early check','3 of 10 respondents mentioned a flyer.'),('First gathering · 12 Nov','19 RSVPs. 7 in-person attendees.')])
    if slug=='archive':
        body+='<h2 class="module-title">Raccoon Archives · 浣熊档案库</h2><dl class="modules">'+''.join(f'<div><dt>{e(m)}</dt><dd class="micro">{e(status)}</dd><dd>{e(copy)}</dd></div>' for m,status,copy in p['modules'])+'</dl><blockquote>'+e(p['closing'])+'</blockquote>'
    if 'tools' in p:
        body+=section('Tools & AI assistance',p['tools'])
    if 'request' in p:
        body+=f'<p class="request"><small>{e(p["request"])} <a href="mailto:keminy1@uci.edu">email me</a>.</small></p>'
    related={'dcc':'critters','critters':'access-translated','access-translated':'chnnd','chnnd':'made-of-many','made-of-many':'dcc','archive':'threadback','threadback':'archive','petr':'threadback'}
    body+=f'</div><div class="case-cta"><a class="download" href="../pdf/Karina-Yang-Product-Design-Portfolio.pdf" download>12-page portfolio PDF ↓</a><br><br><span class="micro">Related work</span><br>{link(related[slug])}</div></div>'
    (out/f'projects/{slug}.html').write_text(page(p['name'],p['summary'],body,'../'))
journey = '<div class="container"><div class="casebar"><a href="../index.html#work">← All work</a><a class="download" href="../pdf/Karina-Yang-Resume.pdf">Résumé PDF ↗</a></div><div class="case-body journey"><span class="eyebrow">UC Irvine / Cognitive sciences</span><h1>Research <em>journey</em></h1><p class="case-lede">'+e(research['lead'])+'</p>'
for date,lab,copy in research['entries']:
    anchor=' id="urop"' if date=='March 2026' else ''
    journey+=f'<section{anchor}><span class="eyebrow">{e(date)}</span><div><h2>{e(lab)}</h2><p>{e(copy)}</p></div></section>'
journey+='<div class="case-cta">'+link('petr')+' · '+contact+'</div></div></div>'
(out/'projects/research.html').write_text(page('Research Journey',research['lead'],journey,'../'))
home=Path('home.template').read_text().format(intro=e(research['intro']),move_alt=e(media['move'][2]))+f'''<div class="project-list">{rows}</div></section>
<section id="about" class="container"><h2>About <em>me</em></h2><div><p>I study cognitive sciences and minor in philosophy at UC Irvine. I expect to graduate in March 2028. A raccoon I drew for a campus T-shirt became the starting point for an art workshop proposal. Thinking about my two names led me to ask how sticker creators choose theirs.</p>
<p>As a UROP Fellow, I study speech and rhythm. I’m also developing an independent project on how Petr creators choose their names.</p>
<p class="micro">GPA 3.883 / 4.000</p><a class="explore" href="projects/research.html">Research journey →</a><br>
<a class="explore" href="pdf/Karina-Yang-Product-Design-Portfolio.pdf" download>Download the 12-page portfolio ↓</a></div></section>'''
home+=gallery.highlights()
(out/'index.html').write_text(page('Field Notes','Karina Keming Yang’s design portfolio at UC Irvine.',home))

if not private:
    urls=['']+[f'projects/{k}.html' for k in [*projects,'research']]+['pdf/Karina-Yang-Product-Design-Portfolio.pdf','pdf/Karina-Yang-Resume.pdf']
    Path('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://kyky436.github.io/{u}</loc></url>' for u in urls)+'</urlset>')
    Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://kyky436.github.io/sitemap.xml\n')
