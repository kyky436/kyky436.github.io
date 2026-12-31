import gallery
from exhibits import table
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
    folio=number if number<=12 else number-start
    sheets.append(f'''<article id="p{number}"><header><a href="{link}">{section}</a><span>{folio:02}</span></header>
    <main>{body}</main></article>''')

def pair(keys):
    body=''
    for k in keys:
        filename,cap,alt,*links=media[k]
        body+=f'<figure><a href="{links[0] if links else url+"projects/dcc.html"}"><img class="{k}" alt="{e(alt)}" src="assets/{filename}">{e(cap)}</a></figure>'
    return '<div class="pair">'+body+'</div>'

def sections(items):
    return ''.join(f'<section><h3>{e(title.replace(" → ", " to "))}</h3><div>{e(copy)}</div></section>' for title,copy in items)

def strip(items):
    return '<div class="strip">'+''.join(f'<div><small>0{i}</small><br>{e(item)}</div>' for i,item in enumerate(items,1))+'</div>'
def accent(text):
    left,_,right=text.rpartition(' ')
    return (e(left)+' ' if left else '')+'<em>'+e(right)+'</em>'
def title(text):
    return '<h2>'+accent(text)+'</h2>'
def pull(text):
    return '<blockquote>'+e(text)+'</blockquote>'
def gallery_row(keys,caption):
    images=''
    for k in keys:
        if k in media:
            src,_,alt,*_=media[k]
        else:
            item=gallery.works[k]
            src='posters/'+k+item.get('ext','.png')
            alt=item['alt']
        images+=f'<img src="assets/{src}" alt="{e(alt)}">'
    return f'<figure class="row"><div>{images}</div><figcaption>{e(caption)}</figcaption></figure>'

def sample():
    return f'<figure class="row"><a href="{url}projects/archive.html#months"><img src="assets/archive-months.png" style="max-height:260px;object-fit:contain" alt="Monthly archive totals">Feb–Nov selected · Monthly / yearly overview · Range presets 3m / 6m / 1y / All<br>November led the year with 432 of 2,030 records in 2026.</a></figure>'
def days():
    return f'<figure class="row"><a href="{url}projects/archive.html#days"><img src="assets/archive-days.png" style="max-height:195px;object-fit:contain" alt="Calendar heatmap">343 active days in 2026 · Darker green means more records (square-root scale). Peak 35/day.</a></figure>'

def tree():
    html=Path('projects/threadback.html').read_text()
    return '<div class="diagram"><svg'+html.split('<svg',1)[1].split('</svg>')[0]+'</svg></div><small>Illustrative model · Solid branches trace versions. A dotted line marks an unverified influence.</small>'

def chapter(k,heading,body):
    a=data[k]
    sheet(k,a['name'],title(heading)+body,a['type'].upper())

def excerpts(k,*indices):
    return sections([data[k]['sections'][n] for n in indices])

def fixture(name,items):
    return '<div class="fixture"><small>'+e(name)+'</small>'+''.join('<p><b>'+e(text.split('　')[0])+'</b> '+e(text.split('　')[-1])+'</p>' for text in items)+'</div>'

def mail():
    return f'<p><a href="mailto:keminy1@uci.edu">keminy1@uci.edu</a> · <a href="{url}">kyky436.github.io</a>　<a href="{contact}">LinkedIn</a>　<a href="{url}pdf/Karina-Yang-Resume.pdf">Résumé</a></p>'

bookmarks=[('Threadback',2),('Made of Many',5),('Raccoon Archives',7),('Naming Under Pseudonymity',9),('CHNND',10),('DCC Visual Identity',11),('Research & contact',12)]
contents=''.join(f'<a class="entry" href="#p{n}"><small>{n:02}</small><span>{e(label)}</span></a>' for label,n in bookmarks)
sheet('','Portfolio','<h1>Karina <em>Keming Yang</em></h1>'+pull(research['intro'])+'<p>UC Irvine · B.S. Cognitive Sciences · Philosophy minor · March 2028 expected · GPA 3.883</p>'+mail()+title('Selected work')+contents+f'<p>Also online at <a href="{url}">kyky436.github.io</a> · Participatory art and social design case studies</p>','FIELD NOTES / PRODUCT DESIGN &amp; RESEARCH')
k='threadback'
chapter(k,'Threadback', '<small>Co-founder · Product design and information architecture · Exploratory prototype</small>'+pull(data[k]['lead'])+fixture('Four questions that changed the product',['01 Nov　Where did I leave off?','17–23 Nov　How are these things connected?','17 Dec　What evidence supports a link?','22 Dec　How did this idea evolve?'])+excerpts(k,0,3))
chapter(k,'When a line needs to branch',tree()+excerpts(k,4,5)+pull('A comparison shows what disappeared. An adviser’s comment might explain why.'))
chapter(k,'Testing the path back to a source',excerpts(k,2)+fixture('Manifest · Evaluation tasks',['Drafts　Identify the current version and its parent.','Feedback　Locate the comment behind an edit.','Outputs　Trace a result back to its script.'])+excerpts(k,6)+sections([('Responsibility',data[k]['tools'])]))
k='made-of-many'
links=f'<p class="demos"><a href="{media["prototype"][3]}">Open interactive prototype</a>　<a href="{media["wordpress"][3]}">Visit the campus website</a>　<a href="{media["prototype"][3]}design-concept.html">Design concept</a></p>'
choices=table('Implementation decisions',['Feature','Prototype','WordPress','Decision'],[
 ('Logo','Particle fidget','Static mark','Keep the identity legible'),
 ('Motion','Motion and density controls','No particle layer','Remove ambient movement'),
 ('Layout','Custom HTML','UCI shell','Keep campus navigation'),
 ('Editing','Source files','Frost Child blocks','Let staff update pages')])
chapter(k,'Made of Many',links+pull('How much motion belongs on a campus resource page?')+gallery_row(['prototype'],'HTML prototype · Each particle represents a person. Together they form the DCC mark.')+excerpts(k,1,2))
chapter(k,'From prototype to production',gallery_row(['wordpress'],'Published campus site · WordPress and the Frost Child theme')+choices+excerpts(k,4,5))
k='archive'
chapter(k,'Raccoon Archives','<small>Product design and information architecture · Private application</small>'+pull(data[k]['lead'])+excerpts(k,1,2)+sample()+excerpts(k,4))
chapter(k,'Keeping every source',excerpts(k,5,3,6)+days()+sections([('Engineering collaboration',data[k]['tools'])])+pull(data[k]['closing']))
k='petr'
chapter(k,'Naming Under Pseudonymity','<small>Qualitative research · IRB application submitted December 27, 2026</small>'+pull(data[k]['lead'])+excerpts(k,2,4)+fixture('Coding framework',['Username　Record the spelling of the handle.','Display name　Check how the creator labels the account.','Bio　Look for explicit evidence of shared authorship.'])+excerpts(k,6))
k='chnnd'
chapter(k,'CHNND · A bilingual invitation',gallery_row(['meetup'],'Chinese-Speaking Neurodivergent Community · UC Irvine')+excerpts(k,1,5,7)+f'<p><a href="{data[k]["reel"]}">Watch the campus match cut (Instagram)</a></p>')
k='dcc'
chapter(k,'Move Together',gallery_row(['move','shirt'],'Original crossing illustration and T-shirt mockup')+excerpts(k,1,2)+gallery_row(['gateway'],'Student Center digital signage · UC Irvine'))
sheet('research','Research journey',title('Research & contact')+pull(research['lead'])+sections([(lab+(' · '+date[:3]+' '+date[-4:]+'–present' if date!='Methods' else ''),copy) for date,lab,copy in research['entries']])+ '<small>UCI Illuminations Award · $1,000 (Nov 2026)　 /　 Dean’s Honor List · 7 quarters</small>'+mail(),'UC IRVINE / COGNITIVE SCIENCES')
assert len(sheets)==12

cuts={'dcc':3,'made-of-many':3,'critters':3,'threadback':3,'archive':4,'petr':3,'chnnd':3,'access-translated':3}
second=dict(zip(['dcc','made-of-many','critters','threadback','archive','petr','chnnd','access-translated'],['A visual language across campus','From prototype to production','Participation by choice','Beyond the linear thread','From a sentence to a decision','From names to evidence','From flyer to first meetup','Three drafts, one program']))
for i,(slug,p) in enumerate(data.items()):
    start=len(sheets)
    name=p['name']
    headline=p["name"]
    head=f'<h1>{accent(headline)}</h1><small>{e(p["role"])}<br>{e(p["stage"])} · {e(p["status"])}</small>'
    first=head+pull(p['lead'])
    label=f'{i+1:02} / {p["type"].upper()}'
    visual={
      'dcc':gallery_row(['move','shirt'],'Original illustration and T-shirt mockup'),
      'made-of-many':gallery_row(['prototype','wordpress'],'Interactive prototype and published WordPress site'),
      'critters':strip(['Choose an animal','Add what it needs','Add what it loves','Keep it or share']),
      'archive':days(),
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
    rest=title(second[slug])+sections(p['sections'][cut:])
    if slug=='threadback':
        sheet(slug,name,title('Reading a connection')+tree()+excerpts(slug,5),label)
        rest=title(second[slug])+excerpts(slug,3,4,6,7)
    if slug=='archive':
        rest+=pull(p['closing'])
    if slug=='chnnd':
        rest+=strip(['About 32 posted flyers','19 RSVPs','7 people in person'])
    if slug=='made-of-many':
        rest+=links
    request=f'<p><small>{e(p["request"])} <a href="mailto:keminy1@uci.edu">email me</a>.</small></p>' if 'request' in p else ''
    if 'tools' in p:
        rest+=sections([('Tools & AI assistance',p['tools'])])
    sheet(slug,name,rest+(request if slug=='archive' else ''),label)
    if slug=='archive':
        sheet(slug,name,title('Calendar to source')+sample()+sections([(m,c) for m,b,c in p['modules']]),label)
    if p.get('slides'):
        slides=''.join(f'<figure><a href="{url}assets/{file}"><img src="assets/{file}" alt="{e(alt)}">{e(cap)}</a></figure>' for _,file,cap,alt in p['slides'])
        sheet(slug,name,'<div class="slides">'+slides+'</div>'+request,label)
    if slug=='dcc':
        sheet(slug,name,title('Campus communication')+gallery_row(['gateway'],'Student Center marquee')+gallery_row(['pride','wellness'],'October pop-ups · LGBT Resource Center and Wellness Center')+gallery_row(['womxn','paws'],'November events · Womxn’s Center and Paws, Rights & Trivia!'),label)
        sheet(slug,name,title('People and details')+gallery_row(['staff','karina'],'Meet the DCC team · Cover and Karina Keming Yang')+gallery_row(['tea'],'Coffee & Tea · Cat, raccoon, whale and floral cup illustrations')+sections([('Design study',p['sections'][8][1])]),label)
        sheet(slug,name,title('Working drafts & visual studies')+gallery_row(['nuggets','reading','time'],'Nuggets of Advice · Series, reading and time management')+gallery_row(['gems','transfer','map'],'Collage, transit lines and a campus map')+gallery_row(['serif','narrow','round'],'Masthead studies · Serif, condensed and rounded'),label)
    if slug=='chnnd':
        sheet(slug,name,title('The meetup flyer')+gallery.wall([gallery.works['meetup']],url,True),label)
    ranges[slug]=(start,len(sheets))
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),Quiet)
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
    t=b.new_page()
    t.emulate_media(media='print')
    t.goto(f'http://127.0.0.1:{server.server_port}/robots.txt')
    t.set_content(f'<!doctype html><html lang="en"><head><base href="http://127.0.0.1:{server.server_port}/"><meta charset="utf-8"><title>Karina Keming Yang · Design Portfolio</title><link href="assets/print.css" rel="stylesheet"></head><body>'+''.join(sheets)+'</body></html>')
    t.evaluate('document.fonts.ready')
    assert t.evaluate('''["DM Sans","DM Mono","Instrument Serif"].every(name=>[...document.fonts].some(f=>f.family===name && f.status==="loaded"))''')
    assert t.evaluate('[...document.images].every(i=>i.naturalWidth)')
    print(t.evaluate("""[...document.querySelectorAll('main')].map(m=>{
        let z=1; while(m.getBoundingClientRect().height>975 && z>.75){z-=.01;m.style.zoom=z}
        if(m.getBoundingClientRect().height>975)throw Error(m.parentNode.id)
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
book=fitz.open()
book.insert_pdf(doc,from_page=0,to_page=11)
cover=book[0]
for name,n in bookmarks:
    rect=cover.search_for(name)[0]
    cover.insert_link({'kind':fitz.LINK_GOTO,'page':n-1,'from':fitz.Rect(39,rect.y0-3,553,rect.y1+3),'to':fitz.Point(0,0)})
book.set_toc([[1,title,n] for title,n in bookmarks])
book.set_metadata({'title':'Product Design Portfolio · Karina Keming Yang','author':'Karina Keming Yang'})
book.save(folder/'Karina-Yang-Portfolio.pdf',garbage=1,deflate=True)
with fitz.open(folder/'Karina-Yang-Portfolio.pdf') as check:
    assert [x['page']+1 for x in check[0].get_links() if x['kind']==fitz.LINK_GOTO]==[n for _,n in bookmarks]
for slug,(a,b) in ranges.items():
    single=fitz.open()
    single.insert_pdf(doc,from_page=a,to_page=b-1)
    single.set_metadata({'title':data[slug]['name'],'author':'Karina Keming Yang'})
    single.save(folder/(slug+'.pdf'),garbage=1,deflate=True)
