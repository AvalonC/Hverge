"""Build user-facing CSS, optional single-file tester, and coverage index."""
import base64
from . import *
from optics.build import sha
from family import styles
from .fallback import companions,make_all
def write(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=1),'utf8')
def cssurl(p,embed):
    if not embed:return os.path.relpath(p,OUT).replace('\\','/')
    return 'data:font/'+p.suffix[1:]+';base64,'+base64.b64encode(p.read_bytes()).decode()
def family_css(embed=False):
    rules = []
    for name,weight,italic in styles():
        src = cssurl(OUT/('Hverge-'+name+'.woff2'),embed)
        style = 'italic' if italic else 'normal'
        rules.append(f'@font-face{{font-family:"Hverge";font-weight:{weight};font-style:{style};src:url("{src}") format("woff2");font-display:swap}}')
    return '\n'.join(rules)

def stylesheet(faces,embed=False):
    rules=[family_css(embed)];stack=['"Hverge"','"Apple Color Emoji"','"Segoe UI Emoji"','"Noto Color Emoji"']
    for k,(p,nums) in enumerate(faces):
        if not k:continue
        alias=p.stem
        source=cssurl(p,embed)
        cover=''
        if p.name=='NewJigmo3.woff2':cover='unicode-range:U+30000-33479;'
        rules.append('@font-face{font-family:"%s";src:url("%s");font-display:swap;%s}'%(alias,source,cover))
        if k:
            if p.name.startswith('AtlasPixelBMP'):
                stack+=['"Malgun Gothic"','"Yu Gothic"','"PingFang SC"','"Microsoft YaHei"','"Nirmala UI"','"Segoe UI Historic"','"Segoe UI Symbol"','"SimSun-ExtB"','"MingLiU-ExtB"','"SimSun-ExtG"','"Jigmo2"','"Jigmo3"','"UniHieroglyphica"','"Kaiyuan Small Seal"']
            stack.append('"'+alias+'"')
    stack+=['system-ui','sans-serif']
    rules+=['.hverge{font-family:'+','.join(stack)+';font-kerning:normal;font-synthesis:none;}',
      '.hverge:lang(ja){font-family:"Hverge","Hiragino Sans","Yu Gothic","Meiryo",'+','.join(stack[1:])+'}',
      '.hverge:lang(zh-Hant){font-family:"Hverge","PingFang TC","Microsoft JhengHei",'+','.join(stack[1:])+'}']
    return '\n'.join(rules)
def build_all(meta):
    make_all()
    main=OUT/(STEM+'.ttf');web=main.with_suffix('.woff2')
    fonts=[(web,set(cmap(main.read_bytes())))]
    for p in companions():fonts.append((p,set(cmap(p.read_bytes()))))
    jig=set(n for a,b in json.loads((DATA/'jigmo3.json').read_text()) for n in range(a,b+1) if 0x30000<=n<=0x33479)
    fonts.append((DATA/'NewJigmo3.woff2',jig))
    for p in sorted(OUT.glob('AtlasPixel*.ttf')):fonts.append((p.with_suffix('.woff'),set(cmap(p.read_bytes()))))
    assigned,control=ucd()
    scope=assigned-control
    native=fonts[0][1]
    have=set().union(*(s for p,s in fonts))&scope
    gap=scope-have
    stats={'encoded':len(assigned),'format_or_ignorable':len(assigned&control),'scope':len(scope),'native':len(native),'package':len(have),'remaining':len(gap)}
    print(stats)
    index={p.name:ranges(s&scope) for p,s in fonts}
    write(OUT/'index.json',index)
    meta['stats']=stats
    meta['assets']={p.name:sha(p.read_bytes()) for p,s in fonts}
    write(OUT/'build.json',meta)
    blocks=[]
    for r,name in parse('blocks.txt'):
        v=scope.intersection(r)
        if v:blocks.append([name,'%04X–%04X'%(r.start,r.stop-1),len(v),len(v&native),len(v&have),len(v&gap)])
    with (OUT/'Coverage.csv').open('w',encoding='utf-8-sig') as f:
        f.write('区段,码位范围,核对码位,主字体,含配套,包外码位\n')
        for row in blocks:f.write(','.join(map(str,row))+'\n')
    def fmt(s):return ['U+%04X'%i+('..U+%04X'%j if j>i else '') for i,j in ranges(s)]
    write(OUT/'Coverage.json',dict(stats=stats,unicode='18.0.0',method='Distinct nonzero Unicode cmap entries, no guarantee of shaping. Excludes format, line/paragraph separators and Default_Ignorable_Code_Point.',uncovered_in_bundle=fmt(scope-have)))
    page=(HERE/'tester.tpl').read_text('utf8').replace('@@COUNT@@',f'{len(have):,}').replace('@@CORE@@',f'{len(native):,}').replace('@@TOTAL@@',f'{len(scope):,}')
    info=dict(index=index,control=ranges(control&assigned|set(range(32))|set(range(127,160))),scope=ranges(scope))
    page=page.replace('@@INFO@@',json.dumps(info,separators=(',',':')))
    (OUT/'hverge.css').write_text(family_css()+'\n','utf8')
    (OUT/'unicode.css').write_text(stylesheet(fonts)+'\n','utf8')
    (OUT/'Hverge-Tester.html').write_text(page.replace('@@FACES@@','<link rel="stylesheet" href="unicode.css">'),'utf8')
