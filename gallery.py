from pathlib import Path
from html import escape as e
import json

groups=json.loads(Path('posters.json').read_text())
works={item['key']:item for group in groups for item in group['items']}

def figure(item,base='../',pdf=False):
    src='assets/posters/'+item['key']+item.get('ext','.png')
    loading='loading="lazy" decoding="async" ' if base=='../' and not pdf and item['key']!='meetup' else ''
    target=base+src
    image=src if pdf else target
    if base=='':
        key=item['key']
        target='projects/chnnd.html' if key=='meetup' else 'projects/dcc.html#work-'+key
        item=dict(item,status='Fall 2026 · '+('Digital signage' if key=='gateway' else 'Event poster')+' · Published')
    caption=f"{e(item['title'])}<br><span>{e(item['status'])}</span>"
    if item['status']=='Working Draft' and not pdf:
        caption=e(item['title']) if base=='../' else caption
    return f'''<figure class="plate {item['key']}"><a href="{target}"><img {loading}src="{image}" alt="{e(item['alt'])}"></a><figcaption>{caption}</figcaption></figure>'''

def wall(items,base='../',pdf=False):
    return '<div class="wall">'+''.join(figure(item,base,pdf) for item in items)+'</div>'

def collection():
    choices={
        'gateway':'I kept the welcome small so the center’s name could fill two lines. Students can find the room, website and Instagram handle along the bottom.',
        'wellness':'I grouped the time and room in orange so they stand out against the lavender illustration.',
        'womxn':'I put the date and location on the sign held by the wheelchair user, bringing the invitation into the illustration.',
        'paws':'I used three photographs to move from a service dog beside a wheelchair to a playful close-up of a nose.',
        'time':'A kitchen timer turns time management into an object that belongs on the Nuggets of Advice menu.',
        'map':'I paired each center’s address with its own map so students can check which building to head for.'
    }
    picks=''.join(f'<div id="work-{k}">'+figure(works[k])+('<small>Working draft</small>' if works[k]['status']=='Working Draft' else '')+'<p>'+e(copy)+'</p></div>' for k,copy in choices.items())
    archive=''
    for i,g in enumerate(groups[:-1]):
        if i==4: archive+='<h3>Working drafts &amp; visual explorations</h3>'
        archive+='<h3>'+e(g['title'].replace(' · Drafts',''))+'</h3>'+wall(g['items'])
        if 'note' in g: archive+='<p class="display-note">'+e(g['note'])+'</p>'

    return ('<div id="prints"><h3>Six design decisions</h3><div class="picks">'+picks+
            '</div><details id="archive"><summary>Full Visual Archive · '+str(len(works)-1)+' images</summary>'+archive+'</details></div>')

def highlights():
    return '''<section class="container" id="posters"><h2>Poster <em>wall</em></h2>'''+wall([works[k] for k in ('gateway','meetup','womxn')],'')+'''<div class="actions"><a class="explore" href="projects/dcc.html#prints">DCC highlights &amp; archive →</a><a class="explore" href="projects/chnnd.html">CHNND meetup →</a></div></section>'''
