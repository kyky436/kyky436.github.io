"""Render share images from the portfolio's own artwork after build.py."""
import json, shutil
from html import escape
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path('assets').resolve()
out=root/'social'
out.mkdir(exist_ok=True)
names={k:p['name'] for k,p in json.loads(Path('projects.json').read_text()).items()}
names.update(home='Karina Keming Yang',research='Research Journey')
art={'home':'orbit.svg','research':'star.svg','made-of-many':'prototype.webp','archive':'archive-study.png','dcc':'shirt.jpg','critters':'critters-steps.png','petr':'petr-names.png','chnnd':'posters/meetup.jpg'}
tree='<svg'+Path('projects/threadback.html').read_text().split('<svg',1)[1].split('</svg>')[0]+'</svg>'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
 p=b.new_page(viewport=dict(width=1200,height=630))
 from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
 from threading import Thread
 srv=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler)
 Thread(target=srv.serve_forever,daemon=True).start()
 p.goto(f'http://127.0.0.1:{srv.server_port}/robots.txt')
 for i,(key,name) in enumerate(names.items()):
  visual=tree if key=='threadback' else '<div class="steps">01　Notice<br>02　Describe<br>03　Explore</div>' if key=='access-translated' else f'<img src="assets/{art[key]}" alt="">'
  p.set_content(f"""<link rel=stylesheet href="assets/fonts/fonts.css">
  <style>body{{margin:50px;color:#171b21;font:24px 'DM Mono'}}header{{color:#3655b9;border-bottom:2px solid;padding-bottom:18px}}
  main{{display:flex;align-items:center;gap:40px;height:490px}}h1{{font:88px/1 'Instrument Serif';width:530px;text-wrap:balance}}em,.steps{{color:#3655b9}}
  figure{{width:530px;margin:0;height:420px;display:grid;place-items:center}}img,svg{{width:100%;height:420px;object-fit:contain}}svg{{font:16px 'DM Sans'}}
  .steps{{font:56px/1.7 'Instrument Serif'}}.thumb figure,.thumb img,.thumb svg{{width:480px;height:300px}}.thumb img{{object-fit:cover;object-position:center 36%}}</style>
  <header>FIELD NOTES　 /　 KARINA KEMING YANG</header><main><h1>{escape(name.rpartition(' ')[0])} <em>{escape(name.rpartition(' ')[2])}</em></h1><figure>{visual}</figure></main>""")
  p.evaluate('document.fonts.ready')
  p.screenshot(path=out/f'{key}.png')
  if i<3:
   p.evaluate("document.body.className='thumb'")
   p.locator('figure').screenshot(path=out/f'{key}-thumb.png')
