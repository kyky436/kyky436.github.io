from html import escape as e

def metadata(k,p,m):
    links=[('Project PDF',f'../pdf/{k}.pdf')]
    if k=='made-of-many':
        links=[('Open prototype',m['prototype'][3]),('Design concept',m['prototype'][3]+'design-concept.html'),('Visit WordPress site',m['wordpress'][3])]+links
    if k=='chnnd': links.append(('Watch the Reel',p['reel']))
    if k=='archive': links.append(('Try the synthetic demo','../assets/archive-study.html'))
    if k=='dcc': links.append(('Visual archive','#prints'))
    rows=[('Role',p['role']),('Timeline',p['date']),('Team',p['team']),('Tools',p['stack']),('Status',p['stage'])]
    return '<dl class="facts">'+''.join(f'<div><dt>{a}</dt><dd>{e(b)}</dd></div>' for a,b in rows)+'<div><dt>Links</dt><dd>'+''.join(f'<a href="{b}">{a} ↗</a>' for a,b in links)+'</dd></div></dl>'

def table(title,cols,rows):
    return '<table class="review"><caption>'+title+'</caption><thead><tr>'+''.join('<th scope="col">'+x+'</th>' for x in cols)+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join('<td>'+x+'</td>' for x in r[1:])+'</tr>' for r in rows)+'</tbody></table>'

def placeholder(name):
    return '<aside class="pending"><span class="micro">Image pending</span><br>'+name+'</aside>'

def extra(k,p):
    if k=='threadback':
        return table('131-file evaluation plan',['Material','Manifest check'],[('Drafts','Which version was active?'),('Advisor feedback','Can a revision be traced to a comment?'),('Scripts and outputs','Which source produced the result?')])+placeholder('December 22 · Semantic map prototype')
    if k=='made-of-many':
        return table('From prototype to WordPress',['Prototype','Production','Deferred'],[('Interactive particle logo','Static DCC mark','Touch and pointer interaction'),('Motion and density controls','No particle background','Independent motion controls and low-memory fallback'),('Local section search','Campus navigation and editable blocks','Custom search rules')])+table('Mobile fixes confirmed by IT',['Issue','Correction'],[('About page','Headings no longer overlap.'),('Phone number','The entire number works as one link.')])+placeholder('Before and after · Mobile fixes')
    if k=='archive':
        return '<div class="measures"><div>1,306,191<small>characters · Dec 11</small></div><div>100,000<small>synthetic documents</small></div><div>331<small>automated tests · Dec 28</small></div></div>'+'<figure class="exhibit" id="days"><a href="../assets/archive-days.png"><img src="../assets/archive-days.png" alt="A calendar heatmap shows 343 days with records in 2026. Darker greens cluster in November."></a><figcaption>The same year, day by day. I recorded something on 343 days. Darker squares indicate more records on a square-root scale. The daily peak was 35. Private text and source information were excluded before rendering.</figcaption></figure>'
    if k=='petr':
        return table('What the worksheet separates',['Field','Coding question'],[('Username','How is the handle spelled?'),('Display name','Does the public label differ from the handle?'),('Bio','Does the text explicitly describe shared authorship?')])
    if k=='chnnd':
        return '<details class="reel"><summary>Watch the campus match cut · Instagram</summary><a href="'+p['reel']+'">Open the original Reel ↗</a></details><p>Each shot keeps the monochrome invitation in place while the campus background changes. The English invitation names neurodivergence. The Chinese examples include both 孤独症 and 自闭症.</p>'
    if k=='access-translated':
        return table('Scenario card · Discussion interrupted',['Step','English','中文'],[('Notice','I lose my place when people talk over each other.','大家同时说话时，我会忘记说到哪里。'),('Describe','I need a moment to finish my thought.','我需要一点时间把话说完。'),('Explore','Could we try taking turns?','我们能试试轮流发言吗？')])+table('Proposal revisions',['Activity','First draft','Third draft'],[('Pop-ups','3','3'),('Workshops','4','2'),('Cultural events','2','1 film discussion'),('Access budget','Under review','Signing and live captions')])
    return ''
