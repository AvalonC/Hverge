"""Minimal OpenType GPOS and untransformed WOFF2 writer for Hverge Optical."""
import os,shutil,sys,struct,zlib,hashlib,subprocess,json
from pathlib import Path
import font
from font import u16,s16,pack
from . import *
def coverage(ids):return u16(1,len(ids),*sorted(ids))
def offset_blocks(items,prefix=b'',tags=None):
    off=len(prefix)+2+(6 if tags else 2)*len(items)
    records=b''
    for i,b in enumerate(items):
        records+=(tags[i] if tags else b'')+u16(off)
        off+=len(b)
    return prefix+u16(len(items))+records+b''.join(items)
def positioning(pairs,gids=GID):
    look=[];tags=[b'case']
    lookup=lambda ty,block:u16(ty,0,1,8)+block
    look.append(lookup(1,u16(1,8,2,80)+coverage([gids[c] for c in CASE])))
    if pairs:
        rows={}
        for (a,b),v in pairs.items():rows.setdefault(gids[a],[]).append((gids[b],v))
        parts=[u16(len(sets))+b''.join(u16(gid)+s16(val) for gid,val in sorted(sets)) for c,sets in sorted(rows.items())]
        offset=10+len(parts)*2+sum(map(len,parts))
        look.append(lookup(2,offset_blocks(parts,u16(1,offset,4,0))+coverage(rows)))
        tags.append(b'kern')
    ls=offset_blocks(look)
    ft=offset_blocks([u16(0,1,i) for i in range(len(tags))],tags=tags)
    script=u16(4,0,0,65535,len(tags),*range(len(tags)))
    st=offset_blocks([script,script],tags=[b'DFLT',b'latn'])
    return u16(1,0,10,10+len(st),10+len(st)+len(ft))+st+ft+ls
def mapping():
    n=len(CHARS)+1;k=n.bit_length()-1
    codes=list(map(ord,CHARS))+[65535]
    tab=u16(4,16+8*n,0,2*n,2<<k,k,2*n-(2<<k),*codes,0,*codes,*[(GID[c]-ord(c))%65536 for c in CHARS],1,*([0]*n))
    return u16(0,2)+pack('HHIHHI',0,3,20,3,1,20)+tab
def compile_font(family,g,pairs):
    # Base serializer creates head, OS/2, hmtx etc. Supply the expanded cmap and format 3 post.
    t=font.tables(g,family,3)
    t['cmap']=mapping();t['post']=pack('IihhIIIII',0x30000,0,-100,55,0,0,0,0,0)
    t['name']=t['name'].replace('1.000'.encode('utf-16-be'),'1.100'.encode('utf-16-be'))
    t['head']=t['head'][:4]+pack('I',round(65536*1.1))+t['head'][8:]
    os2=bytearray(t['OS/2']);os2[42:58]=pack('IIII',3+(1<<31),(1<<1)|(1<<6),0,0)
    os2[66:68]=u16(ord(CHARS[-1]));t['OS/2']=bytes(os2)
    t['GPOS']=positioning(pairs)
    sfnt,web=font.encode(t)
    return sfnt,web[:22]+u16(100)+web[24:]
def read_tables(sfnt):
    if font.check(sfnt)!=0xb1b0afba:raise ValueError('sfnt checksum')
    t={}
    for i in range(struct.unpack_from('>H',sfnt,4)[0]):
        tag,cs,off,size=struct.unpack_from('>4sIII',sfnt,12+i*16)
        raw=sfnt[off:off+size];tag=tag.decode()
        chk=raw[:8]+bytes(4)+raw[12:] if tag=='head' else raw
        if len(raw)!=size or font.check(chk)!=cs:raise ValueError('table '+tag)
        t[tag]=raw
    return t
def base128(n):
    out=bytes([n&127]);n>>=7
    while n:out=bytes([128|(n&127)])+out;n>>=7
    return out
def woff2(sfnt):
    t=read_tables(sfnt)
    names='cmap head hhea hmtx maxp name OS/2 post cvt_ fpgm glyf loca prep CFF_ VORG EBDT EBLC gasp hdmx kern LTSH PCLT VDMX vhea vmtx BASE GDEF GPOS GSUB'.split()
    tags=sorted(t);tags.remove('loca');tags.insert(tags.index('glyf')+1,'loca')
    directory=b''.join(bytes([names.index(s)+(192 if s in ('glyf','loca') else 0)])+base128(len(t[s])) for s in tags)
    plain=b''.join(t[s] for s in tags)
    try:
        import brotli
        data=brotli.compress(plain);back=brotli.decompress(data)
    except ImportError:
        exe=shutil.which('brotli') or r'C:\Program Files\Git\mingw64\bin\brotli.exe'
        if not Path(exe).is_file():return None
        def invoke(*a,buf):
            return subprocess.run([exe,'-c',*a],input=buf,capture_output=True,check=True).stdout
        data=invoke('-q','11',buf=plain);back=invoke('-d',buf=data)
    if back!=plain:raise ValueError('Brotli mismatch')
    body=font.pad(directory+data)
    return pack('4sIIHHIIHHIIIII',b'wOF2',65536,48+len(body),len(t),0,len(sfnt),len(data),1,100,0,0,0,0,0)+body
def sha(b):return hashlib.sha256(b).hexdigest()
def build(dest,family='Hverge Optical',power=1,spacing=1):
    g=alphabet(power);pairs=kerning(g,spacing)
    report=audit(g,pairs)
    if not report['summary']['passed']:raise ValueError(report['summary']['errors'])
    sfnt,web=compile_font(family,g,pairs)
    compressed=woff2(sfnt)
    data={'ttf':sfnt,'woff':web}
    if compressed:data['woff2']=compressed
    stem=family.replace(' ','')+'-Regular'
    table=read_tables(sfnt)
    result=dict(optical=True,family=family,version='1.100',power=power,spacing=spacing,sha256=sha(sfnt),
        hashes={k:sha(v) for k,v in data.items()},tables=sorted(table),glyphs=len(g),codepoints=len(CHARS),
        features=['case']+(['kern'] if pairs else []),summary=report['summary'])
    dest=Path(dest);dest.mkdir(parents=True,exist_ok=False)
    for ext,b in data.items():(dest/(stem+'.'+ext)).write_bytes(b)
    for key,item in [('build',result),('Optical-QA',report)]:
        (dest/(key+'.json')).write_text(json.dumps(item,ensure_ascii=False,indent=2),'utf8')
    from .web import make_page
    make_page(dest,stem,g,pairs,report,family)
    return result
def verify(src,report):
    sfnt=src.read_bytes()
    t=read_tables(sfnt)
    g=alphabet(report['power']);pairs=kerning(g,report['spacing'])
    expected,web=compile_font(report['family'],g,pairs)
    if sfnt!=expected or sha(sfnt)!=report['sha256'] or src.with_suffix('.woff').read_bytes()!=web:
        raise ValueError('Optical font mismatches master')
    for ext,digest in report['hashes'].items():
        if ext not in ('ttf','woff','woff2') or sha(src.with_suffix('.'+ext).read_bytes())!=digest:raise ValueError('Web hash mismatch')
    return dict(glyphs=len(g),codepoints=len(CHARS),sha256=sha(sfnt),features=report['features'],tables=sorted(t))
