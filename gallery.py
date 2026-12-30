from pathlib import Path
from html import escape as e
import json

groups=json.loads(Path('posters.json').read_text())
works={item['key']:item for group in groups for item in group['items']}

def figure(item,base='../',pdf=False):
    src='assets/posters/'+item['key']+item.get('ext','.png')
    target=base+src
    image=src if pdf else target
    caption=f"{e(item['title'])}<br><span>{e(item['status'])}</span>"
    return f'''<figure class="plate {item['key']}"><a href="{target}"><img src="{image}" alt="{e(item['alt'])}"></a><figcaption>{caption}</figcaption></figure>'''

def wall(items,base='../',pdf=False):
    return '<div class="wall">'+''.join(figure(item,base,pdf) for item in items)+'</div>'

def collection():
    return '<div id="prints">'+''.join('<h3>'+e(g['title'])+'</h3>'+wall(g['items'])+('<p class="display-note">'+e(g['note'])+'</p>' if 'note' in g else '') for g in groups[:-1])+'</div>'

def highlights():
    return '''<section class="container" id="posters"><h2>Poster <em>wall</em></h2>'''+wall([works[k] for k in ('gateway','meetup','pride','wellness','womxn','paws')],'')+'''<div class="actions"><a class="explore" href="projects/dcc.html#prints">All DCC designs →</a><a class="explore" href="projects/chnnd.html">CHNND meetup →</a></div></section>'''
