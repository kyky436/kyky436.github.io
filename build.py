"""Build the static public pages with Python 3. Keep private materials outside this repository."""
import json
from pathlib import Path
from html import escape as e

projects=json.loads(Path('projects.json').read_text())
media=json.loads(Path('media.json').read_text())
contact='<a href="https://www.linkedin.com/in/karina-keming-yang-37ar653/">LinkedIn ↗</a>'

def page(title,desc,body,base=''):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#ffffff">
<title>{e(title)} · Karina Keming Yang</title><meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="{base}assets/style.css"><script src="{base}assets/main.js" defer></script></head>
<body><a class="skip" href="#main">Skip to content</a><div class="draft-note">Working draft · Selected projects in progress</div>
<div class="topline"></div><div class="container"><header class="nav"><a class="wordmark" href="{base}index.html" aria-label="Karina Yang home">K.</a>
<nav class="top-nav" aria-label="Main"><a href="{base}index.html#work">Work</a><a href="{base}index.html#gallery">Gallery</a><a href="{base}index.html#about">About</a>{contact}</nav></header></div>
<main id="main">{body}</main>
<footer class="footer"><div class="container"><span class="eyebrow">Research × Design × Systems</span><div class="footer-head">Curiosity is<br><em>a practice.</em></div>
<div class="footer-row micro"><span>© Karina Keming Yang</span>{contact}<a href="https://github.com/kyky436">GitHub ↗</a><a href="{base}index.html#work">Back to work ↑</a></div></div></footer></body></html>'''

def pair(keys,base='../'):
    out=''
    for key in keys:
        file,label,alt,*url=media[key]
        path=base+'assets/'+file
        out+=f'<figure class="{key}"><a href="{e(url[0]) if url else path}"><img src="{path}" alt="{e(alt)}"></a><figcaption>{e(label)}</figcaption></figure>'
    return '<div class="pair plates">'+out+'</div>'

archive='''<div class="experiment"><span class="eyebrow">Archive logic · Interactive walkthrough</span><h2>Should these records be linked?</h2>
<p>01 / Move Together illustration</p><p>02 / T-shirt mockup</p>
<details><summary>Review the suggested link</summary><p>The same pair of animals and crosswalk appear on both pieces. The second record shows an application of the first.</p>
<button type="button" class="filter" id="review" aria-pressed="false">Accept link</button>
<p role="status" id="link-state">Two source records · Link awaiting review</p></details>
<small>Illustrative example using public work. Changes last only on this page.</small></div>'''
threads='''<div class="experiment"><span class="eyebrow">Interaction sketch · Portfolio notes</span><h2>Choose a note</h2>
<div class="thread">''' + ''.join(f'<button class="filter" aria-pressed="{str(i==0).lower()}" data-note="{i}">{label}</button>' for i,label in enumerate(['01 / Sticker','02 / Archive','03 / Alt text']))+'''</div>
<div aria-live="polite"><p id="note">A creator’s name can travel with a sticker even when their legal identity stays private.</p></div>
<button id="follow" class="quiet-link">Follow “describing an image” → 03</button></div>'''
rows=''
for i,(slug,p) in enumerate(projects.items(),1):
    rows+=f'''<a class="project" data-category="{p['tags']}" href="projects/{slug}.html"><span class="project-number">/{i:02}</span><div><h3 class="project-title">{e(p['name'])}</h3><p class="project-description">{e(p['summary'])}</p></div><span class="project-type">{p['type']}</span><span class="project-arrow" aria-hidden="true">↗</span></a>'''
    first,last=p['heading'].split('|')
    body=f'''<section class="case-hero {slug}"><div class="container"><a class="backlink" href="../index.html#work">← All work</a>
    <h1>{first} <em>{last}</em></h1><span class="eyebrow">{e(p['name'])} / {e(p['role'])}</span>'''
    if slug=='dcc':
        body+=pair(['move','shirt'])
    body+=f'''<p class="case-lede">{e(p['lead'])}</p><span class="micro">{e(p['status'])}</span></div></section><div class="container"><div class="case-body">'''
    for j,(label,copy) in enumerate(p['sections']):
        if j==1:
            body+=dict(dcc=pair(['prototype','wordpress']),archive=archive,thredbook=threads).get(slug,'')
        body+=f'<section><h2>{e(label)}</h2><div><p>{e(copy)}</p></div></section>'
    for slot in p.get('slots',[]):
        body+=f'<section class="reserved"><h2>{slot}</h2><div></div></section>'
    body+='</div></div><div class="case-cta"><a href="../index.html#work">All projects ↗</a></div>'
    Path(f'projects/{slug}.html').write_text(page(p['name'],p['summary'],body,'../'))

home=Path('home.template').read_text()+f'''<div class="project-list">{rows}</div></section>
<section class="container section" id="gallery"><div class="section-head"><h2>Move <em>Together.</em></h2><a class="quiet-link" href="projects/dcc.html">DCC case study ↗</a></div>
{pair(['move','shirt'],'')}</section>
<section id="about" class="container section"><div class="section-head"><h2>Karina <em>Keming Yang</em></h2></div>
<p class="hero-intro">I study cognitive sciences at UC Irvine. My projects range from designing a study of sticker culture to the design of a personal archive. I also write Instagram alt text and image descriptions with the DCC and CHNND teams.</p>
<div class="hero-bottom">{contact}<a href="https://github.com/kyky436">GitHub ↗</a></div></section>'''
Path('index.html').write_text(page('Research, Design & Systems','Karina Keming Yang’s design and research portfolio at UC Irvine.',home))
