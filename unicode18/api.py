"""MCP helpers. Report availability, not guesses about the selected OS renderer."""
from . import *
import unicodedata as ud
from family import master,compile_face,spacing
from optics.build import sha
from optics import layout

from optics.build import read_tables
@lru_cache(None)
def index():
    have={}
    for name,ranges in json.loads((OUT/'index.json').read_text('utf8')).items():
        for a,b in ranges:
            for n in range(a,b+1):have.setdefault(n,name)
    return have
def route(c,installed=True):
    n=ord(c);k=classify(n)
    f=index().get(n)
    if k=='character':
        if f:k='native' if f.startswith('Hverge-') else 'companion'
        elif installed and n in local():f=local()[n];k='local'
        else:k='unverified'
    return dict(char=c,codepoint='U+%04X'%n,source=k,font=f)
def coverage(text,installed=1):
    return dict(unicode='18.0.0',original=text,nfc=ud.normalize('NFC',text),scalars=len(text),characters=[route(c,installed) for c in text])
def verify(src,meta,face):
    spec=meta["faces"][face]
    weight,italic=spec["weight"],spec["italic"]
    data=src.read_bytes()
    t=read_tables(data)
    if data!=compile_face(weight,italic) or sha(data)!=spec['ttf']:raise ValueError('Unicode font differs from master')
    for suffix,digest in [('woff2',spec['woff2'])]:
        if suffix not in ('ttf','woff','woff2') or sha(src.with_suffix('.'+suffix).read_bytes())!=digest:raise ValueError('Unicode font hash mismatch')
    for name,digest in meta['assets'].items():
        if Path(name).name!=name:raise ValueError('Invalid path')
        file=(DATA if (DATA/name).exists() else OUT)/name
        if sha(file.read_bytes())!=digest:raise ValueError('Changed companion: '+name)
    return dict(sha256=sha(data),tables=sorted(t),glyphs=meta["glyphs"],style=face,weight=weight,italic=italic,codepoints=len(cmap(data)),features=meta['features'],stats=meta['stats'])
def inspect(name,args,src,spec):
    g=master(spec['weight'],spec['italic'])
    if name=='font_glyph':
        c=args['char'];record=route(c)
        if c in g:record.update(font=src.name,contours=g[c][0],advance=g[c][1],upm=1000)
        return record
    sample=args.get('text','Hverge ǚ');s=ud.normalize('NFC',sample)
    if name=='font_optical_qa' and args.get('format')!='png':return coverage(sample)
    if set(s)-set(g):
        raise ValueError('For mixed-script shaping, open fonts/Hverge-Tester.html. Use font_unicode_coverage for the original text.')
    from optics.proof import render
    return render(src,list(layout(g,spacing(g,spec['italic']) if args.get('kern',1) else {},s,bool(args.get('case')))),g,False,high_marks=True)
