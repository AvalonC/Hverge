from . import *
from base64 import b64encode
from html import escape
def make_page(dest,stem,g,pairs,report,family):
    def d(ps):
        return ''.join('M'+'L'.join(str(x)+' '+str(710-y) for x,y in p)+'Z' for p in ps)
    def dataurl(path):return b64encode(path.read_bytes()).decode('ascii')
    groups=[('大写',string.ascii_uppercase),('小写',string.ascii_lowercase),('数字',D),('标点与符号',MARKS)]
    grid=''
    for label,group in groups:
        grid+='<h3>'+label+'</h3><div class="matrix">'
        for c in group:
            grid+=f'<button data-code="{ord(c)}" aria-label="{escape(c)}"><span class="nc">{escape(c)}</span><small>{escape(c)}</small></button>'
        grid+='</div>'
    options=''.join('<button class="sample" data-i="'+str(i)+'">'+escape(s)+'</button>'for i,s in enumerate(SAMPLES))
    gs={}
    for c in CHARS:
        base=outlines(c) if c in PATHS else g[c]
        m=report['glyphs'].get(c,{})
        gs[c]=[g[c][1],d(g[c][0]),d([g['o' if c.islower() else 'O'][0][0]]),m,metrics(*base,268 if c.islower() else 355)]
    t=(ROOT/'preview.tpl').read_text('utf8')
    for k,v in {'OLD':dataurl(ROOT.parent/'fonts'/'Hverge-Regular.woff2'),'NEW':dataurl(dest/(stem+'.woff')),'GRID':grid,'OPTIONS':options,
        'GLYPHS':json.dumps(gs),'PAIRS':json.dumps(pairs),'CASE':json.dumps(CASE),'EXAMPLES':json.dumps(SAMPLES),
        'FAMILY':escape(family),'COUNT':str(len(pairs)),'GAP':str(report['summary']['min_box_gap'])}.items():
        t=t.replace('@@'+k+'@@',v)
    assert '@@' not in t
    (dest/(stem.replace('-Regular','')+'-Tester.html')).write_text(t,'utf8')
