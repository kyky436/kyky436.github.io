import gallery
"""Run after python build.py. Requires Playwright, Chromium and PyMuPDF."""
from pathlib import Path
from html import escape as e
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import json
research=json.loads(Path('research.json').read_text())
import shutil, fitz

data=json.loads(Path('projects.json').read_text())
media=json.loads(Path('media.json').read_text())
url='https://kyky436.github.io/'
contact='https://www.linkedin.com/in/karina-keming-yang-37ar653/'
folder=Path('pdf')
folder.mkdir(exist_ok=True)
sheets=[]
ranges={}
def sheet(slug,title,body,section):
    number=len(sheets)+1
    link=url+('projects/'+slug+'.html' if slug else '')
    sheets.append(f'''<article id="p{number}"><header><a href="{url}">K. / FIELD NOTES</a><span>{section}</span></header>
    <main>{body}</main><footer><a href="{contact}">Karina Keming Yang ↗</a><a href="{link}">{e(title)} ↗</a><span>{number:02}</span></footer></article>''')

def pair(keys):
    body=''
    for k in keys:
        filename,cap,alt,*links=media[k]
        body+=f'<figure><a href="{links[0] if links else url+"projects/dcc.html"}"><img class="{k}" alt="{e(alt)}" src="assets/{filename}">{e(cap)}</a></figure>'
    return '<div class="pair">'+body+'</div>'

def sections(items):
    return ''.join(f'<section><h3>{e(title)}</h3><div>{e(copy)}</div></section>' for title,copy in items)

def strip(items):
    return '<div class="strip">'+''.join(f'<div><small>0{i}</small><br>{e(item)}</div>' for i,item in enumerate(items,1))+'</div>'
def title(text):
    return '<h2>'+e(text)+'</h2>'
def pull(text):
    return '<blockquote>'+e(text)+'</blockquote>'
sheet('','Portfolio','COVER','DESIGN &amp; RESEARCH PORTFOLIO')
toc=''
cuts={'dcc':3,'made-of-many':3,'critters':3,'threadback':3,'archive':4,'petr':3,'chnnd':3,'access-translated':3}
second=['A visual language across campus','From prototype to production','Participation by choice','Beyond the linear thread','From a sentence to a decision','From names to evidence','From flyer to first meetup','Three drafts, one program']
for i,(slug,p) in enumerate(data.items()):
    start=len(sheets)
    name=p['name']
    toc+=f'<a class="entry" href="#p{start+1}"><b>{i+1:02}</b><span>{e(name)}</span><small>{e(p["type"])}</small><b>{start+1:02}</b></a>'
    headline=p['heading'].split('|')
    head=f'<h1>{e(headline[0])} <em>{e(headline[1])}</em></h1><small>{e(p["role"])}<br>{e(p["stage"])} · {e(p["status"])}</small>'
    first=head+pull(p['lead'])
    label=f'{i+1:02} / {p["type"].upper()}'
    visual={
      'dcc':pair(['move','shirt']),
      'made-of-many':pair(['prototype','wordpress']),
      'critters':strip(['Choose an animal','Add what it needs','Add what it loves','Keep it or share']),
      'archive':'<div class="quote" lang="zh-Hans">留下一点今天。零碎一点，也没关系。<br><small>Leave a little of today here. Fragments are welcome, too.</small></div>',
      'threadback':strip(['Where did I leave off?','How are these things connected?','How did this idea become what it is?']),
      'petr':strip(['March / Names and reference','June / Sticker culture','November / Corpus design','December / IRB submission']),
      'chnnd':strip(['An invitation in two languages','A poster on campus','The first meetup']),
      'access-translated':strip(['Notice','Describe','Explore'])
    }[slug]
    cut=cuts[slug]
    first+=visual+sections(p['sections'][:cut])
    if slug=='chnnd':
        first+=pull('A casual space to connect and share experiences around neurodivergence (如孤独症[自闭症]/ADHD等).')
    sheet(slug,name,first,label)
    rest=title(second[i])+sections(p['sections'][cut:])
    if slug=='threadback':
        html=Path('projects/threadback.html').read_text()
        rest+='<div class="diagram"><svg'+html.split('<svg',1)[1].split('</svg>')[0]+'</svg><small>Explanatory diagram<br>Solid / version history<br>Dashed / possible influence</small></div>'
    if slug=='archive':
        rest+='<div class="quote">────○══════○────<br><small>Date range sketch · Move either endpoint to narrow the years in view.</small></div>'
    if slug=='chnnd':
        rest+=strip(['About 32 posted flyers','19 RSVPs','7 people in person'])
    if slug=='made-of-many':
        rest+=f'<p><a href="{media["prototype"][3]}">Open prototype ↗</a>　 <a href="{media["wordpress"][3]}">Visit WordPress site ↗</a></p>'
    request=f'<p><small>{e(p["request"])} <a href="mailto:keminy1@uci.edu">email me</a>.</small></p>' if 'request' in p else ''
    if 'tools' in p:
        rest+=sections([('Tools & AI assistance',p['tools'])])
    sheet(slug,name,rest,label)
    if p.get('slides'):
        slides=''.join(f'<figure><a href="{url}assets/{file}"><img src="assets/{file}" alt="{e(alt)}">{e(cap)}</a></figure>' for _,file,cap,alt in p['slides'])
        sheet(slug,name,'<div class="slides">'+slides+'</div>'+request,label)
    if slug=='archive':
        mods=''.join(f'<div class="module"><strong>{e(a)}</strong><small>{e(b)}</small><span>{e(c)}</span></div>' for a,b,c in p['modules'])
        sheet(slug,name,title('Inside Raccoon Archives')+mods+pull(p['closing'])+request,label)
    if slug in ('dcc','chnnd'):
        for group in (gallery.groups[:-1] if slug=='dcc' else gallery.groups[-1:]):
            plates=title(group['title'])+gallery.wall(group['items'],url,True)
            if 'note' in group:
                plates+=sections([('Staff carousel' if group['items'][0]['key']=='staff' else 'Reading from a distance',group['note'])])
            sheet(slug,name,plates,label)
    ranges[slug]=(start,len(sheets))
journey=title('Research journey')+pull(research['lead'])
journey+=sections([(date,lab+' — '+copy) for date,lab,copy in research['entries']])
journey+=f'<p><a href="{url}projects/petr.html">Read the Petr case study ↗</a></p>'
sheet('research','Research journey',journey,'UC IRVINE / COGNITIVE SCIENCES')
cover=f'''<div class="cover"><div><img class="orbit" src="assets/orbit.svg" alt=""><h1>Karina<br><em>Keming Yang</em></h1>
<p>{e(research['intro'])}</p></div>
<figure><img class="move" src="assets/move.png" alt="{e(media["move"][2])}">Move Together / 2026</figure></div>
<h2>Selected <em>work</em></h2>{toc}<small><a href="{url}pdf/Karina-Yang-Resume.pdf">Résumé PDF ↗</a> · <a href="#p{len(sheets)}">Research journey / {len(sheets)}</a> · <a href="mailto:keminy1@uci.edu">keminy1@uci.edu</a></small>
<p>I’m Karina Keming Yang, a cognitive sciences student at UC Irvine. A raccoon I drew for a campus T-shirt became the starting point for an art workshop proposal. Thinking about my two names led me to ask how sticker creators choose theirs.</p>
<p>I keep a visual archive of the decisions behind my work, including the versions I set aside.</p>'''
sheets[0]=sheets[0].replace('<main>COVER</main>',f'<main>{cover}</main>')
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),Quiet)
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
    t=b.new_page()
    t.emulate_media(media='print')
    t.set_content(f'<!doctype html><html lang="en"><head><base href="http://127.0.0.1:{server.server_port}/"><meta charset="utf-8"><title>Karina Keming Yang · Design Portfolio</title><link href="assets/print.css" rel="stylesheet"></head><body>'+''.join(sheets)+'</body></html>')
    t.evaluate('document.fonts.ready')
    assert t.evaluate('[...document.images].every(i=>i.naturalWidth)')
    print(t.evaluate("""[...document.querySelectorAll('main')].map(m=>{
        let z=1; while(m.getBoundingClientRect().height>961 && z>.75){z-=.01;m.style.zoom=z}
        if(m.getBoundingClientRect().height>961)throw Error(m.parentNode.id)
        return [Math.round(m.getBoundingClientRect().height),z.toFixed(2)]
    })"""))
    raw=t.pdf(prefer_css_page_size=True,print_background=True,tagged=True)
    b.close()
server.shutdown()
doc=fitz.open(stream=raw,filetype='pdf')
assert len(doc)==len(sheets)
for l in doc[0].get_links():
    if '127.0.0.1' in l.get('uri',''):
        pg=doc[0]
        pg.delete_link(l)
        pg.insert_link(dict(kind=fitz.LINK_GOTO,page=int(l['uri'].split('#p')[-1])-1,to=fitz.Point(0,0),**{'from':l['from']}))
doc.set_toc([[1,p['name'],ranges[k][0]+1] for k,p in data.items()]+[[1,'Research journey',len(sheets)]])
doc.save(folder/'Karina-Yang-Portfolio.pdf',garbage=4,deflate=True)
for slug,(a,b) in ranges.items():
    single=fitz.open()
    single.insert_pdf(doc,from_page=a,to_page=b-1)
    single.set_metadata({'title':data[slug]['name'],'author':'Karina Keming Yang'})
    single.save(folder/(slug+'.pdf'),garbage=4,deflate=True)
