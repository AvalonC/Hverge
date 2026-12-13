"""Hverge / FontCreator project-local MCP server. Python 3.10+, stdio."""
import json, os, re, subprocess, sys, math, base64, io
from pathlib import Path
from design import PATHS, outlines
from font import build, verify
from family import styles
FACES={name.lower():name for name,_,_ in styles()}
ROOT=Path(__file__).resolve().parent
INFO={'name':'hverge-fontcreator','version':'2.0.0'}
VERSIONS=('2025-11-25','2025-06-18','2025-03-26','2024-11-05')
def definition(name,desc,props=None,required=()):
    return dict(name=name,description=desc,inputSchema=dict(type='object',properties=props or {},required=list(required),additionalProperties=False))
tag=dict(type='string',pattern='^[A-Za-z][A-Za-z0-9]{0,19}$',description='Hverge style such as Regular, BoldItalic, or a custom build tag.')
char=dict(type='string',pattern='^.$')
sample_text=dict(type='string',pattern='^.{1,96}$')
switch=dict(type='integer',minimum=0,maximum=1)
factor=dict(type='number',minimum=0,maximum=1)
point=dict(type='array',items=dict(type='number',minimum=-18,maximum=18),minItems=2,maxItems=2)
paths=dict(type='array',minItems=1,maxItems=8,items=dict(type='array',minItems=1,maxItems=24,items=point))
TOOLS=[
 definition('font_unicode_coverage','Unicode 18 scalar coverage including original text, NFC, independent companions and optional installed font mappings. Does not infer shaping.',{'text':dict(type='string',pattern=r'^[\s\S]{1,4096}$'),'installed':switch},['text']),
 definition('fontcreator_probe','Locate FontCreator using the Windows open command and inspect supported project resources.'),
 definition('fontcreator_open','Launch the installed editor with a local build. Opens a visible window. Does not save or export.',{'tag':tag,'format':dict(type='string',enum=['ttf','fcp'])}),
 definition('fontcreator_transform','Generate a FontCreator Glyph Transformer XML for tabular digit widths in a new folder. Import manually in the editor.',{'tag':tag,'width':dict(type='integer',minimum=680,maximum=1200)},['tag']),
 definition('font_glyph','Return the design paths, final polygons and metrics for one character.',{'tag':tag,'char':char},['char']),
 definition('font_build','Generate a new TTF and WOFF variant from the master. Never replaces an existing directory. Optional paths use the design grid, one point for a core, repeated endpoint for a ring.',{'tag':tag,'weight':dict(type='number',minimum=2.4,maximum=3.5),'tracking':dict(type='integer',minimum=-12,maximum=160),'core':dict(type='number',minimum=.8,maximum=1.12),'overrides':dict(type='object',additionalProperties=paths,maxProperties=62)},['tag']),
 definition('font_verify','Check Hverge sfnt tables, checksums, mappings and recorded hash.',{'tag':tag}),
 definition('font_preview','Render a PNG. For tag Optical, kern defaults to 1 and case to 0. Requires Pillow.',{'tag':tag,'text':sample_text,'kern':switch,'case':switch}),
 definition('font_optical_build','Build an English display font with 73 marks, kern, case, web formats and an optical QA report. Use a fresh tag. Power and spacing are independent strengths from 0 to 1.',{'tag':tag,'power':factor,'spacing':factor},['tag']),
 definition('font_optical_qa','Check optical balance, ink, baseline, polygons and pair spacing. Defaults to Optical. Optional text returns positioned glyphs. Use format png for a visual proof.',{'tag':dict(tag,description='Defaults to Optical. Also accepts legacy builds.'),'text':sample_text,'case':switch,'kern':switch,'format':dict(type='string',enum=['json','png'])})]
def validate(v,s):
    types={'string':str,'integer':int,'number':(int,float),'array':list,'object':dict}
    if type(v) is bool or not isinstance(v,types[s['type']]): raise ValueError('Wrong parameter type')
    if 'enum' in s and v not in s['enum']: raise ValueError('Choice not supported')
    if 'pattern' in s and not re.fullmatch(s['pattern'],v): raise ValueError('Unsupported text or tag')
    if isinstance(v,(int,float)) and not s['minimum']<=v<=s['maximum']: raise ValueError('Parameter outside range')
    if isinstance(v,list):
        if not s['minItems']<=len(v)<=s['maxItems']: raise ValueError('Wrong path length')
        for x in v: validate(x,s['items'])
    if isinstance(v,dict):
        if len(v)>s.get('maxProperties',64) or set(s.get('required',[]))-v.keys(): raise ValueError('Check required parameters')
        for k,x in v.items():
            sub=s.get('properties',{}).get(k)
            if not sub:
                if k not in PATHS or not s.get('additionalProperties'): raise ValueError('Unsupported key')
                sub=s['additionalProperties']
            validate(x,sub)
def locate():
    if os.name!='nt': return None
    import winreg
    try:
        cmd=winreg.QueryValue(winreg.HKEY_CLASSES_ROOT,r'HighLogic.FontCreator.Font\shell\open\command')
        match=re.fullmatch(r'"([^"]+\\FontCreator\.exe)"\s+"%1"',cmd,re.I)
        if match and Path(match[1]).is_file(): return Path(match[1])
    except OSError: pass
    exe=Path(os.environ['ProgramFiles'])/'High-Logic FontCreator 16'/'FontCreator.exe'
    return exe if exe.is_file() else None
def inside(p):
    p=p.resolve()
    if ROOT not in p.parents: raise ValueError('Path outside project')
    return p
def run(name,args):
    spec=next((t for t in TOOLS if t['name']==name),None)
    if not spec: raise ValueError('Unknown tool')
    validate(args,spec['inputSchema'])
    if name=='font_unicode_coverage':
        from unicode18.api import coverage
        return coverage(**args)
    a=dict(args); label=a.pop('tag','Optical' if name=='font_optical_qa' else 'release')
    if label.lower() in {'con','aux','nul','prn'} or re.fullmatch(r'(lpt|com)[0-9]',label,re.I): raise ValueError('Reserved tag')
    face=FACES.get(label.lower(), 'Regular' if label.lower() in ('release','unicode') else None)
    release=bool(face)
    dest=inside(ROOT/'fonts' if release else ROOT/'variants'/label)
    exe=locate()
    if name=='fontcreator_probe':
        return dict(installed=bool(exe),executable=str(exe) if exe else None,transform=bool(exe and (exe.parent/'Transform').is_dir()),project=str(ROOT),transport='file argument')
    if name in ('font_build','fontcreator_transform','font_optical_build'):
        if release or label.lower()=='optical': raise ValueError('Choose a new variant tag')
        if name=='font_optical_build':
            from optics.build import build as create
            return dict(directory=str(dest),**create(dest,family='Hverge '+label,**a))
        if name=='font_build':
            from qa import geometry
            geometry(**a)
            dest.mkdir(parents=True,exist_ok=False)
            manifest=build(dest,family='Hverge '+label,**a)
            from optics import audit,layout
            glyphs={ch:outlines(ch,manifest['weight'],manifest['tracking'],manifest['core'],manifest['overrides'].get(ch)) for ch in [*PATHS,' ']}
            checked=audit(glyphs,{},False)
            (dest/'Optical-QA.json').write_text(json.dumps(checked,indent=2),'utf8')
            try:
                from optics.proof import render
            except ImportError:
                pass
            else:
                sample=list(layout(glyphs,{},'OMVLJ0 AEHX nont'))
                src=dest/('Hverge'+label+'-Regular.ttf')
                (dest/'Optical-QA.png').write_bytes(render(src,sample,glyphs,True))
            return dict(directory=str(dest),**manifest,optical_check=checked['summary'])
        dest.mkdir(parents=True,exist_ok=False)
        f=dest/'Digits.xml'
        f.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<DATA><TransformScript>\n'
             '<GlyphOverrideRangeGN><GlyphNames>zero one two three four five six seven eight nine,</GlyphNames></GlyphOverrideRangeGN>\n'
             '<MetricsWidth><WidthType>0</WidthType><Width>%d.00</Width><Adjust>0</Adjust></MetricsWidth>\n'
             '<MetricsCenterGlyph/><MetricsLeftSideBearing/>\n</TransformScript></DATA>\n'%a.get('width',700),encoding='utf8')
        return dict(xml=str(f))
    if label.lower()=='optical' and not dest.exists():
        if name=='fontcreator_open':
            return run(name,dict(a,tag='Regular'))
        from optics import alphabet,kerning,CHARS
        from optics.build import compile_font
        gg=alphabet()
        import hashlib
        blob=compile_font('Hverge Optical',gg,kerning(gg))[0]
        report=dict(family='Hverge Optical',optical=True,power=1,spacing=1,sha256=hashlib.sha256(blob).hexdigest())
        verified=dict(sha256=report['sha256'],glyphs=len(gg),codepoints=len(CHARS))
        src=inside(ROOT/'fonts'/'Hverge-Regular.ttf')
        glyphs=gg
        pairs=kerning(gg)
        optical=True
    else:
        report=json.loads(inside(dest/'build.json').read_text(encoding='utf8'))
        stem='Hverge-'+face if face else report['family'].replace(' ','')+'-Regular'
        if not face and not re.fullmatch('Hverge[A-Za-z0-9]*-Regular',stem): raise ValueError('Invalid family')
        src=inside(dest/(stem+'.ttf'))
        optical=report.get('optical',False)
        if release:
            from unicode18 import api
            verified=api.verify(src,report,face)
            if name not in ('font_verify','fontcreator_open'):return api.inspect(name,a,src,report['faces'][face])
        elif optical:
            from optics.build import verify as verify_optical,alphabet,kerning
            verified=verify_optical(src,report)
            glyphs=alphabet(report['power'])
            pairs=kerning(glyphs,report['spacing'])
        else:
            verified=verify(src.read_bytes())
            glyphs={ch:outlines(ch,report['weight'],report['tracking'],report['core'],report['overrides'].get(ch)) for ch in [*PATHS,' ']}
            pairs={}
    if not release and verified['sha256']!=report['sha256']: raise ValueError('Font differs from build manifest')
    if name=='font_verify': return verified
    if name=='fontcreator_open':
        if not exe: raise FileNotFoundError('FontCreator not installed')
        if a.get('format')=='fcp': src=inside(src.with_suffix('.fcp'))
        if not src.is_file(): raise FileNotFoundError(src)
        process=subprocess.Popen([str(exe),str(src)],cwd=exe.parent,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,close_fds=True)
        return dict(requested=str(src),pid=process.pid)
    if name=='font_glyph':
        ch=a['char']; paths=report.get('overrides',{}).get(ch,PATHS.get(ch))
        if ch not in glyphs:raise ValueError('Character unavailable in this build')
        ps,adv=glyphs[ch]
        return dict(char=ch,codepoint='U+%04X'%ord(ch),paths=paths,contours=ps,advance=adv,upm=1000)
    if name in ('font_preview','font_optical_qa'):
        from optics import audit,layout
        sample=a.get('text','Don’t stop!' if optical else 'Hverge 0123')
        active=pairs if a.get('kern',1) else {}
        positions=list(layout(glyphs,active,sample,bool(a.get('case'))))
        if name=='font_preview' or a.get('format')=='png':
            from optics.proof import render
            return render(src,positions,glyphs,name=='font_optical_qa')
        result=audit(glyphs,pairs,optical)
        gap=lambda l,r: result['glyphs'][l]['right']+result['glyphs'][r]['left']+active.get(l+r,0)
        return dict(**result['summary'],samples=result['samples'],sample=sample,positions=positions,
            glyph_metrics={c:result['glyphs'][c] for c in set(sample) if c in result['glyphs']},
            sample_units=sum(t[3] for t in positions),
            sample_gaps=[gap(l,r) if not (l.isspace() or r.isspace()) else None for l,r in zip(sample,sample[1:])])

def reply(req):
    if not isinstance(req,dict): return dict(jsonrpc='2.0',id=None,error=dict(code=-32600,message='Invalid request'))
    if 'id' not in req: return None
    out=dict(jsonrpc='2.0',id=req['id'])
    method=req.get('method'); p=req.get('params',{})
    if not isinstance(p,dict) or req.get('jsonrpc')!='2.0': return dict(**out,error=dict(code=-32600,message='Invalid request'))
    if method=='initialize':
        ver=p.get('protocolVersion')
        result=dict(protocolVersion=ver if ver in VERSIONS else VERSIONS[0],serverInfo=INFO,capabilities={'tools':{'listChanged':False}})
    elif method=='ping': result={}
    elif method=='tools/list': result={'tools':TOOLS}
    elif method=='tools/call':
        try:
            value=run(p.get('name'),p.get('arguments',{}))
            item=dict(type='image',mimeType='image/png',data=base64.b64encode(value).decode()) if isinstance(value,bytes) else dict(type='text',text=json.dumps(value,ensure_ascii=False))
            result=dict(content=[item],isError=False)
        except Exception as exc: result=dict(content=[dict(type='text',text=str(exc))],isError=True)
    else: return dict(**out,error=dict(code=-32601,message='Method not found'))
    return dict(**out,result=result)
if __name__=='__main__':
    for line in sys.stdin.buffer:
        try: response=reply(json.loads(line))
        except (ValueError,UnicodeError): response=dict(jsonrpc='2.0',id=None,error=dict(code=-32700,message='Parse error'))
        if response is not None: print(json.dumps(response),flush=True)
